"""Merge the verse readers' rows (r1-r11) into data/decisions/Isa.layout.tsv and Isa.forms.tsv.

As the Song's merge (song1-8-phase2/merge.py), from which it was copied (Claude, 2026-12-04). Line breaks written with one
backslash are doubled here. Checks: one layout row per verse, every row's verse id in Isaiah, the words of every
layout row the draft's (pipeline.verses.words_of, case aside). Run without --write to check, with --write to write.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT))
fixes = {}

# Claude's changes to a reader's row (verse: (old, new) in the text):
CLAUDE: dict[str, tuple[str, str]] = {
    # long s read as f in phase 1 (isa-orig-fixes.md), fixed in the read lines and the draft after the readers' rows
    "Isa.10.14": ("tridente", "stridente"), "Isa.27.8": ("deferendo", "deserendo"), "Isa.33.14": ("fontes", "sontes"),
    "Isa.42.22": ("adferente", "adserente"),
    # the draft's u/v slip, isa1-66-draft-fixes.md §1 item 31
    "Isa.44.16": ("incalvit, et euge, inquit, concalvi,", "incaluit, et euge, inquit, concalui,"),
    # 1738's slip, isa1-66-draft-fixes.md §1 item 32 (1573 and 1750 sui)
    "Isa.49.7": ("sancti suis Israelitae", "sancti sui Israelitae"),
    # 1573's words where 1738 differs, isa1-66-draft-fixes.md §5 (accepted 2026-12-04), and §6's 58:4 caedendum
    "Isa.3.12": ("magistratus infantes sunt", "magistratus infames sunt"),
    "Isa.19.4": ("potestati duorum dominorum", "potestati durorum dominorum"),
    "Isa.47.9": ("Atque evenient", "Atqui evenient"), "Isa.49.23": ("te dimisso ad", "te demisso ad"),
    "Isa.58.4": ("impie cedendum", "impie caedendum"),
    # the name as 2 Kgs 19:37, isa1-66-draft-fixes.md §7
    "Isa.37.38": ("Esaradon", "Esaraddon"),
    # isa1-66-draft-fixes.md §1 items 29-30, applied to the draft after r6 wrote its rows
    "Isa.35.4": ("festi nis:", "festinis:"), "Isa.32.20": ("immitentes", "immittentes"),
    # God's oath after *in haec verba:* quoted, as BRIEF.md's later points and r11's 62:8-9 (Claude, 2026-12-04)
    "Isa.14.24": ("verba: \\\\b \\\\q1 prorsus,", "verba: \\\\b \\\\q1 “Prorsus,"),
    "Isa.14.25": ("dematur humeris.", "dematur humeris.”"),
    # a heading then verse in one row: m and \q1 without \b, as Prov 30:1 and r4's 19:1 (r3 had \b)
    "Isa.15.1": ("oraculum. \\\\b \\\\q1", "oraculum. \\\\q1"), "Isa.17.1": ("oraculum. \\\\b \\\\q1", "oraculum. \\\\q1"),
}
NOTE = {
    "Isa.14.24": "**Claude**: the oath quoted 14:24-25, *Prōrsus* capital as 1573, to match r11's 62:8-9 and the "
                 "brief's later points (words after a verb of saying are quoted) (Claude, 2026-12-04)",
    "Isa.14.25": "**Claude**: the oath's quotation closed here; 14:26-27 speak of *armipotens Jōva* in the third "
                 "person (Claude, 2026-12-04)",
}
for vid, pair in CLAUDE.items():
    fixes.setdefault(vid, []).append(pair)
# A speech running on into the next chapter reopens there with “ and is not closed before it: the settled convention
# for a new paragraph inside a quotation (Matt 6:1, 7:1, John 15:1) and the BSB's at each of these chapters (Claude,
# 2026-11-30; the readers had left them unopened)
REOPEN = []

layout, forms, problems, seen, used = [], [], [], {}, set()
for k in range(1, 12):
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
            if len(f) == 4 and f[0] in NOTE:
                f[3] += " " + NOTE[f[0]]
            out.append(f)
for vid, pairs in fixes.items():
    for old, _ in pairs:
        if vid in seen and (vid, old) not in used:
            problems.append(f"fix {vid} {old!r} not carried into its layout row")


# Forms rows written before the spelling rules of 2026-12-02 (STATUS.md): the rule respells the word before the forms
# apply, so the row is rewritten to the respelled form, its marks kept (found by proofreader p1)
RESPELL: dict[tuple[str, str], str] = {}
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


for name in ["names-forms.tsv"] + [f"p{k}-{kind}.tsv" for k in range(1, 5) for kind in ("layout", "forms")] + [
        "final-layout.tsv", "final-forms.tsv"]:
    p = HERE / name
    if p.exists():
        over(None, p, "layout" if "layout" in name else "forms")

# the prophet's name, isa1-66-draft-fixes.md §1 item 33: the draft's Esaj- is Esai-, as 1738 and the settled 2 Kings
# and the later fixes found by proofreader p1 (§1 items 34-35, §7 item 2), in the forms rows too
SWAP = [("Esaj", "Esai"), ("deserverunt", "deseruerunt"), ("jus que", "jusque"), ("Phacea", "Phaca"), ("Rasin", "Razin"),
        ("Rasīn", "Razīn"), ("peluibus", "pelvibus"), ("Asotum", "Azotum"), ("Thartan", "Tartan"), ("Thartān", "Tartān"), ("tui alui", "tui alvi"),
        ("Haranem", "Charram"), ("Nesrochi", "Nisrochi")]
for r in layout:
    for a, b in SWAP:
        r[2] = r[2].replace(a, b)
for r in forms:
    for a, b in SWAP:
        r[1] = r[1].replace(a, b)

# every layout row's words must be the draft's
from pipeline import verses  # noqa: E402
draft = (ROOT / "text/draft/ISA.usfm").read_text(encoding="utf-8")
dv = {}
c = v = None
for piece in re.split(r"(\\c \d+|\\v \S+)", draft):
    if piece.startswith("\\c "):
        c, v = piece[3:], None
    elif piece.startswith("\\v "):
        v = piece[3:]
    elif c and v:
        dv[f"Isa.{c}.{v.split('-')[0]}"] = piece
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
    (d / "Isa.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in layout),
                                       encoding="utf-8", newline="\n")
    (d / "Isa.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in forms),
                                      encoding="utf-8", newline="\n")
    print("written")
