"""Welcome / profile selection screen."""

from __future__ import annotations

from typing import Any

import streamlit as st

from ..config import APP_NAME, APP_TAGLINE, SDG_LABEL, VERSION
from ..content import SUBJECTS, subject_name
from ..database import Store
from ..ui import badge, esc, initials


def _login(store: Store, profile_id: int) -> None:
    profile = store.get_profile(profile_id)
    if profile is None:
        st.error("That profile could not be loaded. Please try again.")
        return
    st.session_state.profile_id = profile["id"]
    st.session_state.active_page = "home"
    st.session_state.flash = f"Welcome, {profile['name'].split()[0]}! Your learning space is ready."
    for key in (
        "tutor_subject",
        "tutor_topic",
        "pending_prompt",
        "quiz",
        "quiz_result",
        "quiz_setup_subject",
        "quiz_setup_topic",
        "resource_subject",
        "resource_topic",
        "last_tutor_topic",
        "tutor_warning",
    ):
        st.session_state.pop(key, None)
    st.rerun()


def _subject_format(slug: str) -> str:
    subject = SUBJECTS.get(slug)
    return f"{subject['icon']} {subject['name']}" if subject else slug


def render(store: Store) -> None:
    profiles = store.list_profiles()
    demo = next((profile for profile in profiles if profile["is_demo"]), None)
    if demo is None:
        store.seed_demo()
        profiles = store.list_profiles()
        demo = next((profile for profile in profiles if profile["is_demo"]), None)
    others = [profile for profile in profiles if not profile["is_demo"]]

    st.html(
        f"""
        <div class="lm-welcome-topbar">
          <div class="lm-logo" style="padding:0">
            <div class="lm-logo-mark">✦</div>
            <div>
              <div class="lm-logo-name">{esc(APP_NAME)}</div>
              <div class="lm-logo-sub">{esc(APP_TAGLINE)}</div>
            </div>
          </div>
          <div style="display:flex;align-items:center;gap:.5rem">
            {badge(SDG_LABEL, "teal")}
            {badge("Studio 2.0", "primary")}
          </div>
        </div>
        """
    )

    with st.container(key="hero"):
        left, right = st.columns([1.35, 0.9], gap="large", vertical_alignment="center")
        with left:
            st.html(
                """
                <div class="lm-hero-badge"><span class="lm-dot"></span> Adaptive learning studio, powered by AI</div>
                <div class="lm-hero-title">Learn smarter, with a tutor that <span class="lm-highlight">adapts to you.</span></div>
                <p class="lm-hero-copy">
                  Ask academic questions in plain language, work through curated study notes,
                  practise with topic quizzes, and see exactly what to focus on next — all in one calm,
                  friendly space built for SDG 4.
                </p>
                <div class="lm-hero-cta-row">
                  <a class="lm-cta" href="#create-profile">Create my learner profile →</a>
                  <a class="lm-cta-ghost" href="#returning">I already have a profile</a>
                </div>
                <div class="lm-hero-note">Instant workspace · no email or password · works offline or with an AI key</div>
                """
            )
        with right:
            with st.container(key="welcome_demo"):
                st.html(
                    """
                    <div class="lm-hero-card-label">Instant demo</div>
                    <h3>Meet the demo learner</h3>
                    <p>Explore the complete experience with sample progress already filled in.</p>
                    <ul class="lm-demo-list">
                      <li>Chat with the guided AI tutor</li>
                      <li>Take a 5-question topic quiz</li>
                      <li>See scores, weak topics and recommendations</li>
                    </ul>
                    """
                )
                if st.button(
                    "Explore the demo learner",
                    type="primary",
                    width="stretch",
                    key="welcome_demo_button",
                ):
                    if demo:
                        _login(store, int(demo["id"]))

    left_col, right_col = st.columns([1.05, 0.95], gap="large")

    with left_col:
        st.html('<span id="create-profile"></span>')
        with st.form("create_profile_form"):
            st.markdown("### Create your learner profile")
            st.caption(
                "Tell LearnMate a little about you so explanations, quizzes and "
                "recommendations can be tailored to your level and subjects."
            )
            name = st.text_input(
                "What should we call you?",
                placeholder="e.g. Aarav",
                max_chars=40,
            )
            level = st.selectbox(
                "Education level",
                options=["School", "College", "Self-learner", "Exam preparation"],
                index=1,
            )
            subjects = st.multiselect(
                "Subjects you want to focus on",
                options=list(SUBJECTS),
                default=["mathematics", "physics"],
                format_func=_subject_format,
            )
            goal = st.text_input(
                "Your learning goal (optional)",
                placeholder="e.g. Strengthen physics before my exams",
                max_chars=200,
            )
            submitted = st.form_submit_button(
                "Create profile & start learning",
                type="primary",
                width="stretch",
            )

        if submitted:
            if not name.strip():
                st.error("Please enter your name.")
            elif not subjects:
                st.error("Choose at least one subject so we can personalize your plan.")
            else:
                try:
                    profile = store.create_profile(
                        name=name,
                        level=level,
                        goal=goal,
                        subjects=subjects,
                    )
                except ValueError as exc:
                    st.error(str(exc))
                else:
                    _login(store, int(profile["id"]))

        st.caption(
            "This is a prototype profile, not an authenticated account. "
            "Do not enter sensitive personal information."
        )

    with right_col:
        with st.container(border=True):
            st.html(
                """
                <div class="lm-section-head" style="margin-top:0">
                  <div><h2>What is inside</h2><p>Four tools, one learning loop.</p></div>
                </div>
                <div class="lm-mini-feature">
                  <div class="lm-mini-feature-icon">💬</div>
                  <div><div class="lm-mini-feature-title">A patient AI tutor</div>
                  <div class="lm-mini-feature-copy">Grounded explanations, worked examples and simpler retakes.</div></div>
                </div>
                <div class="lm-mini-feature">
                  <div class="lm-mini-feature-icon">📚</div>
                  <div><div class="lm-mini-feature-title">Curated study notes</div>
                  <div class="lm-mini-feature-copy">18 topics across maths, science, computing and English.</div></div>
                </div>
                <div class="lm-mini-feature">
                  <div class="lm-mini-feature-icon">📝</div>
                  <div><div class="lm-mini-feature-title">Practice quizzes</div>
                  <div class="lm-mini-feature-copy">Instant scoring, explanations and an answer review.</div></div>
                </div>
                <div class="lm-mini-feature">
                  <div class="lm-mini-feature-icon">📈</div>
                  <div><div class="lm-mini-feature-title">A progress dashboard</div>
                  <div class="lm-mini-feature-copy">Mastery, streaks and recommendations that adapt to you.</div></div>
                </div>
                """
            )

        st.html('<span id="returning"></span>')
        with st.container(border=True):
            st.markdown("#### Returning learner")
            if others:
                options = [int(profile["id"]) for profile in others]

                def _profile_label(profile_id: int) -> str:
                    profile = next((p for p in others if int(p["id"]) == profile_id), None)
                    return (
                        f"{profile['name']} · {profile['level']}"
                        if profile
                        else str(profile_id)
                    )

                selected = st.selectbox(
                    "Choose your profile",
                    options=options,
                    format_func=_profile_label,
                    label_visibility="collapsed",
                    key="returning_profile",
                )
                if st.button("Continue learning", width="stretch", key="returning_button"):
                    _login(store, int(selected))
            else:
                st.caption(
                    "Profiles you create will appear here on this device. "
                    "Try the demo above to look around first."
                )

        with st.container(border=True):
            st.html(
                f"""
                <div style="display:flex;gap:.7rem;align-items:flex-start">
                  <div class="lm-icon-tile lm-icon-teal">🌍</div>
                  <div>
                    <div style="font-size:.85rem;font-weight:700;color:var(--lm-ink);margin-bottom:.2rem">Built for SDG 4</div>
                    <div style="font-size:.73rem;line-height:1.55;color:var(--lm-muted)">
                      Quality education for everyone. LearnMate demonstrates how AI can make
                      personalized academic support more accessible.
                    </div>
                  </div>
                </div>
                """
            )

    st.html(
        f"""
        <div class="lm-welcome-foot">
          <strong>{esc(APP_NAME)}</strong> v{esc(VERSION)} · Adaptive AI Study Companion ·
          Learning records are stored locally in SQLite.<br>
          Add an OpenAI-compatible API key later for live, open-ended tutoring. The guided
          mode works fully offline.
        </div>
        """
    )
