# 2 Chronicles readers: where each range stands

*Begun 2026-11-25 on Nathan's "Start work on 2 Chronicles" (1 Chronicles is being done on the other workstation).*
`pipeline lines 2Chr 1-36 --leaves 490-528`: 3,704 lines (rows 2–3705), voted with 1750 only (1519 words the OCR's
alone, 556 from 1750); 0 doubts; the vote found no `\c 4` (row 243 has `\c 2`) and no `\c 24`. 263 reading sheets.
Thirteen readers, three leaves each (four for the first, whose leaf 490 has only 2 Chronicles' first lines), run
**one at a time** with the quota checked before each (`BRIEF.md`).

| Reader | Leaves | Rows | Sheets | State |
|---|---|---|---|---|
| 01 | 490–493 | 2–310 | 001–022 | done (309 rows: 2 removed, 2 added; row 243 `\c 2` → `\c 4`; 2:16–4:4 margins lost in the gutter, placed by sense; `reader-01.md`) |
| 02 | 494–496 | 311–604 | 022–043 | done (294 rows: 2 removed, 2 added; one footnote; ch. 6 has 42 verses, 35–41 divided otherwise; 5:9–6:5 margins in the fold; `reader-02.md`) |
| 03 | 497–499 | 605–893 | 043–063 | done (290 rows: 4 removed, 5 added; footnotes b), c); ch. 9 has 30 verses (KJV 9:31 = 1738 10:1); 9:9–21 margins in the gutter; `reader-03.md`) |
| 04 | 500–502 | 894–1185 | 064–084 | done (292 rows: 4 removed (one summary line, three OCR doubles), 4 added; footnote d) without a call; KJV 12:16 = 1738 13:1; `reader-04.md`) |
| 05 | 503–505 | 1186–1469 | 084–104 | done (287 rows: 1 removed, 4 added; footnote e); 16:5–14 margins in the gutter; 15:11 *sexcentos* (Hebrew 700), 13:17 50,000; `reader-05.md`) |
| 06 | 506–508 | 1470–1759 | 104–125 | done (292 rows: 2 removed, 4 added; footnote a) on *pontifex* 19:11; ch. 18 has 37 verses (1738 18:37 = KJV 19:1), ch. 19 has 12; `reader-06.md`) |
| 07 | 509–511 | 1760–2049 | 125–145 | done (291 rows: 2 removed, 3 added (leaf 509's first line, which the OCR lost); ch. 21 has 22 verses, KJV 22:12 = 1738 23:1; `reader-07.md`) |
| 08 | 512–514 | 2050–2345 | 145–166 | done (293 rows: 7 removed, 4 added; `\c 24` added at 512 col. 0 line 51; 24:12–22 margins in the gutter; `reader-08.md`) |
| 09 | 515–517 | 2346–2631 | 166–186 | done (288 rows: 0 removed, 2 added; footnote b) *Heb. Iudææ.* after *L. G.* (26:1); KJV 26:23 = 1738 27:1, 27:9 = 28:1, 28:27 = 29:1; `reader-09.md`) |
| 10 | 518–520 | 2632–2932 | 186–208 | done (301 rows: 3 removed, 3 added; 30:2–5 and 31:2–3 numerals not seen, placed by sense and 1750; a possible accent at row 2761; `reader-10.md`) |
| 11 | 521–523 | 2933–3227 | 208–229 | done (293 rows: 5 removed, 3 added, row 2941 moved to col. 1; footnotes a), b); 32:20–31 numerals in the fold; **the Prayer of Manasses inserted in ch. 33 after *in hunc modum: L.*, numbered 33:13ff.**; `reader-11.md`) |
| 12 | 524–526 | 3228–3528 | 229–250 | done (299 rows: 3 removed, 1 added; the prayer ends at 33:25 *Amen. H.*; ch. 33 has 35 verses (26–35 = KJV 13b–25), ch. 34 33 divided otherwise; `reader-12.md`) |
| 13 | 527–528 | 3529–3705 | 250–263 | done (170 rows: 10 removed, 3 added; footnote c) on *octauum* 36:9; ch. 35 has 26 verses (its 26 = KJV 26–27); the book ends above a woodcut, catchword *ESDRAE*; `reader-13.md`) |

Merged 2026-11-25 (`merge.py`: 3,699 rows, 2,821 changed, 40 added, 45 removed; one of Claude's corrections after
looking at the readers' doubts on the page, `FIXES`: row 258 *superincũmbebat*, a tilde printed over the *u*);
`draft --from-ocr` and `orig --read-lines` built. Versification by four aligners, one at a time (`ALIGN.md`):

| Aligner | Chapters | State |
|---|---|---|
| 1 | 1–9 | done (46 edits: 22 split, 23 merge, 1 chapter (KJV 9:31 = 1738 10:1); `align-1.md`) |
| 2 | 10–18 | done (60 edits: 28 split, 30 merge, 1 chapter (KJV 12:16 = 1738 13:1), 1 opens (1738 18:37 = KJV 19:1); `align-2.md`) |
| 3 | 19–27 | done (39 edits: 15 split, 20 merge, 4 chapter (23:1, 25:1, 27:1, 28:1); `align-3.md`) |
| 4 | 28–36 | |
