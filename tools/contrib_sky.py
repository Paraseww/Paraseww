"""Contribution graph as a night sky. Each day is a star; brighter = more contributions.

usage: python graph.py MODE CONTRIB.json OUT.svg
  comet  : a comet sweeps left to right and lights the stars it passes, then they twinkle
  const  : stars fade in like nightfall, then streaks of active days join into constellations
  shoot  : stars twinkle by brightness while shooting stars cross the sky
"""
import json, math, os, random, sys
from html import escape
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Silkscreen-Regular.ttf")


def dot_path(text, x, cy, pitch=2.0):
    """Pixel-font text as dots (same grid as the rest of the profile), left-aligned at x."""
    f = ImageFont.truetype(FONT, 8)
    l, t, r, b = f.getbbox(text)
    im = Image.new("1", (r - l + 4, b + 4)); d = ImageDraw.Draw(im); d.fontmode = "1"
    d.text((2 - l, 2), text, font=f, fill=1)
    px = im.load()
    lit = [(i, j) for j in range(im.height) for i in range(im.width) if px[i, j]]
    c0 = min(i for i, _ in lit); r0, r1 = min(j for _, j in lit), max(j for _, j in lit)
    y0 = cy - (r0 + r1) * pitch / 2
    return "".join(f"M{x + (i - c0) * pitch:.1f} {y0 + j * pitch:.1f}h0" for i, j in lit)

MODE, SRC, OUT = sys.argv[1:4]
cal = json.load(open(SRC))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = cal["weeks"]
TOTAL = cal["totalContributions"]
ICE_HI, ICE, ICE_LO = "#e3f4ff", "#a8dcff", "#7fb6dd"
CELL, PADX, PADY = 17.4, 39, 34
W, H = 1000, int(PADY * 2 + CELL * 6 + 8)
random.seed(9)

days = []
for c, w in enumerate(weeks):
    for d in w["contributionDays"]:
        days.append((c, d["weekday"], d["contributionCount"], d["date"]))
counts = sorted(n for *_, n, _ in days if n)
q = [counts[int(len(counts) * f)] for f in (0.25, 0.5, 0.75)] if counts else [1, 2, 3]


def level(n):
    return 0 if n == 0 else 1 + sum(n > t for t in q)


def pos(c, r):
    return PADX + c * CELL, PADY + r * CELL


R = {0: 1.1, 1: 1.9, 2: 2.5, 3: 3.1, 4: 3.8}
COL = {0: "#2b3a4a", 1: ICE_LO, 2: ICE, 3: ICE_HI, 4: "#ffffff"}
css, body = [], []


