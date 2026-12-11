# Tobit: a fix to the printed text (`text/orig/TOB.usfm`)

*2026-12-10.* Found on settling Tobit, when the site build read the printed text.

## 1. The opening paragraph (1:0) as `\d`, the form of the settled printed texts

**Decision:** accept (Claude, 2026-12-10, under Nathan's standing order of 2026-12-09, as `zech-orig-fixes.md`; the words unchanged)

`orig --read-lines` set the unnumbered opening paragraph (*Tobæi liber, ex Nanathiele …*) as `\p` + `\v 0`, which the publisher
(`pipeline/publish.py`) rejects (*\v 0 where verse 1 was expected*). The approved printed texts set a verse 0 as a `\d` line: Lamentations'
preamble (`text/orig/LAM.usfm`, `\d G. L. POSTQVAM …`), the Psalms' titles. So the marker only: `\p` / `\v 0 ` → `\d `, the paragraph's
words exactly as read. Applied by script (a marker change the Apply lines cannot express), checked: the words of 1:0 identical before and
after, `pipeline build Tob --only site` and the tests pass.
