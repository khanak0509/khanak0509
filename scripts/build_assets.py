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
BG = "#0F1626"
CARD = "#141C2F"
LINE = "#24304A"
TEXT = "#E6EDF7"
MUTED = "#8A97B0"
BLUE = "#7CC6E8"
RED = "#FF5C6C"
GREEN = "#A8E05F"
YELLOW = "#FFD166"
PURPLE = "#B392F0"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
HAND = "'Patrick Hand', 'Comic Sans MS', 'Chalkboard SE', cursive"

# ---------------------------------------------------------------- data
LIKES = ["Flutter DevTools", "LangGraph agents", "C++ order books", "breaking LLMs", "shipping apps"]

UPSTREAM = [
    {
        "slug": "devtools", "org": "flutter", "repo": "devtools", "avatar": "flutter.png",
        "desc": "Flutter's debugging & profiling suite", "merged": 11, "accent": BLUE,
        "prs": [
            "Fix frames chart freeze after switching screens",
            "Show widget file path in the Inspector",
            "Add pin rows to the Profile Memory table",
        ],
    },
    {
        "slug": "klea", "org": "NeuroML", "repo": "klea", "avatar": "NeuroML.png",
        "desc": "AI research assistant for neuroscience", "merged": 21, "accent": GREEN,
        "prs": [
            "Cross-encoder rerank after RRF merge",
            "search_papers bundled tool",
            "Python 3.14 / 3.15 support",
        ],
    },
    {
        "slug": "site-www", "org": "dart-lang", "repo": "site-www", "avatar": "dart-lang.png",
        "desc": "dart.dev, the Dart website", "merged": 4, "accent": YELLOW,
        "prs": [
            "Make linter rule search smarter",
            "Add abstract interface class examples",
            "Clarify why Future.delayed prints later",
        ],
    },
]
ALSO = [
    ("zulip", "zulip-flutter", "zulip.png", "Empty-state placeholder for topic list"),
    ("hyperledger-cello", "cello", "hyperledger-cello.png", "Auto-fill chaincode sequence"),
    ("CodeBoarding", "CodeBoarding", "CodeBoarding.png", "GPT-4 optimized prompts"),
]

