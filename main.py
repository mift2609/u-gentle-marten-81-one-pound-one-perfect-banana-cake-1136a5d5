#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Deterministic, no network. Writes the recipe to /output/entry.txt
and prints it to stdout. Entry text must be 1-1000 UTF-8 characters.
"""
import os

RECIPE = """One Pound, One Perfect Banana Cake

Ingredients — 1 lb (454 g) of each: all-purpose flour, softened butter, sugar, eggs (about 8), and very ripe bananas, mashed. Plus 1 tsp baking soda, 1 tsp vanilla, 1/2 tsp salt.

Method: Heat oven to 175°C (350°F); grease a 23x13 cm (9x5 in) loaf pan. Cream butter and sugar until pale. Beat in eggs one at a time, then vanilla and banana. Fold in flour, baking soda, and salt until just combined. Bake 55–65 minutes, until a skewer comes out clean.

Variations: (1) Walnut-choc — add 100 g chopped walnuts and 100 g dark chocolate chips. (2) Brown-butter spice — brown the butter first, then add 1 tsp cinnamon and a pinch of nutmeg.

Tips: (1) Moist crumb — use blackened, soft bananas; underripe fruit dries the loaf. (2) Even rise — stop mixing once the flour disappears; overmixing makes it dense and sunken. (3) Bold banana flavour — rest 10 minutes in the pan, then cool fully; flavour deepens as it rests, for a moist, caramel-scented crumb."""


def main() -> None:
    text = RECIPE.strip()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
