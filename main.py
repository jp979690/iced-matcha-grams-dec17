#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for The Perfect Iced Matcha Latte in Grams."""
import os

TEXT = "Iced Matcha Latte (makes about 350g)\n4g ceremonial matcha\n60g water at 75°C\n180g cold milk\n12g honey or sugar syrup\n120g ice\nWhisk matcha with water in a W motion for 20 seconds until foamy, no lumps.\nFill a glass with ice, pour in milk and sweetener, then slowly pour matcha over the back of a spoon so it layers green on white.\nTip: keep matcha to water at 1:15 and water under 80°C, or it turns bitter and dull."

assert len(TEXT) + 1 <= 480


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
