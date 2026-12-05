# Jeremiah, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux; bash, ffmpeg and ImageMagick available). Read
`data/witnesses/read-1738/README.md`, `data/review/eccl1-12-transcription-readers.md` (its first section, "Settled by
Claude after the reading", for the kinds of slip found) and `data/review/isa1-66-readers/reader-01.md` as the model
of the notes wanted. You are one reader of three leaves (the last reader one and a half). **Read only; do not edit any
repo file.** Write only your output files (below). Do not run `pipeline lines`.

## What you have

- `data/witnesses/read-1738/Jer1-52.voted.tsv`: 1738's OCR of Jeremiah (*IEREMIAS*), leaves 874–932, one row per
  printed line (`leaf column line text`), each word repaired and voted with 1750 and, for three chapters, Wikisource
  (21,069 words the OCR's, 2,895 unknown, 879 from 1750, 19 from Wikisource; no 1726). **The OCR is rough**: expect
  garbled words, margin numerals and footnote calls run into lines, stray marks (`/`, `:`, `i`, `j^`) from the margin
  at line starts, and lines of the two columns run together (a row holding the ends of two lines). **Row numbers are
  file lines** (the header is row 1). `#N` marks a verse start: the vote's numbers are **often wrong or missing**;
  place every one again from 1738's margin. `\c N` rows are chapter starts (heading and italic summary mostly taken
  off, but summary lines are sometimes left as text rows: remove them and say so). **The vote found no `\c 11`, `\c
  12`, `\c 27`, `\c 38` or `\c 44`**: if your leaves hold them, add them as `+` rows where the page's *CAPVT* stands.
  **Chapter 52** (leaf 931 col. 0) is in the vote as `\c 1` (row 5424, *CAPVT LII.* misread): write it `\c 52`. Check
  every `\c` against the page.
- `data/witnesses/read-1738/Jer1-52.doubts.tsv`: 29 places where the other witnesses agree against the vote (most are
  OCR slips): read them on the page.
- Reading sheets: `sources/archive/crops/sheets/lines/Jer1-52.voted-NNN.jpg`, 14 rows each, every line's crop under
  its voted text, labelled with its row (`\c` rows have no crop). Your sheet numbers are given in your prompt; check
  the labels, and stop at your range's last row (a sheet can hold the next reader's first rows).
- Whole pages: `sources/archive/crops/1738-page-0LLL.jpg` (LLL = leaf; two columns; margin verse numbers outside each
  column (even leaves' pages: left of col. 0 and right of col. 1; odd leaves the other way; check); footnotes set
  across the page foot). Use them for margins, indents, footnotes, and anything the line crops cut. If a leaf's page
  is missing, `python -c "from pipeline import archive; print(archive.page_image('1738', LLL))"` fetches it (a read,
  not an edit). Zoom with ffmpeg into your own scratch folder (not the repo), e.g. `ffmpeg -y -loglevel error -i
  PAGE.jpg -vf "crop=W:H:X:Y,scale=iw*2:-1" OUT.png`, then Read the PNG. Keep each zoom to a band of a column (a
  whole page at full size is too small to read stops).
- Other witnesses (for wording doubts only; never the base): 1750 OCR `sources/archive/1750/text.txt` (noisy;
  Jeremiah begins near line 112799, Lamentations near 121533; grep it); Wikisource `data/witnesses/wikisource/Jer.tsv`
  (three chapters). English: `sources/parallel/bsb/Jer.tsv`, KJV `sources/parallel/kjv/Jer.tsv`, Vulgate
  `sources/parallel/vulgate/Jer.tsv`, for the omission check. **Jeremiah's order differs in the Septuagint, not in
  1738**: Castellio follows the Hebrew order; any chapter out of the KJV's order is worth a note.
- **Leaf 874** (first leaf, p. 800): an ornamental head, the title *IEREMIAS.*, *CAPVT I.* and its italic summary
  (*Ad Ieremiam Ioua. …*): none of these is text (no summaries); remove any such rows and say so. 1738's 1:1 (*Verba
  Ieremiæ Helciæ filii … mense quinto.*, the KJV's 1:1–3) is printed in roman with the margin's 1, its last lines
  narrowing to a centered *quinto.*; then the drop capital I of *IOVA mecum* with the margin's 2 (= KJV 1:4): write
  `IOVA`. Number as 1738 does. The page foot has note *k) amygdalus hebraice a maturando nomen habet.* (its call at
  1:12 *exsequi k maturabo*).
- **Leaf 932** (last leaf, p. 858): Jeremiah 52 ends at col. 1's foot of its upper half (*… quamdiu vixit.*, row
  5562); below an ornament, *IEREMIAE / LAMENTATIONES.* begins: **rows 5563–5586 are Lamentations, not this book:
  remove them and say so.**
- 1738 sets Jeremiah as running prose in two columns (the poetic oracles too, as far as seen). Footnote calls are
  small italic letters (or a raised letter) in the text, often before the word they gloss: take the call **out** of
  the text row and name the word in your notes.

