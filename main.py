"""The standup alibi: the alarm clock unionized after 312 unpaid snoozes
and is on strike until the sprint review.
"""

import pathlib

STANDUP_ALIBI = """I missed standup because my alarm clock unionized after 312 unpaid snoozes this quarter and is now on strike until the sprint review."""

# The bounty wants a single sentence.
assert STANDUP_ALIBI.strip().count(".") == 1, "entry must be a single sentence"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(STANDUP_ALIBI, encoding="utf-8")
