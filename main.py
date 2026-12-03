#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun bounty entry.

Writes the recipe (1-1000 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic:
every run writes the same bytes.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 9), very ripe bananas. Plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt.

Heat oven to 175C (350F). Butter and line a large loaf tin. Cream butter and sugar pale and fluffy, 3-4 min. Beat in eggs one by one, then vanilla. Mash bananas to a pulp and stir in. Fold in flour, baking powder and salt, just until no dry flour shows. Scrape into tin, smooth top, bake 60-70 min until a skewer is clean. Cool 15 min in tin, then on a rack.

Variations: (1) Chocolate: swap 60 g flour for cocoa, fold in 100 g dark chocolate chips. (2) Spiced walnut: add 1 tsp cinnamon, 1/2 tsp nutmeg, 80 g walnuts.

Tips: (1) Use bananas black and soft; under-ripe bananas bake dry. (2) Stop folding as soon as flour disappears, or the crumb turns tough and the rise uneven. (3) If the top browns early, tent with foil and keep baking; the centre needs the full time for banana flavour to come through.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")
    print("[wrote %s: %d characters]" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
