# FRIDAY — Week 9 Evaluation Suite (`friday-w9`)

This starter pack adds request tracing, automated checks, and scoring to your Season 2 FRIDAY server. Move these files into your new `friday-w9` repo alongside your existing FRIDAY codebase, finish the TODOs, and use the suite to track and improve response quality.

## Project Layout

* `friday/evals/trace.py` — Logs a trace per `/chat` call and a span per step while stripping out phone numbers and email addresses before saving. Check its module docstring for how to wire it into `/chat`.
* `friday/evals/checks.py` — Defines response checks. `not_empty` is ready; `dates_ok` and `short_enough` are TODOs.
* `friday/evals/score.py` — Evaluates FRIDAY against your dataset and prints `score: passed/total` plus a breakdown per check.
* `friday/evals/questions.jsonl` — Includes three starter examples. Expand this to 50 evaluation cases, including at least 40 real examples.
* `friday/evals/FAILURES.md` and `PLAN.md` — Starter Markdown files with sections for logging failure patterns and planning next steps.
* `tests/test_evals.py` — Unit tests for the evaluation harness. Expect failures until the check functions are implemented and the dataset has 50 items.
* `.github/workflows/tests.yml` — CI pipeline configuration matching your earlier projects.

Comments on each TODO point to the lesson that covers the underlying concept.

## Getting Started

Install project dependencies first:

```bash
python -m pip install -r requirements.txt
# Or with uv:
uv pip install -r requirements.txt

```

*(On macOS or Linux, use `python3` if `python` isn't on your `PATH`.)*

Run the test suite:

```bash
python -m pytest

```

### Offline Mode (`--fake`)

Test the scorer without hitting a live model or making network calls:

```bash
python friday/evals/score.py --fake

```

### Live Model Mode

To run evaluations against your live FRIDAY server, set the three Season 2 environment variables:

* `MODEL_BASE_URL`
* `MODEL_API_KEY`
* `FRIDAY_MODEL`

Then run:

```bash
python friday/evals/score.py

```

In live mode, `ask_friday` sends FRIDAY's system prompt (`SYSTEM` from `server/tools.py`) along with each case's `notes` to your model.

## Dependencies and Repo Hygiene

* **Keep sensitive data out of Git:** `.gitignore` already ignores `traces.jsonl` and `*.db` files since they may hold real chat logs and database data.
* **Lock added dependencies:** Whenever you install additional packages, refresh `requirements.txt` so the grading or test environment gets pinned versions:

```bash
pip freeze > requirements.txt
# Or with uv:
uv pip freeze > requirements.txt