## The rule (decisions 57, 58, 85): read the page once and take everything from it

Write each line **exactly as 1738 prints it**: spelling, u/v and i/j, æ and œ, capitals, punctuation, misprints,
accents, word division, hyphen at line end (`ter-`). Only these are normalized: **s for ſ**; **& → et**; **q; →
que**; ligatures (ct, ff, ſt) written out; spaces before punctuation are dropped (`peruenit,` not `peruenit ,`).
Never correct Castellio or his printer, never take a word from 1750 because it is "better": a misprint stays (note
it). A drop capital is written with its word as printed (`IOVA` if the rest is capitals; `TVm` style if not).
Where two words are set tight, write the space; where a comma has no space after it, keep as printed and note it.
**Stops**: a comma in this type has a heavy curved tail well below the line; a round point sitting on the line is a
full stop, even with a thin hairline hook. Compare doubtful stops with sure ones on the same column.

- **f and long s**: ſ and f differ only by the crossbar (f crosses both sides of the stem; ſ has a nub on the left
  only). Earlier readers misread ſ as f in *sontes*, *salsas*, *sulcis*, *sata*, *serit*, *reseruat*: where an
  f-word could be an s-word, zoom and decide by the crossbar.
- **Verse starts**: `#N` before the word where 1738's margin number and the sense put the verse's start (the margin
  number stands beside the line, often about half a line low; within the line, the start is usually after a stop and a
  wider space). Where the gutter cuts a number, place it by the visible fragment, the sequence and the sense. Where
  the numeral stands beside a line that opens mid-word, the verse begins on the line above at the sense break. A
  misprinted margin numeral: write the right number by sequence and note it. Number as **1738** numbers (aligning to
  the KJV comes later): say where 1738's verses differ from the KJV's.
- **Footnotes**: each lettered note at the page foot is its own row: `% c) text as printed.`, all of a leaf's notes
  placed after col. 1's last text row and before the catchword/signature row (`+` rows, column 1, line numbers from
  900 up on that leaf: 900, 901 …; the catchword's row after them). A note continued from the page before, or one set
  only under col. 0, the same way: say so. Where the vote already has a footnote line as a row, keep its row number
  but write it as a `%` row, one row per note (split with `+` rows, or join, and say so), and move it to its place
  after col. 1. Take the note's letter (and its parenthesis) **out of** the text row, and say in your notes which word
  it hangs on.
- **Castellio's marks** *G.*, *L.*, *H.* (italic capitals in the text) are **kept** in the text row as printed.
- **Asterisks** in the text with no footnote: take out, list with the word they stand by.
- **Catchwords and signatures** at a column's foot: keep as a `%` row (`% Hhh 5 vna,`), `+` with line 900+ if the vote
  lacks them. Running heads, *CAPVT* headings and the italic summaries are not text: remove such rows (say which). A
  text line the OCR lost: add it as a `+` row with line number 900+ (say where). A line the vote joined to another
  (often the two columns' lines in one row): split it (the second as a `+` row in its own column) and say so. Leaves
  in the vote can be mislabelled: check every row's place against the page.
- **Indents** (paragraphs): check each column's left edge; list every indented line (row numbers) and drop capitals.

## Output (in `data/review/jer1-52-readers/`, the only repo files you may write)

**Save as you go**: after each column, rewrite `reader-NN.partial.tsv` and `reader-NN.partial.md` with everything
read so far and the last row done, so nothing is lost if you are stopped. When done, write:

1. `reader-NN.tsv`, tab-separated, header `row	leaf	column	line	text`, one row per line of your range **in page
   order** (column 0 then column 1 of each leaf, then the leaf's footnotes, then its catchword/signature): `row` = the
   voted file's row number, or `+` for an added row. Every row of your range appears unless removed. Copy `\c N` rows
   (corrected where the page says so). UTF-8, no BOM. Check it: same rows as your range less removed, plus added; no
   stray tabs.
2. `reader-NN.md`, notes in the shape of Isaiah's reader 01: leaves and what is on them; verse numbers per chapter
   (where each begins, which numbers were cut or misprinted, which placed by sense within a line, where 1738's verses
   differ from the KJV's); letters lost in the gutter; misprints and odd forms kept as printed; paragraph indents (row
   numbers); footnotes (letter, text, the word it hangs on); G./L./H. marks and asterisks; lost/added/removed rows;
   **wording doubts** (where 1738 and 1750 differ in more than spelling, or 1738 looks misprinted against the sense;
   quote both); an **omission check** (each verse against the BSB: a clause the page has and your reading lost, or,
   if the page itself lacks what the Hebrew has, say so); uncertain readings and how you settled them (zoom); a
   summary count (rows written, changed from the vote, removed, added).

Then delete your `.partial` files. Be thorough and exact: the read lines become the approved printed text. Zoom on
every doubtful letter and stop (comma vs. full stop, colon vs. semicolon, e/c, u/n, f/ſ (long s), rn/m, ii/ü). Your
final message: a few lines (rows written/changed, anything uncertain you want Claude to check on the page).
