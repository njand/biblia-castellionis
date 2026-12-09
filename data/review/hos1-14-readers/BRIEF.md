# Hosea, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/ezek1-48-readers/BRIEF.md`
first, then `data/review/jer1-52-readers/BRIEF.md` (the full brief): their rules apply unchanged** (write each line
exactly as 1738 prints it; s for ſ, & → et, q; → que, ligatures written out; verse starts `#N` from the margin;
footnotes as `%` rows after col. 1; G./L./H. marks kept; catchwords as `%` rows; indents listed; `.partial` files
after every column). Model of notes: `data/review/dan1-14-readers/reader-09.md`. **Read only; edit no repo file
except your own output files; do not run `pipeline lines`.**

**Save as you go**: after every column write `reader-NN.partial.tsv` (rows done so far) and a short
`reader-NN.partial.md` (last row done), so nothing is lost if the session stops (a quota reset is close).

## What differs for Hosea (*OSEA*), leaves 1021–1029

- Voted file `data/witnesses/read-1738/Hos1-14.voted.tsv` (728 lines; header = line 1; row numbers are file lines).
  Rows per leaf: 1021 2–19, 1022 20–113, 1023 114–204, 1024 205–288, 1025 289–368, 1026 369–456, 1027 457–547,
  1028 548–634, 1029 635–728. `Hos1-14.doubts.tsv` has two doubts (1021 *due/duc*, 1022 *nee/nec*).
  The vote's chapter list lacks `\c 3` and `\c 5`: add `+ \c N` rows where the page's *CAPVT* stands, and any
  other missing ones; remove headings, italic chapter summaries, running heads and page numbers.
- Sheets `sources/archive/crops/sheets/lines/Hos1-14.voted-NNN.jpg` (14 rows each, 001–051); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg` (e.g. `1738-page-1021.jpg`); zoom with ffmpeg.
- Leaf 1021 col. 0 begins with the end of Bel (Daniel 14), then an ornament, the head *OSEA* and *CAPVT I.*: Hosea
  begins there. Read only Hosea's lines (the vote starts at `\c 1`; check nothing of Daniel crept in, and that no
  Hosea line on the leaf is missing).
- Leaf 1029 ends Hosea 14 (*… et fontes offendunt.* or so), then the head *IOEL*: remove that and anything of Joel.
- Wikisource has Hosea (`data/witnesses/wikisource/Hos.tsv`), useful for wording doubts, never as the answer: the page
  is. 1750 OCR: `sources/archive/1750/text.txt` (search for a phrase). KJV/BSB/Vulgate:
  `sources/parallel/<kjv|bsb|vulgate>/Hos.tsv`. Report where 1738 numbers verses otherwise than the KJV (the
  Hebrew/Vulgate differ at 1:10–2:1 = 2:1–2, 11:12 = 12:1, 13:16 = 14:1; note what 1738 does).
- Check that no line is missing: compare your rows' text with the BSB/KJV for omissions at least verse by verse.

## Output (in `data/review/hos1-14-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as
in the Jeremiah brief (rows, verse numbers and which are uncertain, gutter/cut letters restored, readings kept as
printed, indents, footnotes, marks, counts). Delete your `.partial` files once the final ones are written. Final
message: a few lines (rows written/changed, anything uncertain).
