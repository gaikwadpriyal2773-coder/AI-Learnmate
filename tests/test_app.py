from __future__ import annotations

from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_app_boots_and_demo_navigation(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.setenv("LEARNMATE_DB_PATH", str(tmp_path / "app-test.db"))

    app_file = Path(__file__).resolve().parent.parent / "app.py"
    at = AppTest.from_file(str(app_file), default_timeout=30)
    at.run()
    assert not at.exception, [str(exception) for exception in at.exception]
    assert at.get_by_key("welcome_demo_button") is not None

    at.get_by_key("welcome_demo_button").click().run()
    assert not at.exception, [str(exception) for exception in at.exception]

    for page in ("home", "tutor", "subjects", "resources", "quiz", "dashboard"):
        at.get_by_key(f"nav_{page}").click().run()
        assert not at.exception, (page, [str(exception) for exception in at.exception])
