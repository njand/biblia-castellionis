"""Merge the verse readers' rows (r1-r22) into data/decisions/Ps.layout.tsv and Ps.forms.tsv.

As Job's merge (`../job1-42-phase2/merge.py`). The draft fixes applied after a reader wrote its rows
(`../ps1-151-draft-fixes.md` §1, §3, §6 and §4's accepted items; §4's others and §5 only once Nathan accepts them, the
flags below) replace the old words in the layout row of their verse. Castellio's ranges (`Ps.102.27-28`,
`Ps.104.7-8`) are one row each, on the draft's `\\v 27-28`; a fix's Apply line names the range's first verse. The
names reader's capital rule (`names.md`, "The capitals") is carried into the layout rows (CAPITALS). Checks: one layout
row per verse, every row's verse in the draft, the words of every layout row the draft's (pipeline.verses.words_of,
case aside), every forms row's word in its verse. Run without --write to check, with --write to write.
"""
import difflib
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT))
SECTION4_ALL = True    # ps1-151-draft-fixes.md §4 items 4, 6-12 (Castellio's own spellings of names): for Nathan
SECTION5 = True        # §5 (1738's words against 1573 and 1750): for Nathan
CAPITALS = True        # names.md's capital rule, with 1573 and the settled books (Claude, 2026-12-03; for Nathan)
SECTION4_ACCEPTED = {1, 2, 3, 5}

text = (ROOT / "data/review/ps1-151-draft-fixes.md").read_text(encoding="utf-8")
sec = {m[1]: m[2] for m in re.finditer(r"\n## (\d)\.(.*?)(?=\n## \d\.|\Z)", text, re.S)}
APPLY = r"\*\*Apply:\*\* `(Ps\.[\d.]+)` la: `([^`]+)` → `([^`]+)`"
fixes = {}


def take(body):
    for m in re.finditer(APPLY, body):
        fixes.setdefault(m[1], []).append((m[2], m[3]))


for s in ("1", "2", "3", "6"):   # §2: the marks dropped (Nathan, option A, 2026-12-03)
    take(sec[s])
for item in re.split(r"\n(?=\d+\. \*\*)", sec["4"]):
    m = re.match(r"(\d+)\. ", item)
    if m and (int(m[1]) in SECTION4_ACCEPTED or SECTION4_ALL):
        take(item)
if SECTION5:
    take(sec["5"])

# names.md's capital rule: (verse, lower-case word in the draft) -> capitalized; Satan is names.md call 2
CAPS = """22.12 basanici; 22.23 israelitica; 42.6 jordanensi; 45.9 ophirio; 48.7 cilicas; 68.8 sinajensis;
68.17 sinajensis; 68.27 judaei; 68.27 nephthalenses; 72.15 arabicum; 78.12 tanensi; 78.43 tanensi; 78.51 chameis;
78.55 israeliticas; 78.68 judaeam; 81.5 aegyptiam; 96.0 davidicum; 98.3 israeliticam; 105.11 chananaeam;
105.23 chamea; 105.27 chamea; 106.22 chamea; 116.3 stygiae; 120.5 cedarianis; 126.1 sionios; 128.5 sionius;
133.3 hermonius; 134.3 sionius; 135.4 jacobeus; 135.11 chananaea; 135.21 sionius; 137.3 sionium; 137.4 jovanum;
151.0 hebraeo; 109.6 satan; 18.10 Cherubo; 99.1 Cherubis"""   # the cherubim lowered: Nathan, 2026-12-03
caps = {}
if CAPITALS:
    for pair in CAPS.split(";"):
        v, w = pair.split()
        caps.setdefault("Ps." + v, []).append(w)

base = lambda vid: vid.split("-")[0]   # Ps.104.7-8 -> Ps.104.7

# the draft's verses
from pipeline import verses  # noqa: E402
draft = (ROOT / "text/draft/PSA.usfm").read_text(encoding="utf-8")
dv, dvid = {}, {}
c = v = None
for piece in re.split(r"(\\c \d+|\\v \S+)", draft):
    if piece.startswith("\\c "):
        c, v = piece[3:], None
    elif piece.startswith("\\v "):
        v = piece[3:]
    elif c and v:
        dv[f"Ps.{c}.{v.split('-')[0]}"] = piece.strip()
        dvid[f"Ps.{c}.{v.split('-')[0]}"] = f"Ps.{c}.{v}"

layout, forms, problems, notes, seen, used = [], [], [], [], {}, set()


def o2w(s):   # a phrase's words, for telling a spacing fix from a word split (*aut,(ut* from *nequid*)
    return verses.words_of(s)


def unmark(t):
    """Castellio's G. … H. marks dropped, as §2 did to the draft (Nathan, option A)."""
    t = re.sub(r"(\. )G[.,] (\w)", lambda m: m.group(1) + m.group(2).upper(), t)
    t = re.sub(r"(^|\s)G[.,] ", r"\1", t)
    t = re.sub(r"[,.]?\s*H\.$", ".", t)
    t = re.sub(r"\s+H\.\s+", " ", t)
    t = re.sub(r"(\w)\.H\.", r"\1.", t)
    return t


