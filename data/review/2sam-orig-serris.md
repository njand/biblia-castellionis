# 2 Samuel 12:31: *serris*, not *ferris* (printed and edited text)

*2026-11-25.* Found in 1 Chronicles' phase 1. At the parallel 1 Chr 20:3, the reader and the checker read *serris*
(`data/review/1chr1-29-readers/checks.md` place 28, leaf 481). The checker then looked at the 2 Samuel page: **leaf
369, column 1, line 57** (`data/witnesses/read-1738/2Sam1-24.tsv` line 1193, read *ferris tribulisque ferreis et
securi-* in 2 Samuel's phase 1). At 8×, the first letter has a nub on the left only, with no bar to the right of the
stem: a long *ſ*, against the barred *f* of *ferreis* in the same line.

Claude looked at the line's crop (`sources/archive/crops/sheets/lines/2Sam1-24.voted-085.jpg`, row 1193) at 8×,
beside the *f* of *ferreis* and the *ſ* of *ſecuri-*. At this scan's resolution the three letters look nearly alike,
so the page alone does not settle it for me. The other evidence:

- **Sense**: the KJV has *put them under saws, and under harrows of iron, and under axes of iron*, and the Vulgate
  has *serravit*. *serris tribulisque ferreis* is "with saws and iron threshing sledges". *ferris* ("with irons")
  would repeat *ferreis*.
- **The parallel**: 1738 prints *serris tribulisque ferreis* at 1 Chr 20:3 (leaf 481, read on the page).
- **No other witness**: 1750's OCR, Wikisource and 1726 have no text for the verse.
- **The macron tool**: `latin macron serris` gives *serrīs* (serra, abl. pl.).

So *serris* is proposed in both texts.

1. **2 Sam 12:31, printed text** (`text/orig/2SA.usfm`): *ferris* → *serris*.
    **Apply:** `2Sam.12.31` la: `et ferris tribulisque` → `et serris tribulisque`
    **Decision:** accept (Nathan, 2026-11-28, "Accept serris")

2. **2 Sam 12:31, edited text** (`text/2SA.usfm`): *ferrīs* → *serrīs*.
    **Apply:** `2Sam.12.31` la: `et ferrīs tribulīsque` → `et serrīs tribulīsque`
    **Decision:** accept (Nathan, 2026-11-28, "Accept serris")

The read line `data/witnesses/read-1738/2Sam1-24.tsv` line 1193 is to be corrected with item 1 (*serris*).

To apply once accepted: `python -m pipeline review apply data/review/2sam-orig-serris.md --items 1 --to
text/orig/2SA.usfm --write` and `… --items 2 --write`.

Applied 2026-11-28 (both items); the read line (leaf 369, column 1, line 57) corrected to *serris* in the same pass.
