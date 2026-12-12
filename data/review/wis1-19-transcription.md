# Wisdom 1–19, phase 1: the transcription

*2026-12-12. Decision 85's phase 1 (PLAN.md §4), the fourth book of the Apocrypha, the next in 1738's own order after
Judith (3 Esdras, Tobit and Judith stand before Esther; Wisdom follows the Song of Songs; decision 93: Castellio's order
checked book by book). Gate: the printed text → `text/orig/WIS.usfm`. Readers' notes, brief and merge: `wis1-19-readers/`. **Approved by Nathan 2026-12-12** ("Approve, phase 2"), moved to
`text/orig/WIS.usfm`.*

## Questions for you

1. **Approve the printed text** (`text/orig/draft/WIS.usfm`, 434 verses) for `text/orig/WIS.usfm`. Decision 90 settles the base
   (1738) and the numbering (1738's own, with maps in phase 2; not versified). **Recommended**: approve.
2. **Verse numbers placed where the scan hides 1738's margin** (item 4): the words are read on the page; only where some numbers
   stand was taken from 1750's margin (a reprint of 1738's numbering where it can be seen) and Wikisource. **Recommended**: keep
   them; a second copy of 1738 could confirm them later.

**Decision:** approved as recommended, items 1 and 2 (Nathan, 2026-12-12).

## What was done

