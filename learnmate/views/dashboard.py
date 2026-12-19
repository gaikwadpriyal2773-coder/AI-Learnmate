"""Student progress dashboard."""

from __future__ import annotations

from datetime import date
from typing import Any

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from ..ai import AISettings
from ..content import SUBJECTS, STUDY_TIPS, get_topic, subject_name, topic_name, topics_for_subject
from ..database import Store
from ..progress import (
    build_mastery,
    daily_activity,
    format_percent,
    quiz_trend,
    recent_activity,
    recommendations,
    subject_stats,
    summary,
    weak_topics,
)
from ..ui import (
    activity_html,
    empty_state,
    esc,
    format_datetime,
    go_to_quiz,
    go_to_resource,
    metric_cards,
    page_header,
    render_chart,
    render_recommendation_cards,
    section_title,
    set_page,
    topic_mastery_row,
)


def _build_csv(attempts: list[dict[str, Any]]) -> str:
    rows = []
    for item in attempts:
        rows.append(
            {
                "Date": format_datetime(item.get("created_at")),
                "Subject": subject_name(item.get("subject_slug", "")),
                "Topic": topic_name(item.get("topic_slug", "")),
                "Score": item.get("score"),
                "Total": item.get("total"),
                "Percent": item.get("percent"),
                "Question source": "AI-generated" if item.get("source") == "ai" else "Curated bank",
                "Duration (seconds)": item.get("duration_seconds"),
            }
        )
    return pd.DataFrame(rows).to_csv(index=False)


