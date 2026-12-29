"""由統計 CSV 產生聲庫的分佈圖（SVG）：音域、音素、日文五十音覆蓋、中文音節覆蓋。

只用 Python 內建模組，不需要安裝套件。圖的樣式與算法改寫自 diffsinger-autopipe 的
kit/tools/dataset_stats.py（MIT，Hikari-Tsai）。

1. 由 CSV 產生圖片（發佈時 svsrel.py 也會自動執行）：

     py scripts/dataset_charts.py charts voicebanks/<藝人>/<聲庫>/experiments/<版本>

   讀取該資料夾 data/ 裡的 CSV，把圖寫到該資料夾；沒有對應 CSV 的圖會略過。

     圖                       CSV（由左到右，先找到的優先）                     必要欄位
     pitch_range.svg          pitch_hist.csv、pitch_distribution.csv            note, midi, seconds（或 total_seconds）
     phoneme_counts.svg       phoneme_stats.csv、phoneme_distribution.csv       phoneme, count（或 total_count）；median_ms 可省略
     kana_coverage.svg        kana_stats.csv（日文）                            romaji, count
     syllable_coverage.svg    syllable_stats.csv（中文）                        initial, final, count

2. 由訓練用的 transcriptions.csv 產生統計 CSV：

     py scripts/dataset_charts.py stats <transcriptions.csv> --lang ja --out <版本資料夾>/data

   產生 segments.csv、pitch_distribution.csv、phoneme_distribution.csv，以及
   kana_stats.csv（ja）或 syllable_stats.csv（zh）。不修改 transcriptions.csv。
"""
from __future__ import annotations

import argparse
import csv
import html
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

NOTES = "C C# D D# E F F# G G# A A# B".split()
SILENCE = ("SP", "AP", "cl")
FEW_PHONEME, FEW_KANA, FEW_SYLLABLE = 50, 20, 10  # 少於這個次數就標成藍色
CHART_FILES = {"pitch_range.svg": "音域分佈", "phoneme_counts.svg": "音素分佈",
               "kana_coverage.svg": "五十音覆蓋", "syllable_coverage.svg": "中文音節覆蓋"}


# ---------------------------------------------------------------- 日文五十音表

def _kana_table() -> list[tuple[str, str, str, int, int]]:
    """(分組, 假名, 羅馬字, 列, 欄)"""
    out = []
    plain = [("あいうえお", "a i u e o"), ("かきくけこ", "ka ki ku ke ko"), ("さしすせそ", "sa shi su se so"),
             ("たちつてと", "ta chi tsu te to"), ("なにぬねの", "na ni nu ne no"), ("はひふへほ", "ha hi fu he ho"),
             ("まみむめも", "ma mi mu me mo"), ("や ゆ よ", "ya - yu - yo"), ("らりるれろ", "ra ri ru re ro"),
             ("わ", "wa"), ("ん", "n")]
    voiced = [("がぎぐげご", "ga gi gu ge go"), ("ざじずぜぞ", "za ji zu ze zo"), ("だ  でど", "da - - de do"),
              ("ばびぶべぼ", "ba bi bu be bo"), ("ぱぴぷぺぽ", "pa pi pu pe po")]
    for group, rows in (("清音", plain), ("濁音、半濁音", voiced)):
        for r, (kana, romaji) in enumerate(rows):
            out += [(group, k, x, r, c) for c, (k, x) in enumerate(zip(kana, romaji.split())) if k != " "]
    for r, (k, x) in enumerate(zip("きしちにひみりぎじびぴ", "ky sh ch ny hy my ry gy j by py".split())):
        out += [("拗音", k + y, x + v, r, c) for c, (y, v) in enumerate(zip("ゃゅょ", "auo"))]
    return out


KANA = _kana_table()
# 同音的其他寫法
SAME = {"N": "n", "nn": "n", "si": "shi", "hu": "fu", "zi": "ji", "dzu": "zu",
        **{f"{a}y{v}": b + v for a, b in (("j", "j"), ("z", "j"), ("s", "sh")) for v in "auo"}}


# ---------------------------------------------------------------- 中文音節表（聲母 × 韻母）

