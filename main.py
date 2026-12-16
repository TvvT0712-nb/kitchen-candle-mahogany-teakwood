"""Write the inspired-by Mahogany Teakwood kitchen candle recipe.

The bounty gate reads /output/entry.txt as UTF-8 text of 1-1000
characters, so the whole entry is this one self-contained file.
Recipe checked: fragrance totals 16.2 g, exactly 9% of 180 g wax.
"""

from pathlib import Path

ENTRY = """Inspired-by Mahogany Teakwood candle (original, from public notes, not the proprietary formula)
240 ml/76 mm jar: 180 g soy container wax + 16.2 g fragrance (9% of wax): 6.0 g rich mahogany-type, 5.0 g black teakwood-type, 3.2 g dark oak-type, 2.0 g frosted lavender-type. One ECO-14 wick; 0.1 g scale, thermometer. If any oil's limit is <9%, scale all four down proportionally.
1. Stick wick centred, hold with a wick bar; warm jar.
2. Melt wax in a jug in a water bath to 82C, never direct heat; off heat, cool to 77C.
3. Add fragrance, stir 2 min, scraping jug: cool lavender on top, rich mahogany at heart, black teakwood and dark oak underneath.
4. Hold back 15 g. At 60C pour rest to 12 mm below rim; re-centre wick. Cool undisturbed 24 h; fill sinkholes by wick with remelted reserve.
5. Lid, cure 10 days. Trim wick to 6 mm; first burn 3 h, till pool nears edge.
Safety: burn on heatproof surface away from drafts, children and pets, never unattended or over 4 h; stop with 12 mm wax left.
"""


# Audit: entry length stays within the 1-1000 character gate.
def write_entry(path: Path = Path("/output/entry.txt")) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
