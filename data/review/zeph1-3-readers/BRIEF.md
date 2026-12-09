# Zephaniah, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Zephaniah (*SOPHONIAS*), leaves 1051–1054

- Voted file `data/witnesses/read-1738/Zeph1-3.voted.tsv` (247 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1051 2–45, 1052 46–137, 1053 138–234, 1054 235–247.
- Wikisource has Zephaniah (`data/witnesses/wikisource/Zeph.tsv`); `Zeph1-3.doubts.tsv` lists 21 places the other witnesses agree against
  the vote: settle each on the page. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Zeph.tsv`.
- Leaf 1051: Habakkuk ends on it; *SOPHONIAS* begins near col. 0 line 73: leave Habakkuk out; the head, *CAPVT I.* and any argument
  may be missing from the vote: read them, in page order, as `+` rows. Check each row's column: the vote mixes them on 1053 (row 175 runs two
  columns together; line numbers jump).
- Leaf 1054: Zephaniah ends (3:20); then *HAGGAEVS* begins: leave Haggai out. The vote may stop before Zephaniah's end: add the missing
  lines as `+` rows.
- One `\c N` row per chapter, 1–3, where 1738 prints *CAPVT N.*; `#N` verse numbers where its margin puts them.
- Footnotes (lettered *u)*, *x)*…), catchwords and signatures at the foot as Hosea's (`%` rows).
- Sheets `sources/archive/crops/sheets/lines/Zeph1-3.voted-NNN.jpg` (14 rows each, 001–018); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/zeph1-3-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
