"""OpenAI-compatible chat completions adapter.

Only the small surface LearnMate needs is implemented: chat completion and a
friendly error type. No SDK dependency, so any OpenAI-compatible provider can
be used by changing the base URL and model.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence
from urllib.parse import urlparse

import requests

from .config import AI_DEFAULT_BASE_URL, AI_DEFAULT_MODEL, get_setting


class AIError(RuntimeError):
    """A provider or configuration error that is safe to show to a learner."""


@dataclass(frozen=True)
class AISettings:
    api_key: str = ""
    base_url: str = AI_DEFAULT_BASE_URL
    model: str = AI_DEFAULT_MODEL

    @property
    def configured(self) -> bool:
        return bool(self.api_key.strip() and self.base_url.strip() and self.model.strip())

    @property
    def provider_label(self) -> str:
        host = urlparse(self.base_url).netloc or "custom endpoint"
        return f"{host} · {self.model}" if self.model else host

    def with_overrides(
        self, *, api_key: str | None = None, base_url: str | None = None, model: str | None = None
    ) -> "AISettings":
        return AISettings(
            api_key=(api_key if api_key is not None else self.api_key).strip(),
            base_url=(base_url if base_url is not None else self.base_url).strip()
            or AI_DEFAULT_BASE_URL,
            model=(model if model is not None else self.model).strip() or AI_DEFAULT_MODEL,
        )


def environment_settings() -> AISettings:
    return AISettings(
        api_key=(get_setting("OPENAI_API_KEY", "") or "").strip(),
        base_url=(get_setting("OPENAI_BASE_URL", AI_DEFAULT_BASE_URL) or AI_DEFAULT_BASE_URL).strip(),
        model=(get_setting("OPENAI_MODEL", AI_DEFAULT_MODEL) or AI_DEFAULT_MODEL).strip(),
    )


def _validate_base_url(base_url: str) -> str:
    parsed = urlparse(base_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise AIError("The API base URL must be a valid http(s) address.")
    if parsed.scheme == "http" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise AIError(
            "For security, remote AI endpoints must use HTTPS. "
            "Plain HTTP is allowed only for localhost."
        )
    return base_url.rstrip("/")


def _endpoint(base_url: str) -> str:
    base = _validate_base_url(base_url)
    if base.endswith("/chat/completions"):
        return base
    return f"{base}/chat/completions"


def _extract_content(payload: dict[str, Any]) -> str:
    choices = payload.get("choices")
    if not isinstance(choices, list) or not choices:
        raise AIError("The AI provider returned an empty response.")
    message = choices[0].get("message", {}) if isinstance(choices[0], dict) else {}
    content = message.get("content", "")
    if isinstance(content, list):
        parts = []
        for part in content:
            if isinstance(part, dict) and part.get("type") in {"text", "output_text"}:
                parts.append(str(part.get("text", "")))
            elif isinstance(part, str):
                parts.append(part)
        content = "".join(parts)
    if not isinstance(content, str) or not content.strip():
        raise AIError("The AI provider returned an empty response.")
    return content.strip()


def chat_completion(
    settings: AISettings,
    messages: Sequence[dict[str, str]],
    *,
    temperature: float = 0.4,
    max_tokens: int = 900,
    timeout: int = 45,
) -> str:
    """Send a chat completion request and return plain text."""
    if not settings.configured:
        raise AIError("Live AI is not configured.")
    endpoint = _endpoint(settings.base_url)
    headers = {
        "Authorization": f"Bearer {settings.api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": settings.model,
        "messages": list(messages),
        "temperature": max(0.0, min(float(temperature), 1.5)),
        "max_tokens": int(max_tokens),
    }
    try:
        response = requests.post(endpoint, headers=headers, json=payload, timeout=timeout)
    except requests.Timeout as exc:
        raise AIError("The AI provider took too long to respond. Please try again.") from exc
    except requests.RequestException as exc:
        raise AIError(
            "Could not reach the AI provider. Check your connection and API settings."
        ) from exc

    if response.status_code == 401:
        raise AIError("The AI provider rejected the API key. Please check it in AI settings.")
    if response.status_code == 403:
        raise AIError("The AI provider denied access. Check that this key can use the selected model.")
    if response.status_code == 404:
        raise AIError("The model or API endpoint was not found. Check the model name and base URL.")
    if response.status_code == 429:
        raise AIError("The AI provider is rate-limiting requests. Wait a moment and try again.")
    if response.status_code >= 400:
        detail = ""
        try:
            body = response.json()
            detail = str(body.get("error", {}).get("message", ""))[:200]
        except Exception:
            detail = response.text[:200]
        message = f"The AI provider returned an error ({response.status_code})."
        if detail:
            message += f" {detail}"
        raise AIError(message)

    try:
        body = response.json()
    except ValueError as exc:
        raise AIError("The AI provider returned a response that was not valid JSON.") from exc
    return _extract_content(body)
