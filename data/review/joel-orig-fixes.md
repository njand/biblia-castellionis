# Joel in the printed text: a reading corrected after its approval

*2026-12-09.* Found in phase 2 (verse reader r1) after the printed text was approved for now the same day, checked by Claude on the page image.
To apply: `python -m pipeline review apply data/review/joel-orig-fixes.md --to text/orig/JOL.usfm --write`.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09; seen on the page).

1. **Joel 3:5** *insertis* → *infertis*: leaf 1032, column 0, line 43, *quæque infertis in veſtra palatia:*, the *f* crossed on both sides of its stem,
   unlike the *ſ* of *veſtra* on the same line (reader r1; 1573 canvas 621 and Wikisource *infertis*; the OCR read *infertis*).
    **Apply:** `Joel.3.5` la: `quæque insertis in vestra` → `quæque infertis in vestra`
