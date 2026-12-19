from __future__ import annotations

from datetime import datetime, timedelta, timezone

from learnmate.database import local_days_ago_iso
from learnmate.progress import (
    build_mastery,
    get_streak,
    quiz_trend,
    recommendations,
    summary,
    weak_topics,
)


def _attempt(
    topic: str,
    subject: str,
    percent: float,
    *,
    attempt_id: int,
    days_ago: int = 0,
) -> dict:
    return {
        "id": attempt_id,
        "topic_slug": topic,
        "subject_slug": subject,
        "percent": percent,
        "created_at": local_days_ago_iso(days_ago, hour=10),
        "duration_seconds": 120,
        "total": 5,
        "score": round(percent / 20),
    }


def test_mastery_uses_last_three_attempts() -> None:
    attempts = [
        _attempt("linear-equations", "mathematics", 20, attempt_id=1, days_ago=4),
        _attempt("linear-equations", "mathematics", 60, attempt_id=2, days_ago=3),
        _attempt("linear-equations", "mathematics", 80, attempt_id=3, days_ago=2),
        _attempt("linear-equations", "mathematics", 100, attempt_id=4, days_ago=1),
    ]
    mastery = build_mastery(attempts)["linear-equations"]
    assert mastery["average"] == 80.0  # 60, 80, 100
    assert mastery["last"] == 100.0
    assert mastery["best"] == 100.0
    assert mastery["attempts"] == 4


def test_mastery_ignores_mixed() -> None:
    attempts = [
        _attempt("mixed", "mathematics", 50, attempt_id=1),
        _attempt("geometry-basics", "mathematics", 90, attempt_id=2),
    ]
    mastery = build_mastery(attempts)
    assert "mixed" not in mastery
    assert "geometry-basics" in mastery


def test_recommendations_prioritize_weak_topics() -> None:
    profile = {"subjects": ["mathematics"]}
    attempts = [
        _attempt("probability-basics", "mathematics", 40, attempt_id=1),
        _attempt("geometry-basics", "mathematics", 95, attempt_id=2),
    ]
    recs = recommendations(profile, attempts, limit=3)
    assert recs[0]["topic_slug"] == "probability-basics"
    assert recs[0]["kind"] == "review"
    assert recs[1]["topic_slug"] == "linear-equations"
    assert recs[1]["kind"] == "explore"
    assert len(recs) == 3


def test_recommendations_for_new_profile() -> None:
    recs = recommendations({"subjects": ["biology"]}, [], limit=3)
    assert len(recs) == 3
    assert recs[0]["kind"] == "explore"
    assert recs[0]["subject"] == "biology"


def test_weak_topics() -> None:
    attempts = [
        _attempt("probability-basics", "mathematics", 40, attempt_id=1),
        _attempt("tenses", "english", 55, attempt_id=2),
        _attempt("geometry-basics", "mathematics", 90, attempt_id=3),
    ]
    weak = weak_topics(attempts)
    assert [item["topic_slug"] for item in weak] == ["probability-basics", "tenses"]
    assert all(item["average"] < 60 for item in weak)


def test_streak_counts_consecutive_days() -> None:
    attempts = [
        _attempt("linear-equations", "mathematics", 80, attempt_id=1, days_ago=1),
        _attempt("geometry-basics", "mathematics", 80, attempt_id=2, days_ago=2),
        _attempt("probability-basics", "mathematics", 80, attempt_id=3, days_ago=3),
    ]
    chats = [{"role": "user", "created_at": local_days_ago_iso(0, hour=9)}]
    assert get_streak(attempts, chats) == 4
    assert summary(attempts, chats)["streak"] == 4


def test_streak_zero_after_gap() -> None:
    attempts = [
        _attempt("linear-equations", "mathematics", 80, attempt_id=1, days_ago=3),
    ]
    assert get_streak(attempts, []) == 0


def test_summary_calculates_recent_average() -> None:
    attempts = [
        _attempt("linear-equations", "mathematics", 100, attempt_id=1, days_ago=0),
        _attempt("geometry-basics", "mathematics", 50, attempt_id=2, days_ago=1),
    ]
    stats = summary(attempts, [])
    assert stats["quizzes"] == 2
    assert stats["recent_average"] == 75.0
    assert stats["best"] == 100.0
    assert stats["topics_practiced"] == 2
    assert stats["questions_answered"] == 10


def test_quiz_trend_is_chronological() -> None:
    attempts = [
        _attempt("linear-equations", "mathematics", 20, attempt_id=1, days_ago=2),
        _attempt("geometry-basics", "mathematics", 80, attempt_id=2, days_ago=1),
    ]
    trend = quiz_trend(attempts)
    assert [point["percent"] for point in trend] == [20.0, 80.0]
