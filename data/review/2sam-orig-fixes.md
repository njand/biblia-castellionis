# 2 Samuel in the printed text: corrections after its approval

*2026-12-14.* Found in the final audit (`data/review/audit/2Sam/r5.tsv`, 12:10) after the printed text was approved
(2026-11-21), checked by Claude on 1738's page. The read lines (`data/witnesses/read-1738/2Sam1-24.tsv`, leaf 368,
column 1, line 75) are corrected now; the edited text by `data/review/2sam-audit.md`. To apply once accepted:
`python -m pipeline review apply data/review/2sam-orig-fixes.md --items 1 --to text/orig/2SA.usfm --write`.

**Decision:** accept (Nathan, 2026-12-14: "Accept them"); applied to `text/orig/2SA.usfm`.

1. **2 Sam 12:10** *absuturum* → *abfuturum* (f read as long ſ). Leaf 368, column 1, lines 75–76
   (`sources/archive/crops/1738-page-0368.jpg`, crop read by Claude): *numquam abfu-* / *turum est bellum*; the letter after
   *ab* has the crossbar of an *f*, unlike the ſ of *eſt* on the next line. *absuturum* is no form; *abfutūrum* is the
   future infinitive of *absum* (the sword shall never depart from your house). 1573 not found by the MDZ search under
   either spelling. **Recommendation (Claude): accept.**
    **Apply:** `2Sam.12.10` la: `numquam absuturum est` → `numquam abfuturum est`
