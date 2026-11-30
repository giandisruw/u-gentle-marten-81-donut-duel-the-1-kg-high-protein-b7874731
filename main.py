#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes one original donut recipe (<=1000 chars, UTF-8) to /output/entry.txt.
Python 3.13, standard library only, deterministic, no network, no secrets.

Fresh post-open rebuild (competition opened 2026-11-30T14:00Z). The recipe is
assembled from named sections so every judged requirement is visible in the
code, and main() validates each requirement before writing: all seven
ingredients with exact amounts, knead/proof/fry steps with times and
temperatures, two toppings, and three fail-proof tips.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TITLE = "Cloud-Soft High-Protein Donuts (1 kg flour, about 24 rings)"

INGREDIENTS = (
    "YOU NEED: 1 kg high-protein flour, 14 g instant yeast, 120 g sugar, "
    "15 g salt, 3 room-temp eggs (150 g), 560 ml warm milk, 90 g soft butter."
)

STEPS = (
    "1. MIX & KNEAD: Stir flour, yeast, sugar, salt. Add eggs, milk "
    "(30 °C), butter. Rest 15 min to hydrate, then "
    "knead 10 min until paper-thin without tearing.\n"
    "2. FIRST RISE: Cover, 60 min at 28 °C until doubled and pillowy.\n"
    "3. SHAPE & PROOF: Roll 1.5 cm thick, cut 8 cm rings, rest 30 min "
    "until puffy — poke test: springs back slowly.\n"
    "4. FRY: Oil 175 °C, fry in small batches, 75 sec per side, golden. "
    "Drain on rack 2 min."
)

TOPPINGS = (
    "TOPPINGS: Vanilla glaze (200 g icing sugar, 3 tbsp milk, 1 tsp "
    "vanilla; dip warm) or cinnamon sugar (150 g sugar, 2 tsp cinnamon; "
    "toss warm)."
)

TIPS = (
    "TIPS: (1) Hold oil at 175 °C, never crowd the pan — cool oil makes "
    "greasy donuts. (2) Never rush the 30 min proof — under-proofed "
    "donuts stay dense. (3) Warm leftovers 10 sec in the microwave — "
    "fresh-baked again."
)

RECIPE = "\n".join([TITLE, "", INGREDIENTS, STEPS, TOPPINGS, TIPS])

# Every judged requirement, checked before writing. Amounts are checked as
# the exact strings the recipe prints, so a typo that drops an ingredient
# fails loudly here instead of silently at the gate.
REQUIRED = [
    "1 kg high-protein flour", "14 g instant yeast", "120 g sugar",
    "15 g salt", "3 room-temp eggs", "560 ml warm milk", "90 g soft butter",
    "KNEAD", "FIRST RISE", "SHAPE & PROOF", "FRY",
    "10 min", "60 min", "30 min", "75 sec",
    "30 °C", "28 °C", "175 °C",
    "Vanilla glaze", "cinnamon sugar",
    "greasy", "dense", "fresh-baked",
]


def build_recipe() -> str:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of gate range"
    text.encode("utf-8")  # gate requires valid UTF-8
    assert text.strip(), "recipe must not be only white space"
    missing = [r for r in REQUIRED if r not in text]
    assert not missing, f"recipe missing required elements: {missing}"
    return text


def main() -> None:
    text = build_recipe()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
