# Nahum 1–3, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/NAM.usfm`. Reader's notes, brief and merge: `nah1-3-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/NAM.usfm`** (title `\mt1 NAHVMVS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1047–1049** (Nahum begins on 1047 after Micah 7:15–20, under the head *NAHVMVS.*, *CAPVT I.*; 1:1
   *Aduersum Niniuæ fatum …*, then *DEVS æmulus*; it ends on 1049 col. 1 *…tuum adsiduum malum?*, Habakkuk following). `pipeline lines Nah 1-3
   --leaves 1047-1049` (151 voted rows). One reader. Merged by `nah1-3-readers/merge.py` into `data/witnesses/read-1738/Nah1-3.tsv`: 192 rows,
   `\c 1`–`\c 3` (`\c 2` added where *CAPVT II.* stands); 4 voted rows removed (chapter 2's summary, Habakkuk's head); 171 corrections listed.
   **Lost lines restored (25)**: the vote ran 1047's columns together (1:2, 1:14–15), and had nothing of 1049 col. 1 (3:15–19). The 7 doubts
   settled on the page as the other witnesses read them.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/NAM.usfm`; `orig --read-lines` → `text/orig/NAM.usfm` (47 verses)
   and `data/orig/Nah.pages.tsv`.
3. **Numbering.** 1738 follows the KJV, not the Hebrew (1:15 in chapter 1; 15, 13, 19): no versification edits.
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes *f)*–*n)* (1047), *o)*–*y)* (1048), *z)*, *a)*, *b)* (1049) as `%` rows; catchwords kept. **Asterisks with no
   footnote** taken out (3): 2:5 *Recordatur*, 3:14 *vade*, 3:16 *explicabunt*.
6. **Verse starts placed by sense** (gutter; they match 1750's margin): 1:1–7, 3:11–15; 3:7 at *vt, te*, 3:16 at *mercatores*.
7. **Misprints kept as printed** (read clearly by the reader): 1:5 *dissol-/unntur*, 3:15 *sacrabeorum*, *sca-/rubei*, note *i)*
   *calamiratibus*; the first three corrected in the edited text (`nah-draft-fixes.md`). Note *r)* *tædæ* (or *tæda*; a blot).
