# 1 Kings: printed-text fixes from the final audit

Corrections to `text/orig/1KI.usfm`, where phase 1 misread the 1738 page. Decision 58 holds: the printed text
follows the page, so these restore what the page prints. Apply with
`python -m pipeline review apply data/review/1kgs-orig-fixes.md --to text/orig/1KI.usfm --write`.

1. **1Kgs 7:9** *defectis* → *desectis*. Leaf 398, column 0, line 39, enlarged: *deſe-|ctis*, a long ſ with no
   crossbar (the *f* of *funda-* on the next line has one). Phase 1 read it as *defe-*. The sense needs *dēsecō*
   ("sawn with the saw", the Hebrew's מְגֹרָרוֹת בַּמְּגֵרָה). The read line is corrected too (398/0/39).
   **Apply:** `1Kgs.7.9` la: `serraque defectis` → `serraque desectis`

**Decision:** accept (Nathan, 2026-12-15). Applied to text/orig/1KI.usfm 2026-12-15.
