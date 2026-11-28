"""Merge the readers' rows into data/witnesses/read-1738/1Chr1-29.tsv and .corrections.tsv; check coverage.

Ten readers, three leaves each (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\nathanjamesanderson\Documents\biblia-castellionis")
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/1Chr1-29.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
MOVED = {1396}   # reader 05: *sit.* (end of 475 col. 1, *incus-/sit.*) voted as col. 0
# Claude's corrections after reading the readers' doubtful places on the page (1chr1-29-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES = {
    138: ("Postea congressus Hesron cum Ma-", "#21 Postea congressus Hesron cum Ma-"),      # 2:21: the numeral's line
    139: ("chiris patris Galaadi filia, #21 quam", "chiris patris Galaadi filia, quam"),   # opens mid-word (checks 2)
    509: ("#6 Buquis Ozim. Ozis Zaraiam. #7 Za-", "#6 Buquis Ozim. Ozis Zaraiam. Za-"),     # 6:7 beside the wide-space
    510: ("raias Meraiothum. Meraiothus", "raias Meraiothum. #7 Meraiothus"),              # start (checks 6)
    695: ("Bela, Becher et Iadiael. #7 Belæ filii", "Bela, Becher et ladiael. #7 Belæ filii"),   # lowercase l printed
    1166: ("Ira, Iccis filius, Thecuanus, #28 Abie-", "#28 Ira, Iccis filius, Thecuanus, Abie-"),  # 11:28 (checks 15)
    1458: ("#3 set:) omnes Israelitas Hieroso-", "set:) #3 omnes Israelitas Hieroso-"),  # 15:3: the numeral's
    # line opens mid-word (*elegis-/set:)*); its start is *omnes*, after the stop (the KJV's too; aligner 2)
    1979: ("gigantibus prognati, a Dauide Da-", "gigantibus prognati, a Danide Da-"),     # turned u printed (checks 29)
}
# rows placed by Claude after the checks: footnote c) is printed under 484 col. 0 but called in col. 1 (24:23),
# so it follows col. 1's text, as reader 09 placed f) and g) on leaf 486 (checks 32)
REPLACE = {("484", "0", "900"): ("484", "1", "900"), ("484", "1", "900"): ("484", "1", "901")}

out, corr, seen, problems = [], [], set(), []
last = 1
for k in range(1, 11):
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
        if row != "+" and int(row) in FIXES:
            was, now = FIXES.pop(int(row))
            if text != was:
                problems.append(f"fix {row}: reader has {text!r}")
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
            last = n
            v = vrows[n]
            if (v[0], v[1], v[2]) != (leaf, col, ln) and not text.startswith("%") and n not in MOVED:
                problems.append(f"{p.name}: row {n} place {v[:3]} -> {(leaf, col, ln)}")
            if v[3] != text:
                corr.append((str(n), v[3], text))
out = [(*REPLACE.get((a, b, c), (a, b, c)), t) for a, b, c, t in out]
i = next(i for i, r in enumerate(out) if r[3].startswith("% c) hic veterem"))
fn = out.pop(i)
j = next(i for i, r in enumerate(out) if r[3].startswith("Solomothi Iahathus"))
out.insert(j + 1, fn)
if FIXES:
    problems.append(f"fixes not used: {sorted(FIXES)}")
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
    (d / "1Chr1-29.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "1Chr1-29.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
