# Haggai, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Haggai (*HAGGAEVS*), leaves 1054–1056

- Voted file `data/witnesses/read-1738/Hag1-2.voted.tsv` (172 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1054 2–68, 1055 69–170, 1056 171–172.
- **The vote is poor at the start**: rows 2–38 on leaf 1054 col. 0 are mostly Zephaniah's end (misplaced `\c 1`, `#4`, `#6`): remove every
  Zephaniah line. Haggai's head *HAGGAEVS* is at col. 1 line 29; *CAPVT I.*, any argument and 1:1 after it may be missing: read them as `+`
  rows, in page order.
- **The vote likely stops short at the end**: Haggai ends with 2:23 on leaf 1056 (before *ZACHARIAS*); add every missing line as `+` rows
  (leaf, column, line as printed). Leave Zechariah out.
- Wikisource has Haggai (`data/witnesses/wikisource/Hag.tsv`); `Hag1-2.doubts.tsv` lists 16 places the other witnesses agree against the
  vote: settle each on the page. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Hag.tsv`.
- One `\c N` row per chapter, 1–2, where 1738 prints *CAPVT N.*; `#N` verse numbers where its margin puts them. 1738 may follow the
  Hebrew (KJV 1:15 = Hebrew 1:15, and the Vulgate's 2:1 = KJV 1:15b?): report the verse starts as printed.
- Footnotes, catchwords and signatures at the foot as Hosea's (`%` rows).
- Sheets `sources/archive/crops/sheets/lines/Hag1-2.voted-NNN.jpg` (14 rows each, 001–013); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/hag1-2-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
