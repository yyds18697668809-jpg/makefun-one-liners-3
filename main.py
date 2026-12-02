"""Programmer horoscope: Mercury enters the deploy pipeline, the stars advise
against shipping on Friday — but the stars have never met the manager.
"""

import pathlib

HOROSCOPE = """Capricorn: Mercury enters your deploy pipeline today. The stars advise against shipping on Friday. The stars have never met your manager."""

# The bounty wants one line, a horoscope for a programmer, under 160 characters.
assert "\n" not in HOROSCOPE.strip(), "entry must be a single line"
assert len(HOROSCOPE) < 160, "entry exceeds the 160-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(HOROSCOPE, encoding="utf-8")
