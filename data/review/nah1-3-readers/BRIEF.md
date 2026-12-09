# Nahum, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Nahum (*NAHVMVS*), leaves 1047–1049

- Voted file `data/witnesses/read-1738/Nah1-3.voted.tsv` (152 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1047 2–46, 1048 47–134, 1049 135–152.
- Wikisource has Nahum (`data/witnesses/wikisource/Nah.tsv`); `Nah1-3.doubts.tsv` lists 7 places the other witnesses agree against the
  vote: settle each on the page. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Nah.tsv`.
- Leaf 1047: Micah ends on it (7:17–20, *…iurasti iam olim.*): leave Micah's lines out; Nahum's head *NAHVMVS*, *CAPVT I.* and any
  argument may be missing from the vote: read them, in page order, as `+` rows. Check each row's column: the vote may have them wrong.
- Leaf 1049: Nahum ends (3:19); Habakkuk begins (*HABACVCVS*): leave Habakkuk out (rows after Nahum's end are to be removed).
- One `\c N` row per chapter, 1–3, where 1738 prints *CAPVT N.*; `#N` verse numbers where its margin puts them. 1738 may follow the
  Hebrew (Nahum 1:15 = Hebrew 2:1): report it.
- Footnotes (lettered *a)*…; 1047 has *f) … g) … h) Niniuae …*), catchwords and signatures at the foot as Hosea's (`%` rows).
- Sheets `sources/archive/crops/sheets/lines/Nah1-3.voted-NNN.jpg` (14 rows each, 001–011); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/nah1-3-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
