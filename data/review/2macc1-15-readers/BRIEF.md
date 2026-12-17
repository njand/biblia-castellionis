# 2 Maccabees, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/2esd1-16-readers/BRIEF.md` (4 Esdras,
the closest model) and the briefs it points to first: their rules apply unchanged.** Model of notes: `data/review/2esd1-16-readers/reader-0N.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.
1 Maccabees is being read on another workstation: do not touch any `1Macc` file.

## What differs for 2 Maccabees (*MACHABAEORVM LIBER II.*), leaves 1129–1154

- OSIS `2Macc`. Voted file `data/witnesses/read-1738/2Macc1-15.voted.tsv` (row numbers are file lines; header = line 1). Rows per
  leaf: 1129 2–66, 1130 67–161, 1131 162–262, 1132 263–358, 1133 359–456, 1134 457–558, 1135 559–660, 1136 661–756, 1137 757–852,
  1138 853–948, 1139 949–1027, 1140 1028–1119, 1141 1120–1220, 1142 1221–1316, 1143 1317–1410, 1144 1411–1511, 1145 1512–1609,
  1146 1610–1707, 1147 1708–1804, 1148 1805–1903, 1149 1904–1998, 1150 1999–2088, 1151 2089–2187, 1152 2188–2279, 1153 2280–2379,
  1154 2380–2408.
- Chapter rows found by the vote: `\c 1` row 2, `\c 2` 144, `\c 3` 275, `\c 4` 454, `\c 5` 676, `\c 6` 805, `\c 8` 1102,
  `\c 9` 1270, `\c 10` 1410, `\c 11` 1569, `\c 12` 1708, `\c 13` 1921, `\c 14` 2038, `\c 15` 2230. **The OCR missed chapter 7's
  heading** (leaves 1138–1139; the running heads say *Cap. 7.*): set `\c 7` there after checking the page. Check every chapter row
  against the page; row 2's `\c 1` is followed by summary words (*Antiochi mors. Abditur in puteo sacer…*): the chapter summaries
  are removed, as before.
- **No Wikisource and no 1726; little of 1750** (the vote has 1,193 words unknown and only 422 from 1750): read every word against
  the page. 1750 OCR: `sources/archive/1750/text.txt` has 2 Maccabees from about line 147892 (its head *LIBER II*) to about
  151170 (before Matthew), line for line with its margin numbers: use it where the scan cuts the text (gutters, edges, margin
  numerals). Parallels: the WEB's `sources/parallel/web/2Macc.tsv` (English), the Clementine Vulgate's
  `sources/parallel/vulgate/2Macc.tsv` and Brenton's Greek `sources/parallel/lxx/2Macc.tsv`; 15 chapters (the WEB 555 verses).
  Use them to catch missing lines and to place margin numerals the scan cuts, never to change a word.
- Leaf 1128: 1 Maccabees ends there (the vote has no row on it); **check its foot** and, if 2 Maccabees begins on it, add its lines
  as `+` rows before row 2. Report the book's head exactly as printed (for the title), and remove it from the text rows, with
  *CAPVT I.* and the summaries. Leaf 1154: the book ends above *FINIS.*; read the whole leaf and add any line of 2 Maccabees the
  vote lacks as `+` rows. 2 Maccabees 1:1–2:18 holds two letters and 2:19–32 the epitomist's preface; 15:37–39 his epilogue:
  keep whatever 1738 prints, as printed.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, `#N` verse numbers where 1738's margin puts them; report 1738's
  numbering exactly as printed (say where it departs from the Vulgate's and the WEB's), do not renumber.
- Footnotes, catchwords and signatures as `%` rows; asterisks with no footnote taken out and listed; *G.*/*L.*/*H.* marks kept
  and listed.
- Sheets `sources/archive/crops/sheets/lines/2Macc1-15.voted-NNN.jpg` (14 rows each; row r is on sheet (r-1)//14; they may still
  be rendering when you start: begin with the whole pages `sources/archive/crops/1738-page-LLLL.jpg`, fetching a missing one
  with `python -c "from pipeline import archive; archive.page_image('1738', LEAF)"`, cropping lines yourself with ffmpeg).

## Output (in `data/review/2macc1-15-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–161 | (1128's foot) 1129–1130 |
| 02 | 162–358 | 1131–1132 |
| 03 | 359–558 | 1133–1134 |
| 04 | 559–756 | 1135–1136 |
| 05 | 757–948 | 1137–1138 |
| 06 | 949–1119 | 1139–1140 |
| 07 | 1120–1316 | 1141–1142 |
| 08 | 1317–1511 | 1143–1144 |
| 09 | 1512–1707 | 1145–1146 |
| 10 | 1708–1903 | 1147–1148 |
| 11 | 1904–2088 | 1149–1150 |
| 12 | 2089–2279 | 1151–1152 |
| 13 | 2280–2408 | 1153–1154 |
