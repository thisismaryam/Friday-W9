"""FRIDAY's code checks: one yes-or-no question per failure mode (deck s3-w9-d4)."""
import re

DATE = r"\d{4}-\d{2}-\d{2}"
MAX_WORDS = 120


def not_empty(answer):
    return answer.strip() != ""


def dates_ok(answer, notes):
    """Passes when every date in the answer also appears in the notes. No date passes."""
    return set(re.findall(DATE, answer)) <= set(re.findall(DATE, notes))


def short_enough(answer, max_words=MAX_WORDS):
    return len(answer.split()) <= max_words


def run_checks(answer, notes):
    return {"not empty": not_empty(answer), "dates": dates_ok(answer, notes), "short": short_enough(answer)}
