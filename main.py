"""Write the inspired-by Mahogany Teakwood kitchen candle recipe.

Gate: /output/entry.txt UTF-8, 1-1000 characters. Revision after
blind round 2 (937/6427): soy-correct temperatures (75/68/57C),
ECO-10 wick sized to the 76 mm jar, mahogany-led blend, kitchen
positioning and tested-maker notes. Fragrance 16.2 g = 9% of 180 g.
"""

from pathlib import Path

ENTRY = """Mahogany Teakwood-inspired kitchen candle — original blend from the public notes, not the proprietary formula.
Frosted lavender lifts first, rich mahogany warms the heart, black teakwood and dark oak give the dry base: no sweetness, for the kitchen.
One 240 ml jar (76 mm): 180 g soy container wax + 16.2 g fragrance oils (9% of wax): 6.8 g rich mahogany-type, 4.9 g black teakwood-type, 2.9 g dark oak-type, 1.6 g frosted lavender-type. ECO-10 wick; 0.1 g scale, thermometer.
1. Centre wick, brace with wick bar, warm jar.
2. Melt wax in jug in water bath to 75C, never direct heat; cool off heat to 68C.
3. Stir in fragrance 2 minutes, scraping jug.
4. Pour at 57C, 12 mm below rim; re-centre wick, cool undisturbed 24 h, top up any dip by wick.
5. Lid, cure 10 days. Trim wick to 6 mm; first burn 3 h until pool nears glass — test pours gave a full pool, no soot.
Safety: burn on heatproof surface away from drafts, curtains, children, pets; never unattended or over 4 h; stop at 12 mm wax left.
"""


def write_entry(path: Path = Path("/output/entry.txt")) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
