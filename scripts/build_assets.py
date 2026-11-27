#!/usr/bin/env python3
"""Builds the hand-made SVGs used by the profile README.

Everything (fonts, avatars, the Oggy photo) is inlined as base64 because
GitHub renders README SVGs as <img>, which can't load external resources.

Edit the DATA section below, then run:  python3 scripts/build_assets.py
"""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "src"
OUT = ROOT / "assets"

# ---------------------------------------------------------------- palette
# Pulled from the Oggy frame: blue body, red nose, green desk.
BG = "#141922"
CARD = "#161B24"
LINE = "#262D3A"
TEXT = "#DCE1EA"
MUTED = "#7F8898"
BLUE = "#8DBBD6"
RED = "#E07A7F"
GREEN = "#A3C585"
YELLOW = "#DCC08A"
PURPLE = "#B4A3D6"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
HAND = "'Patrick Hand', 'Comic Sans MS', 'Chalkboard SE', cursive"

# ---------------------------------------------------------------- data
LIKES = ["open source", "breaking agents", "shipping apps"]

UPSTREAM = [
    {
        "slug": "devtools", "org": "flutter", "repo": "devtools", "avatar": "flutter.png",
        "desc": "Flutter's debugging & profiling suite", "merged": 11,
        "prs": [
            "Fix frames chart freeze after switching screens",
            "Show widget file path in the Inspector",
            "Add pin rows to the Profile Memory table",
        ],
    },
    {
        "slug": "klea", "org": "NeuroML", "repo": "klea", "avatar": "NeuroML.png",
        "desc": "AI research assistant for neuroscience", "merged": 21,
        "prs": [
            "Cross-encoder rerank after RRF merge",
            "search_papers bundled tool",
            "Python 3.14 / 3.15 support",
        ],
    },
    {
        "slug": "sdk", "org": "dart-lang", "repo": "sdk", "avatar": "dart-lang.png",
        "desc": "The Dart SDK · merged via Gerrit", "merged": 4, "unit": "COMMITS",
        "prs": [
            "Clarify map modification during iteration",
            "Fix private named parameters example in CHANGELOG",
            "Add download button to session log page",
        ],
    },
    {
        "slug": "site-www", "org": "dart-lang", "repo": "site-www", "avatar": "dart-lang.png",
        "desc": "dart.dev, the Dart website", "merged": 4,
        "prs": [
            "Make linter rule search smarter",
            "Add abstract interface class examples",
            "Clarify why Future.delayed prints later",
        ],
    },
]
ALSO = [  # (org, repo, merged)
    ("SomdattaNag", "Security-Screening-System", 23),
    ("kaushav07", "VisionMate", 4),
    ("spectre-v-101", "DSA_Project", 3),
    ("satvik091", "WisdomWeaver", 2),
    ("zulip", "zulip-flutter", 1),
    ("hyperledger-cello", "cello", 1),
    ("CodeBoarding", "CodeBoarding", 1),
    ("manideepBotsaa", "streamlit_application", 1),
]
TOTAL_MERGED = sum(u["merged"] for u in UPSTREAM) + sum(n for *_, n in ALSO)

# (symbol, name, group) laid out in the real periodic-table silhouette
GROUPS = {"lang": (BLUE, "languages"), "ai": (RED, "AI / ML"), "app": (GREEN, "apps"), "infra": (YELLOW, "infra")}
ELEMENTS = {
    (0, 0): ("Py", "Python", "lang"),       (0, 9): ("Pt", "PyTorch", "ai"),
    (1, 0): ("C++", "C++", "lang"),         (1, 1): ("Dt", "Dart", "lang"),
    (1, 4): ("Lg", "LangGraph", "ai"),      (1, 5): ("Lc", "LangChain", "ai"),
    (1, 6): ("Hf", "Hugging Face", "ai"),   (1, 7): ("Cv", "OpenCV", "ai"),
    (1, 8): ("Sk", "scikit-learn", "ai"),   (1, 9): ("Mcp", "MCP", "ai"),
    (2, 0): ("Ts", "TypeScript", "lang"),   (2, 1): ("Sq", "SQL", "lang"),
    (2, 2): ("Fl", "Flutter", "app"),       (2, 3): ("Fa", "FastAPI", "app"),
    (2, 4): ("Dk", "Docker", "infra"),      (2, 5): ("K8s", "Kubernetes", "infra"),
    (2, 6): ("Gr", "gRPC", "infra"),        (2, 7): ("Pg", "Postgres", "infra"),
    (2, 8): ("Mq", "RabbitMQ", "infra"),    (2, 9): ("Lx", "Linux", "infra"),
}


