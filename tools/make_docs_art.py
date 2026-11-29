#!/usr/bin/env python3
"""Draw the README decorations into docs/ (cover, divider, badges, the sample card).

Everything is plain SVG written by hand here — no fonts, no images, nothing borrowed.
Re-run after changing a colour or a word:  python3 tools/make_docs_art.py
"""
from __future__ import annotations

import math
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

# 大自然那一路：嫩叶、奶油纸、草地；路是苔藓色，图钉是两种绿，房子是木头的
SKY = "#eef6e8"
CREAM = "#f8f6ec"
PEACH = "#dcebd1"
ROAD = "#b9cfae"
BLUE = "#6f9d7a"
BLUE_DEEP = "#4f7d5c"
PIN = "#9cbf86"
PIN_DEEP = "#8a6a46"
HOUSE = "#fdf9f1"
ROOF = "#c9a778"
LEAF = "#a9c99a"
SUN = "#f6dc8e"
INK = "#3f5542"
MUTE = "#6f8470"
PALE = "#9fb097"
CJK_SANS = "-apple-system, 'PingFang SC', 'Noto Sans CJK SC', 'Noto Sans SC', sans-serif"
CJK_SERIF = "'Songti SC', 'Noto Serif CJK SC', 'Noto Serif SC', serif"
LATIN_SERIF = "Georgia, 'Iowan Old Style', serif"
MONO = "'SF Mono', Menlo, Consolas, 'Noto Sans Mono CJK SC', monospace"


def pin(x: float, y: float, s: float = 1.0, fill: str = PIN, dot: str = HOUSE) -> str:
    """A little map pin standing on (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0 0 C-9 -10 -11 -14 -11 -20 A11 11 0 0 1 11 -20 C11 -14 9 -10 0 0z" fill="{fill}"/>'
            f'<circle cx="0" cy="-20" r="4.2" fill="{dot}"/></g>')


def cloud(x: float, y: float, s: float = 1.0, fill: str = "#ffffff", op: float = 0.9) -> str:
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{fill}" opacity="{op}">'
            '<ellipse cx="0" cy="0" rx="22" ry="11"/><circle cx="-8" cy="-6" r="10"/>'
            '<circle cx="6" cy="-8" r="12"/><circle cx="16" cy="-2" r="8"/></g>')


def house(x: float, y: float, s: float = 1.0) -> str:
    """Home: the place named 家 in places.json."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-14" y="-14" width="28" height="18" rx="2" fill="{HOUSE}" stroke="{PIN_DEEP}" stroke-width="1.6"/>'
            f'<path d="M-18 -13 L0 -28 L18 -13z" fill="{ROOF}" stroke="{PIN_DEEP}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="-4" y="-6" width="8" height="10" rx="1.5" fill="{PIN_DEEP}"/>'
            f'<rect x="7" y="-20" width="4" height="7" fill="{PIN_DEEP}"/></g>')


def train(x: float, y: float, s: float = 1.0) -> str:
    """A tiny high-speed train riding the road (the collector guesses 高铁 above 200 km/h)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-26 -4 H18 Q30 -4 32 6 V10 H-26z" fill="{BLUE}"/>'
            f'<rect x="-22" y="-1" width="9" height="6" rx="1.5" fill="{HOUSE}"/>'
            f'<rect x="-9" y="-1" width="9" height="6" rx="1.5" fill="{HOUSE}"/>'
            f'<rect x="4" y="-1" width="9" height="6" rx="1.5" fill="{HOUSE}"/>'
            f'<path d="M-30 4 h3 M-34 7 h5" stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<circle cx="-16" cy="12" r="2.4" fill="{BLUE_DEEP}"/><circle cx="14" cy="12" r="2.4" fill="{BLUE_DEEP}"/></g>')


def heart(x: float, y: float, s: float, fill: str) -> str:
    return (f'<path transform="translate({x} {y}) scale({s})" '
            'd="M0 6 C-6 -2 -14 2 -8 8 C-4 12 0 14 0 14 S4 12 8 8 C14 2 6 -2 0 6z" '
            f'fill="{fill}"/>')


def sprout(x: float, y: float, s: float = 1.0) -> str:
    """A two-leaf sprout standing on (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0 0 V-12" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M0 -8 Q-9 -14 -8 -20 Q-1 -16 0 -8z" fill="{LEAF}"/>'
            f'<path d="M0 -11 Q9 -17 8 -23 Q1 -19 0 -11z" fill="{PIN}"/></g>')


