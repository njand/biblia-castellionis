"""Merge the readers' rows into data/witnesses/read-1738/Job1-42.tsv and .corrections.tsv; check coverage.

Ten readers, three leaves each (BRIEF.md, STATUS.md). Run without --write to check, with --write to write.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
voted = (ROOT / "data/witnesses/read-1738/Job1-42.voted.tsv").read_text(encoding="utf-8").splitlines()
vrows = {n: line.split("\t") for n, line in enumerate(voted, 1) if n > 1}
# % rows the readers put in page order (a column's notes before its catchword; 643's notes e before f; 915 a note
# of 628's full-width block moved to col 1):
MOVED = {863, 915, 958, 1453, 1641, 2200}
# Claude's corrections after reading the readers' doubtful places on the page (job1-42-transcription-readers.md):
# row -> (reader's text, text as corrected)
FIXES = {
    # 14:2: the margin's 2 stands beside a line opening mid-word (*mise-/riæ*); the verse begins by the sense at
    # *qui ceu* (BRIEF.md; KJV 14:2 'He cometh forth like a flower'); found by aligner 2 (align-2.md)
    787: ("#2 riæ: qui ceu flos exortus", "riæ: #2 qui ceu flos exortus"),
    # 3:18 (620 col. 0 line 62): no stop after *nis*, at 3× and 6× (the reader restored one from a faint trace)
    186: ("nis. #19 Cur lux ærumnosis, cur ani-", "nis #19 Cur lux ærumnosis, cur ani-"),
    # 13:3 (626 col. 1 line 49): an arch over the final i, unlike the round dots of the line's other i's (7×)
    728: ("sed cum Deo loqui ac argumentari", "sed cum Deo loqui ac argumentarî"),
    # 27:17 (635 col. 1 line 69): a colon, two clear dots (3×)
    1521: ("tique particeps erit innocens. #18 Con-", "tique particeps erit innocens: #18 Con-"),
    # 39:6, 39:10 (644, col. 0 line 94, col. 1 line 24): long s, not f (no crossbar, as the ſ inside *ſalſas*; 4×),
    # found in phase 2 by verse reader r9 (1573 *in sulcis*; the footnote's *salsa terra*): Claude, 2026-11-30
    2291: ("solitariam domum, cui falsas adsi-", "solitariam domum, cui salsas adsi-"),
    2299: ("nicornem subiugio ligabis in ful-", "nicornem subiugio ligabis in sul-"),
    # 39:12 (644 col. 1 line 28): *ſata*, a long s (no crossbar to the right, unlike *referat*'s f beside it; 4×),
    # found by notes reader B (1554 and 1573 *sata*; Hebrew "your seed"): Claude, 2026-11-30
    2303: ("#15 An credes fore, vt tibi fata referat,", "#15 An credes fore, vt tibi sata referat,"),
    # 10:7 (624 col. 1 line 71): *ſontem*, a long s (4×), found by Claude's sweep of the draft for f-words whose s-form
    # is a known word (2026-11-30; Wikisource *sontem*; KJV "I am not wicked")
    577: ("fontem, nec sit, qui contra tuam", "sontem, nec sit, qui contra tuam"),
    # 5:20 *adſeret*, 9:22 *ſontes*, 15:32 *ſur-culi*: long s (no crossbar, as against *conficit*'s f), found by
    # proofreader p1 and seen by Claude at 3× (2026-11-30)
    301: ("te adferet a morte, et in bello ab", "te adseret a morte, et in bello ab"),
    529: ("æque ac fontes conficit. #23 Si ver-", "æque ac sontes conficit. #23 Si ver-"),
    906: ("matura die absumitur, eiusque fur-", "matura die absumitur, eiusque sur-"),
}
# the same for rows a reader added: (leaf, column, line) -> (reader's text, text as corrected)
ADDED = {
    # 623's footnote y) (on 9:20 *insontem*): *ſontem.*, a long s (seen at 1.6×, the page foot), Claude 2026-11-30
    ("623", "0", "900"): ("% y) fontem.", "% y) sontem."),
    # 632's p) and 643's k): *ſontes* (as *ſentiant*, *ſi* beside them; seen at 1.3×), found by proofreader p1 and by
    # Claude's sweep against 1573's hOCR, which keeps ſ apart from f (2026-11-30)
    ("632", "0", "903"): ("% p) quid attinet eorum posteros dare pœnas, quas ipsi fontes non sentiant?",
                          "% p) quid attinet eorum posteros dare pœnas, quas ipsi sontes non sentiant?"),
    ("643", "1", "903"): ("% k) ad fontes vlciscendos.", "% k) ad sontes vlciscendos."),
}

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
if FIXES or ADDED:
    problems.append(f"fixes not used: {sorted(FIXES)} {sorted(ADDED)}")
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
    (d / "Job1-42.tsv").write_text("leaf\tcolumn\tline\ttext\n" + "".join("\t".join(r) + "\n" for r in out),
                                     encoding="utf-8", newline="\n")
    (d / "Job1-42.corrections.tsv").write_text(
        "row\tvoted\tread\n" + "".join("\t".join(c) + "\n" for c in sorted(corr, key=lambda c: int(c[0].rstrip("+-")))),
        encoding="utf-8", newline="\n")
    print("written")
