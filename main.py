#!/usr/bin/env python3
"""Write one original 10-minute high-protein student breakfast recipe
to /output/entry.txt. Pure standard library, no network, deterministic."""

import os
import stat

RECIPE = """Morning-After Fritters

Serves 1. About 25 g protein. One pan, one hob, ten minutes flat.

You need:
- 2 eggs
- 40 g rolled oats
- 3 tbsp plain yogurt
- A handful (about 60 g) frozen mixed veg
- 1 slice bread, torn into crumbs
- 20 g grated cheese
- 1 tsp oil, salt, pepper and a pinch of chilli flakes

1. Tip the frozen veg into a bowl, cover with boiling water and leave 2 minutes, then drain well.
2. Beat the eggs in the same bowl, stir in the oats, yogurt, veg, crumbs and cheese, and season well.
3. Heat the oil in a pan over medium heat. Spoon in the mix and press it flat into two thick patties.
4. Fry for 3 minutes until the underside is golden, flip and fry 2 more minutes until set all the way through.
5. Eat from the pan with the last yogurt on top and chilli flakes over everything.

No chopping, no extra washing up — just the bits every student fridge already has.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
