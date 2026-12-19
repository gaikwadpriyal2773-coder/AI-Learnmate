from __future__ import annotations

import json

import pytest

from learnmate.content import BANK_BY_TOPIC, QUESTION_BANK, TOPICS
from learnmate.quizzes import (
    build_quiz,
    score_quiz,
    validate_generated_questions,
)


def test_content_integrity() -> None:
    assert len(TOPICS) == 18
    assert len(QUESTION_BANK) == 90
    for topic_slug, topic in TOPICS.items():
        questions = BANK_BY_TOPIC.get(topic_slug, [])
        assert len(questions) == 5, f"{topic_slug} should have five questions"
        assert topic["key_points"], f"{topic_slug} needs key points"
        assert topic["resources"], f"{topic_slug} needs resources"
        for question in questions:
            assert len(question["options"]) == 4
            assert 0 <= question["answer"] <= 3
            assert question["explanation"]
            assert question["difficulty"] in {"easy", "medium", "hard"}
            assert len(set(question["options"])) == 4


def test_build_topic_quiz() -> None:
    quiz = build_quiz("mathematics", "linear-equations", count=5, seed=1)
    assert len(quiz) == 5
    assert all(question["topic"] == "linear-equations" for question in quiz)
    assert all(question["subject"] == "mathematics" for question in quiz)


def test_build_mixed_quiz() -> None:
    quiz = build_quiz("physics", "mixed", count=5, seed=2)
    assert len(quiz) == 5
    assert {question["topic"] for question in quiz}.issubset(
        {"newtons-laws", "ohm-law", "light-optics"}
    )


def test_build_filtered_quiz() -> None:
    quiz = build_quiz("english", "tenses", count=5, difficulty="easy", seed=3)
    assert quiz
    assert all(question["difficulty"] == "easy" for question in quiz)


def test_build_rejects_wrong_subject() -> None:
    with pytest.raises(ValueError):
        build_quiz("mathematics", "python-basics")


def test_score_quiz_all_correct() -> None:
    questions = build_quiz("mathematics", "linear-equations", count=5, seed=4)
    answers = [question["answer"] for question in questions]
    result = score_quiz(questions, answers)
    assert result["score"] == 5
    assert result["percent"] == 100.0
    assert all(entry["is_correct"] for entry in result["answers"])


def test_score_quiz_partial_and_unanswered() -> None:
    questions = build_quiz("mathematics", "linear-equations", count=5, seed=5)
    answers = [questions[0]["answer"], 9, None, questions[3]["answer"], None]
    result = score_quiz(questions, answers)
    assert result["score"] == 2
    assert result["percent"] == 40.0
    assert result["answers"][1]["chosen_index"] is None
    assert result["answers"][2]["chosen_index"] is None


def _generated_payload(topic: str, count: int = 5) -> dict:
    return {
        "questions": [
            {
                "question": f"Generated question {index} about {topic}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "answer": index % 4,
                "explanation": "Explanation for the correct option goes here.",
                "difficulty": ["easy", "medium", "hard"][index % 3],
            }
            for index in range(count)
        ]
    }


def test_validate_generated_questions() -> None:
    raw = json.dumps(_generated_payload("python-basics"))
    questions = validate_generated_questions(raw, "python-basics", expected=5)
    assert len(questions) == 5
    assert all(question["topic"] == "python-basics" for question in questions)
    assert all(question["subject"] == "computer-science" for question in questions)


def test_validate_accepts_letter_answers_and_fences() -> None:
    payload = _generated_payload("python-basics")
    payload["questions"][0]["answer"] = "C"
    raw = "```json\n" + json.dumps(payload) + "\n```"
    questions = validate_generated_questions(raw, "python-basics", expected=5)
    assert questions[0]["answer"] == 2


def test_validate_rejects_short_output() -> None:
    raw = json.dumps(_generated_payload("python-basics", count=3))
    with pytest.raises(ValueError):
        validate_generated_questions(raw, "python-basics", expected=5)


def test_validate_rejects_bad_options() -> None:
    payload = _generated_payload("python-basics")
    payload["questions"][0]["options"] = ["One", "Two"]
    raw = json.dumps(payload)
    with pytest.raises(ValueError):
        validate_generated_questions(raw, "python-basics", expected=5)
