# Amos, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/hos1-14-readers/BRIEF.md` first (Hosea's),
then the Ezekiel and Jeremiah briefs it points to: their rules apply unchanged.** Model of notes: `data/review/hos1-14-readers/reader-01.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Amos (*AMOSVS*), leaves 1033–1039

- Voted file `data/witnesses/read-1738/Amos1-9.voted.tsv` (588 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1033 2–83, 1034 84–169, 1035 170–260, 1036 261–353, 1037 354–445, 1038 446–529, 1039 530–588.
- **Wikisource has no Amos**, so the vote rests on 1738's OCR and 1750 alone (no doubts file entries): read every word on the page with
  extra care; the page is the only answer. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Amos.tsv`.
- Leaf 1033: the vote puts Amos at the top (col. 0 line 5, `\c 1`); lines 1–12 (the head, *CAPVT I.*, any argument)
  may be missing from the vote: read them, in page order. Joel ends on 1032 by the vote; if any of Joel's last lines are on 1033, say so
  in your notes and leave them out.
- Leaf 1039: **Amos ends at col. 1 line 38 (*…inquit Ioua Deus tuus.*)**; rows 566–588 are Obadiah's argument and text: remove them (and
  any Obadiah line you see). Footnotes and catchwords at the foot of each page as Hosea's.
- The OCR may run the two columns together on some lines: split them, one row per printed line (`+` for a line the vote lacks).
- Sheets `sources/archive/crops/sheets/lines/Amos1-9.voted-NNN.jpg` (14 rows each, 001–042); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Report where 1738 numbers verses otherwise than the KJV (chapter starts, verse numbers in the margin).
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/amos1-9-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–169 | 1033–1034 |
| 02 | 170–353 | 1035–1036 |
| 03 | 354–445 | 1037 |
| 04 | 446–588 | 1038–1039 (Amos's part) |
