# Judith 1–16, phase 1: the transcription

*2026-12-11. Decision 85's phase 1 (PLAN.md §4), the third book of the Apocrypha in Castellio's order (decision 93: 3 Esdras,
Tobit, Judith). Gate: the printed text → `text/orig/JDT.usfm`. Readers' notes, brief and merge: `jdt1-16-readers/`. **Approved by Nathan 2026-12-11** ("Approve, phase 2"), moved to
`text/orig/JDT.usfm`.*

## Questions for you

1. **Approve the printed text** (`text/orig/draft/JDT.usfm`, 344 verses) for `text/orig/JDT.usfm`. Decision 90 settles the base
   (1738) and the numbering (1738's own, with maps; not versified). **Recommended**: approve.
2. **Two verse numbers supplied** (item 4): 1738's margin prints none at 8:8 and 9:4; they are set where Wikisource (and the sense)
   puts them. **Recommended**: keep them.

**Decision:** approved as recommended, items 1 and 2 (Nathan, 2026-12-11).

## What was done

1. **What was read.** 1738 leaves **586–605**. Tobit ends on 586; Judith (*IVDITHA.*) runs to 16:27 *ad hanc diem colitur.* on 605
   col. 1, and Esther's Greek additions (*ESTERA*) follow. `pipeline lines Jdt 1-16 --leaves 586-605` voted 1,872 rows from 1738's
   OCR (7,264 words), 1750 (431), Wikisource (150; `data/witnesses/wikisource/Jdt.tsv`, which numbers as 1738 does) with 629
   unknown, and 160 doubts. No 1726. Ten readers read two leaves each, one after another; `jdt1-16-readers/merge.py` merged them
   into `data/witnesses/read-1738/Jdt1-16.tsv`: 1,881 rows, `\c 1`–`\c 16` in order, 1,401 corrections, every doubt settled on
   the page. **14 voted rows removed**: the chapter summaries (195–196, 263–265, 489, 638–640, 1248–1250), a duplicate half-line
   (1031) and a running head (1548). **Restored**: `\c 4` (*CAPVT IIII.*, 589, which the vote missed); column-1 lines the vote had run
   into column 0 (595, 597); 597 col. 1's lost last line; words the vote dropped (*belli*, *mundis*, *viamque*, *omnes*, *tu*,
   *credidi*, *porro duces*, *dimotis*, *propius* …) and *L.*/*G.* marks it lost (6:16, 7:13, 11:9, 12:18, 13:6). The vote's verse
   numbers were wrong almost everywhere: every `#N` was placed again from the margin (cut by the gutter on several leaves; those set
   by sequence and sense, listed in the readers' notes).
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/JDT.usfm`; `orig --read-lines` → `text/orig/draft/JDT.usfm` and
   `data/orig/Jdt.pages.tsv` (every verse has its leaf). Title `\mt1 IVDITHA.` as the page prints it (`\h`/`\toc` *Juditha*, the
   draft's, to be set in phase 2).
3. **Numbering: 1738's own, the same as Wikisource's, neither the Vulgate's nor the Greek's** (decision 90; maps in phase 2):

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | all |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1738 | 15 | 16 | 13 | 16 | 24 | 24 | 30 | 35 | 16 | 23 | 20 | 20 | 21 | 23 | 21 | 27 | 344 |
   | Vulgate | 12 | 18 | 15 | 17 | 29 | 21 | 25 | 34 | 19 | 20 | 21 | 20 | 31 | 18 | 15 | 31 | 346 |
   | Greek (Brenton; WEB) | 16 | 28 | 10 | 15 | 24 | 21 | 32 | 36 | 14 | 23 | 23 | 20 | 20 | 19 | 13 | 25 | 339 |

4. **Two numbers supplied.** No numeral is printed beside 8:8 (*quæ tanta cum religione tenebat*, 595 col. 0 line 54, mid-line) or
   9:4 (*Nam tu et illis superiora*, 597 col. 0 line 100; the margin blank to the fold); the numbers before and after are printed.
   `#8` and `#4` were added to the read lines (and readers 05–06's files) at Wikisource's places, which are the sentence starts. The
   words are unchanged.
5. **Paragraphs.** One per chapter opening (the drop capitals); the readers saw no other indent. Chapter 16's song (16:1–18) is set as
   prose, not as verse lines.
6. **Castellio's marks.** *L.* … *G.* throughout (240 in the printed text; no *H.*): passages from the Latin (the Vulgate) set inside
   his Greek-based text, *G.* returning to the Greek. Kept where printed, verse numbers before a mark that opens a verse; 16:27 opens
   with *L.* and has no *G.* after it. A few are printed with a comma (6:2 *L,*, 6:3 *G,*) or no stop (8:23 *L*), kept so. For phase 2,
   as Tobit (decision 92): the edited text drops them, a head note explains them.
7. **Footnotes.** Six, kept as `%` rows of the read lines, their calls taken out of the text (not in the printed text):
   - 7:2 *a) L. viginti. b) G. viginti duo.* (593): the Vulgate's and the Greek's numbers beside Castellio's;
   - 7:17 *c) Ammonitæ legitur, sed ii in valle castra posuisse dicuntur.* (594);
   - 8:1 *d) L. Achitobum, Melchiam, Enanem, Nathaniam, Salathielem, Simeonem, et Rubenem.* (595): the Vulgate's genealogy;
   - 14:15 *a) L. muros ex suis cauernis egressos.* (603; *muros* as printed, the Vulgate's *mures*);
   - 16:19 *b) scilicet propter cædem.* (605).

   Catchwords and the signatures *Kk 2*–*Kk 5*, *Ll*–*Ll 3* as `%` rows. No asterisk calls; the asterisks after 16:27 are the end
   ornament.
8. **Kept as printed** (decision 58), for phase 2 to read in the edited text: 1:15 *cõuiuia* (tilde for n); 3:1 *Surios*; 4:15 *infulis*
   (the Greek's turbans, not *insulis*); 7:3 *Cyamonem*; 7:23 *cla de*, *siti et*; 10:9 *voee*; 11:9 *vatés*, 12:18 *vidèrat*, 13:9 *precàndum*
   (stray accents or marks); 12:19 *clarissimis*; 14:10 *infidentium* (f, checked: the Vulgate's *incredulorum*); 14:15 the footnote's
   *muros*; 16:23 *manumifit* (f with a crossbar both sides: a misprint for *manumisit*); 15:9 *Betulienses* (printed with a gap,
   *Betuli enses*, written as one word). Lower-case names (*assyriarum*, *israelitici*, *hebrææ* …) and commas without a space as
   printed.
9. **Long ſ and f.** Every *f* checked on enlarged crops by readers 04–10 (and 01–03's ranges by their readers); none found misread
   (the vote's *fumus* read *sumus* in chapter 8, rows 916 and 946).

## Checks

- Every verse 1–N present in each chapter, no duplicates (after item 4); 344 verses; 17 paragraphs; no `\f` in the printed text.
- `data/orig/Jdt.pages.tsv`: no verse without a leaf.
