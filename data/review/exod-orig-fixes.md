# Exodus in the printed text: a misreading found by the final audit

*2026-12-12.* The final audit's reader of Exodus 33–36 (`data/review/audit/Exod/r9`) noted the printed text's
*lactc* at 33:1. Checked on 1738's page image (archive.org bibliasacraexseb01cast, leaf 147, line 84; crop
`sources/archive/crops/1738-exod33-1b.jpg`): the page prints *lacte*, the ct ligature followed by a plain e. The
reading of the lines (`data/witnesses/read-1738/Exod31-40.corrections.tsv`) had changed the OCR's *lacte* to *lactc*;
the edited text has *lacte* already. Once accepted, apply with
`python -m pipeline review apply data/review/exod-orig-fixes.md --to text/orig/EXO.usfm --write`.

**Decision:** accept (Nathan, 2026-12-12: "Accept them")

1. **Exodus 33:1** (printed text) *lactc* → *lacte*, as the page prints it.
    **Apply:** `Exod.33.1` la: `terram lactc et` → `terram lacte et`
