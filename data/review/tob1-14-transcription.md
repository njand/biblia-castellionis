# Tobit 1–14, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), the first book of the Apocrypha (decision 55). Gate: the printed text →
`text/orig/TOB.usfm`. Readers' notes, brief and merge: `tob1-14-readers/`. **Approved by Nathan 2026-12-09** ("Yes, as recommended", both questions; HUMAN.md decision 90), moved to
`text/orig/TOB.usfm`.*

## Questions for you

1. **Base edition: 1738, as for the Old Testament.** PLAN.md §4 left the Apocrypha's base "to be decided with M7". This transcription
   uses 1738 (Leipzig), where the book is complete, numbered and on the same pages the OT readers used. **Recommended**: 1738 for the
   whole Apocrypha, as for the OT.
2. **Numbering: keep Castellio's own.** 1738 numbers Tobit its own way, matching neither the Vulgate nor the Greek. Chapter by chapter:

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | all |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1738 (= Wikisource) | 33 | 22 | 22 | 25 | 34 | 22 | 21 | 24 | 12 | 19 | 28 | 24 | 23 | 20 | 329 |
   | Vulgate | 25 | 23 | 25 | 23 | 28 | 22 | 20 | 24 | 12 | 13 | 21 | 22 | 23 | 17 | 298 |
   | Greek (LXX; WEB, KJV Apocrypha) | 22 | 14 | 17 | 21 | 22 | 17 | 18 | 21 | 6 | 13 (WEB 12) | 19 | 22 | 18 | 15 | 245 |

   The repo's KJV table (`data/versification/kjv.tsv`) has no Apocrypha, and the KJV Apocrypha follows the Greek, a shorter recension
   than the text Castellio translated (his 13:6 says he follows the Hebrew to there, then the Greek and partly the Latin). Renumbering to
   the Greek would split and join most verses and leave many with no counterpart. **Recommended**: keep 1738's numbering in both texts
   (as Wikisource does), and give the Vulgate and the Septuagint their maps in phase 2, as the OT books have. Not versified.

## What was done

1. **What was read.** 1738 leaves **571–586** (pp. 499–514). 3 Esdras (*ESDRAE LIBER III.*) ends on 570; 571 opens *TOBIAS.*,
   *CAPVT I.* and its summary; Tobit ends on 586 col. 0 with 14:20, *IVDITHA.* following. So 1738 prints 3 Esdras after Nehemiah and
   before Tobit, not after Malachi as the 1573 order in decision 55 has it: for the Apocrypha's order. `pipeline lines Tob 1-14 --leaves
   571-586` (1,523 voted rows; words from 1738's OCR 6,092, Wikisource 136, 1750 240; 126 doubts). Eight readers, two leaves each (rows
   2–192, 193–386, 387–584, 585–785, 786–983, 984–1172, 1173–1366, 1367–1524), in parallel. Merged by `tob1-14-readers/merge.py` into
   `data/witnesses/read-1738/Tob1-14.tsv`: 1,525 rows, `\c 1`–`\c 14` in order; 1,177 corrections listed; 10 voted rows removed (chapter
   summaries 431–432, 829, 1441–1443; running-head junk 734, 932; 1445, the drop capital H read as a line; 687, the second half of note
   *c)*, joined to 635). **Lost words restored**: *ego illis,* (391), *nec* (483), *H.* (449), *et turres* (1433), *videret* (1101), an *L.*
   (1020), the first words of row 819. The vote's verse numbers were wrong almost everywhere; every `#N` was placed again from the margin.
   The vote found no `\c 4`: placed at *CAPVT IIII.* (row 430).
2. **The opening paragraph.** Before the drop capital M of 1:1 *MEMENTO*, 1738 prints, in smaller roman with a hanging indent and no
   number, *Tobæi liber, ex Nanathiele … Is igitur Tobæus in hunc modum loquitur.* (the Greek 1:1–2, put in the third person). Wikisource
   leaves it out. Set as **verse 0** of chapter 1 (`#0` in the read lines; `\v 0` in both drafts), as Lamentations' preamble was; phase 2:
   `\d`.
