"""Kitchen Perfumery: a beginner inspired-by Black Opium recipe.

Writes one plain-text recipe (<=1000 characters) to /output/entry.txt,
or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

RECIPE = """Black Opium-inspired EDP, beginner batch (30 g, 15% fragrance)

Weigh on a 0.1 g kitchen scale, using cosmetic-grade materials only
(not watery kitchen coffee/vanilla extracts):
- Vanilla absolute 1.1 g
- Coffee CO2 extract 1.0 g
- Jasmine absolute 0.6 g
- Orange blossom absolute 0.4 g
- Pear accord 0.4 g
- Patchouli oil 0.4 g
- Cedarwood oil 0.4 g
- Pink pepper oil 0.2 g
- Perfumer's alcohol 25.5 g

Method: in a clean glass bottle add patchouli, cedarwood, vanilla and
coffee, then jasmine and orange blossom, then pear and pink pepper.
Pour in the alcohol, cap, shake 1 minute. Coffee-vanilla leads, white
florals soften the heart, pear and pink pepper lift the top, patchouli
and cedar anchor the base.

Macerate 14 days cool and dark, shaking daily the first week, rest 7
more days, coffee-filter if cloudy.

Safety: obey supplier IFRA limits, never wear oils undiluted, keep from
eyes, broken skin, flames and children. Patch-test 1 spray inside the
elbow; wait 24 hours before wearing."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
