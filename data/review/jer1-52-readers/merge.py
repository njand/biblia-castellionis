"""Merge the readers' rows into data/witnesses/read-1738/Jer1-52.tsv and .corrections.tsv; check coverage.

Twenty readers, three leaves each (the last one and a half) (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Jer1-52.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# % rows the readers put out of the vote's order (a leaf's footnotes gathered after col. 1):
MOVED = {43, 133, 134, 135, 316, 317, 503, 504, 505, 594, 645, 693, 884, 1078, 1079, 1212, 1265, 1407, 1455, 1456, 1457, 1594, 1641, 1642, 1688, 1740, 1831, 1882, 1993, 2121, 2165, 2217, 2218, 2791, 2400, 2502, 3266, 3362, 2954, 2984, 2985, 4214, 3720, 4503, 4595, 4644, 4686, 4832, 5456, 4877, 4878, 4879}
# Claude's corrections after reading the readers' doubtful places on the page (jer1-52-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES: dict[int, tuple[str, str]] = {
    # 31:27–28 (906 col. 1 lines 78, 82; zoom 8×): long s, the nub on the left of the stem only, as *exstruendis* two
    # lines above; *profi-* (line 70) shows the f's crossbar both sides. The sense (KJV *sow*, *plant*) agrees. Claude 2026-12-05
    3102: ("mine conferam. #28 Ac quemadmo-", "mine conseram. #28 Ac quemadmo-"),
    3106: ("ferendis inuigilabo, inquit Ioua.", "serendis inuigilabo, inquit Ioua."),
    # 50:31 (928 col. 0 line 9; zoom 6×): the letter after *superb* closes its eye at the top, a worn *e*, not a *c*
    # (reader 19 read *superbc*); the vocative *o superbe* (1750, KJV *O thou most proud*). Claude 2026-12-05
    5131: ("o superbc, inquit Dominus armi-", "o superbe, inquit Dominus armi-"),
}
# the same for rows a reader added: (leaf, column, line) -> (reader's text, text as corrected)
ADDED: dict[tuple[str, str, str], tuple[str, str]] = {}
# rows Claude inserts before a reader's row: row -> (leaf, column, line, text)
INSERT: dict[int, tuple[str, str, str, str]] = {}

out, corr, seen, problems = [], [], set(), []
last = 1
for k in range(1, 21):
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
print("removed rows:", ", ".join(map(str, removed[:60])), "…" if len(removed) > 60 else "")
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
    (d / "Jer1-52.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "Jer1-52.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
