"""Practice quiz page and result review."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

import streamlit as st

from ..ai import AISettings, AIError
from ..content import SUBJECTS, TOPICS, get_subject, get_topic, topics_for_subject, topic_name
from ..database import Store, utc_now_iso
from ..progress import (
    format_duration,
    format_percent,
    relative_time,
    score_band,
    weak_topics,
)
from ..quizzes import build_quiz, generate_ai_quiz, score_quiz
from ..ui import (
    badge,
    esc,
    page_header,
    section_title,
    score_ring,
)


def _queue_setup(subject_slug: str, topic_slug: str) -> None:
    st.session_state.quiz_setup_subject = subject_slug
    st.session_state.quiz_setup_topic = topic_slug


def _reset_quiz_topic() -> None:
    st.session_state.quiz_topic = "mixed"


def _subject_label(slug: str) -> str:
    subject = SUBJECTS.get(slug)
    return f"{subject['icon']} {subject['name']}" if subject else slug


def _topic_label(slug: str) -> str:
    if slug == "mixed":
        return "Mixed review — all topics"
    topic = get_topic(slug)
    return topic["title"] if topic else slug


def _render_setup(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    selected = [slug for slug in profile.get("subjects", []) if slug in SUBJECTS]
    subject_options = selected + [slug for slug in SUBJECTS if slug not in selected]
    if st.session_state.get("quiz_subject") not in subject_options:
        st.session_state.quiz_subject = subject_options[0] if subject_options else "mathematics"
    subject_slug = st.session_state.quiz_subject

    topic_options = ["mixed"] + [
        topic["slug"] for topic in topics_for_subject(subject_slug)
    ]
    if st.session_state.get("quiz_topic") not in topic_options:
        st.session_state.quiz_topic = "mixed"
    topic_slug = st.session_state.quiz_topic

    page_header(
        "Practice quiz",
        "Turn understanding into recall",
        "Choose a topic and get instant scoring with an explanation for every answer. Quizzes are saved to your dashboard.",
    )

    setup_col, side_col = st.columns([1.35, 0.85], gap="large")

    with setup_col:
        with st.container(border=True):
            st.markdown("#### Build your quiz")
            st.selectbox(
                "Subject",
                options=subject_options,
                format_func=_subject_label,
                key="quiz_subject",
                on_change=_reset_quiz_topic,
            )
            st.selectbox(
                "Topic",
                options=topic_options,
                format_func=_topic_label,
                key="quiz_topic",
            )
            c1, c2 = st.columns(2, gap="small")
            with c1:
                st.selectbox(
                    "Difficulty",
                    options=["mixed", "easy", "medium", "hard"],
                    format_func=lambda value: {
                        "mixed": "Mixed",
                        "easy": "Easy",
                        "medium": "Medium",
                        "hard": "Hard",
                    }[value],
                    key="quiz_difficulty",
                )
            with c2:
                st.selectbox(
                    "Questions",
                    options=[3, 5],
                    key="quiz_count",
                )

            use_ai = False
            if settings.configured:
                if topic_slug == "mixed":
                    st.caption(
                        "AI generation is available for a single topic. Mixed quizzes use the curated bank."
                    )
                else:
                    use_ai = st.toggle(
                        "Generate fresh questions with AI",
                        value=False,
                        key="quiz_use_ai",
                        help=(
                            f"Uses {settings.model} to draft new questions from the curated "
                            "notes. Invalid output automatically falls back to the bank."
                        ),
                    )
            else:
                st.caption(
                    "Using the curated 90-question bank. Add an API key in the sidebar "
                    "to generate fresh questions with AI."
                )

            st.html(
                f"""
                <div class="lm-prompt-example" style="margin:.5rem 0 .8rem">
                  <strong>{esc(_topic_label(topic_slug))}</strong> · {st.session_state.quiz_count} questions ·
                  about {max(2, st.session_state.quiz_count)} minutes · instant explanations
                </div>
                """
            )

            if st.button(
                "Generate quiz",
                type="primary",
                width="stretch",
                key="quiz_generate",
            ):
                _start_quiz(
                    store,
                    profile,
                    settings,
                    subject_slug=subject_slug,
                    topic_slug=topic_slug,
                    difficulty=st.session_state.quiz_difficulty,
                    count=int(st.session_state.quiz_count),
                    use_ai=use_ai,
                )

        st.html(
            """
            <div class="lm-insight-card" style="margin-top:.8rem">
              <h3>How feedback works</h3>
              <p>
                Every question includes the correct answer and a short “why”. Your score is
                grouped by topic on the dashboard, so repeated mistakes become a study plan —
                not just a number.
              </p>
            </div>
            """
        )

    with side_col:
        attempts = store.get_attempts(int(profile["id"]), limit=3)
        with st.container(border=True):
            st.markdown("#### Recent scores")
            if attempts:
                rows = "".join(
                    f"""
                    <div class="lm-activity-row" style="align-items:center">
                      <div class="lm-activity-icon">📝</div>
                      <div class="lm-activity-main">
                        <div class="lm-activity-title">{esc(topic_name(item["topic_slug"]))}</div>
                        <div class="lm-activity-meta">{esc(relative_time(item["created_at"]))}</div>
                      </div>
                      <div class="lm-activity-score">{badge(format_percent(item["percent"]), score_band(item["percent"])[1])}</div>
                    </div>
                    """
                    for item in attempts
                )
                st.html(f'<div class="lm-activity-list" style="border:none;box-shadow:none;padding:0">{rows}</div>')
            else:
                st.caption("Your first quiz result will appear here.")

        weak = weak_topics(store.get_attempts(int(profile["id"])), limit=3)
        if weak:
            with st.container(border=True):
                st.markdown("#### Focus suggestions")
                for item in weak:
                    topic = get_topic(item["topic_slug"])
                    if not topic:
                        continue
                    st.html(
                        f"""
                        <div style="padding:.45rem 0;border-bottom:1px solid #f0f1f7">
                          <div style="font-size:.78rem;font-weight:600;color:var(--lm-ink-2)">{esc(topic["title"])}</div>
                          <div style="font-size:.68rem;color:var(--lm-muted);margin-top:.1rem">{esc(format_percent(item["average"]))} recent average</div>
                        </div>
                        """
                    )
                    if st.button(
                        f"Practise {topic['title']}",
                        key=f"quiz_weak_{topic['slug']}",
                        width="stretch",
                    ):
                        _queue_setup(topic["subject"], topic["slug"])
                        st.rerun()
        else:
            st.html(
                """
                <div class="lm-card" style="padding:1rem 1.05rem">
                  <div class="lm-mini-label">Tip</div>
                  <div style="font-size:.78rem;line-height:1.6;color:var(--lm-muted)">
                    Start with a mixed quiz to get a baseline, then use the dashboard to choose
                    a focused topic for your next session.
                  </div>
                </div>
                """
            )


def _start_quiz(
    store: Store,
    profile: dict[str, Any],
    settings: AISettings,
    *,
    subject_slug: str,
    topic_slug: str,
    difficulty: str,
    count: int,
    use_ai: bool,
) -> None:
    source = "bank"
    notice = ""
    questions: list[dict[str, Any]] = []
    if use_ai and topic_slug != "mixed":
        try:
            with st.spinner("Drafting fresh questions and checking them…"):
                questions = generate_ai_quiz(settings, topic_slug, count)
            source = "ai"
        except (AIError, ValueError) as exc:
            notice = (
                "The AI quiz could not be generated, so a curated quiz was prepared "
                f"instead. {exc}"
            )
        except Exception:
            notice = (
                "The AI quiz could not be generated, so a curated quiz was prepared instead."
            )

    if not questions:
        try:
            questions = build_quiz(
                subject_slug,
                topic_slug,
                count=count,
                difficulty=difficulty,
            )
        except ValueError as exc:
            st.error(str(exc))
            return

    st.session_state.active_quiz = {
        "id": uuid4().hex,
        "subject": subject_slug,
        "topic": topic_slug,
        "questions": questions,
        "source": source,
        "started_at": utc_now_iso(),
        "notice": notice,
    }
    st.session_state.pop("quiz_result", None)
    st.rerun()


def _render_active_quiz(store: Store, profile: dict[str, Any]) -> None:
    quiz = st.session_state.active_quiz
    questions = quiz["questions"]
    subject_slug = quiz["subject"]
    topic_slug = quiz["topic"]
    page_header(
        "Practice quiz",
        "Focus mode",
        "Answer every question, then submit for instant feedback. Your result is saved automatically.",
    )

    head_left, head_right = st.columns([3, 1], vertical_alignment="center")
    with head_left:
        source_label = "AI-generated" if quiz.get("source") == "ai" else "Curated bank"
        st.html(
            f"""
            <div class="lm-topic-hero" style="--topic-color:{esc(get_subject(subject_slug)["color"])};--topic-soft:{esc(get_subject(subject_slug)["soft_color"])};--topic-border:{esc(get_subject(subject_slug)["soft_color"])};--topic-glow:{esc(get_subject(subject_slug)["soft_color"])};padding:1.2rem 1.35rem;margin-bottom:.6rem">
              <div class="lm-topic-kicker">{esc(get_subject(subject_slug)["icon"])} {esc(get_subject(subject_slug)["name"])}</div>
              <h1 style="font-size:1.55rem">{esc(_topic_label(topic_slug))}</h1>
              <div class="lm-topic-meta">
                <span class="lm-pill">{len(questions)} questions</span>
                <span class="lm-pill">{esc(source_label)}</span>
                <span class="lm-pill">Started {esc(relative_time(quiz["started_at"]))}</span>
              </div>
            </div>
            """
        )
    with head_right:
        if st.button("Exit quiz", width="stretch", key="quiz_exit"):
            st.session_state.pop("active_quiz", None)
            st.rerun()

    if quiz.get("notice"):
        st.warning(quiz["notice"])
    if quiz.get("source") == "ai":
        st.info(
            "These questions were drafted by AI from the curated notes and validated for format. "
            "If anything looks off, trust your study notes and mention it in your project report.",
            icon="✨",
        )

    form_key = f"quiz_form_{quiz['id']}"
    answer_keys = [f"quiz_answer_{quiz['id']}_{index}" for index in range(len(questions))]
    with st.form(form_key):
        for index, question in enumerate(questions):
            topic = get_topic(question.get("topic", topic_slug))
            topic_hint = (
                f" · {topic['title']}" if topic and topic_slug == "mixed" else ""
            )
            with st.container(border=True):
                st.html(
                    f"""
                    <div class="lm-question-head">
                      <div class="lm-question-number">{index + 1}</div>
                      <div class="lm-question-text">{esc(question["question"])}</div>
                    </div>
                    <div class="lm-question-topic">{esc(topic_hint.lstrip(" · ")) if topic_hint else ""}</div>
                    """
                )
                options = list(question["options"])
                st.radio(
                    "Select an answer",
                    options=list(range(4)),
                    format_func=lambda choice, opts=options: (
                        f"{'ABCD'[choice]}. {opts[choice]}"
                    ),
                    index=None,
                    key=answer_keys[index],
                    label_visibility="collapsed",
                )

        submitted = st.form_submit_button(
            "Submit answers",
            type="primary",
            width="stretch",
        )

    if submitted:
        answers = [st.session_state.get(key) for key in answer_keys]
        if any(answer is None for answer in answers):
            st.error("Please answer every question before submitting.")
            return
        try:
            result = score_quiz(questions, answers)
            started = datetime.fromisoformat(quiz["started_at"].replace("Z", "+00:00"))
            if started.tzinfo is None:
                started = started.replace(tzinfo=timezone.utc)
            duration = int((datetime.now(timezone.utc) - started).total_seconds())
            attempt = store.record_attempt(
                int(profile["id"]),
                subject_slug,
                topic_slug,
                questions,
                answers,
                source=quiz.get("source", "bank"),
                duration_seconds=duration,
            )
        except Exception as exc:
            st.error(f"Your quiz could not be saved. {exc}")
            return

        st.session_state.quiz_result = {
            "attempt_id": attempt["id"],
            "subject": subject_slug,
            "topic": topic_slug,
            "score": result["score"],
            "total": result["total"],
            "percent": result["percent"],
            "answers": result["answers"],
            "source": quiz.get("source", "bank"),
            "duration_seconds": duration,
            "created_at": attempt["created_at"],
            "notice": quiz.get("notice", ""),
        }
        st.session_state.pop("active_quiz", None)
        for key in answer_keys:
            st.session_state.pop(key, None)
        st.rerun()


def _render_result(store: Store, profile: dict[str, Any]) -> None:
    result = st.session_state.quiz_result
    percent = float(result["percent"])
    subject_slug = result["subject"]
    topic_slug = result["topic"]
    subject = get_subject(subject_slug)
    label = _topic_label(topic_slug)

    if percent >= 80:
        title = "Excellent work."
        copy = (
            "You have a strong grasp of this topic. Keep it warm with a short review in a "
            "few days, and try a mixed quiz to connect it with other ideas."
        )
    elif percent >= 60:
        title = "Solid progress."
        copy = (
            "You are getting the core ideas. Review the questions you missed, then retake "
            "the quiz while the explanations are fresh."
        )
    else:
        title = "This is useful information."
        copy = (
            "A low score is a starting point, not a verdict. Read the notes for the topics "
            "you missed, then retake this quiz — your dashboard will track the improvement."
        )

    page_header("Practice quiz", "Result and review", "Every answer is saved so your dashboard can adapt to you.")

    st.html(
        f"""
        <div class="lm-result-hero">
          {score_ring(percent)}
          <div class="lm-result-copy">
            <div class="lm-quiz-meta">
              {badge(subject["name"] if subject else "Subject", "primary")}
              {badge(label, "muted")}
              {badge("AI-generated" if result.get("source") == "ai" else "Curated bank", "teal")}
            </div>
            <h2>{esc(title)}</h2>
            <p>{esc(copy)}</p>
            <div class="lm-result-meta">
              <span class="lm-pill lm-pill-primary">{result["score"]} / {result["total"]} correct</span>
              <span class="lm-pill lm-pill-muted">{esc(format_duration(result.get("duration_seconds")))}</span>
              <span class="lm-pill lm-pill-muted">Saved to dashboard</span>
            </div>
          </div>
        </div>
        """
    )

    wrong_topics: list[str] = []
    for answer in result["answers"]:
        if not answer["is_correct"]:
            slug = answer.get("topic_slug") or topic_slug
            if slug not in TOPICS:
                continue
            if slug not in wrong_topics:
                wrong_topics.append(slug)

    action_cols = st.columns([1.2, 1.2, 1.6], gap="small")
    if action_cols[0].button(
        "Take another quiz",
        type="primary",
        width="stretch",
        key="result_another",
    ):
        st.session_state.pop("quiz_result", None)
        st.rerun()
    if action_cols[1].button(
        "View dashboard",
        width="stretch",
        key="result_dashboard",
    ):
        st.session_state.active_page = "dashboard"
        st.rerun()

    if wrong_topics:
        section_title("What to review next", "The questions you missed point to these topics.")
        columns = st.columns(min(len(wrong_topics), 3), gap="medium")
        for index, slug in enumerate(wrong_topics[:3]):
            topic = get_topic(slug)
            if not topic:
                continue
            with columns[index % len(columns)]:
                with st.container(border=True):
                    st.html(
                        f"""
                        <div class="lm-mini-label">{esc(subject_name_for_topic(slug))}</div>
                        <div style="font-size:.9rem;font-weight:700;margin-bottom:.25rem">{esc(topic["title"])}</div>
                        <div style="font-size:.73rem;line-height:1.5;color:var(--lm-muted)">{esc(topic["summary"])}</div>
                        """
                    )
                    if st.button(
                        "Review notes",
                        width="stretch",
                        key=f"result_notes_{slug}",
                    ):
                        st.session_state.resource_subject = topic["subject"]
                        st.session_state.resource_topic = slug
                        st.session_state.active_page = "resources"
                        st.rerun()
                    if st.button(
                        "Retake topic",
                        width="stretch",
                        key=f"result_retake_{slug}",
                    ):
                        _queue_setup(topic["subject"], slug)
                        st.session_state.pop("quiz_result", None)
                        st.rerun()
    else:
        st.html(
            """
            <div class="lm-insight-card" style="margin:1rem 0">
              <h3>Full marks — nicely done</h3>
              <p>Try a mixed quiz or a harder difficulty to check that the understanding transfers to new questions.</p>
            </div>
            """
        )

    section_title("Answer review", "Open a question to see the correct answer and the reasoning.")
    for index, answer in enumerate(result["answers"], start=1):
        if answer["is_correct"]:
            mark = "✓ Correct"
        elif answer["chosen_index"] is None:
            mark = "— Not answered"
        else:
            mark = "✕ Incorrect"
        with st.expander(f"Question {index} · {mark}", expanded=not answer["is_correct"]):
            chosen = (
                f"{'ABCD'[answer['chosen_index']]}. {answer['options'][answer['chosen_index']]}"
                if answer["chosen_index"] is not None
                else "Not answered"
            )
            correct = f"{'ABCD'[answer['correct_index']]}. {answer['options'][answer['correct_index']]}"
            st.html(
                f"""
                <div class="lm-review-row">
                  <div class="lm-review-icon {"lm-review-correct" if answer["is_correct"] else "lm-review-wrong"}">{"✓" if answer["is_correct"] else "✕"}</div>
                  <div style="flex:1">
                    <div class="lm-review-question">{esc(answer["question"])}</div>
                    <div class="lm-review-answer"><strong>Your answer:</strong> {esc(chosen)}</div>
                    <div class="lm-review-answer"><strong>Correct answer:</strong> {esc(correct)}</div>
                    <div class="lm-review-explain">{esc(answer["explanation"])}</div>
                  </div>
                </div>
                """
            )

    if result.get("notice"):
        st.caption(result["notice"])


def subject_name_for_topic(topic_slug: str) -> str:
    topic = get_topic(topic_slug)
    if not topic:
        return "General"
    subject = SUBJECTS.get(topic["subject"])
    return subject["name"] if subject else "General"


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    # Apply queued setup (from another page) before widgets are created.
    if "quiz_setup_subject" in st.session_state:
        st.session_state.quiz_subject = st.session_state.pop("quiz_setup_subject")
    if "quiz_setup_topic" in st.session_state:
        st.session_state.quiz_topic = st.session_state.pop("quiz_setup_topic")

    if "quiz_result" in st.session_state:
        _render_result(store, profile)
        return
    if "active_quiz" in st.session_state:
        _render_active_quiz(store, profile)
        return
    _render_setup(store, profile, settings)
