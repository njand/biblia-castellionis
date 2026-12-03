"""The Psalms settled (Nathan, 2026-12-03, ps1-151-edition.md): the preview with its notes applied (run
`review apply` on notes-a.md and notes-b.md --to text/PSA.usfm first) → the titles (verse 0) as \\d, the five
books as \\ms Liber I.–V., the book's title Psalmī (point 9). Run once on text/PSA.usfm."""
import re

P = "text/PSA.usfm"
s = open(P, encoding="utf-8").read()
assert "\\ms " not in s, "already settled"
for m in ("h", "toc1", "toc2", "mt1"):
    s, n = re.subn(rf"^\\{m} Psalterium$", rf"\\{m} Psalmī", s, flags=re.M)
    assert n == 1, m
s, n = re.subn(r"^\\v 0 ", r"\\d ", s, flags=re.M)
print("titles:", n)
for c, roman in ((1, "I"), (42, "II"), (73, "III"), (90, "IV"), (107, "V")):
    s, k = re.subn(rf"^\\c {c}$", rf"\\ms Liber {roman}.\n\\c {c}", s, flags=re.M)
    assert k == 1, c
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("done")
