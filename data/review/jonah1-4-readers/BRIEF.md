# Jonah, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/hos1-14-readers/BRIEF.md` first (Hosea's),
then the Ezekiel and Jeremiah briefs it points to: their rules apply unchanged.** Model of notes: `data/review/amos1-9-readers/reader-04.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Jonah (*IONAS*), leaves 1040–1042

- Voted file `data/witnesses/read-1738/Jonah1-4.voted.tsv` (178 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1040 2–59, 1041 60–153, 1042 154–178. `Jonah1-4.doubts.tsv` has 6 doubts.
- **Leaf 1040**: Obadiah ends at col. 1 line 46 above the title *IONAS.* (Obadiah is another reader's: leave its lines out). Below the title:
  *CAPVT I.*, the italic summary (remove), then 1:1 with its drop capital (col. 0 from line 75). **The OCR orders this page oddly**: col. 1's
  lines below the title (48–66 in the OCR's numbering) carry 1:4–8, and lines 55–56 run the two columns together. Put every row in page order
  (col. 0 below the title, then col. 1 below the title), one row per printed line, `+` for lines the vote lacks; Jonah's footnotes on 1040 as `%`
  rows after col. 1 (row 58 is a footnote line).
- **Leaf 1042**: Jonah ends in col. 0 (row 178 *me. Nam … viuere*, then 4:9–11); Micah follows (its title *MICHAEAS.*): leave Micah out. If Jonah's
  last lines run past row 178 on 1042, add them as `+` rows.
- Wikisource has Jonah (`data/witnesses/wikisource/Jonah.tsv`), for wording doubts only: the page is the answer. 1750 OCR:
  `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Jonah.tsv`. Report where 1738 numbers otherwise than the
  KJV (the Hebrew has 1:17 as 2:1 and 2:1–10 as 2:2–11: note what 1738 does). Jonah's psalm (2:2–9) is verse in the BSB: transcribe the lines
  as printed (1738 sets it as prose or verse: say which).
- Sheets `sources/archive/crops/sheets/lines/Jonah1-4.voted-NNN.jpg` (001–013); whole pages `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/jonah1-4-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–59 | 1040 (Jonah's part) |
| 02 | 60–178 | 1041–1042 (Jonah's part) |
