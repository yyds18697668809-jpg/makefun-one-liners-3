"""The 1 kg high-protein pizza: a chicken-breast crust, 94 g of protein,
eats like a cheat meal, logs like a gym meal.
"""

import pathlib

PIZZA_PITCH = """One kilo, 94g protein: a chicken-breast crust, low-fat mozzarella, spinach, tomato base. It eats like a cheat meal, logs like a gym meal, and the only heavy thing is the plate."""

# The bounty wants one short text making the case for the pizza.
assert "\n" not in PIZZA_PITCH.strip(), "entry must be a single line"
assert len(PIZZA_PITCH) <= 200, "entry is not a short text"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(PIZZA_PITCH, encoding="utf-8")
