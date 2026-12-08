"""Charts for the topa v2 experiment notebook, drawn from data/*.csv (make_stats.py)."""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).parent
DATA = HERE / "data"
OLD, NEW, RARE = "#2a78d6", "#eb6834", "#eb6834"
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({
    "font.family": ["Microsoft JhengHei", "DejaVu Sans"], "font.size": 10,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
})


def rows(name):
    return list(csv.DictReader(open(DATA / name, encoding="utf-8")))


def style(ax, axis="y"):
    ax.grid(axis=axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


# 1) pitch: seconds sung per semitone, old vs new, stacked
p = [r for r in rows("pitch_distribution.csv") if 43 <= int(r["midi"]) <= 81]  # G2..A5
x = range(len(p))
old = [float(r["old_seconds"]) for r in p]
new = [float(r["new_seconds"]) for r in p]
fig, ax = plt.subplots(figsize=(11, 4.2), dpi=150)
ax.bar(x, old, color=OLD, width=0.8, edgecolor=SURFACE, linewidth=1, label="舊資料（1.58 h）")
ax.bar(x, new, bottom=old, color=NEW, width=0.8, edgecolor=SURFACE, linewidth=1, label="新增高音資料（0.15 h）")
cs5 = [r["note"] for r in p].index("C#5")
ax.axvline(cs5 - 0.5, color=INK2, linewidth=1, linestyle=(0, (3, 3)))
ax.text(cs5 - 0.3, max(o + n for o, n in zip(old, new)) * 0.92, "C#5 以上\n舊 3.2% → 合併 5.3% 的演唱秒數",
        color=INK2, fontsize=9, va="top")
ax.set_xticks(list(x), [r["note"] for r in p], rotation=90, fontsize=8)
ax.set_ylabel("演唱秒數（GAME 音符）")
ax.set_title("topa v2 訓練資料音高分佈（G2–A5，依半音）", loc="left", fontsize=12, color=INK)
style(ax)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(HERE / "pitch_distribution_v2.png")
plt.close(fig)

# 1b) zoom on the top of the range, where the new data matters
z = [r for r in p if int(r["midi"]) >= 70]  # A#4..A5
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=150)
zx = range(len(z))
zo = [int(r["old_notes"]) for r in z]
zn = [int(r["new_notes"]) for r in z]
ax.bar(zx, zo, color=OLD, width=0.8, edgecolor=SURFACE, linewidth=1, label="舊資料")
ax.bar(zx, zn, bottom=zo, color=NEW, width=0.8, edgecolor=SURFACE, linewidth=1, label="新增高音資料")
for i, (o, n) in enumerate(zip(zo, zn)):
    ax.text(i, o + n + 6, f"{o}+{n}", ha="center", fontsize=8, color=INK2)
ax.set_xticks(list(zx), [r["note"] for r in z])
ax.set_ylabel("音符數")
ax.set_title("高音區音符數（舊 + 新）", loc="left", fontsize=12, color=INK)
style(ax)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(HERE / "pitch_high_range_v2.png")
plt.close(fig)

# 2) phonemes: occurrences, log scale, rare (< 5) highlighted
ph = rows("phoneme_distribution.csv")
ph.reverse()  # smallest at the bottom of a horizontal chart -> largest on top
cnt = [int(r["total_count"]) for r in ph]
fig, ax = plt.subplots(figsize=(7, 9), dpi=150)
ax.barh(range(len(ph)), cnt, color=[RARE if c < 5 else OLD for c in cnt], height=0.75)
for i, c in enumerate(cnt):
    ax.text(c * 1.08, i, str(c), va="center", fontsize=7.5, color=INK2)
ax.set_xscale("log")
ax.axvline(5, color=INK2, linewidth=1, linestyle=(0, (3, 3)))
ax.text(5.4, -0.9, "5 次", fontsize=8, color=INK2, va="center")
ax.set_yticks(range(len(ph)), [r["phoneme"] for r in ph], fontsize=8.5)
ax.set_xlabel("出現次數（對數刻度，合併後 864 句）")
ax.set_title("topa v2 音素分佈", loc="left", fontsize=12, color=INK)
from matplotlib.patches import Patch  # noqa: E402
ax.legend(handles=[Patch(color=OLD, label="5 次以上"), Patch(color=RARE, label="少於 5 次（建議補錄）")],
          frameon=False, loc="lower right")
style(ax, "x")
fig.tight_layout()
fig.savefig(HERE / "phoneme_distribution_v2.png")
plt.close(fig)

# 3) segment length: old vs new, the >15 s tail
sg = rows("segments.csv")
bins = list(range(0, 58, 2))
fig, ax = plt.subplots(figsize=(9, 3.6), dpi=150)
ax.hist([[float(r["seconds"]) for r in sg if r["subset"] == "old"],
         [float(r["seconds"]) for r in sg if r["subset"] == "new"]],
        bins=bins, stacked=True, color=[OLD, NEW], edgecolor=SURFACE, linewidth=1,
        label=["舊資料", "新增高音資料"])
ax.axvline(15, color=INK2, linewidth=1, linestyle=(0, (3, 3)))
over = sum(float(r["seconds"]) > 15 for r in sg)
longest = max(float(r["seconds"]) for r in sg)
ax.text(15.6, ax.get_ylim()[1] * 0.9, f"超過 15 秒：{over} 段（全是舊資料），最長 {longest:.0f} 秒", fontsize=9, color=INK2, va="top")
ax.set_xlabel("段落長度（秒）")
ax.set_ylabel("段數")
ax.set_title("段落長度分佈", loc="left", fontsize=12, color=INK)
style(ax)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(HERE / "segment_length_v2.png")
plt.close(fig)
print("charts written to", HERE)
