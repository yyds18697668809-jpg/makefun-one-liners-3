"""SNOOZE QUEST: you are the alarm clock, your hero keeps hitting you —
get him to the dungeon before the dragon files a noise complaint.
"""

import pathlib

GAME_PITCH = """SNOOZE QUEST: you're the alarm clock, and your hero keeps hitting you. Get him to the dungeon before the dragon files a noise complaint."""

# The bounty wants one line, no more than 140 characters.
assert "\n" not in GAME_PITCH.strip(), "entry must be a single line"
assert len(GAME_PITCH) <= 140, "entry exceeds the 140-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(GAME_PITCH, encoding="utf-8")
