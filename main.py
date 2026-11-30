#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic, no network."""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS — soft, pillowy, golden
Yield: ~35 donuts (50 g each)

DOUGH
1 kg high-protein flour
11 g instant yeast
120 g sugar
2 eggs (~100 g)
450 ml warm milk (40°C)
80 g soft butter
15 g salt

1. Mix flour, yeast, sugar, salt. Add eggs and warm milk; knead 8 min.
2. Add butter; knead 8 min more until smooth (windowpane test).
3. Rest 10 min, then proof 60-90 min at 28°C until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings, proof 30-40 min until puffy.
5. Fry at 170-175°C, 60-90 sec per side, until deep golden. Drain on a rack.

TOPPINGS
A. Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts.
B. Chocolate: melt 150 g dark chocolate + 50 g butter; dip and add sprinkles.

3 FAIL-PROOF TIPS
1. Not greasy: keep oil 170-175°C, fry 3-4 at a time, drain on a rack not paper.
2. Full rise: proof until doubled; poke test — dough springs back slowly.
3. Stays soft: stop kneading at windowpane, cool on a rack, store airtight; eat same day.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    # Gate sanity check: 1 to 1000 characters, UTF-8.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    # Verify what actually landed on disk, not just what we meant to write.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == RECIPE, "entry.txt on disk differs from RECIPE"
    assert 1 <= len(written) <= 1000, f"written entry is {len(written)} chars"


if __name__ == "__main__":
    main()
