# Habakkuk, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/amos1-9-readers/BRIEF.md` and
`data/review/hos1-14-readers/BRIEF.md` first, then the Ezekiel and Jeremiah briefs they point to: their rules apply unchanged.** Model of
notes: `data/review/hos1-14-readers/reader-01.md`. **Read only; edit no repo file except your own output files; do not run `pipeline lines`.**
Save `.partial` files after every column.

## What differs for Habakkuk (*HABACVCVS*), leaves 1049–1051

- Voted file `data/witnesses/read-1738/Hab1-3.voted.tsv` (191 lines; header = line 1; row numbers are file lines). Rows per leaf:
  1049 2–67, 1050 68–155, 1051 156–191.
- Wikisource has Habakkuk (`data/witnesses/wikisource/Hab.tsv`); `Hab1-3.doubts.tsv` lists 18 places the other witnesses agree against
  the vote: settle each on the page. 1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Hab.tsv`.
- Leaf 1049: Nahum ends on it: leave Nahum's lines out; Habakkuk's head, *CAPVT I.* and any argument may be missing from the vote:
  read them, in page order, as `+` rows. Check each row's column.
- Leaf 1051: Habakkuk ends (3:19, the psalm's close, any musical direction as printed); then *SOPHONIAS* begins (row 191 on): leave it out.
- Chapter 3 is a psalm (*oratio Habacuci*, a title, perhaps *Selah* marks as Castellio renders them): read its layout exactly, line by line.
- One `\c N` row per chapter, 1–3, where 1738 prints *CAPVT N.*; `#N` verse numbers where its margin puts them.
- Footnotes (lettered), catchwords and signatures at the foot as Hosea's (`%` rows).
- Sheets `sources/archive/crops/sheets/lines/Hab1-3.voted-NNN.jpg` (14 rows each, 001–014); whole pages
  `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/hab1-3-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
