# Amos 1–9, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/AMO.usfm`. Readers' notes, brief and merge: `amos1-9-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/AMO.usfm`** (title `\mt1 AMOSVS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1033–1039** (Amos begins on 1033 under the title *AMOSVS.*, *CAPVT I.* and its summary; it ends on
   1039 col. 1 line 38 *…inquit Ioua Deus tuus.*, Obadiah following). `pipeline lines Amos 1-9 --leaves 1033-1039` (587 voted rows). **Wikisource
   has no Amos**: the vote rests on 1738's OCR and 1750 alone (no doubts), so the page was the only answer. Four readers in parallel. Merged
   by `amos1-9-readers/merge.py` into `data/witnesses/read-1738/Amos1-9.tsv`: 586 rows, `\c 1`–`\c 9`; 35 voted rows removed (running heads,
   the summaries of chapters 4 and 7, a drop capital read as a line, Obadiah's 23 rows); 527 corrections listed. Lines the vote lost restored:
   *Do-/mino* (3:8), *flectant*, *decumbant*, *crorum,* (row 318), 9:12 *reliquias*.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/AMO.usfm`; `orig --read-lines` → `text/orig/draft/AMO.usfm` (146 verses)
   and `data/orig/Amos.pages.tsv`.
3. **Numbering.** 1738 follows the KJV (15, 16, 15, 13, 27, 14, 17, 14, 15). Verse starts that differ: **8:12** (the margin beside
   *pererrent, et a septemtrionibus*; the KJV's 8:12 opens *from sea to sea*, Castellio's *ita ut ab altero mari ad alterum pererrent,*):
   **versified** (`data/versification/Amos.draft.edits.tsv`, 2 rows, applied; checks pass). **8:5** starts at *ecquando* (margin), the KJV's
   one word earlier at *dicentes:*: left as printed (the participle closes 8:4's sentence). **2:11** (the margin two lines early) and **6:9**
   (the margin beside *ita adficiam, vt si*) placed at the KJV's start, *et ex vestris filiis* and *vt si*.
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes on every leaf (*h)–o)* 1033–1034, *a)–o)* 1035–1036, *p)–r)* 1037, *s)–i)* 1038–1039), as `%` rows;
   catchwords and signatures (*Ppp 2*, *Ppp 3*) kept; Obadiah's notes *k)*, *l)* on 1039 left out. **Asterisks with no footnote** taken out
   (4): 4:12, 5:25, 6:3, 6:12. No *G.*/*L.*/*H.* marks.
6. **Verse starts placed by sense** (gutter or cut edge, checked against 1750's margin): 1:2–8 (1033 col. 0), 3:10–15 (first digits only),
   4:1–10, 5:24–6:5, 8:13–14, 9:2–7. 6:3 at *qui a se* (1750 one line higher).
7. **As printed, to look at**: 5:24 *Fluat, vt* (*vt* cut off, restored: 1750 *Fluat vt*); rows 193 *cibi-* and 241 *Dominus* (an *i* like
   an *l*); 5:24 *aqua, ius,* (comma faint); note *g)* *Ioel,* or *Ioel.*; row 481 *glabreto* (*l* barely inked); faint marks after
   *obducam,* and between *crimen* and *iu-*, read as spaces; 1036 col. 1 line ends restored from 1750 (reader-02.md).

## Next

Phase 2: the Vulgate's and Septuagint's numbering for Amos, then `propose` and the notes search.
