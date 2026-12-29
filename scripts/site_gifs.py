#!/usr/bin/env python3
"""產生網頁用的 GIF 動畫（site/gif/）。只有要改動畫時才需要執行，發佈流程不會用到。

需要 Pillow：py -m pip install pillow
執行：py scripts/site_gifs.py

每個動畫另外輸出一張同名的 PNG 靜態圖，給「暫停動畫」和系統設定為減少動態效果的使用者。
"""
from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "site" / "gif"
W, H, K = 480, 320, 3  # 輸出尺寸，以及繪製時的放大倍率（縮小後邊緣才會平滑）
NIGHT, PANEL, LINE = "#211a45", "#30275f", "#463b80"
PINK, SKY, STAR, WHITE, INK, GREEN = "#ffb8d2", "#9fd4ff", "#ffd43b", "#ffffff", "#1d1738", "#3fbf7f"


class Pen:
    """以 480×320 的座標繪圖，實際畫在放大的畫布上。"""

    def __init__(self, bg: str = NIGHT):
        self.im = Image.new("RGB", (W * K, H * K), bg)
        self.d = ImageDraw.Draw(self.im)

    def rect(self, x, y, w, h, fill, r=0, outline=None, width=0):
        if w > 0 and h > 0:
            self.d.rounded_rectangle([x * K, y * K, (x + w) * K, (y + h) * K], min(r, w / 2, h / 2) * K, fill,
                                     outline, int(width * K))

    def circle(self, x, y, r, fill=None, outline=None, width=0):
        if r > 0:
            self.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill, outline, int(width * K))

    def line(self, pts, fill, width=2):
        if len(pts) > 1:
            self.d.line([(x * K, y * K) for x, y in pts], fill, int(width * K), joint="curve")
            for x, y in (pts[0], pts[-1]):
                self.circle(x, y, width / 2, fill)

    def poly(self, pts, fill):
        self.d.polygon([(x * K, y * K) for x, y in pts], fill)

    def arc(self, x, y, r, a, b, fill, width=2):
        self.d.arc([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], a, b, fill, int(width * K))

    def star(self, x, y, r, fill=STAR):
        self.poly([(x + math.cos(i * math.pi / 4) * (r if i % 2 == 0 else r * .36),
                    y + math.sin(i * math.pi / 4) * (r if i % 2 == 0 else r * .36)) for i in range(8)], fill)

    def cursor(self, x, y, down=False):
        s = .88 if down else 1
        pts = [(0, 0), (0, 25), (6, 19), (11, 30), (16, 28), (11, 17), (19, 17)]
        shape = [(x + a * s, y + b * s) for a, b in pts]
        self.line([*shape, shape[0]], WHITE, 6)
        for px, py in shape:
            self.circle(px, py, 3, WHITE)
        self.poly(shape, INK)

    def done(self) -> Image.Image:
        return self.im.resize((W, H), Image.LANCZOS)


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def part(t: float, a: float, b: float) -> float:
    """整段動畫的 a～b 之間，回傳 0～1 的進度。"""
    return ease((t - a) / (b - a))


def mix(a, b, t):
    return a + (b - a) * t


