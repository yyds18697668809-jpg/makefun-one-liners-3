"""One star for Earth: it charges eight hours of sleep a night as rent,
no refunds — and still wakes you at 4:12 a.m. to re-read an email from 2019.
"""

import pathlib

ONE_STAR_EARTH = """One star. Earth charges eight hours of sleep a night as rent, no refunds, and still wakes you at 4:12 a.m. to re-read an email from 2019."""

# The bounty wants one plain-text line under 160 characters.
assert "\n" not in ONE_STAR_EARTH.strip(), "entry must be a single line"
assert len(ONE_STAR_EARTH) < 160, "entry exceeds the 160-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ONE_STAR_EARTH, encoding="utf-8")
