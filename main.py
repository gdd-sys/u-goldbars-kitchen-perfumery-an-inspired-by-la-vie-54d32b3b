import os

ENTRY = """Inspired-by La Vie Est Belle — original DIY perfume (public notes only)
Makes 30.00g; weigh on a 0.01g scale into a glass beaker. All oils are fragrance oils unless noted.
TOP: blackcurrant 0.60g, pear 0.70g.
HEART: iris 0.80g, jasmine 0.90g, orange blossom (neroli essential oil) 0.60g.
BASE: praline 0.90g, vanilla 0.80g, patchouli essential oil 0.30g, tonka bean 0.40g.
CARRIER: perfumer's alcohol (or 190-proof grain alcohol) 24.00g. Oils 6.00g + alcohol = 30.00g.
Mix base, then heart, then top; stir 1 min. Add alcohol slowly, stir 2 min, funnel into a dark spray bottle, label/date.
Macerate capped, cool/dark, 3 weeks; shake daily week 1. Rest 2 days; if cloudy, chill overnight, coffee-filter.
Patch test on inner elbow; wait 24h, don't use if red/itchy."""

OIL_GRAMS = [0.60, 0.70, 0.80, 0.90, 0.60, 0.90, 0.80, 0.30, 0.40]
ALCOHOL_GRAMS = 24.00

def main():
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert abs(sum(OIL_GRAMS) - 6.00) < 1e-9
    assert abs(sum(OIL_GRAMS) + ALCOHOL_GRAMS - 30.00) < 1e-9
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka bean", "Patch test"):
        assert note in ENTRY, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY

if __name__ == "__main__":
    main()