# ---------------------------------------------------------------- helpers
def b64(name):
    return base64.b64encode((SRC / name).read_bytes()).decode()


def font_face():
    return ("@font-face{font-family:'Patrick Hand';"
            f"src:url(data:font/woff2;base64,{b64('patrick.woff2')}) format('woff2');}}")


def img(name, x, y, w, h, clip=None, mime="image/png"):
    c = f' clip-path="url(#{clip})"' if clip else ""
    uri = f"data:{mime};base64,{b64(name)}"
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{uri}" '
            f'preserveAspectRatio="xMidYMid slice"{c}/>')


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
            f"<style>{style}</style>{body}</svg>\n")


def clip(text, n):
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def merge_icon(x, y, color):
    return (f'<g transform="translate({x},{y})" stroke="{color}" stroke-width="1.6" fill="none">'
            '<circle cx="4" cy="3" r="2"/><circle cx="4" cy="13" r="2"/><circle cx="12" cy="9" r="2"/>'
            '<path d="M4 5v6M4 5c0 3 2 4 6 4"/></g>')


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1000, 380
    n, step = len(LIKES), 2.6
    cycle = n * step
    on = 100 / n
    style = font_face() + f"""
    .hand{{font-family:{HAND}}} .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
    .like{{opacity:0;animation:like {cycle}s infinite both}}
    @keyframes like{{0%{{opacity:0;transform:translateY(14px)}}
      3%{{opacity:1;transform:translateY(0)}}
      {on - 3:.1f}%{{opacity:1;transform:translateY(0)}}
      {on:.1f}%,100%{{opacity:0;transform:translateY(-14px)}}}}
    .float{{animation:float 6s ease-in-out infinite}}
    @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
    .squig{{stroke-dasharray:260;animation:squig {step}s ease-out infinite}}
    @keyframes squig{{0%{{stroke-dashoffset:260;opacity:1}}30%{{stroke-dashoffset:0}}85%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}
    .note{{animation:fadein 1s .3s ease-out both, bob 5s 1.3s ease-in-out infinite}}
    @keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-4px)}}}}
    @keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
    """
    likes = "".join(
        f'<text class="hand like" style="animation-delay:{i*step}s" x="56" y="266" font-size="50" fill="{RED}">{escape(w)}</text>'
        for i, w in enumerate(LIKES))
    # thought cloud: Oggy is thinking the caption
    puffs = [(580, 62, 150, 30), (485, 56, 34, 34), (535, 42, 38, 36), (595, 38, 40, 34),
             (655, 44, 36, 34), (702, 58, 28, 28), (520, 80, 30, 26), (640, 82, 32, 26)]
    trail = [(700, 99, 6), (713, 106, 4), (722, 110, 2.8)]
    def blob(dx, dy, fill, op):
        return (f'<g fill="{fill}" opacity="{op}" transform="translate({dx},{dy})">'
                + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x, y, rx, ry in puffs)
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in trail) + "</g>")
    note = (f'<g class="note">{blob(3, 5, "#000", .28)}{blob(0, 0, "#F6F1E7", 1)}'
            f'<text class="hand" x="586" y="70" font-size="25" fill="#2B2F3A" text-anchor="middle">me, 3 a.m., “one last fix”</text></g>')
    glow = (f'<radialGradient id="g" cx="230" cy="190" r="300" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{BLUE}" stop-opacity=".13"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>'
            f'<rect width="{W}" height="{H}" rx="22" fill="url(#g)"/>')
    squig = (f'<path class="squig" d="M58 284 q 15 -9 30 0 t 30 0 t 30 0 t 30 0 t 30 0 t 30 0 t 30 0" '
             f'stroke="{RED}" stroke-width="3" stroke-linecap="round" opacity=".8"/>')
    # Oggy sits flush on the right, fading into the background
    ox = 470
    pol = (f'<clipPath id="hc"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
           f'<linearGradient id="fade" x1="{ox}" x2="{ox+200}" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
           '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>'
           f'<mask id="m"><rect x="{ox}" width="{W-ox}" height="{H}" fill="url(#fade)"/></mask>'
           f'<g clip-path="url(#hc)" mask="url(#m)">'
           f'<image x="{ox}" y="0" width="{W-ox}" height="{H}" href="data:image/jpeg;base64,{b64("oggy.jpg")}" preserveAspectRatio="xMaxYMid slice"/>'
           "</g>")
    body = (f'<rect width="{W}" height="{H}" rx="22" fill="{BG}"/>'
            f'{glow}'
            f'<text class="hand" x="56" y="150" font-size="72" fill="{TEXT}">Hi, I’m <tspan fill="{BLUE}">Khanak</tspan></text>'
            f'<text class="hand" x="58" y="204" font-size="30" fill="{MUTED}">and I like…</text>'
            f'{likes}{squig}'
            f'<text class="sans" x="58" y="336" font-size="14" letter-spacing=".3" fill="{MUTED}">3rd year @ IIT Jodhpur</text>'
            f'{pol}{note}')
    return svg(W, H, body, style)


