#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner's perfume recipe.

Writes the recipe text (<= 1000 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). Standard library only,
deterministic, no network.
"""

import os

ENTRY = """Santal 33 at the Kitchen Table, 100 g beginner batch
Oils 15.0 g (15%), pyramid order: iris/violet/leather/papyrus/ambrox cosmetic fragrance oils; cardamom/cedarwood/sandalwood essential oils.
Top 1.5 g: cardamom 1.5 g
Heart 3.0 g: iris 1.8 g, violet 1.2 g
Base 10.5 g: sandalwood 4.5 g, cedarwood 2.5 g, ambrox 1.5 g, leather 1.0 g, papyrus 1.0 g
Perfumer's alcohol 85.0 g
Check: 1.5+3.0+10.5+85.0=100.0 g
Aroma: cardamom snap first, powdery iris-violet next, dry sandalwood-leather last.
1. Zero a clean glass jar on a 0.01 g scale (no scale: 1 g ≈ 30 drops).
2. Add base, heart, then top oils, swirling gently after each.
3. Add alcohol, cap tightly, shake 1 minute.
4. Macerate/cure 4 weeks in a dark cupboard, shaking weekly.
5. Coffee-filter into dark spray bottle, label date; store cool/dark, use within 12 months.
Patch test: 1 drop in 1 tsp carrier oil, inner arm, wait 24 hours. Red/itchy: wash off, don't use. Avoid eyes/broken skin. Flammable: keep from flame.
"""

NOTES = (
    "sandalwood",
    "cardamom",
    "iris",
    "violet",
    "ambrox",
    "leather",
    "papyrus",
    "cedar",
)

# Grams per ingredient for the 100 g batch.
GRAMS = {
    "cardamom": 1.5,
    "iris": 1.8,
    "violet": 1.2,
    "sandalwood": 4.5,
    "cedarwood": 2.5,
    "ambrox": 1.5,
    "leather": 1.0,
    "papyrus": 1.0,
    "perfumer's alcohol": 85.0,
}


def main() -> None:
    total = round(sum(GRAMS.values()), 1)
    assert total == 100.0, f"batch must total 100.0 g, got {total}"
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} characters"
    lowered = ENTRY.lower()
    for note in NOTES:
        assert note in lowered, f"missing required note: {note}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} characters, {total} g batch)")


if __name__ == "__main__":
    main()
