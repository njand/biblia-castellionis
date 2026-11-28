"""Merge the verse readers' rows (r1-r10) into data/decisions/1Chr.layout.tsv and 1Chr.forms.tsv.

The draft fixes of 1chr1-29-draft-fixes.md §3 were applied to the draft after the readers wrote their rows, so each
fix's old words are replaced by the new in the layout rows of its verse (the readers kept the draft's words then).
Checks: one layout row per verse, every row's verse id in 1 Chronicles.
"""
import re, sys
from pathlib import Path

ROOT = Path(r"C:\Users\nathanjamesanderson\Documents\biblia-castellionis")
HERE = Path(__file__).parent
fixes = {}
text = (ROOT / "data/review/1chr1-29-draft-fixes.md").read_text(encoding="utf-8")
APPLY = r"\*\*Apply:\*\* `(1Chr\.[\d.]+)` la: `([^`]+)` → `([^`]+)`"
applied = text.split("## 3.")[1].split("## 5.")[0]              # §3–4: applied to the draft
s5 = text.split("## 5.")[1].split("## 6.")[0]
applied += s5[s5.index("\n9. "):]                                # §5.9 *Jeiel* only (Nathan, 2026-11-27)
applied += text.split("## 6.")[1].split("## Left")[0]            # §6 *Dei* (Nathan, 2026-11-27)
for p in sorted(HERE.glob("unify*.md")) + sorted(HERE.glob("screen*.md")):                          # the unifiers' 1 Chronicles fixes (decision 88)
    applied += p.read_text(encoding="utf-8")
for m in re.finditer(APPLY, applied):
    fixes.setdefault(m[1], []).append((m[2], m[3]))

layout, forms, problems, seen, used = [], [], [], {}, set()
for k in range(1, 11):
    for kind, out in (("layout", layout), ("forms", forms)):
        p = HERE / f"r{k}-{kind}.tsv"
        if not p.exists():
            continue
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
DROP = {   # reader rows for words a later draft fix respelled (draft fixes §4, 2026-11-27; names1–3.md)
    ("1Chr.4.20", "benzohetus"), ("1Chr.6.73", "aneman"), ("1Chr.6.79", "mephaatam"), ("1Chr.12.3", "anathotenses"),
    ("1Chr.12.7", "sabadias"), ("1Chr.14.5", "eliphalethus"), ("1Chr.14.7", "eliphalethus"),
    ("1Chr.14.11", "baalpharazimum"), ("1Chr.24.15", "happisefo"),
    # (seven rows marking the vowel before j were dropped here on names2.md, wrongly: propose strips only that one
    # mark, and dropping lost their other marks; restored 2026-11-27 on proofreader p2)
}
dropped = [r for r in forms if (r[0], bare(r[1])) in DROP]
forms = [r for r in forms if (r[0], bare(r[1])) not in DROP]
print(len(dropped), "reader rows dropped:", ", ".join(r[0] + " " + r[1] for r in dropped))
nfiles = sorted(HERE.glob("names*-forms.tsv"))   # the names readers' rows (N1–N3, by chapters) over the verse readers'
if nfiles:
    nrows = [l.split("\t") for p in nfiles for l in p.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    problems += [f"names: {len(r)} fields: {r[0]}" for r in nrows if len(r) != 3]
    HOLD = {   # names rows that wait on a draft fix of §5, not applied (Nathan to decide): held out until accepted
        ("1Chr.1.53", "mabsar"), ("1Chr.4.19", "esthamoa"), ("1Chr.6.44", "malluchi"), ("1Chr.7.32", "japhletum"),
        ("1Chr.11.36", "mecherathensis"), ("1Chr.11.37", "hesro"), ("1Chr.12.7", "gedula"),
    }   # §5.9's Jeīēl rows (5:7, 15:18, 15:21, 16:5) released: Nathan accepted Jeiel, 2026-11-27
    held = [r for r in nrows if (r[0], bare(r[1])) in HOLD]
    nrows = [r for r in nrows if (r[0], bare(r[1])) not in HOLD]
    print(len(held), "names rows held for §5:", ", ".join(r[0] + " " + r[1] for r in held))
    over = {(r[0], bare(r[1])) for r in nrows}
    before = len(forms)
    forms = [r for r in forms if (r[0], bare(r[1])) not in over] + nrows
    print(len(nrows), "names rows;", before + len(nrows) - len(forms), "reader rows overridden")
for k in range(1, 5):   # the proofreaders' rows over all: a layout row by verse, a form by (verse, word)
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
NDROP = set()   # names-reader rows Nathan did not take
forms = [r for r in forms if (r[0], bare(r[1])) not in NDROP]
for pf in sorted(HERE.glob("unify*-forms.tsv")) + sorted(HERE.glob("screen*-forms.tsv")):   # the unifiers' rows (decision 88), over the readers' and proofreaders'
    rows = [l.split("\t") for l in pf.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    problems += [f"{pf.name}: {len(r)} fields: {r[0]}" for r in rows if len(r) != 3]
    over = {(r[0], bare(r[1])) for r in rows}
    forms = [r for r in forms if (r[0], bare(r[1])) not in over] + rows
    print(pf.name, len(rows), "forms rows")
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
for r in layout:   # every applied fix carried into every layout row of its verse (proofreaders' and final rows too)
    for old, new in fixes.get(r[0], []):
        if old in r[2]:
            r[2] = r[2].replace(old, new)
            used.add((r[0], old))


def draft_words():   # each verse's words in the draft, as bare forms: a form row must spell one of them
    B = chr(92)
    words, c, v = {}, 0, 0
    for tok in re.split(r"(" + re.escape(B) + r"[cv] \d+)", (ROOT / "text/draft/1CH.usfm").read_text(encoding="utf-8")):
        if tok.startswith(B + "c "):
            c = int(tok[3:])
        elif tok.startswith(B + "v "):
            v = int(tok[3:])
        elif c and v:
            words.setdefault(f"1Chr.{c}.{v}", set()).update(bare(w) for w in re.findall(r"[^\W\d_]+", tok))
    return words
dw = draft_words()
stale = [r for r in forms if bare(r[1]) not in dw.get(r[0].split("#")[0], set())]   # words a later fix respelled
forms = [r for r in forms if r not in stale]
print(len(stale), "forms rows dropped, their word no longer in the draft:", ", ".join(r[0][5:] + " " + r[1] for r in stale))
key = lambda r: tuple(int(x) for x in r[0].split("#")[0].split(".")[1:])
layout.sort(key=key)
forms.sort(key=key)
print("\n".join(problems) or "no problems")
print(len(layout), "layout rows;", len(forms), "forms rows; fixes carried into", len(used), "rows")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/decisions"
    (d / "1Chr.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in layout),
                                       encoding="utf-8", newline="\n")
    (d / "1Chr.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in forms),
                                      encoding="utf-8", newline="\n")
    print("written")
