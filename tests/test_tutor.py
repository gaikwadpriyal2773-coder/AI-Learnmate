from __future__ import annotations

from learnmate.ai import AIError, AISettings
from learnmate.tutor import guided_answer, respond, retrieve_topic


def test_retrieve_topics_from_natural_questions() -> None:
    assert retrieve_topic("How do I solve a linear equation?") == "linear-equations"
    assert retrieve_topic("Explain photosynthesis in plants") == "photosynthesis"
    assert retrieve_topic("What is a primary key in SQL?") == "sql-basics"
    assert retrieve_topic("What is inertia?") == "newtons-laws"


def test_retrieve_respects_explicit_topic() -> None:
    assert retrieve_topic("Tell me anything", topic_slug="probability-basics") == "probability-basics"


def test_guided_topic_answer() -> None:
    profile = {"name": "Riya", "level": "School", "subjects": ["mathematics"]}
    reply = guided_answer("Explain linear equations simply", profile)
    assert reply.mode == "guided"
    assert reply.topic_slug == "linear-equations"
    assert "simpler" in reply.content.lower() or "see-saw" in reply.content.lower()
    assert reply.suggestions


def test_guided_study_advice() -> None:
    profile = {"name": "Aarav", "level": "College", "subjects": ["physics"]}
    reply = guided_answer("How should I revise for my exams?", profile)
    assert "study" in reply.content.lower()
    assert reply.mode == "guided"


def test_guided_greeting_uses_name() -> None:
    reply = guided_answer("hello", {"name": "Maya Patel", "level": "School"})
    assert "Maya" in reply.content


def test_guided_unknown_question() -> None:
    reply = guided_answer("What is quantum chromodynamics?", {"name": "Sam", "level": "College"})
    assert reply.mode == "guided"
    assert "could not" in reply.content.lower() or "curated" in reply.content.lower()


def test_live_answer_uses_provider(monkeypatch) -> None:
    settings = AISettings(api_key="test-key", model="test-model")
    monkeypatch.setattr(
        "learnmate.tutor.chat_completion",
        lambda *args, **kwargs: "### A live answer\n\nHere is the explanation.",
    )
    reply = respond(
        "What is photosynthesis?",
        {"name": "Sam", "level": "College", "subjects": ["biology"]},
        [],
        settings,
    )
    assert reply.mode == "live"
    assert reply.topic_slug == "photosynthesis"
    assert "live answer" in reply.content.lower()


def test_ai_failure_falls_back(monkeypatch) -> None:
    settings = AISettings(api_key="bad", model="test-model")

    def boom(*args, **kwargs):
        raise AIError("provider unavailable")

    monkeypatch.setattr("learnmate.tutor.chat_completion", boom)
    reply = respond(
        "Explain Ohm's law",
        {"name": "Sam", "level": "School", "subjects": ["physics"]},
        [],
        settings,
    )
    assert reply.mode == "guided"
    assert reply.topic_slug == "ohm-law"
    assert reply.warning and "provider unavailable" in reply.warning
