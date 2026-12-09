# Zechariah in the printed text: a stray paragraph mark removed

*2026-12-09.* Found while writing the transcription summary, right after the printed text was approved for now the same day.
To apply: `python -m pipeline review apply data/review/zech-orig-fixes.md --to text/orig/ZEC.usfm --write`.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **Zech 1:5** a `\p` before *et vates num perpetuo viuunt?*: the OCR's box for that line (leaf 1056 col. 0 line 28) starts further left
   because the margin numeral 6 is joined to it, and the indent reading took it for a paragraph. On the page (seen) the line is flush with
   the ones around it; all five readers found no paragraph in Zechariah besides the chapter openings.
    **Apply:** `Zech.1.5` la: `sunt? \p et vates` → `sunt? et vates`
