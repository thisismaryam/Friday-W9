# FRIDAY — Week 9 Evaluation Suite (`friday-w9`)

This starter set adds tracing, automated checks, and scoring to your FRIDAY server from Season 2. Copy these files into your new `friday-w9` repository alongside your existing FRIDAY server code, complete the remaining TODOs, and use the evaluation suite to measure and iterate on response quality.

## Repository Structure

* `friday/evals/trace.py` — Records one trace per `/chat` request and a span per step, redacting phone numbers and email addresses before writing output. Follow the top-level docstring to hook it into your `/chat` endpoint.
* `friday/evals/checks.py` — Houses response evaluation checks. `not_empty` is implemented; `dates_ok` and `short_enough` are left as TODOs.
* `friday/evals/score.py` — Runs FRIDAY across your evaluation dataset and outputs `score: passed/total` along with per-check results.
* `friday/evals/questions.jsonl` — Contains three sample test cases. Replace them with your own evaluation set (50 cases; at least 40 real examples).
* `friday/evals/FAILURES.md` and `PLAN.md` — Markdown templates with headings for documenting failure patterns and next steps.
* `tests/test_evals.py` — Test suite for the evaluation pipeline. Tests will fail initially until the check TODOs are completed and the dataset reaches 50 items.
* `.github/workflows/tests.yml` — Continuous integration workflow matching the setup used in earlier projects.

Each TODO references the lesson covering that concept.

## Setup and Running

Install dependencies first:

```bash
python -m pip install -r requirements.txt
# Or with uv:
uv pip install -r requirements.txt

```

*(Use `python3` instead of `python` on macOS or Linux if `python` is not on your `PATH`.)*

Run the unit tests:

```bash
python -m pytest

```

### Offline Mode (`--fake`)

To verify the scoring script without calling a live model or making network requests:

```bash
python friday/evals/score.py --fake

```

### Live Model Mode

To evaluate your actual FRIDAY server, configure the same three environment variables used in Season 2:

* `MODEL_BASE_URL`
* `MODEL_API_KEY`
* `FRIDAY_MODEL`

Once set, run:

```bash
python friday/evals/score.py

```

In live mode, `ask_friday` passes FRIDAY's system prompt (`SYSTEM` from `server/tools.py`) and each test case's `notes` to your configured model.

## Git Hygiene and Dependencies

* **Sensitive local data:** `.gitignore` already excludes `traces.jsonl` and `*.db` files because they can contain real conversation data and database records. Keep them out of version control.
* **Dependency updates:** If you install extra packages, update `requirements.txt` so the grading/checker environment installs exact versions:

```bash
pip freeze > requirements.txt
# Or with uv:
uv pip freeze > requirements.txt

```