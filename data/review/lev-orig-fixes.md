# Leviticus in the printed text: a misreading found by the final audit

*2026-12-12.* The final audit's reader of Leviticus 25–27 (`data/review/audit/Lev/r7`) noted *feretis* at 25:22,
where the Hebrew has 'you shall sow' and 1726 (`TXT/1`) has *seretis*. Checked on 1738's page image (archive.org
bibliasacraexseb01cast, leaf 183, line 14; crop `sources/archive/crops/1738-lev25-22.jpg`): the page prints
*ſeretis*, a long s with no crossbar; 1573 prints *ſeretis* too (MDZ search). The OCR and 1750's OCR read the long s
as f. The edited text was corrected to *serētis* by `lev-audit.md` item 1. Once accepted, apply with
`python -m pipeline review apply data/review/lev-orig-fixes.md --to text/orig/LEV.usfm --write`.

**Decision:** accept (Nathan, 2026-12-12: "Accept them")

1. **Leviticus 25:22** (printed text) *feretis* → *seretis*, as the page prints it (s for ſ).
    **Apply:** `Lev.25.22` la: `octauo feretis,` → `octauo seretis,`
