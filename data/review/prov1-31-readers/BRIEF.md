# Proverbs, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (read `data/witnesses/read-1738/README.md`, and
`data/review/job1-42-transcription-readers.md` (the first section, "Settled by Claude after the merge": the kinds of
slip found after Job's readers) and `data/review/esth1-10-readers/reader-02.md` as a model of the notes wanted). You are
one of eight readers, three leaves each. **Read only; do not edit any repo file.** Write only your two output files (below). Do not run
`pipeline lines`.

## What you have

- `data/witnesses/read-1738/Prov1-31.voted.tsv`: 1738's OCR of Proverbs (*SOLOMONIS PROVERBIA*), leaves 718–741, one
  row per printed line (`leaf column line text`), each word repaired and voted with 1750 only (no Wikisource or 1726
  for this book: the vote is rough: 7,762 words the OCR's, 947 unknown, 233 from 1750). **Row numbers are file lines**
  (the header is row 1). `#N` marks a verse start: the vote's verse numbers are **often wrong**; place every one again
  from 1738's margin. `\c N` rows are chapter starts (heading and italic summary already taken off): copy them, but
  check each against the page's *CAPVT*: **the vote found no `\c 22` and no `\c 23`**, has a `\c 21` at row 1316
  (leaf 733; probably 22) and two `\c 26` rows (1602 on 736, 1603 on 737; one is wrong): add, renumber or move a
  `\c N` row where the page's *CAPVT* stands, and say so.
- `data/witnesses/read-1738/Prov1-31.doubts.tsv` is empty (no other witness agreed against the vote): every word is
  yours to read; 1750 is the only check on wording.
- Reading sheets: `sources/archive/crops/sheets/lines/Prov1-31.voted-NNN.jpg`, 14 rows each, every line's crop under
  its voted text, labelled with its row (`\c` rows have no crop). Your sheet numbers are given in your prompt (check
  the labels).
- Whole pages: `sources/archive/crops/1738-page-0LLL.jpg` (LLL = leaf; two columns, margin verse numbers outside each
  column (verso: left of col. 0 and right of col. 1; check), footnotes set across the page foot). Use them for
  margins, indents, footnotes, and anything the line crops cut. Zoom with ffmpeg into your own scratch folder (not the
  repo), e.g. `ffmpeg -y -loglevel error -i PAGE.jpg -vf "crop=W:H:X:Y,scale=iw*2:-1" OUT.png`, then Read the PNG.
  Keep each zoom to a band of the column (a whole page at full size is too small to read stops).
- Other witnesses (for wording doubts only; never the base): 1750 OCR `sources/archive/1750/text.txt` (noisy; grep
  it). English: `sources/parallel/bsb/Prov.tsv`, KJV `sources/parallel/kjv/Prov.tsv`, Vulgate
  `sources/parallel/vulgate/Prov.tsv`, for the omission check.
- **Leaf 718** opens with the title *SOLOMONIS PROVERBIA* (not text), *CAPVT I.* and its summary; the vote's first
  rows begin at 1:1 (*SOLOMONIS* with its drop capital S). **Leaf 741**: Proverbs ends in col. 1 (31:31 *in curiis sua
  laudent opera.*), then the footnotes, an ornament and the catchword *ECCLE-* (keep as a `%` row).
- 1738 sets Proverbs as running prose in two columns. Footnote calls are small italic letters (or a raised letter)
  in the text, often before the word they gloss (*ᵒ Illi quidem*, *ᵖ suisque*): take the call **out** of the text row
  and name the word in your notes. Write each printed line as printed; note any indented line (a paragraph).
- **f and long s**: 1738's ſ and f differ only by the crossbar (f crosses both sides of the stem; ſ has a nub on the
  left only). Job's readers misread ſ as f in *sontes*, *salsas*, *sulcis*, *sata*, *adseret*, *surculi*: where an
  f-word could be an s-word (*fontes/sontes*, *fata/sata*, *fuit/suit*, *ferit/serit*, *fero/sero*), zoom and decide
  by the crossbar.

## The rule (decisions 57, 58, 85): read the page once and take everything from it

Write each line **exactly as 1738 prints it**: spelling, u/v and i/j, æ and œ, capitals, punctuation, misprints,
accents, word division, hyphen at line end (`ter-`). Only these are normalized: **s for ſ**; **& → et**; **q; →
que**; ligatures (ct, ff, ſt) written out; spaces before punctuation are dropped (`peruenit,` not `peruenit ,`).
Never correct Castellio or his printer, never take a word from 1750 because it is "better": a misprint stays (note
it). A drop capital is written with its word as printed (`ITA` if the rest is capitals; `HAec` style if not). Where
two words are set tight, write the space; where a comma has no space after it, keep as printed and note it.

- **Verse starts**: `#N` before the word where 1738's margin number and the sense put the verse's start (the margin
  number stands beside the line; within the line, the start is usually after a stop and a wider space). Where the
  gutter cuts a number, place it by the visible fragment, the sequence and the sense. Where the numeral stands beside
  a line that opens mid-word, the verse begins on the line above at the sense break. A misprinted margin numeral:
  write the right number by sequence and note it. Chapter verse numbers restart at 1.
- **Footnotes**: each lettered note at the page foot is its own row: `% c) text as printed.`, all of a leaf's notes placed
  after col. 1's last text row and before the catchword/signature row (`+` rows, column 1, line numbers from 900 up on
  that leaf: 900, 901 …; the catchword's row after them). A note continued from the page before, or one set only under col. 0, the same way: say so. Take the note's letter (and
  its parenthesis) **out of** the text row, and say in your notes which word it hangs on.
- **Castellio's marks** *G.*, *L.*, *H.* (italic capitals in the text) are **kept** in the text row as printed.
- **Asterisks** in the text with no footnote: take out, list with the word they stand by.
- **Catchwords and signatures** at a column's foot: keep as a `%` row (`% T 3 Pa-`), `+` with line 900+ if the vote
  lacks them. Running heads, the book title, *CAPVT* headings and the italic chapter summaries are not text: remove
  such rows (say which). A text line the OCR lost: add it as a `+` row with line number 900+ (say where). A line the
  vote joined to another: split it (the second as a `+` row) and say so.
- **Indents** (paragraphs): check each column's left edge; list every indented line (row numbers) and drop capitals.

## Output (two files in `data/review/prov1-31-readers/`, the only repo files you may write)

1. `reader-NN.tsv`, tab-separated, header `row	leaf	column	line	text`, one row per line of your range **in page
   order** (column 0 then column 1 of each leaf, then the leaf's footnotes, then its catchword/signature): `row` = the voted file's
   row number, or `+` for an added row. Every row of your range appears unless removed. Copy `\c N` rows (corrected
   where the page says so). UTF-8, no BOM. Check it: same rows as your range less removed, plus added; no stray tabs.
2. `reader-NN.md`, notes in the shape of 2 Kings' and 2 Chronicles' readers (`data/review/esth1-10-readers/reader-02.md`): leaves and what is on them; verse numbers per chapter
   (where each verse begins, which numbers were cut or misprinted, which placed by sense within a line); letters
   lost in the gutter; misprints and odd forms kept as printed; paragraph indents (row numbers); footnotes (letter,
   text, the word it hangs on); G./L./H. marks and asterisks; lost/added/removed rows; **wording doubts** (where
   1738 and 1750 differ in more than spelling, or 1738 looks misprinted against the sense; quote both); an
   **omission check** (each verse against the BSB: a clause the page has and your reading lost, or, if the page
   itself lacks what the Hebrew has, say so); uncertain readings and how you settled them (zoom); a summary count
   (rows written, changed from the vote, removed, added).

Be thorough and exact: the read lines become the approved printed text. Zoom on every doubtful letter and stop
(comma vs. full stop, colon vs. semicolon, e/c, u/n, f/ſ (long s), rn/m, ii/ü). If you run short of time, write what
you have read to `reader-NN.partial.tsv` / `.partial.md` with the last row read. Your final message: a few lines
(rows written/changed, anything uncertain you want Claude to check on the page).
