"""Shared drawing pieces for the cartoon galaxy profile: sparkles, planets, comet, sticker text, panels."""
import random

import textpath as tp

import os

TITAN = "TitanOne-Regular.ttf"
# Heading style: "sticker" (chunky outlined) or "plain" (clean text, no outline or shadow).
HEADING = os.environ.get("HEADING", "plain")
HEADING_FONT = os.environ.get("HEADING_FONT", "SpaceGrotesk-700.ttf")
INK = "#1b2440"                       # outline colour for every cartoon shape
CREAM, PINK, BLUE, MINT, PEACH, LILAC = "#fff6d8", "#ffd1dc", "#cfe8ff", "#c8f5e4", "#ffd59e", "#bdb3ff"
TEXT, TEXT_SOFT = "#f4f1ff", "#e9e3ff"

DEFS = ('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a6e"/><stop offset="1" stop-color="#3d3585"/></linearGradient>'
        '<linearGradient id="cream" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#ffe2b8"/></linearGradient>')
TWINKLE = (".tw0{animation:tw 2.2s ease-in-out infinite}.tw1{animation:tw 3s ease-in-out .6s infinite}"
           ".tw2{animation:tw 2.6s ease-in-out 1.1s infinite}@keyframes tw{0%,100%{opacity:1}50%{opacity:.35}}")


def sparkle(x, y, r, color=CREAM, cls="", extra=""):
    """Four-point cartoon star."""
    k = r * 0.28
    d = (f"M{x:.1f} {y - r:.1f}Q{x + k:.1f} {y - k:.1f} {x + r:.1f} {y:.1f}Q{x + k:.1f} {y + k:.1f} {x:.1f} {y + r:.1f}"
         f"Q{x - k:.1f} {y + k:.1f} {x - r:.1f} {y:.1f}Q{x - k:.1f} {y - k:.1f} {x:.1f} {y - r:.1f}Z")
    c = f' class="{cls}"' if cls else ""
    return f'<path{c}{extra} d="{d}" fill="{color}"/>'


def sky_dots(w, h, n, seed, color=BLUE):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{rnd.uniform(10, w - 10):.0f}" cy="{rnd.uniform(10, h - 10):.0f}" r="1.5" fill="{color}" opacity=".6"/>' for _ in range(n))


def sky_sparkles(w, h, n, seed, avoid=None, colors=(CREAM, BLUE, PINK)):
    """Scattered twinkling sparkles; avoid is a list of (x0, y0, x1, y1) boxes to keep clear."""
    rnd, out = random.Random(seed), []
    while len(out) < n:
        x, y = rnd.uniform(20, w - 20), rnd.uniform(15, h - 15)
        if avoid and any(a <= x <= c and b <= y <= d for a, b, c, d in avoid):
            continue
        out.append(sparkle(x, y, rnd.choice([3, 4, 6, 8]), rnd.choice(list(colors)), f"tw{len(out) % 3}"))
    return "".join(out)


