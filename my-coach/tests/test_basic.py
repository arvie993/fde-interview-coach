"""Endpoint tests run against temporary practice data."""


def test_rounds_not_empty(client) -> None:
    resp = client.get("/rounds")
    assert resp.status_code == 200
    assert "decomposition" in resp.json()


def test_questions_for_round(client) -> None:
    resp = client.get("/questions", params={"round": "decomposition"})
    assert resp.status_code == 200
    assert len(resp.json()) >= 1


def test_questions_unknown_round_returns_404(client) -> None:
    resp = client.get("/questions", params={"round": "does-not-exist"})
    assert resp.status_code == 404


def test_health(client) -> None:
    assert client.get("/health").json() == {"status": "ok"}
