# Wisdom, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/jdt1-16-readers/BRIEF.md`,
`data/review/1esd1-9-readers/BRIEF.md` and `data/review/tob1-14-readers/BRIEF.md` first, then the briefs they point to:
their rules apply unchanged.** Model of notes: `data/review/jdt1-16-readers/reader-0N.md`. **Read only; edit no repo file
except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Wisdom (*SOLOMONIS SAPIENTIA.*), leaves 756–772

- OSIS `Wis`. Voted file `data/witnesses/read-1738/Wis1-19.voted.tsv` (row numbers are file lines; header = line 1). Rows per
  leaf: 756 2–62, 757 63–153, 758 154–248, 759 249–344, 760 345–438, 761 439–539, 762 540–640, 763 641–738, 764 739–834,
  765 835–926, 766 927–1022, 767 1023–1124, 768 1125–1223, 769 1224–1316, 770 1317–1413, 771 1414–1509, 772 1510–1571.
  Chapter rows found by the vote: `\c 1` row 2, `\c 2` 66, `\c 3` 145, `\c 4` 202, `\c 5` 266, `\c 6` 345, `\c 7` 418,
  `\c 8` 516, `\c 10` 649, `\c 11` 721, `\c 12` 809, **row 905 voted `\c 10`: surely *CAPVT XIII.*, correct it to `\c 13`**,
  `\c 14` 980, `\c 15` 1087, `\c 17` 1286, `\c 18` 1366, `\c 19` 1462. **No `\c 9`** (between rows 516 and 649, leaf 762 or
  763) **and no `\c 16`** (between rows 1087 and 1286, leaf 768 or 769): add each where 1738 prints the *CAPVT*. Check every
  chapter row against the page.
- Witnesses in the vote: 1738's OCR, 1750 (`sources/archive/1750/text.txt`) and Wikisource (`data/witnesses/wikisource/Wis.tsv`;
  never trust it over the page); no 1726. Parallels: `sources/parallel/<vulgate|lxx|web>/Wis.tsv`. Use them to catch missing
  lines, never to change a word. `Wis1-19.doubts.tsv` lists 120 places where the others agree against the vote: settle each on
  the page.
- Leaf 756: the book opens with its titles and *IN SOLOMONIS SAPIENTIAM ARGVMENTVM.* and an italic summary of the whole book,
  then *CAPVT I.* and its summary: none of these is text (decision 67; as Ecclesiastes and Judith): leave them out, and say in
  your notes what 756 prints above 1:1. Leaf 772: Wisdom ends (19:21 or 19:22, depending on 1738's numbering); then Sirach's
  *SAPIENTIA IOSVAE SIRACHI FILII. INTERPRETIS GRAECI PRAEFATIO.* begins: leave it out.
- **Castellio's *G.*/*L.*/*H.* marks** (the vote shows a few *G.* and one *L.*): keep every one exactly where the page prints it,
  and list them in your notes by verse.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, in order, and `#N` verse numbers where 1738's margin puts them.
  Report 1738's chapter and verse numbering exactly as printed (say whether it follows the Vulgate's, the Greek's or neither);
  do not renumber.
- Footnotes (lettered), catchwords and signatures as `%` rows; asterisks with no footnote taken out and listed.
- Long ſ against f: ſ has no crossbar to the right; f has one (check every f).
- Sheets `sources/archive/crops/sheets/lines/Wis1-19.voted-NNN.jpg` (14 rows each; row r is on sheet (r-1)//14; they may still
  be rendering when you start: begin with the whole pages `sources/archive/crops/1738-page-0LLL.jpg`, cropping lines yourself
  with ffmpeg if needed).

## Output (in `data/review/wis1-19-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–153 | 756–757 |
| 02 | 154–344 | 758–759 |
| 03 | 345–539 | 760–761 |
| 04 | 540–738 | 762–763 |
| 05 | 739–926 | 764–765 |
| 06 | 927–1124 | 766–767 |
| 07 | 1125–1316 | 768–769 |
| 08 | 1317–1571 | 770–772 (Wisdom's part) |
