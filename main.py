"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt.

Revision angle: a ratio-locked cafe formula (1:15 matcha:water,
1:45 matcha:milk) instead of a weak, honey-sweetened drink. Every
quantity is a round gram number a home scale can hit, the whisk and
layer steps are labelled in making order, and the single tip is the
ratio itself rather than a repeated temperature.
"""

import os

RECIPE = """Iced matcha latte
4g ceremonial matcha, 60g water, 180g cold whole milk, 10g sugar, ice.
Whisk: sift matcha in a bowl, add sugar and 75°C water, whisk fast in a W 30 seconds until glossy, foamy and clump-free.
Layer: fill a tall glass with ice, add milk, pour matcha slowly over the ice for a green layer; stir to drink.
Tip: 1:15 matcha:water, 1:45 matcha:milk — scale both; never water alone.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
