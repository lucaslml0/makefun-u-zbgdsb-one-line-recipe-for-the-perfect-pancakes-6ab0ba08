"""One-line pancake recipe entry for make.fun.

The recipe in one sentence covers, in cookable order:

- Ratio: 200g flour to 150ml buttermilk, stated as 4:3 flour:liquid.
- Leavening: 2tsp baking powder plus 1/2tsp soda, with buttermilk as the acid.
- Rest: 10min, so the flour hydrates and the batter thickens.
- Pan heat: medium-low, so the centre sets before the base browns.
- Flip cue: bubbles pop and the edges set; flip once only.
- Trick: split the egg -- yolk in the batter, white whipped and folded in
  after the rest, so the stack gets lift without extra leavening.

Writes the recipe to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os

RECIPE = (
    "Mix 200g flour, 2tsp baking powder, ½tsp soda+salt, 150ml buttermilk "
    "(4:3 flour:liquid), 1 yolk, 30g butter; rest 10min, fold in whipped "
    "white, fry medium-low till bubbles pop/edges set, flip once."
)


def build_recipe():
    """Return the recipe, asserting it is a single line within the limit."""
    assert "\n" not in RECIPE, "recipe must be a single line"
    assert 1 <= len(RECIPE) <= 200, "recipe must be 1-200 characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    return RECIPE


def main():
    recipe = build_recipe()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
