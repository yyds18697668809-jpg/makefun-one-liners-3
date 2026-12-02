"""Selling ice to a penguin: skip the glacier, this is the ice poured at
every emperor wedding — and your colony is still crunching the free stuff.
"""

import pathlib

SELL_ICE = """Skip the glacier: this ice is flake-cut for flippers, filtered twice, and poured at every emperor wedding this season. Your colony is the last one still crunching the free stuff."""

# The bounty wants a single line of at most 199 characters.
assert "\n" not in SELL_ICE.strip(), "entry must be a single line"
assert len(SELL_ICE) <= 199, "entry exceeds the 199-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(SELL_ICE, encoding="utf-8")
