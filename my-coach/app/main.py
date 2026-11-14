"""arvie993's local FDE interview practice API."""

import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from openai import OpenAIError
from pydantic import ValidationError

from . import data, scoring
from .models import ProgressResponse, Question, ScoreRequest, ScoreResponse, StoredResult

logger = logging.getLogger(__name__)
app = FastAPI(
    title="arvie993's FDE Interview Prep Assistant",
    description="Local interview rounds, rubric scorecards, and persisted practice progress.",
)


@app.exception_handler(OSError)
@app.exception_handler(ValueError)
@app.exception_handler(ValidationError)
async def practice_data_error(request: Request, exc: Exception) -> JSONResponse:
    logger.error("Practice data operation failed for %s", request.url.path, exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Unable to read or save practice data"},
    )


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check — handy for confirming the server is up."""
    return {"status": "ok"}


@app.get("/rounds")
def get_rounds() -> list[str]:
    """List the available interview round types."""
    return data.load_rounds()


@app.get("/questions")
def get_questions(round: str) -> list[Question]:
    """Return the questions for one round, e.g. /questions?round=decomposition."""
    questions = data.load_questions(round=round)
    if not questions:
        raise HTTPException(status_code=404, detail=f"No questions for round '{round}'")
    return questions


@app.post("/score")
def post_score(request: ScoreRequest) -> ScoreResponse:
    questions = data.load_questions(request.round)
    if not any(question.id == request.question_id for question in questions):
        raise HTTPException(status_code=404, detail="Question not found in the selected round")
    try:
        result = scoring.score_answer(request.answer)
    except (OpenAIError, ValidationError, ValueError, IndexError) as exc:
        logger.error("Scoring failed", exc_info=exc)
        raise HTTPException(
            status_code=502,
            detail="Scoring provider returned no valid scorecard",
        ) from exc
    data.save_result(
        StoredResult(
            round=request.round,
            question_id=request.question_id,
            total=result.total,
            max=result.max,
            categories=result.categories,
        )
    )
    return result


@app.get("/progress")
def get_progress() -> ProgressResponse:
    results = data.load_results()
    count = len(results)
    average = round(sum(result.total for result in results) / count, 1) if count else 0
    return ProgressResponse(rounds_practised=count, average_total=average)
