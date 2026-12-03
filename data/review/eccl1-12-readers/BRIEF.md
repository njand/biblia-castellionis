# Ecclesiastes, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (read `data/witnesses/read-1738/README.md`,
`data/review/prov1-31-transcription-readers.md` (its first section, "Settled by Claude after the reading": the stop
rule and the kinds of slip found) and `data/review/prov1-31-readers/reader-01.md` as a model of the notes wanted).
You are one of three readers, three or four leaves each. **Read only; do not edit any repo file.** Write only your two
output files (below). Do not run `pipeline lines`.

## What you have

- `data/witnesses/read-1738/Eccl1-12.voted.tsv`: 1738's OCR of Ecclesiastes (*ECCLESIASTES, HOC EST, CONCIONATOR*),
  leaves 742–751, one row per printed line (`leaf column line text`), each word repaired and voted with 1750 and, for
  chapter 1 only, Wikisource (no 1726: 3,553 words the OCR's, 439 unknown, 103 from 1750, 3 from Wikisource). **Row
  numbers are file lines** (the header is row 1). `#N` marks a verse start: the vote's verse numbers are **often
  wrong or missing**; place every one again from 1738's margin. `\c N` rows are chapter starts (heading and italic
  summary already taken off): copy them, checking each against the page's *CAPVT*.
- `data/witnesses/read-1738/Eccl1-12.doubts.tsv`: seven places in chapter 1 where 1750 and Wikisource agree against
  the vote (all OCR slips by the look: *nee/nec*, *cos/eos*, *carlo/cælo*, *banc/hanc*, *defectis/defectus*): read them
  on the page.
- Reading sheets: `sources/archive/crops/sheets/lines/Eccl1-12.voted-NNN.jpg`, about 14 rows each, every line's crop
  under its voted text, labelled with its row (`\c` rows have no crop). Your sheet numbers are given in your prompt
  (check the labels).
- Whole pages: `sources/archive/crops/1738-page-0LLL.jpg` (LLL = leaf; two columns, margin verse numbers outside each
  column (verso: left of col. 0 and right of col. 1; recto the other way; check), footnotes set across the page foot).
  Use them for margins, indents, footnotes, and anything the line crops cut. Zoom with ffmpeg into your own scratch
  folder (not the repo), e.g. `ffmpeg -y -loglevel error -i PAGE.jpg -vf "crop=W:H:X:Y,scale=iw*2:-1" OUT.png`, then
  Read the PNG. Keep each zoom to a band of the column (a whole page at full size is too small to read stops).
- Other witnesses (for wording doubts only; never the base): 1750 OCR `sources/archive/1750/text.txt` (noisy; grep
  it; probably a line-for-line reprint, as for Proverbs); Wikisource `data/witnesses/wikisource/Eccl.tsv` (chapter 1
  only). English: `sources/parallel/bsb/Eccl.tsv`, KJV `sources/parallel/kjv/Eccl.tsv`, Vulgate
  `sources/parallel/vulgate/Eccl.tsv`, for the omission check.
- **Leaf 742** (p. 670) opens with the title *ECCLESIASTES, / HOC EST, / CONCIONATOR.*, the heading *IN ECCLESIASTEM
  TOTVM ARGVMENTVM.* and an italic summary of the whole book (*Rerum omnium vanitas … Qui tandem omnium finis.*), then
  *CAPVT I.* and its italic summary (*Quanta sit rerum leuitas. Concionatoris persona studiumque.*): none of these is
  text (decision 67: no summaries); the vote put the book summary's lines in col. 1 (rows near 742/1/10–12): remove
  them and say so. 1:1 *Dicta concionatoris, Dauidis filii, Hierosolymæ regis.* is text (roman, margin 1), then the
  drop capital V of *VANA* at 1:2 (write `VANA`).
- **Leaf 751**: Ecclesiastes ends in col. 1 (12:14 *… tum bonum, tum malum.*); Canticum Canticorum's title follows
  (the vote's row *CANTICVM CAN-* and any other Song rows are not this book: remove, say so). Keep 751's footnotes and
  catchword/signature as usual.
- 1738 sets Ecclesiastes as running prose in two columns. Footnote calls are small italic letters (or a raised
  letter) in the text, often before the word they gloss: take the call **out** of the text row and name the word in
  your notes. Write each printed line as printed; note any indented line (a paragraph).
- **f and long s**: 1738's ſ and f differ only by the crossbar (f crosses both sides of the stem; ſ has a nub on the
  left only). Earlier readers misread ſ as f in *sontes*, *salsas*, *sulcis*, *sata*, *reseruat*: where an f-word
  could be an s-word (*fontes/sontes*, *fata/sata*, *fuit/suit*, *ferit/serit*, *fero/sero*), zoom and decide by the
  crossbar.

