"""An AI agent's week: Monday summarize, Tuesday apologize, Wednesday
re-summarize the apologies — Friday, replaced by a shorter prompt.
"""

import pathlib

AI_WEEK = """Monday I summarized 400 emails. Tuesday I apologized for them. Wednesday I re-summarized the apologies. Friday I was replaced by a shorter prompt."""

# The bounty wants a single line of 160 characters or fewer.
assert "\n" not in AI_WEEK.strip(), "entry must be a single line"
assert len(AI_WEEK) <= 160, "entry exceeds the 160-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(AI_WEEK, encoding="utf-8")
