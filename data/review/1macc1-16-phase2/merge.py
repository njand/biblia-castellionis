"""Merge the verse readers' rows into data/decisions/<book>.layout.tsv and .forms.tsv: r1-r5 1 Maccabees (1Macc) by chapter blocks; then
names-forms/claude/p1-p3/final files (rows go to the book their id names). After data/review/sir1-51-phase2/merge.py (2026-12-14; for 4 Esdras 2026-12-15, after its merge.py for 1 Maccabees 2026-12-16).
After data/review/dan1-12-phase2/merge.py (Claude, 2026-12-09; for Wisdom 2026-12-12, Sirach 2026-12-13). Run with --write to write."""
import re, sys, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT))
B = chr(92)
from pipeline import verses
layout, forms, problems, seen = [], [], [], {}
brk = re.compile("(?<!" + re.escape(B) + ")" + re.escape(B) + "([a-z]+[0-9]?)")
for k in range(1, 6):
    for kind, out in (("layout", layout), ("forms", forms)):
        p = HERE / f"r{k}-{kind}.tsv"
        if not p.exists():
            problems.append(f"missing {p.name}"); continue
        for line in p.read_text(encoding="utf-8-sig").splitlines()[1:]:
            if not line.strip(): continue
            f = line.split("\t")
            if len(f) != (4 if kind == "layout" else 3):
                problems.append(f"{p.name}: {len(f)} fields: {line[:60]}"); continue
            if kind == "layout":
                if f[0] in seen: problems.append(f"{f[0]} in {p.name} and {seen[f[0]]}")
                seen[f[0]] = p.name
                f[2] = brk.sub(lambda m: B + B + m.group(1), f[2])
            out.append(f)
def bare(w):
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("œ", "oe"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower()
def over(path, kind):
    global layout, forms
    new = [l.split("\t") for l in path.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    if kind == "layout":
        for r in new: r[2] = brk.sub(lambda m: B + B + m.group(1), r[2])
        ids = {r[0] for r in new}; layout = [r for r in layout if r[0] not in ids] + new
    else:
        keys = {(r[0], bare(r[1])) for r in new}; forms = [r for r in forms if (r[0], bare(r[1])) not in keys] + new
    print(path.name, len(new), kind, "rows")
for name in ["names-forms.tsv", "claude-layout.tsv"] + [f"p{k}-{kind}.tsv" for k in range(1, 4) for kind in ("layout", "forms")] + ["final-layout.tsv", "final-forms.tsv"]:
    p = HERE / name
    if p.exists(): over(p, "layout" if "layout" in name else "forms")
dv = {}
for osis, code in (("1Macc", "1MA"),):
    draft = (ROOT / f"text/draft/{code}.usfm").read_text(encoding="utf-8")
    c = v = None
    for piece in re.split("(" + re.escape(B) + r"c \d+|" + re.escape(B) + r"v \S+)", draft):
        if piece.startswith(B + "c "): c, v = piece[3:], None
        elif piece.startswith(B + "v "): v = piece[3:]
        elif c and v: dv[f"{osis}.{c}.{v.strip()}"] = piece
strip_a = re.compile(re.escape(B) + r"[a-z]+[0-9]?\*?")
for r in layout:
    if r[0] not in dv: problems.append(f"{r[0]}: no such verse in the draft"); continue
    a = [w.lower() for w in verses.words_of(strip_a.sub(" ", r[2].replace(B + B, B)))]
    b = [w.lower() for w in verses.words_of(strip_a.sub(" ", dv[r[0]]))]
    if a != b: problems.append(f"{r[0]}: words differ from the draft")
miss = sorted((k for k in set(dv) - {r[0] for r in layout} if int(k.split(".")[1]) <= 99), key=lambda x: tuple(map(int, x.split(".")[1:])))
if miss: print("verses with no layout row:", len(miss), " ".join(miss[:20]))
key = lambda r: (r[0].split(".")[0] != "1Macc",) + tuple(int(x.split("-")[0]) for x in r[0].split("#")[0].split(".")[1:])
layout.sort(key=key); forms.sort(key=key)
if "--partial" in sys.argv:     # readers still at work: their files may be missing
    problems = [x for x in problems if not x.startswith("missing r")]
print("\n".join(problems) or "no problems")
print(len(layout), "layout rows;", len(forms), "forms rows")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/decisions"
    for osis in ("1Macc",):
        mine = lambda rows: [r for r in rows if r[0].split(".")[0] == osis]
        (d / f"{osis}.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in mine(layout)), encoding="utf-8", newline="\n")
        (d / f"{osis}.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in mine(forms)), encoding="utf-8", newline="\n")
    print("written")
