"""Home dashboard after a learner profile is selected."""

from __future__ import annotations

from datetime import date
from typing import Any

import streamlit as st

from ..ai import AISettings
from ..content import STUDY_TIPS, SUBJECTS, get_topic, subject_icon, subject_name, topic_name
from ..database import Store
from ..progress import (
    format_percent,
    recent_activity,
    recommendations,
    summary,
    weak_topics,
)
from ..ui import (
    activity_html,
    esc,
    empty_state,
    greeting,
    metric_cards,
    progress_bar,
    render_recommendation_cards,
    section_title,
    set_page,
    go_to_quiz,
    go_to_resource,
)


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    profile_id = int(profile["id"])
    attempts = store.get_attempts(profile_id)
    chats = store.get_chat_messages(profile_id, limit=300)
    stats = summary(attempts, chats)
    recs = recommendations(profile, attempts, limit=3)
    next_rec = recs[0] if recs else None
    next_topic = get_topic(next_rec["topic_slug"]) if next_rec else None
    first_name = profile["name"].split()[0]

    with st.container(key="hero"):
        left, right = st.columns([1.4, 0.9], gap="large", vertical_alignment="center")
        with left:
            demo_badge = (
                f'<span class="lm-pill lm-pill-warning">Demo profile · sample data</span>'
                if profile.get("is_demo")
                else ""
            )
            st.html(
                f"""
                <div class="lm-hero-badge"><span class="lm-dot"></span> {esc(greeting())}, {esc(first_name)}</div>
                <div class="lm-hero-title">What will you <span class="lm-highlight">master today?</span></div>
                <p class="lm-hero-copy">
                  {esc("You have " + str(stats["quizzes"]) + " practice sessions on record. Keep the momentum going with a focused question or a five-minute quiz." if stats["quizzes"] else "Ask a question, open a study note, or take your first quiz. LearnMate will use what you do to suggest the next best step.")}
                </p>
                <div style="display:flex;gap:.4rem;flex-wrap:wrap;margin-bottom:.25rem">{demo_badge}</div>
                """
            )
            b1, b2, _ = st.columns([1.15, 1.15, 1.4], gap="small")
            if b1.button("Ask the AI tutor", type="primary", width="stretch", key="home_tutor"):
                set_page("tutor")
            if b2.button("Start a quiz", width="stretch", key="home_quiz"):
                set_page("quiz")

        with right:
            if next_topic and next_rec:
                value = next_rec.get("mastery")
                percent_text = format_percent(value) if value is not None else "Not started"
                mastery_bar = progress_bar(value, "teal" if value is None else None)
                st.html(
                    f"""
                    <div class="lm-hero-card">
                      <div class="lm-hero-card-label">Recommended next</div>
                      <div class="lm-hero-card-title">{esc(subject_icon(next_topic["subject"]))} {esc(next_topic["title"])}</div>
                      <div class="lm-hero-card-sub">{esc(next_rec.get("reason", next_topic["summary"]))}</div>
                      <div class="lm-hero-progress">
                        <div class="lm-hero-progress-label"><span>Topic mastery</span><span>{esc(percent_text)}</span></div>
                        {mastery_bar}
                      </div>
                      <div class="lm-hero-mini-stats">
                        <div class="lm-hero-mini">
                          <div class="lm-hero-mini-value">{stats["streak"]}</div>
                          <div class="lm-hero-mini-label">day streak</div>
                        </div>
                        <div class="lm-hero-mini">
                          <div class="lm-hero-mini-value">{esc(format_percent(stats["recent_average"]))}</div>
                          <div class="lm-hero-mini-label">recent average</div>
                        </div>
                      </div>
                    </div>
                    """
                )
            else:
                st.html(
                    """
                    <div class="lm-hero-card">
                      <div class="lm-hero-card-label">Your learning space</div>
                      <div class="lm-hero-card-title">A calm place to build understanding</div>
                      <div class="lm-hero-card-sub">Ask questions, review notes and track your progress — one small step at a time.</div>
                    </div>
                    """
                )

    metric_cards(
        [
            {
                "label": "Recent average",
                "value": format_percent(stats["recent_average"]),
                "caption": "Across your last 5 quizzes",
                "icon": "🎯",
                "tone": "primary",
            },
            {
                "label": "Quizzes taken",
                "value": str(stats["quizzes"]),
                "caption": f"{stats['questions_answered']} questions answered",
                "icon": "📝",
                "tone": "blue",
            },
            {
                "label": "Learning streak",
                "value": f"{stats['streak']} day{'s' if stats['streak'] != 1 else ''}",
                "caption": "Consecutive active days",
                "icon": "🔥",
                "tone": "amber",
            },
            {
                "label": "Topics practised",
                "value": f"{stats['topics_practiced']} / 18",
                "caption": "Unique topics in your history",
                "icon": "📚",
                "tone": "teal",
            },
        ]
    )

    section_title(
        "Recommended for you",
        "Based on your quiz history, selected subjects and topics you have not explored yet.",
        "Personalized",
    )
    render_recommendation_cards(recs, key_prefix="home_reco")

    section_title("Your learning loop", "A quick look at recent activity and where to focus next.")
    activity_col, focus_col = st.columns([1.25, 0.9], gap="large")
    with activity_col:
        activity = recent_activity(attempts, chats, limit=6)
        if activity:
            st.html(activity_html(activity))
        else:
            empty_state(
                "🌱",
                "Your learning history starts here",
                "Take a short quiz or ask the tutor a question. Your activity and progress will appear here.",
            )
            if st.button("Take your first quiz", type="primary", width="stretch", key="home_first_quiz"):
                set_page("quiz")

    with focus_col:
        weak = weak_topics(attempts, limit=3)
        if weak:
            items = "".join(
                f'<span class="lm-weak-item">{esc(topic_name(item["topic_slug"]))} · {format_percent(item["average"])}</span>'
                for item in weak
            )
            st.html(
                f"""
                <div class="lm-weak-card">
                  <h3>Needs a little more practice</h3>
                  <p>These topics are below 60% in your recent attempts. A short review can make a big difference.</p>
                  <div class="lm-weak-list">{items}</div>
                </div>
                """
            )
            first = get_topic(weak[0]["topic_slug"])
            if first and st.button(
                f"Review {first['title']}",
                width="stretch",
                key="home_review_weak",
            ):
                go_to_resource(first["subject"], first["slug"])
        else:
            tip = STUDY_TIPS[date.today().toordinal() % len(STUDY_TIPS)]
            st.html(
                f"""
                <div class="lm-insight-card">
                  <h3>Study tip of the day</h3>
                  <p>{esc(tip)}</p>
                </div>
                """
            )
            if stats["quizzes"]:
                if st.button("Try a mixed review quiz", width="stretch", key="home_mixed_quiz"):
                    subject = profile["subjects"][0] if profile.get("subjects") else "mathematics"
                    go_to_quiz(subject, "mixed")

        if profile.get("subjects"):
            chips = "".join(
                f'<span class="lm-subject-chip lm-subject-chip-active" style="--chip-color:{esc(SUBJECTS[slug]["color"])};--chip-soft:{esc(SUBJECTS[slug]["soft_color"])}">{esc(subject_icon(slug))} {esc(subject_name(slug))}</span>'
                for slug in profile["subjects"]
                if slug in SUBJECTS
            )
            st.html(
                f"""
                <div class="lm-card" style="margin-top:.75rem;padding:1rem 1.1rem">
                  <div class="lm-mini-label">Your focus subjects</div>
                  <div style="display:flex;gap:.35rem;flex-wrap:wrap">{chips}</div>
                </div>
                """
            )

    section_title("How LearnMate helps", "A simple loop you can repeat in every study session.")
    st.html(
        """
        <div class="lm-steps">
          <div class="lm-step"><h4>Ask</h4><p>Put a confusing concept into words. The tutor adapts to your level.</p></div>
          <div class="lm-step"><h4>Understand</h4><p>Use plain-language explanations, analogies and worked examples.</p></div>
          <div class="lm-step"><h4>Practise</h4><p>Take a topic quiz with instant feedback and answer explanations.</p></div>
          <div class="lm-step"><h4>Improve</h4><p>Your dashboard highlights weak topics and the next best step.</p></div>
        </div>
        """
    )

    st.html(
        f"""
        <div class="lm-sdg-card" style="margin-top:1.4rem">
          <div class="lm-sdg-icon">🌍</div>
          <div>
            <h3>Why SDG 4?</h3>
            <p>
              Sustainable Development Goal 4 calls for inclusive, equitable quality education
              and lifelong learning for everyone. LearnMate explores how AI can extend
              personalized academic guidance beyond the classroom.
            </p>
          </div>
        </div>
        """
    )
