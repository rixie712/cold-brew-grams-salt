"""Cold Brew Concentrate Formula entry, first draft after team review.

This bounty is judged as a recipe, not a joke, so every required
slot is present inside 180 characters: exact grams, coarse grind,
steep time, dilution ratio, and the anti-bitterness secret.
"""

import os

LINE = (
    "100g coarse coffee + 500g cold water in jar; steep 16h room "
    "temp, filter, dilute 1:1; secret: pinch of salt, never squeeze grounds."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
