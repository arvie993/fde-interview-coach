"""Keep API tests isolated from a learner's actual practice history."""

import json

import pytest
from fastapi.testclient import TestClient

from app import data, scoring
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch) -> TestClient:
    question_data = [
        {"id": "dec-01", "round": "decomposition", "prompt": "Scope a pilot."},
        {"id": "beh-01", "round": "behavioral", "prompt": "Describe a challenge."},
    ]
    (tmp_path / "questions.json").write_text(json.dumps(question_data), encoding="utf-8")
    (tmp_path / "rubric.md").write_text("Score the answer.", encoding="utf-8")
    monkeypatch.setattr(data, "DATA_DIR", tmp_path)
    monkeypatch.setattr(scoring, "USE_MOCK", True)
    return TestClient(app)
