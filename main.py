"""The dinner-table argument: pineapple on pizza is fine — the real crime
is eating it with a knife and fork while lecturing everyone about tradition.
"""

import pathlib

DINNER_TABLE = """Pineapple on pizza is fine. The real crime is eating it with a knife and fork, then lecturing everyone else about tradition."""

# The bounty wants a single line of at most 180 characters, about 25 words.
assert "\n" not in DINNER_TABLE.strip(), "entry must be a single line"
assert len(DINNER_TABLE) <= 180, "entry exceeds the 180-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(DINNER_TABLE, encoding="utf-8")
