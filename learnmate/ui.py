"""Reusable UI helpers and HTML components."""

from __future__ import annotations

import html
from typing import Any, Iterable

import plotly.graph_objects as go
import streamlit as st

from .config import STYLE_PATH
from .content import get_subject, get_topic, subject_color, subject_icon, subject_name
from .progress import format_percent, parse_iso, relative_time, score_band


def inject_css() -> None:
    try:
        css = STYLE_PATH.read_text(encoding="utf-8")
    except OSError:
        return
    st.html(f"<style>{css}</style>")


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def initials(name: str) -> str:
    parts = [part for part in str(name).strip().split() if part]
    if not parts:
        return "L"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def badge(text: str, tone: str = "primary") -> str:
    return f'<span class="lm-pill lm-pill-{esc(tone)}">{esc(text)}</span>'


def avatar(name: str, size: int = 42, *, tone: str = "primary") -> str:
    return (
        f'<span class="lm-avatar lm-avatar-{esc(tone)}" '
        f'style="width:{size}px;height:{size}px;font-size:{max(12, size // 3)}px">'
        f"{esc(initials(name))}</span>"
    )


def page_header(eyebrow: str, title: str, subtitle: str) -> None:
    st.html(
        f"""
        <div class="lm-page-head">
          <div class="lm-eyebrow">{esc(eyebrow)}</div>
          <h1>{esc(title)}</h1>
          <p>{esc(subtitle)}</p>
        </div>
        """
    )


def section_title(title: str, subtitle: str | None = None, action: str | None = None) -> None:
    action_html = f'<span class="lm-section-action">{esc(action)}</span>' if action else ""
    subtitle_html = f"<p>{esc(subtitle)}</p>" if subtitle else ""
    st.html(
        f"""
        <div class="lm-section-head">
          <div><h2>{esc(title)}</h2>{subtitle_html}</div>
          {action_html}
        </div>
        """
    )


def metric_cards(items: Iterable[dict[str, Any]]) -> None:
    items = list(items)
    if not items:
        return
    columns = st.columns(len(items), gap="medium")
    for column, item in zip(columns, items):
        tone = item.get("tone", "primary")
        with column:
            st.html(
                f"""
                <div class="lm-metric-card lm-tone-{esc(tone)}">
                  <div class="lm-metric-top">
                    <span class="lm-metric-label">{esc(item.get("label", ""))}</span>
                    <span class="lm-metric-icon">{esc(item.get("icon", "✦"))}</span>
                  </div>
                  <div class="lm-metric-value">{esc(item.get("value", "—"))}</div>
                  <div class="lm-metric-caption">{esc(item.get("caption", ""))}</div>
                </div>
                """
            )


def progress_bar(percent: float | int | None, tone: str | None = None) -> str:
    value = 0.0 if percent is None else max(0.0, min(float(percent), 100.0))
    if tone is None:
        tone = "success" if value >= 80 else "warning" if value >= 60 else "danger"
    return (
        f'<div class="lm-progress" role="progressbar" aria-valuenow="{value:.0f}" '
        f'aria-valuemin="0" aria-valuemax="100">'
        f'<span class="lm-progress-fill lm-fill-{esc(tone)}" style="width:{value:.1f}%"></span>'
        f"</div>"
    )


def topic_mastery_row(topic_slug: str, mastery: dict[str, Any] | None) -> str:
    topic = get_topic(topic_slug)
    if not topic:
        return ""
    value = mastery["average"] if mastery else None
    label, tone = score_band(value)
    percent_text = format_percent(value) if value is not None else "Not started"
    return f"""
    <div class="lm-mastery-row">
      <div class="lm-mastery-main">
        <div class="lm-mastery-name">{esc(topic["title"])}</div>
        <div class="lm-mastery-sub">{esc(subject_name(topic["subject"]))} · {esc(label)}</div>
      </div>
      <div class="lm-mastery-bar">{progress_bar(value, tone)}</div>
      <div class="lm-mastery-value">{esc(percent_text)}</div>
    </div>
    """


