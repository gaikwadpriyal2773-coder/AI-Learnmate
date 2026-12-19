from __future__ import annotations

from pathlib import Path

import pytest

from learnmate.database import Store


@pytest.fixture()
def store(tmp_path: Path) -> Store:
    database = Store(tmp_path / "test.db")
    database.initialize(seed_demo=False)
    return database


@pytest.fixture()
def demo_store(tmp_path: Path) -> Store:
    database = Store(tmp_path / "demo.db")
    database.initialize(seed_demo=True)
    return database
