# Psalms, phase 1: reading 1738's lines on the page (brief for each reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (read `data/witnesses/read-1738/README.md`,
`data/review/job1-42-transcription-readers.md` (the first section) and `data/review/job1-42-readers/reader-02.md` as a
model of the notes wanted). You are one of 24 readers, three leaves each (the last two). **Read only; do not edit any
repo file.** Write only your two output files (below). Do not run `pipeline lines`.

## What you have

- `data/witnesses/read-1738/Ps1-150.voted.tsv`: 1738's OCR of the Psalms (*PSALMORVM LIBER I–V*), leaves 647–717,
  one row per printed line (`leaf column line text`), each word repaired and voted with 1750 and Wikisource (1726
  lacks the book; Wikisource has only a stub; the vote is rough: 2,985 words were the OCR's alone, 992 from 1750).
  **Row numbers are file lines** (the header is row 1). `#N` marks a verse start: the vote's verse numbers are **often
  wrong**; place every one again from 1738's margin.
- `\c N` rows are psalm starts: the vote put one where it found the heading *PSALMVS I.* / *PSAL. II.* (heading and
  italic summary already taken off). **Check every `\c` row against the page's heading**, and add, renumber or move
  one wherever the page's *PSAL.* stands; say so. Known from the vote: 138 rows for 150 psalms. Mislabelled (the
  OCR misread the numeral): the `\c 44` after 6 (= 7), the second `\c 12` (= 14), `\c 33` after 17 (one of 18–20),
  the second `\c 26` (= 28), `\c 2` after 52 (= 53), the two `\c 81` after 82 (= 83, 84), `\c 133` after 117 (= 118),
  `\c 120` after 130 (= 131). Missing: two of 18–20, 48, 100, 141. A heading at a column's foot may have been taken
  for a catchword (*PSAL.* alone), and a heading at a page's top for the running head.
- `data/witnesses/read-1738/Ps1-150.doubts.tsv`: 75 places where the other witnesses agree against the vote: read each
  on the page.
- Reading sheets: `sources/archive/crops/sheets/lines/Ps1-150.voted-NNN.jpg`, 14 rows each (`\c` rows have none, so
  a sheet may hold 15), every line's crop under its voted text, labelled with its row. Find your sheets by their row
  labels.
