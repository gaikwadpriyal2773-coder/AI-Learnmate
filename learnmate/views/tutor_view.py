"""AI tutor chat page."""

from __future__ import annotations

from typing import Any

import streamlit as st

from ..ai import AISettings
from ..content import (
    SUBJECTS,
    TOPICS,
    get_topic,
    subject_icon,
    subject_name,
    topics_for_subject,
)
from ..database import Store
from ..progress import build_mastery, format_percent
from ..tutor import guided_answer, respond, retrieve_topic, suggestions_for_topic
from ..ui import (
    esc,
    go_to_quiz,
    go_to_resource,
    page_header,
    progress_bar,
)


def _process_message(
    store: Store,
    profile: dict[str, Any],
    settings: AISettings,
    prompt: str,
    subject_slug: str,
    topic_slug: str,
) -> None:
    history = store.get_chat_messages(int(profile["id"]), limit=40)
    focus_topic = None if topic_slug == "all" else topic_slug
    resolved_hint = focus_topic or retrieve_topic(prompt)
    store.add_chat_message(
        int(profile["id"]), "user", prompt, resolved_hint
    )
    try:
        reply = respond(
            prompt,
            profile,
            history,
            settings,
            subject_slug=None if subject_slug == "all" else subject_slug,
            topic_slug=focus_topic,
        )
        store.add_chat_message(
            int(profile["id"]), "assistant", reply.content, reply.topic_slug
        )
        st.session_state.last_tutor_topic = reply.topic_slug
        if reply.warning:
            st.session_state.tutor_warning = reply.warning
    except Exception:
        apology = (
            "I hit an unexpected problem while preparing that answer. "
            "Your question was saved — please try asking again in a moment."
        )
        store.add_chat_message(int(profile["id"]), "assistant", apology, resolved_hint)
        st.session_state.tutor_warning = apology


def _reset_topic() -> None:
    st.session_state.tutor_topic = "all"


