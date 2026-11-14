"""All JSON access, including process-local serialized, atomic result writes."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from threading import RLock

from pydantic import TypeAdapter

from .config import DATA_DIR
from .models import Question, StoredResult

_RESULTS_LOCK = RLock()


def load_questions(round: str | None = None) -> list[Question]:
    questions = TypeAdapter(list[Question]).validate_json(
        (DATA_DIR / "questions.json").read_text(encoding="utf-8")
    )
    return [question for question in questions if round is None or question.round == round]


def load_rounds() -> list[str]:
    return list(dict.fromkeys(question.round for question in load_questions()))


def load_rubric() -> str:
    return (DATA_DIR / "rubric.md").read_text(encoding="utf-8")


def load_results() -> list[StoredResult]:
    path = DATA_DIR / "results.json"
    with _RESULTS_LOCK:
        if not path.exists():
            return []
        return TypeAdapter(list[StoredResult]).validate_json(path.read_text(encoding="utf-8"))


def save_result(record: StoredResult) -> None:
    with _RESULTS_LOCK:
        results = load_results()
        results.append(record)
        path = DATA_DIR / "results.json"
        temporary: Path | None = None
        try:
            with NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=DATA_DIR,
                prefix=".results-",
                suffix=".tmp",
                delete=False,
            ) as output:
                temporary = Path(output.name)
                json.dump([result.model_dump() for result in results], output, indent=2)
            temporary.replace(path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
