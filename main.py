"""One-line grilled cheese recipe entry for make.fun.

The trick: a thin parmesan frico crust pressed into the mayo on the
outside of the bread, so the crust itself turns crisp and savory.
Low heat is essential: it melts the cheddar/American filling fully
before the fine parmesan can scorch, and the mayo browns evenly.
Quantities are totals for both outsides: 1 tsp mayo and 1 tbsp fine
parmesan per side, a thin standard layer that covers the surface,
holds the frico together, and browns safely over low heat.
"""

import os

# Recipe built from phrase pieces: fat + bread, trick, filling, cooking.
FAT_AND_BREAD = (
    "Spread 2 tsp mayo on outsides of two 1/2-inch country white slices"
)
TRICK = "press on 2 tbsp fine parmesan"
FILLING = "fill 1 oz grated sharp cheddar + 1 oz American"
COOKING = "cook low 3-4 min/side till gold and oozing"

RECIPE = f"{FAT_AND_BREAD}, {TRICK}, {FILLING}, {COOKING}."

EXPECTED_LENGTH = 190


def main() -> None:
    assert len(RECIPE) == EXPECTED_LENGTH, len(RECIPE)
    assert RECIPE.count(".") == 1 and RECIPE.endswith(".")
    assert "\n" not in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
