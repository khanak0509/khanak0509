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
        "desc": "Inspector · Performance · Logging panels",
        "prs": [
            "Fix frames chart freeze after switching screens",
            "Show widget file path in the Inspector",
            "Add pin rows to the Profile Memory table",
        ],
    },
    {
        "slug": "klea", "org": "NeuroML", "repo": "klea", "avatar": "NeuroML.png",
        "desc": "RAG retrieval · MCP tooling · releases",
        "prs": [
            "Cross-encoder rerank after RRF merge",
            "search_papers bundled tool",
            "Python 3.14 / 3.15 support",
        ],
    },
    {
        "slug": "sdk", "org": "dart-lang", "repo": "sdk", "avatar": "dart-lang.png",
        "desc": "Core library & tooling docs · via Gerrit",
        "prs": [
            "Clarify map modification during iteration",
            "Fix private named parameters example in CHANGELOG",
            "Add download button to session log page",
        ],
    },
    {
        "slug": "darnit", "org": "darnitdevorg", "repo": "darnit", "avatar": "darnit.png",
        "desc": "Threat modeling · security auditing",
        "prs": [
            "Batch threat-model review findings by query & file",
            "Stop diversity rebalance from looping forever",
            "Skip low-scoring findings in model consultation",
        ],
    },
]
ALSO = [  # (org, repo, avatar)
    ("zulip", "zulip-flutter", "zulip.png"),
    ("hyperledger-cello", "cello", "hyperledger-cello.png"),
    ("CodeBoarding", "CodeBoarding", "CodeBoarding.png"),
]

# the stack, as a sentence: (verb, [(icon file in assets/src/icons, label), ...])
TOOLBOX = [
    ("I think in", [("py", "Python"), ("dart", "Dart"), ("cpp", "C++"), ("sql", "SQL")]),
    ("build with", [("flutter", "Flutter"), ("fastapi", "FastAPI"), ("react", "React"), ("websocket", "WebSockets")]),
    ("train with", [("pytorch", "PyTorch"), ("tensorflow", "TensorFlow"), ("huggingface", "Transformers")]),
    ("wire agents with", [("langgraph", "LangGraph"), ("langchain", "LangChain"), ("mcp", "MCP")]),
    ("store in", [("postgres", "Postgres"), ("mysql", "MySQL"), ("redis", "Redis"), ("firebase", "Firebase")]),
    ("queue & watch with", [("rabbitmq", "RabbitMQ"), ("prometheus", "Prometheus")]),
    ("and ship on", [("docker", "Docker"), ("kubernetes", "Kubernetes"), ("github", "GitHub")]),
]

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
            f'<path d="M26 100h428" stroke="{LINE}"/>{rows}'
            f'<text class="sans" x="452" y="230" font-size="12" fill="{MUTED}" text-anchor="end">see all ↗</text>')
    return svg(W, H, body, CARD_CSS)


def also_card():
    W, H = 980, 92
    items = ""
    for i, (org, repo, av) in enumerate(ALSO):
        x = 210 + i * 255
        items += (f'<g class="in" style="animation-delay:{.2+i*.12:.2f}s">' + avatar(av, x, 32, 28, f"a{i}")
                  + f'<text class="sans" x="{x+38}" y="51" font-size="14" fill="{TEXT}" opacity=".9">'
                  f'<tspan fill="{MUTED}">{org}/</tspan>{repo}</text></g>')
    body = (card_frame(W, H)
            + f'<text class="sans" x="26" y="51" font-size="15" font-weight="600" fill="{MUTED}">also contributed to</text>'
            + items)
    return svg(W, H, body, CARD_CSS)


# ---------------------------------------------------------------- toolbox
def text_width(text, size):
    """Exact advance width of `text` in Patrick Hand, so icons sit right after words."""
    from fontTools.ttLib import TTFont
    font = TTFont(SRC / "patrick.woff2")
    cmap, hmtx, upm = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    return sum(hmtx[cmap[ord(c)]][0] for c in text) * size / upm


def toolbox():
    W, FS, ICON, LH = 1000, 32, 36, 62
    top = 104
    H = top + LH * len(TOOLBOX) + 8
    style = font_face() + f"""
    .hand{{font-family:{HAND}}}
    .line{{animation:rise .7s ease-out both}}
    @keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
    """
    verb_w = max(text_width(v, FS) for v, _ in TOOLBOX)

    def layout(tools, x):
        parts = []
        for k, (icon, label) in enumerate(tools):
            if k:
                sep = "&" if k == len(tools) - 1 else ","
                if sep == "&":
                    x += 10
                parts.append(("text", sep, x, MUTED))
                x += text_width(sep, FS) + 12
            parts.append(("icon", icon, x, None))
            x += ICON + 10
            parts.append(("text", label, x, TEXT))
            x += text_width(label, FS)
        return parts, x

    widest = max(layout(t, 0)[1] for _, t in TOOLBOX)
    left = (W - (verb_w + 24 + widest)) / 2          # center the whole block
    verb_col = left + verb_w
    lines = ""
    for n, (verb, tools) in enumerate(TOOLBOX):
        y = top + n * LH
        g = f'<text class="hand" x="{verb_col:.0f}" y="{y}" font-size="{FS}" fill="{MUTED}" text-anchor="end">{escape(verb)}</text>'
        for kind, val, x, color in layout(tools, verb_col + 24)[0]:
            if kind == "icon":
                g += img(f"icons/{val}.svg", round(x), y - ICON + 8, ICON, ICON, mime="image/svg+xml")
            else:
                g += f'<text class="hand" x="{x:.0f}" y="{y}" font-size="{FS}" fill="{color}">{escape(val)}</text>'
        lines += f'<g class="line" style="animation-delay:{.15 + n*.18:.2f}s">{g}</g>'
    head = f'<text class="hand" x="{left:.0f}" y="52" font-size="22" fill="{MUTED}" opacity=".8">how I work, roughly:</text>'
    body = f'<rect width="{W}" height="{H}" rx="20" fill="{BG}"/>{head}{lines}'
    return svg(W, H, body, style)


# ---------------------------------------------------------------- main
def main():
    out = {"hero.svg": hero(), "toolbox.svg": toolbox(), "oss-also.svg": also_card()}
    for u in UPSTREAM:
        out[f"oss-{u['slug']}.svg"] = upstream_card(u)
    for name, data in out.items():
        (OUT / name).write_text(data, encoding="utf-8")
        print(f"{name:20s} {len(data)/1024:6.1f} KB")


if __name__ == "__main__":
    main()
