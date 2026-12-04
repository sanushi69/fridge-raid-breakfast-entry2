"""Fridge Raid Breakfast entry 2: The Walk-to-Class Frittata.

Writes the recipe text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
One pan, 10 minutes, ~32 g protein — a set egg slice you eat warm or
wrap for the walk to class. A total reset from entry 1's pan hash:
no stale bread, no frying a hash — the egg sets into a slice.
"""

import os

RECIPE = """The Walk-to-Class Frittata — one pan, 10 minutes, ~32 g protein

You need: 3 eggs, a handful (~80 g) frozen mixed veg, 30 g grated cheese, 1 slice bread, 1 tsp oil, salt, pepper, chilli flakes.

1. Heat the oil in a small pan on medium; tip in the frozen veg and fry 2 minutes until thawed and sizzling.
2. Beat the eggs with a pinch of salt and pepper; pour over the veg and scatter the cheese on top.
3. Cook 3 minutes until the edges set. If flipping feels risky, just put a lid on the pan and cook 2 more minutes until the top is set — no flip needed.
4. Tip onto the bread, cut into 2 slices and eat warm — or wrap one slice for the walk to class.

~32 g protein per serving (3 eggs ~18 g, cheese ~7 g, bread ~4 g, veg ~3 g). One pan, no washing-up pile, and the second slice is lunch sorted.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
