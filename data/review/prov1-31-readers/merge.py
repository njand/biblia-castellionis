"""Merge the readers' rows into data/witnesses/read-1738/Prov1-31.tsv and .corrections.tsv; check coverage.

Eight readers, three leaves each (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Prov1-31.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# % rows the readers put out of the vote's order (a leaf's footnotes gathered after col. 1):
MOVED = {125, 126, 397, 443, 493, 986, 1093, *range(1137, 1145), *range(1310, 1316), 1474, 1475, 1561, 1767, *range(1954, 1958)}
# Claude's corrections after reading the readers' doubtful places on the page (prov1-31-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES: dict[int, tuple[str, str]] = {
    # 4:27 (720 col. 1 line 97): a comma, its tail dropping below the line as *flecte,*'s in the row above, unlike the
    # round point of *G.* beside it (4×; Claude 2026-12-01)
    259: ("des tuos a maleficio. #28 G. L. Dex-", "des tuos a maleficio, #28 G. L. Dex-"),
    # 2:7 (719 col. 0 line 36): *reſeruat*, a long s with no crossbar to the right (6×), as 1573 prints it (canvas 426);
    # found by Claude's phase-2 sweep of the read lines' f-words with u/v folded (2026-12-02)
    94: ("probis profectum referuat, prote-", "probis profectum reseruat, prote-"),
    601: ("#1 FIlius sapiens patrem exhila-", "FIlius sapiens patrem exhila-"),   # 10:1: its #1 moves to the heading (INSERT)
}
# the same for rows a reader added: (leaf, column, line) -> (reader's text, text as corrected)
ADDED: dict[tuple[str, str, str], tuple[str, str]] = {}
# rows Claude inserts before a reader's row: row -> (leaf, column, line, text)
INSERT: dict[int, tuple[str, str, str, str]] = {
    # 10:1 (724 col. 1 line 67): *Solomonis sententiæ.*, set in italic under *CAPVT X.* where 1738's summaries stand, so
    # reader 03 took it for one and left it out; it is Castellio's 10:1a (Hebrew מִשְׁלֵי שְׁלֹמֹה, KJV "The proverbs
    # of Solomon"), printed in the text of 1554 (which has no chapter summaries) and 1573 (found by notes reader A;
    # seen by Claude at 2.5×, 2026-12-02). The margin's 1 stands beside *FIlius*: the verse begins at the heading
    601: ("724", "1", "67", "#1 Solomonis sententiæ."),
}

out, corr, seen, problems = [], [], set(), []
last = 1
for k in range(1, 9):
    p = HERE / f"reader-{k:02d}.tsv"
    if not p.exists():
        problems.append(f"missing reader-{k:02d}")
        continue
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    for i, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != 5:
            problems.append(f"{p.name}:{i}: {len(f)} fields: {line[:60]}")
            continue
        row, leaf, col, ln, text = f
        if row != "+" and int(row) in INSERT:
            extra = INSERT.pop(int(row))
            out.append(extra)
            corr.append((f"{last}+", "", extra[3]))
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
        if row == "+":
            corr.append((f"{last}+", "", text))
        else:
            n = int(row)
            if n in seen:
                problems.append(f"{p.name}: row {n} twice")
            if n < last and n not in MOVED:
                problems.append(f"{p.name}: row {n} after {last}")
            seen.add(n)
            last = max(last, n)
            v = vrows[n]
            if (v[0], v[1], v[2]) != (leaf, col, ln) and not text.startswith("%") and n not in MOVED:
                problems.append(f"{p.name}: row {n} place {v[:3]} -> {(leaf, col, ln)}")
            if v[3] != text:
                corr.append((str(n), v[3], text))
if FIXES or ADDED or INSERT:
    problems.append(f"fixes not used: {sorted(FIXES)} {sorted(ADDED)} {sorted(INSERT)}")
removed = sorted(set(vrows) - seen)
for n in removed:
    corr.append((f"{n}-", vrows[n][3], ""))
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
    (d / "Prov1-31.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "Prov1-31.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
