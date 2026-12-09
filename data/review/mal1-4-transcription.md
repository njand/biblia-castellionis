# Malachi 1–4, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/MAL.usfm`. Reader's notes, brief and merge: `mal1-4-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/MAL.usfm`** (title `\mt1 MALACHIAS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1065–1068** (Malachi begins on 1065 after Zechariah 14, under the head *MALACHIAS.*; 1:1 *Minax oraculum …*,
   then *AMAVI*; it ends on 1068 col. 1 line 8, *et adficiam orbem exitio.*). `pipeline lines Mal 1-4 --leaves 1065-1068` (242 voted rows). One reader.
   Merged by `mal1-4-readers/merge.py` into `data/witnesses/read-1738/Mal1-4.tsv`: 252 rows, `\c 1`–`\c 4`; 3 voted rows removed (Zechariah's note *i)*,
   chapter 2's summary); 1068 col. 1's eight lines the vote lacked added. The 26 doubts settled on the page (24 with the other witnesses; row 66 *sit*,
   neither the vote's *iit* nor the others' *fit*).
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/MAL.usfm`; `orig --read-lines` → `text/orig/MAL.usfm` (55 verses)
   and `data/orig/Mal.pages.tsv`.
3. **Numbering.** 1738 has **four chapters, as the KJV** (*CAPVT IIII.* on 1067 col. 1, at *ADuentat enim dies*), not the Hebrew's and the Vulgate's
   three. It follows the KJV except that its 1:3 begins at *Atqui Iacobum amaui* (the KJV's a clause later): **versified**
   (`data/versification/Mal.draft.edits.tsv`, 2 rows, applied; checks pass). The 1:10 numeral is not printed (placed by sequence).
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes as `%` rows (*k)*, *n)*, *p)*, *b)* added); the catchword *mihi* kept. One asterisk with no footnote (2:15, before *Quod si
   vnus*) taken out.
6. **Verse starts placed by sense** (gutter or cut edge; checked against 1750's margin and Wikisource): 1:1–6, 2:6–17, 3:2–5, 4:5–6.
7. **As printed, to look at**: 2:6 *recta* (1750 and Wikisource *recte*; *recte* in the edited text, `mal-draft-fixes.md`); row 46 *aramue meam collustret*
   (1750 and Wikisource *aramue collustret*); row 162 *explorabit,* (a speck above the comma); about 45 line-end letters and stops on 1066 col. 1 and 1068
   col. 1 restored where the scan cuts the edge (reader-01.md).
8. **After Malachi** (for `docs/editions.md`): 1738 prints nothing after *exitio.* but a band of fleurons across the page, then *ESDRAE LIBER IIII.* on the
   same leaf (1068); no *FINIS*, no colophon, no notice about the Apocrypha; 1068's running head already reads *ESDRAE*, and the footnote letters run on
   (Malachi's *a)*, *b)* on 1067, 4 Esdras' *c)* on 1068).
