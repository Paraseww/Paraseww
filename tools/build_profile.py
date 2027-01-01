"""Draw the profile's static images into assets/: banner, tech galaxy, project planets, contact stickers.

usage: python tools/build_profile.py            (run from the repo root; needs fonttools)
Edit the lists below to change roles, tools, projects or the intro, then run it again.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp  # noqa: E402
from cartoon import (BLUE, CREAM, INK, LILAC, MINT, PEACH, PINK, ROCKET_CSS, TEXT, comet, themed,  # noqa: E402,F401
                     planet, rocket, sky_dots, sparkle, sticker, svg)

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
NAME = "Parami Sewwandi"
ROLES = ["Full-Stack Developer", "Mobile App Developer", "AI-Powered App Builder",
         "UI/UX Designer", "Open Source Contributor", "Real-World Problem Solver"]
INTRO = ["Turning ideas into reliable products.",
         "I design and build web, mobile and AI applications that solve real-world problems, with a focus on quality."]
TECH = [  # (group, colour, [(tool, x, y)], [links])
    ("Languages", CREAM, [("Python", 50, 112), ("Java", 105, 165), ("TypeScript", 45, 220), ("C#", 115, 272)], [(0, 1), (1, 2), (2, 3)]),
    ("Frontend", PINK, [("React", 250, 125), ("Next.js", 305, 190), ("Tailwind CSS", 237, 252)], [(0, 1), (1, 2), (2, 0)]),
    ("Backend", BLUE, [("Node.js", 440, 105), ("Express", 505, 155), ("Spring Boot", 437, 212), ("Socket.io", 497, 268)], [(0, 1), (1, 2), (2, 3), (1, 3)]),
    ("Mobile + Data", MINT, [("Flutter", 645, 118), ("Firebase", 695, 185), ("MongoDB", 660, 250)], [(0, 1), (1, 2)]),
    ("Cloud + DevOps", PEACH, [("AWS", 845, 100), ("GCP", 905, 145), ("Docker", 842, 192), ("Git", 912, 237), ("Linux", 850, 280)], [(0, 1), (1, 2), (2, 3), (3, 4)]),
]
PROJECTS = [  # (file, name, short line, planet colours, surface), in the order the README shows them
    ("bookhearth", "Bookhearth", "Books read aloud", ("#ff9d7e", "#e8764f", "#ffd9c9"), "embers"),
    ("prior", "Prior", "Task planner", ("#9ff0d1", "#6fd6b0", "#e2fff4"), "land"),
    ("gatherly", "Gatherly", "Campus events + AI", ("#ffd6a5", "#f2b77a", "#fff1dc"), "stripes"),
    ("tailor", "Tailor", "Tailoring e-commerce", ("#b9a7ff", "#8e7be6", "#e6deff"), "ring"),
    ("crafty-tote", "Crafty Tote", "Tote bag designer", ("#ffb3c7", "#f08aa6", "#ffe3ea"), "craters"),
]

# Project names on GitHub's light theme: the planet colours, deep enough to read on white.
LIGHT_NAMES = {"bookhearth": "#a93a18", "prior": "#0b6848", "gatherly": "#984700", "tailor": "#4f43a0", "crafty-tote": "#a82c56"}


def write(name, content):
    with open(os.path.join(ASSETS, name), "w") as f:
        f.write(content)
    print(name, f"{len(content) // 1024} KB")


# Banner: the signature, one small moon and a few faint stars --------------------------
W, H = 1000, 230
SLOT = 4.2
T = SLOT * len(ROLES)
css = []
for i in range(len(ROLES)):
    css.append(f".r{i}{{opacity:0;animation:fade {T:.1f}s ease-in-out {i * SLOT:.1f}s infinite}}")
p = SLOT / T * 100
css.append(f"@keyframes fade{{0%{{opacity:0}}{p * .12:.2f}%,{p * .85:.2f}%{{opacity:1}}{p * .97:.2f}%,100%{{opacity:0}}}}")
from cartoon import HEADING, HEADING_FONT  # noqa: E402
NAME_FONT = HEADING_FONT if HEADING == "plain" else "TitanOne-Regular.ttf"
SIGNATURE_FONT = "WindSong-Medium.ttf"  # the banner name, written as a signature
STARS = [(60, 70), (135, 165), (190, 38), (770, 30), (955, 155)]  # all clear of the words
# No background: the banner sits on GitHub's page, so its colours follow the theme.
BANNER_THEMES = {
    "dark": dict(name="url(#cream)", role=LILAC, intro="#ffffff", soft="#c9c2f5", gold=PEACH),
    "light": dict(name="#1f1f5c", role="#4f43a0", intro="#1f2340", soft="#3a3566", gold="#984700"),
}
for theme, th in BANNER_THEMES.items():
    banner = ("".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{th["soft"]}" opacity=".7"/>' for x, y in STARS)
              + sparkle(110, 100, 8, th["gold"], "tw1")
              + planet(890, 85, 24, "#ffd6a5", "#f2b77a", "#fff1dc", "craters", face=False, uid="bp2")
              + f'<path fill="{th["name"]}" d="{tp.path(NAME, 62, W / 2, 90, SIGNATURE_FONT, "c")}"/>'
              + "".join(f'<path class="r{i}" fill="{th["role"]}" d="{tp.path(role, 21, W / 2, 134, anchor="c", spacing=0.03)}"/>'
                        for i, role in enumerate(ROLES))
              + f'<path fill="{th["intro"]}" d="{tp.path(INTRO[0], 17, W / 2, 172, anchor="c")}"/>'
              + f'<path fill="{th["intro"]}" d="{tp.path(INTRO[1], 14, W / 2, 198, anchor="c")}"/>')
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
ACTIONS = {  # DELAY is the planet's turn in the row
    "bookhearth": "@keyframes act{0%,24%,100%{transform:rotate(0)}4%,12%,20%{transform:rotate(-5deg)}8%,16%{transform:rotate(5deg)}}"
                  ".wave{opacity:0;animation:wave 8s ease-out DELAY infinite}.w2{animation-delay:calc(DELAY + .25s)}"
                  "@keyframes wave{0%,2%{opacity:0}6%,16%{opacity:1}24%,100%{opacity:0}}",
    "prior": "@keyframes act{0%,24%,100%{transform:none}3%{transform:translateY(5px) scale(1.07,.93)}8%{transform:translateY(-20px) scale(.97,1.04)}13%{transform:translateY(4px) scale(1.05,.95)}18%{transform:translateY(-8px)}}",
    "gatherly": ".eyer{animation:wink 8s linear DELAY infinite}@keyframes wink{0%,4%,16%,100%{transform:scaleY(1)}6%,14%{transform:scaleY(.12)}}"
                "@keyframes act{0%,22%,100%{transform:rotate(0)}6%,14%{transform:rotate(9deg)}}",
    "tailor": ".ring{transform-origin:125px 95px;animation:ring 8s ease-in-out DELAY infinite}@keyframes ring{0%,24%,100%{transform:rotate(0)}6%{transform:rotate(22deg)}13%{transform:rotate(-12deg)}19%{transform:rotate(6deg)}}",
    "crafty-tote": WIGGLE,
}


def listener(cx, cy, r):
    """What Bookhearth's planet wears and holds: headphones, an open book, and the sound beside them."""
    ink = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    band = f"M{cx - r - 3} {cy - 4}A{r + 3} {r + 5} 0 0 1 {cx + r + 3} {cy - 4}"
    out = [f'<path d="{band}" fill="none" stroke="{INK}" stroke-width="13"/><path d="{band}" fill="none" stroke="{CREAM}" stroke-width="6"/>']
    for side in (-1, 1):
        x = cx + side * (r + 3)
        out.append(f'<rect x="{x - 8}" y="{cy - 15}" width="16" height="32" rx="8" fill="{CREAM}" {ink}/>')
        for n, (gap, h) in enumerate(((17, 9), (26, 15))):
            out.append(f'<path class="wave w{n + 1}" d="M{x + side * gap} {cy + 1 - h}q{side * h * .6:.1f} {h} 0 {2 * h}" fill="none" '
                       f'stroke="{PEACH_DEEP}" stroke-width="4" stroke-linecap="round"/>')
    y = cy + r * .56
    for side in (-1, 1):
        out.append(f'<path d="M{cx} {y + 6}q{side * 16} -12 {side * 37} -5v28q{side * -21} -7 {side * -37} 5Z" fill="{CREAM}" {ink}/>')
        for dy in (9, 16):
            out.append(f'<path d="M{cx + side * 9} {y + dy - 2}q{side * 9} -5 {side * 19} -4" fill="none" stroke="#c9a877" stroke-width="2.5" stroke-linecap="round"/>')
    return "".join(out)


