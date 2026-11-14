"""Score and progress API behavior tests."""

from app import scoring
from app.models import CategoryScore


def test_compute_total_sums_every_category() -> None:
    cats = [CategoryScore(name=n, score=3, feedback="") for n in scoring.RUBRIC_CATEGORIES]
    assert scoring.compute_total(cats) == 12


def test_score_endpoint_persists_scorecard(client) -> None:
    resp = client.post(
        "/score",
        json={"round": "decomposition", "question_id": "dec-01", "answer": "line\n" * 6},
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == sum(c["score"] for c in body["categories"])
    assert body["max"] == 20
    progress = client.get("/progress").json()
    assert progress == {"rounds_practised": 1, "average_total": body["total"]}


def test_scores_stay_within_bounds(client) -> None:
    """Every category score must sit inside the rubric's 0..5 range."""
    resp = client.post(
        "/score",
        json={"round": "behavioral", "question_id": "beh-01", "answer": "short"},
    )
    assert resp.status_code == 200
    for category in resp.json()["categories"]:
        assert 0 <= category["score"] <= 5


def test_progress_empty_results(client) -> None:
    resp = client.get("/progress")
    assert resp.status_code == 200
    assert resp.json() == {"rounds_practised": 0, "average_total": 0.0}


def test_progress_rounds_average_to_one_decimal(client) -> None:
    answers = ["short", "a" * 240 + "\n", "a" * 240 + "\n"]
    totals = []
    for answer in answers:
        response = client.post(
            "/score",
            json={
                "round": "decomposition",
                "question_id": "dec-01",
                "answer": answer,
            },
        )
        assert response.status_code == 200
        totals.append(response.json()["total"])
    assert client.get("/progress").json() == {
        "rounds_practised": 3,
        "average_total": round(sum(totals) / len(totals), 1),
    }


def test_score_rejects_unknown_question_for_round(client) -> None:
    response = client.post(
        "/score",
        json={"round": "decomposition", "question_id": "beh-01", "answer": "A valid answer"},
    )
    assert response.status_code == 404


def test_score_rejects_blank_answer(client) -> None:
    response = client.post(
        "/score",
        json={"round": "decomposition", "question_id": "dec-01", "answer": "  "},
    )
    assert response.status_code == 422
