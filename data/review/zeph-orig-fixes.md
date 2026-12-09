# Zephaniah in the printed text: a stray paragraph mark removed

*2026-12-09.* Found in phase 2 (verse reader r1) after the printed text was approved for now the same day.
To apply: `python -m pipeline review apply data/review/zeph-orig-fixes.md --to text/orig/ZEP.usfm --write`.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **Zeph 3:2** a `\p` after *quæ*: the line beside chapter 3's drop capital ends at *quæ*, and the read lines mark the next line's indent as a
   paragraph; it is the drop capital's indent, not a paragraph (as Hosea 4:1, `hos-orig-fixes.md`).
    **Apply:** `Zeph.3.2` la: `quæ \p dicto audiens` → `quæ dicto audiens`
