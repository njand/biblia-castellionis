# Ezekiel, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files go outside the repo, in your own temp folder). **Read
`data/review/jer1-52-readers/BRIEF.md` first: it is the full brief and its rules apply here unchanged** (the rule of
decisions 57, 58, 85: write each line exactly as 1738 prints it; s for ſ, & → et, q; → que, ligatures written out;
verse starts `#N` from the margin; footnotes as `%` rows after col. 1; G./L./H. marks kept; catchwords as `%` rows;
indents listed; output shape; save `.partial` files after every column). Also read
`data/witnesses/read-1738/README.md` and `data/review/jer1-52-readers/reader-01.md` as the model of notes. **Read
only; do not edit any repo file** except your own output files; do not run `pipeline lines`. Ignore the Jeremiah
brief's Linux path and its leaf-specific paragraphs (874, 932).

## What differs for Ezekiel (*EZECHIEL*), leaves 945–998

- Voted file: `data/witnesses/read-1738/Ezek1-48.voted.tsv` (5,090 rows 2–5091; header = row 1; row numbers are file
  lines). Doubts file `Ezek1-48.doubts.tsv` is empty (no Wikisource or 1726 text for Ezekiel; only the 1738 OCR and
  1750 voted). **The OCR is rough**: many words garbled (the unknown ones especially), margin numerals and footnote
  calls run into lines, columns run together, stray marks at line starts. Verse numbers (`#N`) are often wrong or
  missing: place each again from the margin. Number as 1738 numbers; say where it differs from the KJV.
- Sheets: `sources/archive/crops/sheets/lines/Ezek1-48.voted-NNN.jpg` (14 rows each, every line's crop under its
  voted text, labelled with its row). Whole pages: `sources/archive/crops/1738-page-0LLL.jpg` (all present). Zoom
  with ffmpeg into bands of a column.
- **Chapters**: the vote found `\c` for 1, 2, 3, 5–13, 15–23, 25–30, 32, 33, 35–41, 43–46, 48 and **not for 4, 14,
  24, 31, 34, 42, 47**: where the page's *CAPVT* heading for those stands, add a `+` row `\c N`. Check every `\c`
  against the page (the vote's labels can be wrong, e.g. a `\c 5` at row 2). Headings and italic summaries under
  *CAPVT* are not text: remove such rows and say so.
- **Leaf 945** opens with the end of Baruch (rows 2–32, `\c 5` and its verses 1–6 *EXue, o Hierosolyma …
  ipfeauctoreft.*): **not Ezekiel: remove rows 2–32 and say so** (reader 1 only). Ezekiel begins at row 33 (`\c 1`,
  after the heading *EZECHIEL.* and the summary), text *ANNO tricesimo* with a drop capital A (`ANNO`, the page's
  rows read *i€ N N O*).
- **Leaf 998** (last): chapter 48 ends there; if the leaf also holds the opening of Daniel (*DANIEL*, leaf 999 is
  its head), remove those rows and say so (reader 18).
- Ezekiel is prose in 1738 (two columns); report any indent, any italic heading line inside a chapter (e.g. the
  prophet's visions), Hebrew words or marks.
- Other witnesses (wording doubts only): 1750 OCR `sources/archive/1750/text.txt` (Ezekiel begins near line 122713,
  Daniel near 124346+; grep a phrase); BSB/KJV/Vulgate `sources/parallel/<bsb|kjv|vulgate>/Ezek.tsv` for the
  omission check (Castellio follows the Hebrew order and verses; note chapters/verses where 1738's numbering departs
  from the KJV).

## Output (in `data/review/ezek1-48-readers/`)

`reader-NN.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-NN.md` notes, exactly
as the Jeremiah brief; `.partial` files after every column, deleted when done. Your leaves and row range are in your
prompt. Final message: a few lines (rows written/changed, anything uncertain to check on the page).