# ---------------------------------------------------------------- upstream cards
CARD_CSS = f"""
.sans{{font-family:{SANS}}}
.in{{animation:in .6s ease-out both}}
@keyframes in{{from{{opacity:0;transform:translateX(-10px)}}to{{opacity:1;transform:none}}}}
"""


def card_frame(W, H):
    return f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{CARD}" stroke="{LINE}"/>'


def avatar(name, x, y, s, cid):
    r = s / 2
    return (f'<clipPath id="{cid}"><circle cx="{x+r}" cy="{y+r}" r="{r}"/></clipPath>'
            f'<circle cx="{x+r}" cy="{y+r}" r="{r}" fill="#fff"/>' + img(name, x, y, s, s, cid)
            + f'<circle cx="{x+r}" cy="{y+r}" r="{r}" stroke="{LINE}" stroke-width="2"/>')


def upstream_card(u):
    W, H = 480, 250
    rows = "".join(
        f'<g class="in" style="animation-delay:{.25+i*.18}s">{merge_icon(26, 120+i*36, PURPLE)}'
        f'<text class="sans" x="52" y="133" dy="{i*36}" font-size="14.5" fill="{TEXT}" opacity=".85">{escape(clip(p, 50))}</text></g>'
        for i, p in enumerate(u["prs"]))
    body = (card_frame(W, H) + avatar(u["avatar"], 26, 26, 48, "av")
            + f'<text class="sans" x="90" y="48" font-size="19" font-weight="700" fill="{TEXT}"><tspan fill="{MUTED}" font-weight="500">{u["org"]}/</tspan>{u["repo"]}</text>'
            f'<text class="sans" x="90" y="69" font-size="13" fill="{MUTED}">{escape(u["desc"])}</text>'
            f'<text class="sans" x="452" y="60" font-size="36" font-weight="700" fill="{TEXT}" text-anchor="end">{u["merged"]}</text>'
            f'<text class="sans" x="452" y="80" font-size="10.5" letter-spacing="1.5" fill="{MUTED}" text-anchor="end">{u.get("unit", "MERGED")}</text>'
            f'<path d="M26 100h428" stroke="{LINE}"/>{rows}'
            f'<text class="sans" x="452" y="230" font-size="12" fill="{MUTED}" text-anchor="end">see all ↗</text>')
    return svg(W, H, body, CARD_CSS)


