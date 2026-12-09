# Daniel, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/ezek1-48-readers/BRIEF.md`
first, then `data/review/jer1-52-readers/BRIEF.md` (the full brief): their rules apply unchanged** (write each line
exactly as 1738 prints it; s for ſ, & → et, q; → que, ligatures written out; verse starts `#N` from the margin;
footnotes as `%` rows after col. 1; G./L./H. marks kept; catchwords as `%` rows; indents listed; `.partial` files
after every column). Model of notes: `data/review/jer1-52-readers/reader-01.md`. **Read only; edit no repo file
except your own output files; do not run `pipeline lines`.**

## What differs for Daniel (*DANIEL*), leaves 999–1020

- Voted file `data/witnesses/read-1738/Dan1-14.voted.tsv` (2,097 rows; header = row 1; row numbers are file lines).
  No Wikisource/1726 text, so `Dan1-14.doubts.tsv` is empty. The OCR is rough: check every line.
- Sheets `sources/archive/crops/sheets/lines/Dan1-14.voted-NNN.jpg` (14 rows each); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`; zoom with ffmpeg.
- Leaf 999 col. 0 ends Ezekiel 48 (*Iouæ statio.*), then an ornament and the head *DANIEL.*; remove the Ezekiel rows
  and say so. Daniel begins at its *CAPVT I.*
- Chapters 1–14: **Daniel 13 (Susanna) and 14 (Bel and the Dragon)** are on leaves 1018–1020; read them the same way.
  Add `+ \c N` rows where the page's *CAPVT* stands and the vote lacks it; remove headings and italic summaries.
  Leaf 1020 ends with Daniel 14; leaf 1021 (*OSEA*) is not yours: remove anything of Hosea.
- Daniel 2:4–7:28 is Aramaic in the Hebrew; Castellio's text is Latin prose throughout. Report indents, Greek or
  Hebrew words, italic marks, and where 1738 numbers verses otherwise than the KJV (note the KJV's 3:24–30 and
  4:1–3 / 3:31–33 numbering, 5:31 / 6:1, 6:1–28 / 6:2–29 differences).
- 1750 OCR for wording doubts: `sources/archive/1750/text.txt` (Daniel near line 776 of the index, search text
  for a phrase); KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Dan.tsv`.

## Output (in `data/review/dan1-14-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, as
in the Jeremiah brief. Final message: a few lines (rows written/changed, anything uncertain).
