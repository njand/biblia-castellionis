# Joel, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/hos1-14-readers/BRIEF.md` first (Hosea's), then
the Ezekiel and Jeremiah briefs it points to: their rules apply unchanged.** Model of notes: `data/review/hos1-14-readers/reader-01.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Joel (*IOEL*), leaves 1030–1032 (and the top of 1033)

- Voted file `data/witnesses/read-1738/Joel1-3.voted.tsv` (261 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1030 2–81, 1031 82–171, 1032 172–259, 1033 260–261 (only Amos's running head: remove). `Joel1-3.doubts.tsv` has 16 doubts.
  **The OCR runs the two columns together on some lines** (e.g. leaf 1031 rows near col. 0 lines 22, 35–36 carry col. 1 words): split
  them, give each column's line its own row (a `+` row for a line the vote lacks), and check every line.
- Sheets `sources/archive/crops/sheets/lines/Joel1-3.voted-NNN.jpg` (14 rows each, 001–019); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Leaf 1030 begins with the head *IOEL.* and *CAPVT I.* (the catchword *IOEL.* ended Hosea on 1029). Check where Joel ends: on 1032, or
  over onto 1033 (whose head is *AMOSVS.*). If Joel goes on to 1033, the reader of 1032 reads Joel's lines on 1033 too, adding `+` rows.
- Wikisource has Joel (`data/witnesses/wikisource/Joel.tsv`), for wording doubts only: the page is the answer. 1750 OCR:
  `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Joel.tsv`. Report where 1738 numbers verses
  otherwise than the KJV (the Hebrew's 3:1–5 = KJV 2:28–32 and its 4:1–21 = KJV 3:1–21; note what 1738 does).
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/joel1-3-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–81 | 1030 |
| 02 | 82–171 | 1031 |
| 03 | 172–261 | 1032 (and Joel's part of 1033, if any) |
