"""Merge the readers' rows into data/witnesses/read-1738/Ps1-150.tsv and .corrections.tsv; check coverage.

Twenty-four readers, three leaves each (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Ps1-150.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# The vote often set a column's rows out of page order (a column's tail before its head, column 1 before column 0,
# footnotes among the text); the readers wrote every row in page order, and some moved a row's place (a line the vote
# gave the wrong column or line number): the check here is that the readers' rows run in page order, and every place
# change is listed. Rows given a new place by Claude: row -> (leaf, column, line)
# Pages where a book's title runs across the page, below the column pair that ends the book before (rows after it go
# back to column 0): Books II–V (Psalms 42, 73, 90, 107)
BOOKS = {665, 680, 690, 698}
# Rows the vote numbered out of page order within a column (the readers kept the vote's number): Psalm 6's title
# (648 col. 1, numbered 79–80 by the vote, above the drop-capital line 72)
LINES = {133}
PLACE = {
    # 655's note m) (on 22:13 *basanici*), which reader 03 kept at the vote's place (col. 1 line 54, the place of row 748)
    747: ("655", "1", "900"),
}
# Claude's corrections after reading the readers' doubtful places on the page (ps1-150-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES = {
    # 10:3 (650 col. 0 line 52): a faint thin closing parenthesis after *arrogantia,* (checker 1, 5×; seen by Claude
    # on its zoom, 2026-12-02), closing *(qua est arrogantia,)* opened on the line before
    290: ("gantia, non solum Deo non studet,", "gantia,) non solum Deo non studet,"),
    # 657's note s) (on 29:3): a comma with its tail (checker 1, check-1.md)
    1069: ("% s) hoc est tonitru.", "% s) hoc est tonitru,"),
    # 37:38 (663 col. 1 line 58): a point with no tail after *exitium* (checker 1; seen by Claude on its zoom)
    1482: ("que impiorum exitus exitium,", "que impiorum exitus exitium."),
    # 74:17 (681 col. 1): a semicolon, the point above the comma (checker 1, check-1.md)
    3094: ("terrarum statuisti terminos: æsta-", "terrarum statuisti terminos; æsta-"),
    # 66:4 (676 col. 0 line 13): a comma with a clear tail after *cantabit*, the same shape as the comma after
    # *opera,* below it (seen by Claude at 5×, 2026-12-02, checking the Selahs the KJV has and 1738 lacks)
    2600: ("um nomen cantabit. #5 Adeste, con-", "um nomen cantabit, #5 Adeste, con-"),
    # 119:149 (707 col. 0 line 28): *Vocem*: the third letter is round with the c's top and a blot below it (checker
    # 3 at 4–10×; seen by Claude on its zoom); 1738 sets a long ſ inside a word, never a round s, so it is a c
    5420: ("ditandis. #149 Vosem meam exaudi", "ditandis. #149 Vocem meam exaudi"),
    # 145:13 (715 col. 1 line 104): a colon, the lower point round on the baseline with no tail (checker 3, 7–8×)
    6108: ("est omnium sæculorum; imperi-", "est omnium sæculorum: imperi-"),
    # Found in phase 2 (`../ps1-151-phase2/STATUS.md`, `fsweep-*.md`; `../ps-orig-fixes.md`), 2026-12-03: a long ſ
    # read as f (no bar right of the stem, against a barred f near it), each seen on the page by a verse reader or a
    # sweeper and again by a second: 22:21, 26:11 *adſere*, 34:22 *Adſeret*, 78:45 *inſecta*, 119:88 *conſer-*,
    # 142:5 *ſortem*, 144:10 *adſeras*
    790: ("nis: adfere me a cornibus monoce-", "nis: adsere me a cornibus monoce-"),
    940: ("gero innocenter, adfere me, et", "gero innocenter, adsere me, et"),
    1285: ("storum inimici. #23 Adferet suorum", "storum inimici. #23 Adseret suorum"),
    3332: ("serat eis et infecta, quæ eos con-", "serat eis et insecta, quæ eos con-"),
    5297: ("desero. #88 Pro tua clementia confer-", "desero. #88 Pro tua clementia conser-"),
    5989: ("ciam, te meam adpello fortem in", "ciam, te meam adpello sortem in"),
    6060: ("dem tuum a noxio adferas gladio.", "dem tuum a noxio adseras gladio."),
    # 72:14 (680 col. 0 line 4): *eo-*, the e's bar faint (seen by Claude at 5×; ps1-151-draft-fixes.md §1.10)
    2968: ("fraude et iniuria vindicando, et co-", "fraude et iniuria vindicando, et eo-"),
    # 114:1 (702 col. 0 line 19): *iacobea*, a dotted i at x-height beside the capitals of *Iudæi*, *Israelitæ*
    # (verse reader r17, zoomed)
    4961: ("quum Iacobea domus emi-", "quum iacobea domus emi-"),
    # 32:8 (660 col. 0 line 26): a comma, its tail curving below the baseline (proofreader p1, zoomed; r4's doubt)
    1176: ("dum, ostendam. vobis oculo meo", "dum, ostendam, vobis oculo meo"),
    # 77:8 (682 col. 1 line 55): *ſieruntne* by sense, the page undecided (Nathan, 2026-12-03; ps-orig-fixes.md 13)
    3194: ("fieruntne eius promissa in omnia", "sieruntne eius promissa in omnia"),
}
# the same for rows a reader added: (leaf, column, line) -> (reader's text, text as corrected)
ADDED = {
}

out, corr, seen, problems, moved = [], [], set(), [], []
here = (0, 0, 0)
for k in range(1, 25):
    p = HERE / f"reader-{k:02d}.tsv"
    if not p.exists():
        problems.append(f"missing reader-{k:02d}")
        continue
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    for i, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        f = line.split("	")
        if len(f) != 5:
            problems.append(f"{p.name}:{i}: {len(f)} fields: {line[:60]}")
            continue
        row, leaf, col, ln, text = f
        if row != "+" and int(row) in PLACE:
            leaf, col, ln = PLACE.pop(int(row))
        if row != "+" and int(row) in FIXES:
            was, now = FIXES.pop(int(row))
            if text != was:
                problems.append(f"fix {row}: reader has {text!r}")
            text = now
        if row == "+" and (leaf, col, ln) in ADDED:
            was, now = ADDED.pop((leaf, col, ln))
            if text != was:
                problems.append(f"added fix {leaf}/{col}/{ln}: reader has {text!r}")
            text = now
        out.append((leaf, col, ln, text))
        place = (int(leaf), int(col), int(ln))
        if text.startswith("%") and int(ln) < 900:  # a note or catchword at the vote's place (it follows its column)
            pass
        elif place[0] in BOOKS and place[:2] == (here[0], 0) and here[1] == 1:  # the lower half of a book's first page
            pass
        elif row != "+" and int(row) in LINES:
            pass
        elif int(ln) < 900:  # text lines in page order (added lines and notes, 900 up, follow their column)
            if place[:2] < here[:2] or (place[:2] == here[:2] and place[2] <= here[2] and here[2] < 900):
                problems.append(f"{p.name}:{i}: {place} after {here}")
        elif place[:2] < here[:2]:
            problems.append(f"{p.name}:{i}: {place} after {here}")
        if not text.startswith("%") or int(ln) >= 900:
            here = place
        if row == "+":
            corr.append((f"{last}+", "", text))
        else:
            n = int(row)
            if n in seen:
                problems.append(f"{p.name}: row {n} twice")
            seen.add(n)
            last = n
            v = vrows[n]
            if (v[0], v[1], v[2]) != (leaf, col, ln) and not text.startswith("%"):
                moved.append(f"{n} {'/'.join(v[:3])}->{leaf}/{col}/{ln}")
            if v[3] != text:
                corr.append((str(n), v[3], text))
if FIXES or ADDED:
    problems.append(f"fixes not used: {sorted(FIXES)} {sorted(ADDED)}")
removed = sorted(set(vrows) - seen)
for n in removed:
    corr.append((f"{n}-", vrows[n][3], ""))
print("rows given a new place:", len(moved), "; ".join(moved[:8]), "…" if len(moved) > 8 else "")
print("removed rows:", ", ".join(map(str, removed)))
places = [(a, b, c) for a, b, c, _ in out]
dup = {p for p in places if places.count(p) > 1}
if dup:
    problems.append(f"duplicate places {sorted(dup)[:10]}")
chapters = [t for *_, t in out if t.startswith("\\c ")]
print("chapters:", " ".join(c[3:] for c in chapters))
print("\n".join(problems) or "no problems")
print(len(out), "rows;", sum(1 for c in corr if c[0].isdigit()), "changed;",
      sum(1 for c in corr if c[0].endswith("+")), "added;", len(removed), "removed")
if "--write" in sys.argv and not problems:
    d = ROOT / "data/witnesses/read-1738"
    (d / "Ps1-150.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "Ps1-150.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
