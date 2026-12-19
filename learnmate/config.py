"""Application configuration and small shared helpers."""

from __future__ import annotations

import os
from pathlib import Path

APP_NAME = "LearnMate AI"
APP_TAGLINE = "Adaptive AI Study Companion"
APP_ICON = "📘"
VERSION = "2.0.0"
SDG_LABEL = "SDG 4 · Quality Education"

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
STYLE_PATH = ASSETS_DIR / "style.css"

DEFAULT_DB_PATH = DATA_DIR / "learnmate.db"

AI_DEFAULT_BASE_URL = "https://api.openai.com/v1"
AI_DEFAULT_MODEL = "gpt-4o-mini"

NAV_PAGES: list[dict[str, str]] = [
    {"key": "home", "label": "Home", "icon": ":material/home:"},
    {"key": "tutor", "label": "AI Tutor", "icon": ":material/forum:"},
    {"key": "subjects", "label": "Subjects", "icon": ":material/menu_book:"},
    {"key": "resources", "label": "Resources", "icon": ":material/auto_stories:"},
    {"key": "quiz", "label": "Practice quiz", "icon": ":material/quiz:"},
    {"key": "dashboard", "label": "My progress", "icon": ":material/monitoring:"},
]

PAGE_KEYS = {page["key"] for page in NAV_PAGES}


def database_path() -> Path:
    override = os.getenv("LEARNMATE_DB_PATH", "").strip()
    if override:
        return Path(override).expanduser().resolve()
    return DEFAULT_DB_PATH


def get_setting(name: str, default: str | None = None) -> str | None:
    """Read an environment variable, then Streamlit secrets.

    Secrets are optional; importing Streamlit here is safe and keeps the
    precedence obvious. Errors are swallowed so a missing secrets file never
    prevents the app from starting.
    """
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st

        secret = st.secrets.get(name)  # type: ignore[union-attr]
        if secret:
            return str(secret)
    except Exception:
        pass
    return default
