"""topa v2 dataset statistics -> raw CSVs (run on L40S with venv_ds2).

Source: the merged training csv (topa/topa/raw/transcriptions.csv, 864 rows after GAME).
  subset = new  for the LV-REAL_* recordings added on 2026-12-07, old otherwise
  test   = in the 11-item test set (not trained on)
Pitch is taken from GAME's notes (note_seq / note_dur), rounded to the nearest semitone;
"rest" notes are skipped. Phonemes from ph_seq / ph_dur (SP and AP included).

  python make_stats.py <transcriptions.csv> <test_prefixes.txt> <out_dir>
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def note2midi(n):
    m = re.match(r"([A-G]#?)(-?\d)([+-]\d+)?$", n)
    cents = int(m.group(3) or 0)
    return NAMES.index(m.group(1)) + 12 * (int(m.group(2)) + 1) + round(cents / 100)


def midi2note(m):
    return NAMES[m % 12] + str(m // 12 - 1)


src, test_file, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
test = set(Path(test_file).read_text().split())
rows = list(csv.DictReader(open(src, encoding="utf-8")))

pitch = defaultdict(lambda: defaultdict(float))   # midi -> key -> value
phone = defaultdict(lambda: defaultdict(float))   # phoneme -> key -> value
segs = []
for r in rows:
    sub = "new" if r["name"].startswith("LV-REAL") else "old"
    dur = sum(map(float, r["ph_dur"].split()))
    notes = [(note2midi(n), float(d)) for n, d in zip(r["note_seq"].split(), r["note_dur"].split()) if n != "rest"]
    for m, d in notes:
        pitch[m][f"{sub}_notes"] += 1
        pitch[m][f"{sub}_seconds"] += d
    for p, d in zip(r["ph_seq"].split(), map(float, r["ph_dur"].split())):
        phone[p][f"{sub}_count"] += 1
        phone[p][f"{sub}_seconds"] += d
    ms = sorted(m for m, d in notes for _ in range(max(1, round(d * 100))))
    voiced = sum(d for _, d in notes)
    segs.append({
        "name": r["name"], "recording": re.sub(r"_\d+$", "", r["name"]), "subset": sub,
        "test": int(r["name"] in test), "seconds": round(dur, 3), "voiced_seconds": round(voiced, 3),
        "n_phonemes": len(r["ph_seq"].split()), "n_notes": len(notes),
        "low_note": midi2note(ms[0]) if ms else "", "median_note": midi2note(ms[len(ms) // 2]) if ms else "",
        "p95_note": midi2note(ms[int(0.95 * (len(ms) - 1))]) if ms else "", "high_note": midi2note(ms[-1]) if ms else "",
    })

with open(out / "pitch_distribution.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["midi", "note", "old_notes", "new_notes", "total_notes", "old_seconds", "new_seconds", "total_seconds"])
    for m in range(min(pitch), max(pitch) + 1):
        p = pitch[m]
        w.writerow([m, midi2note(m), int(p["old_notes"]), int(p["new_notes"]), int(p["old_notes"] + p["new_notes"]),
                    round(p["old_seconds"], 3), round(p["new_seconds"], 3), round(p["old_seconds"] + p["new_seconds"], 3)])

with open(out / "phoneme_distribution.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["phoneme", "old_count", "new_count", "total_count", "old_seconds", "new_seconds", "total_seconds"])
    for p in sorted(phone, key=lambda k: -(phone[k]["old_count"] + phone[k]["new_count"])):
        v = phone[p]
        w.writerow([p, int(v["old_count"]), int(v["new_count"]), int(v["old_count"] + v["new_count"]),
                    round(v["old_seconds"], 3), round(v["new_seconds"], 3), round(v["old_seconds"] + v["new_seconds"], 3)])

with open(out / "segments.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(segs[0]))
    w.writeheader()
    w.writerows(segs)
print(len(rows), "rows ->", out)
