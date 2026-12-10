#!/usr/bin/env python3
"""Write one donut recipe to /output/entry.txt.

Brown-butter brioche donuts with a vanilla bean glaze: a rich,
soft dough fried golden, finished with a nutty brown-butter glaze.
Stdlib only, no network.
"""

import os

RECIPE = """Brown-Butter Brioche Donuts

Makes 8.

Dough: 250g bread flour, 40g sugar, 7g instant yeast, 5g salt, 120ml warm milk (40°C), 1 egg, 40g soft butter, 1 tsp vanilla extract.
Glaze: 120g icing sugar, 30g brown butter, 2 tbsp warm milk, 1/2 tsp vanilla extract, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Add milk, egg and vanilla; mix, then knead 8 minutes until smooth. Work in the butter gradually; knead 5 minutes more until soft and elastic.
2. Cover and rise 1 hour in a warm spot until doubled in size.
3. Roll 1.5cm thick on a floured surface. Cut 8 rings with an 8cm cutter and a 2.5cm hole cutter. Rest on floured parchment 30 minutes until puffy.
4. Heat oil to 175°C. Fry 2-3 at a time, 60-75 seconds per side, until deep golden. Drain on paper towel; cool 10 minutes.
5. Whisk the glaze until smooth. Dip each donut top in the glaze, let it set 5 minutes, and serve warm."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
