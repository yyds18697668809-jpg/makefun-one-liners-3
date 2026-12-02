"""Release notes for a human: the snooze button now snoozes itself,
and willpower still crashes every Monday.
"""

import pathlib

RELEASE_NOTES = """v2.3: Fixed the alarm's snooze button, which now snoozes itself. Deprecated: the 6:30 a.m. run. Known issue: willpower still crashes every Monday at 7:04 a.m."""

# The bounty wants a single line.
assert "\n" not in RELEASE_NOTES.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(RELEASE_NOTES, encoding="utf-8")
