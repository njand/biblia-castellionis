# Lamentations, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; use PowerShell/Bash and ffmpeg if present, else
Python with Pillow if present; scratch files go outside the repo). **Read
`data/review/jer1-52-readers/BRIEF.md` first: it is the full brief and its rules apply here unchanged** (the rule of
decisions 57, 58, 85: write each line exactly as 1738 prints it; s for ſ, & → et, q; → que; verse starts `#N` from the
margin; footnotes as `%` rows; G./L./H. marks kept; catchwords as `%` rows; indents listed; output shape). Also read
`data/witnesses/read-1738/README.md` and `data/review/jer1-52-readers/reader-01.md` as the model of notes. **Read only;
do not edit any repo file** except your own output files; do not run `pipeline lines`.

## What differs for Lamentations

- Voted file: `data/witnesses/read-1738/Lam1-5.voted.tsv` (leaves 932–937 are Lamentations; row numbers are file
  lines, header = row 1). **Rows from leaf 938 on are the Epistle of Jeremiah (Baruch 6), not this book: never read
  them.** Doubts file: `Lam1-5.doubts.tsv` (empty). Sheets: `sources/archive/crops/sheets/lines/Lam1-5.voted-NNN.jpg`
  (14 rows each, labelled with the row). Whole pages: `sources/archive/crops/1738-page-0LLL.jpg`.
- Lamentations begins on **leaf 932** (p. 858) below the end of Jeremiah 52 (ornament; running head/title
  *IEREMIAE LAMENTATIONES.*): the chapter heading and italic summary are not text. The vote's `\c 1` row and `#1
  cauifa.` (the summary, garbled) : remove the summary row(s) and say so. Text starts *POSTQVAM* (drop capital P).
  Chapters: 1738 prints *CAPVT II.* etc.; check every `\c` against the page. Chapter 3 is long (66 verses): 1738's
  margin numbers may differ from the KJV's; number as 1738 does, and say where they differ. Chapter 5 ends leaf 937
  col. 1 at *re quondam.*; the vote's verse numbers there (#18, #20) look wrong: place from the margin.
- Poetry/acrostic: Castellio's chapters 1–4 follow the Hebrew alphabet; check whether 1738 prints Hebrew letter names
  or any marks (*ALEPH* etc.) as text, and report where; keep them as printed text rows if the page has them.
- Other witnesses for wording doubts only: 1750 OCR `sources/archive/1750/text.txt` (Lamentations near line 121533);
  Wikisource `data/witnesses/wikisource/Lam.tsv`; BSB/KJV/Vulgate in `sources/parallel/<key>/Lam.tsv` for the
  omission check.

## Output (in `data/review/lam1-5-readers/`)

`reader-NN.tsv` (`row leaf column line text`, page order, `+` for added rows) and `reader-NN.md` notes, exactly as the
Jeremiah brief; save `.partial` files after every column; delete them when done. Your leaves and row range are in your
prompt. Final message: a few lines (rows written/changed, anything to check on the page).
