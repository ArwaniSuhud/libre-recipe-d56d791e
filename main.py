import os

ENTRY = """Lavender at the Kitchen Table — one 30 g bottle
Original inspired-by blend, not Libre's proprietary formula.

Top: lavender oil 0.70 g; mandarin oil 0.60 g; blackcurrant absolute 0.25 g; petitgrain oil 0.45 g.
Heart: lavender oil 0.90 g; orange blossom absolute 1.10 g; jasmine absolute 0.60 g.
Base: musk accord 0.55 g; vanilla absolute 0.35 g; cedar oil 0.35 g; ambergris accord 0.15 g.
Perfumer's alcohol: 24.00 g (6.00 g scent + 24.00 g alcohol = 30.00 g).

1. On a 0.01 g scale, weigh base, heart, then top into a glass, taring after each.
2. Swirl 1 minute, add alcohol, swirl until clear, then bottle, cap, and date-label it.
3. Macerate 14 days in a dark cupboard; shake daily for the first week.
Safety: patch-test on your inner elbow, wait 24 hours, and do not use if irritated.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