INITIALS = [("", "∅"), ("b", "ㄅ"), ("p", "ㄆ"), ("m", "ㄇ"), ("f", "ㄈ"), ("d", "ㄉ"), ("t", "ㄊ"), ("n", "ㄋ"),
            ("l", "ㄌ"), ("g", "ㄍ"), ("k", "ㄎ"), ("h", "ㄏ"), ("j", "ㄐ"), ("q", "ㄑ"), ("x", "ㄒ"), ("zh", "ㄓ"),
            ("ch", "ㄔ"), ("sh", "ㄕ"), ("r", "ㄖ"), ("z", "ㄗ"), ("c", "ㄘ"), ("s", "ㄙ")]
# (分組, 韻母代號, 注音, 拼音, 可搭配的聲母；"-" 代表零聲母)。只列標準國語的常用音節。
FINALS = [
    ("開口呼", "-i", "帀", "-i", "zh ch sh r z c s"),
    ("開口呼", "a", "ㄚ", "a", "- b p m f d t n l g k h zh ch sh z c s"),
    ("開口呼", "o", "ㄛ", "o", "- b p m f"),
    ("開口呼", "e", "ㄜ", "e", "- m d t n l g k h zh ch sh r z c s"),
    ("開口呼", "ai", "ㄞ", "ai", "- b p m d t n l g k h zh ch sh z c s"),
    ("開口呼", "ei", "ㄟ", "ei", "- b p m f d n l g h sh z"),
    ("開口呼", "ao", "ㄠ", "ao", "- b p m d t n l g k h zh ch sh r z c s"),
    ("開口呼", "ou", "ㄡ", "ou", "- p m f d t l g k h zh ch sh r z c s"),
    ("開口呼", "an", "ㄢ", "an", "- b p m f d t n l g k h zh ch sh r z c s"),
    ("開口呼", "en", "ㄣ", "en", "- b p m f n g k h zh ch sh r z c s"),
    ("開口呼", "ang", "ㄤ", "ang", "- b p m f d t n l g k h zh ch sh r z c s"),
    ("開口呼", "eng", "ㄥ", "eng", "b p m f d t n l g k h zh ch sh r z c s"),
    ("開口呼", "er", "ㄦ", "er", "-"),
    ("齊齒呼", "i", "ㄧ", "i", "- b p m d t n l j q x"),
    ("齊齒呼", "ia", "ㄧㄚ", "ia", "- l j q x"),
    ("齊齒呼", "ie", "ㄧㄝ", "ie", "- b p m d t n l j q x"),
    ("齊齒呼", "iao", "ㄧㄠ", "iao", "- b p m d t n l j q x"),
    ("齊齒呼", "iu", "ㄧㄡ", "iu", "- m d n l j q x"),
    ("齊齒呼", "ian", "ㄧㄢ", "ian", "- b p m d t n l j q x"),
    ("齊齒呼", "in", "ㄧㄣ", "in", "- b p m n l j q x"),
    ("齊齒呼", "iang", "ㄧㄤ", "iang", "- n l j q x"),
    ("齊齒呼", "ing", "ㄧㄥ", "ing", "- b p m d t n l j q x"),
    ("合口呼", "u", "ㄨ", "u", "- b p m f d t n l g k h zh ch sh r z c s"),
    ("合口呼", "ua", "ㄨㄚ", "ua", "- g k h zh sh"),
    ("合口呼", "uo", "ㄨㄛ", "uo", "- d t n l g k h zh ch sh r z c s"),
    ("合口呼", "uai", "ㄨㄞ", "uai", "- g k h zh ch sh"),
    ("合口呼", "ui", "ㄨㄟ", "ui", "- d t g k h zh ch sh r z c s"),
    ("合口呼", "uan", "ㄨㄢ", "uan", "- d t n l g k h zh ch sh r z c s"),
    ("合口呼", "un", "ㄨㄣ", "un", "- d t l g k h zh ch sh r z c s"),
    ("合口呼", "uang", "ㄨㄤ", "uang", "- g k h zh ch sh"),
    ("合口呼", "ong", "ㄨㄥ", "ong", "- d t n l g k h zh ch r z c s"),
    ("撮口呼", "v", "ㄩ", "ü", "- n l j q x"),
    ("撮口呼", "ve", "ㄩㄝ", "üe", "- n l j q x"),
    ("撮口呼", "van", "ㄩㄢ", "üan", "- j q x"),
    ("撮口呼", "vn", "ㄩㄣ", "ün", "- j q x"),
    ("撮口呼", "iong", "ㄩㄥ", "iong", "- j q x"),
]
# 零聲母的拼音寫法
ZERO = {"i": "yi", "ia": "ya", "ie": "ye", "iao": "yao", "iu": "you", "ian": "yan", "in": "yin", "iang": "yang",
        "ing": "ying", "u": "wu", "ua": "wa", "uo": "wo", "uai": "wai", "ui": "wei", "uan": "wan", "un": "wen",
        "uang": "wang", "ong": "weng", "v": "yu", "ve": "yue", "van": "yuan", "vn": "yun", "iong": "yong"}
