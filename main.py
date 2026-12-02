"""Placeholder entry point; each competition branch rewrites this file
with its own one-liner.
"""

import pathlib

ENTRY = """Placeholder."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