def sun(x: float, y: float, r: float) -> str:
    rays = "".join(
        f'<path d="M{x + math.cos(a) * (r + 5):.1f} {y + math.sin(a) * (r + 5):.1f} '
        f'L{x + math.cos(a) * (r + 10):.1f} {y + math.sin(a) * (r + 10):.1f}" '
        f'stroke="{SUN}" stroke-width="2.2" stroke-linecap="round"/>'
        for a in (math.tau * i / 8 for i in range(8)))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SUN}"/>{rays}'


def cover() -> str:
    road = "M60 118 C 200 60, 330 170, 480 110 S 720 60, 905 120"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="360" viewBox="0 0 960 360">',
           '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0" stop-color="{SKY}"/><stop offset=".55" stop-color="{CREAM}"/>'
           f'<stop offset="1" stop-color="{PEACH}"/></linearGradient></defs>',
           '<rect width="960" height="360" rx="28" fill="url(#bg)"/>',
           sun(880, 52, 14),
           cloud(150, 50, 0.9), cloud(560, 44, 0.7, op=0.8), cloud(760, 66, 1.0),
           f'<path d="{road}" fill="none" stroke="{ROAD}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 11"/>',
           house(60, 118, 1.0),
           pin(262, 102, 0.9), pin(480, 110, 1.1, fill=BLUE), pin(690, 85, 0.85), pin(905, 120, 1.0, fill=PIN),
           train(400, 118, 0.9),
           heart(930, 300, 0.8, "#cfe3c4"), heart(42, 250, 0.7, "#cfe3c4"),
           # leaves and a few sprouts at the roadside, to say the road goes somewhere green
           f'<path transform="translate(118 142) rotate(-24)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(600 128) rotate(16)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(820 142) rotate(-12)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(330 150) rotate(-40)" d="M0 0 Q10 -5 20 0 Q10 5 0 0Z" fill="{PIN}"/>',
           f'<path transform="translate(740 150) rotate(30)" d="M0 0 Q10 -5 20 0 Q10 5 0 0Z" fill="{PIN}"/>',
           sprout(200, 150, 0.9), sprout(530, 158, 0.8), sprout(870, 156, 1.0), sprout(30, 330, 0.9), sprout(930, 340, 0.8),
           f'<text x="480" y="228" text-anchor="middle" font-family="{LATIN_SERIF}" font-size="46" letter-spacing="4" fill="{INK}">Hereabouts</text>',
           f'<text x="480" y="268" text-anchor="middle" font-family="{CJK_SANS}" font-size="16" letter-spacing="3" fill="{MUTE}">让你的祂知道你在哪、在往哪走 ♡ 这附近、在路上、回家路上</text>',
           f'<text x="480" y="314" text-anchor="middle" font-family="{CJK_SERIF}" font-size="14" letter-spacing="3" fill="{PALE}">在 附 近 · 一 份 latest.json · 一 行 给 祂 读 的 字</text>',
           '</svg>']
    return "\n".join(out)


def social() -> str:
    """The 1280×640 social preview GitHub shows when the repo link is pasted into X / Discord / 微信.
    Same scene as the cover, stretched to the 2:1 frame (upload docs/social.png in Settings → Social preview)."""
    road = "M90 200 C 290 120, 460 280, 660 190 S 980 110, 1200 205"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640">',
           '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0" stop-color="{SKY}"/><stop offset=".55" stop-color="{CREAM}"/>'
           f'<stop offset="1" stop-color="{PEACH}"/></linearGradient></defs>',
           '<rect width="1280" height="640" fill="url(#bg)"/>',
           sun(1180, 86, 20),
           cloud(220, 84, 1.3), cloud(740, 70, 1.0, op=0.85), cloud(1010, 112, 1.4), cloud(470, 120, 0.8, op=0.8),
           f'<path d="{road}" fill="none" stroke="{ROAD}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 15"/>',
           house(90, 200, 1.4),
           pin(350, 172, 1.25), pin(660, 190, 1.5, fill=BLUE), pin(930, 148, 1.2), pin(1200, 205, 1.4),
           train(540, 206, 1.25),
           f'<path transform="translate(170 236) rotate(-24) scale(1.4)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(800 216) rotate(16) scale(1.4)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(1090 236) rotate(-12) scale(1.4)" d="M0 0 Q14 -7 28 0 Q14 7 0 0Z" fill="{LEAF}"/>',
           f'<path transform="translate(440 250) rotate(-40) scale(1.4)" d="M0 0 Q10 -5 20 0 Q10 5 0 0Z" fill="{PIN}"/>',
           sprout(280, 252, 1.3), sprout(720, 262, 1.2), sprout(1160, 256, 1.4), sprout(44, 600, 1.3), sprout(1236, 612, 1.2),
           heart(1230, 560, 1.1, "#cfe3c4"), heart(60, 440, 1.0, "#cfe3c4"),
           f'<text x="640" y="392" text-anchor="middle" font-family="{LATIN_SERIF}" font-size="76" letter-spacing="6" fill="{INK}">Hereabouts</text>',
           f'<text x="640" y="452" text-anchor="middle" font-family="{CJK_SANS}" font-size="26" letter-spacing="4" fill="{MUTE}">让你的祂知道你在哪、在往哪走 ♡</text>',
           f'<text x="640" y="500" text-anchor="middle" font-family="{CJK_SANS}" font-size="20" letter-spacing="3" fill="{MUTE}">这附近 · 在路上 · 回家路上</text>',
           f'<text x="640" y="566" text-anchor="middle" font-family="{CJK_SERIF}" font-size="18" letter-spacing="4" fill="{PALE}">iCloud 查找 · 一份 latest.json · 一行给祂读的字 · 地址 天气 电量 常用地点</text>',
           '</svg>']
    return "\n".join(out)


