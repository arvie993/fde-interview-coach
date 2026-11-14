# arvie993's FDE Interview Coach

This is the finished, runnable app from the FDE Interview Coach demo. The
repository's `checkpoints/` directory remains available as the original,
step-by-step curriculum; this folder is the personal working app.

## Run locally

Requires Python 3.11+.

```sh
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs. The workflow is to choose a round with
`GET /rounds`, fetch a prompt with `GET /questions?round=decomposition`, submit
the answer and question ID to `POST /score`, and check the saved aggregate with
`GET /progress`.

The app runs without a key using a deterministic offline length/structure
estimate. It is not semantic feedback and should not be treated as an actual
evaluation of answer quality. To enable OpenAI scoring, set `OPENAI_API_KEY`
and optionally `OPENAI_MODEL` in the environment before starting the server.
Provider errors are returned rather than silently pretending an offline score
was produced.

## Data and privacy

Questions and the rubric are in `data/`. Scorecards are appended to
`data/results.json` using an atomic file replacement. If the file does not
exist yet, progress starts at zero. Result history is local and ignored by Git;
tests use temporary data and never modify a learner's history.

`GET /progress` returns the number of scored answers and the mean total score
rounded to one decimal place. The progress spec and task list are in
`specs/001-progress-endpoint/`.

## Tests and checks

From this directory:

```sh
python -m pytest -q
python -m ruff check .
python -m mypy
```

## Workshop integrations

Claude Code is optional for running the API. The project configuration also
includes `CLAUDE.md`, guarded hooks, a local interview-guides MCP server, an
interview-coach skill, the `/report` command, and the interview-coach subagent.
Claude Code authentication is separate from the optional OpenAI API key.