def blend(c1: str, c2: str, t: float) -> str:
    p = [int(mix(int(c1[i:i + 2], 16), int(c2[i:i + 2], 16), t)) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(p)


# ---------------------------------------------------------------- 各個動畫（t：0～1）

def record(t: float) -> Pen:
    """歌手的聲音被錄下來，切成一段一段放進聲庫。"""
    p = Pen()
    for i in range(3):
        q = (t * 2 + i / 3) % 1
        p.arc(92, 128, 46 + q * 46, -50, 50, blend(SKY, NIGHT, q), 4)
    p.rect(66, 74, 52, 92, PINK, 26)
    p.rect(66, 74, 20, 92, "#ffd0e1", 10)
    for y in (100, 116, 132):
        p.line([(78, y), (106, y)], "#d97fa5", 3)
    p.arc(92, 138, 42, 0, 180, WHITE, 6)
    p.line([(92, 180), (92, 226)], WHITE, 6)
    p.line([(64, 228), (120, 228)], WHITE, 7)
    rnd = random.Random(4)
    amp = [rnd.uniform(.25, 1) for _ in range(12)]
    for i in range(8):                                   # 由麥克風飄向聲庫的片段
        q = (t + i / 8) % 1
        x, y = mix(172, 372, q), 128 + math.sin(q * math.pi) * -34 + ease((q - .72) / .28) * 78
        size = 1 - ease((q - .84) / .16) * .7
        for j in range(5):
            h = 34 * amp[(i + j) % 12] * size * (.75 + .25 * math.sin((t * 6 + j / 3) * math.tau))
            p.rect(x + j * 6 * size, y - h / 2, 3.6 * size, h, SKY if i % 2 else PINK, 2)
    p.rect(326, 206, 118, 74, PANEL, 12, LINE, 3)        # 聲庫
    p.rect(316, 194, 138, 20, STAR, 8)
    for j in range(9):
        h = 12 + 20 * abs(math.sin((t * 2 + j / 9) * math.pi))
        p.rect(342 + j * 10, 248 - h / 2, 5, h, PINK, 2)
    return p


NOTES = [(0, 5, 2), (2, 3, 2), (4, 1, 3), (7, 2, 1), (8, 0, 3), (11, 3, 2)]  # 位置、列、長度


def roll(p: Pen, x0=36, y0=52, cols=13, rows=7, cw=31.4, rh=31):
    p.rect(x0 - 10, y0 - 10, cols * cw + 20, rows * rh + 20, PANEL, 14)
    for r in range(rows + 1):
        p.line([(x0, y0 + r * rh), (x0 + cols * cw, y0 + r * rh)], LINE, 1)
    for c in range(0, cols + 1, 2):
        p.line([(x0 + c * cw, y0), (x0 + c * cw, y0 + rows * rh)], LINE, 1)
    return x0, y0, cw, rh


def arrange(t: float) -> Pen:
    """作曲者排好音符，畫出音高，聲庫照著唱。"""
    p = Pen()
    x0, y0, cw, rh = roll(p)
    head = x0 + part(t, .5, .94) * 13 * cw if t > .5 else -1
    centers = []
    for i, (c, r, n) in enumerate(NOTES):
        q = part(t, i * .055, i * .055 + .09)
        x, y, w = x0 + c * cw + 2, y0 + r * rh + 4, n * cw - 4
        lit = head > x
        if q > 0:
            p.rect(x, y + (1 - q) * 12, w * q, rh - 8, STAR if lit and head < x + w else PINK, 7)
        centers += [(x + 2, y + rh / 2 - 4), (x + w - 4, y + rh / 2 - 4)]
    curve = []
    for (xa, ya), (xb, yb) in zip(centers, centers[1:]):
        curve += [(mix(xa, xb, k / 12), mix(ya, yb, ease(k / 12)) + math.sin(k / 12 * math.tau * 2) * 1.6)
                  for k in range(12)]
    p.line(curve[:int(len(curve) * part(t, .36, .54))], WHITE, 3)
    if head > 0 and t < .95:
        p.line([(head, y0 - 6), (head, y0 + 7 * rh + 6)], SKY, 3)
        p.poly([(head - 8, y0 - 14), (head + 8, y0 - 14), (head, y0 - 2)], SKY)
    return p


def diffuse(t: float) -> Pen:
    """雜訊逐步變成歌聲的頻譜。"""
    p = Pen()
    rnd = random.Random(int(t * 30) if t < .62 else 99)
    clean = part(t, .08, .62) * (1 - part(t, .93, 1))
    cols, rows, cw, ch = 48, 22, 9, 11.6
    p.rect(16, 22, 448, 276, PANEL, 14)
    ramp = [PANEL, "#54408f", "#a565ae", PINK, "#ffe3a3"]
    for c in range(cols):
        base = 3.1 + 1.1 * math.sin(c / 7.5) + (.18 * math.sin(c * 1.6) if c % 24 > 10 else 0)
        gate = 0 if c % 16 in (0, 15) else min(1, min(c % 16, 15 - c % 16) / 2.5)
        for r in range(rows):
            f = rows - r
            tone = max(math.exp(-((f - base * h) ** 2) * 1.5) * (1.05 - h * .13) for h in range(1, 7))
            v = mix(rnd.random() * .95, tone * gate, clean)
            k = max(0, min(3.999, v * 4))
            p.rect(24 + c * cw, 32 + r * ch, cw - 1.4, ch - 1.4, ramp[round(k)], 1.5)
    return p


def terms(t: float) -> Pen:
    """看完規約，打勾同意。"""
    p = Pen()
    p.rect(132, 26, 216, 268, "#120d2b", 14)
    p.rect(126, 20, 216, 268, WHITE, 14)
    shift = part(t, .05, .55) * 150
    rnd = random.Random(8)
    for i in range(18):
        y = 44 + i * 20 - shift
        if 34 < y < 214:
            head = i % 6 == 0
            p.rect(146, y, 92 if head else rnd.uniform(120, 176), 9 if head else 6, "#c23a78" if head else "#cfc8e6", 3)
        else:
            rnd.random()
    p.rect(336, 40 + part(t, .05, .55) * 110, 5, 56, "#a79bd0", 2)
    q = part(t, .62, .72)
    p.rect(146, 236, 34, 34, blend(WHITE, GREEN, q), 8, blend("#a79bd0", GREEN, q), 3)
    p.rect(194, 248, 112, 9, INK, 4)
    tick = [(154, 253), (161, 261), (173, 245)]
    if q > .3:
        k = part(t, .66, .76)
        pts = tick[:2] if k < .5 else [*tick[:2], (mix(161, 173, k * 2 - 1), mix(261, 245, k * 2 - 1))]
        p.line(pts, WHITE, 5)
    m = part(t, .5, .62)
    p.cursor(mix(392, 166, m), mix(196, 252, m), .62 < t < .68)
    return p


def release(t: float) -> Pen:
    """到 Release 頁面按下載。"""
    p = Pen()
    p.rect(46, 30, 388, 260, "#120d2b", 14)
    p.rect(40, 24, 388, 260, WHITE, 14)
    p.rect(40, 24, 388, 34, "#e6e0f5", 14)
    p.rect(40, 44, 388, 14, "#e6e0f5")
    for i, c in enumerate(("#ff8fa8", STAR, "#7ed6a5")):
        p.circle(60 + i * 18, 41, 5, c)
    p.rect(124, 34, 220, 14, WHITE, 7)
    p.rect(64, 76, 170, 14, INK, 5)
    press = .42 < t < .5
    q = part(t, .3, .4)
    p.rect(64, 104 + (2 if press else 0), 176, 34, blend("#2ea44f", "#46cf6c", q), 8)
    p.poly([(82, 114), (98, 114), (90, 126)], WHITE)
    p.rect(112, 117, 104, 8, WHITE, 4)
    p.rect(64, 154, 5, 62, "#8250df", 2)
    for i, w in enumerate((250, 290, 214)):
        p.rect(80, 158 + i * 21, w, 7, "#cfc8e6", 3)
    for i, w in enumerate((320, 270)):
        p.rect(64, 236 + i * 19, w, 6, "#e6e0f5", 3)
    m = part(t, .08, .34)
    p.cursor(mix(388, 172, m), mix(250, 120, m), press)
    d = part(t, .52, .78)
    if d > 0:
        x, y = 334, mix(90, 178, d) - abs(math.sin(d * math.pi * 2)) * 14 * (1 - d)
        zipfile_icon(p, x, y, .95)
    return p


def zipfile_icon(p: Pen, x, y, s=1.0):
    p.rect(x + 4 * s, y + 5 * s, 66 * s, 82 * s, "#120d2b", 9 * s)
    p.rect(x, y, 66 * s, 82 * s, STAR, 9 * s)
    for i in range(6):
        p.rect(x + (27 if i % 2 else 33) * s, y + (6 + i * 7) * s, 6 * s, 5 * s, INK, 1)
    p.rect(x + 24 * s, y + 50 * s, 18 * s, 20 * s, INK, 4 * s)
    p.rect(x + 30 * s, y + 55 * s, 6 * s, 9 * s, STAR, 2 * s)


def install(t: float) -> Pen:
    """把 zip 拖進 OpenUtau，歌手就裝好了。"""
    p = Pen()
    over = part(t, .26, .36) * (1 - part(t, .42, .5))
    p.rect(182, 34, 270, 246, PANEL, 14, blend(LINE, SKY, over), 4)
    p.rect(182, 34, 270, 32, LINE, 14)
    p.rect(182, 54, 270, 12, LINE)
    for i in range(3):
        p.circle(202 + i * 16, 50, 5, (PINK, STAR, SKY)[i])
    for r in range(5):
        p.line([(200, 170 + r * 22), (434, 170 + r * 22)], LINE, 1)
    load, ok = part(t, .46, .66), part(t, .68, .76)
    if ok < 1:
        p.rect(222, 108, 190, 14, NIGHT, 7)
        p.rect(222, 108, 190 * load, 14, SKY, 7)
    if ok > 0:
        p.circle(226, 114, 26 * ok, PINK)
        p.line([(222, 122), (222, 102), (236, 98), (236, 118)], INK, 3)
        p.circle(218, 122, 5, INK)
        p.circle(232, 118, 5, INK)
        p.rect(264, 100, 110 * ok, 10, WHITE, 5)
        p.rect(264, 120, 74 * ok, 8, "#a79bd0", 4)
        for i, (x, y, w) in enumerate(((204, 218, 44), (252, 196, 34), (290, 174, 62), (356, 196, 40), (400, 240, 32))):
            q = part(t, .74 + i * .03, .79 + i * .03)
            p.rect(x, y, w * q, 16, PINK, 5)
        p.star(414, 104, 13 * ok * (1 + .2 * math.sin(t * 40)))
    m = part(t, .06, .4)
    if t < .47:
        s = 1 - part(t, .4, .47) * .9
        x, y = mix(48, 282, m), mix(168, 108, m) - math.sin(m * math.pi) * 34
        zipfile_icon(p, x, y, s)
        p.cursor(x + 48 * s, y + 58 * s, True)
    return p


def credit(t: float) -> Pen:
    """在作品裡標示來源。"""
    p = Pen()
    p.rect(50, 26, 392, 226, "#120d2b", 16)
    p.rect(44, 20, 392, 226, PANEL, 16)
    p.poly([(44, 200), (150, 120), (230, 186), (318, 96), (436, 190), (436, 232), (44, 232)], LINE)
    p.circle(362, 74, 24, STAR)
    p.circle(372, 66, 22, PANEL)
    for i, (x, y) in enumerate(((92, 62), (150, 88), (214, 50), (276, 78), (410, 118))):
        p.star(x, y, 5 + 2.5 * math.sin((t * 2 + i / 5) * math.tau), WHITE)
    for j in range(26):
        h = 6 + 26 * abs(math.sin((t * 3 + j / 6.5) * math.pi) * math.sin(j * 1.7 + 1))
        p.rect(66 + j * 13.6, 148 - h / 2, 6, h, PINK, 3)
    q = part(t, .1, .55)
    p.rect(62, 188, 356, 42, WHITE, 10)
    p.rect(74, 200, 18, 18, "#c23a78", 5)
    widths, x, left = (52, 34, 74, 28, 60), 104, 288 * q
    for i, w in enumerate(widths):
        p.rect(x, 205, max(0, min(w, left)), 9, INK if i % 2 == 0 else "#8f83bd", 4)
        x, left = x + w + 10, left - w - 10
    if q < 1 or int(t * 12) % 2:
        p.rect(104 + 288 * q, 198, 3, 23, "#c23a78", 1)
    p.rect(44, 268, 392, 8, LINE, 4)
    p.rect(44, 268, 392 * t, 8, PINK, 4)
    p.circle(44 + 392 * t, 272, 9, WHITE)
    return p


SCENES = {  # 名稱：（繪圖函式、張數、每張毫秒、靜態圖取用的時間點）
    "record": (record, 40, 60, .4), "arrange": (arrange, 60, 60, .72), "diffuse": (diffuse, 44, 70, .8),
    "terms": (terms, 48, 60, .85), "release": (release, 50, 60, .85), "install": (install, 60, 60, .92),
    "credit": (credit, 50, 60, .8),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (draw, count, ms, still) in SCENES.items():
        frames = [draw(i / count).done() for i in range(count)]
        poster = draw(still).done()
        poster.quantize(96, dither=Image.Dither.NONE).save(OUT / f"{name}.png", optimize=True)
        sheet = Image.new("RGB", (W, H * 6))              # 色盤取自整段動畫，避免中途才出現的顏色跑掉
        for i in range(6):
            sheet.paste(frames[i * count // 6], (0, i * H))
        palette = sheet.quantize(96, dither=Image.Dither.NONE)
        small = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
        small[0].save(OUT / f"{name}.gif", save_all=True, append_images=small[1:], duration=ms, loop=0,
                      optimize=False, disposal=1)
        print(f"{name}.gif  {(OUT / f'{name}.gif').stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
