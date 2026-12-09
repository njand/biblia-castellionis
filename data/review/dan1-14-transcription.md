# Daniel 1–14, phase 1: the transcription

*2026-12-08. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Start the next book". Gate: the printed text →
`text/orig/DAN.usfm`. **Approved for now by Nathan 2026-12-08, moved to `text/orig/DAN.usfm`** (title `\mt1 DANIEL.` as the page prints it; chapters 13–14 included as printed). Readers' notes, brief and merge: `dan1-14-readers/`.*

## For you

1. **What was read.** 1738 leaves **999–1021** (Daniel begins on 999 col. 1 under the head *DANIEL.*; 1021 holds the
   end of Bel, ending *sunt deuorati.* above the ornament and the head *OSEA*, not read). `pipeline lines Dan 1-14
   --leaves 999-1020` (2,097 voted rows, 1738's OCR and 1750 only; `Dan1-14.doubts.tsv` empty) plus `lines Dan 14
   --leaves 1020-1021` for leaf 1021 (the first run stopped at 1020; reader 8 found Bel goes on). Nine readers (eight of
   three or two leaves, one of leaf 1021), each line on the page. Merged by `dan1-14-readers/merge.py` into
   `data/witnesses/read-1738/Dan1-14.tsv`: 2,181 rows, `\c 1`–`\c 14`; 31 voted rows removed (running heads, chapter
   summaries, a page number).
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/DAN.usfm`; `orig --read-lines` →
   `text/orig/draft/DAN.usfm` (1738's numbering) and `data/orig/Dan.pages.tsv`.
3. **Versification** (`data/versification/Dan.draft.edits.tsv`, 69 rows, checks pass: same words, every chapter 1–12 the
   KJV's count). 1738's 5:30 holds the KJV's 30 and 31 (split at *ejusque regnum occupavit*). **Chapter 3** (decided by Nathan 2026-12-08, "Inside 3:23"): 1738 numbers Castellio's Greek insertion (the *G. L.* line, Azarias's prayer, the Song of the Three) straight on from 3:23, to 3:91, so the KJV's 3:24–30 are 1738's 92–98. The insertion stays inside the KJV's 3:23 (24–91 merged into it), as Esther's additions stay inside their verses. Chapters 13 (Susanna, 64 verses,
   numbered as the Vulgate does, 33–64) and 14 (Bel, 39) have no KJV counterpart; I stopped `versify`'s check from
   refusing chapters the KJV lacks (`pipeline/versify.py`, tests pass) and left them as 1738 numbers them. Bel's
   numbering is one less than the Vulgate's from verse 2.
4. **Paragraphs.** No indents inside chapters on any leaf; drop capitals open 8:1, 9:1 and the like.
5. **Footnotes.** Lettered notes on leaves 1005–1006 (a–d), 1011–1013 (e–t), 1014–1016 (u–z, a–u; two labelled
   `a)` on 1015, the second likely a misprint for `b)`), 1019–1020 (one at 13:46, its letter inferred); set as `%` rows.
   Italic marks *G. L.* (before 3:24 and 13:1, as printed text rows) and *CHAL.* (3:92) kept as printed.
6. **Asterisks with no footnote** (taken out of the text): 3:15, 3:93, 4:17, 6:5. Your call whether to keep any.
7. **Verse starts placed by sense.** The right margin is cut on 1000, 1002, 1004, 1006, 1010, 1012, 1014, 1016,
   1018, 1020 col. 1 and the gutter hides the left numerals on many odd leaves; readers used visible tips, 1750's
   numerals and the sense. Least sure: 2:3, 2:6, 2:13, 2:20, 2:47, 3:1–17, 3:50–64, 4:3, 4:5, 4:10, 4:35, 5:2, 5:30, 7:1–9,
   7:27, 8:7, 8:10, 9:5, 9:10, 9:21, 10:1–13, 10:16, 11:8, 11:9, 11:22, 13:3, 13:9, 14:9–22 (10 and 17 least), 14:23, 14:25.
8. **Numbering departures from the KJV**: 1738's chapter 10 ends with the KJV's 11:1, so its 11 runs a verse behind;
   its 11:5/6, 11:11, 11:14, 11:25 differ in shorter runs; 7:20 and 8:14 follow the margin literally. The versifier
   edits above only cover 3 and 5; chapters 10–11 show equal totals with the KJV's (45) but **their boundaries have not been compared
   verse by verse** — do that in phase 2.
9. **Cut edges and misprints kept as printed**: 1018 col. 1 and 1020 col. 1 lose 1–3 letters at the line end (restored
   from 1750 and the sense, each listed in reader-07.md and reader-08.md); *temporre* (12:1), *vnguentà* (13:17), tight
   spacing like *stitiamBabylone*, `exqui,` and `terribilis-` at 7:19.
10. **Stops and letters to look at**: 5:30 gutter; 6:12 *dissent*; 8:23 *sontibus*, 8:24 *successu*, 7:16 *accessi*;
    13:40 the *d* of *cuiusdam*; 13:46 footnote letter; 4:15 *transi-*, 4:26 *manebit,*.
11. **Not done**: the omission check against the BSB was not run by every reader (reader 1 used the KJV's content only).
    The 3:24–91 text and Chaldee/Aramaic parts need the Hebrew/Greek check in phase 2.

## Open for approval

The printed text moves to `text/orig/DAN.usfm` on your approval; phase 2 follows. Susanna and Bel (13–14) are read
and in the draft but belong to the Apocrypha section (decision 55) when it is built.
