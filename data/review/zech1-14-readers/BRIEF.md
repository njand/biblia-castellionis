# Zechariah, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`; the latest readers' notes (`data/review/mic1-7-readers/reader-0N.md`) show how this run's
readers handled cut margins and run-together columns. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Zechariah (*ZACHARIAS*), leaves 1056–1065

- Voted file `data/witnesses/read-1738/Zech1-14.voted.tsv` (843 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1056 2–77, 1057 78–160, 1058 161–251, 1059 252–340, 1060 341–435, 1061 436–523, 1062 524–622, 1063 623–715, 1064 716–809, 1065 810–843.
- **Wikisource has no Zechariah**, so the vote rests on 1738's OCR and 1750 alone (no doubts): read every word on the page with extra care;
  the page is the only answer. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Zech.tsv`.
- **The vote's chapter markers may be wrong** (one at 1061 col. 0 line 97 is OCR junk): put one `\c N` row per chapter, 1–14, where 1738 prints
  *CAPVT N.* (in order; remove the vote's wrong ones) and the `#N` verse numbers where 1738's margin puts them (the vote's are often wrong).
- Leaf 1056: Haggai ends on it (*…niam te delegi, inquit armipotens / Ioua.*): leave Haggai out; Zechariah's head *ZACHARIAS.*, *CAPVT I.* and its
  summary: the head and the summaries of every chapter are removed (as all the readers' briefs say).
- Leaf 1065: Zechariah ends (14:21); then *MALACHIAS.* begins: leave Malachi out.
- The OCR may run the two columns together on some lines: split them, one row per printed line (`+` for a line the vote lacks); check that each
  row has its true column and line. Lines the vote lost (a whole column, the last lines of a page) are added as `+` rows in page order.
- Footnotes (lettered), catchwords and signatures at the foot of each page as Hosea's (`%` rows); asterisks with no footnote are taken out and
  listed in your notes.
- Sheets `sources/archive/crops/sheets/lines/Zech1-14.voted-NNN.jpg` (14 rows each); whole pages `sources/archive/crops/1738-page-0LLL.jpg`.
- Report where 1738 numbers verses otherwise than the KJV (chapter starts, verse numbers in the margin; the Hebrew and Vulgate begin chapter 2 at
  KJV 1:18).
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/zech1-14-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–160 | 1056 (Zechariah's part) – 1057 |
| 02 | 161–340 | 1058–1059 |
| 03 | 341–523 | 1060–1061 |
| 04 | 524–715 | 1062–1063 |
| 05 | 716–843 | 1064–1065 (Zechariah's part) |
