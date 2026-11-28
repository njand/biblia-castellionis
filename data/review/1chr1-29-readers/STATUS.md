# 1 Chronicles readers: where each range stands

*Begun 2026-11-24 on Nathan's "Start the transcription for the next book", with parallel readers at his request.*
`pipeline lines 1Chr 1-29 --leaves 461-490`: 2888 lines (rows 2–2889), voted with 1750 and Wikisource (12 rows).
The plain command stopped after chapter 1, because chapter 2's *CAPVT* was voted as a second `\c 1` and taken for the
next book; Claude ran `make_lines` once with that stop limited to leaf 490 (2 Chronicles' title), the code unchanged.
Ten readers, three leaves each, launched in parallel (`BRIEF.md`); all ten were stopped by the usage limit before
writing anything, and are resumed **one at a time** from 2026-11-24 afternoon.

| Reader | Leaves | Rows | State |
|---|---|---|---|
| 01 | 461–463 | 2–274 | done (274 rows: 235 changed, 1 added; `\c 2` corrected at row 99; 1:1–20 margins lost in the gutter, 1:10–16 placed from Wikisource and 1750; four points to check on the page, `reader-01.md`) |
| 02 | 464–466 | 275–570 | done (297 rows: 238 changed, 2 removed (chapter 6's drop-capital fragments), 3 catchwords added; ch. 5 has 27 verses in 1738 (KJV 5:26 = 1738 5:27); five points to check on the page, `reader-02.md`) |
| 03 | 467–469 | 571–867 | done (299 rows: 247 changed, 1 removed (ch. 7 summary line), 3 catchwords added; 7:35–8:18 margins cut by the gutter, placed by sense and 1750; 6:59 at *Dabir* for `versify`; `reader-03.md`) |
| 04 | 470–472 | 868–1167 | done (301 rows: 219 changed, 2 removed (running head, *Cap. 9.*), 3 catchwords added; leaf 470 is the right page; ch. 9 has 45 verses in 1738 (43 begins inside KJV 42); 11:17–19 placed by sense; `reader-04.md`) |
| 05 | 473–475 | 1168–1455 | done (289 rows: 218 changed, 1 removed (ch. 15 summary line), 2 catchwords added, row 1396 moved to its column; 1738's ch. 13 begins with KJV 12:39–40 (13:n = KJV 13:n−2); 12:35–38, 13:8–16, 14:2–4 margins in the gutter; 11:40 lacks *Gareb* on the page and in 1750; `reader-05.md`) |
| 06 | 476–478 | 1456–1754 | done (298 rows: 235 changed, 3 removed (running head, ch. 17 summary line), 2 catchwords added; footnote *a) hoc non intelligo.* on *octauæ* 15:21; leaf 476 is the right page; 16:1–16 margins in the gutter; 16:37–38 numbered differently; `reader-06.md`) |
| 07 | 479–481 | 1755–2046 | done (291 rows: 209 changed, 3 removed (ch. 19–20 summary lines), 2 catchwords added; footnote *b) scilicet in singulis manibus et pedibus.* on *senos* 20:6; 17:24–27, 18:2–4 margins in the gutter; row 1956 *serris* vs 2 Sam 12:31 *ferris* in text/orig; 18:4 lacks *millia* on the page and in 1750; `reader-07.md`) |
| 08 | 482–484 | 2047–2338 | done (295 rows: 233 changed, 2 removed (running head, page number), 5 added (a lost text line on leaf 482, 3 catchwords, footnote *c) hic veterem versionem secutus sum.* on 24:23); ch. 21–23 numbered differently (21:27–29 = KJV 28–30; 23:28 = KJV 27–28); 21:29 *eo in conspectum* vs 1750 *in Dei*; `reader-08.md`) |
| 09 | 485–487 | 2339–2630 | done (296 rows: 236 changed, 2 removed (running heads), 6 added (footnotes e–g, 3 catchwords); five lost words restored; footnotes d) 25:1, e) 25:3, f) 26:23, g) 26:29; ch. 27 numbered 1–46 in 1738 (KJV 34), 27:1–16 margins in the gutter; `reader-09.md`) |
| 10 | 488–490 | 2631–2889 | done (260 rows: 202 changed, 1 removed (the rule above 2 Chronicles' title), 2 catchwords added; leaf 490 has all of 1 Chronicles to 29:30, nothing of 2 Chronicles; 29:22–30 margins in the gutter; 29:25 *ante eum fuerat* vs 1750 *ante fuerat*; `reader-10.md`) |

Merged 2026-11-24 (`merge.py`: 2900 rows, 2272 changed, 29 added, 17 removed; no problems; `FIXES` empty, row 1396
in `MOVED`) → `data/witnesses/read-1738/1Chr1-29.tsv`, `.corrections.tsv`. 
2026-11-25: the 38 flagged places looked at on the page by one checker (`checks.md`; its brief, `CHECKS.md`, was
overwritten by it, Windows names being case-blind; the brief's list is restated there place by place): 32 kept, 5
corrected (2:21 at *Postea*, 6:7 at *Meraiothus*, row 695 *ladiael*, 11:28 at *Ira*, row 1979 *Danide*; Claude
looked again at the two letters on the line crops and agrees), footnote c) moved after col. 1's text (24:23). All in
`merge.py` (`FIXES`, `REPLACE`), rewritten; `draft --from-ocr` and `orig --read-lines` built. Versification by three
aligners, one at a time (`ALIGN.md`):

| Aligner | Chapters | State |
|---|---|---|
| 1 | 1–9 | done (24 edits: 11 split, 13 merge; chs. 1–9 match the KJV; 3:4–5 left as Castellio divides; 7:21 moved to the KJV's *Zabadus*) |
| 2 | 10–19 | done (46 edits: 22 split, 23 merge, 1 chapter (12/13 at *consilium iniit*); chs. 10–19 match the KJV; two 15:3 rows dropped by Claude after the read lines were corrected (*elegis-/set:)* split by the verse mark; `FIXES` 1458), so 44 remain; the new ch. 13 opens with `p` mid-sentence, as 1 Kgs 3:1, for phase 2) |
| 3 | 20–29 | done (40 edits: 14 split, 26 merge; chs. 20–29 match the KJV; ch. 27 paired from 47 to 34) |

Applied 2026-11-25: `versify 1Chr --draft --apply` (108 edits; the file renamed `1Chr1-29.draft.edits.tsv`, status
`applied`), the printed text rebuilt from it; paragraphs checked against the readers' indents (three false, two
missed: `data/decisions/1Chr.orig.tsv`), 70 paragraphs. Gate summary: `../1chr1-29-transcription.md`.
