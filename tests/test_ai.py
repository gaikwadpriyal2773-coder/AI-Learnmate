from __future__ import annotations

import pytest

from learnmate.ai import AIError, AISettings, _endpoint, _validate_base_url


def test_settings_configured() -> None:
    assert not AISettings().configured
    assert AISettings(api_key="sk-test").configured


def test_settings_overrides() -> None:
    settings = AISettings(api_key="a", base_url="https://example.com/v1", model="m")
    updated = settings.with_overrides(api_key="b")
    assert updated.api_key == "b"
    assert updated.base_url == "https://example.com/v1"


def test_endpoint_appends_chat_completions() -> None:
    assert _endpoint("https://api.openai.com/v1") == "https://api.openai.com/v1/chat/completions"
    assert (
        _endpoint("https://api.openai.com/v1/chat/completions")
        == "https://api.openai.com/v1/chat/completions"
    )


def test_remote_plain_http_is_rejected() -> None:
    with pytest.raises(AIError):
        _validate_base_url("http://example.com/v1")


def test_local_plain_http_is_allowed() -> None:
    assert _validate_base_url("http://localhost:1234/v1") == "http://localhost:1234/v1"


def test_invalid_url_rejected() -> None:
    with pytest.raises(AIError):
        _validate_base_url("not-a-url")
