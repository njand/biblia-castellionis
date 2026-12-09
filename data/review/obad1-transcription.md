# Obadiah, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/OBA.usfm`. Reader's notes, brief and merge: `obad1-readers/`. **Approved for now by Claude 2026-12-09 under that order, moved to
`text/orig/OBA.usfm`** (title `\mt1 ABDIAS.` as the page prints it); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1039–1040**: Obadiah begins on 1039 below Amos's last line (col. 1 line 38), under the title *ABDIAS.* across the
   page, and ends on 1040 col. 1 line 46 *…eritque Iouæ regnum.*, above Jonah's title. **The vote was assembled by Claude**: `pipeline lines` keeps a
   book's rows from its first `\c` row, and Obadiah prints no *CAPVT*, so its rows were taken from a vote of Amos 9 run over leaves 1038–1040 (1039–1040
   col. 0), with 1040 col. 1 lines 24–46 from the raw OCR, and a `\c 1` row added (`data/witnesses/read-1738/Obad1.voted.tsv`; no doubts file). One reader
   read every line; merged by `obad1-readers/merge.py` into `Obad1.tsv`: 91 rows (the summary's 5 rows removed; 26 added: 1039 col. 0 lines 53–62 and
   col. 1 lines 74–83, verses 2–5 and 8–11, which the OCR had lost at the foot of both columns; 5 footnotes; the signature). `orig --read-lines` looks for
   `Obad1-1.tsv` for a one-chapter book: run with a temporary copy under that name.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/OBA.usfm`; `orig --read-lines` → `text/orig/draft/OBA.usfm` and
   `data/orig/Obad.pages.tsv`. 21 verses, numbered as the KJV; no versification needed.
3. ***Abdiæ oraculum.*** is a centred roman line set apart above the drop capital *SIc dicit*; 1738's margin 1 stands beside *SIc*. It translates the
   Hebrew's first words (KJV "The vision of Obadiah"), so it is kept as the start of 1:1, with the paragraph break the page shows (`\p` after it in
   `text/orig/`). Phase 2 decides how the edition sets it (a title line, as Isaiah's 1:1, or the verse's first sentence).
4. **Footnotes** *k)*, *l)* (1039), *m)–o)* (1040) as `%` rows; one asterisk with no footnote (before 1:16 *Vt enim*) taken out.
5. **Verse starts placed by sense**: 17–21 on 1040 col. 1 (the margin cut). **As printed, to look at**: row 25 *Nîmirum* (a circumflex-like mark kept);
   row 44 *fiet:* (or ;); row 77 *Theman* (1750 and Wikisource *Themam*).
