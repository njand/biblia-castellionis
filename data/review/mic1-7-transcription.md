# Micah 1–7, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/MIC.usfm`. Readers' notes, brief and merge: `mic1-7-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/MIC.usfm`** (title `\mt1 MICHAEAS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1042–1047** (Micah begins on 1042 after Jonah 4, under the head *MICHAEAS.*, *CAPVT I.* and its
   summary; it ends on 1047, the top 12 lines of each column, *…iurasti iam olim.*, Nahum following). `pipeline lines Mic 1-7 --leaves
   1042-1047` (458 voted rows). **Wikisource has no Micah**: the vote rests on 1738's OCR and 1750 alone (no doubts), and it was poor (its
   chapter markers misplaced, Jonah 4 inside it). Three readers in parallel. Merged by `mic1-7-readers/merge.py` into
   `data/witnesses/read-1738/Mic1-7.tsv`: 419 rows, `\c 1`–`\c 7`; 52 voted rows removed (Jonah 4's 45, the head, the summaries of chapters 2
   and 3, scan noise); 396 corrections listed. Chapter starts set where *CAPVT N.* stands (the vote's second `\c 2` is *CAPVT IIII.*).
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/MIC.usfm`; `orig --read-lines` → `text/orig/MIC.usfm` (105 verses)
   and `data/orig/Mic.pages.tsv`.
3. **Numbering.** 1738 follows the KJV throughout (16, 13, 12, 13, 15, 16, 20; 5:1 at *Iam impressionem facies*, the KJV's, not the
   Hebrew's 4:14): no versification edits.
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes *r)*, *s)* (1043), *t)*–*x)* (1044–1045), *y)*–*e)* (1046) as `%` rows; catchwords and the signature
   (*Ppp*) kept; Nahum's notes on 1047 left out. **Asterisks with no footnote** taken out (5): 2:4, 3:6, 5:1, 5:3, 5:5.
6. **Verse starts placed by sense** (gutter or cut edge; checked against 1750's margin where it shows): 1:3–16 and 2:1 (1043 col. 0), 4:1–13
   and 5:1–7 (1045), 7:2–17 (1046 col. 1, 1047 col. 0).
7. **Checked on the page by Claude** (crops): row 148 (2:9) *perpetuum,* a comma (reader 01 had a full stop; corrected); row 154 (2:11)
   *temeto is esset*, no colon printed (1750 has one); row 259 (4:10) *Iona*, a turned *u* (kept here; *Ioua* in the edited text,
   `mic-draft-fixes.md`); row 189 (3:6) *abs* / *que* divided at a full line's end with no hyphen (kept as printed; *absque* in the edited
   text); row 426 (7:11) *decretum;* the stop cut by the scan edge, 1750's semicolon taken.
8. **As printed, to look at** (readers' notes): note *e)* *destiturus* (perhaps *destituturus*); 6:16 *amriana* (1750 *omriana*; note *a)*
   has *Amri*); 7:18 *Deus est?* (1750 *es*); 7:8 *gaudeto*; row 106 *Odollam* (second *l* broken); edge letters restored on 1045 col. 0 and
   1046 col. 1 from 1750 (reader-02.md, reader-03.md).
