import re
import numpy as np
import pandas as pd

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def n2m(n):
    b = re.sub(r"[+-]\d+$", "", n)
    return NAMES.index(b[:-1]) + 12 * (int(b[-1]) + 1)


def m2n(m):
    return NAMES[m % 12] + str(m // 12 - 1)


df = pd.read_csv("/home/dgx/hikari/topa/topa/raw/transcriptions.csv")
df["dur"] = df.ph_dur.map(lambda s: sum(map(float, s.split())))
df["song"] = df.name.map(lambda n: re.sub(r"_\d+$", "", n))


def stats(r):
    ns = [(n2m(n), float(d)) for n, d in zip(r.note_seq.split(), r.note_dur.split()) if n != "rest"]
    ms = np.repeat([m for m, _ in ns], [max(1, int(d * 100)) for _, d in ns])
    return pd.Series({"med": np.median(ms), "hi": np.percentile(ms, 95), "voiced": sum(d for _, d in ns) / r.dur})


df = df.join(df.apply(stats, axis=1))
cur = ["01-251118_2221_153", "01-251118_2221_049", "01-251118_2221_117"]
ok = df[(df.dur.between(5, 12)) & (df.voiced > 0.6) & (~df.name.isin(cur))]
plan = {"20260118": ["low", "mid", "high"], "01-251118_2221": ["high"], "01-251118_2323": ["mid", "high"],
        "LV-REAL_01": ["high"], "LV-REAL_03": ["high"]}
rng = np.random.default_rng(0)
pick = []
for song, tiers in plan.items():
    s = ok[ok.song == song].sort_values("med")
    for t in tiers:
        if t == "low":
            c = s.head(max(3, len(s) // 5))
        elif t == "mid":
            c = s.iloc[len(s) * 2 // 5: len(s) * 3 // 5]
        else:
            c = s.sort_values("hi").tail(max(3, len(s) // 8))
        c = c[~c.name.isin(pick)]
        pick.append(c.sample(1, random_state=int(rng.integers(1_000_000))).name.iloc[0])
sel = df[df.name.isin(cur + pick)].sort_values("name")
for _, r in sel.iterrows():
    tag = "(existing)" if r["name"] in cur else ""
    print(f"{r['name']:22s} {r.dur:5.1f}s  median {m2n(int(round(r.med))):4s} top {m2n(int(round(r.hi))):4s} {tag}")
print("total %.0fs (%.1f%% of data); new-data segments moved out of training: %d of 100"
      % (sel.dur.sum(), 100 * sel.dur.sum() / df.dur.sum(), sum(n.startswith("LV") for n in pick)))
open("/tmp/new_test_prefixes.txt", "w").write("\n".join(cur + pick))
