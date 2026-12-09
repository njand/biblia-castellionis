# Jonah 1–4, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/JON.usfm`. Readers' notes, brief and merge: `jonah1-4-readers/`. **Approved for now by Claude 2026-12-09 under that order, moved to
`text/orig/JON.usfm`** (title `\mt1 IONAS.` as the page prints it, seen by Claude); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1040–1042**: Jonah begins on 1040 under the title *IONAS.* (below Obadiah's end), *CAPVT I.* and its summary;
   it ends on 1042 (4:11 *…et tam multa pecora?*, col. 1), Micah following. `pipeline lines Jonah 1-4 --leaves 1040-1042` (177 voted rows; 6 doubts,
   resolved on the page: *inter*, *caussa*, *sic* …). Two readers. Merged by `jonah1-4-readers/merge.py` into `Jonah1-4.tsv`: 183 rows; the vote held
   Obadiah's col. 1 on 1040 (removed: Obadiah's reader has it) and **lacked all of 1042 col. 1 (4:3–4:11)**: 32 rows added; on 1040 two lines ran the
   columns together (split). 186 corrections listed.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/JON.usfm`; `orig --read-lines` → `text/orig/draft/JON.usfm` (1738's numbering) and
   `data/orig/Jonah.pages.tsv`. The psalm (2:2–9) is printed as running prose.
3. **Numbering.** 1738 follows the Hebrew at the seams: its 1:17 runs on into the KJV's 2:1 (*et in eo piscis ventre … precatus est his verbis:*), its
   2:1–8 are the KJV's 2:2–9, its 3:1 (*Tum piscis … evomuit:*) the KJV's 2:10; its 3:2 holds the KJV's 3:1–2; it divides the KJV's 3:3 at *Erat autem
   Ninive* (3:3–4), so from its 3:5 its numbers are the KJV's 3:4 on; chapter 4 as the KJV. Clause shifts: 1:1/2 (*ut ad Niniven maximam*), 1:7/8 (*sic cum
   eo egerunt*), 1:10/11 (*cur istud fecisti?*), 1:13/14 (*Jovam ejusmodi verbis implorarunt*). **Versification** (`data/versification/Jonah.draft.edits.tsv`,
   13 rows, applied; checks pass): `opens` with an anchor for 1:17/2:1 (the words open chapter 2), `chapter` with a merge for 3:1, the rest splits and merges.
4. **Paragraphs.** None inside chapters. **Footnotes** *p)*, *q)* (1041) as `%` rows; Jonah has none on 1040 (its notes there are Obadiah's).
5. **Verse starts placed by sense** (gutter or cut margin): 1:5–8 (1040 col. 1; 8 at *expone nobis* the least sure), 1:9–17 and 2:1–3 (1041's gutter,
   following Wikisource; 1:14 could start at *Iouam eiusmodi*, as the versification now has it), 2:5 at *et terræ*, 3:2 before the line-final *et*.
   **As printed, to look at**: 1:3 *descendit;* (the vote a colon); row 41 *Qua* / *re* with no hyphen; 4:3 *melius est,* (a comma where 1750 has a full stop);
   row 177 *Ioua, aufer* (faint comma); note *p)* *tamquam*.
