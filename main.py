"""Museum placard from 3026: a 2026 remote control, pressed 4,112 times a year,
excavated from sofa crevices where scholars believe it migrated seasonally.
"""

import pathlib

PLACARD = """Remote control, plastic, 2026: pressed 4,112 times a year, mostly to mute adverts, and routinely excavated from sofa crevices, where scholars believe it migrated seasonally."""

# The bounty wants a single sentence of museum copy, held to the character limit.
assert PLACARD.strip().count(".") == 1, "entry must be a single sentence"
assert len(PLACARD) <= 200, "entry exceeds the character limit"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(PLACARD, encoding="utf-8")
