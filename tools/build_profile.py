"""Draw the profile's static images into assets/: banner, tech galaxy, project planets, contact stickers.

usage: python tools/build_profile.py            (run from the repo root; needs fonttools)
Edit the lists below to change roles, tools, projects or the intro, then run it again.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp  # noqa: E402
from cartoon import (BLUE, CREAM, INK, LILAC, MINT, PEACH, PINK, ROCKET_CSS, TEXT, TEXT_SOFT, comet, panel_bg,  # noqa: E402,F401
                     planet, rocket, sky_dots, sky_sparkles, sparkle, sticker, svg)

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
NAME = "Parami Sewwandi"
ROLES = ["Full-Stack Developer", "Mobile App Developer", "AI-Powered App Builder",
         "UI/UX Designer", "Open Source Contributor", "Real-World Problem Solver"]
INTRO = ["If I can imagine it, I can build it.",
         "I launch creative products for real-world problems, with quality first and a lot of passion."]
TECH = [  # (group, colour, [(tool, x, y)], [links])
    ("Languages", CREAM, [("Python", 50, 112), ("Java", 105, 165), ("TypeScript", 45, 220), ("C#", 115, 272)], [(0, 1), (1, 2), (2, 3)]),
    ("Frontend", PINK, [("React", 250, 125), ("Next.js", 305, 190), ("Tailwind CSS", 237, 252)], [(0, 1), (1, 2), (2, 0)]),
    ("Backend", BLUE, [("Node.js", 440, 105), ("Express", 505, 155), ("Spring Boot", 437, 212), ("Socket.io", 497, 268)], [(0, 1), (1, 2), (2, 3), (1, 3)]),
    ("Mobile + Data", MINT, [("Flutter", 645, 118), ("Firebase", 695, 185), ("MongoDB", 660, 250)], [(0, 1), (1, 2)]),
    ("Cloud + DevOps", PEACH, [("AWS", 845, 100), ("GCP", 905, 145), ("Docker", 842, 192), ("Git", 912, 237), ("Linux", 850, 280)], [(0, 1), (1, 2), (2, 3), (3, 4)]),
]
PROJECTS = [  # (file, name, short line, planet colours, surface)
    ("prior", "Prior", "Task planner", ("#9ff0d1", "#6fd6b0", "#e2fff4"), "land"),
    ("gatherly", "Gatherly", "Campus events + AI", ("#ffd6a5", "#f2b77a", "#fff1dc"), "stripes"),
    ("tailor", "Tailor", "Tailoring e-commerce", ("#b9a7ff", "#8e7be6", "#e6deff"), "ring"),
    ("crafty-tote", "Crafty Tote", "Tote bag designer", ("#ffb3c7", "#f08aa6", "#ffe3ea"), "craters"),
]


def write(name, content):
    with open(os.path.join(ASSETS, name), "w") as f:
        f.write(content)
    print(name, f"{len(content) // 1024} KB")


# Banner -------------------------------------------------------------------------
W, H = 1000, 320
SLOT = 4.2
T = SLOT * len(ROLES)
roles, css = [], [ROCKET_CSS, ".float{animation:bob 5s ease-in-out infinite}"]
for i, role in enumerate(ROLES):
    rw = tp.width(role, 24, spacing=0.03)
    roles.append(f'<g class="r{i}"><path fill="{BLUE}" d="{tp.path(role, 24, W / 2, 212, anchor="c", spacing=0.03)}"/>'
                 f'{sparkle(W / 2 + rw / 2 + 18, 203, 7, PEACH)}</g>')
    css.append(f".r{i}{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop {T:.1f}s ease-out {i * SLOT:.1f}s infinite}}")
p = SLOT / T * 100
css.append(f"@keyframes pop{{0%{{opacity:0;transform:scale(.6)}}{p * .08:.2f}%{{opacity:1;transform:scale(1.08)}}{p * .14:.2f}%{{transform:scale(1)}}"
           f"{p * .85:.2f}%{{opacity:1;transform:scale(1)}}{p * .97:.2f}%,100%{{opacity:0;transform:scale(1)}}}}")
nw = tp.width(NAME, 58, "TitanOne-Regular.ttf", 0.01)
banner = (f'<rect width="{W}" height="{H}" rx="22" fill="url(#sky)"/>'
          f'<path d="M0 {H - 60}Q{W * .25} {H - 100} {W * .5} {H - 70}T{W} {H - 80}V{H - 22}Q{W} {H} {W - 22} {H}H22Q0 {H} 0 {H - 22}Z" fill="#5a4ea3" opacity=".55"/>'
          + sky_dots(W, H, 60, 1) + sky_sparkles(W, H, 24, 2, avoid=[(190, 60, 810, 280)])
          + f'<g class="float">{planet(110, 210, 52, "#b9a7ff", "#8e7be6", "#e6deff", "ring", uid="bp1")}</g>'
          + planet(880, 95, 34, "#ffd6a5", "#f2b77a", "#fff1dc", "craters", face=False, uid="bp2")
          + planet(905, 245, 22, "#9ff0d1", "#6fd6b0", "#e2fff4", "land", face=False, uid="bp3")
          + rocket(800, 210, .9)
          + sticker(NAME, 58, W / 2, 128) + sparkle(W / 2 + nw / 2 + 22, 72, 11, PEACH, "tw1")
          + "".join(roles)
          + f'<path fill="{TEXT_SOFT}" d="{tp.path(INTRO[0], 16, W / 2, 246, anchor="c")}"/>'
          + f'<path fill="{TEXT_SOFT}" opacity=".85" d="{tp.path(INTRO[1], 15, W / 2, 270, anchor="c")}"/>')
write("banner.svg", svg(W, H, banner, "".join(css), f"{NAME}. {', '.join(ROLES)}. {' '.join(INTRO)}"))

# Tech galaxy ----------------------------------------------------------------------
H = 340
body = [panel_bg(W, H, 3), sticker("My Tech Galaxy", 30, 40, 52, "l")]
for gi, (group, col, stars, links) in enumerate(TECH):
    for a, b in links:
        body.append(f'<path d="M{stars[a][1]} {stars[a][2]}L{stars[b][1]} {stars[b][2]}" stroke="{BLUE}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>')
    for i, (tool, x, y) in enumerate(stars):
        body.append(sparkle(x, y, 10 if i == 0 else 8, col, f"tw{(gi + i) % 3}"))
        body.append(f'<path fill="{TEXT}" d="{tp.path(tool, 15, x + 15, y + 5)}"/>')
    xs = [s[1] for s in stars]
    body.append(f'<path fill="{col}" d="{tp.path(group, 14, (min(xs) + max(xs)) / 2 + 40, 318, tp.BOLD, "c")}"/>')
summary = "; ".join(f"{g}: " + ", ".join(t for t, _, _ in s) for g, _, s, _ in TECH)
write("tech.svg", svg(W, H, "".join(body), title=f"My tech galaxy. {summary}"))

# Project planets: one image per project (each is its own link), dark and light text.
for i, (slug, name, line, (base, shade, light), kind) in enumerate(PROJECTS):
    for theme, sub in (("dark", "#c9c2f5"), ("light", "#4b3f8f")):
        PW, PH = 250, 230
        nd = tp.path(name, 22, PW / 2, 192, "TitanOne-Regular.ttf", "c", 0.01)
        b = (f'<g class="fl">{planet(PW / 2, 95, 50, base, shade, light, kind, uid=f"pp{i}")}</g>'
             f'<path d="{nd}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" transform="translate(0 2)"/>'
             f'<path d="{nd}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="{nd}" fill="{base}"/>'
             f'<path fill="{sub}" d="{tp.path(line, 14, PW / 2, 214, anchor="c")}"/>')
        c = f".fl{{animation:bob {3.2 + i * .4:.1f}s ease-in-out {i * .3:.1f}s infinite}}@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -8px}}}}"
        write(f"planet-{slug}-{theme}.svg", svg(PW, PH, b, c, f"{name}: {line}"))

# Contact stickers -------------------------------------------------------------------
for label, col in (("LinkedIn", MINT), ("Email", PEACH)):
    CW, CH = 196, 72
    b = (f'<rect x="3" y="9" width="190" height="58" rx="29" fill="{INK}"/>'
         f'<rect x="3" y="3" width="190" height="58" rx="29" fill="{col}" stroke="{INK}" stroke-width="4"/>'
         f'<path fill="{INK}" d="{tp.path(label, 24, CW / 2, 41, "TitanOne-Regular.ttf", "c")}"/>')
    write(f"contact-{label.lower()}.svg", svg(CW, CH, b, title=label))
