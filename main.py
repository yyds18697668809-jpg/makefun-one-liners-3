"""One pack of instant noodles, seriously upgraded: exact amounts for the
broth boost, protein, vegetables, egg and toppings, steps with times and
heat, two variations, three tips.
"""

import pathlib

RECIPE_ONE_PACK = """One pack, seriously upgraded.
Broth boost: 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp, 1 garlic clove, minced. Protein: 80 g sliced chicken thigh + 1 egg. Vegetables: 60 g mushrooms, 40 g spinach. Toppings: 2 spring onions, sliced, 1 tsp toasted sesame seeds.
1. Boil 500 ml water. Cook the noodles 2 minutes on high, drain, and save 150 ml of the water.
2. Same pot, medium heat: fry the garlic 30 seconds, then add the saved water, soy, sesame oil and chilli crisp. Simmer 1 minute.
3. Add the chicken and mushrooms, simmer 3 minutes until cooked. Stir in the noodles, spinach and the seasoning sachet, 30 seconds.
4. Fry the egg sunny-side up in a little oil, 2 minutes on medium. Bowl it up, egg on top, spring onions and sesame over.
Variations: (a) Swap the chicken for 100 g firm tofu, fried 2 minutes a side. (b) Swap the chilli crisp for 1 tsp peanut butter plus a squeeze of lime, for a satay bowl.
Tips: 1. Keep some noodle water, the starch thickens the broth. 2. Cook the egg separately so the yolk stays runny. 3. Add the spinach last, or it goes grey and sad."""

# The bounty wants a complete recipe: exact amounts, steps with times and
# heat, two variations, three tips.
assert "Broth boost" in RECIPE_ONE_PACK
assert "Variations" in RECIPE_ONE_PACK
assert "Tips" in RECIPE_ONE_PACK
assert "500 ml" in RECIPE_ONE_PACK and "2 minutes" in RECIPE_ONE_PACK
assert "(a)" in RECIPE_ONE_PACK and "(b)" in RECIPE_ONE_PACK
assert RECIPE_ONE_PACK.count("Tips: 1.") == 1

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(RECIPE_ONE_PACK, encoding="utf-8")
