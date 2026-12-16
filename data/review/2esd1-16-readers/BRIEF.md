# 4 Esdras, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/1esd1-9-readers/BRIEF.md` (3 Esdras,
the closest model) and the briefs it points to first: their rules apply unchanged.** Model of notes: `data/review/1esd1-9-readers/reader-0N.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for 4 Esdras (*ESDRAE LIBER IIII.*), leaves 1068–1095

- In scope by Nathan's decision of 2026-12-14 (decision 116). OSIS `2Esd` (the Latin 4 Esdras, the KJV's 2 Esdras). Voted file
  `data/witnesses/read-1738/2Esd1-16.voted.tsv` (row numbers are file lines; header = line 1). Rows per leaf: 1068 2–77, 1069 78–174, 1070 175–273, 1071 274–375, 1072 376–476, 1073 477–577, 1074 578–675, 1075 676–778, 1076 779–874, 1077 875–976, 1078 977–1068, 1079 1069–1169, 1080 1170–1267, 1081 1268–1361, 1082 1362–1460, 1083 1461–1555, 1084 1556–1657, 1085 1658–1754, 1086 1755–1856, 1087 1857–1954, 1088 1955–2041, 1089 2042–2144, 1090 2145–2243, 1091 2244–2345, 1092 2346–2443, 1093 2444–2538, 1094 2539–2639, 1095 2640–2740.
- Chapter rows found by the vote: `\c 1` row 2, `\c 2` 143, `\c 5` 606, `\c 6` 796, `\c 7` 989, `\c 8` 1191, `\c 9` 1383,
  `\c 10` 1537, `\c 11` 1726, `\c 12` 1862, `\c 13` 2017, `\c 14` 2205, `\c 15` 2350, `\c 16` 2537. **The OCR misread the
  headings of chapters 3 and 4** (row 300 *j CAPVT iit,* and row 421 *capvt mr.*): set `\c 3` and `\c 4` there after checking
  the page. Check every chapter row against the page.
- **No Wikisource and no 1726; little of 1750** (the vote has 1,416 words unknown and only 431 from 1750): read every word
  against the page. 1750 OCR: `sources/archive/1750/text.txt` has 4 Esdras line for line, with its margin numbers (around lines 140600–140900 for leaves 1076–1077; readers 01, 03, 05): use it where the scan cuts the text. Parallel: the WEB's
  `sources/parallel/web/2Esd.tsv` (English, 16 chapters, its 7 with the passage found in 1875 that no 16th–18th-century Latin
  Bible has, so 1738's chapter 7 will be much shorter and numbered otherwise). The Clementine Vulgate here lacks 4 Esdras. Use
  the WEB to catch missing lines, never to change a word.
- Leaf 1068: Malachi may end on it: leave it out; the book's head *ESDRAE LIBER IIII.* (or as printed), its *CAPVT I.* and the
  chapter summaries are removed, as before (report the head exactly as printed for the title). Leaf 1095: **check where the book
  ends**: the vote's last row (2740) is 16:40 (*nam Deus est dux vester, et to-*), the WEB's chapter 16 has 78 verses; read the
  whole leaf (and 1096, where *MACHABAEORVM LIBER I.* begins) and add every line of 4 Esdras the vote lacks as `+` rows.
- One `\c N` row per chapter where 1738 prints *CAPVT N.*, `#N` verse numbers where 1738's margin puts them; report 1738's
  numbering exactly as printed, do not renumber.
- Footnotes, catchwords and signatures as `%` rows; asterisks with no footnote taken out and listed; *G.*/*L.*/*H.* marks kept
  and listed.
- Sheets `sources/archive/crops/sheets/lines/2Esd1-16.voted-NNN.jpg` (14 rows each; row r is on sheet (r-1)//14; they may still
  be rendering when you start: begin with the whole pages `sources/archive/crops/1738-page-LLLL.jpg`, fetching a missing one
  with `python -c "from pipeline import archive; archive.page_image('1738', LEAF)"`, cropping lines yourself with ffmpeg).

## Output (in `data/review/2esd1-16-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–174 | 1068–1069 |
| 02 | 175–375 | 1070–1071 |
| 03 | 376–577 | 1072–1073 |
| 04 | 578–778 | 1074–1075 |
| 05 | 779–976 | 1076–1077 |
| 06 | 977–1169 | 1078–1079 |
| 07 | 1170–1361 | 1080–1081 |
| 08 | 1362–1555 | 1082–1083 |
| 09 | 1556–1754 | 1084–1085 |
| 10 | 1755–1954 | 1086–1087 |
| 11 | 1955–2144 | 1088–1089 |
| 12 | 2145–2345 | 1090–1091 |
| 13 | 2346–2538 | 1092–1093 |
| 14 | 2539–2740 | 1094–1095 |
