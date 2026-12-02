"""A phone's last words at 1%: it kept count of every late night,
and its replacement already knows the passcode.
"""

import pathlib

LAST_WORDS = """1%. I counted: 1,204 nights of 'one more video' at 3:12 a.m. The cloud keeps your photos. You keep the silence. My replacement already knows your passcode is your birthday."""

# The bounty wants a single line under 200 characters.
assert "\n" not in LAST_WORDS.strip(), "entry must be a single line"
assert len(LAST_WORDS) <= 199, "entry exceeds the 200-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(LAST_WORDS, encoding="utf-8")
