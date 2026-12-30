#!/usr/bin/env python3
"""產生網頁用的 GIF 動畫（site/gif/）。只有要改動畫時才需要執行，發佈流程不會用到。

需要 Pillow：py -m pip install pillow
執行：py scripts/site_gifs.py            全部重畫
      py scripts/site_gifs.py train      只重畫指定的動畫

每個動畫另外輸出一張同名的 PNG 靜態圖，給「暫停動畫」和系統設定為減少動態效果的使用者。
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "site" / "gif"
W, H, K = 480, 320, 3  # 輸出尺寸，以及繪製時的放大倍率（縮小後邊緣才會平滑）
NIGHT, PANEL, LINE = "#211a45", "#30275f", "#463b80"
FONT = "YuGothB.ttc"  # 歌詞用的字型：Windows 內建的游ゴシック粗體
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

    def text(self, x, y, s, size, fill, edge):
        """置中的文字，外圍描上 edge 色，壓在線條上也看得清楚。"""
        self.d.text((x * K, y * K), s, fill, ImageFont.truetype(FONT, int(size * K)), "mm",
                    stroke_width=int(3 * K), stroke_fill=edge)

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

def mic(p: Pen, x: float, y: float) -> None:
    """錄音室的電容式麥克風。x 是中心，y 是頂端。"""
    w, h, grille = 60, 104, 58                           # 寬、高、上半部網罩的高度
    body = Pen(PINK)                                     # 先畫在另一張圖上，再裁成膠囊形，邊緣才會整齊
    body.rect(x - w / 2, y, w, grille, "#ffe3ed")
    for k in range(-8, 9):
        body.line([(x + k * 11 - 40, y - 10), (x + k * 11 + 40, y + 70)], "#e39ab9", 2)
        body.line([(x + k * 11 + 40, y - 10), (x + k * 11 - 40, y + 70)], "#e39ab9", 2)
    body.rect(x - w / 2, y + grille, w, h, PINK)
    body.rect(x + w / 2 - 13, y + grille, 13, h, "#f29cbf")
    body.rect(x - w / 2, y + grille - 4, w, 8, WHITE)
    body.circle(x, y + grille + 20, 5, STAR)
    mask = Image.new("L", p.im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([(x - w / 2) * K, y * K, (x + w / 2) * K, (y + h) * K], w / 2 * K, 255)
    p.im.paste(body.im, (0, 0), mask)
    r, cy, s = 46, y + 70, 6                             # U 形支架：半徑、圓心高度、粗細
    p.arc(x, cy, r, 0, 180, WHITE, s)
    for side in (-1, 1):
        p.line([(x + side * (r - s / 2), cy - 14), (x + side * (r - s / 2), cy)], WHITE, s)
    p.line([(x, cy + r - s / 2), (x, y + 166)], WHITE, s)
    p.rect(x - 34, y + 163, 68, 9, WHITE, 4.5)


def record(t: float) -> Pen:
    """歌手的聲音被錄下來，切成一段一段放進聲庫。"""
    p = Pen()
    for i in range(3):                                   # 歌聲從左邊傳向麥克風
        q = (t * 2 + i / 3) % 1
        p.arc(mix(-26, 14, q), 112, 50, -34, 34, blend(NIGHT, SKY, math.sin(q * math.pi)), 5)
    mic(p, 128, 60)
    rnd = random.Random(4)
    amp = [rnd.uniform(.25, 1) for _ in range(12)]
    for i in range(8):                                   # 由麥克風飄向聲庫的片段
        q = (t + i / 8) % 1
        x, y = mix(188, 372, q), 128 + math.sin(q * math.pi) * -34 + ease((q - .72) / .28) * 78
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


def train(t: float) -> Pen:
    """聲音片段送進神經網路；學到的唱法（粉紅）從歪斜慢慢貼合歌手的原聲（藍）。"""
    p = Pen()
    learned = part(t, .06, .7) * (1 - part(t, .93, 1))   # 最後退回起點，循環時才不會跳動
    level = round(learned * 10) / 10                     # 顏色分段變化，檔案才不會太大
    layers = [[(x, 160 + (i - (n - 1) / 2) * gap) for i in range(n)]
              for x, n, gap in ((176, 3, 62), (232, 4, 56), (288, 3, 62))]
    rnd = random.Random(11)
    for a, b in zip(layers, layers[1:]):                 # 連線：學得越多，重要的連線越亮
        for start in a:
            for end in b:
                weight = max(0, rnd.uniform(-.7, 1)) * level
                p.line([start, end], blend(LINE, SKY, weight), 1.5 + 2.5 * weight)
    for k in range(9):                                   # 沿著連線前進的訊號
        q, path = (t * 4 + k / 9) % 1 * 2, [rnd.choice(layer) for layer in layers]
        a, b = path[int(q)], path[int(q) + 1]
        p.circle(mix(a[0], b[0], q % 1), mix(a[1], b[1], q % 1), 4.5 * math.sin(q % 1 * math.pi) ** .5, STAR)
    for x, y in sum(layers, []):
        p.circle(x, y, 11, blend("#8f7fd0", PINK, level))
    amp = [rnd.uniform(.3, 1) for _ in range(12)]
    for i in range(3):                                   # 第一步收好的聲音片段，依序送進網路
        for k in range(2):
            q = (t * 2 + i / 3 + k / 2) % 1
            x, size = mix(22, 134, q), math.sin(q * math.pi) ** .5
            for j in range(5):
                h = 32 * amp[(i * 4 + j + k * 5) % 12] * size
                p.rect(x + j * 6, 98 + i * 62 - h / 2, 3.6, h, SKY if (i + k) % 2 else PINK, 2)
    x0, y0, w, h = 326, 86, 132, 148
    p.rect(x0, y0, w, h, PANEL, 14, blend(LINE, STAR, part(learned, .9, 1)), 3)
    goal, guess = [], []
    for k in range(49):
        u = k / 48
        y = y0 + h / 2 - 34 * math.sin(u * 5.2 - .7) - 9 * math.sin(u * 11)
        off = 30 * math.sin(u * 8 + 2 + t * math.tau) + 16 * math.sin(u * 19 - t * math.tau * 2)
        goal.append((x0 + 16 + u * (w - 32), y))
        guess.append((x0 + 16 + u * (w - 32), y + off * (1 - learned)))
    p.line(goal, SKY, 9)
    p.line(guess, "#c23a78", 4)
    p.star(x0 + w - 6, y0 + 4, 17 * part(learned, .92, 1))
    return p


NOTES = [(0, 4, 2, "う"), (2, 3, 2, "た"), (4, 1, 3, "を"), (7, 2, 2, "き"), (9, 0, 2, "か"), (11, 2, 2, "せ"),
         (13, 3, 3, "て")]  # 位置、列、長度、歌詞


def arrange(t: float) -> Pen:
    """排好音符、打上歌詞、畫出唱法線，產生每個音對應的波形，最後從頭播放。"""
    p = Pen()
    x0, y0, cw, rh, cols, rows, wave = 36, 24, 25.5, 34, 16, 5, 260
    right, bottom = x0 + cols * cw, y0 + rows * rh
    p.rect(x0 - 10, y0 - 10, cols * cw + 20, rows * rh + 20, PANEL, 14)
    p.rect(x0 - 10, wave - 44, cols * cw + 20, 88, PANEL, 14)
    for r in range(rows + 1):
        p.line([(x0, y0 + r * rh), (right, y0 + r * rh)], LINE, 1)
    for c in range(0, cols + 1, 2):
        p.line([(x0 + c * cw, y0), (x0 + c * cw, bottom)], LINE, 1)
    p.line([(x0, wave), (right, wave)], LINE, 2)
    head = mix(x0, right, (t - .66) / .3) if .66 < t < .96 else -1
    boxes = [(x0 + c * cw + 1.5, y0 + r * rh + 3, n * cw - 3, word) for c, r, n, word in NOTES]
    color = [STAR if x <= head < x + w + 3 else PINK for x, _, w, _ in boxes]
    centers = []
    for i, (x, y, w, _) in enumerate(boxes):             # 音符
        q = part(t, .01 + i * .025, .05 + i * .025)
        p.rect(x, y + (1 - q) * 10, w * q, rh - 6, color[i], 8)
        centers += [(x + 5, y + rh / 2 - 3), (x + w - 6, y + rh / 2 - 3)]
    curve = []
    for (xa, ya), (xb, yb) in zip(centers, centers[1:]):  # 唱法線
        curve += [(mix(xa, xb, k / 12), mix(ya, yb, ease(k / 12)) + math.sin(k / 12 * math.tau * 2) * 1.8)
                  for k in range(12)]
    p.line(curve[:int(len(curve) * part(t, .35, .49))], WHITE, 3)
    for i, (x, y, w, word) in enumerate(boxes):          # 歌詞：一個字一個字打上去
        begin = .21 + i * .019
        if t > begin:
            p.text(x + 16, y + rh / 2 - 3, word, 21 * (1 + .3 * (1 - part(t, begin, begin + .03))), INK, color[i])
        if begin - .019 < t <= begin:
            p.rect(x + 8, y + 5, 2.5, rh - 16, INK)
    rnd = random.Random(6)
    for i, (x, _, w, _) in enumerate(boxes):             # 每個音符下方對應一段波形
        grow, count = part(t, .5 + i * .017, .55 + i * .017), int(w // 6)
        for j in range(count):
            bx, u = x + 2 + j * (w - 4) / count, (j + .5) / count
            h = 68 * math.sin(u * math.pi) ** .55 * rnd.uniform(.5, 1) * grow
            if color[i] == STAR:                         # 正在播放的那一段會跟著跳動
                h *= .82 + .18 * math.sin(t * 190 + j * 1.7)
            p.rect(bx, wave - h / 2, 3.6, h, STAR if head > bx or t >= .96 else SKY, 2)
    if head > 0:
        p.line([(head, y0 - 4), (head, wave + 40)], WHITE, 3)
        p.poly([(head - 8, y0 - 14), (head + 8, y0 - 14), (head, y0 - 1)], WHITE)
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


SCENES = {  # 名稱：（繪圖函式、張數、每張毫秒、靜態圖取用的時間點）
    "record": (record, 40, 60, .4), "train": (train, 50, 80, .82), "arrange": (arrange, 100, 70, .8),
    "terms": (terms, 48, 60, .85), "release": (release, 50, 60, .85), "install": (install, 60, 60, .92),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or SCENES:
        draw, count, ms, still = SCENES[name]
        frames = [draw(i / count).done() for i in range(count)]
        poster = draw(still).done()
        poster.quantize(48, dither=Image.Dither.NONE).save(OUT / f"{name}.png", optimize=True)
        sheet = Image.new("RGB", (W, H * 6))              # 色盤取自整段動畫，避免中途才出現的顏色跑掉
        for i in range(6):
            sheet.paste(frames[i * count // 6], (0, i * H))
        palette = sheet.quantize(48, dither=Image.Dither.NONE)
        small = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
        small[0].save(OUT / f"{name}.gif", save_all=True, append_images=small[1:], duration=ms, loop=0,
                      optimize=False, disposal=1)
        print(f"{name}.gif  {(OUT / f'{name}.gif').stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
