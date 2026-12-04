# FRIDAY's first test (week 9)

The starter for the week 9 project, friday-w9. Copy these files into your new repo, next to the FRIDAY server you
copied from Season 2. (Rewrite this page in your own words when you are done: a stranger should be able to run the
test from it.)

## What is here

- `friday/evals/trace.py`: one trace per `/chat` call, a span per step, phone numbers and emails hidden before
  saving. Wire it into your own `/chat` route (the docstring at the top shows how).
- `friday/evals/checks.py`: the code checks. `not_empty` is done for you; `dates_ok` and `short_enough` are TODOs.
- `friday/evals/score.py`: runs FRIDAY on every question and prints `score: passed/total` and a line per check.
- `friday/evals/questions.jsonl`: three made-up example cases. Replace them with your 50 (at least 40 real).
- `friday/evals/FAILURES.md` and `PLAN.md`: the headings to fill in.
- `tests/test_evals.py`: ready tests. Red until the TODOs are filled in, and until you have 50 questions.
- `.github/workflows/tests.yml`: the same tests workflow as your earlier projects.

Every TODO names the lesson that teaches it.

## Run it

```
python -m pip install -r requirements.txt      # with uv: uv pip install -r requirements.txt
python -m pytest
python friday/evals/score.py --fake
```

On a Mac or Linux, type `python3` if `python` is not found. `--fake` runs a pretend FRIDAY with no network. Without
`--fake`, `score.py` asks your real FRIDAY: `ask_friday` sends FRIDAY's own instructions (`SYSTEM` from your
`server/tools.py`) and each case's `notes` to your model. Set the same three settings as your Season 2 FRIDAY first:
`MODEL_BASE_URL`, `MODEL_API_KEY` and `FRIDAY_MODEL`.

## Keep out of Git

`traces.jsonl` and your database file hold real messages, so `.gitignore` already leaves out `traces.jsonl` and
`*.db`. If you add packages, pin them again with `pip freeze > requirements.txt` (with uv: `uv pip freeze >
requirements.txt`, as in Season 1 week 3): the checker installs only those.
