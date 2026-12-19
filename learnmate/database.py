"""SQLite persistence for LearnMate AI."""

from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Sequence

from .content import LEVELS, SUBJECTS

SCHEMA = """
CREATE TABLE IF NOT EXISTS profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL COLLATE NOCASE UNIQUE,
    level TEXT NOT NULL DEFAULT 'College',
    goal TEXT NOT NULL DEFAULT '',
    is_demo INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS profile_subjects (
    profile_id INTEGER NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    subject_slug TEXT NOT NULL,
    PRIMARY KEY (profile_id, subject_slug)
);

CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id INTEGER NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    subject_slug TEXT NOT NULL,
    topic_slug TEXT NOT NULL,
    score INTEGER NOT NULL,
    total INTEGER NOT NULL,
    percent REAL NOT NULL,
    source TEXT NOT NULL DEFAULT 'bank',
    duration_seconds INTEGER,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS attempt_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id INTEGER NOT NULL REFERENCES attempts(id) ON DELETE CASCADE,
    topic_slug TEXT NOT NULL,
    question TEXT NOT NULL,
    options_json TEXT NOT NULL,
    correct_index INTEGER NOT NULL,
    chosen_index INTEGER,
    explanation TEXT NOT NULL,
    is_correct INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS chat_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id INTEGER NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    topic_slug TEXT,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_attempts_profile_date
    ON attempts(profile_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_chat_profile_date
    ON chat_messages(profile_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_answers_attempt
    ON attempt_answers(attempt_id);
"""


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def local_days_ago_iso(days: int, hour: int = 10, minute: int = 0) -> str:
    """A timestamp that lands on the intended local calendar day."""
    local = datetime.now().astimezone() - timedelta(days=days)
    local = local.replace(hour=hour, minute=minute, second=0, microsecond=0)
    return local.astimezone(timezone.utc).isoformat(timespec="seconds")


def _normalise_name(name: str) -> str:
    return " ".join(name.strip().split())


def _clean_subjects(subjects: Sequence[str]) -> list[str]:
    seen: list[str] = []
    for slug in subjects:
        if slug in SUBJECTS and slug not in seen:
            seen.append(slug)
    return seen


