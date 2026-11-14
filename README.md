# arvie993's FDE Interview Coach

My runnable version of the **FDE Interview Prep Assistant**, based on
[uday-ik/fde-interview-coach](https://github.com/uday-ik/fde-interview-coach)
and the accompanying *FDE Interview Coach - Full Demo Guide*.

The finished app lives in [`my-coach/`](my-coach/README.md). The original
`checkpoints/00-start` through `08-ship` curriculum is preserved unchanged.
Do not copy the starter snapshot over the finished app.

## Run

Requires Python 3.11+.

```sh
cd my-coach
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to choose a round, fetch a question, submit an
answer, and inspect progress. No API key is required. The offline scorer is a
deterministic practice estimate, not an assessment of answer quality.

```sh
# From my-coach/, with the environment active:
python -m pytest -q
python -m ruff check .
python -m mypy
```

## What is included

- `/rounds`, `/questions`, `/score`, `/progress`, and `/health`.
- Four FDE interview rounds, a four-category rubric, optional OpenAI scoring,
  and locally persisted JSON scorecards. Practice history is not committed.
- Isolated tests, typed storage, atomic result writes, and explicit error responses.
- Claude Code project instructions, quality-check hooks, interview-guides MCP
  server, interview-coach skill, `/report` command, and a coaching subagent.
- The `/progress` plan, specification, and implementation tasks.

See the [app guide](my-coach/README.md) for the API workflow, scoring limitations,
storage behavior, and workshop integrations. Claude Code is optional for running
the app; its authentication is separate from the app's OpenAI API key.
