"""Contribution graph as a cartoon night sky, redrawn daily by .github/workflows/contrib-sky.yml.

Each day is a sparkle (bigger and warmer for busier days). A cartoon comet flies across the year and
lights the sparkles as it passes; below are total contributions, the current streak and the longest streak.

usage: python contrib_sky.py MODE CONTRIB.json OUT.svg     (MODE is kept for the workflow; only "comet" exists)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp  # noqa: E402
from cartoon import BLUE, CREAM, LILAC, MINT, PEACH, PINK, TEXT, comet, sky_dots, sparkle, sticker, svg, themed  # noqa: E402

_, SRC, OUT = sys.argv[1:4]
cal = json.load(open(SRC))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = cal["weeks"]
TOTAL = cal["totalContributions"]
days = [(c, d["weekday"], d["contributionCount"], d["date"]) for c, w in enumerate(weeks) for d in w["contributionDays"]]

# Streaks, over the calendar's days, oldest first. If today has nothing yet, the streak still counts from yesterday.
ordered = sorted(days, key=lambda d: d[3])
longest = run = 0
for *_, n, _ in ordered:
    run = run + 1 if n else 0
    longest = max(longest, run)
tail = [n for *_, n, _ in ordered]
if tail and tail[-1] == 0:
    tail = tail[:-1]
current = 0
for n in reversed(tail):
    if not n:
        break
    current += 1

counts = sorted(n for *_, n, _ in days if n)
q = [counts[int(len(counts) * f)] for f in (0.25, 0.5, 0.75)] if counts else [1, 2, 3]
level = lambda n: 0 if n == 0 else 1 + sum(n > t for t in q)  # noqa: E731

W, H = 1000, 350
CELL, X0, Y0 = 17.4, 39, 108
T, SWEEP = 14.0, 7.0                     # loop length; time for the comet to cross
css, body = [], [sky_dots(W, H, 25, 5), sticker("Contribution Sky", 30, 40, 52, "l")]

last = None
for c, w in enumerate(weeks):
    m = w["contributionDays"][0]["date"][5:7]
    if m != last and c < len(weeks) - 2:
        name = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(m) - 1]
        body.append(f'<path fill="{LILAC}" d="{tp.path(name, 12, X0 - 3 + c * CELL, Y0 - 16)}"/>')
        last = m

# Each week lights when the comet reaches it, stays lit, then everything dims before the next pass.
for c in range(len(weeks)):
    t0 = 0.4 + c / len(weeks) * SWEEP
    a, b = t0 / T * 100, (t0 + 0.4) / T * 100
    f0, f1 = (T - 1.6) / T * 100, (T - 0.4) / T * 100
    css.append(f".w{c}{{animation:lit{c} {T}s linear infinite}}"
               f"@keyframes lit{c}{{0%,{a:.2f}%{{opacity:.15}}{b:.2f}%{{opacity:1}}{f0:.2f}%{{opacity:1}}{f1:.2f}%,100%{{opacity:.15}}}}")
COLS = {1: BLUE, 2: CREAM, 3: PEACH, 4: PINK}
weekly = {}
for c, r, n, _ in days:
    x, y = X0 + c * CELL, Y0 + r * CELL
    lv = level(n)
    weekly.setdefault(c, []).append(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.4" fill="#8f86d6" opacity=".6"/>' if lv == 0 else sparkle(x, y, 3 + lv * 1.3, COLS[lv]))
for c, items in weekly.items():
    body.append(f'<g class="w{c}">{"".join(items)}</g>')

# The comet rides a gentle arc over the grid.
ym = Y0 + CELL * 3
xs, xe = X0 - 80, X0 + CELL * len(weeks) + 80
COMET = f'<g class="comet">{comet(1.25)}</g>'    # keeps its pastel colours in both themes
# Browsers without offset-path support keep the comet hidden rather than parked in a corner.
css.append(".comet{display:none}")
css.append(f"@supports (offset-path:path('M0 0')){{.comet{{display:inline;offset-path:path('M{xs} {ym + 30} Q{W / 2} {ym - 50} {xe} {ym + 30}');offset-rotate:auto;animation:fly {T}s linear infinite}}}}"
           f"@keyframes fly{{0%{{offset-distance:0%;opacity:0}}2%{{opacity:1}}{(0.4 + SWEEP) / T * 100:.2f}%{{offset-distance:100%;opacity:1}}"
           f"{(0.6 + SWEEP) / T * 100:.2f}%,100%{{offset-distance:100%;opacity:0}}}}")

for i, (num, label, col) in enumerate([(f"{TOTAL:,}", "contributions", MINT), (str(current), "day streak", PEACH), (str(longest), "longest streak", PINK)]):
    cx = W * (i + 0.5) / 3
    body.append(sticker(num, 36, cx, 295, fill=col))
    body.append(f'<path fill="{TEXT}" d="{tp.path(label, 15, cx, 325, anchor="c")}"/>')

title = f"Contribution sky: {TOTAL} contributions in the last year. Current streak: {current} days. Longest streak: {longest} days."
for theme, out in (("dark", OUT), ("light", OUT.replace(".svg", "-light.svg"))):
    with open(out, "w") as f:
        f.write(svg(W, H, themed("".join(body), theme) + COMET, "".join(css), title))
    print(out, f"{os.path.getsize(out) // 1024} KB")