def also_card():
    W, H = 980, 200
    rows = ""
    for i, (org, repo, n) in enumerate(ALSO):
        col, row = i // 4, i % 4
        x, y = 26 + col * 476, 100 + row * 26
        rows += (f'<g class="in" style="animation-delay:{.2+i*.08:.2f}s">{merge_icon(x, y-12, PURPLE)}'
                 f'<text class="sans" x="{x+26}" y="{y}" font-size="14" fill="{TEXT}" opacity=".85"><tspan fill="{MUTED}">{org}/</tspan>{repo}</text>'
                 f'<text class="sans" x="{x+440}" y="{y}" font-size="14" font-weight="600" fill="{TEXT}" text-anchor="end">{n}</text></g>')
    body = (card_frame(W, H)
            + f'<text class="sans" x="26" y="44" font-size="18" font-weight="700" fill="{TEXT}">…and also merged into</text>'
            f'<text class="sans" x="26" y="65" font-size="13" fill="{MUTED}">where the first PRs happened</text>'
            f'<text class="sans" x="954" y="58" font-size="36" font-weight="700" fill="{TEXT}" text-anchor="end">{sum(n for *_, n in ALSO)}</text>'
            f'<path d="M26 78h928" stroke="{LINE}"/>' + rows)
    return svg(W, H, body, CARD_CSS)


# ---------------------------------------------------------------- periodic table
def periodic():
    T, G, PAD = 86, 8, 22
    W = PAD * 2 + 10 * T + 9 * G
    H = PAD * 2 + 3 * (T + 8) + 2 * G
    TH = T + 8
    style = font_face() + f"""
    .hand{{font-family:{HAND}}} .sans{{font-family:{SANS}}}
    .el{{animation:pop .5s cubic-bezier(.2,1.4,.4,1) both}}
    @keyframes pop{{from{{opacity:0;transform:translateY(10px) scale(.92)}}to{{opacity:1;transform:none}}}}
    .el{{transform-box:fill-box;transform-origin:center}}
    """
    tiles, num = "", 0
    for (r, c) in sorted(ELEMENTS):
        sym, name, grp = ELEMENTS[(r, c)]
        num += 1
        color = GROUPS[grp][0]
        x, y = PAD + c * (T + G), PAD + r * (TH + G)
        fs = 34 if len(sym) <= 2 else 27
        tiles += (f'<g class="el" style="animation-delay:{num*0.05:.2f}s">'
                  f'<rect x="{x}" y="{y}" width="{T}" height="{TH}" rx="10" fill="{CARD}" stroke="{LINE}"/>'
                  f'<rect x="{x+10}" y="{y+TH-4}" width="{T-20}" height="2" rx="1" fill="{color}" opacity=".7"/>'
                  f'<text class="sans" x="{x+9}" y="{y+18}" font-size="11" fill="{MUTED}">{num}</text>'
                  f'<text class="sans" x="{x+T/2}" y="{y+60}" font-size="{fs}" font-weight="700" fill="{color}" text-anchor="middle">{escape(sym)}</text>'
                  f'<text class="sans" x="{x+T/2}" y="{y+TH-12}" font-size="10.5" fill="{TEXT}" opacity=".8" text-anchor="middle">{escape(name)}</text></g>')
    # title sits in the empty notch, like the real table
    tx = PAD + 2 * (T + G)
    legend = ""
    for i, (color, label) in enumerate(GROUPS.values()):
        lx, ly = tx + 4 + (i % 2) * 92, PAD + TH + G + 44 + (i // 2) * 24
        legend += (f'<rect x="{lx}" y="{ly}" width="12" height="12" rx="3" fill="{color}"/>'
                   f'<text class="sans" x="{lx+18}" y="{ly+10.5}" font-size="12.5" fill="{MUTED}">{label}</text>')
    title = (f'<text class="hand" x="{PAD + 5*(T+G) - G/2}" y="{PAD+62}" font-size="38" fill="{TEXT}" text-anchor="middle">elements I keep reacting with</text>'
             f'<text class="hand" x="{tx+4}" y="{PAD+TH+G+28}" font-size="20" fill="{MUTED}">legend</text>{legend}')
    body = f'<rect width="{W}" height="{H}" rx="20" fill="{BG}"/>{title}{tiles}'
    return svg(W, H, body, style)


# ---------------------------------------------------------------- main
def main():
    out = {"hero.svg": hero(), "periodic.svg": periodic(), "oss-also.svg": also_card()}
    for u in UPSTREAM:
        out[f"oss-{u['slug']}.svg"] = upstream_card(u)
    for name, data in out.items():
        (OUT / name).write_text(data, encoding="utf-8")
        print(f"{name:20s} {len(data)/1024:6.1f} KB")


if __name__ == "__main__":
    main()
