# 1 Maccabees, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux; bash, `python`, ffmpeg at `/usr/bin/ffmpeg`). Scratch files
go in your own folder `/tmp/claude-1000/s/822277085479/scratchpad/r<NN>/`, never in the repo. **Read
`data/review/2esd1-16-readers/BRIEF.md` (4 Esdras, the closest model) and the briefs it points to first
(`1esd1-9-readers/`, then `tob1-14-`, `zech1-14-`, `amos1-9-`, `hos1-14-readers/` and theirs): their rules apply unchanged,
except that their Windows paths are this repo's paths here.** Model of notes: `data/review/2esd1-16-readers/reader-14.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `reader-NN.tsv.partial`
and `reader-NN.md.partial` after every column, so a reader cut off can be resumed from them.

## What differs for 1 Maccabees (*MACHABAEORVM LIBER I.*), leaves 1096–1129

- OSIS `1Macc`. Voted file `data/witnesses/read-1738/1Macc1-16.voted.tsv` (row numbers are file lines; header = line 1;
  columns `leaf column line text`). Rows per leaf: 1096 2–64, 1097 65–167, 1098 168–263, 1099 264–365, 1100 366–463,
  1101 464–566, 1102 567–662, 1103 663–765, 1104 766–860, 1105 861–964, 1106 965–1064, 1107 1065–1167, 1108 1168–1269,
  1109 1270–1344, 1110 1345–1441, 1111 1442–1537, 1112 1538–1633, 1113 1634–1736, 1114 1737–1838, 1115 1839–1941,
  1116 1942–2044, 1117 2045–2140, 1118 2141–2243, 1119 2244–2345, 1120 2346–2448, 1121 2449–2550, 1122 2551–2645,
  1123 2646–2746, 1124 2747–2838, 1125 2839–2938, 1126 2939–3030, 1127 3031–3125, 1128 3126–3222, 1129 3223–3229.
- Chapter rows found by the vote: `\c 1` row 2, `\c 2` 190, `\c 3` 393, `\c 4` 599, `\c 5` 795, `\c 6` 1037, `\c 7` 1273,
  `\c 8` 1428, `\c 9` 1548, `\c 11` 2132, `\c 13` 2594, `\c 14` 2784, `\c 15` 2971, `\c 16` 3126. **The vote missed two
  headings**: chapter 10's is row 1804 (*CAPVT X.*, leaf 1114 col. 1; rows 1805–1810 or so are its summary), and chapter
  12's is somewhere on leaf 1120 (the running-head scan saw *CAPVT XII.* there). Set `\c 10` and `\c 12` where the page
  prints them. Check every chapter row against the page.
- **Leaf 1109's column 1 has only 31 voted rows** (column 0 has 44; full columns have about 51): the OCR lost lines there.
  Reader 07: read the whole leaf on the image and add every line the vote lacks as `+` rows, in page order.
- **No Wikisource and no 1726** (the vote has 1,630 words unknown and only 558 from 1750): read every word against the page.
  1750 OCR: `sources/archive/1750/text.txt`, 1 Maccabees at about lines 143360–147900, with its margin numbers; 1750 sets
  4 Esdras line for line with 1738 and may set 1 Maccabees so too (check where you use it). Parallels:
  `sources/parallel/vulgate/1Macc.tsv` (Clementine), `lxx/1Macc.tsv` (Brenton's Greek) and `web/1Macc.tsv` (English);
  verses per chapter, Vulgate: 67 70 60 61 68 63 50 32 73 89 74 54 54 49 41 24; the Greek and the WEB the same except
  1:64 and 13–14 with 53. Use them to catch missing lines and to report 1738's numbering, never to change a word.
- **Leaf 1096 (reader 01)**: 4 Esdras's last ten lines stand above the ornament (already read with 4 Esdras): leave them
  out. Report the book's head exactly as printed (*MACHABAEORVM / LIBER I.* or as it is) for the title; its *CAPVT I.* and
  the chapter summary are removed, as before. 1:1 begins *ALEXANDER* (drop capital) and has a footnote *l)* (*videlicet regni
  Græcorum.*, per 4 Esdras's reader 14): keep it as a `%` row.
- **Leaf 1129 (reader 16)**: 1 Maccabees ends at its top (7 voted rows), then *MACHABAEORVM LIBER II.* begins: read every
  line of 1 Maccabees there, say exactly what stands between its last verse and 2 Maccabees' title (*FINIS*, an ornament, a
  blank), and leave 2 Maccabees out.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, in order, and `#N` verse numbers where 1738's margin puts them.
  Report 1738's numbering exactly as printed (whether it follows the Vulgate's, the Greek's or neither: give each chapter's
  count and where it divides otherwise); do not renumber. Where the gutter or the image's edge hides the margin, place the
  number from 1750's margin, the visible fragments and the parallels, at a sentence start, and list each such place.
- Running heads (*MACHABAEORVM* / *LIBER I. Cap. N.*), page numbers, catchwords and signatures: running heads and page
  numbers out; catchwords and signatures as `%` rows. Chapter summaries (italic, under each *CAPVT*) are not text: out.
- Footnotes (lettered) as `%` rows, their calls taken out of the text; asterisks with no footnote taken out and listed;
  *G.*/*L.*/*H.* marks and parentheses kept exactly where printed and listed by verse.
- Paragraph indents: check every column's left edge; mark an indented line as the briefs say and list each.
- Long ſ against f: ſ has no crossbar to the right; f has one (check every f and every ſ, especially in *sit*/*fit*,
  *sons*, *fecit*, *fines*/*sines*, *filius*, *fuit*). Misprints kept as printed (decision 58), each listed.
- Sheets `sources/archive/crops/sheets/lines/1Macc1-16.voted-NNN.jpg` (14 rows each, numbered from 001; check the row
  numbers printed on the sheet). They may still be rendering when you start: begin with the whole pages
  `sources/archive/crops/1738-page-LLLL.jpg` (fetch a missing one with
  `python -c "from pipeline import archive; archive.page_image('1738', LEAF)"`) and crop bands yourself with ffmpeg
  (e.g. `ffmpeg -loglevel error -y -i PAGE -vf "crop=W:H:X:Y,scale=iw*2:-1" OUT.png`), reading each column in bands of
  about eight lines so every letter and stop is legible.

## Output (in `data/review/1macc1-16-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows, every voted row of your range
either kept (corrected) or left out) and `reader-NN.md` notes (what you changed by kind, chapter rows, the numbering, marks,
footnotes, indents, misprints kept, doubts left). Delete your `.partial` files once the final ones are written. Final
message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–263 | 1096 (1 Maccabees' part), 1097–1098 |
| 02 | 264–463 | 1099–1100 |
| 03 | 464–662 | 1101–1102 |
| 04 | 663–860 | 1103–1104 |
| 05 | 861–1064 | 1105–1106 |
| 06 | 1065–1269 | 1107–1108 |
| 07 | 1270–1441 | 1109 (column 1 short: read on the page), 1110 |
| 08 | 1442–1633 | 1111–1112 |
| 09 | 1634–1838 | 1113–1114 (`\c 10` at row 1804) |
| 10 | 1839–2044 | 1115–1116 |
| 11 | 2045–2243 | 1117–1118 |
| 12 | 2244–2448 | 1119–1120 (`\c 12` on 1120) |
| 13 | 2449–2645 | 1121–1122 |
| 14 | 2646–2838 | 1123–1124 |
| 15 | 2839–3030 | 1125–1126 |
| 16 | 3031–3229 | 1127–1129 (1 Maccabees' part of 1129) |
