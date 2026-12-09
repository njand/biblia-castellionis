# Micah, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Micah (*MICHAEAS*), leaves 1042–1047

- Voted file `data/witnesses/read-1738/Mic1-7.voted.tsv` (459 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1042 2–69, 1043 70–164, 1044 165–256, 1045 257–346, 1046 347–435, 1047 436–459.
- **Wikisource has no Micah**, so the vote rests on 1738's OCR and 1750 alone: read every word on the page with extra care; the page is
  the only answer. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Mic.tsv`.
- **The vote is poor here**: its chapter markers are misplaced (it has `\c 4` and `\c 1` among Jonah's last lines on 1042, `\c 2` twice,
  no `\c 3`). Put `\c N` rows where 1738 prints *CAPVT N.* (one `\c` row per chapter, 1–7, in order; remove the vote's wrong ones) and the
  `#N` verse numbers where 1738's margin puts them.
- Leaf 1042: rows 2–55 are **Jonah 4** (already read): remove them. Micah's head *MICHAEAS* is at col. 1 line 64; the lines after it
  (*CAPVT I.*, any argument, 1:1–1:4) are missing from the vote up to line 78: read them, in page order, as `+` rows.
- Leaf 1047: Micah ends with 7:20 (*…iurasti iam olim.*); then Nahum begins (*NAHVMVS*): leave Nahum out. The vote's leaf 1047 rows may
  have their columns wrong: give each row its true column and line.
- The OCR may run the two columns together on some lines: split them, one row per printed line (`+` for a line the vote lacks).
- Footnotes (lettered *a)*, *b)*…), catchwords and signatures at the foot of each page as Hosea's (`%` rows).
- Sheets `sources/archive/crops/sheets/lines/Mic1-7.voted-NNN.jpg` (14 rows each, 001–033); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Report where 1738 numbers verses otherwise than the KJV (chapter starts, verse numbers in the margin; Micah 5:1 is the Hebrew's 4:14).
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/mic1-7-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–164 | 1042 (Micah's part) – 1043 |
| 02 | 165–346 | 1044–1045 |
| 03 | 347–459 | 1046–1047 (Micah's part) |