def _render_profile_settings(store: Store, profile: dict[str, Any]) -> None:
    with st.expander("Profile & study preferences"):
        with st.form("profile_settings_form"):
            st.caption(
                "Changing your subjects updates recommendations and the subject ordering "
                "across LearnMate. Your quiz history is preserved."
            )
            col1, col2 = st.columns(2, gap="medium")
            with col1:
                level = st.selectbox(
                    "Education level",
                    options=["School", "College", "Self-learner", "Exam preparation"],
                    index=(
                        ["School", "College", "Self-learner", "Exam preparation"].index(
                            profile["level"]
                        )
                        if profile["level"] in ["School", "College", "Self-learner", "Exam preparation"]
                        else 1
                    ),
                    key=f"settings_level_{profile['id']}",
                )
            with col2:
                subjects = st.multiselect(
                    "Focus subjects",
                    options=list(SUBJECTS),
                    default=profile.get("subjects", []),
                    format_func=lambda slug: f"{SUBJECTS[slug]['icon']} {SUBJECTS[slug]['name']}",
                    key=f"settings_subjects_{profile['id']}",
                )
            goal = st.text_input(
                "Learning goal",
                value=profile.get("goal", ""),
                max_chars=200,
                key=f"settings_goal_{profile['id']}",
            )
            submitted = st.form_submit_button("Save preferences", type="primary")
        if submitted:
            if not subjects:
                st.error("Choose at least one subject.")
            else:
                try:
                    store.update_profile(
                        int(profile["id"]),
                        level=level,
                        goal=goal,
                        subjects=subjects,
                    )
                except ValueError as exc:
                    st.error(str(exc))
                else:
                    st.session_state.flash = "Your study preferences were updated."
                    st.rerun()


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    profile_id = int(profile["id"])
    attempts = store.get_attempts(profile_id)
    chats = store.get_chat_messages(profile_id, limit=300)
    stats = summary(attempts, chats)
    mastery = build_mastery(attempts)
    subject_rows = subject_stats(attempts)
    weak = weak_topics(attempts, limit=4)
    recs = recommendations(profile, attempts, limit=3)

    page_header(
        "My progress",
        f"{profile['name'].split()[0]}'s learning dashboard",
        (
            "A clear view of quiz performance, topic mastery and the next best step. "
            + ("This is the demo profile with sample data." if profile.get("is_demo") else "")
        ),
    )

    top_actions = st.columns([1, 1, 4.2], gap="small")
    with top_actions[0]:
        if attempts:
            st.download_button(
                "Export CSV",
                data=_build_csv(attempts),
                file_name=f"learnmate-{profile['name'].replace(' ', '-').lower()}.csv",
                mime="text/csv",
                width="stretch",
                icon=":material/download:",
            )
        else:
            st.button("Export CSV", disabled=True, width="stretch", key="export_disabled")
    with top_actions[1]:
        if st.button("Take a quiz", type="primary", width="stretch", key="dash_quiz"):
            set_page("quiz")

    metric_cards(
        [
            {
                "label": "Recent average",
                "value": format_percent(stats["recent_average"]),
                "caption": "Last 5 quizzes",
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
                "label": "Best score",
                "value": format_percent(stats["best"]),
                "caption": "Personal best",
                "icon": "🏆",
                "tone": "amber",
            },
            {
                "label": "Study streak",
                "value": f"{stats['streak']} day{'s' if stats['streak'] != 1 else ''}",
                "caption": "Consecutive active days",
                "icon": "🔥",
                "tone": "teal",
            },
        ]
    )

    if not attempts:
        st.write("")
        empty_state(
            "📊",
            "Your dashboard is waiting for its first data point",
            "Take a five-question quiz to start a score history, topic mastery map and personalized study plan.",
        )
        if st.button("Take your first quiz", type="primary", key="dash_first_quiz"):
            set_page("quiz")
        section_title(
            "Good places to start",
            "New topics in the subjects you selected.",
        )
        render_recommendation_cards(recs, key_prefix="dash_empty_reco")
        _render_profile_settings(store, profile)
        return

    trend = quiz_trend(attempts, limit=12)
    daily = daily_activity(attempts, chats, days=14)

    section_title("Performance over time", "Scores are saved every time you submit a quiz.")
    chart_col, subject_col = st.columns([1.25, 0.85], gap="large")

    with chart_col:
        with st.container(border=True):
            st.markdown("#### Quiz score trend")
            st.caption("Your last 12 attempts. The dotted line marks the 80% strong zone.")
            fig = go.Figure()
            fig.add_trace(
                go.Scatter(
                    x=[point["label"] for point in trend],
                    y=[point["percent"] for point in trend],
                    mode="lines+markers",
                    line=dict(color="#2563EB", width=3, shape="spline"),
                    marker=dict(
                        size=8,
                        color="#FFFFFF",
                        line=dict(color="#2563EB", width=2.5),
                    ),
                    fill="tozeroy",
                    fillcolor="rgba(37, 99, 235, 0.09)",
                    customdata=[
                        [point["subject"], point["topic"]]
                        for point in trend
                    ],
                    hovertemplate=(
                        "<b>%{customdata[1]}</b><br>"
                        "%{customdata[0]}<br>"
                        "Score: %{y:.0f}%<extra></extra>"
                    ),
                )
            )
            fig.add_hline(
                y=80,
                line_dash="dot",
                line_color="#10B981",
                opacity=0.65,
                annotation_text="Strong zone",
                annotation_position="top left",
                annotation_font_size=10,
                annotation_font_color="#047857",
            )
            fig.update_yaxes(range=[0, 105], ticksuffix="%")
            fig.update_xaxes(type="category")
            render_chart(fig, height=310)

    with subject_col:
        with st.container(border=True):
            st.markdown("#### Subject comparison")
            st.caption("Recent three attempts per subject.")
            if subject_rows:
                ordered = sorted(subject_rows, key=lambda item: item["average"])
                colors = [SUBJECTS[item["subject"]]["color"] for item in ordered]
                fig = go.Figure(
                    go.Bar(
                        x=[item["average"] for item in ordered],
                        y=[item["name"] for item in ordered],
                        orientation="h",
                        marker=dict(color=colors, cornerradius=8),
                        text=[f"{item['average']:.0f}%" for item in ordered],
                        textposition="outside",
                        textfont=dict(size=11, color="#475467"),
                        hovertemplate="<b>%{y}</b><br>%{x:.1f}%<extra></extra>",
                    )
                )
                fig.update_xaxes(range=[0, 110], ticksuffix="%")
                fig.update_yaxes(showgrid=False)
                render_chart(fig, height=310)
            else:
                st.caption("No subject data yet.")

    consistency_col, weak_col = st.columns([1.2, 0.8], gap="large")
    with consistency_col:
        with st.container(border=True):
            st.markdown("#### Study consistency")
            st.caption("Quiz submissions and tutor questions over the last 14 days.")
            fig = go.Figure(
                go.Bar(
                    x=[item["label"] for item in daily],
                    y=[item["events"] for item in daily],
                    marker=dict(
                        color=[
                            "#10B981" if item["events"] else "#E2E8F0"
                            for item in daily
                        ],
                        cornerradius=5,
                    ),
                    hovertemplate="%{x}: %{y} learning events<extra></extra>",
                )
            )
            fig.update_yaxes(rangemode="tozero", dtick=1)
            render_chart(fig, height=220)

    with weak_col:
        if weak:
            items = "".join(
                f'<span class="lm-weak-item">{esc(topic_name(item["topic_slug"]))} · {format_percent(item["average"])}</span>'
                for item in weak
            )
            st.html(
                f"""
                <div class="lm-weak-card" style="height:100%">
                  <h3>Needs practice</h3>
                  <p>These topics are below 60%. A short notes pass followed by a retake is the fastest way to move them.</p>
                  <div class="lm-weak-list">{items}</div>
                </div>
                """
            )
            first = get_topic(weak[0]["topic_slug"])
            if first and st.button(
                f"Review {first['title']}",
                type="primary",
                width="stretch",
                key="dash_review_weak",
            ):
                go_to_resource(first["subject"], first["slug"])
        else:
            st.html(
                """
                <div class="lm-insight-card" style="height:100%">
                  <h3>No weak topics below 60%</h3>
                  <p>Excellent consistency. Keep your strong topics warm with occasional mixed reviews, and explore a new subject when you are ready.</p>
                </div>
                """
            )
            if st.button("Try a mixed review", width="stretch", key="dash_mixed"):
                subject = profile["subjects"][0] if profile.get("subjects") else "mathematics"
                go_to_quiz(subject, "mixed")

    section_title(
        "Your next best steps",
        "Recommendations update after every quiz, so this list stays current.",
        "Personalized",
    )
    render_recommendation_cards(recs, key_prefix="dash_reco")

    section_title("Topic mastery", "Based on your three most recent attempts per topic.")
    mastery_col, activity_col = st.columns([1.12, 1.08], gap="large")
    with mastery_col:
        with st.container(border=True):
            ordered_topics: list[str] = []
            for subject_slug in [
                slug for slug in profile.get("subjects", []) if slug in SUBJECTS
            ] + [slug for slug in SUBJECTS if slug not in profile.get("subjects", [])]:
                for topic in topics_for_subject(subject_slug):
                    if topic["slug"] in mastery and topic["slug"] not in ordered_topics:
                        ordered_topics.append(topic["slug"])
            for slug in mastery:
                if slug not in ordered_topics:
                    ordered_topics.append(slug)
            if ordered_topics:
                rows = "".join(
                    topic_mastery_row(slug, mastery.get(slug)) for slug in ordered_topics
                )
                st.html(rows)
            else:
                st.caption("Complete a quiz to start building your mastery map.")
            st.html(
                f"""
                <div class="lm-insight-card" style="margin-top:.85rem">
                  <h3>A note on mastery</h3>
                  <p>Each topic uses the average of its three most recent attempts, so improvement shows up quickly. Best scores are still kept in your history.</p>
                </div>
                """
            )

    with activity_col:
        st.markdown("#### Recent activity")
        activity = recent_activity(attempts, chats, limit=7)
        st.html(activity_html(activity))
        if weak:
            first = get_topic(weak[0]["topic_slug"])
            if first:
                if st.button(
                    f"Practise weakest topic: {first['title']}",
                    width="stretch",
                    key="dash_weak_quiz",
                ):
                    go_to_quiz(first["subject"], first["slug"])
        else:
            tip = STUDY_TIPS[date.today().toordinal() % len(STUDY_TIPS)]
            st.html(
                f"""
                <div class="lm-card" style="margin-top:.75rem;padding:1rem 1.05rem">
                  <div class="lm-mini-label">Study tip</div>
                  <div style="font-size:.76rem;line-height:1.55;color:var(--lm-muted)">{esc(tip)}</div>
                </div>
                """
            )

    _render_profile_settings(store, profile)