def _topic_label(slug: str, subject_slug: str) -> str:
    if slug == "all":
        if subject_slug == "all":
            return "Auto-detect across all subjects"
        return f"Auto-detect within {subject_name(subject_slug)}"
    topic = TOPICS.get(slug)
    if not topic:
        return slug
    return f"{subject_icon(topic['subject'])} {topic['title']}"


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    page_header(
        "AI Tutor",
        "A patient tutor, ready when you are",
        "Ask in your own words. Choose a focus topic for grounded help, or let the tutor find the right note automatically.",
    )

    subject_order = [
        slug for slug in profile.get("subjects", []) if slug in SUBJECTS
    ] + [slug for slug in SUBJECTS if slug not in profile.get("subjects", [])]
    subject_options = ["all"] + subject_order

    if st.session_state.get("tutor_subject") not in subject_options:
        st.session_state.tutor_subject = subject_order[0] if subject_order else "all"
    current_subject = st.session_state.tutor_subject

    if current_subject == "all":
        topic_options = ["all"] + [
            topic["slug"]
            for slug in subject_order
            for topic in topics_for_subject(slug)
        ]
    else:
        topic_options = ["all"] + [
            topic["slug"] for topic in topics_for_subject(current_subject)
        ]
    if st.session_state.get("tutor_topic") not in topic_options:
        st.session_state.tutor_topic = "all"
    current_topic = st.session_state.tutor_topic
    topic_labels = {
        slug: _topic_label(slug, current_subject) for slug in topic_options
    }

    pending = st.session_state.pop("pending_prompt", None)
    if pending:
        with st.spinner("Preparing a focused answer…"):
            _process_message(
                store,
                profile,
                settings,
                pending,
                st.session_state.tutor_subject,
                st.session_state.tutor_topic,
            )
        st.rerun()

    warning = st.session_state.pop("tutor_warning", None)
    if warning:
        st.warning(warning)

    chat_col, context_col = st.columns([2.15, 0.85], gap="large")

    with context_col:
        with st.container(border=True):
            st.markdown("#### Tutor settings")
            st.selectbox(
                "Subject focus",
                options=subject_options,
                format_func=lambda slug: (
                    "All subjects"
                    if slug == "all"
                    else f"{subject_icon(slug)} {subject_name(slug)}"
                ),
                key="tutor_subject",
                on_change=_reset_topic,
            )
            st.selectbox(
                "Topic focus",
                options=topic_options,
                format_func=lambda slug: topic_labels.get(slug, slug),
                key="tutor_topic",
            )
            st.caption(
                "Auto-detect searches all available notes. Pick a topic when you want "
                "every answer grounded in that concept."
            )
            focus = None if current_topic == "all" else get_topic(current_topic)
            if focus:
                b1, b2 = st.columns(2, gap="small")
                if b1.button("Study notes", width="stretch", key="tutor_open_notes"):
                    go_to_resource(focus["subject"], focus["slug"])
                if b2.button("Quiz me", width="stretch", key="tutor_open_quiz"):
                    go_to_quiz(focus["subject"], focus["slug"])
            if st.button(
                "Clear conversation",
                width="stretch",
                key="tutor_clear_chat",
            ):
                store.clear_chat(int(profile["id"]))
                st.session_state.pop("last_tutor_topic", None)
                st.session_state.pop("tutor_warning", None)
                st.rerun()

        if focus:
            mastery = build_mastery(
                store.get_attempts(int(profile["id"]))
            ).get(focus["slug"])
            mastery_text = (
                format_percent(mastery["average"]) if mastery else "Not started"
            )
            st.html(
                f"""
                <div class="lm-card" style="padding:1rem 1.05rem">
                  <div class="lm-mini-label">Focus topic</div>
                  <div style="font-size:.9rem;font-weight:700;color:var(--lm-ink);margin-bottom:.2rem">
                    {esc(focus["title"])}
                  </div>
                  <div style="font-size:.73rem;line-height:1.5;color:var(--lm-muted);margin-bottom:.55rem">
                    {esc(focus["summary"])}
                  </div>
                  <div style="display:flex;justify-content:space-between;font-size:.68rem;color:var(--lm-muted);margin-bottom:.3rem">
                    <span>Your mastery</span><strong>{esc(mastery_text)}</strong>
                  </div>
                  {progress_bar(mastery["average"] if mastery else None)}
                </div>
                """
            )
        else:
            st.html(
                """
                <div class="lm-insight-card">
                  <h3>Make your question specific</h3>
                  <p>Instead of “Explain physics”, try “Why does a bus passenger lurch forward when it brakes?” Specific questions get sharper answers.</p>
                </div>
                """
            )

        st.html(
            f"""
            <div class="lm-card" style="margin-top:.75rem;padding:1rem 1.05rem">
              <div class="lm-mini-label">Prompt starters</div>
              <div style="font-size:.73rem;line-height:1.6;color:var(--lm-muted)">
                “Explain linear equations simply.”<br>
                “Show me a worked example of Ohm's law.”<br>
                “What mistakes should I avoid in photosynthesis?”<br>
                “Help me plan revision for this week.”
              </div>
            </div>
            """
        )

        if settings.configured:
            st.success(f"Live AI is on · {settings.model}", icon="✨")
        else:
            st.info(
                "Guided demo mode. Add an OpenAI-compatible API key in the sidebar "
                "for open-ended tutoring.",
                icon="🧭",
            )

    with chat_col:
        mode_badge = (
            '<span class="lm-pill lm-pill-success"><span class="lm-dot lm-dot-live"></span> Live AI</span>'
            if settings.configured
            else '<span class="lm-pill lm-pill-warning"><span class="lm-dot lm-dot-demo"></span> Guided demo</span>'
        )
        mode_sub = (
            f"Powered by {esc(settings.model)}"
            if settings.configured
            else "Curated library · grounded answers · no API key needed"
        )
        focus_text = (
            "Auto-detect topic"
            if current_topic == "all"
            else esc(get_topic(current_topic)["title"])  # type: ignore[index]
        )
        st.html(
            f"""
            <div class="lm-chat-head">
              <div class="lm-chat-identity">
                <div class="lm-chat-avatar">✦</div>
                <div>
                  <div class="lm-chat-name">LearnMate Tutor</div>
                  <div class="lm-chat-sub">{mode_sub}</div>
                </div>
              </div>
              <div class="lm-chat-topic">{mode_badge}<span class="lm-pill lm-pill-muted">{focus_text}</span></div>
            </div>
            """
        )

        messages = store.get_chat_messages(int(profile["id"]), limit=60)
        if not messages:
            welcome = guided_answer("hello", profile)
            with st.chat_message("assistant", avatar="📘"):
                st.markdown(welcome.content)
        else:
            for message in messages:
                role = message["role"]
                with st.chat_message(
                    role,
                    avatar="📘" if role == "assistant" else "🧑",
                ):
                    st.markdown(message["content"])

        last_topic_slug = None
        for message in reversed(messages):
            if message["role"] == "assistant" and message.get("topic_slug"):
                last_topic_slug = message["topic_slug"]
                break
        if not last_topic_slug and current_topic != "all":
            last_topic_slug = current_topic

        suggestion_topic = last_topic_slug or (
            None if current_topic == "all" else current_topic
        )
        suggestions = (
            suggestions_for_topic(suggestion_topic)
            if suggestion_topic
            else [
                "Explain Newton's first law",
                "What is photosynthesis?",
                "How do I revise effectively?",
                "Give me an example of probability",
            ]
        )
        suggestion_cols = st.columns(2, gap="small")
        for index, suggestion in enumerate(suggestions[:4]):
            with suggestion_cols[index % 2]:
                if st.button(
                    suggestion,
                    key=f"tutor_suggestion_{index}",
                    width="stretch",
                ):
                    st.session_state.pending_prompt = suggestion
                    st.rerun()

        if last_topic_slug:
            last_topic = get_topic(last_topic_slug)
            if last_topic:
                with st.container(border=True):
                    cols = st.columns([2, 1, 1], vertical_alignment="center")
                    with cols[0]:
                        st.markdown(
                            f"**Ready to check your understanding?** "
                            f"Try a short quiz on *{last_topic['title']}*."
                        )
                    if cols[1].button(
                        "Practice quiz",
                        type="primary",
                        width="stretch",
                        key="tutor_practice_last",
                    ):
                        go_to_quiz(last_topic["subject"], last_topic["slug"])
                    if cols[2].button(
                        "Review notes",
                        width="stretch",
                        key="tutor_notes_last",
                    ):
                        go_to_resource(last_topic["subject"], last_topic["slug"])

    prompt = st.chat_input(
        "Ask a question, request an example, or say “explain it simply”…",
        key="tutor_chat_input",
        max_chars=2000,
    )
    if prompt:
        with st.spinner("Thinking about the best way to explain this…"):
            _process_message(
                store,
                profile,
                settings,
                prompt,
                st.session_state.tutor_subject,
                st.session_state.tutor_topic,
            )
        st.rerun()
