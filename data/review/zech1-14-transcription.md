# Zechariah 1–14, phase 1: the transcription

*2026-12-09. Decision 85's phase 1 (PLAN.md §4), under Nathan's standing order of 2026-12-09. Gate: the printed text →
`text/orig/ZEC.usfm`. Readers' notes, brief and merge: `zech1-14-readers/`. **Approved for now by Claude 2026-12-09 under that order,
moved to `text/orig/ZEC.usfm`** (title `\mt1 ZACHARIAS.`, the head the page prints); for Nathan's later reading.*

## For you

1. **What was read.** 1738 leaves **1056–1065** (Zechariah begins on 1056 under Haggai's last lines, head *ZACHARIAS.*; 1:1 *MENSE octauo*;
   it ends on 1065 col. 1, *in illo tempore.*, above the head *MALACHIAS.*). `pipeline lines Zech 1-14 --leaves 1056-1065` (842 voted rows).
   Five readers, one or two leaves each (rows 2–160, 161–340, 341–523, 524–715, 716–843). Merged by `zech1-14-readers/merge.py` into
   `data/witnesses/read-1738/Zech1-14.tsv`: 863 rows, `\c 1`–`\c 14`. Removed: the summaries' stray last lines, running heads and OCR noise
   the vote kept; split: col. 0 / col. 1 lines the vote ran together (1057, 1061); added: lines and footnotes the vote lost. The `\c` the vote
   put at 1061 col. 0 line 97 (OCR junk) is the text line *ne quis penetret aut redeat, nec ad*, not a chapter. Wikisource has no Zechariah;
   1750 (`sources/archive/1750/text.txt`, mostly the same line breaks) was read beside it for the margin numerals the scan cuts and as a check.
2. **Draft and printed text.** `draft --from-ocr` → `text/draft/ZEC.usfm`; `orig --read-lines` → `text/orig/ZEC.usfm` (213 verses, 1738's
   numbering) and `data/orig/Zech.pages.tsv`.
3. **Numbering.** 1738's chapters are the KJV's; chapter 2 begins at *ITem, sublatis oculis* (KJV 2:1), not at the four horns as the Hebrew and
   the Vulgate do (their 2:1–4 = KJV 1:18–21; phase 2's maps). The verses follow the KJV except **chapter 13**, which 1738 numbers in **11**
   verses for the KJV's 9: its 6 (*agricola sum*) and 8 (*Ea sunt*) are halves of KJV 5 and 6, and its 11 begins a clause early (*tertia
   supererit in ea*). **Versified** (`data/versification/Zech.draft.edits.tsv`, 6 rows, applied; checks pass: same words, KJV counts). The
   printed text keeps 1738's numbers.
4. **13:4/5, the numeral inside a hyphenated word.** 1738 prints 5 beside the line *duent, mentiendi gratia, sed se* (leaf 1064 col. 0
   line 7), whose first word ends *gestamen in-*. The merge first put `#5` at the line's start, which split *in-/duent* across two verses
   in both texts. Reader 05 placed it at *sed se* (KJV 13:5 'But he shall say, I am no prophet'), and that is the sense: the read line and
   the printed text were corrected before approval (13:4 now ends *gestamen induent, mentiendi gratia,*; 13:5 begins *sed se negabunt*).
5. **Paragraphs.** None inside chapters (the readers found only the chapter openings' drop capitals). One `\p` the indent reading put at 1:5
   *et vates num* (the margin numeral 6 joined to that line's box) was taken out after approval, `zech-orig-fixes.md` (the line seen flush
   on the page).
6. **Footnotes.** 37 `%` rows (notes and catchwords), the calls taken out of the text. Haggai's note *e)* on 1056 left to Haggai, Malachi's
   *k)* on 1065 to Malachi. Asterisks with no footnote taken out: 11:17 (before *Heu*), 14:5 (before *comitantibus*), 14:6 (before *non erit
   cara*). No *G.*/*L.*/*H.* marks.
7. **Verse starts placed by sense** (the scan cuts the right margin; checked against 1750's margin, which agrees): chapter 1:9–19 (1056
   col. 1), chapter 8's right column, chapter 11:1–14 (1062 col. 1), and others the readers list.
8. **As printed, to look at** (corrected only in the edited draft, `zech-draft-fixes.md`, applied to `text/draft/ZEC.usfm`): 9:1 a closing
   parenthesis with no opening one (1750 *Damascus (nam … adspicere)*); 9:13 *excibo natus* (1750 *natos*); 13:7 *disspergentur* (1750
   *dispergentur*). Kept in both texts: 2:8 *disspoliarunt* (as Hosea 7:1 *disspoliant*, Micah 3:3 *disspoliatis*, Habakkuk 2:8
   *disspolias*; Gaffiot *dispoliō*, 1573 Luke 10:30 *dispoliarunt*: one spelling question for all four books, to be proposed together);
   4:13 *quid hæ sint* (4:5 *quid hæc*; 1750 also *hae*); 5:10 *hæ epham*; 14:6 *cara dies* (1750 the same); 12:11 *adadremmonius*,
   *magedonio* lowercase; 14:16 *quicum que* split at the line end with no hyphen.
9. **Corrected on the page in this pass**: 1:17 row 71 *eiigat* → *eligat* (reader 01 had asked for it to be checked; at full size it is an
   l; 1750 *eligat*), in the read lines and both drafts.