- Whole pages: `sources/archive/crops/1738-page-0LLL.jpg` (LLL = leaf; two columns, margin verse numbers outside each
  column, footnotes at the page's foot). Use them for margins, indents, footnotes, headings and anything the line
  crops cut. Zoom with ffmpeg into your own scratch folder (not the repo), e.g.
  `ffmpeg -y -loglevel error -i PAGE.jpg -vf "crop=W:H:X:Y,scale=iw*2:-1" OUT.png`, then Read the PNG. Keep each zoom
  to a band of the column (a whole page at full size is too small to read stops).
- Other witnesses (for wording doubts only; never the base): 1750 OCR `sources/archive/1750/text.txt` (noisy; grep
  it). English: `sources/parallel/bsb/Ps.tsv`, KJV `sources/parallel/kjv/Ps.tsv`, Vulgate
  `sources/parallel/vulgate/Ps.tsv` (numbered as the KJV after its map, but check), for the omission check.

## How 1738 sets a psalm (leaf 647)

Each psalm: the heading (*PSALMVS I.*, later *PSAL. II.*; not text: it is the `\c` row), then an **italic summary**
in small type (*Proborum atque piorum felicitas …*; not text: remove its rows, say which), then, for most psalms, the
**title in roman type** (*G. Dauidis vatis et regis carmen. H.*; *Præcinenda fidibus ad octauam cantio Dauidis.*):
**the title is text**: keep its rows, and write **`#0`** before its first word (it becomes the psalm's verse 0), unless
1738's margin gives it a number (then write that number as printed and say so; the Hebrew numbers some titles as
verse 1–2). Then verse 1, opening with a drop capital. Say for each psalm in your range whether it has a title, and
where its verse 1 begins.

- **Found by reader 01** (leaves 647–649): from Psalm 3 on, 1738's margin prints **1 beside the title's first line**
  (the Hebrew numbering): write `#1` there and number the drop-capital line from 2, as the margin does. Only an
  unnumbered title takes `#0` (Psalm 1). The summary is 1–5 italic lines with a hanging indent; the title's second line
  is indented; the psalms run as prose in justified columns, with no indents inside a psalm. *PSAL.* alone, flush right
  at a column's foot, is the catchword.
- *PSALMORVM LIBER II.* (… *V.*) across the page at each book's start: not text (remove, say so). The doxology that
  closes a book (*Benedictus Ioua …*) is text, the last verse of its psalm.
- Psalm 119 (readers 20–21): the Hebrew letters' headings (*ALEPH*, or the letter itself): keep each as a `%` row,
  in place (`% ALEPH.` as printed), and say how they are set.
- *Sela* is text: keep it where printed.
- The end of the book (leaf 717, reader 24): after 150's last verse, Castellio's notice (… *psalterium concinnaui* …)
  is text: keep its rows, with no `#`, and say where it begins; then *FINIS* or a catchword as `%` rows. Proverbs
  (leaf 718) is not ours.
- Note in your report how 1738 sets the psalms (prose or verse lines, indents, capitals at line starts), so phase 2
  can lay out the poetry.

## The rule (decisions 57, 58, 85): read the page once and take everything from it

Write each line **exactly as 1738 prints it**: spelling, u/v and i/j, æ and œ, capitals, punctuation, misprints,
accents, word division, hyphen at line end (`ter-`). Only these are normalized: **s for ſ**; **& → et**; **q; →
que**; ligatures (ct, ff, ſt) written out; spaces before punctuation are dropped (`peruenit,` not `peruenit ,`).
Never correct Castellio or his printer, never take a word from 1750 because it is "better": a misprint stays (note
it). A drop capital is written with its word as printed (`BEATVS` if the rest is capitals; `HAec` style if not).
Where two words are set tight, write the space; where a comma has no space after it, keep as printed and note it.

- **Verse starts**: `#N` before the word where 1738's margin number and the sense put the verse's start (the margin
  number stands beside the line; within the line, the start is usually after a stop and a wider space). Where the
  gutter cuts a number, place it by the visible fragment, the sequence and the sense. Where the numeral stands beside
  a line that opens mid-word, the verse begins on the line above at the sense break. A misprinted margin numeral:
  write the right number by sequence and note it. Verse numbers restart at 1 in each psalm. Where 1738's numbering
  differs from the KJV's, write 1738's and give a table in your notes (the aligner moves it to the KJV later).
- **Footnotes**: each lettered note at the page's foot is its own row: `% c) text as printed.` placed right after the
  last text row of the column its call stands in (`+` row, line number from 900 up on that leaf: 900, 901 …). Take the
  note's letter (and its parenthesis) **out of** the text row, and say in your notes which word it hangs on.
- **Castellio's marks** *G.*, *L.*, *H.* (italic capitals in the text) are **kept** in the text row as printed.
- **Asterisks** in the text with no footnote: take out, list with the word they stand by.
- **Catchwords and signatures** at a column's foot: keep as a `%` row (`% T 3 Pa-`), `+` with line 900+ if the vote
  lacks them. Running heads, the book title, the *PSAL.* headings and the italic summaries are not text: remove such
  rows (say which). A text line the OCR lost: add it as a `+` row with line number 900+ (say where). A line the vote
  joined to another: split it (the second as a `+` row) and say so.
- **Indents** (paragraphs): check each column's left edge; list every indented line (row numbers) and drop capitals.

## Output (two files in `data/review/ps1-150-readers/`, the only repo files you may write)

1. `reader-NN.tsv`, tab-separated, header `row	leaf	column	line	text`, one row per line of your range **in page
   order** (column 0 then column 1 of each leaf; footnote rows after their column's text): `row` = the voted file's
   row number, or `+` for an added row. Every row of your range appears unless removed. Copy `\c N` rows (corrected
   where the page says so; an added one as a `+` row). UTF-8, no BOM. Check it: same rows as your range less removed,
   plus added; no stray tabs.
2. `reader-NN.md`, notes in the shape of Job's readers' (`data/review/job1-42-readers/reader-02.md`): leaves and
   what is on them; each psalm's heading, summary rows removed, title (`#0`) and verse 1; verse numbers per psalm
   (where each verse begins, which numbers were cut or misprinted, which placed by sense within a line; 1738 against
   the KJV); letters lost in the gutter; misprints and odd forms kept as printed; paragraph indents (row numbers);
   footnotes (letter, text, the word it hangs on); G./L./H. marks and asterisks; lost/added/removed rows; **wording
   doubts** (where 1738 and 1750 differ in more than spelling, or 1738 looks misprinted against the sense; quote both);
   an **omission check** (each verse against the BSB: a clause the page has and your reading lost, or, if the page
   itself lacks what the Hebrew has, say so); uncertain readings and how you settled them (zoom); a summary count
   (rows written, changed from the vote, removed, added).

Be thorough and exact: the read lines become the approved printed text. Zoom on every doubtful letter and stop
(comma vs. full stop, colon vs. semicolon, e/c, u/n, f/ſ (long s), rn/m, ii/ü). **Write as you go**: after each
column, save what you have read to `reader-NN.partial.tsv` / `.partial.md` with the last row done, so a stop loses
nothing; at the end write the two final files and delete nothing. Your final message: a few lines (rows
written/changed, anything uncertain you want Claude to check on the page).
