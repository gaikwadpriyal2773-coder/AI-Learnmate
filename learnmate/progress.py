"""Learning analytics and personalized recommendations."""

from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from typing import Any, Iterable

from .content import SUBJECTS, TOPICS, subject_name, topics_for_subject, topic_name


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def local_date(value: str | None) -> date | None:
    parsed = parse_iso(value)
    return parsed.astimezone().date() if parsed else None


def format_percent(value: float | int | None) -> str:
    if value is None:
        return "—"
    return f"{round(float(value))}%"


def score_band(percent: float | int | None) -> tuple[str, str]:
    """Return (label, tone) for a score."""
    if percent is None:
        return ("Not started", "muted")
    value = float(percent)
    if value >= 80:
        return ("Strong", "success")
    if value >= 60:
        return ("Developing", "warning")
    return ("Needs practice", "danger")


def build_mastery(attempts: Iterable[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Topic mastery based on the three most recent attempts per topic."""
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for attempt in attempts:
        topic_slug = attempt.get("topic_slug")
        if topic_slug and topic_slug in TOPICS:
            grouped[topic_slug].append(attempt)

    mastery: dict[str, dict[str, Any]] = {}
    for topic_slug, rows in grouped.items():
        ordered = sorted(
            rows,
            key=lambda item: (item.get("created_at", ""), item.get("id", 0)),
            reverse=True,
        )
        recent = ordered[:3]
        average = sum(float(item["percent"]) for item in recent) / len(recent)
        mastery[topic_slug] = {
            "topic_slug": topic_slug,
            "subject": TOPICS[topic_slug]["subject"],
            "average": round(average, 1),
            "last": float(ordered[0]["percent"]),
            "best": max(float(item["percent"]) for item in rows),
            "attempts": len(rows),
            "last_at": ordered[0].get("created_at"),
        }
    return mastery


def subject_stats(attempts: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for attempt in attempts:
        if attempt.get("subject_slug") in SUBJECTS:
            grouped[attempt["subject_slug"]].append(attempt)

    stats: list[dict[str, Any]] = []
    for subject_slug in SUBJECTS:
        rows = grouped.get(subject_slug, [])
        if not rows:
            continue
        ordered = sorted(
            rows,
            key=lambda item: (item.get("created_at", ""), item.get("id", 0)),
            reverse=True,
        )
        recent = ordered[:3]
        average = sum(float(item["percent"]) for item in recent) / len(recent)
        stats.append(
            {
                "subject": subject_slug,
                "name": subject_name(subject_slug),
                "average": round(average, 1),
                "attempts": len(rows),
                "topics": len({row["topic_slug"] for row in rows if row.get("topic_slug") in TOPICS}),
                "last_at": ordered[0].get("created_at"),
            }
        )
    return stats


def get_streak(
    attempts: Iterable[dict[str, Any]], chats: Iterable[dict[str, Any]]
) -> int:
    active_dates: set[date] = set()
    for attempt in attempts:
        day = local_date(attempt.get("created_at"))
        if day:
            active_dates.add(day)
    for chat in chats:
        if chat.get("role") == "user":
            day = local_date(chat.get("created_at"))
            if day:
                active_dates.add(day)
    if not active_dates:
        return 0

    today = datetime.now().astimezone().date()
    cursor = today if today in active_dates else today - timedelta(days=1)
    if cursor not in active_dates:
        return 0
    streak = 0
    while cursor in active_dates:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def summary(
    attempts: Iterable[dict[str, Any]], chats: Iterable[dict[str, Any]]
) -> dict[str, Any]:
    attempt_list = list(attempts)
    chat_list = list(chats)
    ordered = sorted(
        attempt_list,
        key=lambda item: (item.get("created_at", ""), item.get("id", 0)),
        reverse=True,
    )
    recent = ordered[:5]
    recent_average = (
        sum(float(item["percent"]) for item in recent) / len(recent) if recent else 0.0
    )
    practiced_topics = {
        item["topic_slug"] for item in attempt_list if item.get("topic_slug") in TOPICS
    }
    total_seconds = sum(int(item.get("duration_seconds") or 0) for item in attempt_list)
    best = max((float(item["percent"]) for item in attempt_list), default=0.0)
    return {
        "recent_average": round(recent_average, 1),
        "quizzes": len(attempt_list),
        "topics_practiced": len(practiced_topics),
        "best": round(best, 1),
        "streak": get_streak(attempt_list, chat_list),
        "minutes": round(total_seconds / 60),
        "questions_answered": sum(int(item.get("total") or 0) for item in attempt_list),
    }


def recommendations(
    profile: dict[str, Any],
    attempts: Iterable[dict[str, Any]],
    limit: int = 3,
) -> list[dict[str, Any]]:
    """Rank weak, developing and unexplored topics for the learner."""
    mastery = build_mastery(attempts)
    selected = [slug for slug in profile.get("subjects", []) if slug in SUBJECTS]
    if not selected:
        selected = list(SUBJECTS)

    selected_set = set(selected)
    candidates: list[dict[str, Any]] = []

    weak = [
        item for item in mastery.values()
        if item["average"] < 60
    ]
    weak.sort(key=lambda item: (item["average"], item["last_at"] or ""))
    for item in weak:
        candidates.append(
            {
                "topic_slug": item["topic_slug"],
                "kind": "review",
                "priority": 1,
                "mastery": item["average"],
                "reason": (
                    f"Your recent average is {format_percent(item['average'])}. "
                    "A short review and a retake should lift this quickly."
                ),
            }
        )

    developing = [
        item for item in mastery.values()
        if 60 <= item["average"] < 80
    ]
    developing.sort(key=lambda item: (item["average"], item["last_at"] or ""))
    for item in developing:
        candidates.append(
            {
                "topic_slug": item["topic_slug"],
                "kind": "strengthen",
                "priority": 2,
                "mastery": item["average"],
                "reason": (
                    f"You are at {format_percent(item['average'])} here. "
                    "One focused practice round could move this into your strong zone."
                ),
            }
        )

    ordered_subjects = selected + [slug for slug in SUBJECTS if slug not in selected_set]
    for subject_slug in ordered_subjects:
        for topic in topics_for_subject(subject_slug):
            if topic["slug"] in mastery:
                continue
            candidates.append(
                {
                    "topic_slug": topic["slug"],
                    "kind": "explore",
                    "priority": 3 if subject_slug in selected_set else 4,
                    "mastery": None,
                    "reason": (
                        "A fresh topic in your learning plan. Build a baseline with "
                        "the 5-question quiz."
                        if subject_slug in selected_set
                        else "Explore a new subject and see how it feels."
                    ),
                }
            )

    if not candidates:
        for item in sorted(mastery.values(), key=lambda row: row["average"]):
            candidates.append(
                {
                    "topic_slug": item["topic_slug"],
                    "kind": "maintain",
                    "priority": 5,
                    "mastery": item["average"],
                    "reason": "Keep this topic sharp with a quick mixed review.",
                }
            )

    unique: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in sorted(candidates, key=lambda row: (row["priority"], row["mastery"] if row["mastery"] is not None else 999)):
        if item["topic_slug"] in seen:
            continue
        seen.add(item["topic_slug"])
        topic = TOPICS[item["topic_slug"]]
        item["title"] = topic["title"]
        item["subject"] = topic["subject"]
        item["summary"] = topic["summary"]
        item["minutes"] = topic["minutes"]
        unique.append(item)
        if len(unique) >= limit:
            break
    return unique


def weak_topics(attempts: Iterable[dict[str, Any]], limit: int = 5) -> list[dict[str, Any]]:
    mastery = build_mastery(attempts)
    rows = [item for item in mastery.values() if item["average"] < 60]
    rows.sort(key=lambda item: item["average"])
    return rows[:limit]


def recent_activity(
    attempts: Iterable[dict[str, Any]],
    chats: Iterable[dict[str, Any]],
    limit: int = 8,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for attempt in attempts:
        topic_slug = attempt.get("topic_slug", "")
        items.append(
            {
                "kind": "quiz",
                "title": f"{topic_name(topic_slug)} quiz",
                "detail": f"{attempt['score']}/{attempt['total']} correct · {format_percent(attempt['percent'])}",
                "created_at": attempt.get("created_at"),
                "subject": attempt.get("subject_slug"),
                "percent": attempt.get("percent"),
            }
        )
    for chat in chats:
        if chat.get("role") != "user":
            continue
        content = " ".join(str(chat.get("content", "")).split())
        if len(content) > 110:
            content = content[:107].rstrip() + "…"
        items.append(
            {
                "kind": "tutor",
                "title": "Asked the AI tutor",
                "detail": content,
                "created_at": chat.get("created_at"),
                "subject": TOPICS.get(chat.get("topic_slug") or "", {}).get("subject"),
                "percent": None,
            }
        )
    items.sort(key=lambda item: item.get("created_at") or "", reverse=True)
    return items[:limit]


def quiz_trend(attempts: Iterable[dict[str, Any]], limit: int = 12) -> list[dict[str, Any]]:
    ordered = sorted(
        attempts,
        key=lambda item: (item.get("created_at", ""), item.get("id", 0)),
    )
    ordered = ordered[-limit:]
    points: list[dict[str, Any]] = []
    for attempt in ordered:
        day = local_date(attempt.get("created_at"))
        points.append(
            {
                "label": day.strftime("%d %b") if day else "—",
                "percent": float(attempt["percent"]),
                "subject": subject_name(attempt.get("subject_slug", "")),
                "topic": topic_name(attempt.get("topic_slug", "")),
                "created_at": attempt.get("created_at"),
            }
        )
    return points


def daily_activity(
    attempts: Iterable[dict[str, Any]],
    chats: Iterable[dict[str, Any]],
    days: int = 14,
) -> list[dict[str, Any]]:
    """Count learning events per local day for the consistency chart."""
    counts: dict[date, int] = defaultdict(int)
    for attempt in attempts:
        day = local_date(attempt.get("created_at"))
        if day:
            counts[day] += 1
    for chat in chats:
        if chat.get("role") == "user":
            day = local_date(chat.get("created_at"))
            if day:
                counts[day] += 1
    today = datetime.now().astimezone().date()
    return [
        {
            "date": today - timedelta(days=offset),
            "label": (today - timedelta(days=offset)).strftime("%d %b"),
            "events": counts.get(today - timedelta(days=offset), 0),
        }
        for offset in range(days - 1, -1, -1)
    ]


def format_duration(seconds: int | None) -> str:
    if not seconds:
        return "—"
    seconds = int(seconds)
    minutes, remainder = divmod(seconds, 60)
    if minutes:
        return f"{minutes}m {remainder}s"
    return f"{remainder}s"


def relative_time(value: str | None) -> str:
    parsed = parse_iso(value)
    if parsed is None:
        return "—"
    local = parsed.astimezone()
    now = datetime.now().astimezone()
    delta = now - local
    if delta.total_seconds() < 60:
        return "Just now"
    if delta.total_seconds() < 3600:
        minutes = int(delta.total_seconds() // 60)
        return f"{minutes} min ago"
    if local.date() == now.date():
        return f"Today, {local.strftime('%H:%M')}"
    if local.date() == (now.date() - timedelta(days=1)):
        return f"Yesterday, {local.strftime('%H:%M')}"
    if delta.days < 7:
        return f"{delta.days} days ago"
    return local.strftime("%d %b %Y")