class Store:
    """Small repository layer with one connection per operation.

    Opening a fresh connection per call keeps the class safe for Streamlit's
    multi-threaded script runner and for parallel test execution.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Connection helpers
    # ------------------------------------------------------------------
    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.path, timeout=15)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize(self, seed_demo: bool = True) -> None:
        with self._connect() as conn:
            conn.execute("PRAGMA journal_mode = WAL")
            conn.executescript(SCHEMA)
        if seed_demo:
            self.seed_demo()

    # ------------------------------------------------------------------
    # Profiles
    # ------------------------------------------------------------------
    def create_profile(
        self,
        name: str,
        level: str = "College",
        goal: str = "",
        subjects: Sequence[str] | None = None,
        is_demo: bool = False,
    ) -> dict[str, Any]:
        clean_name = _normalise_name(name)
        if not 2 <= len(clean_name) <= 40:
            raise ValueError("Please enter a name between 2 and 40 characters.")
        level = level if level in LEVELS else "College"
        clean_goal = goal.strip()[:200]
        clean_subjects = _clean_subjects(subjects or [])
        if not clean_subjects:
            raise ValueError("Choose at least one subject.")

        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    "INSERT INTO profiles (name, level, goal, is_demo, created_at) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (clean_name, level, clean_goal, int(is_demo), utc_now_iso()),
                )
                profile_id = int(cursor.lastrowid)
                conn.executemany(
                    "INSERT INTO profile_subjects (profile_id, subject_slug) VALUES (?, ?)",
                    [(profile_id, slug) for slug in clean_subjects],
                )
        except sqlite3.IntegrityError as exc:
            raise ValueError(
                "A learner profile with that name already exists. "
                "Pick it from the list or choose a different name."
            ) from exc

        profile = self.get_profile(profile_id)
        assert profile is not None
        return profile

    def get_profile(self, profile_id: int) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM profiles WHERE id = ?", (profile_id,)
            ).fetchone()
            if row is None:
                return None
            subjects = conn.execute(
                "SELECT subject_slug FROM profile_subjects WHERE profile_id = ? "
                "ORDER BY rowid",
                (profile_id,),
            ).fetchall()
        profile = dict(row)
        profile["is_demo"] = bool(profile["is_demo"])
        profile["subjects"] = [r["subject_slug"] for r in subjects]
        return profile

    def list_profiles(self, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM profiles ORDER BY is_demo DESC, created_at ASC LIMIT ?",
                (limit,),
            ).fetchall()
            profiles: list[dict[str, Any]] = []
            for row in rows:
                subjects = conn.execute(
                    "SELECT subject_slug FROM profile_subjects WHERE profile_id = ? "
                    "ORDER BY rowid",
                    (row["id"],),
                ).fetchall()
                item = dict(row)
                item["is_demo"] = bool(item["is_demo"])
                item["subjects"] = [s["subject_slug"] for s in subjects]
                profiles.append(item)
        return profiles

    def update_profile(
        self,
        profile_id: int,
        *,
        level: str | None = None,
        goal: str | None = None,
        subjects: Sequence[str] | None = None,
    ) -> dict[str, Any] | None:
        existing = self.get_profile(profile_id)
        if existing is None:
            return None
        new_level = level if level in LEVELS else existing["level"]
        new_goal = existing["goal"] if goal is None else goal.strip()[:200]
        new_subjects = (
            _clean_subjects(subjects) if subjects is not None else existing["subjects"]
        )
        if not new_subjects:
            raise ValueError("Choose at least one subject.")
        with self._connect() as conn:
            conn.execute(
                "UPDATE profiles SET level = ?, goal = ? WHERE id = ?",
                (new_level, new_goal, profile_id),
            )
            conn.execute(
                "DELETE FROM profile_subjects WHERE profile_id = ?", (profile_id,)
            )
            conn.executemany(
                "INSERT INTO profile_subjects (profile_id, subject_slug) VALUES (?, ?)",
                [(profile_id, slug) for slug in new_subjects],
            )
        return self.get_profile(profile_id)

    def profile_exists(self, name: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM profiles WHERE name = ?", (_normalise_name(name),)
            ).fetchone()
        return row is not None

    # ------------------------------------------------------------------
    # Quiz attempts
    # ------------------------------------------------------------------
    def record_attempt(
        self,
        profile_id: int,
        subject_slug: str,
        topic_slug: str,
        questions: Sequence[dict[str, Any]],
        answers: Sequence[int | None],
        *,
        source: str = "bank",
        duration_seconds: int | None = None,
    ) -> dict[str, Any]:
        if not questions:
            raise ValueError("A quiz needs at least one question.")
        if len(answers) != len(questions):
            raise ValueError("The number of answers must match the number of questions.")
        if source not in {"bank", "ai"}:
            source = "bank"

        rows: list[tuple[Any, ...]] = []
        score = 0
        for question, chosen in zip(questions, answers):
            correct = int(question["answer"])
            is_correct = chosen is not None and int(chosen) == correct
            if is_correct:
                score += 1
            rows.append(
                (
                    question.get("topic", topic_slug),
                    str(question["question"]),
                    json.dumps(list(question["options"]), ensure_ascii=False),
                    correct,
                    None if chosen is None else int(chosen),
                    str(question.get("explanation", "")),
                    int(is_correct),
                )
            )

        total = len(questions)
        percent = round(score / total * 100, 1)
        duration = None
        if duration_seconds is not None:
            duration = max(0, min(int(duration_seconds), 24 * 3600))
        created_at = utc_now_iso()

        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO attempts "
                "(profile_id, subject_slug, topic_slug, score, total, percent, source, "
                "duration_seconds, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    profile_id,
                    subject_slug,
                    topic_slug,
                    score,
                    total,
                    percent,
                    source,
                    duration,
                    created_at,
                ),
            )
            attempt_id = int(cursor.lastrowid)
            conn.executemany(
                "INSERT INTO attempt_answers "
                "(attempt_id, topic_slug, question, options_json, correct_index, "
                "chosen_index, explanation, is_correct) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [(attempt_id, *row) for row in rows],
            )

        return {
            "id": attempt_id,
            "profile_id": profile_id,
            "subject_slug": subject_slug,
            "topic_slug": topic_slug,
            "score": score,
            "total": total,
            "percent": percent,
            "source": source,
            "duration_seconds": duration,
            "created_at": created_at,
        }

    def _insert_seed_attempt(
        self,
        profile_id: int,
        subject_slug: str,
        topic_slug: str,
        score: int,
        total: int,
        created_at: str,
        duration_seconds: int,
    ) -> None:
        percent = round(score / total * 100, 1)
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO attempts "
                "(profile_id, subject_slug, topic_slug, score, total, percent, source, "
                "duration_seconds, created_at) VALUES (?, ?, ?, ?, ?, ?, 'bank', ?, ?)",
                (
                    profile_id,
                    subject_slug,
                    topic_slug,
                    score,
                    total,
                    percent,
                    duration_seconds,
                    created_at,
                ),
            )

    def get_attempts(
        self, profile_id: int, limit: int | None = None
    ) -> list[dict[str, Any]]:
        query = (
            "SELECT * FROM attempts WHERE profile_id = ? "
            "ORDER BY created_at DESC, id DESC"
        )
        params: list[Any] = [profile_id]
        if limit is not None:
            query += " LIMIT ?"
            params.append(int(limit))
        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    def get_attempt(self, attempt_id: int) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM attempts WHERE id = ?", (attempt_id,)
            ).fetchone()
            if row is None:
                return None
            answer_rows = conn.execute(
                "SELECT * FROM attempt_answers WHERE attempt_id = ? ORDER BY id",
                (attempt_id,),
            ).fetchall()
        attempt = dict(row)
        answers = []
        for item in answer_rows:
            answer = dict(item)
            answer["options"] = json.loads(answer.pop("options_json"))
            answer["is_correct"] = bool(answer["is_correct"])
            answers.append(answer)
        attempt["answers"] = answers
        return attempt

    # ------------------------------------------------------------------
    # Chat
    # ------------------------------------------------------------------
    def add_chat_message(
        self,
        profile_id: int,
        role: str,
        content: str,
        topic_slug: str | None = None,
        created_at: str | None = None,
    ) -> int:
        if role not in {"user", "assistant"}:
            raise ValueError("Chat role must be 'user' or 'assistant'.")
        content = content.strip()
        if not content:
            raise ValueError("Chat message cannot be empty.")
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO chat_messages "
                "(profile_id, role, content, topic_slug, created_at) VALUES (?, ?, ?, ?, ?)",
                (
                    profile_id,
                    role,
                    content[:12000],
                    topic_slug,
                    created_at or utc_now_iso(),
                ),
            )
            return int(cursor.lastrowid)

    def get_chat_messages(
        self, profile_id: int, limit: int = 50
    ) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM (SELECT * FROM chat_messages WHERE profile_id = ? "
                "ORDER BY created_at DESC, id DESC LIMIT ?) ORDER BY created_at ASC, id ASC",
                (profile_id, int(limit)),
            ).fetchall()
        return [dict(row) for row in rows]

    def clear_chat(self, profile_id: int) -> None:
        with self._connect() as conn:
            conn.execute(
                "DELETE FROM chat_messages WHERE profile_id = ?", (profile_id,)
            )

    # ------------------------------------------------------------------
    # Demo data
    # ------------------------------------------------------------------
    def seed_demo(self) -> None:
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT id FROM profiles WHERE is_demo = 1 LIMIT 1"
            ).fetchone()
        if existing is not None:
            return

        demo = self.create_profile(
            name="Demo Student",
            level="College",
            goal="Build strong foundations in physics and mathematics.",
            subjects=["mathematics", "physics", "computer-science", "english"],
            is_demo=True,
        )
        demo_id = int(demo["id"])
        demo_attempts = [
            ("mathematics", "linear-equations", 4, 5, 9, 260),
            ("mathematics", "probability-basics", 2, 5, 7, 300),
            ("physics", "newtons-laws", 3, 5, 6, 280),
            ("physics", "light-optics", 2, 5, 4, 320),
            ("computer-science", "python-basics", 4, 5, 3, 240),
            ("english", "tenses", 3, 5, 2, 220),
            ("mathematics", "geometry-basics", 5, 5, 1, 210),
        ]
        for subject, topic, score, total, days, duration in demo_attempts:
            self._insert_seed_attempt(
                demo_id,
                subject,
                topic,
                score,
                total,
                local_days_ago_iso(days, hour=10 + (days % 5)),
                duration,
            )

        messages = [
            (
                "user",
                "Can you explain Newton's first law with an everyday example?",
                "newtons-laws",
            ),
            (
                "assistant",
                (
                    "**Newton's first law** says an object keeps doing what it is already "
                    "doing unless a net force acts on it. That property is called *inertia*.\n\n"
                    "**Everyday example:** when a bus brakes suddenly, your body keeps "
                    "moving forward. The bus slows down, but no forward force has acted on "
                    "you yet — so you lurch ahead until the seatbelt or your muscles supply "
                    "a force.\n\n"
                    "**Try this:** place a book on a table and give it a quick push. It "
                    "moves, then friction slows it to a stop. Friction is the net force "
                    "changing its motion.\n\n"
                    "Want a simpler explanation or a 3-question practice quiz?"
                ),
                "newtons-laws",
            ),
            (
                "user",
                "What should I revise next?",
                None,
            ),
            (
                "assistant",
                (
                    "Your recent practice points to two priorities:\n\n"
                    "1. **Light & Optics (40%)** — revisit reflection and refraction, then "
                    "retry the quiz.\n"
                    "2. **Probability (40%)** — practise writing the sample space before "
                    "calculating.\n\n"
                    "Geometry is your strongest topic at 100%, so keep it warm with a quick "
                    "review later this week. I can build a practice quiz for either weak "
                    "topic whenever you are ready."
                ),
                None,
            ),
        ]
        for role, content, topic in messages:
            self.add_chat_message(
                demo_id,
                role,
                content,
                topic,
                created_at=local_days_ago_iso(0, hour=9, minute=5 + messages.index(
                    (role, content, topic)
                ) * 4),
            )