def empty_state(icon: str, title: str, body: str) -> None:
    st.html(
        f"""
        <div class="lm-empty">
          <div class="lm-empty-icon">{esc(icon)}</div>
          <h3>{esc(title)}</h3>
          <p>{esc(body)}</p>
        </div>
        """
    )


def subject_chip(subject_slug: str, *, active: bool = False) -> str:
    subject = get_subject(subject_slug)
    if not subject:
        return ""
    cls = "lm-subject-chip lm-subject-chip-active" if active else "lm-subject-chip"
    return (
        f'<span class="{cls}" style="--chip-color:{esc(subject["color"])};'
        f'--chip-soft:{esc(subject["soft_color"])}">'
        f'{esc(subject["icon"])} {esc(subject["name"])}</span>'
    )


def score_ring(percent: float, *, size: int = 148) -> str:
    value = max(0.0, min(float(percent), 100.0))
    color = "#10B981" if value >= 80 else "#F59E0B" if value >= 60 else "#EF4444"
    label = "Excellent" if value >= 80 else "Good progress" if value >= 60 else "Keep practising"
    return f"""
    <div class="lm-score-wrap" style="--score:{value * 3.6:.1f}deg;--score-color:{color};--score-size:{size}px">
      <div class="lm-score-ring">
        <div class="lm-score-inner">
          <span class="lm-score-number">{value:.0f}%</span>
          <span class="lm-score-label">{esc(label)}</span>
        </div>
      </div>
    </div>
    """


def chart_theme(fig: go.Figure, *, height: int | None = None) -> go.Figure:
    fig.update_layout(
        font=dict(
            family="DM Sans, Segoe UI, system-ui, sans-serif",
            color="#475569",
            size=12,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=8, r=8, t=28, b=8),
        hoverlabel=dict(
            bgcolor="#0F172A",
            bordercolor="#0F172A",
            font=dict(color="#FFFFFF", size=12),
        ),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        showlegend=False,
    )
    if height:
        fig.update_layout(height=height)
    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor="#E2E8F0",
        tickfont=dict(size=11, color="#64748B"),
        automargin=True,
    )
    fig.update_yaxes(
        gridcolor="#EEF2F7",
        zeroline=False,
        tickfont=dict(size=11, color="#64748B"),
        automargin=True,
    )
    return fig


PLOTLY_CONFIG = {
    "displayModeBar": False,
    "responsive": True,
    "staticPlot": False,
    "scrollZoom": False,
}


def render_chart(fig: go.Figure, *, height: int | None = None) -> None:
    st.plotly_chart(
        chart_theme(fig, height=height),
        width="stretch",
        config=PLOTLY_CONFIG,
        theme=None,
    )


def activity_html(items: Iterable[dict[str, Any]]) -> str:
    items = list(items)
    if not items:
        return ""
    rows: list[str] = []
    for item in items:
        if item.get("kind") == "quiz":
            icon = "📝"
            tone = "primary"
            percent = item.get("percent")
            meta = f'<span class="lm-pill lm-pill-{esc(score_band(percent)[1])}">{esc(format_percent(percent))}</span>'
        else:
            icon = "💬"
            tone = "teal"
            meta = ""
        subject = subject_name(item.get("subject") or "") if item.get("subject") else "General"
        rows.append(
            f"""
            <div class="lm-activity-row">
              <div class="lm-activity-icon lm-tone-{esc(tone)}">{icon}</div>
              <div class="lm-activity-main">
                <div class="lm-activity-title">{esc(item.get("title", ""))}</div>
                <div class="lm-activity-detail">{esc(item.get("detail", ""))}</div>
                <div class="lm-activity-meta">{esc(subject)} · {esc(relative_time(item.get("created_at")))}</div>
              </div>
              <div class="lm-activity-score">{meta}</div>
            </div>
            """
        )
    return '<div class="lm-activity-list">' + "".join(rows) + "</div>"