def star(x, y, lv, cls=""):
    c = f' class="{cls}"' if cls else ""
    halo = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R[lv] * 3.2:.1f}" fill="url(#halo)"/>' if lv >= 3 else ""
    return f'<g{c}>{halo}<circle cx="{x:.1f}" cy="{y:.1f}" r="{R[lv]}" fill="{COL[lv]}"/></g>'


if MODE == "comet":
    T, SWEEP = 14.0, 7.0                       # loop length, time for the comet to cross
    for c in range(len(weeks)):
        t0 = 0.4 + c / len(weeks) * SWEEP
        a, b = t0 / T * 100, (t0 + 0.5) / T * 100
        f0, f1 = (T - 1.6) / T * 100, (T - 0.4) / T * 100
        css.append(f".c{c}{{animation:lit{c} {T}s linear infinite}}"
                   f"@keyframes lit{c}{{0%,{a:.2f}%{{opacity:.08}}{b:.2f}%{{opacity:1}}{f0:.2f}%{{opacity:1}}{f1:.2f}%,100%{{opacity:.08}}}}")
    for c, r, n, _ in days:
        x, y = pos(c, r)
        body.append(star(x, y, level(n), f"c{c}"))
    # Comet: glowing head with a tapering tail, flying along a gentle arc.
    y_mid = PADY + CELL * 3
    x_start, x_end = PADX - 60, PADX + CELL * len(weeks) + 60
    body.append(f'''<g class="comet"><path d="M-110 0Q-50 -3 0 0Q-50 3 -110 0Z" fill="url(#tail)"/>
<circle r="11" fill="url(#halo)"/><circle r="3.4" fill="#ffffff"/></g>''')
    css.append(f".comet{{offset-path:path('M{x_start} {y_mid + 22} Q{W / 2} {y_mid - 40} {x_end} {y_mid + 22}');offset-rotate:auto;"
               f"animation:fly {T}s linear infinite}}"
               f"@keyframes fly{{0%{{offset-distance:0%;opacity:0}}2%{{opacity:1}}{(0.4 + SWEEP) / T * 100:.2f}%{{offset-distance:100%;opacity:1}}"
               f"{(0.6 + SWEEP) / T * 100:.2f}%,100%{{offset-distance:100%;opacity:0}}}}")
    # Twinkle on the brightest stars once lit.
    css.append(".tw{animation:tw 2.6s ease-in-out infinite}@keyframes tw{0%,100%{opacity:1}50%{opacity:.55}}")

elif MODE == "const":
    T = 16.0
    for c, r, n, _ in days:
        x, y = pos(c, r)
        k = random.randrange(8)
        body.append(star(x, y, level(n), f"n{k}"))
    for k in range(8):
        s = 0.2 + k * 0.25
        css.append(f".n{k}{{animation:nf{k} {T}s ease-out infinite}}@keyframes nf{k}{{0%,{s / T * 100:.2f}%{{opacity:0}}"
                   f"{(s + 1) / T * 100:.2f}%{{opacity:1}}{(T - 1) / T * 100:.2f}%{{opacity:1}}100%{{opacity:0}}}}")
    # Constellations: each bright star joins its nearest bright neighbour (close ones only).
    bright = [pos(c, r) for c, r, n, _ in days if level(n) >= 3]
    edges = set()
    for i, (x1, y1) in enumerate(bright):
        near = sorted((math.dist((x1, y1), p), j) for j, p in enumerate(bright) if j != i)
        for dist, j in near[:1]:
            if dist <= CELL * 2.3:
                edges.add(tuple(sorted((i, j))))
    runs = [[bright[i], bright[j]] for i, j in sorted(edges, key=lambda e: bright[e[0]][0])]
    for i, run in enumerate(runs):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in run)
        s = 3 + i * (7 / max(len(runs), 1))
        body.append(f'<path class="ln{i}" pathLength="1" stroke="{ICE}" stroke-opacity=".55" stroke-width="1.1" fill="none" d="{d}"/>')
        css.append(f".ln{i}{{stroke-dasharray:1;animation:dr{i} {T}s ease-in-out infinite}}@keyframes dr{i}{{0%,{s / T * 100:.2f}%"
                   f"{{stroke-dashoffset:1;opacity:1}}{(s + 1.2) / T * 100:.2f}%{{stroke-dashoffset:0}}{(T - 1) / T * 100:.2f}%"
                   f"{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}")

else:  # shoot
    for c, r, n, _ in days:
        x, y = pos(c, r)
        lv = level(n)
        k = random.randrange(5)
        body.append(star(x, y, lv, f"t{k}" if lv else ""))
    for k in range(5):
        css.append(f".t{k}{{animation:tw {2.2 + k * .6:.1f}s ease-in-out {k * .4:.1f}s infinite}}")
    css.append("@keyframes tw{0%,100%{opacity:1}50%{opacity:.45}}")
    for i, (x0, y0, delay) in enumerate([(120, -10, 0), (520, -10, 3.2), (760, -10, 6.1), (300, -10, 8.4)]):
        body.append(f'<g class="sh{i}" transform="translate({x0} {y0}) rotate(28)"><g class="mv{i}">'
                    f'<path d="M-90 0L0 0" stroke="url(#tailh)" stroke-width="2"/><circle r="2.2" fill="#fff"/></g></g>')
        css.append(f".mv{i}{{animation:mv{i} 10s linear {delay}s infinite;opacity:0}}@keyframes mv{i}{{0%{{transform:translateX(0);opacity:0}}"
                   f"1%{{opacity:1}}9%{{transform:translateX(330px);opacity:0}}100%{{transform:translateX(330px);opacity:0}}}}")

# Month labels in small ice text along the top.
months = []
last = None
for c, w in enumerate(weeks):
    m = w["contributionDays"][0]["date"][5:7]
    if m != last and c < len(weeks) - 2:
        name = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1]
        months.append(dot_path(name.upper(), pos(c, 0)[0] - 3, PADY - 19))
        last = m

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Contribution graph">
<title>{escape(f"{TOTAL} contributions in the last year, drawn as a night sky")}</title>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#080d14"/><stop offset="1" stop-color="#121b26"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{ICE}" stop-opacity=".55"/><stop offset="1" stop-color="{ICE}" stop-opacity="0"/></radialGradient>
<linearGradient id="tail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ICE}" stop-opacity="0"/><stop offset="1" stop-color="{ICE_HI}" stop-opacity=".9"/></linearGradient>
<linearGradient id="tailh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ICE}" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
</defs>
<style>{"".join(css)}</style>
<rect width="{W}" height="{H}" rx="8" fill="url(#sky)"/>
<path stroke="{ICE_LO}" stroke-opacity=".75" stroke-width="1.76" stroke-linecap="round" fill="none" d="{"".join(months)}"/>
{chr(10).join(body)}
</svg>
'''
open(OUT, "w").write(svg)
print(OUT, f"{len(svg) // 1024} KB")