# opencpop 字典把零聲母寫成 y、w 加韻母，這裡轉回上表的韻母代號
GLIDE = {("y", "i"): "i", ("y", "a"): "ia", ("y", "E"): "ie", ("y", "ao"): "iao", ("y", "ou"): "iu", ("y", "En"): "ian",
         ("y", "in"): "in", ("y", "ang"): "iang", ("y", "ing"): "ing", ("y", "ong"): "iong", ("y", "v"): "v",
         ("y", "ve"): "ve", ("y", "van"): "van", ("y", "vn"): "vn",
         ("w", "u"): "u", ("w", "a"): "ua", ("w", "o"): "uo", ("w", "ai"): "uai", ("w", "ei"): "ui", ("w", "an"): "uan",
         ("w", "en"): "un", ("w", "ang"): "uang", ("w", "eng"): "ong"}


def pinyin(initial: str, final: str) -> str:
    if final == "-i":
        return initial + "i"
    if not initial:
        return ZERO.get(final, final)
    if final.startswith("v"):
        return initial + ("u" if initial in "jqx" else "ü") + final[1:]
    return initial + final


SYLLABLES = [(group, "" if i == "-" else i, f) for group, f, _, _, allowed in FINALS for i in allowed.split()]


# ---------------------------------------------------------------- SVG 元件

COLORS = {"bg": "#ffffff", "ink": "#191919", "soft": "#666666", "hit": "#257de0", "mute": "#b9b9b9", "axis": "#9c9c9c"}
FONT = "system-ui,'Noto Sans TC','Noto Sans CJK TC','Microsoft JhengHei','Hiragino Sans','Yu Gothic',sans-serif"


def _text(x, y, s, size=12, fill="soft", anchor="start", bold=False) -> str:
    weight = " font-weight='600'" if bold else ""
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{COLORS[fill]}' text-anchor='{anchor}'{weight}>"
            f"{html.escape(str(s))}</text>")


def _rect(x, y, w, h, fill, tip="", opacity=1.0, rx=2) -> str:
    return (f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx}' fill='{COLORS[fill]}' "
            f"fill-opacity='{opacity}'>" + (f"<title>{html.escape(tip)}</title>" if tip else "") + "</rect>")


def _line(x1, x2, y1, y2) -> str:
    return f"<line x1='{x1:.1f}' x2='{x2:.1f}' y1='{y1:.1f}' y2='{y2:.1f}' stroke='{COLORS['axis']}'/>"


def _svg(height, title, subtitle, body, width=760) -> str:
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' role='img' "
            f"aria-label='{html.escape(title, quote=True)}' font-family=\"{FONT}\">"
            f"<rect width='100%' height='100%' fill='{COLORS['bg']}'/>"
            + _text(20, 26, title, 16, "ink", bold=True) + _text(20, 48, subtitle) + "".join(body) + "</svg>")


def _legend(x, y, few, step_x=0, step_y=26) -> list[str]:
    body = []
    for i, (fill, op, label) in enumerate((("hit", .6, "沒有出現"), ("hit", .2, f"1 到 {few - 1} 次"),
                                           ("mute", .3, f"{few} 次以上"))):
        body += [_rect(x + step_x * i, y + step_y * i, 18, 14, fill, opacity=op, rx=3),
                 _text(x + 26 + step_x * i, y + 12 + step_y * i, label)]
    return body


def _cell(x, y, w, h, n, few, tip) -> str:
    return _rect(x, y, w, h, "hit" if n < few else "mute", tip, .6 if n == 0 else .2 if n < few else .3, 3)


