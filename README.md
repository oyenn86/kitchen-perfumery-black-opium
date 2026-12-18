# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/oyenn86/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/oyenn86/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

An entry for make.fun's "Kitchen Perfumery: An Inspired-By Black Opium
Recipe" bounty ($2 in USDC): a beginner DIY recipe built only from the
public Black Opium notes — black coffee, vanilla, jasmine, orange
blossom, pear, pink pepper, patchouli and cedar.

## The recipe

A 30 g batch at 15% fragrance (EDP strength): 4.5 g of cosmetic-grade
absolutes, oils and accord plus 25.5 g perfumer's alcohol. Every amount
is a multiple of 0.1 g, so an ordinary kitchen scale can weigh it.
Coffee (1.0 g) and vanilla (1.1 g) lead, jasmine (0.6 g) and orange
blossom (0.4 g) form the white-floral heart, pear accord (0.4 g) and
pink pepper (0.2 g) lift the top, and patchouli (0.4 g) with cedarwood
(0.4 g) anchors the base. The text gives the mixing order, a 14-day
maceration plus 7-day rest, and patch-test safety steps.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the recipe to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set), asserting
the 1–1000 character gate before it writes.

## Verification

- The recipe text is 995 characters, UTF-8, not whitespace-only.
- Ingredient grams sum to 4.5 g fragrance + 25.5 g alcohol = 30 g.
- No network, no dependencies: Python standard library only.

## License

MIT. See [LICENSE](LICENSE).
