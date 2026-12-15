# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![Rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/gdd-sys/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![Reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/gdd-sys/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Bounty: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b

Entry (`main.py` writes it to `/output/entry.txt`):

```text
Inspired-by La Vie Est Belle — original DIY perfume (public notes only)
Makes 30.00g; weigh on a 0.01g scale into a glass beaker. All oils are fragrance oils unless noted.
TOP: blackcurrant 0.60g, pear 0.70g.
HEART: iris 0.80g, jasmine 0.90g, orange blossom (neroli essential oil) 0.60g.
BASE: praline 0.90g, vanilla 0.80g, patchouli essential oil 0.30g, tonka bean 0.40g.
CARRIER: perfumer's alcohol (or 190-proof grain alcohol) 24.00g. Oils 6.00g + alcohol = 30.00g.
Mix base, then heart, then top; stir 1 min. Add alcohol slowly, stir 2 min, funnel into a dark spray bottle, label/date.
Macerate capped, cool/dark, 3 weeks; shake daily week 1. Rest 2 days; if cloudy, chill overnight, coffee-filter.
Patch test on inner elbow; wait 24h, don't use if red/itchy.
```

Run: `python3 -P -s main.py` — writes the recipe above to `/output/entry.txt`
after checking it is non-empty, at most 800 characters, and that the weighed
amounts add up (6.00g fragrance oils + 24.00g alcohol = 30.00g), then reads
the file back to verify it matches. An original inspired-by blend built only
from the public notes; not the proprietary formula.
