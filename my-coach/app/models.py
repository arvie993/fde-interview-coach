"""Validated API and persistence schemas."""

from pydantic import BaseModel, Field, field_validator


class Question(BaseModel):
    id: str
    round: str
    prompt: str


class ScoreRequest(BaseModel):
    round: str = Field(min_length=1)
    question_id: str = Field(min_length=1)
    answer: str = Field(min_length=1)

    @field_validator("answer")
    @classmethod
    def reject_blank_answer(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Answer must not be blank")
        return value


class CategoryScore(BaseModel):
    name: str
    score: int = Field(ge=0, le=5)
    max: int = Field(default=5, ge=5, le=5)
    feedback: str


class ScoreResponse(BaseModel):
    total: int = Field(ge=0, le=20)
    max: int = Field(ge=20, le=20)
    categories: list[CategoryScore] = Field(min_length=4, max_length=4)
    summary: str


class StoredResult(BaseModel):
    round: str
    question_id: str
    total: int = Field(ge=0, le=20)
    max: int = Field(ge=20, le=20)
    # Older tutorial results have totals but no category breakdown.
    categories: list[CategoryScore] = Field(default_factory=list)


class ProgressResponse(BaseModel):
    rounds_practised: int
    average_total: float