3. **Draft and printed text.** `draft --from-ocr` → `text/draft/TOB.usfm`; `orig --read-lines` → `text/orig/draft/TOB.usfm` (329 verses
   and verse 0) and `data/orig/Tob.pages.tsv`. Title `\mt1 TOBIAS.` as the page prints it.
4. **Paragraphs.** Eight inside chapters, each an indent a reader saw on the page: 1:24, 3:19, 4:4, 6:3, 7:11, 8:22, 9:8, 11:12. One
   `\p` the indent reading put at 12:7 taken out (the margin numeral 7 joined to the line's box; the line is flush on the page, sheet 091).
5. **Footnotes.** Two: *b) Sara, princeps: Zara, aduersaria.* (574) and *c) L, et vnde nobis ades, bone iuuenis? …* (577, its two halves
   joined); the calls taken out of the text. No note *a)* in Tobit. Signatures *Ii 2*–*Ii 5*, *Kk* and the catchwords as `%` rows.
   Asterisks with no footnote taken out: two (row 253 before *apud parietem*; row 533 after *perfundito*). The vote's asterisks at 923
   and 956 were OCR noise.
6. **Castellio's marks.** Many *G.* … *H.* and *L.* … *H.* passages, kept as printed. Placed as the readers agreed: an opening mark after
   the verse number (`#16 L. Superbiam`), a closing *H.* before it (`H. #17 Tu`).
7. **Castellio's remark at 13:6**, inside the verse: *(Hactenus ex hebræo. Quæ sequuntur præterea, habentur in Græca lingua et partim in
   Latina.)* Printed in 1738; Wikisource leaves it out. For phase 2: a note, or kept as his.
8. **Wikisource's other omissions** (1738 prints them): 7:3 *ex captiuis, qui sunt Niniuæ*. (Reader 02 thought Wikisource lacked 1:30–33;
   it has them, `data/witnesses/wikisource/Tob.tsv`.)
9. **1750 has Tobit** (reader 01 thought not; readers 04, 05 and 07 used its margin and text).

## Checked on the page by Claude (reading sheets)

- Row 1462 (14:6) *pacatiorcs*: the letter is a c. Kept as printed; the edited text will want *pacatiores* (1750, Wikisource).
- Row 1461 *autem*: the dot over the e is a speck.
- Row 1224 (11:16) *I. post septem dies H.*: an italic I, misprint or broken type for the *L.* that pairs with *H.* Kept as printed.
- Row 1268 (12:6) *ejus*, with a j where 1738 elsewhere prints *eius*: the tail shows. Kept as printed.
- Row 483 (4:11) *G. nec sinit*: long s; the *G.* roman, not italic, as printed. Row 485 *baminis*: the m broken (it looks like *tn*).
- Rows 475–493 (4:10–13): the readers' numbers 10–13 match the margin.
- Rows 1471–1484 (14:7–11): reader 08's lines match the page.

## For your later pass (the readers' notes list them with rows)

- Verse starts placed by sense where the gutter or cut margin hides the numeral: 1:1–4, 1:29–33 (last digits only), 11:21; 11:16, where
  the margin prints *5*. Choices between two places on a line: 1:33 *mihique* or *et Tobias*; 2:17 *nolite* or *Quos*; 8:21 *Tu quidem*;
  9:2 *Azaria* (the Vulgate begins at *si me*).
- Readings kept as printed: 1:0 *fuisser* (row 11), *cu / iusdam* (no hyphen), *adfe-*; 5: *redite alui* (*salui*), *Mathanem*
  (*Nathanem*), *venirent*, *si salueo*, lowercase *orcum*; 10–11 *iouanæ* lowercase; *cuî*, *seuocatis*, *caussa*.
- Uncertain marks left to the readers' reading: row 164 *cælum* (or *cœlum*), row 52 *ex*, row 269 *semper.*, row 414 *amplius,*, row 689
  *adloqui-*, row 724 *immanis*, note *c)* *L,*, row 779 *eos qui*, rows 834 *ædium.*, 933 *coniugio.*, 953 *exorari,*, row 1108 *eo*.

**Decision:** approved as recommended (Nathan, 2026-12-09): base 1738; 1738's numbering kept, not versified.
