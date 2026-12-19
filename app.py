"""LearnMate AI — Streamlit entry point."""

from __future__ import annotations

from typing import Any

import streamlit as st

from learnmate.ai import AI_DEFAULT_BASE_URL, AI_DEFAULT_MODEL, AISettings, environment_settings
from learnmate.config import (
    APP_ICON,
    APP_NAME,
    APP_TAGLINE,
    NAV_PAGES,
    PAGE_KEYS,
    SDG_LABEL,
    VERSION,
    database_path,
)
from learnmate.content import SUBJECTS, subject_name
from learnmate.database import Store
from learnmate.ui import avatar, esc, inject_css

st.set_page_config(
    page_title=f"{APP_NAME} · Personalized Learning Assistant",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()


@st.cache_resource(show_spinner=False)
def get_store() -> Store:
    store = Store(database_path())
    store.initialize(seed_demo=True)
    return store


def set_page(page: str) -> None:
    st.session_state.active_page = page


def switch_profile() -> None:
    st.session_state.profile_id = None
    st.session_state.active_page = "home"
    for key in (
        "tutor_subject",
        "tutor_topic",
        "pending_prompt",
        "active_quiz",
        "quiz_result",
        "quiz_setup_subject",
        "quiz_setup_topic",
        "quiz_subject",
        "quiz_topic",
        "quiz_use_ai",
        "resource_subject",
        "resource_topic",
        "last_tutor_topic",
        "tutor_warning",
        "subjects_mine_only",
    ):
        st.session_state.pop(key, None)


def effective_ai_settings(env: AISettings) -> AISettings:
    entered_key = str(st.session_state.get("ai_api_key", "") or "").strip()
    base_url = str(st.session_state.get("ai_base_url", "") or "").strip()
    model = str(st.session_state.get("ai_model", "") or "").strip()
    return AISettings(
        api_key=entered_key or env.api_key,
        base_url=base_url or env.base_url or AI_DEFAULT_BASE_URL,
        model=model or env.model or AI_DEFAULT_MODEL,
    )


def render_sidebar(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    env = environment_settings()
    if "ai_base_url" not in st.session_state:
        st.session_state.ai_base_url = env.base_url or AI_DEFAULT_BASE_URL
    if "ai_model" not in st.session_state:
        st.session_state.ai_model = env.model or AI_DEFAULT_MODEL

    with st.sidebar:
        st.html(
            f"""
            <div class="lm-logo">
              <div class="lm-logo-mark">✦</div>
              <div>
                <div class="lm-logo-name">{esc(APP_NAME)}</div>
                <div class="lm-logo-sub">{esc(APP_TAGLINE)}</div>
              </div>
            </div>
            """
        )

        subjects_html = "".join(
            f'<span class="lm-side-chip">{esc(SUBJECTS[slug]["icon"])} {esc(subject_name(slug))}</span>'
            for slug in profile.get("subjects", [])[:4]
            if slug in SUBJECTS
        )
        if len(profile.get("subjects", [])) > 4:
            subjects_html += f'<span class="lm-side-chip">+{len(profile["subjects"]) - 4}</span>'
        st.html(
            f"""
            <div class="lm-side-card">
              <div class="lm-side-profile">
                {avatar(profile["name"], 36)}
                <div style="flex:1;min-width:0">
                  <div class="lm-side-profile-name">{esc(profile["name"])}</div>
                  <div class="lm-side-profile-level">{esc(profile["level"])}{" · demo" if profile.get("is_demo") else ""}</div>
                </div>
              </div>
              <div class="lm-side-chips">{subjects_html}</div>
            </div>
            """
        )

        st.html('<div class="lm-sidebar-label">Learn</div>')
        active_page = st.session_state.get("active_page", "home")
        if active_page not in PAGE_KEYS:
            active_page = "home"
            st.session_state.active_page = "home"
        with st.container(key="nav"):
            for page in NAV_PAGES:
                st.button(
                    page["label"],
                    key=f"nav_{page['key']}",
                    icon=page["icon"],
                    type="primary" if page["key"] == active_page else "secondary",
                    width="stretch",
                    on_click=set_page,
                    args=(page["key"],),
                )

        st.html('<div class="lm-sidebar-label">AI engine</div>')
        with st.expander("AI settings", expanded=False):
            key_placeholder = (
                "Server key detected — enter to override"
                if env.api_key
                else "sk-… (optional)"
            )
            st.text_input(
                "API key",
                type="password",
                key="ai_api_key",
                placeholder=key_placeholder,
                help=(
                    "Any OpenAI-compatible provider works. The key stays in this browser "
                    "session and is never written to the database."
                ),
            )
            st.text_input(
                "Base URL",
                key="ai_base_url",
                help="Example: https://api.openai.com/v1 or https://openrouter.ai/api/v1",
            )
            st.text_input(
                "Model",
                key="ai_model",
                help="For example: gpt-4o-mini, gpt-4.1-mini, or your provider's model ID.",
            )
            st.caption(
                "Secrets can also be supplied via OPENAI_API_KEY, OPENAI_BASE_URL and "
                "OPENAI_MODEL. Remote endpoints must use HTTPS."
            )
            if env.api_key:
                st.caption("A server-side key is configured. Leaving the field blank uses it.")

        live = settings.configured
        st.html(
            f"""
            <div class="lm-ai-status">
              <span class="lm-dot {esc("lm-dot-live" if live else "lm-dot-demo")}"></span>
              <span style="flex:1">{esc("Live AI connected" if live else "Guided demo mode")}</span>
            </div>
            """
        )
        if live:
            st.caption(settings.provider_label)
        else:
            st.caption("Curated answers and 90 quiz questions work with no key.")

        with st.container(key="sidebar_bottom"):
            st.button(
                "Switch profile",
                width="stretch",
                on_click=switch_profile,
                key="switch_profile",
            )
        st.html(
            f"""
            <div class="lm-sidebar-foot">
              {badge_text(SDG_LABEL)}<br>
              v{VERSION} · Local SQLite workspace<br>
              No personal data should be stored here.
            </div>
            """
        )


def badge_text(text: str) -> str:
    return f'<span class="lm-pill lm-pill-teal">{esc(text)}</span>'


def render_footer() -> None:
    st.html(
        f"""
        <div class="lm-footer">
          <span><strong>{esc(APP_NAME)}</strong> · An AI-powered personalized learning assistant for SDG 4.</span>
          <span>Python · Streamlit · SQLite · OpenAI-compatible AI</span>
        </div>
        """
    )


def main() -> None:
    try:
        store = get_store()
    except Exception as exc:
        st.error(
            "LearnMate could not open its local learning database. "
            "Check that the project folder is writable."
        )
        st.exception(exc)
        st.stop()

    profile_id = st.session_state.get("profile_id")
    profile = store.get_profile(int(profile_id)) if profile_id else None
    if profile is None:
        st.session_state.profile_id = None
        st.html(
            """
            <style>
              [data-testid="stSidebar"] { display: none !important; }
              [data-testid="stSidebarCollapsedControl"] { display: none !important; }
              [data-testid="stHeader"] { background: transparent; }
            </style>
            """
        )
        from learnmate.views import welcome

        welcome.render(store)
        st.stop()

    env = environment_settings()
    if "ai_base_url" not in st.session_state:
        st.session_state.ai_base_url = env.base_url or AI_DEFAULT_BASE_URL
    if "ai_model" not in st.session_state:
        st.session_state.ai_model = env.model or AI_DEFAULT_MODEL
    settings = effective_ai_settings(env)
    render_sidebar(store, profile, settings)

    flash = st.session_state.pop("flash", None)
    if flash:
        st.toast(flash, icon="✅")

    from learnmate.views import dashboard, home, quiz, resources, subjects_view, tutor_view

    pages = {
        "home": home.render,
        "tutor": tutor_view.render,
        "subjects": subjects_view.render,
        "resources": resources.render,
        "quiz": quiz.render,
        "dashboard": dashboard.render,
    }
    active_page = st.session_state.get("active_page", "home")
    if active_page not in pages:
        active_page = "home"
        st.session_state.active_page = "home"

    pages[active_page](store, profile, settings)
    render_footer()


main()
