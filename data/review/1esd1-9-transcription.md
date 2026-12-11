# 3 Esdras 1–9, phase 1: the transcription

*2026-12-10. Decision 85's phase 1 (PLAN.md §4), the second book of the Apocrypha read and the first in Castellio's order
(decision 93). Gate: the printed text → `text/orig/1ES.usfm`. Readers' notes, brief and merge: `1esd1-9-readers/`. **Approved by Nathan 2026-12-10** ("Approve, phase 2"), moved to
`text/orig/1ES.usfm`.*

## Questions for you

1. **Approve the printed text** (`text/orig/draft/1ES.usfm`, 451 verses) for `text/orig/1ES.usfm`. Decision 90 already settles the
   base (1738) and the numbering (1738's own, with maps; not versified), so nothing new needs deciding. **Recommended**: approve.

## What was done

1. **The book.** Castellio's *ESDRAE LIBER III.* is the Greek 1 Esdras (the Vulgate's 3 Esdras). It was added to `pipeline/books.py` as
   OSIS `1Esd`, USFM `1ES`, before Tobit, and cited *3Esd* (`publish.CITATION`). Parallels: Brenton's Greek and the WEB
   (`sources/parallel/{lxx,web}/1Esd.tsv`, 448 verses). The Clementine Vulgate on eBible lacks 3 Esdras (its appendix), and the KJV
   table has no Apocrypha.
2. **What was read.** 1738 leaves **554–570** (pp. 482–498). Nehemiah ends in the top half of 554; then an ornament, *ESDRAE LIBER
   III.*, *CAPVT I.* and its summary. The book ends at 9:56 *didicerant.*, two-thirds down 570 col. 1, with no *FINIS*; its catchword
   is *TOBIAS.* and 571 opens Tobit. `pipeline lines 1Esd 1-9 --leaves 554-571` gave 1,647 voted rows. **Neither Wikisource nor 1726
   has this book**, so the vote rested on 1738's OCR (6,193 words) and 1750's (290), with 945 unknown, and no doubts list. Nine
   readers read two leaves each, one after another. `1esd1-9-readers/merge.py` merged them into
   `data/witnesses/read-1738/1Esd1-9.tsv`: 1,604 rows, `\c 1`–`\c 9` in order, 1,326 corrections. **63 voted rows were removed**:
   - Nehemiah 13 (12–42);
   - the title (43);
   - the chapter summaries (3–7, 257, 673–674, 919–921, 1071, 1123);
   - the running heads (263, 411, 457–458, 863–864, 1458–1459);
   - gutter fragments from the facing leaf (83–95, odd rows), a duplicate fragment (965), and Tobit's head (1647–1648).

   **Lines the vote lost were restored**:
   - 561 col. 1 line 103 (*na, Meani, Naphisi, Accubo, Acipha,*);
   - 568 col. 1's last line (*Hierosolyma ingens virorum, mu-*);
   - two lines the OCR ran into neighbouring rows (963, 1014);
   - the words *rium suum* (264), *vaticinantibus* (1079) and *concesseris* (1443).

   The vote's verse numbers came from another count almost everywhere, so every `#N` was placed again from the margin and the margin
   numerals the OCR read into the text were taken out.