# ---------------------------------------------------------------- 四種圖

def pitch_chart(rows: list[dict], few_sec: float = 20) -> str:
    """每個半音一根長條。藍色是演唱時間最多的六個相鄰半音。"""
    while rows and rows[0]["seconds"] < .1:  # 兩端的零星偵測點
        rows = rows[1:]
    while rows and rows[-1]["seconds"] < .1:
        rows = rows[:-1]
    if not rows:
        return _svg(80, "沒有可用的音高", "所有音高都不到 0.1 秒", [])
    sec = [r["seconds"] for r in rows]
    total, peak, n = sum(sec), max(sec), len(sec)
    span = min(6, n)
    core = max(range(n - span + 1), key=lambda i: sum(sec[i:i + span]))
    lo = next(i for i, s in enumerate(sec) if s >= min(few_sec, peak))
    hi = n - 1 - next(i for i, s in enumerate(sec[::-1]) if s >= min(few_sec, peak))
    width = max(760, 40 + 24 * n)
    band, base = (width - 40) / n, 320
    body = []
    for i, r in enumerate(rows):
        x, h, s = 20 + i * band, r["seconds"] / peak * 210, r["seconds"]
        body.append(_rect(x + 2, base - h, band - 4, h, "hit" if core <= i < core + span else "mute",
                          f"{r['note']}：{s:.1f} 秒，占 {s / total:.1%}"))
        body.append(_text(x + band / 2, base - h - 5, f"{s:.1f}" if s < 10 else f"{s:.0f}", 10, "ink", "middle"))
        body.append(_text(x + band / 2, base + 16, r["note"], 10, "soft", "middle"))
    body.append(_line(20, width - 20, base, base))
    for a, b, anchor in ((0, lo, "start"), (hi + 1, n, "end")):  # 資料少的兩端
        if b > a:
            x1, x2 = 20 + a * band, 20 + b * band
            y = base - max(sec[a:b]) / peak * 210 - 30
            body += [_line(x1, x2, y, y), _text(x1 if anchor == "start" else x2, y - 8, f"不到 {few_sec:g} 秒", 11, "soft", anchor)]
    body.append(_text(width / 2, 362, "音高（低 → 高）", 11, "soft", "middle"))
    names = f"{rows[core]['note']} 到 {rows[core + span - 1]['note']}"
    sub = f"各音高的有效演唱秒數，由低到高。{names} 占 {sum(sec[core:core + span]) / total:.0%}"
    if hi + 1 < n:
        sub += f"，{rows[hi + 1]['note']} 以上合計 {sum(sec[hi + 1:]):.0f} 秒"
    if lo:
        sub += f"，{rows[lo - 1]['note']} 以下合計 {sum(sec[:lo]):.0f} 秒"
    return _svg(375, f"音高集中在 {names}", sub, body, width)


def phoneme_chart(rows: list[dict]) -> str:
    """橫向長條，依字母順序。藍色是出現次數太少的音素。"""
    rows = sorted((r for r in rows if r["phoneme"] not in ("SP", "AP")), key=lambda r: (r["phoneme"].lower(), r["phoneme"]))
    peak = max((r["count"] for r in rows), default=0) or 1
    few, none = (sum(r["count"] < lim for r in rows) for lim in (FEW_PHONEME, 1))
    has_ms = any(r["median_ms"] for r in rows)
    body = [_text(48, 76, "音素", 11, anchor="end"), _text(60, 76, "出現次數", 11)]
    if has_ms:
        body.append(_text(740, 76, "長度中位數", 11, anchor="end"))
    for i, r in enumerate(rows):
        y, w, low = 92 + i * 18, r["count"] / peak * 520, r["count"] < FEW_PHONEME
        ms = f"{r['median_ms']} ms" if r["median_ms"] else "–"
        body.append(_text(48, y + 10, r["phoneme"], 12, "ink", "end", low))
        if r["count"]:
            body.append(_rect(60, y, max(w, 1.5), 12, "hit" if low else "mute",
                              f"{r['phoneme']}：{r['count']:,} 次" + (f"，長度中位數 {ms}" if has_ms else "")))
        body.append(_text(67 + w, y + 10, f"{r['count']:,}", 11, "ink", bold=low))
        if has_ms:
            body.append(_text(740, y + 10, ms, 11, anchor="end"))
    end = 92 + len(rows) * 18
    body.append(_line(60, 60, 88, end))
    sub = f"共 {sum(r['count'] for r in rows):,} 個音素；粗體與藍色為不到 {FEW_PHONEME} 次"
    title = f"{len(rows)} 種音素中，{few} 種不到 {FEW_PHONEME} 次" + (f"，其中 {none} 種沒有出現" if none else "")
    return _svg(end + 18, title, sub, body)