# (symbol, name, group) laid out in the real periodic-table silhouette
GROUPS = {"lang": (BLUE, "languages"), "ai": (RED, "AI / ML"), "app": (GREEN, "apps"), "infra": (YELLOW, "infra")}
ELEMENTS = {
    (0, 0): ("Py", "Python", "lang"),       (0, 9): ("Pt", "PyTorch", "ai"),
    (1, 0): ("C++", "C++", "lang"),         (1, 1): ("Dt", "Dart", "lang"),
    (1, 4): ("Lg", "LangGraph", "ai"),      (1, 5): ("Lc", "LangChain", "ai"),
    (1, 6): ("Hf", "Hugging Face", "ai"),   (1, 7): ("Cv", "OpenCV", "ai"),
    (1, 8): ("Sk", "scikit-learn", "ai"),   (1, 9): ("Mcp", "MCP", "ai"),
    (2, 0): ("Go", "Go", "lang"),           (2, 1): ("Ts", "TypeScript", "lang"),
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
    .blink{{animation:blink 1s steps(1) infinite}}
    @keyframes blink{{50%{{opacity:0}}}}
    .wave{{transform-box:fill-box;transform-origin:70% 80%;animation:wave 2.4s ease-in-out infinite}}
    @keyframes wave{{0%,60%,100%{{transform:rotate(0)}}10%,30%{{transform:rotate(14deg)}}20%,40%{{transform:rotate(-8deg)}}}}
    .math{{fill:{BLUE};opacity:.07}}
    """
    math = [("∑", 30, 40), ("σ(z)", 470, 50), ("∂x", 500, 130), ("λ", 480, 215), ("∇", 512, 292),
            ("e^iπ", 30, 370), ("O(n log n)", 250, 370), ("∫ f(x)dx", 410, 370)]
    m = "".join(f'<text class="mono math" x="{x}" y="{y}" font-size="18">{escape(t)}</text>' for t, x, y in math)
    likes = "".join(
        f'<text class="hand like" style="animation-delay:{i*step}s" x="56" y="262" font-size="46" fill="{RED}">{escape(w)}</text>'
        for i, w in enumerate(LIKES))
    chips, cx = "", 56
    for label, color in [("39 PRs merged upstream", PURPLE), ("62 repos", BLUE), ("IIT Jodhpur", GREEN)]:
        w = int(len(label) * 7.4) + 30
        chips += (f'<g transform="translate({cx},314)"><rect width="{w}" height="30" rx="15" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".45"/>'
                  f'<circle cx="15" cy="15" r="4" fill="{color}"/>'
                  f'<text class="sans" x="26" y="20" font-size="13" font-weight="600" fill="{color}">{label}</text></g>')
        cx += w + 10
    # polaroid
    fx, fy, fw, fh = 548, 34, 420, 312
    ix, iy, iw, ih = fx + 12, fy + 12, fw - 24, 224
    pol = (f'<g class="float"><g transform="rotate(3 {fx+fw/2} {fy+fh/2})">'
           f'<rect x="{fx+6}" y="{fy+10}" width="{fw}" height="{fh}" rx="6" fill="#000" opacity=".35"/>'
           f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="6" fill="#F7F4EC"/>'
           f'<clipPath id="ph"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="3"/></clipPath>'
           + img("oggy.jpg", ix, iy, iw, ih, "ph", "image/jpeg") +
           f'<text class="hand" x="{fx+fw/2}" y="{fy+fh-30}" font-size="26" fill="#2B2F3A" text-anchor="middle">me, 3 a.m., “one last fix”</text>'
           f'<rect x="{fx+fw/2-55}" y="{fy-14}" width="110" height="30" fill="{YELLOW}" opacity=".78" transform="rotate(-4 {fx+fw/2} {fy})"/>'
           "</g></g>")
    body = (f'<rect width="{W}" height="{H}" rx="22" fill="{BG}"/>{m}'
            f'<text class="mono" x="56" y="84" font-size="15" fill="{GREEN}">~/khanak $ whoami<tspan class="blink" fill="{TEXT}"> ▌</tspan></text>'
            f'<text class="hand" x="56" y="160" font-size="68" fill="{TEXT}">Hi, I’m <tspan fill="{BLUE}">Khanak</tspan></text>'
            f'<text class="hand" x="56" y="208" font-size="30" fill="{MUTED}">and I like…</text>'
            f'{likes}'
            f'<text class="sans" x="56" y="296" font-size="15" fill="{MUTED}">3rd-year CS · systems, AI &amp; open source</text>'
            f'{chips}{pol}')
    return svg(W, H, body, style)


# ---------------------------------------------------------------- upstream cards
CARD_CSS = f"""
.sans{{font-family:{SANS}}}
.in{{animation:in .6s ease-out both}}
@keyframes in{{from{{opacity:0;transform:translateX(-10px)}}to{{opacity:1;transform:none}}}}
"""


def card_frame(W, H, accent):
    return (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{CARD}" stroke="{LINE}"/>'
            f'<path d="M16 .5h{W-32}" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>')


def avatar(name, x, y, s, cid):
    r = s / 2
    return (f'<clipPath id="{cid}"><circle cx="{x+r}" cy="{y+r}" r="{r}"/></clipPath>'
            f'<circle cx="{x+r}" cy="{y+r}" r="{r}" fill="#fff"/>' + img(name, x, y, s, s, cid)
            + f'<circle cx="{x+r}" cy="{y+r}" r="{r}" stroke="{LINE}" stroke-width="2"/>')


def upstream_card(u):
    W, H = 480, 250
    rows = "".join(
        f'<g class="in" style="animation-delay:{.25+i*.18}s">{merge_icon(26, 120+i*36, PURPLE)}'
        f'<text class="sans" x="52" y="133" dy="{i*36}" font-size="14.5" fill="#C9D4E5">{escape(clip(p, 50))}</text></g>'
        for i, p in enumerate(u["prs"]))
    body = (card_frame(W, H, u["accent"]) + avatar(u["avatar"], 26, 26, 48, "av")
            + f'<text class="sans" x="90" y="48" font-size="19" font-weight="700" fill="{TEXT}"><tspan fill="{MUTED}" font-weight="500">{u["org"]}/</tspan>{u["repo"]}</text>'
            f'<text class="sans" x="90" y="69" font-size="13" fill="{MUTED}">{escape(u["desc"])}</text>'
            f'<text class="sans" x="452" y="60" font-size="40" font-weight="800" fill="{PURPLE}" text-anchor="end">{u["merged"]}</text>'
            f'<text class="sans" x="452" y="80" font-size="11" letter-spacing="1.5" fill="{MUTED}" text-anchor="end">MERGED</text>'
            f'<path d="M26 100h428" stroke="{LINE}"/>{rows}'
            f'<text class="sans" x="452" y="230" font-size="12" fill="{MUTED}" text-anchor="end">see all PRs ↗</text>')
    return svg(W, H, body, CARD_CSS)


def also_card():
    W, H = 480, 250
    rows = ""
    for i, (org, repo, av, pr) in enumerate(ALSO):
        y = 112 + i * 42
        rows += (f'<g class="in" style="animation-delay:{.25+i*.18}s">' + avatar(av, 26, y - 18, 28, f"a{i}")
                 + f'<text class="sans" x="66" y="{y-2}" font-size="13.5" font-weight="700" fill="{TEXT}"><tspan fill="{MUTED}" font-weight="500">{org}/</tspan>{repo}</text>'
                 f'<text class="sans" x="66" y="{y+15}" font-size="12.5" fill="#C9D4E5">{escape(pr)}</text></g>')
    body = (card_frame(W, H, PURPLE)
            + f'<text class="sans" x="26" y="48" font-size="19" font-weight="700" fill="{TEXT}">…and also merged into</text>'
            f'<text class="sans" x="26" y="69" font-size="13" fill="{MUTED}">first PRs that turned into habits</text>'
            f'<text class="sans" x="452" y="60" font-size="40" font-weight="800" fill="{PURPLE}" text-anchor="end">{len(ALSO)}</text>'
            f'<text class="sans" x="452" y="80" font-size="11" letter-spacing="1.5" fill="{MUTED}" text-anchor="end">MERGED</text>'
            f'<path d="M26 100h428" stroke="{LINE}"/>' + rows)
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
    .glow{{opacity:0;animation:glow 7s ease-in-out infinite}}
    @keyframes glow{{0%,100%{{opacity:0}}8%{{opacity:.9}}18%{{opacity:0}}}}
    .el,.glow{{transform-box:fill-box;transform-origin:center}}
    """
    tiles, num = "", 0
    for (r, c) in sorted(ELEMENTS):
        sym, name, grp = ELEMENTS[(r, c)]
        num += 1
        color = GROUPS[grp][0]
        x, y = PAD + c * (T + G), PAD + r * (TH + G)
        fs = 34 if len(sym) <= 2 else 27
        tiles += (f'<g class="el" style="animation-delay:{num*0.05:.2f}s">'
                  f'<rect x="{x}" y="{y}" width="{T}" height="{TH}" rx="10" fill="{color}" fill-opacity=".09" stroke="{color}" stroke-opacity=".55"/>'
                  f'<rect class="glow" style="animation-delay:{(r+c)*0.35:.2f}s" x="{x}" y="{y}" width="{T}" height="{TH}" rx="10" fill="{color}" fill-opacity=".22"/>'
                  f'<text class="sans" x="{x+9}" y="{y+18}" font-size="11" fill="{color}" opacity=".85">{num}</text>'
                  f'<text class="sans" x="{x+T/2}" y="{y+60}" font-size="{fs}" font-weight="700" fill="{color}" text-anchor="middle">{escape(sym)}</text>'
                  f'<text class="sans" x="{x+T/2}" y="{y+TH-12}" font-size="10.5" fill="{TEXT}" opacity=".8" text-anchor="middle">{escape(name)}</text></g>')
    # title sits in the empty notch, like the real table
    tx = PAD + 2 * (T + G)
    legend = ""
    for i, (color, label) in enumerate(GROUPS.values()):
        lx, ly = tx + 4 + (i % 2) * 92, PAD + TH + G + 44 + (i // 2) * 24
        legend += (f'<rect x="{lx}" y="{ly}" width="12" height="12" rx="3" fill="{color}"/>'
                   f'<text class="sans" x="{lx+18}" y="{ly+10.5}" font-size="12.5" fill="{MUTED}">{label}</text>')
    title = (f'<text class="hand" x="{PAD + 5*(T+G) - G/2}" y="{PAD+52}" font-size="40" fill="{TEXT}" text-anchor="middle">The Periodic Table of Khanak</text>'
             f'<text class="sans" x="{PAD + 5*(T+G) - G/2}" y="{PAD+80}" font-size="13" fill="{MUTED}" text-anchor="middle">elements I keep reacting with</text>'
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