1. **What was read.** 1738 leaves **756–772**. Leaf 756 opens with the title *SOLOMONIS SAPIENTIA.*, the head *IN SOLOMONIS
   SAPIENTIAM ARGVMENTVM.* and an italic summary of the whole book, then *CAPVT I.* and its summary; every chapter has one. None
   is text (decision 67). Wisdom ends on 772, which it fills only at the top (17 lines in column 0, 16 in column 1), with 19:21
   *… vt non ei omni et tempore adesses et loco.*; below it Sirach begins (*ECCLESIASTICVS, SIVE SAPIENTIA IOSVAE SIRACHI
   FILII.* and the translator's preface), and Wisdom's last two footnotes are printed at the very foot of 772.
   `pipeline lines Wis 1-19 --leaves 756-772` voted 1,570 rows from 1738's OCR (5,816 words), 1750 (253) and Wikisource (118; it
   numbers as 1738 does), with 554 unknown and 120 doubts. No 1726. Eight readers read two leaves each (the last two and a half),
   one after another; `wis1-19-readers/merge.py` merged them into `data/witnesses/read-1738/Wis1-19.tsv`: 1,538 rows, `\c 1`–`\c 19`
   in order, 1,251 corrections, every doubt settled on the page. **65 voted rows removed**: the book's summary (26–33), the chapter
   summaries, running heads, junk rows, and 1543–1571 (Sirach's title and preface, the vote's `#19` at 1565 being the preface's
   verse 4). **Restored**: `\c 9` (*CAPVT IX.*, row 588, foot of 762 col. 0) and `\c 16` (row 1168, foot of 768 col. 0), which the
   vote missed; row 905's voted `\c 10` is *CAPVT XIII.*; words the vote dropped (1:3 *ten-/tataque*, 1:4 *in*, 17:17 *quis*, 18:3
   *dux*, 19:21 *omni*), a column-1 line the vote ran into column 0 (765) and a lost line (14:30 *plectit.*); catchwords taken out of the
   text (757 *sint.*, 766 *natus.*, 768 *inde*, 770 *pelien-*). The vote's verse numbers were wrong almost everywhere (one or two off
   in most chapters): every `#N` was placed again from the margin.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/WIS.usfm`; `orig --read-lines` → `text/orig/draft/WIS.usfm` and
   `data/orig/Wis.pages.tsv` (every verse has its leaf). Title `\mt1 SOLOMONIS SAPIENTIA.` as the page prints it, set in the draft
   by hand (the builder writes *Sapientia*; `\h`/`\toc` *Sapientia*, to be set in phase 2).
3. **Numbering: 1738's own, the same as Wikisource's, neither the Vulgate's nor the Greek's** (decision 90; maps in phase 2):

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | all |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1738 | 16 | 23 | 18 | 20 | 24 | 26 | 30 | 21 | 19 | 21 | 26 | 27 | 18 | 30 | 19 | 29 | 21 | 25 | 21 | 434 |
   | Vulgate | 16 | 25 | 19 | 20 | 24 | 27 | 30 | 21 | 19 | 21 | 27 | 27 | 19 | 31 | 19 | 29 | 20 | 25 | 20 | 439 |
   | Greek (Brenton; WEB) | 16 | 24 | 19 | 20 | 23 | 25 | 30 | 21 | 18 | 21 | 26 | 27 | 19 | 31 | 19 | 29 | 21 | 25 | 22 | 436 |

4. **Verse numbers from 1750 and Wikisource.** The scan cuts 1738's margin (the gutter, or the image's edge) at 1:8–16, 2:1–11,
   4:2–20, 6:18–19, 7:8–23, 9:2–17, 11:20–26, 12:16 (only a *5* shows), 14:23–24, 16:1–13 and the first digit of 18:13–25. There
   the readers placed the numbers from 1750's margin (whose lines match 1738's), from fragments of the numerals and from Wikisource,
   always at a sentence start; the words are unchanged. 6:14–15: 1738's numerals stand a line above where 1750, Wikisource and the
   Vulgate begin those verses (at *et a quibus* and *Vltro* against *Vltro* and *nec*); written as the page sets them.
5. **Paragraphs.** One per chapter opening (the drop capitals); the readers saw no other indent. The hOCR's three false indents
   (13:9, 15:13, and 19:1's line below the drop capital) are taken away by `data/decisions/Wis.orig.tsv` (`¶-`, each with its
   leaf and line).
6. **Castellio's marks.** *L.* … *G.* (11 each, no *H.*): 1:15, 2:8, 5:14, 5:17, 5:24–6:1, 8:13, 11:4, 11:6, 17:1 (twice), 17:6.
   Passages from the Latin (the Vulgate) set inside his Greek-based text, *G.* returning to the Greek; kept where printed (5:24's
   *tia.,L.* with the comma-like mark the page shows). For phase 2, as Tobit and Judith (decision 92): the edited text drops them, a
   head note explains them.
7. **Footnotes.** 44, lettered *a*–*q* (756–760), *a*–*z* (763–770), *a*–*e* (770–772), kept as `%` rows of the read lines, their
   calls taken out of the text (not in the printed text). Most gloss a word (*a) Deus potens.*, *h) artem nauigandi.*, *n) serpentem
   æneum.*); some summarize (*k) Impiorum conditio.*, *l) Piorum exitus.*, *p) Ad principes admonitio.*, *q) Sapientiæ natura.*), and
   a few explain (*g) Leuius peccant, qui Dei opera, vt ignem, vt aquam colunt, quam qui simulacra.*, 766; *p) Manna, quæ nix quædam
   et glacies erat, …*, 769). One cross-reference: 758 *Vide Ecclésiastici 16,4.*, its letter printed *b* where the sequence (*g*, then
   *i k l m*) wants *h*: written as it looks. 770's *s) scilicet quod esse reipsa,erant enim tantum spectra.*: *quod* has a second
   letter printed over its end (*quodt*?), read *quod*. Signatures (*X x*, *X x 5*) and catchwords as `%` rows. Asterisks: none.
8. **Kept as printed** (decision 58), for phase 2 to read in the edited text: 2:12 *peccatas* (a misprint for *peccata*); 7:7 *nihil
   facio* (checked by Claude on the sheet; 1750 and Wikisource *nihili*); 7:23 *mentium* (others *mentis*); 7:1 *primigeno*; *adparet*;
   15:16 *fingere,* (Wikisource a full stop); 17:9 *aerem*; 17:14 *caussæ*; commas and colons with no space after them; the drop
   capitals' second letters as printed (*POtior*, *SVm*, *DEus*, *ETenim* …). Worn stops read as the readers saw them (1:6
   *auditor.*, 1:15 *conciliatio.*, 1:7 *plet,*, 16:23 *esse.*; footnotes ending in commas on 765–767).
9. **Long ſ and f.** Every *f* checked by the readers on enlarged crops; the printed text's words with *f* that neither Wikisource
   nor 1750 has were listed and all are real words (*adfecisti*, *adflictarent*, *festiue*, *inflauit*, *profligatæ* …).

## Checks

- Every verse 1–N present in each chapter, no duplicates; 434 verses; 19 paragraphs; no `\f` in the printed text.
- `data/orig/Wis.pages.tsv`: no verse without a leaf.
