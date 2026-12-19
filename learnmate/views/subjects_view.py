"""Subject browser page."""

from __future__ import annotations

from typing import Any

import streamlit as st

from ..ai import AISettings
from ..content import SUBJECTS, get_subject, subject_list, topics_for_subject
from ..database import Store
from ..progress import build_mastery, format_percent, subject_stats
from ..ui import (
    badge,
    esc,
    go_to_quiz,
    go_to_resource,
    metric_cards,
    page_header,
    progress_bar,
    section_title,
)


def render(store: Store, profile: dict[str, Any], settings: AISettings) -> None:
    attempts = store.get_attempts(int(profile["id"]))
    mastery = build_mastery(attempts)
    stats = {item["subject"]: item for item in subject_stats(attempts)}
    selected = set(profile.get("subjects", []))

    page_header(
        "Subjects",
        "Explore the learning library",
        "Six subjects, eighteen focused topics and a practice quiz behind every concept. Pick a subject to see the notes and your progress.",
    )

    metric_cards(
        [
            {
                "label": "Subjects",
                "value": "6",
                "caption": "Mathematics to English",
                "icon": "📚",
                "tone": "primary",
            },
            {
                "label": "Topics",
                "value": "18",
                "caption": "Curated study notes",
                "icon": "📖",
                "tone": "teal",
            },
            {
                "label": "Practice questions",
                "value": "90",
                "caption": "Explanations included",
                "icon": "✅",
                "tone": "green",
            },
            {
                "label": "Your subjects",
                "value": str(len(selected)),
                "caption": "Selected in your profile",
                "icon": "🎯",
                "tone": "amber",
            },
        ]
    )

    st.write("")
    mine_only = st.toggle(
        "Show only my subjects",
        value=False,
        key="subjects_mine_only",
    )

    shown = [
        subject
        for subject in subject_list()
        if not mine_only or subject["slug"] in selected
    ]
    if not shown:
        st.info("No subjects selected yet. Update your profile from the dashboard.")
        return

    section_title("Browse by subject", "Open a topic, or jump straight into a mixed quiz.")

    for row_start in range(0, len(shown), 2):
        row = shown[row_start : row_start + 2]
        columns = st.columns(2, gap="large")
        for column, subject in zip(columns, row):
            slug = subject["slug"]
            subject_stat = stats.get(slug)
            average = subject_stat["average"] if subject_stat else None
            topic_rows: list[str] = []
            for topic in topics_for_subject(slug):
                item = mastery.get(topic["slug"])
                dot_class = "lm-topic-dot lm-topic-dot-done" if item else "lm-topic-dot"
                value = (
                    f'{format_percent(item["average"])}'
                    if item
                    else "New"
                )
                topic_rows.append(
                    f"""
                    <div class="lm-topic-line">
                      <span class="{dot_class}"></span>
                      <span style="flex:1">{esc(topic["title"])}</span>
                      <span style="font-size:.66rem;color:var(--lm-faint)">{esc(value)}</span>
                    </div>
                    """
                )
            with column:
                with st.container(border=True):
                    st.html(
                        f"""
                        <div class="lm-subject-head">
                          <div class="lm-subject-icon" style="--subject-soft:{esc(subject["soft_color"])}">{esc(subject["icon"])}</div>
                          <div style="flex:1">
                            <div class="lm-subject-name">{esc(subject["name"])}</div>
                            <div class="lm-subject-count">{len(subject["topics"])} topics · {esc(subject["tagline"])}</div>
                          </div>
                          {badge("In your plan", "success") if slug in selected else ""}
                        </div>
                        <p class="lm-subject-desc">{esc(subject["description"])}</p>
                        <div class="lm-topic-list">{"".join(topic_rows)}</div>
                        <div style="display:flex;justify-content:space-between;font-size:.68rem;color:var(--lm-muted);margin-bottom:.3rem">
                          <span>Recent subject average</span><strong>{esc(format_percent(average) if average is not None else "Not started")}</strong>
                        </div>
                        {progress_bar(average, None)}
                        """
                    )
                    b1, b2 = st.columns(2, gap="small")
                    if b1.button(
                        "Explore topics",
                        type="primary",
                        width="stretch",
                        key=f"subject_open_{slug}",
                    ):
                        first = subject["topics"][0]
                        go_to_resource(slug, first)
                    if b2.button(
                        "Mixed quiz",
                        width="stretch",
                        key=f"subject_quiz_{slug}",
                    ):
                        go_to_quiz(slug, "mixed")

    st.html(
        """
        <div class="lm-sdg-card" style="margin-top:1.4rem">
          <div class="lm-sdg-icon">💡</div>
          <div>
            <h3>Not sure where to begin?</h3>
            <p>
              Start with the subject you chose in your profile. A short mixed quiz gives
              you a baseline, then the dashboard can point to the topics that need attention.
              You can also ask the tutor for a recommendation in plain language.
            </p>
          </div>
        </div>
        """
    )
