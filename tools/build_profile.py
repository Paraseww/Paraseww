"""Draw the profile's static images into assets/: banner, tech galaxy, project planets, contact stickers.

usage: python tools/build_profile.py            (run from the repo root; needs fonttools)
Edit the lists below to change roles, tools, projects or the intro, then run it again.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp  # noqa: E402
from cartoon import (BLUE, CREAM, INK, LILAC, MINT, PEACH, PINK, ROCKET_CSS, TEXT, TEXT_SOFT, comet, themed,  # noqa: E402,F401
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


# Banner: kept simple and compact; one ringed planet, one moon, a few sparkles ---------
W, H = 1000, 230
SLOT = 4.2
T = SLOT * len(ROLES)
roles, css = [], [".float{animation:bob 5s ease-in-out infinite}@keyframes bob{0%,100%{translate:0 0}50%{translate:0 -6px}}"]
for i, role in enumerate(ROLES):
    rw = tp.width(role, 21, spacing=0.03)
    roles.append(f'<g class="r{i}"><path fill="{BLUE}" d="{tp.path(role, 21, W / 2, 134, anchor="c", spacing=0.03)}"/>'
                 f'{sparkle(W / 2 + rw / 2 + 16, 126, 6, PEACH)}</g>')
    css.append(f".r{i}{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop {T:.1f}s ease-out {i * SLOT:.1f}s infinite}}")
p = SLOT / T * 100
css.append(f"@keyframes pop{{0%{{opacity:0;transform:scale(.6)}}{p * .08:.2f}%{{opacity:1;transform:scale(1.08)}}{p * .14:.2f}%{{transform:scale(1)}}"
           f"{p * .85:.2f}%{{opacity:1;transform:scale(1)}}{p * .97:.2f}%,100%{{opacity:0;transform:scale(1)}}}}")
from cartoon import HEADING, HEADING_FONT  # noqa: E402
NAME_FONT = HEADING_FONT if HEADING == "plain" else "TitanOne-Regular.ttf"
SIGNATURE_FONT = "WindSong-Medium.ttf"  # the banner name, written as a signature
# No background: the banner sits on GitHub's page, so text and sparkle colours follow the theme.
BANNER_THEMES = {
    "dark": dict(name="url(#cream)", role=BLUE, intro=TEXT_SOFT, dots=BLUE, sparkles=(CREAM, BLUE, PINK)),
    "light": dict(name="#2a2a6e", role="#4b3f8f", intro="#4a4f6a", dots="#8f86d6", sparkles=(PEACH, LILAC, "#ff9fb3")),
}
for theme, th in BANNER_THEMES.items():
    roles_t = [r.replace(f'fill="{BLUE}"', f'fill="{th["role"]}"') for r in roles]
    banner = (sky_dots(W, H, 35, 1, th["dots"]) + sky_sparkles(W, H, 10, 2, avoid=[(170, 20, 830, 215)], colors=th["sparkles"])
              + f'<g class="float">{planet(105, 135, 38, "#b9a7ff", "#8e7be6", "#e6deff", "ring", uid="bp1")}</g>'
              + planet(900, 85, 26, "#ffd6a5", "#f2b77a", "#fff1dc", "craters", face=False, uid="bp2")
              + f'<path fill="{th["name"]}" d="{tp.path(NAME, 62, W / 2, 90, SIGNATURE_FONT, "c")}"/>'
              + "".join(roles_t)
              + f'<path fill="{th["intro"]}" d="{tp.path(INTRO[0], 15, W / 2, 170, anchor="c")}"/>'
              + f'<path fill="{th["intro"]}" opacity=".85" d="{tp.path(INTRO[1], 14, W / 2, 193, anchor="c")}"/>')
    write(f"banner-{theme}.svg", svg(W, H, banner, "".join(css), f"{NAME}. {', '.join(ROLES)}. {' '.join(INTRO)}"))

# Tech galaxy ----------------------------------------------------------------------
H = 340
body = [sky_dots(W, H, 25, 3), sticker("My Tech Galaxy", 30, 40, 52, "l")]
for gi, (group, col, stars, links) in enumerate(TECH):
    for a, b in links:
        body.append(f'<path d="M{stars[a][1]} {stars[a][2]}L{stars[b][1]} {stars[b][2]}" stroke="{BLUE}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>')
    for i, (tool, x, y) in enumerate(stars):
        body.append(sparkle(x, y, 10 if i == 0 else 8, col, f"tw{(gi + i) % 3}"))
        body.append(f'<path fill="{TEXT}" d="{tp.path(tool, 15, x + 15, y + 5)}"/>')
    xs = [s[1] for s in stars]
    body.append(f'<path fill="{col}" d="{tp.path(group, 14, (min(xs) + max(xs)) / 2 + 40, 318, tp.BOLD, "c")}"/>')
summary = "; ".join(f"{g}: " + ", ".join(t for t, _, _ in s) for g, _, s, _ in TECH)
for theme in ("dark", "light"):
    write(f"tech-{theme}.svg", svg(W, H, themed("".join(body), theme), title=f"My tech galaxy. {summary}"))

# Planets take turns: an 8 second loop, each acting in its own 2 second slot. Everyone blinks.
PLANET_LIFE = (".eye{{transform-box:fill-box;transform-origin:center;animation:blink 4s linear {blink}s infinite}}"
               "@keyframes blink{{0%,94%,100%{{transform:scaleY(1)}}97%{{transform:scaleY(.1)}}}}"
               ".act{{transform-origin:125px 95px;animation:act 8s ease-in-out {delay}s infinite}}"
               ".pop{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop 8s ease-out {delay}s infinite}}"
               "@keyframes pop{{0%,3%{{opacity:0;transform:scale(0)}}8%{{opacity:1;transform:scale(1.2)}}16%{{opacity:1;transform:scale(1)}}22%,100%{{opacity:0;transform:scale(0)}}}}"
               "@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}")
WIGGLE = "@keyframes act{0%,24%,100%{transform:rotate(0)}4%,12%{transform:rotate(-10deg)}8%,16%{transform:rotate(10deg)}20%{transform:rotate(-4deg)}}"
ACTIONS = {
    "prior": "@keyframes act{0%,24%,100%{transform:none}3%{transform:translateY(5px) scale(1.07,.93)}8%{transform:translateY(-20px) scale(.97,1.04)}13%{transform:translateY(4px) scale(1.05,.95)}18%{transform:translateY(-8px)}}",
    "gatherly": ".eyer{animation:wink 8s linear 2s infinite}@keyframes wink{0%,4%,16%,100%{transform:scaleY(1)}6%,14%{transform:scaleY(.12)}}"
                "@keyframes act{0%,22%,100%{transform:rotate(0)}6%,14%{transform:rotate(9deg)}}",
    "tailor": ".ring{transform-origin:125px 95px;animation:ring 8s ease-in-out 4s infinite}@keyframes ring{0%,24%,100%{transform:rotate(0)}6%{transform:rotate(22deg)}13%{transform:rotate(-12deg)}19%{transform:rotate(6deg)}}",
    "crafty-tote": WIGGLE,
}

# Project planets: one image per project (each is its own link), dark and light text.
for i, (slug, name, line, (base, shade, light), kind) in enumerate(PROJECTS):
    for theme, sub in (("dark", "#c9c2f5"), ("light", "#4b3f8f")):
        PW, PH = 250, 230
        nd = tp.path(name, 22, PW / 2, 192, NAME_FONT, "c", 0.01)
        title_col = {"dark": base, "light": shade}[theme]
        name_svg = (f'<path d="{nd}" fill="{title_col}"/>' if HEADING == "plain" else
                    f'<path d="{nd}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" transform="translate(0 2)"/>'
                    f'<path d="{nd}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="{nd}" fill="{base}"/>')
        b = (f'<g class="fl"><g class="act">{planet(PW / 2, 95, 50, base, shade, light, kind, uid=f"pp{i}")}</g>{sparkle(PW / 2 + 60, 48, 11, PEACH, "pop")}</g>{name_svg}'
             f'<path fill="{sub}" d="{tp.path(line, 14, PW / 2, 214, anchor="c")}"/>')
        c = f".fl{{animation:bob {3.2 + i * .4:.1f}s ease-in-out {i * .3:.1f}s infinite}}@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -8px}}}}"
        c += PLANET_LIFE.format(delay=i * 2, blink=0.7 + i * 0.9) + ACTIONS[slug]
        write(f"planet-{slug}-{theme}.svg", svg(PW, PH, b, c, f"{name}: {line}"))

# Contact stickers -------------------------------------------------------------------
for label, col in (("LinkedIn", MINT), ("Email", PEACH)):
    CW, CH = 196, 72
    b = (f'<rect x="3" y="9" width="190" height="58" rx="29" fill="{INK}"/>'
         f'<rect x="3" y="3" width="190" height="58" rx="29" fill="{col}" stroke="{INK}" stroke-width="4"/>'
         f'<path fill="{INK}" d="{tp.path(label, 22 if HEADING == "plain" else 24, CW / 2, 41, NAME_FONT, "c")}"/>')
    write(f"contact-{label.lower()}.svg", svg(CW, CH, b, title=label))
