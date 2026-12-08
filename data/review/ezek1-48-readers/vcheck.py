"""Try a block's versification rows without touching the repo: python data/review/ezek1-48-readers/vcheck.py ROWS.tsv OUT.usfm

ROWS.tsv has the header `op at anchor status note` and the block's rows; OUT.usfm is a scratch copy of the draft with the
edits applied (the repo's text/draft/EZK.usfm is only read). Prints the checks (same words, KJV verse counts: problems in
chapters outside your block are the other blocks' still to come) and OUT's verse counts per chapter.
"""
import pathlib, re, shutil, sys, tempfile
BS = re.escape(chr(92))
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from pipeline import versify, collate  # noqa: E402

rows, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
tmp = pathlib.Path(tempfile.mkdtemp())
shutil.copy(rows, tmp / "Ezek.draft.edits.tsv")
versify.EDITS = tmp
edits = versify.load_edits("Ezek", True)
before = (ROOT / "text/draft/EZK.usfm").read_text(encoding="utf-8")
after, changes = versify.apply_edits(before, "Ezek", edits)
after = collate.relay_paragraphs(after, "Ezek")
problems = versify.check(before, after, "Ezek", edits)
moved = sum(1 for _, _, how in changes if how != "renumbered")
print(f"{len(edits)} edits, {moved} boundaries moved; " + ("checks passed" if not problems else "PROBLEMS: " + "; ".join(problems)))
out.write_text(after, encoding="utf-8", newline="\n")
kjv = {}
for l in (ROOT / "data/versification/kjv.tsv").read_text(encoding="utf-8").splitlines():
    f = l.split("\t")
    if f[0] == "Ezek":
        kjv[int(f[1])] = int(f[2])
ch, cnt = None, {}
for l in after.splitlines():
    m = re.match(BS + r"c (\d+)", l)
    if m:
        ch = int(m.group(1)); cnt[ch] = 0
    cnt[ch] = cnt.get(ch, 0) + len(re.findall(BS + r"v \d+", l)) if ch else 0
print("chapters whose verse count differs from the KJV:", {c: (n, kjv.get(c)) for c, n in cnt.items() if n != kjv.get(c)})
print("->", out)
