# Joel 1–3, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09 (work on through the books after Hosea,
adopting the best recommendation). Gate: the printed text → `text/orig/JOL.usfm`. Readers' notes, brief and merge: `joel1-3-readers/`.
**Approved for now by Claude 2026-12-09 under that order, moved to `text/orig/JOL.usfm`** (title `\mt1 IOEL.` as the page prints it); for
Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1030–1032** (Joel begins on 1030 under the title *IOEL.*, *CAPVT I.* and its italic summary; 1032
   col. 1 ends Joel with the catchword *AMOSVS.*; nothing of Joel on 1033). `pipeline lines Joel 1-3 --leaves 1030-1033` (260 voted rows;
   16 doubts, resolved on the page: *vestros*, *gentes*, *nec* …). Three readers in parallel, one leaf each. Merged by
   `joel1-3-readers/merge.py` into `data/witnesses/read-1738/Joel1-3.tsv`: 277 rows, `\c 1`–`\c 3`; Amos's two head rows removed; 238
   corrections listed. The OCR ran the two columns together on leaf 1031 (rows 90, 97, 98, 114–120): ten column-1 lines given rows of their own.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/JOL.usfm`; `orig --read-lines` → `text/orig/draft/JOL.usfm` (1738's
   numbering, 73 verses) and `data/orig/Joel.pages.tsv`.
3. **Numbering.** 1738 follows the KJV's chapters (20, 32, 21 verses), not the Hebrew's 3:1–5 / 4:1–21. Its verse starts differ
   from the KJV's by a clause at 2:2 (*dies nubilus*), 2:6 (*tamquam*), 2:8 (*neque de*), 2:16 (*indicite conventum*), 2:19 (*En ego*)
   and 2:32 (*Siquidem*: the margin's 32 stands beside the line *nomen inuocauerit, euadet. Si-*, page seen by Claude; reader 03's row had
   it at *ac, quicumque* against the reader's own notes, corrected in the read lines and the reader's file).
   **Versification** (`data/versification/Joel.draft.edits.tsv`, 10 rows, applied; checks pass): 2:5/6, 2:7/8, 2:15/16, 2:18/19, 2:31/32
   moved to the KJV's boundaries. **2:1/2 left as printed**: *dies tenebricosus ac caliginosus* is the subject of *propinquat* at the end of
   2:1 and cannot leave its verb.
4. **Paragraphs.** None inside chapters; drop capitals open each chapter (*AVDITE* at 1:2, after 1:1's title sentence).
5. **Footnotes.** Lettered *t)–z)* (1030), *a)–e)* (1031), *f)–g)* (1032), as `%` rows; catchwords *post*, *fun-*, *AMOSVS.* kept.
   One asterisk with no footnote (after *meam*, row 19) taken out. No *G.*/*L.*/*H.* marks.
6. **Verse starts placed by sense** (gutter or cut edge): leaf 1031 col. 0 (from slivers, 1750's margin and Wikisource; 2:8 *neque de*
   on Wikisource alone); leaf 1032 col. 1, 3:9–21 (numeral fragments 9, 10, 11, 14). **3:16** placed at *et Ioua ex* (the KJV's), Wikisource
   at *quum tamen*; no numeral visible.
7. **As printed, to look at**: row 42 *Dei mel,* (misprint for *mei*; or an *i* whose dot ran into the stem); row 226 *Immitte* (Wikisource
   *Immittite*); row 217 *bellatores* (the vote *Rebellatores*); row 127 *conuocate* (gutter cut, restored from 1750); row 107
   *agmen:* (or ;); note *z)* *sit* (or *fit*); note *f)*'s stray mark before *itaque*; about a dozen gutter letters restored on 1031 (reader-02.md).

## Next

Phase 2: the Vulgate's and Septuagint's numbering for Joel (the Hebrew 3/4 chapters), then `propose` and the notes search.
