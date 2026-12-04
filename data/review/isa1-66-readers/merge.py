"""Merge the readers' rows into data/witnesses/read-1738/Isa1-66.tsv and .corrections.tsv; check coverage.

Twenty readers, one to three leaves each (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Isa1-66.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# % rows the readers put out of the vote's order (a leaf's footnotes gathered after col. 1):
# each checked against the readers' notes (footnotes and catchwords gathered after col. 1, joined columns split back on
# 820, 823, 848, 864, 871, line ends moved to their column), Claude 2026-12-04
MOVED = {35, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 113, 114, 115, 116, 117, 118, 357, 358, 359, 360, 361, 362, 363, 364, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 394, 395, 396, 397, 398, 399, 400, 401, 402, 403, 404, 572, 667, 759, 760, 761, 762, 924, 954, 955, 1236, 1328, 1427, 1838, 1889, 1890, 1891, 1983, 2028, 2075, 2076, 2077, 2452, 2545, 2586, 2637, 2692, 2693, 2694, 2695, 2696, 2697, 2698, 2699, 2700, 2701, 2702, 2703, 2704, 2705, 2706, 2707, 2708, 2709, 2710, 2711, 2712, 2713, 2714, 2715, 2716, 2717, 2718, 2719, 2720, 2721, 2722, 2723, 2724, 2725, 2726, 2727, 2728, 2729, 2731, 2732, 2733, 2734, 2735, 2736, 2737, 2738, 2739, 2740, 2741, 2774, 2788, 2920, 3015, 3115, 3192, 3214, 3368, 3402, 3544, 3586, 3594, 3595, 3596, 3779, 3780, 3871, 3919, 3969, 3970, 4145, 4151, 4152, 4221, 4265, 4311, 4406, 4591, 5039}
# Claude's corrections after reading the readers' doubtful places on the page (isa1-66-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES: dict[int, tuple[str, str]] = {
    # 40:15 (852 col. 0 line 20): at 7x the first letter has its nub on the left only, no bar to the right of the stem, the same
    # ſi as 35:7's *ſit* (847 col. 1 line 65); the sense wants *situlæ*. Reader 13 had read an fi ligature. Claude 2026-12-04
    3081: ("tiæ? #15 En gentes pro gutta fitu-", "tiæ? #15 En gentes pro gutta situ-"),
}
# the same for rows a reader added: (leaf, column, line) -> (reader's text, text as corrected)
ADDED: dict[tuple[str, str, str], tuple[str, str]] = {
    # 850's note a) (on 38:12): at 4x the crossbar runs through both sides of the stem: *fitum*, a misprint for *filum* (t for l;
    # "as a weaver cuts the thread"). Reader 12 had read *situm*. Claude 2026-12-04
    ("850", "1", "901"): ("% a) vt amputat textor situm.", "% a) vt amputat textor fitum."),
}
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
    (d / "Isa1-66.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "Isa1-66.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
