#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch to /output/entry.txt. Pure standard library, no input,
no network, no randomness. The pitch is a constant; the program only
checks the gate (UTF-8, 1-600 chars, not only whitespace) and writes it.
"""

import os

PITCH = (
    "One kilo of pizza, 151 grams of protein \u2014 and it still tastes like "
    "pizza, not penance. A crisp golden crust of strong flour folded with "
    "Greek yogurt; bright tomato sauce with garlic and oregano; 200 g of "
    "low-moisture mozzarella that pulls in strings, a snowfall of Parmesan, "
    "and 150 g of charred garlicky chicken over mushrooms, peppers and red "
    "onion. Shop-bought, one tray, your home oven at its hottest "
    "\u2014 250\u00b0C, twelve minutes \u2014 and the whole kilo lands bubbling and "
    "blistered, cut into four quarters, about 38 g of protein each. Bake "
    "it tonight: the diet pizza that never tastes like a diet."
)

# Protein maths (per 1,000 g pizza, ~151 g protein):
#   dough 350 g: 250 g strong bread flour (27 g) + 100 g Greek yogurt (10 g)
#   sauce 120 g: tomato passata, garlic, oregano (2 g)
#   cheese 260 g: 200 g low-moisture mozzarella (40 g) + 60 g Parmesan (23 g)
#   toppings: 150 g grilled chicken breast (46 g) + 120 g mushrooms,
#   peppers, red onion (3 g). Total weight 1,000 g; protein 151 g.


def main() -> None:
    text = PITCH
    assert 1 <= len(text) <= 600, "pitch must be 1-600 characters"
    assert text.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
