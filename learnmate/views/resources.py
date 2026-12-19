"""Learning resources / topic detail page."""

from __future__ import annotations

from typing import Any

import streamlit as st

from ..ai import AISettings
from ..content import (
    SUBJECTS,
    get_subject,
    get_topic,
    subject_icon,
    subject_name,
    topics_for_subject,
)
from ..database import Store
from ..progress import build_mastery, format_percent, score_band
from ..ui import (
    ask_about_topic,
    badge,
    esc,
    go_to_quiz,
    page_header,
    progress_bar,
    resource_card,
    section_title,
)


def _on_subject_change() -> None:
    subject_slug = st.session_state.get("resource_subject")
    topics = topics_for_subject(subject_slug) if subject_slug else []
    st.session_state.resource_topic = topics[0]["slug"] if topics else None


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    subject_options = list(SUBJECTS)
    if st.session_state.get("resource_subject") not in subject_options:
        selected_subjects = profile.get("subjects") or []
        st.session_state.resource_subject = (
            selected_subjects[0] if selected_subjects else subject_options[0]
        )
    subject_slug = st.session_state.resource_subject
    topics = topics_for_subject(subject_slug)
    topic_slugs = [topic["slug"] for topic in topics]
    if st.session_state.get("resource_topic") not in topic_slugs:
        st.session_state.resource_topic = topic_slugs[0] if topic_slugs else None

    attempts = store.get_attempts(int(profile["id"]))
    mastery = build_mastery(attempts)
    subject = get_subject(subject_slug)

    page_header(
        "Learning resources",
        "Study notes that respect your time",
        "Read a concise explanation, study a worked example, then test yourself while the idea is fresh.",
    )

    library_col, content_col = st.columns([0.82, 2.18], gap="large")

    with library_col:
        with st.container(border=True):
            st.markdown("#### Library")
            st.selectbox(
                "Subject",
                options=subject_options,
                format_func=lambda slug: f"{subject_icon(slug)} {subject_name(slug)}",
                key="resource_subject",
                on_change=_on_subject_change,
                label_visibility="collapsed",
            )
            if subject:
                st.html(
                    f"""
                    <div style="font-size:.7rem;color:var(--lm-muted);line-height:1.5;margin:.15rem 0 .65rem">
                      {esc(subject["tagline"])}
                    </div>
                    """
                )
            for topic in topics:
                item = mastery.get(topic["slug"])
                pct = f" · {format_percent(item['average'])}" if item else ""
                active = topic["slug"] == st.session_state.resource_topic
                if st.button(
                    f"{topic['title']}{pct}",
                    key=f"library_topic_{topic['slug']}",
                    type="primary" if active else "secondary",
                    width="stretch",
                ):
                    st.session_state.resource_topic = topic["slug"]
                    st.rerun()

        subject_attempts = [
            attempt
            for attempt in attempts
            if attempt.get("subject_slug") == subject_slug
        ]
        subject_average = (
            sum(float(item["percent"]) for item in subject_attempts[:3])
            / len(subject_attempts[:3])
            if subject_attempts
            else None
        )
        st.html(
            f"""
            <div class="lm-card" style="margin-top:.75rem;padding:1rem 1.05rem">
              <div class="lm-mini-label">Subject progress</div>
              <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:.35rem">
                <span style="font-size:.78rem;font-weight:600;color:var(--lm-ink-2)">{esc(subject["name"] if subject else "")}</span>
                <strong style="font-size:.78rem">{esc(format_percent(subject_average) if subject_average is not None else "Not started")}</strong>
              </div>
              {progress_bar(subject_average)}
              <div style="font-size:.68rem;color:var(--lm-faint);margin-top:.5rem">
                Based on your recent attempts in this subject.
              </div>
            </div>
            """
        )

    with content_col:
        topic = get_topic(st.session_state.resource_topic) if st.session_state.get("resource_topic") else None
        if topic is None or subject is None:
            st.info("Choose a topic from the library to get started.")
            return

        item = mastery.get(topic["slug"])
        status_label, status_tone = score_band(item["average"] if item else None)
        mastery_text = format_percent(item["average"]) if item else "Not started"
        st.html(
            f"""
            <div class="lm-topic-hero" style="--topic-color:{esc(subject["color"])};--topic-soft:{esc(subject["soft_color"])};--topic-border:{esc(subject["soft_color"])};--topic-glow:{esc(subject["soft_color"])}">
              <div class="lm-topic-kicker">{esc(subject["icon"])} {esc(subject["name"])} · {esc(topic["level"])}</div>
              <h1>{esc(topic["title"])}</h1>
              <p>{esc(topic["summary"])}</p>
              <div class="lm-topic-meta">
                <span class="lm-pill">⏱ {topic["minutes"]} min read</span>
                <span class="lm-pill">✅ 5-question quiz</span>
                <span class="lm-pill">{esc(status_label)} · {esc(mastery_text)}</span>
              </div>
            </div>
            """
        )

        b1, b2, b3 = st.columns([1.25, 1.25, 1.5], gap="small")
        if b1.button(
            "Ask the tutor",
            type="primary",
            width="stretch",
            key="resource_ask_tutor",
        ):
            ask_about_topic(topic["slug"])
        if b2.button(
            "Practice this topic",
            width="stretch",
            key="resource_practice",
        ):
            go_to_quiz(topic["subject"], topic["slug"])
        if b3.button(
            "View my progress",
            width="stretch",
            key="resource_dashboard",
        ):
            st.session_state.active_page = "dashboard"
            st.rerun()

        left, right = st.columns([1.28, 0.92], gap="large")
        with left:
            with st.container(border=True):
                st.markdown("#### The idea in plain language")
                st.markdown(topic["overview"])
            with st.container(border=True):
                st.markdown("#### Worked example")
                st.markdown(topic["example"])

        with right:
            with st.container(border=True):
                st.markdown("#### Key points to remember")
                st.markdown(
                    "\n".join(f"- {point}" for point in topic["key_points"])
                )
            st.html(
                f"""
                <div class="lm-callout lm-callout-teal" style="margin-bottom:.7rem">
                  <span style="font-size:1rem">💡</span>
                  <div><strong>A helpful picture:</strong> {esc(topic["analogy"])}</div>
                </div>
                <div class="lm-callout">
                  <span style="font-size:1rem">⚠️</span>
                  <div><strong>Common mistake:</strong> {esc(topic["common_mistake"])}</div>
                </div>
                """
            )
            if item:
                st.html(
                    f"""
                    <div class="lm-card" style="margin-top:.75rem;padding:1rem 1.05rem">
                      <div class="lm-mini-label">Your mastery</div>
                      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:.35rem">
                        <span style="font-size:.8rem;font-weight:700">{esc(mastery_text)}</span>
                        {badge(status_label, status_tone)}
                      </div>
                      {progress_bar(item["average"], status_tone)}
                      <div style="font-size:.68rem;color:var(--lm-faint);margin-top:.5rem">
                        {item["attempts"]} attempt{'s' if item["attempts"] != 1 else ""} · best {format_percent(item["best"])}
                      </div>
                    </div>
                    """
                )

        section_title("Go deeper", "Trusted external resources for this topic.")
        cards = "".join(resource_card(resource) for resource in topic["resources"])
        st.html(cards)

        with st.container(border=True):
            cols = st.columns([2.4, 1], vertical_alignment="center")
            with cols[0]:
                st.markdown(
                    f"**Ready to test yourself?** A five-question quiz on "
                    f"*{topic['title']}* takes about three minutes and saves your score."
                )
            if cols[1].button(
                "Start practice quiz",
                type="primary",
                width="stretch",
                key="resource_bottom_quiz",
            ):
                go_to_quiz(topic["subject"], topic["slug"])
