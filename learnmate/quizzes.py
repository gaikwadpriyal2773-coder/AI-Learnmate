"""Quiz construction, AI generation, validation and scoring."""

from __future__ import annotations

import json
import random
import re
from typing import Any, Sequence

from .ai import AISettings, chat_completion
from .content import BANK_BY_TOPIC, DIFFICULTIES, TOPICS, get_subject, topic_name, topics_for_subject


def build_quiz(
    subject_slug: str,
    topic_slug: str,
    count: int = 5,
    difficulty: str = "mixed",
    *,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    """Build a quiz from the curated bank.

    ``topic_slug`` may be ``"mixed"`` to draw from every topic in a subject.
    """
    count = max(1, min(int(count), 10))
    subject = get_subject(subject_slug)
    if subject is None:
        raise ValueError("Unknown subject.")

    if topic_slug == "mixed":
        topic_slugs = list(subject["topics"])
    else:
        topic = TOPICS.get(topic_slug)
        if topic is None or topic["subject"] != subject_slug:
            raise ValueError("That topic does not belong to the selected subject.")
        topic_slugs = [topic_slug]

    candidates: list[dict[str, Any]] = []
    for slug in topic_slugs:
        for item in BANK_BY_TOPIC.get(slug, []):
            if difficulty in DIFFICULTIES and item["difficulty"] != difficulty:
                continue
            candidate = dict(item)
            candidate["options"] = list(item["options"])
            candidate["topic"] = slug
            candidates.append(candidate)

    if not candidates:
        raise ValueError("No questions match those settings. Try a different difficulty.")

    rng = random.Random(seed)
    rng.shuffle(candidates)
    return candidates[:count]


def _extract_json(raw: str) -> Any:
    text = raw.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    decoder = json.JSONDecoder()
    for index, char in enumerate(text):
        if char in "{[":
            try:
                value, _ = decoder.raw_decode(text[index:])
                return value
            except json.JSONDecodeError:
                continue
    raise ValueError("The AI response did not contain valid JSON.")


def validate_generated_questions(
    raw: str | dict[str, Any] | list[Any],
    topic_slug: str,
    expected: int = 5,
) -> list[dict[str, Any]]:
    """Strictly validate AI-generated MCQs before they reach a learner."""
    if topic_slug not in TOPICS:
        raise ValueError("Unknown topic for generated questions.")
    payload = _extract_json(raw) if isinstance(raw, str) else raw
    if isinstance(payload, dict):
        payload = payload.get("questions")
    if not isinstance(payload, list):
        raise ValueError("The AI response did not contain a list of questions.")

    cleaned: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in payload:
        if not isinstance(item, dict):
            continue
        question = str(item.get("question", "")).strip()
        options = item.get("options")
        answer = item.get("answer")
        explanation = str(item.get("explanation", "")).strip()
        if not (8 <= len(question) <= 700):
            continue
        if not isinstance(options, list) or len(options) != 4:
            continue
        options = [str(option).strip() for option in options]
        if any(not option or len(option) > 300 for option in options):
            continue
        if len({option.lower() for option in options}) != 4:
            continue

        correct_index: int | None = None
        if isinstance(answer, bool):
            correct_index = None
        elif isinstance(answer, int) and 0 <= answer <= 3:
            correct_index = answer
        elif isinstance(answer, str):
            stripped = answer.strip()
            if len(stripped) == 1 and stripped.upper() in {"A", "B", "C", "D"}:
                correct_index = "ABCD".index(stripped.upper())
            elif stripped in options:
                correct_index = options.index(stripped)
            elif stripped.isdigit() and 0 <= int(stripped) <= 3:
                correct_index = int(stripped)
        if correct_index is None:
            continue
        if not (3 <= len(explanation) <= 900):
            continue

        fingerprint = re.sub(r"\W+", " ", question.lower()).strip()
        if fingerprint in seen:
            continue
        seen.add(fingerprint)
        difficulty = str(item.get("difficulty", "medium")).lower()
        if difficulty not in DIFFICULTIES:
            difficulty = "medium"
        cleaned.append(
            {
                "topic": topic_slug,
                "subject": TOPICS[topic_slug]["subject"],
                "question": question,
                "options": options,
                "answer": correct_index,
                "explanation": explanation,
                "difficulty": difficulty,
            }
        )

    if len(cleaned) < expected:
        raise ValueError(
            f"The AI returned {len(cleaned)} valid questions; {expected} were required."
        )
    return cleaned[:expected]


def generate_ai_quiz(
    settings: AISettings,
    topic_slug: str,
    count: int = 5,
) -> list[dict[str, Any]]:
    topic = TOPICS.get(topic_slug)
    if topic is None:
        raise ValueError("Unknown topic.")
    if not settings.configured:
        raise ValueError("Live AI is not configured.")

    prompt = (
        f"Create exactly {count} multiple-choice questions about the topic "
        f"\"{topic['title']}\" for a {topic['level'].lower()}-level learner.\n\n"
        f"Use this source material for accuracy:\n"
        f"Summary: {topic['summary']}\n"
        f"Key points: {'; '.join(topic['key_points'])}\n"
        f"Worked example: {topic['example']}\n\n"
        "Rules:\n"
        "- Exactly four plausible options per question, with one unambiguous correct answer.\n"
        "- Vary the difficulty across easy, medium and hard.\n"
        "- Each explanation must state why the correct answer is right.\n"
        "- No duplicate questions and no 'all of the above' options.\n"
        "- Do not include markdown, comments or text outside the JSON object.\n\n"
        "Return JSON in exactly this shape:\n"
        '{"questions": [{"question": "...", "options": ["...", "...", "...", "..."], '
        '"answer": 0, "explanation": "...", "difficulty": "easy"}]}'
    )
    raw = chat_completion(
        settings,
        [
            {
                "role": "system",
                "content": (
                    "You are an assessment designer. You output only strict, valid JSON "
                    "that matches the requested schema."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.55,
        max_tokens=2200,
    )
    return validate_generated_questions(raw, topic_slug, expected=count)


def score_quiz(
    questions: Sequence[dict[str, Any]],
    answers: Sequence[int | None],
) -> dict[str, Any]:
    """Score a quiz and return a reviewable result."""
    if len(questions) != len(answers):
        raise ValueError("The number of answers must match the number of questions.")
    if not questions:
        raise ValueError("There are no questions to score.")

    entries: list[dict[str, Any]] = []
    score = 0
    for index, (question, chosen) in enumerate(zip(questions, answers)):
        correct = int(question["answer"])
        if not 0 <= correct <= 3:
            raise ValueError("A question has an invalid answer key.")
        chosen_value: int | None
        try:
            chosen_value = None if chosen is None else int(chosen)
        except (TypeError, ValueError):
            chosen_value = None
        if chosen_value is not None and not 0 <= chosen_value <= 3:
            chosen_value = None
        is_correct = chosen_value == correct
        if is_correct:
            score += 1
        entries.append(
            {
                "index": index,
                "question": question["question"],
                "options": list(question["options"]),
                "correct_index": correct,
                "chosen_index": chosen_value,
                "is_correct": is_correct,
                "explanation": question.get("explanation", ""),
                "topic_slug": question.get("topic"),
            }
        )

    total = len(questions)
    percent = round(score / total * 100, 1)
    return {
        "score": score,
        "total": total,
        "percent": percent,
        "answers": entries,
    }


def quiz_title(subject_slug: str, topic_slug: str) -> str:
    subject = get_subject(subject_slug)
    subject_title = subject["name"] if subject else "Subject"
    if topic_slug == "mixed":
        return f"{subject_title} · Mixed review"
    return f"{subject_title} · {topic_name(topic_slug)}"


def available_topic_count(subject_slug: str) -> int:
    return sum(len(BANK_BY_TOPIC.get(topic["slug"], [])) for topic in topics_for_subject(subject_slug))
