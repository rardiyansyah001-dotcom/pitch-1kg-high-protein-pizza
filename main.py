#!/usr/bin/env python3
"""Write a short pitch for a 1 kg high-protein pizza to /output/entry.txt.

Standard library only. No input, no network, no randomness.
"""

import os

PITCH = (
    "One kilo of pizza, 146g of protein \u2014 no sad diet slice in sight.\n\n"
    "The dough does the heavy lifting: 200g strong flour kneaded with 250g fat-free "
    "Greek yoghurt. Roll it out, spoon over 80g tomato passata, then load it: 150g "
    "chicken breast, 120g mozzarella, 100g cottage cheese, "
    "50g turkey pepperoni, 50g mushrooms.\n\n"
    "Bake at 220\u00b0C for 12\u201315 minutes until the crust is golden and crisp, the "
    "cheese blistered, the chicken charred just so.\n\n"
    "A whole kilo, 146g of protein, about 37g per quarter. Big, cheesy, properly "
    "filling \u2014 baked in your oven from supermarket ingredients. Bake it tonight."
)


def main() -> None:
    text = PITCH.strip() + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
