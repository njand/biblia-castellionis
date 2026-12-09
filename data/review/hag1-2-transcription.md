# Haggai 1–2, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/HAG.usfm`. Reader's notes, brief and merge: `hag1-2-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/HAG.usfm`** (title `\mt1 HAGGAEVS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1054–1056** (Haggai begins on 1054 col. 0 under *ANNO*, Zephaniah's end at the top of col. 1, then
   the head *HAGGAEVS.*; the page order is the reader's; it ends on 1056 *…niam te delegi, inquit armipotens / Ioua.*, Zechariah following).
   `pipeline lines Hag 1-2 --leaves 1054-1056` (171 voted rows). One reader. Merged by `hag1-2-readers/merge.py` into
   `data/witnesses/read-1738/Hag1-2.tsv`: 154 rows, `\c 1`–`\c 2`; 21 voted rows removed (Zephaniah's 12, the head twice, a running head,
   chapter 2's summary); 149 corrections listed. The 16 doubts settled on the page, each as the other witnesses read it.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/HAG.usfm`; `orig --read-lines` → `text/orig/HAG.usfm` (38 verses)
   and `data/orig/Hag.pages.tsv`.
3. **Numbering.** 1738 differs from the KJV in chapter 1: its 6 begins at *Aduertite* (the KJV's 5 ends 'Consider your ways'), its 13
   *quem Ioua …* closes the KJV's 12, and its 15 holds the KJV's 14–15 (no 16 seen; the gutter hides the margin). **Versified**
   (`data/versification/Hag.draft.edits.tsv`, 6 rows, applied; checks pass): 1:5/6 at *multum seminatis*, 1:13 joined to 12, 1:14/15 at *die
   vicesimo quarto*, and 2:4/5 at *quemadmodum* (the reader's 5 at *nam ego vobis adsum* came from Wikisource, the margin unseen).
4. **Paragraphs.** None inside chapters.
5. **Footnotes.** Lettered notes as `%` rows (*e)* on 2:23 *pro annulo* added); Zephaniah's *c)*, *d)* and Zechariah's *f)*–*h)* left out;
   catchwords kept.
6. **Verse starts placed by sense** (cut edge or gutter; checked against 1750's margin and Wikisource): 1:9–15, 2:1–10.
7. **As printed, to look at**: 1:6 *seminat s* (a blank for the *i*; *seminatis* in the edited text, `hag-draft-fixes.md`); 1:11 *inuexique*
   (1750 *inuexitque*; kept in both texts, *invēxī-que* "and I called for"); row 145 *hoc est,* (comma or semicolon); 2:22's margin prints
   *2* for 22.
