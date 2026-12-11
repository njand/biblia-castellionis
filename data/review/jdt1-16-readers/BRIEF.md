# Judith, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/1esd1-9-readers/BRIEF.md` and
`data/review/tob1-14-readers/BRIEF.md` first, then the briefs they point to: their rules apply unchanged.** Model of notes:
`data/review/tob1-14-readers/reader-0N.md`. **Read only; edit no repo file except your own output files; do not run
`pipeline lines`.** Save `.partial` files after every column.

## What differs for Judith (*IVDITHA.*), leaves 586–605

- OSIS `Jdt`. Voted file `data/witnesses/read-1738/Jdt1-16.voted.tsv` (row numbers are file lines; header = line 1). Rows per
  leaf: 586 2–24, 587 25–122, 588 123–221, 589 222–321, 590 322–419, 591 420–515, 592 516–617, 593 618–716, 594 717–816,
  595 817–908, 596 909–1010, 597 1011–1105, 598 1106–1201, 599 1202–1301, 600 1302–1398, 601 1399–1496, 602 1497–1593,
  603 1594–1690, 604 1691–1788, 605 1789–1873. Chapter rows found by the vote: `\c 1` row 2, `\c 2` 85, `\c 3` 194, `\c 5` 355,
  `\c 6` 488, `\c 7` 637, `\c 8` 826, `\c 9` 1029, `\c 10` 1128, `\c 11` 1247, `\c 12` 1369, `\c 13` 1453, `\c 14` 1564,
  `\c 15` 1676, `\c 16` 1768. **No `\c 4` was found** (it falls between rows 226 and 355, leaf 589 or 590): add it where 1738 prints
  *CAPVT IV.*. Check every chapter row against the page.
- Witnesses in the vote: 1738's OCR, 1750 (`sources/archive/1750/text.txt`) and Wikisource (`data/witnesses/wikisource/Jdt.tsv`,
  which follows 1738 loosely: never trust it over the page); no 1726. Parallels: `sources/parallel/<vulgate|lxx|web>/Jdt.tsv`
  (the Vulgate's and the Greek's numbering differ a lot in Judith). Use them to catch missing lines, never to change a word.
  `Jdt1-16.doubts.tsv` lists 160 places where the others agree against the vote: settle each on the page.
- Leaf 586: Tobit ends on it: leave it out. Judith's head *IVDITHA.*, *CAPVT I.* and chapter summaries are removed, as in Tobit;
  the vote's first rows may hold summary words: sort out where the text begins. Leaf 605: Judith ends (16:25 or so, *ad hanc
  diem colitur.*); then Esther's additions follow on 606: leave them out.
- **Castellio's *G.*/*L.*/*H.* marks** are frequent in Judith (the vote shows *G.* at rows 226, 426, 1308, 1536, 1627, *L.* at 441,
  620, 630, 1064, 1180, …): keep every one exactly where the page prints it, and list them in your notes by verse.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, in order, and `#N` verse numbers where 1738's margin puts them.
  Report 1738's chapter and verse numbering exactly as printed (say whether it follows the Vulgate's, the Greek's or neither);
  do not renumber.
- Footnotes (lettered), catchwords and signatures as `%` rows; asterisks with no footnote taken out and listed.
- Long ſ against f: ſ has no crossbar to the right; f has one (3 Esdras's phase 1 read three ſ words as f: check every f).
- Sheets `sources/archive/crops/sheets/lines/Jdt1-16.voted-NNN.jpg` (14 rows each; row r is on sheet (r-1)//14; they may
  still be rendering when you start: begin with the whole pages `sources/archive/crops/1738-page-0LLL.jpg`, cropping lines
  yourself with ffmpeg if needed).

## Output (in `data/review/jdt1-16-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–122 | 586 (Judith's part) – 587 |
| 02 | 123–321 | 588–589 |
| 03 | 322–515 | 590–591 |
| 04 | 516–716 | 592–593 |
| 05 | 717–908 | 594–595 |
| 06 | 909–1105 | 596–597 |
| 07 | 1106–1301 | 598–599 |
| 08 | 1302–1496 | 600–601 |
| 09 | 1497–1690 | 602–603 |
| 10 | 1691–1873 | 604–605 (Judith's part) |