def kana_chart(count: dict[str, int]) -> str:
    """五十音表。深藍是沒有出現，淺藍是次數太少。"""
    left, cell = {"清音": 20, "濁音、半濁音": 290, "拗音": 560}, {"清音": 48, "濁音、半濁音": 48, "拗音": 60}
    body = [_text(x, 84, g) for g, x in left.items()]
    missing = Counter()
    for g, k, x, r, c in KANA:
        n, w = count.get(x, 0), cell[g]
        missing[g] += n == 0
        px, py = left[g] + c * w, 96 + r * 36
        body += [_cell(px, py, w - 3, 33, n, FEW_KANA, f"{k}：{n:,} 次"),
                 _text(px + (w - 3) / 2, py + 15, k, 13, "ink", "middle", n == 0),
                 _text(px + (w - 3) / 2, py + 28, f"{n:,}", 10, "ink", "middle")]
    body += _legend(290, 320, FEW_KANA)
    full = "、".join(g for g in left if not missing[g])
    gaps = "，".join(f"{g}缺 {missing[g]} 個" for g in left if missing[g])
    title = "，".join(filter(None, (f"{full}齊全" if full else "", gaps)))
    low = sum(0 < count.get(x, 0) < FEW_KANA for _, _, x, _, _ in KANA)
    sub = f"{len(KANA)} 個假名中，{sum(missing.values())} 個沒有出現，{low} 個只出現 1 到 {FEW_KANA - 1} 次"
    return _svg(505, title, sub, body)


def syllable_chart(count: dict[tuple[str, str], int]) -> str:
    """聲母 × 韻母的音節表。空白是國語沒有的組合；顏色和五十音表相同。"""
    x0, y0, w, h, gap = 118, 128, 42, 30, 14
    body = _legend(20, 66, FEW_SYLLABLE, step_x=120, step_y=0)
    for c, (i, zhuyin) in enumerate(INITIALS):
        x = x0 + c * w + (w - 3) / 2
        body += [_text(x, y0 - 22, zhuyin, 13, "ink", "middle"), _text(x, y0 - 9, i or "零聲母", 10, "soft", "middle")]
    column = {i: c for c, (i, _) in enumerate(INITIALS)}
    y, last, missing = y0, None, Counter()
    for group, f, zhuyin, latin, allowed in FINALS:
        if group != last:
            y += gap if last else 0
            body.append(_text(20, y + 20, group, 11))
            last = group
        body += [_text(x0 - 10, y + 14, zhuyin, 12, "ink", "end"), _text(x0 - 10, y + 26, latin, 10, "soft", "end")]
        for i in allowed.split():
            i = "" if i == "-" else i
            n, x, name = count.get((i, f), 0), x0 + column[i] * w, pinyin(i, f)
            missing[group] += n == 0
            body += [_cell(x, y, w - 3, h - 3, n, FEW_SYLLABLE, f"{name}：{n:,} 次"),
                     _text(x + (w - 3) / 2, y + 12, name, 10, "ink", "middle", n == 0),
                     _text(x + (w - 3) / 2, y + 23, f"{n:,}", 9, "ink", "middle")]
        y += h
    none = sum(missing.values())
    low = sum(0 < count.get((i, f), 0) < FEW_SYLLABLE for _, i, f in SYLLABLES)
    title = f"{len(SYLLABLES)} 個常用音節中，" + (f"{none} 個沒有出現" if none else "全部都有出現")
    sub = f"出現 {len(SYLLABLES) - none} 個（{(len(SYLLABLES) - none) / len(SYLLABLES):.0%}），其中 {low} 個只有 1 到 {FEW_SYLLABLE - 1} 次；不分聲調，空白為國語沒有的組合"
    return _svg(y + 18, title, sub, body, x0 + len(INITIALS) * w + 17)


