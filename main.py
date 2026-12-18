"""The 3-Minute Barista Cold Brew Concentrate Formula — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Jar 100g medium-roast, breadcrumb-coarse coffee + 500g cold water (1:5) + 0.5g salt; "
    "stir 30s, cover, fridge 16h. Paper-filter, never squeeze; dilute 1:2 over ice."
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
