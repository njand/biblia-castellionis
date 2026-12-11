# 3 Esdras, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/tob1-14-readers/BRIEF.md`,
`data/review/zech1-14-readers/BRIEF.md`, `data/review/amos1-9-readers/BRIEF.md` and `data/review/hos1-14-readers/BRIEF.md`
first, then the briefs they point to: their rules apply unchanged.** Model of notes: `data/review/tob1-14-readers/reader-0N.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for 3 Esdras (*ESDRAE LIBER III.*), leaves 554–571

- OSIS `1Esd` (the Greek 1 Esdras, the Vulgate's 3 Esdras). Voted file `data/witnesses/read-1738/1Esd1-9.voted.tsv` (row numbers
  are file lines; header = line 1). Rows per leaf: 554 2–55, 555 56–165, 556 166–262, 557 263–365, 558 366–456, 559 457–560,
  560 561–662, 561 663–760, 562 761–862, 563 863–962, 564 963–1063, 565 1064–1152, 566 1153–1254, 567 1255–1356,
  568 1357–1457, 569 1458–1555, 570 1556–1646, 571 1647–1648. Chapter rows found by the vote: `\c 1` row 2, `\c 2` 256, `\c 3` 381,
  `\c 4` 452, `\c 5` 672, `\c 6` 918, `\c 7` 1070, `\c 8` 1122, `\c 9` 1479 (check each against the page).
- **No Wikisource and no 1726 for this book**: the vote rests on 1738's own OCR and 1750 alone (945 words unknown), so expect more
  misreadings than in Tobit, and read every word against the page. 1750 OCR: `sources/archive/1750/text.txt`. Parallels:
  `sources/parallel/lxx/1Esd.tsv` (Brenton's Greek) and `sources/parallel/web/1Esd.tsv` (English), Greek numbering, 9 chapters,
  448 verses; the Clementine Vulgate here lacks 3 Esdras. Use them to catch missing lines, never to change a word.
- Leaf 554: 2 Esdras (Nehemiah) ends on it: leave it out. 3 Esdras's head *ESDRAE LIBER III.*, its *CAPVT I.* and the chapter
  summaries are removed, as in Tobit (the vote put the head at row 43 and summary words in rows 3–7: sort out where the book begins).
  Leaf 571: 3 Esdras ends (9:55 or so); then *TOBIAS.* begins: leave Tobit out.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, in order, and `#N` verse numbers where 1738's margin puts them.
  Report 1738's chapter and verse numbering exactly as printed (say whether it follows the Greek's, as in the parallels); do not
  renumber.
- Footnotes (lettered, e.g. row 1110 near 7:9), catchwords and signatures as `%` rows; asterisks with no footnote taken out and
  listed; *G.*/*L.*/*H.* marks kept and listed.
- Sheets `sources/archive/crops/sheets/lines/1Esd1-9.voted-NNN.jpg` (14 rows each; row r is on sheet (r-1)//14; they may still be
  rendering when you start: begin with the whole pages `sources/archive/crops/1738-page-0LLL.jpg`, cropping lines yourself with
  ffmpeg if needed).

## Output (in `data/review/1esd1-9-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–165 | 554 (3 Esdras's part) – 555 |
| 02 | 166–365 | 556–557 |
| 03 | 366–560 | 558–559 |
| 04 | 561–760 | 560–561 |
| 05 | 761–962 | 562–563 |
| 06 | 963–1152 | 564–565 |
| 07 | 1153–1356 | 566–567 |
| 08 | 1357–1555 | 568–569 |
| 09 | 1556–1648 | 570–571 (3 Esdras's part) |