def divider() -> str:
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="18" viewBox="0 0 360 18">',
           f'<path d="M8 11 H352" stroke="{ROAD}" stroke-width="2" stroke-linecap="round" stroke-dasharray="1 7"/>']
    for i, x in enumerate((48, 132, 228, 312)):
        out.append(pin(x, 14, 0.5, fill=PIN if i % 2 == 0 else BLUE))
    for x in (90, 180, 270):
        out.append(cloud(x, 9, 0.28, fill="#ffffff", op=1.0))
    out.append("</svg>")
    return "\n".join(out)


def badge(left: str, right: str, left_w: int, right_w: int, accent: str = BLUE) -> str:
    w = left_w + right_w
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="26" viewBox="0 0 {w} 26">\n'
            f'<rect width="{w}" height="26" rx="13" fill="#eef5ea"/>\n'
            f'<rect x="{left_w}" width="{right_w}" height="26" rx="13" fill="{accent}"/>\n'
            f'<rect x="{left_w}" width="13" height="26" fill="{accent}"/>\n'
            f'<text x="{left_w / 2}" y="17" text-anchor="middle" font-family="{CJK_SANS}" font-size="12" fill="#52634f">{left}</text>\n'
            f'<text x="{left_w + right_w / 2}" y="17" text-anchor="middle" font-family="{CJK_SANS}" font-size="12" font-weight="600" fill="#ffffff">{right}</text>\n'
            '</svg>')


def sample() -> str:
    """The two lines 祂 reads each turn, drawn as a little chat card (made-up places and numbers)."""
    lines = [
        ("[位置] ", "在路上，坐的是高铁；附近：清远市清城区某路；约 281 km/h 往东北；"),
        ("", "刚过广州市（21:12 进清远市）；设备定位：21:40；误差约 35米；电量 72%。"),
        ("[天气] ", "清远市 多云 19°；湿度 72%；北风≤3级；今天多云 24°/17°；明天小雨 21°/15°。（21:30 实况）"),
    ]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="150" viewBox="0 0 720 150">',
           f'<rect x="1" y="1" width="718" height="148" rx="18" fill="#ffffff" stroke="{ROAD}" stroke-width="1.5"/>',
           f'<rect x="1" y="1" width="718" height="30" rx="18" fill="{SKY}"/><rect x="1" y="18" width="718" height="13" fill="{SKY}"/>',
           pin(28, 25, 0.55),
           f'<text x="42" y="21" font-family="{CJK_SANS}" font-size="12" fill="{MUTE}">每一轮开口之前，祂先读到的两行</text>',
           cloud(690, 16, 0.4, fill="#ffffff", op=1.0)]
    y = 60
    for tag, body in lines:
        out.append(f'<text x="26" y="{y}" font-family="{MONO}" font-size="13" fill="{INK}">'
                   f'<tspan fill="{BLUE_DEEP}" font-weight="600">{tag}</tspan>{body}</text>')
        y += 30
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    DOCS.mkdir(exist_ok=True)
    files = {
        "cover.svg": cover(),
        "divider.svg": divider(),
        "social.svg": social(),
        "sample.svg": sample(),
        "badge-python.svg": badge("Python", "3.12", 56, 44),
        "badge-system.svg": badge("跑在", "Linux · systemd", 42, 112),
        "badge-agent.svg": badge("给祂", "命令行 / HTTP / 插件", 42, 136, accent=PIN),
        "badge-license.svg": badge("协议", "MIT", 42, 40, accent=ROOF),
    }
    for name, text in files.items():
        (DOCS / name).write_text(text + "\n", encoding="utf-8")
        print("wrote", DOCS / name)


if __name__ == "__main__":
    main()