# ---------------------------------------------------------------- CSV → 圖

def read_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _first(data: Path, *names: str) -> list[dict] | None:
    return next((read_rows(data / n) for n in names if (data / n).exists()), None)


def make_charts(folder: Path, out: Path | None = None) -> list[Path]:
    """讀 folder/data（沒有的話讀 folder）的 CSV，寫出 SVG，傳回寫出的檔案。"""
    folder = Path(folder)
    data, out = folder / "data" if (folder / "data").is_dir() else folder, Path(out or folder)
    svgs = {}
    if rows := _first(data, "pitch_hist.csv", "pitch_distribution.csv"):
        svgs["pitch_range.svg"] = pitch_chart(sorted(
            ({"note": r["note"], "midi": int(r["midi"]), "seconds": float(r.get("seconds") or r.get("total_seconds") or 0)}
             for r in rows), key=lambda r: r["midi"]))
    if rows := _first(data, "phoneme_stats.csv", "phoneme_distribution.csv"):
        svgs["phoneme_counts.svg"] = phoneme_chart(
            [{"phoneme": r["phoneme"], "count": int(r.get("count") or r.get("total_count") or 0),
              "median_ms": r.get("median_ms") or ""} for r in rows])
    if rows := _first(data, "kana_stats.csv"):
        svgs["kana_coverage.svg"] = kana_chart({r["romaji"]: int(r["count"]) for r in rows})
    if rows := _first(data, "syllable_stats.csv"):
        svgs["syllable_coverage.svg"] = syllable_chart({(r["initial"], r["final"]): int(r["count"]) for r in rows})
    out.mkdir(parents=True, exist_ok=True)
    for name, svg in svgs.items():
        (out / name).write_text(svg, encoding="utf-8", newline="\n")
    return [out / name for name in svgs]


# ---------------------------------------------------------------- transcriptions.csv → CSV

def note_name(m: int) -> str:
    return f"{NOTES[m % 12]}{m // 12 - 1}"


def note_midi(note: str) -> int:
    m = re.fullmatch(r"([A-G]#?)(-?\d+)([+-]\d+)?", note)
    if not m:
        raise SystemExit(f"看不懂的音名：{note}")
    return NOTES.index(m[1]) + 12 * (int(m[2]) + 1) + round(int(m[3] or 0) / 100)


def kana_of(phones: list[str]) -> list[str]:
    """音素序列 → 羅馬字音節。母音結尾，撥音 N 自成一拍。"""
    out, head = [], ""
    for p in phones:
        if p in SILENCE:
            head = ""
        elif p in ("N", "a", "i", "u", "e", "o"):
            s = "n" if p == "N" else head + p
            out.append(SAME.get(s, s))
            head = ""
        else:
            head = p
    return out


def syllables_of(phones: list[str]) -> list[tuple[str, str]]:
    """音素序列 → (聲母, 韻母代號)。採用 opencpop-extension 字典的音素。"""
    heads = {i for i, _ in INITIALS if i} | {"y", "w"}
    out, head = [], ""
    for p in phones:
        if p in SILENCE:
            head = ""
        elif p in heads:
            head = p
        else:
            if head in ("y", "w"):
                out.append(("", GLIDE[head, p]) if (head, p) in GLIDE else (head, p))
            else:
                out.append((head, "-i" if p in ("ir", "i0") else p))
            head = ""
    return out