def resource_card(resource: dict[str, Any]) -> str:
    url = esc(resource.get("url", "#"))
    return f"""
    <a class="lm-resource-card" href="{url}" target="_blank" rel="noopener noreferrer">
      <div class="lm-resource-icon">↗</div>
      <div>
        <div class="lm-resource-title">{esc(resource.get("title", ""))}</div>
        <div class="lm-resource-meta">{esc(resource.get("provider", ""))} · {esc(resource.get("type", "Resource"))}</div>
      </div>
    </a>
    """


def render_recommendation_cards(
    recs: Iterable[dict[str, Any]], *, key_prefix: str = "reco"
) -> None:
    """Shared recommendation cards with working action buttons."""
    recs = list(recs)
    if not recs:
        return
    columns = st.columns(len(recs), gap="medium")
    action_labels = {
        "review": "Practise now",
        "strengthen": "Level up",
        "explore": "Open topic",
        "maintain": "Keep sharp",
    }
    for index, (column, rec) in enumerate(zip(columns, recs)):
        topic = get_topic(rec["topic_slug"])
        if not topic:
            continue
        subject = get_subject(topic["subject"])
        mastery = rec.get("mastery")
        value_text = format_percent(mastery) if mastery is not None else "New topic"
        kind_label = {
            "review": "Review",
            "strengthen": "Build",
            "explore": "Explore",
            "maintain": "Maintain",
        }.get(rec.get("kind", "explore"), "Explore")
        with column:
            with st.container(border=True):
                st.html(
                    f"""
                    <div class="lm-reco-top">
                      <div class="lm-reco-icon" style="--reco-soft:{esc(subject['soft_color'])};--reco-color:{esc(subject['color'])}">
                        {esc(subject['icon'])}
                      </div>
                      <span class="lm-pill lm-pill-{'danger' if rec.get('kind') == 'review' else 'warning' if rec.get('kind') == 'strengthen' else 'primary'}">{esc(kind_label)}</span>
                    </div>
                    <div class="lm-reco-subject">{esc(subject['name'])}</div>
                    <div class="lm-reco-title">{esc(topic['title'])}</div>
                    <div class="lm-reco-reason">{esc(rec.get('reason', topic['summary']))}</div>
                    <div class="lm-reco-meta">
                      <span>{esc(value_text)}</span>
                      <span>·</span>
                      <span>{topic['minutes']} min read</span>
                    </div>
                    """
                )
                if st.button(
                    action_labels.get(rec.get("kind", "explore"), "Open topic"),
                    key=f"{key_prefix}_{rec['topic_slug']}",
                    type="primary" if index == 0 else "secondary",
                    width="stretch",
                ):
                    if rec.get("kind") == "explore":
                        go_to_resource(topic["subject"], topic["slug"])
                    else:
                        go_to_quiz(topic["subject"], topic["slug"])


def greeting() -> str:
    hour = __import__("datetime").datetime.now().hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"


def format_datetime(value: str | None) -> str:
    parsed = parse_iso(value)
    if parsed is None:
        return "—"
    return parsed.astimezone().strftime("%d %b %Y, %H:%M")


def topic_status_badge(percent: float | None) -> str:
    label, tone = score_band(percent)
    return badge(label, tone)


def set_page(page: str) -> None:
    st.session_state.active_page = page
    st.rerun()


def go_to_quiz(subject_slug: str, topic_slug: str | None = None) -> None:
    st.session_state.quiz_setup_subject = subject_slug
    if topic_slug:
        st.session_state.quiz_setup_topic = topic_slug
    st.session_state.active_page = "quiz"
    st.rerun()


def go_to_resource(subject_slug: str, topic_slug: str) -> None:
    st.session_state.resource_subject = subject_slug
    st.session_state.resource_topic = topic_slug
    st.session_state.active_page = "resources"
    st.rerun()


def ask_about_topic(topic_slug: str, prompt: str | None = None) -> None:
    topic = get_topic(topic_slug)
    if not topic:
        return
    st.session_state.tutor_subject = topic["subject"]
    st.session_state.tutor_topic = topic_slug
    st.session_state.pending_prompt = prompt or f"Explain {topic['title']}"
    st.session_state.active_page = "tutor"
    st.rerun()
