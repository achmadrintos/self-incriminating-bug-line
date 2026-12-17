"""Self-incriminating bug-line entry: the reporter is the culprit."""

from os import environ
from pathlib import Path

SUBJECT_LINE = (
    "BUG: Calendar still reminds me of my ex's birthday because Past Me "
    "set it to repeat yearly with the note 'never forget, coward'"
)
SUBJECT_LIMIT = 200


def bug_report() -> str:
    """Check the one-line gate before handing the subject over."""
    if "\n" in SUBJECT_LINE or not SUBJECT_LINE.strip():
        raise ValueError("subject must stay on one non-blank line")
    if len(SUBJECT_LINE) > SUBJECT_LIMIT:
        raise ValueError(f"subject is {len(SUBJECT_LINE)} chars; gate is {SUBJECT_LIMIT}")
    return SUBJECT_LINE + chr(10)


def deliver() -> Path:
    outbox = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outbox.mkdir(parents=True, exist_ok=True)
    filed = outbox / "entry.txt"
    filed.write_text(bug_report(), encoding="utf-8")
    return filed


if __name__ == "__main__":
    deliver()
