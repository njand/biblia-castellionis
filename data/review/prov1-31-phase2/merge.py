"""Merge the verse readers' rows (r1-r8) into data/decisions/Prov.layout.tsv and Prov.forms.tsv.

As Job's merge (job1-42-phase2/merge.py). The draft fixes applied after a reader wrote its rows (prov1-31-draft-fixes.md §1, §3 and §4; §5 only
once Nathan accepts it, SECTION5 below) replace the old words in the layout row of their verse. r1 wrote its line breaks
with one backslash: doubled here. Checks: one layout row per verse, every row's verse id in Proverbs, the words of every
layout row the draft's (pipeline.verses.words_of, case aside). Run without --write to check, with --write to write.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT))
SECTION5 = True   # prov1-31-draft-fixes.md §5 (9:18 *in*, 25:7 *tuis*, 3:20 *aethra*): accepted by Nathan, 2026-12-02
text = (ROOT / "data/review/prov1-31-draft-fixes.md").read_text(encoding="utf-8")
parts = ""   # §1–3 were applied to the draft before any reader began: only §5 is carried, once accepted
if SECTION5:
    parts += text.split("## 5.")[1]
fixes = {}
for m in re.finditer(r"\*\*Apply:\*\* `(Prov\.[\d.]+)` la: `([^`]+)` → `([^`]+)`", parts):
    fixes.setdefault(m[1], []).append((m[2], m[3]))

# Claude's changes to a reader's row where readers' rows meet (verse: (old, new) in the text):
CLAUDE = {
    # draft fixes made after r7 wrote its rows (prov1-31-draft-fixes.md §3.4, §4.1)
    "Prov.26.27": ("voluit", "volvit"),
    "Prov.25.1": ("Hezechiae", "Ezechiae"),
}
for vid, pair in CLAUDE.items():
    fixes.setdefault(vid, []).append(pair)
# A speech running on into the next chapter reopens there with “ and is not closed before it: the settled convention
# for a new paragraph inside a quotation (Matt 6:1, 7:1, John 15:1) and the BSB's at each of these chapters (Claude,
# 2026-11-30; the readers had left them unopened)
REOPEN = []

layout, forms, problems, seen, used = [], [], [], {}, set()
for k in range(1, 9):
    for kind, out in (("layout", layout), ("forms", forms)):
        p = HERE / f"r{k}-{kind}.tsv"
        if not p.exists():
            problems.append(f"missing {p.name}")
            continue
        for line in p.read_text(encoding="utf-8-sig").splitlines()[1:]:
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
                f[2] = re.sub(r"(?<!\\)\\q", r"\\\\q", f[2])
                if f[0] in REOPEN:
                    if f[2].startswith("“"):
                        problems.append(f"{f[0]}: already opens with “")
                    f[2] = "“" + f[2]
                    used.add((f[0], "reopen"))
                for old, new in fixes.get(f[0], []):
                    o, n = old.split(), new.split()
                    if old in f[2]:
                        f[2] = f[2].replace(old, new)
                        used.add((f[0], old))
                        continue
                    if len(o) != len(n):   # a phrase whose length changes: the row must have the old or the new
                        if new in f[2]:   # the reader already wrote the fixed words (r7's 27:16)
                            used.add((f[0], old))
                        else:
                            problems.append(f"fix {f[0]} {old!r}: not in its row")
                        continue
                    for a, b in [(a, b) for a, b in zip(o, n) if a != b]:
                        a, b = a.strip(".,:;?!"), b.strip(".,:;?!")
                        for a2, b2 in ((a, b), (a[:1].upper() + a[1:], b[:1].upper() + b[1:])):
                            if re.search(r"(?<!\w)" + re.escape(a2) + r"(?!\w)", f[2]):
                                f[2] = re.sub(r"(?<!\w)" + re.escape(a2) + r"(?!\w)", b2, f[2])
                                used.add((f[0], old))
                            elif re.search(r"(?<!\w)" + re.escape(b2) + r"(?!\w)", f[2]):
                                used.add((f[0], old))
            elif len(f) != 3:
                problems.append(f"{p.name}: {len(f)} fields: {line[:60]}")
                continue
            out.append(f)
for vid, pairs in fixes.items():
    for old, _ in pairs:
        if vid in seen and (vid, old) not in used:
            problems.append(f"fix {vid} {old!r} not carried into its layout row")


# Forms rows written before the spelling rules of 2026-12-02 (STATUS.md): the rule respells the word before the forms
# apply, so the row is rewritten to the respelled form, its marks kept (found by proofreader p1)
RESPELL = {("Prov.1.30", "adspernātī"): "aspernātī", ("Prov.3.8", "adspersiōne"): "aspersiōne",
           ("Prov.13.25", "adpetītūs"): "appetītūs", ("Prov.21.18", "redēmtiō"): "redēmptiō",
           ("Prov.27.25", "adpārent"): "appārent"}
for r in forms:
    if (r[0], r[1]) in RESPELL:
        r[1] = RESPELL.pop((r[0], r[1]))
if RESPELL:
    problems.append(f"RESPELL not used: {sorted(RESPELL)}")


def bare(w):   # a form without macrons, æ as ae, lower case: the word it decides
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("Æ", "Ae").replace("œ", "oe"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower()


def over(rows, path, kind):
    """Rows of a later pass over the readers': a layout row by verse, a form by (verse, word)."""
    global layout, forms
    new = [l.split("\t") for l in path.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    n = 4 if kind == "layout" else 3
    problems.extend(f"{path.name}: {len(r)} fields: {r[0]}" for r in new if len(r) != n)
    if kind == "layout":
        ids = {r[0] for r in new}
        layout = [r for r in layout if r[0] not in ids] + new
    else:
        keys = {(r[0], bare(r[1])) for r in new}
        forms = [r for r in forms if (r[0], bare(r[1])) not in keys] + new
    print(path.name, len(new), kind, "rows")


for name in ["names-forms.tsv", "p1-layout.tsv", "p1-forms.tsv", "p2-layout.tsv", "p2-forms.tsv",
             "final-layout.tsv", "final-forms.tsv"]:
    p = HERE / name
    if p.exists():
        over(None, p, "layout" if "layout" in name else "forms")

# every layout row's words must be the draft's
from pipeline import verses  # noqa: E402
draft = (ROOT / "text/draft/PRO.usfm").read_text(encoding="utf-8")
dv = {}
c = v = None
for piece in re.split(r"(\\c \d+|\\v \S+)", draft):
    if piece.startswith("\\c "):
        c, v = piece[3:], None
    elif piece.startswith("\\v "):
        v = piece[3:]
    elif c and v:
        dv[f"Prov.{c}.{v.split('-')[0]}"] = piece
for r in layout:
    if r[0] not in dv:
        problems.append(f"{r[0]}: no such verse in the draft")
        continue
    a = [w.lower() for w in verses.words_of(re.sub(r"\\\\q\d|\\\\m", " ", r[2]))]
    b = [w.lower() for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", dv[r[0]]))]
    if a != b:
        problems.append(f"{r[0]}: words differ from the draft")
missing = sorted(set(dv) - {r[0] for r in layout}, key=lambda x: tuple(map(int, x.split(".")[1:])))
if missing:
    print("verses with no layout row:", len(missing), " ".join(missing[:20]))
key = lambda r: tuple(int(x) for x in r[0].split("#")[0].split(".")[1:])
layout.sort(key=key)
forms.sort(key=key)
print("\n".join(problems) or "no problems")
print(len(layout), "layout rows;", len(forms), "forms rows; fixes carried into", len(used), "rows")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/decisions"
    (d / "Prov.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in layout),
                                       encoding="utf-8", newline="\n")
    (d / "Prov.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in forms),
                                      encoding="utf-8", newline="\n")
    print("written")
