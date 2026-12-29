"""Put new poems into the reader: py -3.13 -I scripts/add_poem.py work/4-12.json work/4-13.json ... (in the order of the scenes; --write to write, else a check only)

The file of a poem (work/ is not in git):
    {"act": 4, "scene": 12, "by": 8952 (Ben-Yehuda), "head": "first words", "title": "English title", "year": 1906 (the print), "page": 96, "pages": [[60, 97]] (row from 0, new page),
     "lines": [Hebrew rows], "calls": [[50, "A1"]], "readings": {"A1": {"he": "...", "en": "..."}}, "en": [English rows, with {A1} and ⚠1], "notes": {"1": {"he": "...", "note": "..."}}}
with its own numbers A1, A2 ... for the readings and
1, 2 ... for the notes. This script gives them the next free numbers of the reader and of the part, writes the Hebrew to data/added/, and adds the English and the notes to the
files of the part. Then: the lines in config.py (BY_ANCHORS, POEMS, PARTS), extract_hebrew.py, build_site.py, make_scans.py, build_site.py."""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8")
write = "--write" in sys.argv
ed = {x: json.loads((ROOT / "data" / f"ed_notes.{x}.json").read_text(encoding="utf-8")) for x in ("he", "en")}
nxt = max(int(k) for k in ed["en"]) + 1
parts = {}
for name in [a for a in sys.argv[1:] if not a.startswith("--")]:
    d = json.loads(Path(name).read_text(encoding="utf-8"))
    a, s, bad = d["act"], d["scene"], []
    if len(d["lines"]) != len(d["en"]):
        bad.append(f"{len(d['lines'])} Hebrew rows, {len(d['en'])} English rows")
    alltext = json.dumps(d, ensure_ascii=False)
    bad += [f"sign U+{ord(c):04X}" for c in sorted(set(alltext)) if unicodedata.combining(c) and not "\u0591" <= c <= "\u05c7"]
    en = "\n".join([d["title"], "", *d["en"]])
    marks = [int(x) for x in re.findall(r"⚠(\d+)", en)]
    if marks != list(range(1, len(d["notes"]) + 1)) or [str(x) for x in marks] != list(d["notes"]):
        bad.append(f"the marks {marks} do not go with the notes {list(d['notes'])}")
    calls = [[i, c] for i, x in enumerate(d["en"]) for c in re.findall(r"\{(A\d+)\}", x)]
    if sorted(calls) != sorted(map(list, d["calls"])) or {c for _, c in calls} != set(d["readings"]):
        bad.append(f"readings: rows {calls}, calls {d['calls']}, texts {list(d['readings'])}")
    if (ROOT / "data" / "added" / f"{a}-{s}.json").exists():
        bad.append("is in the reader already")
    print(f"{name}: {d['title']}, {len(d['lines'])} rows, {len(d['notes'])} notes, {len(d['readings'])} readings:", "; ".join(bad) or "ok")
    if bad:
        sys.exit(1)
    f_en, f_no = ROOT / "data" / f"part-{a:02d}.en.txt", ROOT / "data" / f"part-{a:02d}.notes.json"
    if a not in parts:
        parts[a] = [f_en.read_text(encoding="utf-8").rstrip() if f_en.exists() else "", json.loads(f_no.read_text(encoding="utf-8")) if f_no.exists() else {}]
    text, notes = parts[a]
    first = len(notes)
    en = re.sub(r"⚠(\d+)", lambda m: f"⚠{int(m[1]) + first}", en)
    num = {}
    for _, c in sorted(calls):
        num[c] = nxt
        for x in ed:
            ed[x][str(nxt)] = d["readings"][c][x]
        nxt += 1
    en = re.sub(r"\{(A\d+)\}", lambda m: "{%d}" % num[m[1]], en)
    parts[a][0] = (text + "\n\n" + en).strip()
    notes.update({str(int(k) + first): v for k, v in d["notes"].items()})
    if write:
        (ROOT / "data" / "added").mkdir(exist_ok=True)
        out = {k: d[k] for k in ("act", "scene", "by", "head", "year", "page", "pages", "lines")} | {"calls": [[i, num[c]] for i, c in d["calls"]]}
        (ROOT / "data" / "added" / f"{a}-{s}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
if write:
    for a, (text, notes) in parts.items():
        (ROOT / "data" / f"part-{a:02d}.en.txt").write_text(text + "\n", encoding="utf-8", newline="\n")
        (ROOT / "data" / f"part-{a:02d}.notes.json").write_text("{\n" + ",\n".join(f' "{k}": {json.dumps(v, ensure_ascii=False)}' for k, v in notes.items()) + "\n}\n", encoding="utf-8", newline="\n")
    for x in ed:
        (ROOT / "data" / f"ed_notes.{x}.json").write_text(json.dumps(ed[x], ensure_ascii=False), encoding="utf-8", newline="\n")
    print("written; next free reading:", nxt)
