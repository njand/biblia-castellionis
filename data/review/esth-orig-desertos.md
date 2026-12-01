# Esther in the printed text: 8:12 *desertos*

*2026-11-30.* Found by Claude in phase 2, reading the macronized draft: *defertos* is no Latin word. Seen on the page image
(leaf 615, column 0, line 7, at 2×): *quum deſer-* / *tos*, a long *ſ* with no crossbar, against the crossed *f* of
*malefi-* six lines below; the phase-1 reader read it as *f* (the OCR too). The Greek has ἐρήμους (Brenton, `sources/parallel/lxx/files/43-ESGgrcbrent.usfm`).
Every other *f* and *s* of Esther whose exchange gives a word of the settled text, and every word with *f* that the settled
text does not have, was then looked at in its context: no other. The read line is corrected
(`esth1-10-readers/merge.py` `FIXES`) and the draft (`esth1-10-draft-fixes.md` §4).

**Decision:** accept all (Nathan, 2026-11-30, "Accept all, settle")

1. **8:12**, printed text.
    **Apply:** `Esth.8.12` la: `quum defertos nos` → `quum desertos nos`

Applied 2026-11-30: `python -m pipeline review apply data/review/esth-orig-desertos.md --to text/orig/EST.usfm --write`.