def planet(cx, cy, r, base, shade, light, kind, face=True, uid="p"):
    """Flat cartoon planet with ink outline, shadow, highlight and a surface style: ring, stripes, craters or land."""
    cid = f"{uid}c"
    out = [f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>']
    ring = lambda sweep: "".join(  # noqa: E731
        f'<path d="M{cx - r * 1.75} {cy}A{r * 1.75} {r * .42} 0 0 {sweep} {cx + r * 1.75} {cy}" transform="rotate(-14 {cx} {cy})" '
        f'fill="none" stroke="{col}" stroke-width="{w}"/>' for col, w in ((INK, r * .32 + 5), (PEACH, r * .32)))
    if kind == "ring":
        out.append(f'<g class="ring">{ring(1)}</g>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}"/><g clip-path="url(#{cid})">')
    if kind == "stripes":
        for dy in (-0.45, -0.05, 0.38):
            out.append(f'<path d="M{cx - r} {cy + dy * r}Q{cx} {cy + dy * r - r * .18} {cx + r} {cy + dy * r}" stroke="{shade}" stroke-width="{r * .16}" fill="none"/>')
    elif kind == "craters":
        for ox, oy, rr in ((-.35, -.3, .18), (.3, .25, .14), (-.1, .45, .1)):
            out.append(f'<circle cx="{cx + ox * r}" cy="{cy + oy * r}" r="{rr * r}" fill="{shade}"/>')
    elif kind == "land":
        out.append(f'<path d="M{cx - r * .7} {cy - r * .2}q{r * .3} {-r * .5} {r * .6} {-r * .2}q{r * .2} {r * .3} {-r * .1} {r * .5}q{-r * .3} {r * .1} {-r * .5} {-r * .3}Z" fill="{shade}"/>'
                   f'<path d="M{cx + r * .1} {cy + r * .3}q{r * .4} {-r * .2} {r * .6} {r * .1}q{-r * .1} {r * .3} {-r * .4} {r * .2}Z" fill="{shade}"/>')
    out.append(f'<circle cx="{cx + r * .4}" cy="{cy + r * .4}" r="{r}" fill="{INK}" opacity=".18"/></g>')
    out.append(f'<path d="M{cx - r * .62} {cy - r * .25}A{r * .7} {r * .7} 0 0 1 {cx - r * .2} {cy - r * .66}" stroke="{light}" stroke-width="{r * .12}" stroke-linecap="round" fill="none"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>')
    if kind == "ring":
        out.append(f'<g class="ring">{ring(0)}</g>')
    if face:
        e = r * .2
        out.append(f'<g class="eye"><circle cx="{cx - e}" cy="{cy - e * .1}" r="{r * .07}" fill="{INK}"/></g><g class="eye eyer"><circle cx="{cx + e}" cy="{cy - e * .1}" r="{r * .07}" fill="{INK}"/></g>'
                   f'<path d="M{cx - e * .55} {cy + e * .7}Q{cx} {cy + e * 1.3} {cx + e * .55} {cy + e * .7}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                   f'<circle cx="{cx - e * 1.7}" cy="{cy + e * .7}" r="{r * .09}" fill="#ff9fb3" opacity=".8"/><circle cx="{cx + e * 1.7}" cy="{cy + e * .7}" r="{r * .09}" fill="#ff9fb3" opacity=".8"/>')
    return "".join(out)


def rocket(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) rotate(35) scale({s})"><g class="rocket">
<path class="flame" d="M-9 34Q0 62 9 34Z" fill="#ffb347" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<path d="M-14 18L-26 34L-12 30Z M14 18L26 34L12 30Z" fill="#ff7a8a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<path d="M0 -38C16 -22 16 10 12 32H-12C-16 10 -16 -22 0 -38Z" fill="#f4f7ff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>
<circle cy="-6" r="7" fill="#8fd0ff" stroke="{INK}" stroke-width="3"/>
<path d="M-6 -30Q0 -38 6 -30" fill="#ff7a8a" stroke="{INK}" stroke-width="3"/></g></g>'''


ROCKET_CSS = (".rocket{animation:bob 3s ease-in-out infinite}@keyframes bob{0%,100%{translate:0 0}50%{translate:0 -10px}}"
              ".flame{transform-box:fill-box;transform-origin:50% 0;animation:fl .25s ease-in-out infinite alternate}@keyframes fl{to{transform:scaleY(1.3)}}")


def comet(scale=1.0):
    """Cartoon comet pointing right (+x): chunky cream star head with a curvy pastel tail. Drawn around (0, 0)."""
    s = scale
    tail = []
    for col, dy, w in ((BLUE, -9, 7), (PINK, 0, 8), (PEACH, 9, 7)):
        tail.append(f'<path d="M{-8 * s} {dy * s * .4}C{-40 * s} {dy * s} {-70 * s} {dy * s - 10 * s} {-110 * s} {dy * s * 1.4}" '
                    f'stroke="{INK}" stroke-width="{(w + 4) * s}" stroke-linecap="round" fill="none"/>')
        tail.append(f'<path d="M{-8 * s} {dy * s * .4}C{-40 * s} {dy * s} {-70 * s} {dy * s - 10 * s} {-110 * s} {dy * s * 1.4}" '
                    f'stroke="{col}" stroke-width="{w * s}" stroke-linecap="round" fill="none"/>')
    pts = []
    for i in range(10):
        a = -3.14159 / 2 + i * 3.14159 / 5
        rr = (16 if i % 2 == 0 else 8) * s
        pts.append(f"{rr * __import__('math').cos(a):.1f} {rr * __import__('math').sin(a):.1f}")
    head = (f'<path d="M{"L".join(pts)}Z" transform="rotate(90)" fill="url(#cream)" stroke="{INK}" stroke-width="{3.5 * s}" stroke-linejoin="round"/>'
            f'<circle cx="{-3 * s}" cy="{-2 * s}" r="{1.6 * s}" fill="{INK}"/><circle cx="{3 * s}" cy="{-2 * s}" r="{1.6 * s}" fill="{INK}"/>'
            f'<path d="M{-2.5 * s} {2.5 * s}Q0 {5 * s} {2.5 * s} {2.5 * s}" stroke="{INK}" stroke-width="{1.6 * s}" fill="none" stroke-linecap="round"/>')
    return "".join(tail) + head


def sticker(text, size, x, y, anchor="c", fill="url(#cream)", font=TITAN):
    """Chunky sticker text: drop shadow, ink outline, coloured fill."""
    if HEADING == "plain":
        f = HEADING_FONT
        d = tp.path(text, size, x, y, f, anchor, 0.0)
        return f'<path d="{d}" fill="{fill}"/>'
    d = tp.path(text, size, x, y, font, anchor, 0.01)
    sw = max(size * 0.14, 4)
    return (f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round" transform="translate(0 {size * .08:.1f})"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round"/><path d="{d}" fill="{fill}"/>')


def svg(w, h, body, css="", title="", extra_defs=""):
    from html import escape
    t = f"<title>{escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">{t}'
            f"<defs>{DEFS}{extra_defs}</defs><style>{TWINKLE}{css}</style>{body}</svg>\n")


# Sections have no background, so pastel colours swap for deeper ones on GitHub's light theme.
LIGHT = {TEXT: "#3a3f5c", CREAM: "#946200", PINK: "#c2406a", BLUE: "#2f6fb5", MINT: "#12805c", PEACH: "#b8590a",
         LILAC: "#6256b5", "#8f86d6": "#8f86d6", "url(#cream)": "#2a2a6e"}


def themed(body, theme):
    if theme == "light":
        for a, b in LIGHT.items():
            body = body.replace(f'"{a}"', f'"{b}"')
    return body
