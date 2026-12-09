"""Merge the readers' rows into data/witnesses/read-1738/Dan1-14.tsv and .corrections.tsv; check coverage.

Readers 1-8 read leaves 999-1020 against Dan1-14.voted.tsv; reader 9 read leaf 1021 against Dan14.voted.tsv
(its row numbers are that file's, so its corrections are listed as `L1021:<row>`). Run with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
D = ROOT / "data/witnesses/read-1738"
def load(name):
    return {n: l.split("\t") for n, l in enumerate((D / name).read_text(encoding="utf-8").splitlines(), 1) if n > 1}
vrows, v14 = load("Dan1-14.voted.tsv"), load("Dan14.voted.tsv")
FIXES: dict[int, tuple[str, str]] = {}
out, corr, seen, problems = [], [], set(), []
last = 1
for k in range(1, 10):
    p = HERE / f"reader-{k:02d}.tsv"
    if not p.exists():
        problems.append(f"missing {p.name}"); continue
    src = v14 if k == 9 else vrows
    lines = p.read_text(encoding="utf-8-sig").splitlines()
    if lines[0].split("\t") != ["row", "leaf", "column", "line", "text"]:
        problems.append(f"{p.name}: header")
    for i, line in enumerate(lines[1:], 2):
        if not line.strip(): continue
        f = line.split("\t")
        if len(f) != 5:
            problems.append(f"{p.name}:{i}: {len(f)} fields"); continue
        row, leaf, col, ln, text = f
        out.append((leaf, col, ln, text))
        tag = (lambda n: f"L1021:{n}") if k == 9 else str
        if row == "+":
            corr.append((f"{last}+", "", text)); continue
        n = int(row)
        if n not in src:
            problems.append(f"{p.name}:{i}: row {n} not in the vote"); continue
        key = (k == 9, n)
        if key in seen: problems.append(f"{p.name}: row {n} twice")
        seen.add(key)
        if k != 9: last = max(last, n)
        if src[n][3] != text: corr.append((tag(n), src[n][3], text))
removed = sorted(n for n in vrows if (False, n) not in seen)
for n in removed: corr.append((f"{n}-", vrows[n][3], ""))
places = [(a, b, c) for a, b, c, _ in out]
dup = {p for p in places if places.count(p) > 1}
if dup: problems.append(f"duplicate places {sorted(dup)[:10]}")
chapters = [t[3:] for *_, t in out if t.startswith("\\c ")]
print("chapters:", " ".join(chapters))
if chapters != [str(i) for i in range(1, 15)]: problems.append("chapters are not 1..14 in order")
print("removed:", len(removed), removed[:40])
print("\n".join(problems) or "no problems")
print(len(out), "rows;", sum(1 for c in corr if c[0][0].isdigit() or c[0].startswith("L")), "listed corrections")
if "--write" in sys.argv and not problems:
    (D / "Dan1-14.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out), encoding="utf-8", newline="\n")
    (D / "Dan1-14.corrections.tsv").write_text("row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in corr), encoding="utf-8", newline="\n")
    print("written")
