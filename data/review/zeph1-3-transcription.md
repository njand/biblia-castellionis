# Zephaniah 1–3, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/ZEP.usfm`. Reader's notes, brief and merge: `zeph1-3-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/ZEP.usfm`** (title `\mt1 SOPHONIAS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1051–1054** (Zephaniah begins on 1051 col. 0 after Habakkuk, under the head *SOPHONIAS.*; 1:2 opens
   *PERIMAM*; it ends on 1054 col. 1 with 3:20, Haggai following). `pipeline lines Zeph 1-3 --leaves 1051-1054` (246 voted rows). One reader.
   Merged by `zeph1-3-readers/merge.py` into `data/witnesses/read-1738/Zeph1-3.tsv`: 231 rows, `\c 1`–`\c 3`; 44 voted rows removed
   (Habakkuk's text, summary and notes, a running head, chapter 3's summary); 243 corrections listed. **Lost lines restored**: 1:1's last two
   lines, 3:11 *in me peccaueris: tunc enim ex te* (run into another row), and all of 1054 col. 1 (3:18–20). The 21 doubts settled on the page
   (the page with the other witnesses in all but *adparat*).
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/ZEP.usfm`; `orig --read-lines` → `text/orig/ZEP.usfm` (53 verses)
   and `data/orig/Zeph.pages.tsv`.
3. **Numbering.** 1738 follows the KJV (18, 15, 20), except that its 1:3 begins at *perimam et aerias* (the margin), the KJV's a clause
   earlier at *perimam et homines*: **versified** (`data/versification/Zeph.draft.edits.tsv`, 2 rows, applied; checks pass). 1:6 placed at *et
   qui a Ioua* (the margin a line high).
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes *i)*–*s)* (1052), *t)*–*b)* (1053), *c)*, *d)* (1054) as `%` rows; signatures and catchwords kept (1052's
   *habentes,* restored, only *haben* shows).
6. **Verse starts placed by sense** (cut edge or gutter; checked against 1750's margin): 1052 (no numeral visible for 2:1–9), 1053 col. 0, 1054.
7. **As printed, to look at**: row 233 *exclamate-* / *Israelitæ* (a hyphen where the word is whole; the printed text joins it as
   *exclamateIsraelitæ*; two words in the edited text); row 225 *humi* / *lem* (no hyphen; *humilem* in the edited text, `zeph-draft-fixes.md`);
   row 193, a thin stroke before *violant* left out; notes *q)* *bellnm.*, *c)* *ergat.* (for *erga te*) as printed.
