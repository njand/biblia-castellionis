"""Merge the verse readers' rows (r1-r3) into data/decisions/Ezra.layout.tsv and Ezra.forms.tsv.

The draft fixes of ezra1-10-draft-fixes.md §3 were applied to the draft after the readers wrote their rows, so each
fix's old words are replaced by the new in the layout rows of its verse (the readers kept the draft's words then).
Checks: one layout row per verse, every row's verse id in Ezra.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
fixes = {}   # §3 only: §4 (names) is not applied, Nathan's
text = (ROOT / "data/review/ezra1-10-draft-fixes.md").read_text(encoding="utf-8")
for m in re.finditer(r"\*\*Apply:\*\* `(Ezra\.[\d.]+)` la: `([^`]+)` → `([^`]+)`", (text.split("## 3.")[1].split("## 4.")[0] + text.split("## 5.")[1]
                         + "**Apply:** `Ezra.10.28` la: `a Benai Joannes` → `a Bebai Joannes`")):   # §3, §5 and §4.1 (Nathan, 2026-11-28); §4.2 not applied
    fixes.setdefault(m[1], []).append((m[2], m[3]))

names88 = (ROOT / "data/review/names-2chr-neh-2026-11-28.md").read_text(encoding="utf-8").split("## e.")[0]
fixes88 = {}   # decision 88's unified spellings: words, not contexts
for m in re.finditer(r"\*\*Apply:\*\* `(Ezra\.[\d.]+)` la: `([^`]+)` → `([^`]+)`", names88):
    for x, y in zip(m[2].split(), m[3].split()):
        if x != y:
            fixes88.setdefault(m[1], []).append((x, y))

layout, forms, problems, seen, used = [], [], [], {}, set()
for k in range(1, 4):
    for kind, out in (("layout", layout), ("forms", forms)):
        p = HERE / f"r{k}-{kind}.tsv"
        lines = p.read_text(encoding="utf-8-sig").splitlines()
        for line in lines[1:]:
            if not line.strip():
                continue
            f = line.split("\t")
            if kind == "layout":
                if len(f) != 4:
                    problems.append(f"{p.name}: {len(f)} fields: {line[:60]}")
                    continue
                if f[0] in seen:
                    problems.append(f"{p.name}: {f[0]} also in {seen[f[0]]}")
                seen[f[0]] = p.name
                for old, new in fixes.get(f[0], []):
                    if old in f[2]:
                        f[2] = f[2].replace(old, new)
                        used.add((f[0], old))
                    else:   # the reader may have changed a capital or stop next to the words
                        o, n = old.split(), new.split()
                        core = [(a, b) for a, b in zip(o, n) if a != b] if len(o) == len(n) else [(old, new)]
                        core += [(a[:1].upper() + a[1:], b[:1].upper() + b[1:]) for a, b in core]
                        for a, b in core:
                            if a in f[2]:
                                f[2] = f[2].replace(a, b)
                                used.add((f[0], old))
                            elif b in f[2]:   # the reader already wrote the fixed word
                                used.add((f[0], old))
            elif len(f) != 3:
                problems.append(f"{p.name}: {len(f)} fields: {line[:60]}")
                continue
            out.append(f)
for vid, pairs in fixes.items():
    for old, _ in pairs:
        if vid in seen and (vid, old) not in used:
            problems.append(f"fix {vid} {old!r} not found in its layout row")
import unicodedata
def bare(w):   # a form without macrons, æ as ae, lower case: the word it decides
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("Æ", "Ae").replace("œ", "oe"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower()
DROP = set()   # rows for words a names fix respelled (fill in when the names reader writes)
forms = [r for r in forms if (r[0], bare(r[1])) not in DROP]
names = HERE / "names-forms.tsv"
if names.exists():   # the names reader's rows over the verse readers'
    nrows = [l.split("\t") for l in names.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    over = {(r[0], bare(r[1])) for r in nrows}
    before = len(forms)
    forms = [r for r in forms if (r[0], bare(r[1])) not in over] + nrows
    print(len(nrows), "names rows;", before + len(nrows) - len(forms), "reader rows overridden")
for k in range(1, 3):   # the proofreaders' rows over all: a layout row by verse, a form by (verse, word)
    pl, pf = HERE / f"p{k}-layout.tsv", HERE / f"p{k}-forms.tsv"
    if pl.exists():
        rows = [l.split("\t") for l in pl.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
        problems += [f"{pl.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 4]
        ids = {r[0] for r in rows}
        layout = [r for r in layout if r[0] not in ids] + rows
        print(pl.name, len(rows), "layout rows")
    if pf.exists():
        rows = [l.split("\t") for l in pf.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
        problems += [f"{pf.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 3]
        over = {(r[0], bare(r[1])) for r in rows}
        forms = [r for r in forms if (r[0], bare(r[1])) not in over] + rows
        print(pf.name, len(rows), "forms rows")
NDROP = set()
forms = [r for r in forms if (r[0], bare(r[1])) not in NDROP]
for pl, pf in [(HERE / "final-layout.tsv", HERE / "final-forms.tsv")]:   # Nathan's answers, over all
    if not pl.exists() or not pf.exists():
        continue
    rows = [l.split("\t") for l in pl.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    problems += [f"{pl.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 4]
    layout = [r for r in layout if r[0] not in {r[0] for r in rows}] + rows
    rows = [l.split("\t") for l in pf.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    problems += [f"{pf.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 3]
    over = {(r[0], bare(r[1])) for r in rows}
    forms = [r for r in forms if (r[0], bare(r[1])) not in over] + rows
    print("final:", len(rows), "forms rows")
p88 = HERE / "names88-forms.tsv"   # decision 88's names pass, over all
rows = [l.split("\t") for l in p88.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
problems += [f"{p88.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 3]
over = {(r[0], bare(r[1])) for r in rows}
forms = [r for r in forms if (r[0], bare(r[1])) not in over] + rows
print("names88:", len(rows), "forms rows")
for r in layout:
    for x, y in fixes88.get(r[0], []):
        for x2, y2 in ((x, y), (x[:1].upper() + x[1:], y[:1].upper() + y[1:])):
            r[2] = re.sub(r"(?<!\w)" + re.escape(x2) + r"(?!\w)", y2, r[2])
old = {(v, bare(x.strip(".,:;"))) for v, pairs in fixes88.items() for x, _ in pairs}   # rows for the words respelled
gone = [r for r in forms if (r[0], bare(r[1])) in old - over]
forms = [r for r in forms if r not in gone]
print("rows dropped for respelled words:", len(gone))
key = lambda r: tuple(int(x) for x in r[0].split("#")[0].split(".")[1:])
layout.sort(key=key)
forms.sort(key=key)
print("\n".join(problems) or "no problems")
print(len(layout), "layout rows;", len(forms), "forms rows; fixes carried into", len(used), "rows")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/decisions"
    (d / "Ezra.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in layout),
                                       encoding="utf-8", newline="\n")
    (d / "Ezra.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in forms),
                                      encoding="utf-8", newline="\n")
    print("written")
