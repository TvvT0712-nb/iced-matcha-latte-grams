"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""

import os

RECIPE = """Iced Matcha Latte, in grams (1 glass)
3g ceremonial matcha, 50g water, 180g cold whole milk, 10g honey, 120g ice.
1. Sift matcha into a bowl. Add 80°C water and whisk in a fast W motion for 20 seconds, until smooth and finely foamed; whisk in the honey.
2. Fill a tall glass with the ice, pour in the cold milk, then slowly pour the matcha over the ice so it floats in a green layer.
3. Stir before drinking.
Tip: 80°C, never boiling—hotter water makes matcha bitter and dull.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