def save_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as f:  # BOM：Excel 才能正確顯示
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def make_stats(src: Path, lang: str, out: Path, tests: set[str] = frozenset(), dictionary: Path | None = None) -> list[Path]:
    rows = read_rows(src)
    if not rows:
        raise SystemExit(f"{src} 沒有資料")
    notes, note_sec, durs, segments = Counter(), Counter(), defaultdict(list), []
    units, unit_segs = Counter(), defaultdict(set)
    split = kana_of if lang == "ja" else syllables_of
    for r in rows:
        phones, lengths = r["ph_seq"].split(), [float(x) for x in r["ph_dur"].split()]
        sung = [(note_midi(n), float(d)) for n, d in zip(r["note_seq"].split(), r["note_dur"].split()) if n != "rest"]
        for m, d in sung:
            notes[m] += 1
            note_sec[m] += d
        for p, d in zip(phones, lengths):
            durs[p].append(d)
        for u in split(phones):
            units[u] += 1
            unit_segs[u].add(r["name"])
        order = sorted(m for m, d in sung for _ in range(max(1, round(d * 100))))
        pick = (lambda q: note_name(order[int(q * (len(order) - 1))])) if order else (lambda q: "")
        segments.append({"name": r["name"], "recording": re.sub(r"_\d+$", "", r["name"]), "test": int(r["name"] in tests),
                         "seconds": round(sum(lengths), 3), "voiced_seconds": round(sum(d for _, d in sung), 3),
                         "n_phonemes": len(phones), "n_notes": len(sung),
                         "low_note": pick(0), "median_note": pick(.5), "p95_note": pick(.95), "high_note": pick(1)})
    known = set(durs)
    if dictionary:  # 補上字典裡有、但資料沒有出現的音素
        known |= {p for ln in dictionary.read_text(encoding="utf-8").splitlines() if "\t" in ln for p in ln.split("\t")[1].split()}
    tables = {
        "segments.csv": segments,
        "pitch_distribution.csv": [{"midi": m, "note": note_name(m), "total_notes": notes[m], "total_seconds": round(note_sec[m], 3)}
                                   for m in range(min(notes), max(notes) + 1)],
        "phoneme_distribution.csv": [{"phoneme": p, "total_count": len(durs.get(p, ())), "total_seconds": round(sum(durs.get(p, ())), 3),
                                      "median_ms": round(1000 * statistics.median(durs[p])) if p in durs else ""}
                                     for p in sorted(known, key=lambda p: (-len(durs.get(p, ())), p))],
    }
    if lang == "ja":
        table = {x for _, _, x, _, _ in KANA}
        tables["kana_stats.csv"] = (
            [{"group": g, "kana": k, "romaji": x, "count": units[x], "segments": len(unit_segs[x])} for g, k, x, _, _ in KANA]
            + [{"group": "表外", "kana": "", "romaji": u, "count": n, "segments": len(unit_segs[u])}
               for u, n in units.most_common() if u not in table])
    else:
        table = {(i, f) for _, i, f in SYLLABLES}
        extra = [("表外", *u) for u, _ in units.most_common() if u not in table]
        zhuyin_i, zhuyin_f = dict(INITIALS), {f: z for _, f, z, _, _ in FINALS}
        tables["syllable_stats.csv"] = [
            {"group": g, "pinyin": pinyin(i, f),
             "zhuyin": "" if g == "表外" else (zhuyin_i[i] if i else "") + ("" if f == "-i" else zhuyin_f[f]),
             "initial": i, "final": f, "count": units[i, f], "segments": len(unit_segs[i, f])}
            for g, i, f in SYLLABLES + extra]
    out.mkdir(parents=True, exist_ok=True)
    for name, table_rows in tables.items():
        save_csv(out / name, table_rows)
    return [out / name for name in tables]


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("charts", help="由統計 CSV 產生 SVG")
    c.add_argument("folder", type=Path, help="experiments/<版本> 資料夾（CSV 在 data/ 裡），或直接放 CSV 的資料夾")
    c.add_argument("--out", type=Path, help="輸出資料夾，預設和 folder 相同")
    s = sub.add_parser("stats", help="由 transcriptions.csv 產生統計 CSV")
    s.add_argument("transcriptions", type=Path)
    s.add_argument("--lang", choices=("ja", "zh"), required=True)
    s.add_argument("--out", type=Path, required=True)
    s.add_argument("--test", nargs="*", default=[], help="測試集的句子名稱")
    s.add_argument("--dict", type=Path, help="訓練用的字典；提供後會列出沒有出現的音素")
    a = ap.parse_args()
    if a.cmd == "charts":
        files = make_charts(a.folder, a.out)
        if not files:
            raise SystemExit(f"{a.folder} 找不到可用的 CSV（檔名見 --help）")
    else:
        files = make_stats(a.transcriptions, a.lang, a.out, set(a.test), a.dict)
    print("已產生：\n" + "\n".join(f"  {f}" for f in files))


if __name__ == "__main__":
    main()