def carry(vid, t):
    """The draft fixes and capitals for verse vid carried into a layout row's text t."""
    if re.search(r"(^|\s)G[.,] ", t):
        t = unmark(t)
    for old, new in fixes.get(base(vid), []):
        o, n = old.split(), new.split()
        if old in t:
            t = t.replace(old, new)
            used.add((base(vid), old))
            continue
        flat = re.sub(r"\s+", " ", re.sub(r"\\+(q\d|m|b)\b", " ", t))
        joined = old.replace(" ", "")
        if new in flat or (joined == new.replace(" ", "") and o2w(old) == o2w(new)
                           and joined in flat.replace(" ", "")):
            used.add((base(vid), old))   # the row has the new words already (a line break where the fix sets a space)
            continue
        if len(o) != len(n):
            # the changed words alone (a line break may stand elsewhere in the phrase: 56:11 *metuam, \\q2 nequid*)
            sm = difflib.SequenceMatcher(None, o, n)
            done = False
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    continue
                a, b = " ".join(o[i1:i2]), " ".join(n[j1:j2])
                if a and re.search(r"(?<!\w)" + re.escape(a) + r"(?!\w)", t):
                    t = re.sub(r"(?<!\w)" + re.escape(a) + r"(?!\w)", b, t, count=1)
                    done = True
            if done or new in t:
                used.add((base(vid), old))
            else:
                problems.append(f"fix {vid} {old!r}: not in its row")
            continue
        for a, b in [(a, b) for a, b in zip(o, n) if a != b]:
            a, b = a.strip(".,:;?!"), b.strip(".,:;?!")
            for a2, b2 in ((a, b), (a[:1].upper() + a[1:], b[:1].upper() + b[1:])):
                if re.search(r"(?<!\w)" + re.escape(a2) + r"(?!\w)", t):
                    t = re.sub(r"(?<!\w)" + re.escape(a2) + r"(?!\w)", b2, t)
                    used.add((base(vid), old))
                elif re.search(r"(?<!\w)" + re.escape(b2) + r"(?!\w)", t):
                    used.add((base(vid), old))
    for w in caps.get(base(vid), []):
        # a lower-case entry is capitalized; a capitalized one (the cherubim) is lowered
        W = w.lower() if w[:1].isupper() else w[:1].upper() + w[1:]
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", t):
            t = re.sub(r"(?<!\w)" + re.escape(w) + r"(?!\w)", W, t, count=1)
            used.add((base(vid), "cap " + w))
        elif re.search(r"(?<!\w)" + re.escape(W) + r"(?!\w)", t):
            used.add((base(vid), "cap " + w))
    return t


for k in range(1, 23):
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
                if base(f[0]) in seen:
                    problems.append(f"{p.name}: {f[0]} also in {seen[base(f[0])]}")
                seen[base(f[0])] = p.name
                f[2] = re.sub(r"(?<!\\)\\(q\d|m\b|b\b)", r"\\\\\1", f[2])
                f[2] = carry(f[0], f[2])
            elif len(f) != 3:
                problems.append(f"{p.name}: {len(f)} fields: {line[:60]}")
                continue
            out.append(f)

# a fix or a capital in a verse no reader wrote a row for (a title left as printed): a row from the draft, marks '-'
for vid in sorted(set(fixes) | set(caps)):
    if vid in seen or vid not in dv or not caps.get(vid):   # a fix alone is in the draft already: no row needed
        continue
    t = re.sub(r"\\[a-z]+\d?\*?", " ", dv[vid])
    t = re.sub(r"\s+", " ", t).strip()
    t2 = carry(vid, t)
    if t2 != t or caps.get(vid):
        if not vid.endswith(".0"):
            problems.append(f"{vid}: a capital or fix but no reader's row (not a title)")
            continue
        layout.append([dvid[vid], "-", t2, "the title as the draft has it, with the names reader's capital rule "
                       "(`names.md`) (Claude, 2026-12-03)"])
        seen[vid] = "claude"
        notes.append(f"{vid}: row added for a capital")

for vid, pairs in fixes.items():
    for old, _ in pairs:
        if vid in seen and (vid, old) not in used:
            problems.append(f"fix {vid} {old!r} not carried into its layout row")
for vid, ws in caps.items():
    for w in ws:
        if (vid, "cap " + w) not in used:
            problems.append(f"capital {vid} {w!r} not carried into a layout row")