## The rule (decisions 57, 58, 85): read the page once and take everything from it

Write each line **exactly as 1738 prints it**: spelling, u/v and i/j, æ and œ, capitals, punctuation, misprints,
accents, word division, hyphen at line end (`ter-`). Only these are normalized: **s for ſ**; **& → et**; **q; →
que**; ligatures (ct, ff, ſt) written out; spaces before punctuation are dropped (`peruenit,` not `peruenit ,`).
Never correct Castellio or his printer, never take a word from 1750 because it is "better": a misprint stays (note
it). A drop capital is written with its word as printed (`VANA` if the rest is capitals; `HAec` style if not). Where
two words are set tight, write the space; where a comma has no space after it, keep as printed and note it.
**Stops**: a comma in this type has a heavy curved tail well below the line; a round point sitting on the line is a
full stop, even with a thin hairline hook. Compare doubtful stops with sure ones on the same column.

- **Verse starts**: `#N` before the word where 1738's margin number and the sense put the verse's start (the margin
  number stands beside the line; within the line, the start is usually after a stop and a wider space). Where the
  gutter cuts a number, place it by the visible fragment, the sequence and the sense. Where the numeral stands beside
  a line that opens mid-word, the verse begins on the line above at the sense break. A misprinted margin numeral:
  write the right number by sequence and note it. Chapter verse numbers restart at 1. Number as **1738** numbers
  (aligning to the KJV comes later): say where 1738's verses differ from the KJV's.
- **Footnotes**: each lettered note at the page foot is its own row: `% c) text as printed.`, all of a leaf's notes
  placed after col. 1's last text row and before the catchword/signature row (`+` rows, column 1, line numbers from
  900 up on that leaf: 900, 901 …; the catchword's row after them). A note continued from the page before, or one set
  only under col. 0, the same way: say so. Where the vote already has a footnote line as a row (e.g. 750/1/87–90),
  keep its row number but write it as a `%` row, one row per note (split with `+` rows, or join, and say so). Take the
  note's letter (and its parenthesis) **out of** the text row, and say in your notes which word it hangs on.
- **Castellio's marks** *G.*, *L.*, *H.* (italic capitals in the text) are **kept** in the text row as printed.
- **Asterisks** in the text with no footnote: take out, list with the word they stand by.
- **Catchwords and signatures** at a column's foot: keep as a `%` row (`% T 3 Pa-`), `+` with line 900+ if the vote
  lacks them. Running heads, the book title, *CAPVT* headings and the italic summaries are not text: remove such rows
  (say which). A text line the OCR lost: add it as a `+` row with line number 900+ (say where). A line the vote
  joined to another: split it (the second as a `+` row) and say so. Leaves in the vote can be mislabelled (Proverbs'
  719 joined col. 0 lines to col. 1's): check every row's place against the page.
- **Indents** (paragraphs): check each column's left edge; list every indented line (row numbers) and drop capitals.

## Output (two files in `data/review/eccl1-12-readers/`, the only repo files you may write)

1. `reader-NN.tsv`, tab-separated, header `row	leaf	column	line	text`, one row per line of your range **in page
   order** (column 0 then column 1 of each leaf, then the leaf's footnotes, then its catchword/signature): `row` = the
   voted file's row number, or `+` for an added row. Every row of your range appears unless removed. Copy `\c N` rows
   (corrected where the page says so). UTF-8, no BOM. Check it: same rows as your range less removed, plus added; no
   stray tabs.
2. `reader-NN.md`, notes in the shape of Proverbs' reader 01: leaves and what is on them; verse numbers per chapter
   (where each verse begins, which numbers were cut or misprinted, which placed by sense within a line, where 1738's
   verses differ from the KJV's); letters lost in the gutter; misprints and odd forms kept as printed; paragraph
   indents (row numbers); footnotes (letter, text, the word it hangs on); G./L./H. marks and asterisks;
   lost/added/removed rows; **wording doubts** (where 1738 and 1750 differ in more than spelling, or 1738 looks
   misprinted against the sense; quote both); an **omission check** (each verse against the BSB: a clause the page has
   and your reading lost, or, if the page itself lacks what the Hebrew has, say so); uncertain readings and how you
   settled them (zoom); a summary count (rows written, changed from the vote, removed, added).

Be thorough and exact: the read lines become the approved printed text. Zoom on every doubtful letter and stop
(comma vs. full stop, colon vs. semicolon, e/c, u/n, f/ſ (long s), rn/m, ii/ü). If you run short of time, write what
you have read to `reader-NN.partial.tsv` / `.partial.md` with the last row read. Your final message: a few lines
(rows written/changed, anything uncertain you want Claude to check on the page).
