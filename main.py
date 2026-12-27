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

OUTPUT_PATH = "/output/entry.txt"

RECIPE = (
    "Mix 200g flour, 2tsp baking powder, ½tsp soda+salt, 150ml buttermilk "
    "(4:3 flour:liquid), 1 yolk, 30g butter; rest 10min, fold in whipped "
    "white, fry medium-low till bubbles pop/edges set, flip once."
)


REQUIRED_CUES = (
    "4:3 flour:liquid",  # ratio
    "baking powder",  # leavening
    "soda+salt",
    "buttermilk",  # acid for the soda
    "rest 10min",  # hydration rest
    "medium-low",  # pan heat
    "bubbles pop/edges set",  # flip cue
    "flip once",
)


def build_recipe():
    """Return the recipe after checking every required element is present.

    Beyond the one-line / 200-character format, the line must carry the
    ratio, leavening, rest, heat and flip cue the entry promises, be a
    single sentence (exactly one full stop, at the end), and have no
    leading/trailing whitespace that would waste characters.
    """
    assert "\n" not in RECIPE and "\r" not in RECIPE, "recipe must be a single line"
    assert 1 <= len(RECIPE) <= 200, "recipe must be 1-200 characters"
    assert RECIPE == RECIPE.strip() and RECIPE, "no padding whitespace allowed"
    assert RECIPE.count(".") == 1 and RECIPE.endswith("."), (
        "recipe must be exactly one sentence ending in a full stop"
    )
    missing = [cue for cue in REQUIRED_CUES if cue not in RECIPE]
    assert not missing, f"recipe is missing required cues: {missing}"
    return RECIPE


def write_entry(recipe, path=OUTPUT_PATH):
    """Write *recipe* to *path* as UTF-8 with no trailing newline.

    Creates the parent directory if needed and returns the number of
    characters written, so callers can sanity-check the output length.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        return f.write(recipe)


def main():
    written = write_entry(build_recipe())
    assert written == len(RECIPE), "short write to entry file"


if __name__ == "__main__":
    main()