def bare(w):   # a form without macrons, æ as ae, lower case: the word it decides
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("Æ", "Ae").replace("œ", "oe"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower()


def over(path, kind):
    """Rows of a later pass over the readers': a layout row by verse, a form by (verse, word)."""
    global layout, forms
    new = [l.split("\t") for l in path.read_text(encoding="utf-8-sig").splitlines()[1:] if l.strip()]
    n = 4 if kind == "layout" else 3
    problems.extend(f"{path.name}: {len(r)} fields: {r[0]}" for r in new if len(r) != n)
    if kind == "layout":
        ids = {base(r[0]) for r in new}
        layout = [r for r in layout if base(r[0]) not in ids] + new
    else:
        keys = {(base(r[0]), bare(r[1])) for r in new}
        forms = [r for r in forms if (base(r[0]), bare(r[1])) not in keys] + new
    print(path.name, len(new), kind, "rows")


for name in ["names-forms.tsv"] + [f"p{k}-{t}.tsv" for k in range(1, 5) for t in ("layout", "forms")] + ["claude-forms.tsv",
             "final-layout.tsv", "final-forms.tsv"]:
    p = HERE / name
    if p.exists():
        over(p, "layout" if "layout" in name else "forms")

# every layout row's words must be the draft's
for r in layout:
    b = base(r[0])
    if b not in dv:
        problems.append(f"{r[0]}: no such verse in the draft")
        continue
    if dvid[b] != r[0]:
        problems.append(f"{r[0]}: the draft numbers it {dvid[b]}")
    a = [w.lower() for w in verses.words_of(re.sub(r"\\\\q\d|\\\\m|\\\\b", " ", r[2]))]
    d = [w.lower() for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", dv[b]))]
    if a != d:
        problems.append(f"{r[0]}: words differ from the draft")
# every forms row's word in its verse (a form waiting on a fix not yet accepted is held back)
dwords = {k: {bare(w) for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", t))} for k, t in dv.items()}
# and the preview's words (the approved spelling rules: *collustra* -> *conlūstrā*)
c = v = None
for piece in re.split(r"(\\c \d+|\\v \S+)", (ROOT / "text/draft/PSA.preview.usfm").read_text(encoding="utf-8")):
    if piece.startswith("\\c "):
        c, v = piece[3:], None
    elif piece.startswith("\\v "):
        v = piece[3:].split("-")[0]
    elif c and v and f"Ps.{c}.{v}" in dwords:
        dwords[f"Ps.{c}.{v}"] |= {bare(w) for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", piece))}
# how often each word stands in its verse (draft or preview, whichever has more), for the `#N` suffixes
from collections import Counter  # noqa: E402
counts = {k: Counter(bare(w) for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", t))) for k, t in dv.items()}
c = v = None
for piece in re.split(r"(\\c \d+|\\v \S+)", (ROOT / "text/draft/PSA.preview.usfm").read_text(encoding="utf-8")):
    if piece.startswith("\\c "):
        c, v = piece[3:], None
    elif piece.startswith("\\v "):
        v = piece[3:].split("-")[0]
    elif c and v and f"Ps.{c}.{v}" in counts:
        for w, n in Counter(bare(w) for w in verses.words_of(re.sub(r"\\[a-z]+\d?\*?", " ", piece))).items():
            counts[f"Ps.{c}.{v}"][w] = max(counts[f"Ps.{c}.{v}"][w], n)
kept = []
for r in forms:
    vid, _, nth = r[0].partition("#")
    vid = base(vid)
    if vid in dwords and bare(r[1]) not in dwords[vid]:
        notes.append(f"held back: {r[0]} {r[1]} (not in the draft's verse)")
        continue
    # `#N` is the Nth copy of the word in its verse (verses.load_forms); some readers wrote it for "my Nth row in this
    # verse" (p2.md): where the word stands fewer than N times, the suffix goes
    if nth and vid in counts and counts[vid][bare(r[1])] < int(nth):
        notes.append(f"suffix dropped: {r[0]} {r[1]} (the word stands {counts[vid][bare(r[1])]}× in the verse)")
        r = [r[0].split("#")[0]] + r[1:]
    kept.append(r)
# after the suffixes go, a later row for the same verse and word replaces an earlier one
seenf, dedup = {}, []
for r in kept:
    seenf[(r[0], bare(r[1]))] = len(dedup)
    dedup.append(r)
kept = [r for i, r in enumerate(dedup) if seenf[(r[0], bare(r[1]))] == i]
forms = kept
missing = sorted(set(dv) - {base(r[0]) for r in layout}, key=lambda x: tuple(map(int, x.split(".")[1:])))
if missing:
    print("verses with no layout row:", len(missing), " ".join(missing[:30]))
key = lambda r: tuple(int(x) for x in base(r[0].split("#")[0]).split(".")[1:])
layout.sort(key=key)
forms.sort(key=key)
print("\n".join(notes))
print("\n".join(problems) or "no problems")
print(len(layout), "layout rows;", len(forms), "forms rows; fixes and capitals carried:", len(used))
if "--write" in sys.argv and not problems:
    d = ROOT / "data/decisions"
    (d / "Ps.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in layout),
                                      encoding="utf-8", newline="\n")
    (d / "Ps.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in forms),
                                     encoding="utf-8", newline="\n")
    print("written")
