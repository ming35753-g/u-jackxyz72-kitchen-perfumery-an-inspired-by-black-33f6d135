#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to /output/entry.txt.

The recipe is an original beginner blend inspired by the publicly known
Black Opium notes. It is not a copy of, and does not claim to smell
identical to, the commercial fragrance.
"""

import os

ENTRY = """Inspired-by Black Opium: 50g beginner perfume (not identical)
Use IFRA-compliant perfumery materials; check each max-use rate.
Weigh (0.1g kitchen scale):
43.0g perfumer's alcohol (190-proof ethanol)
1.5g coffee CO2 extract
1.5g vanilla absolute
0.7g jasmine absolute
0.6g orange blossom absolute
0.7g pear fragrance accord
0.2g pink pepper essential oil
0.7g patchouli essential oil
1.1g cedarwood essential oil
Method: Warm thick absolutes in your hands. Put alcohol in a clean glass bottle. Add cedarwood, patchouli, vanilla, coffee; swirl to mix. Add jasmine, orange blossom, pear, pink pepper. Cap, shake 30 seconds.
Macerate/cure: Keep cool/dark 3 weeks; shake daily in week 1, then rest. If cloudy, chill overnight, filter via coffee filter into a 60ml spray bottle. Label date/ingredients.
Safety: Flammable; keep from flame. Patch-test 1 spray on inner elbow, wait 24h; use only with no itching/redness. Avoid eyes and broken skin; do not ingest. Stop if irritated.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
