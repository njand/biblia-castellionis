# Obadiah, phase 1: reading 1738's lines on the page (brief for the reader)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell, ffmpeg at
`C:\Program Files\ffmpeg\bin\ffmpeg`; scratch files outside the repo). **Read `data/review/hos1-14-readers/BRIEF.md` first (Hosea's),
then the Ezekiel and Jeremiah briefs it points to: their rules apply unchanged.** Model of notes: `data/review/amos1-9-readers/reader-04.md`.
**Read only; edit no repo file except your own output files; do not run `pipeline lines`.** Save `.partial` files after every column.

## What differs for Obadiah (*ABDIAS*), leaves 1039–1040

- **The voted file was assembled by hand** (`pipeline lines` keys on `\c` rows and Obadiah, one chapter, prints no *CAPVT*):
  `data/witnesses/read-1738/Obad1.voted.tsv` (71 lines; header = line 1; row numbers are file lines). Row 2 is a `\c 1` Claude added
  (keep it, first). Rows 3–25 are leaf 1039 (col. 0 lines 41–52, col. 1 lines 63–73: voted), rows 26–71 leaf 1040 (col. 0 lines 1–23 voted;
  **col. 1 lines 24–46 raw OCR, unvoted**: read every word). No doubts file entries.
- **Leaf 1039**: Amos ends at col. 1 line 38 (*…inquit Ioua Deus tuus.*); then the title *ABDIAS.* across the page, Obadiah's italic summary
  (col. 0 lines 41–45: remove, as other readers removed the chapter summaries), the line *Abdiæ oraculum.* (line 46: is it a heading set
  apart, or the text's first words? say which, and keep it as a row if it is the text), then the text with its drop capital. **The vote has
  no col. 1 lines between 53 and 62 on 1039**: check the page for col. 1's lines below the title and add every missing one as a `+` row.
- **Leaf 1040**: Obadiah ends at col. 1 line 46 (*…eritque Iouae regnum.*), above Jonah's title *IONAS.*; leave Jonah to its readers. Footnotes
  at the foot of 1039 and 1040 that belong to Obadiah: `%` rows (1039's *k)*, *l)* are Obadiah's, per Amos's reader 04); Jonah's footnotes are not yours.
- Wikisource has Obadiah (`data/witnesses/wikisource/Obad.tsv`), for wording doubts only (it may carry stress accents): the page is the answer.
  1750 OCR: `sources/archive/1750/text.txt`. KJV/BSB/Vulgate: `sources/parallel/<kjv|bsb|vulgate>/Obad.tsv`. Place every verse (1–21) by the
  margin numerals; report any that differ from the KJV.
- Sheets `sources/archive/crops/sheets/lines/Obad1.voted-NNN.jpg` (001–005); whole pages `sources/archive/crops/1738-page-0LLL.jpg`.
- Check that no line is missing: compare your rows' text with the BSB/KJV verse by verse.

## Output (in `data/review/obad1-readers/`)

`reader-01.tsv` (header `row	leaf	column	line	text`, page order, `+` for added rows) and `reader-01.md` notes, as Hosea's.
Delete your `.partial` files once the final ones are written. Final message: a few lines.