PEACH_DEEP = "#e8964a"  # reads on GitHub's dark and light pages

# Project planets: one image per project (each is its own link), dark and light text.
for i, (slug, name, line, (base, shade, light), kind) in enumerate(PROJECTS):
    for theme, sub in (("dark", "#c9c2f5"), ("light", "#3a3566")):
        PW, PH = 250, 230
        nd = tp.path(name, 22, PW / 2, 192, NAME_FONT, "c", 0.01)
        title_col = {"dark": base, "light": LIGHT_NAMES[slug]}[theme]
        name_svg = (f'<path d="{nd}" fill="{title_col}"/>' if HEADING == "plain" else
                    f'<path d="{nd}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" transform="translate(0 2)"/>'
                    f'<path d="{nd}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="{nd}" fill="{base}"/>')
        b = (f'<g class="fl"><g class="act">{planet(PW / 2, 95, 50, base, shade, light, kind, uid=f"pp{i}")}{listener(PW / 2, 95, 50) if slug == "bookhearth" else ""}</g>{sparkle(PW / 2 + 60, 48, 11, PEACH, "pop")}</g>{name_svg}'
             f'<path fill="{sub}" d="{tp.path(line, 14, PW / 2, 214, anchor="c")}"/>')
        c = f".fl{{animation:bob {3.2 + i * .4:.1f}s ease-in-out {i * .3:.1f}s infinite}}@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -8px}}}}"
        delay = round(i * 8 / len(PROJECTS), 1)  # one planet at a time within the 8 s loop
        c += PLANET_LIFE.format(delay=delay, blink=0.7 + i * 0.9) + ACTIONS[slug].replace("DELAY", f"{delay}s")
        write(f"planet-{slug}-{theme}.svg", svg(PW, PH, b, c, f"{name}: {line}"))

# Contact stickers -------------------------------------------------------------------
for label, col in (("LinkedIn", MINT), ("Email", PEACH)):
    CW, CH = 196, 72
    b = (f'<rect x="3" y="9" width="190" height="58" rx="29" fill="{INK}"/>'
         f'<rect x="3" y="3" width="190" height="58" rx="29" fill="{col}" stroke="{INK}" stroke-width="4"/>'
         f'<path fill="{INK}" d="{tp.path(label, 22 if HEADING == "plain" else 24, CW / 2, 41, NAME_FONT, "c")}"/>')
    write(f"contact-{label.lower()}.svg", svg(CW, CH, b, title=label))
