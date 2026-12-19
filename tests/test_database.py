from __future__ import annotations

from learnmate.database import Store


def test_create_and_read_profile(store: Store) -> None:
    profile = store.create_profile(
        "  Riya   Sharma ",
        level="School",
        goal="Improve maths",
        subjects=["mathematics", "physics", "mathematics"],
    )
    assert profile["name"] == "Riya Sharma"
    assert profile["level"] == "School"
    assert profile["subjects"] == ["mathematics", "physics"]
    assert store.get_profile(profile["id"])["goal"] == "Improve maths"


def test_duplicate_profile_is_rejected(store: Store) -> None:
    store.create_profile("Aarav", subjects=["mathematics"])
    try:
        store.create_profile("aarav", subjects=["physics"])
    except ValueError as exc:
        assert "already exists" in str(exc)
    else:
        raise AssertionError("Duplicate profile should raise ValueError")


def test_profile_requires_subject(store: Store) -> None:
    try:
        store.create_profile("No Subject", subjects=[])
    except ValueError:
        pass
    else:
        raise AssertionError("A profile without subjects should be rejected")


def test_update_profile(store: Store) -> None:
    profile = store.create_profile("Maya", subjects=["mathematics"])
    updated = store.update_profile(
        profile["id"],
        level="Exam preparation",
        goal="Score 90",
        subjects=["english", "biology"],
    )
    assert updated is not None
    assert updated["level"] == "Exam preparation"
    assert updated["subjects"] == ["english", "biology"]
    assert updated["goal"] == "Score 90"


def test_record_attempt_and_review(store: Store) -> None:
    profile = store.create_profile("Kabir", subjects=["computer-science"])
    questions = [
        {
            "topic": "python-basics",
            "question": "What is 2 + 2?",
            "options": ["3", "4", "5", "6"],
            "answer": 1,
            "explanation": "2 + 2 = 4.",
        },
        {
            "topic": "python-basics",
            "question": "What is len('abc')?",
            "options": ["2", "3", "4", "5"],
            "answer": 1,
            "explanation": "The string has three characters.",
        },
    ]
    attempt = store.record_attempt(
        profile["id"],
        "computer-science",
        "python-basics",
        questions,
        [1, 0],
        duration_seconds=42,
    )
    assert attempt["score"] == 1
    assert attempt["total"] == 2
    assert attempt["percent"] == 50.0

    saved = store.get_attempt(attempt["id"])
    assert saved is not None
    assert saved["answers"][0]["is_correct"] is True
    assert saved["answers"][1]["is_correct"] is False
    assert saved["answers"][1]["options"] == ["2", "3", "4", "5"]


def test_attempt_validation(store: Store) -> None:
    profile = store.create_profile("Neel", subjects=["mathematics"])
    questions = [
        {
            "topic": "linear-equations",
            "question": "x?",
            "options": ["1", "2", "3", "4"],
            "answer": 0,
            "explanation": "x is 1.",
        }
    ]
    try:
        store.record_attempt(
            profile["id"], "mathematics", "linear-equations", questions, []
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Mismatched answer count should be rejected")


def test_chat_persistence_and_clear(store: Store) -> None:
    profile = store.create_profile("Tara", subjects=["biology"])
    store.add_chat_message(profile["id"], "user", "What is a cell?")
    store.add_chat_message(profile["id"], "assistant", "A cell is the basic unit of life.")
    messages = store.get_chat_messages(profile["id"])
    assert [message["role"] for message in messages] == ["user", "assistant"]
    store.clear_chat(profile["id"])
    assert store.get_chat_messages(profile["id"]) == []


def test_demo_profile_is_seeded_once(demo_store: Store) -> None:
    profiles = demo_store.list_profiles()
    assert len(profiles) == 1
    demo = profiles[0]
    assert demo["is_demo"] is True
    assert demo["name"] == "Demo Student"
    attempts = demo_store.get_attempts(demo["id"])
    assert len(attempts) == 7
    messages = demo_store.get_chat_messages(demo["id"])
    assert len(messages) == 4