3. **Draft and printed text.** `draft --from-ocr` → `text/draft/1ES.usfm`; `orig --read-lines` → `text/orig/draft/1ES.usfm` and
   `data/orig/1Esd.pages.tsv`. Title `\mt1 ESDRAE LIBER III.` as the page prints it (`\h Esdrae III`, `\toc1 Esdrae Liber Tertius`,
   as Ezra's *Esdrae Liber Primus*).
4. **Numbering: 1738's own, which 1750's margin repeats line for line.** It is near the Greek's but not the same:

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | all |
   |---|---|---|---|---|---|---|---|---|---|---|
   | 1738 | 58 | 31 | 24 | 63 | 73 | 34 | 13 | 99 | 56 | 451 |
   | Greek (Brenton; WEB) | 58 | 30 | 24 | 63 | 73 | 34 | 15 | 96 | 55 | 448 |

   Within chapters the starts drift and come back: 1:8–24, 2:2–7, 4:5–27, 5:39–58 and 5:65–72, 6:28–31, 7:4–13, 8:2–99 and 9:46–56.
   Kept as printed (decision 90); phase 2 gives the Septuagint (and the WEB) its map.
5. **Paragraphs.** The nine chapter openings and fifteen indents the readers saw on the page, among them 4:47, 5:65, 6:6, 6:23, 8:47,
   8:69, 8:93 and 9:45.
6. **Footnotes.** Two, kept as `%` rows of the read lines, their calls taken out of the text (footnotes are not in the printed text):
   - *a) Hoc ( ) ex 1.Esd.7,9. adieci.* (565), to 8:5 *(primo die mensis quinti)*: Castellio's parenthesis added from Ezra 7:9.
   - *a) hoc correximus ex 2, Esdr. 8, 9.* (570), to 9:50 *Attharates*: the name corrected from Nehemiah 8:9.

   Catchwords and the signatures *Hh 2*–*Hh 5*, *Ii* as `%` rows. One asterisk with no footnote was taken out (3:8, row 407).
7. **Castellio's mark *G. L.*** An italic line by itself between chapter 1's summary and 1:1 (554 col. 0 line 77), with no *H.* to
   close it. It is kept as a row of the read lines and left out of the printed text, as at Daniel 13:1 (Susanna), where the same line
   stands before the chapter. For phase 2: like Daniel's, it probably marks a text translated from the Greek; a note may say so.
8. **Words printed run together** (*etSanabassaro*, *DominoIsraelitarum*, *IessueCadmiele* …) are written with the space, as in the
   other books. The readers differed at first; the merge made them agree.

## Checked on the page by Claude (reading sheets)

- Row 558 (4:34) *eodem r currat*: the e of *recurrat* did not print, and the gap is clear on sheet 040. Kept as printed, as Isaiah
  51:17 *Expergi cere*. Reader 03 had written *recurrat* (1750); the edited text will want it.
- Rows 538–565 (4:29–36): the readers' numbers 29–36 match the margin, and the words match the page.

## For your later pass (the readers' notes list them with rows)

- **Verse starts placed by the sequence, 1750's margin and the spaces where 1738's gutter hides the numeral**:
  - 1:6, 1:8–18, 1:19;
  - 4:3–18 (4:5 and 4:7 on sense alone);
  - 4:62–63, 5:1–9;
  - 5:60–72 (last digits only);
  - 8:35–51, 8:95–99;
  - 9:2–7.
- **Choices between two places on a line**:
  - 1:13 *Deinde* (the Greek: *in omnes*);
  - 2:7 *præter* or *equis*;
  - 5:17, 19, 23, 31, 32 in the list of families;
  - 5:49 *illi tamen*, 5:60 *Dominum laudantes* or *habentes*;
  - 7:8 *quum quidem* or *postulabat*;
  - 9:47 at the margin (the Greek: *et vniuersi*), 9:51 *omnes*.
- **Readings kept as printed**:
  - 5 *Ad Adonicane* (for *Ab*), *sex* with no stop;
  - lower-case *hierosolymitan-*, *israeliticarum*, *israeliticorum*, *domino* (1:3);
  - *Thera* and *Thara*;
  - row 1430 *eis* (1750's OCR: *cis*);
  - row 109 *eis* or *iis*.
- **Uncertain marks left to the readers' reading**:
  - commas or broken stops at rows 712, 740, 742, 766;
  - possible accents or specks over *qui* (233, 320), *vsque* (1407), *Bebais* (1563);
  - raised bracket-like marks before *qui* (1235) and *et* (1342), left out;
  - row 1593 *professori.* (1750: a comma).

**Decision:** approved as recommended (Nathan, 2026-12-10).
