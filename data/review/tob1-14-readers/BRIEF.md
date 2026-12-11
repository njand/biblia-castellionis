# Tobit, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/zech1-14-readers/BRIEF.md`,
`data/review/amos1-9-readers/BRIEF.md` and `data/review/hos1-14-readers/BRIEF.md` first, then the briefs they point to: their rules
apply unchanged.** Model of notes: `data/review/zech1-14-readers/reader-0N.md`. **Read only; edit no repo file except your own output
files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Tobit (*TOBIAS*), leaves 571–586 — the first book of the Apocrypha

- Voted file `data/witnesses/read-1738/Tob1-14.voted.tsv` (row numbers are file lines; header = line 1). Rows per leaf:
  571 2–90, 572 91–192, 573 193–290, 574 291–386, 575 387–487, 576 488–584, 577 585–687, 578 688–785, 579 786–885,
  580 886–983, 581 984–1076, 582 1077–1172, 583 1173–1268, 584 1269–1366, 585 1367–1468, 586 1469–1524.
  Doubts (other witnesses agree against the vote, look first): `data/witnesses/read-1738/Tob1-14.doubts.tsv`.
- **Wikisource has Tobias** (voter; `data/witnesses/wikisource/Tob.tsv` if present): a check only, the page is the answer.
  1750 OCR: `sources/archive/1750/text.txt`. Parallels where present: `sources/parallel/<vulgate|lxx|kjv|bsb>/Tob.tsv`
  (the KJV Apocrypha may be missing; then compare with the Vulgate and the LXX for missing lines).
- Leaf 571: 3 Esdras (*ESDRAE LIBER III.*) ends on it: leave it out; Tobit's head *TOBIAS.*, *CAPVT I.* and the summaries of
  every chapter are removed. Leaf 586: Tobit ends (14:15 or so); then *IVDITHA.* begins: leave Judith out.
- **The vote's chapter markers are incomplete** (it found no `\c 4`): one `\c N` row per chapter where 1738 prints *CAPVT N.*, in
  order, and `#N` verse numbers where 1738's margin puts them. Report 1738's chapter and verse numbering exactly as printed
  (it follows the Vulgate's Tobit or the Greek; say which where you can tell); do not renumber.
- Footnotes (lettered), catchwords and signatures as `%` rows; asterisks with no footnote taken out and listed; *G.*/*L.*/*H.* marks kept
  and listed.
- Sheets `sources/archive/crops/sheets/lines/Tob1-14.voted-NNN.jpg` (14 rows each; may still be rendering when you start: begin with
  the whole pages `sources/archive/crops/1738-page-0LLL.jpg`, cropping lines yourself with ffmpeg if needed).

## Output (in `data/review/tob1-14-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes.
Delete your `.partial` files once the final ones are written. Final message: a few lines.

| reader | rows | leaves |
|---|---|---|
| 01 | 2–192 | 571 (Tobit's part) – 572 |
| 02 | 193–386 | 573–574 |
| 03 | 387–584 | 575–576 |
| 04 | 585–785 | 577–578 |
| 05 | 786–983 | 579–580 |
| 06 | 984–1172 | 581–582 |
| 07 | 1173–1366 | 583–584 |
| 08 | 1367–1524 | 585–586 (Tobit's part) |
