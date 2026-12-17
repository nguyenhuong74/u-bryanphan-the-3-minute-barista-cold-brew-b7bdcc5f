#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt.

The bounty gate allows 1 to 180 characters of UTF-8 text. The recipe is
built from named parts so every number the judge checks -- coffee grams,
water grams, steep hours and the dilution ratio -- is stated once, in
order, and validate() re-checks the assembled text before it is written.
"""

import os
import sys

MAX_CHARS = 180

# Concentrate at 1:5 (100 g coffee to 500 g water), steeped cold for
# 16 hours and diluted 1:1, lands near a balanced 1:10 cup.
COFFEE_G = 100
WATER_G = 500
STEEP_HOURS = 16

RECIPE = (
    f"{COFFEE_G}g medium-roast coarse coffee (like crumbs) + {WATER_G}g "
    f"cold filtered water (1:5) in jar. Stir 20s, cover, fridge "
    f"{STEEP_HOURS}h. Paper-filter; never squeeze grounds. Dilute 1:1, "
    "serve on ice."
)


def validate(text: str) -> None:
    """Raise ValueError unless text passes the 1-180 character gate."""
    if not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")  # must be encodable as UTF-8
    for required in ("100g", "500g", "1:5", "16h", "1:1"):
        if required not in text:
            raise ValueError(f"recipe is missing {required!r}")


def main() -> int:
    validate(RECIPE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
