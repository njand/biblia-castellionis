"""Merge the readers' rows into data/witnesses/read-1738/Ezek1-48.tsv and .corrections.tsv; check coverage.

Nineteen readers (BRIEF.md): 18 by three leaves on the voted rows, reader 19 the last Ezekiel text on leaf 999
(no voted rows). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Ezek1-48.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# Claude's corrections (row -> (reader's text, text as corrected)):
FIXES: dict[int, tuple[str, str]] = {
    # 35:1 (982 col. 0 line 20): reader 13 wrote the words without the verse mark; 35:2's #2 follows on the next line,
    # and versifier 03 found the draft lacked verse 1. Claude 2026-12-08
    3496: ("ITem his me verbis adfatus est", "#1 ITem his me verbis adfatus est"),
    # 29:21 (976 col. 0 lines 4–5; zoom 2x, 2026-12-08, after audit 11): the line begins pti (the p, the end of 1738's
    # *Aegypti*, stands at the line's start and the reader lost it); and the page sets rint,inquit tight, no space
    # after the comma, as the rule keeps. Claude 2026-12-08
    2920: ("ti terram, quod mihi opus fece-", "pti terram, quod mihi opus fece-"),
    2921: ("rint, inquit Dominus Ioua. #21 Tunc", "rint,inquit Dominus Ioua. #21 Tunc"),
    # 11:6 (954 col. 0 line 4): the margin's 6 stands on this line (audit 04); the verse mark had been left out, and the
    # draft lacked verse 6 (versifier 01 had worked round it with a split, now removed). Claude 2026-12-08
    824: ("gitata noui,) vt multos in ista vrbe", "gitata noui,) #6 vt multos in ista vrbe"),
    # 11:... (953 col. 1 lines 88 and 97): re-audit of 952–953 at 3x and 6x: the page prints conſilum (the ſi ligature, then
    # lum, one i), and a semicolon after esset. Claude 2026-12-08
    816: ("consilium ineunt, #3 qui dicunt:", "consilum ineunt, #3 qui dicunt:"),
    819: ("me Iouæ spiritus illapsus esset: dic:", "me Iouæ spiritus illapsus esset; dic:"),
    # 29:5, 30:5, 30:11 (975 col. 0 line 53; 976 col. 0 lines 40 and 61): audit 11 (4x) and page check 03 (10x, 14x): no
    # diaeresis on aeriisque; the mark after Libyes has a short tail (a comma); the f of fui has no right crossbar, a long
    # s (sui; the sense agrees). Claude 2026-12-08
    2856: ("stribus bestiis, aëriisque volucribus", "stribus bestiis, aeriisque volucribus"),
    2933: ("Libyes.Lydii, plebs omnis et Cobii,", "Libyes,Lydii, plebs omnis et Cobii,"),
    2954: ("gem. #11 Is, vnaque fui mortalium", "gem. #11 Is, vnaque sui mortalium"),
    # Audits 16 and 08b (zoomed, 3x-8x), 2026-12-08: stops and one word read on the page by the auditors, applied on two
    # independent readings (reader plus zoomed auditor disagree; auditor's reading taken). Claude
    4287: ("tium. #9 Parietis autem, qui erat", "tium, #9 Parietis autem, qui erat"),
    4420: ("templum vndique dimensus est.", "templum vndique dimensus est,"),
    4418: ("templi dimensione, eduxi me ver-", "templi dimensione, eduxit me ver-"),
    2078: ("que contemti sunt: in medio tui", "que contemti sunt; in medio tui"),
    2230: ("sinos coles, equinamque genitu-", "sininos coles, equinamque genitu-"),
    2195: ("Assyriis, quos adamasset: #10 qui eius", "Assyriis, quos adamasset; #10 qui eius"),
    # Phase 2 proofreaders and notes reader (p1-p4, 2026-12-08), accepted by Nathan ("Apply your recommendations"): reading corrections
    # that change the printed text (split words, catchwords read into the text, long s read as f, a filled c read as e, a ct ligature); each seen
    # on the page by the proofreader named in ezek1-48-draft-fixes.md, and 1573 agrees. Claude
    359: ('bi caput et mentum, ac, sumta truti', 'bi caput et mentum, ac, sumta truti-'),
    538: ('risarma, domi pestis atque fames:', 'ris arma, domi pestis atque fames:'),
    1196: ('moEs arboribus, quæ sunt in arbo', 'moEs arboribus, quæ sunt in arbo-'),
    1330: ('facis. #32 Neque vero meretricis fi-', 'facis. #32 Neque vero meretricis si-'),
    1395: ('res, infontes reddideris. #52 Ergo tu', 'res, insontes reddideris. #52 Ergo tu'),
    1865: ('litu-', '% litu-'),
    1961: ('gla.', '% gla.'),
    2775: ('lusque cherubus es, qui a me in fa-', 'lusque cherubus es, qui a me in sa-'),
    3628: ('atque terras dissipati. #20 Illi vero,', 'atque terras dissipaui. #20 Illi vero,'),
    4035: ('specu, #28 efficiamque, vt sciant,', 'spectu, #28 efficiamque, vt sciant,'),
    4279: ('eircuitus:quod ædis ambitus quanto', 'circuitus:quod ædis ambitus quanto'),
    4677: ('nium fortiemini, excipietis', 'nium sortiemini, excipietis'),
}
out, corr, seen, problems, moved_places, order_warn = [], [], set(), [], 0, []
last = 1
for k in range(1, 20):
    p = HERE / f"reader-{k:02d}.tsv"
    if not p.exists():
        problems.append(f"missing reader-{k:02d}")
        continue
    if (HERE / f"reader-{k:02d}.partial.tsv").exists():
        problems.append(f"partial left for reader {k:02d}")
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    if lines[0].split("\t") != ["row", "leaf", "column", "line", "text"]:
        problems.append(f"{p.name}: header {lines[0]!r}")
    for i, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != 5:
            problems.append(f"{p.name}:{i}: {len(f)} fields: {line[:60]}")
            continue
        row, leaf, col, ln, text = f
        if row != "+" and int(row) in FIXES:
            was, now = FIXES.pop(int(row))
            if text != was:
                problems.append(f"fix {row}: reader has {text!r}")
            text = now
        out.append((leaf, col, ln, text))
        if row == "+":
            corr.append((f"{last}+", "", text))
            continue
        n = int(row)
        if n not in vrows:
            problems.append(f"{p.name}:{i}: row {n} not in the vote")
            continue
        if n in seen:
            problems.append(f"{p.name}: row {n} twice")
        if n < last and not text.startswith("%"):
            order_warn.append(f"{p.name}: row {n} after {last}")
        seen.add(n)
        last = max(last, n)
        v = vrows[n]
        if (v[0], v[1], v[2]) != (leaf, col, ln):
            moved_places += 1
        if v[3] != text:
            corr.append((str(n), v[3], text))
# rows 2-32 are Baruch 5's end (leaf 945), removed on purpose
removed = sorted(set(vrows) - seen)
for n in removed:
    corr.append((f"{n}-", vrows[n][3], ""))
rem_txt = [n for n in removed if not (2 <= n <= 32)]
print("removed:", len(removed), "(rows 2-32 are Baruch)" if all(2 <= n <= 32 for n in range(2, 33) if n in removed) else "")
print("removed rows beyond Baruch:", ", ".join(map(str, rem_txt)))
places = [(a, b, c) for a, b, c, _ in out]
dup = {p for p in places if places.count(p) > 1}
if dup:
    problems.append(f"duplicate places {sorted(dup)[:10]}")
chapters = [t for *_, t in out if t.startswith("\c ")]
print("chapters:", " ".join(c[3:] for c in chapters))
exp = [str(i) for i in range(1, 49)]
if [c[3:] for c in chapters] != exp:
    problems.append("chapters are not 1..48 in order")
print("rows whose leaf/column/line label differs from the vote:", moved_places)
print("non-% rows out of vote order:", len(order_warn), order_warn[:8])
print("\n".join(problems) or "no problems")
print(len(out), "rows;", sum(1 for c in corr if c[0].isdigit()), "changed;",
      sum(1 for c in corr if c[0].endswith("+")), "added;", len(removed), "removed")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/witnesses/read-1738"
    (d / "Ezek1-48.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                      encoding="utf-8", newline="\n")
    (d / "Ezek1-48.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
