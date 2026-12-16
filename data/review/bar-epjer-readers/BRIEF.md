# The Letter of Jeremiah and Baruch, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/sir1-51-readers/BRIEF.md`,
`data/review/wis1-19-readers/BRIEF.md`, `data/review/jdt1-16-readers/BRIEF.md` and the briefs they point to first: their
rules apply unchanged** (one row per printed line; the words exactly as printed, s for ſ, u/v and i/j as printed, misprints
kept; `%` rows for titles, running heads, catchwords, footnotes; chapter summaries left out; `#N` where the margin prints a
verse number; Castellio's *G.*/*L.*/*H.* marks and parentheses kept where printed). Model of notes:
`data/review/sir1-51-readers/reader-0N.md`. **Read only; edit no repo file except your own output files; do not run
`pipeline lines`.** Save `.partial` files after every column.

## What differs here

- **Two books, two voted files.** 1738 prints the Letter as a book of its own, *IEREMIAE EPISTOLA* in the running head,
  before Baruch (Nathan, 2026-12-13: OSIS `EpJer`, its own book, 1738's own numbering; the Vulgate and the KJV make it
  Baruch 6). Then *BARVCHVS.*, chapters I–V. Ezekiel begins on leaf 945 below Baruch's end and is not read.
- `data/witnesses/read-1738/EpJer1.voted.tsv` (row numbers are file lines; header line 1; columns `leaf column line text`):
  938 rows 2–91, 939 92–193, 940 194–236. The Letter prints **no CAPVT**: row 2 is a `\c 1` the vote put at the first row;
  keep it as the first row. Leaf 938 opens with *G. L.* above the title *Exemplum Epistolæ, quam Ieremias ad abducendos
  Babylonem … mandatis habebat.*: that title as `%` rows (quote it whole in your notes, with the *G. L.* exactly as set; say
  whether those letters are Castellio's marks or something else), then an italic summary (*Peccatorum cumulus …*: not text,
  out), then the text from *PROPTER peccata*. The Letter ends in leaf 940's upper half, both columns, above the ornament.
- `data/witnesses/read-1738/Bar1-5.voted.tsv`: 940 rows 2–40, 941 41–126, 942 127–222, 943 223–322, 944 323–421,
  945 422–464. Chapter rows from the vote: `\c 1` 2, `\c 2` 94, `\c 3` 222, `\c 4` 321, `\c 5` 434: check each against
  the page. *BARVCHVS.* (the title on 940) as a `%` row. **Leaf 940, column 1: its rows 1–~16 (the Letter's end) are in
  the Letter's file, not Baruch's**: the Baruch file's column 1 starts below the ornament (row 39, *dim, paruis æque…*).
  Say what follows Baruch's last verse on 945.
- **Witnesses: only 1738's OCR and 1750** (`sources/archive/1750/text.txt`): no Wikisource, no 1726, so 0 doubts, and every
  line needs a careful reading on the page. Parallels for catching missing lines only, never for a word:
  `sources/parallel/<vulgate|lxx|web>/Bar.tsv` (there the Letter is Baruch 6).
- **The numbering**: report 1738's margin numbers exactly as printed, and compare the chapter lengths (the Letter: the
  Vulgate's Baruch 6 has 72 verses, the KJV 73). The Letter's margin seems uneven (938 left 1–12; 939 left column numbers
  near 14–21 but the right 37–43; 940 49–52): read every number and say what the sequence is; do not renumber. Where the
  gutter or the image's edge hides the margin, place the number from 1750's margin, at a sentence start, and list each.
- Footnotes (lettered, at the foot: e.g. 938 *c) sæculum vocat decem annos*, *d) simulacrorum*) as `%` rows, their calls
  taken out of the text.
- Long ſ against f: ſ has no crossbar to the right; f has one (check every f and ſ).
- Sheets `sources/archive/crops/sheets/lines/EpJer1.voted-NNN.jpg` and `Bar1-5.voted-NNN.jpg` (14 rows each; check the row
  numbers printed on the sheet). Whole pages `sources/archive/crops/1738-page-0LLL.jpg` (938–945 are there); crop lines
  yourself with ffmpeg where a sheet is unclear or a row is missing.

## Output (in `data/review/bar-epjer-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows; reader 01's rows are the Letter's
file's, readers 02–03's Baruch's) and `reader-NN.md` notes (what you changed by kind, chapter rows, the numbering, marks,
footnotes, doubts left). Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | file | rows | leaves |
|---|---|---|---|
| 01 | EpJer1 | 2–236 | 938–940 (the Letter) |
| 02 | Bar1-5 | 2–222 | 940 (Baruch's part)–942 |
| 03 | Bar1-5 | 223–464 | 943–945 (Baruch's part) |
