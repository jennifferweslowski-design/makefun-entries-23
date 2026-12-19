"""Write this entry's beginner perfume recipe as the text artifact."""

import os

RECIPE = """Midnight Coffee-Vanilla: a beginner 30 ml spray from Black Opium's public notes.
Base: 25.5 g perfumer's alcohol (or 190-proof vodka).
Weigh into a dark glass bottle: vanilla absolute 1.2 g, coffee CO2 extract 0.6 g, patchouli oil 0.3 g, cedarwood oil 0.3 g, jasmine absolute 0.4 g, orange blossom absolute 0.3 g, pear fragrance oil 0.6 g, pink pepper oil 0.15 g (about 4 g scent, roughly 14 percent).
Steps: 1) Swirl the oils. 2) Add alcohol, cap, shake 30 seconds. 3) Macerate 14 days in a cool, dark cupboard, shaking daily. 4) Rest 3 more days, then filter through a coffee filter into a spray bottle.
Coffee and vanilla lead; jasmine, orange blossom and pear lift the middle; patchouli and cedar hold the base; pink pepper sparkles on top.
Safety: patch-test a drop on the inner elbow, wait 24 hours, and stop if red or itchy. Keep from eyes, broken skin, children and flames; never ingest. Public notes only, not the original formula."""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE)
    else:
        print(RECIPE)


if __name__ == "__main__":
    main()
