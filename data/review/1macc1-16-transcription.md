# 1 Maccabees: the printed text (phase 1 summary)

*2026-12-16. Decision 85's phase 1 for 1 Maccabees, 1738's* MACHABAEORVM LIBER I. *(OSIS `1Macc`, USFM `1MA`), leaves
1096–1129. Gate: the printed text → `text/orig/1MA.usfm`. Readers' notes, brief, status and merge: `1macc1-16-readers/`.
Nothing is committed. **Approved by Nathan 2026-12-16** ("Approve, phase 2"; decision 133), moved to `text/orig/1MA.usfm`.*

## Questions for you

1. **Approve the printed text** (`text/orig/draft/1MA.usfm`, 928 verses in 1738's own numbering, decision 90; maps in phase 2,
   not versified) for `text/orig/1MA.usfm`? **Recommended.**
2. **Then phase 2** (maps for the Vulgate, the Greek and the WEB; propose; the notes search with 1554 and 1573, above all for the
   eleven footnotes and 8:8; a proofread)? **Recommended.**

**Decision:** approved as recommended, items 1–2 (Nathan, 2026-12-16, "Approve, phase 2"; decision 133).

## What was done

- `lines --heads --leaves 1094-1156`: 1 Maccabees on 1096–1129, 2 Maccabees on 1129–1154. `books.py` and the parallels
  (`sources/parallel/vulgate|lxx|web/1Macc.tsv`) already had the book; no Wikisource, no 1726.
- `lines 1Macc 1-16 --leaves 1096-1129`: 3,228 rows voted from 1738's OCR (12,053 words) and 1750 (558), 1,630 words from neither,
  0 doubts (no third witness). The vote missed *CAPVT X.* and *CAPVT XII.*. The page images 1099–1129 were fetched by hand with
  `curl` after `archive.page_image` hung on 1099; the sheets were then drawn.
- **Sixteen readers**, about two leaves each (`1macc1-16-readers/reader-NN.md`): every line read on the page in bands.
  `merge.py` → `data/witnesses/read-1738/1Macc1-16.tsv` (3,222 rows) and `.corrections.tsv` (2,525 rows changed, 44 added, 50
  removed); no problems, chapters 1–16 in order.
  - **Removed**: running heads, a page number, the chapter summaries the vote kept (chapters 2, 3, 6, 9, 10, 13, 14), OCR noise.
  - **Added**: `\c 10` and `\c 12` where the page prints them; 13:1's first line and 14:19's line on 1125, which the OCR lost; on
    1109 and 1111, 22 column-1 lines the OCR had run into column 0's rows (1109's "short column" was this, not lost lines); the
    catchwords and footnotes the vote lacked.
  - **Corrected**: almost every row: long ſ read as f (*sit*, *sese*, *suis*), æ as ae, *ludas* for *Iudas*, *&* for *ct*, spaced
    stops, words run together, gutter letters, and every verse number.
- **2:26** was set by no reader (the seam between readers 01 and 02): placed by Claude at *aramque* (1098 col. 1 line 102), where
  the page sets a wide space as before 24 and 25 and 1750 prints 26; noted in `reader-01.md`.
- `draft 1Macc 1-16 --from-ocr` → `text/draft/1MA.usfm`; `orig 1Macc 1-16 --read-lines` → **`text/orig/draft/1MA.usfm`** and
  `data/orig/1Macc.pages.tsv` (every verse has its leaf). Title set by hand as the page prints it (Claude, on 1096): `\mt1
  MACHABAEORVM` (large capitals, no point) / `\mt2 LIBER I.` (smaller), by `orig-titles.md`'s rule; `\h Machabaeorum I`, `\toc1
  Machabaeorum Liber Primus`, as 4 Esdras's.
- `data/decisions/1Macc.orig.tsv`: four indents the hOCR missed (11:44, 13:49, 14:4, 15:37) and one it invented (inside 14:28, *Quum
  sæpe*, beside the margin's 29), each seen by Claude on the page image.
- `data/status.tsv`: 1Macc.1–16 added, `in-review` (only these rows; `ledger refresh` would also have reordered other books' rows).
- `docs/editions.md`: "1 Maccabees in 1738 (phase 1 transcription)".
- Tests: 246 pass (no code changed).

## The text as printed

- **928 verses** in 1738's own numbering: 64, 70, 60, 61, 69, 63, 50, 32, 73, 89, 75, 54, 54, 49, 41, 24. Against the Clementine
  (929: 67, …, 68 in 5, 74 in 11) and Brenton (924: 53 in 12 and 13): the Vulgate's count in 13 chapters, the Greek's in chapter 1.
  Where it divides otherwise (each in the readers' notes):

  | ch. | 1738 against the Vulgate |
  |---|---|
  | 1 | 1–19 as the Vulgate; 20–22 join its 21–22, so 23–30 are the Greek's; one more division in the Greek's 30–31, so 31–64 are the Greek's 30–63; the Greek's 64 is not printed |
  | 2 | 8 one clause early (*et hic interea*); 26 at *aramque*; 44 half a verse early (*a quibus illi*) |
  | 3 | 19 (*nulloque discrimine*), 21 (*vt nos*), 35 (*tum de Iudæam*), 36 |
  | 4 | 21 covers its 21–22; 22 = its 23; its 24 split into 23–24; from 25 as the Vulgate |
  | 5 | its 68 split into 68 (*Deinde deflexit*) and 69 (*eorumque aras*) |
  | 6 | 4 one clause early (*sed non potuit*); 45–46 |
  | 7 | 2–6 divided otherwise |
  | 9 | 56 (*neque loqui amplius*), 63 |
  | 10 | 16/17, 28/29, 36/37, 61/62, 71; **the margin prints no 24** (placed at *decreuit*) |
  | 11 | 18, 25; 67–75 are its 66–74 (its 67 split, its 69–70 joined); **the margin prints no 59** (placed at *eiusque*) |
  | 12 | 32 one clause early (*direptisque*) |
  | 13 | 42, 46, 50 |
  | 14 | 27 (*Die mensis*), 29 |
  | 15 | 11 and 12 (*Tryphon videns*, *recepit se fuga*) in the reverse of its order; 34, 36, 41 |
  | 16 | 5–6 (*Et acta Modini*, *Interiacebat*), 12–13 |

  8 as the Vulgate throughout.
- **Verse numbers not in view**: the gutter or the image's edge cuts 1738's margin on most leaves (1097, 1099–1103, 1105, 1107,
  1108, 1113–1118, 1120, 1123, 1124, 1126, 1127). There the numbers are placed from 1750's margin (1750 sets 1 Maccabees line for line
  with 1738, margin numbers included, checked wherever 1738's numeral shows whole or in part), the visible fragments and the wider
  space 1738 sets before a verse, always at a sentence start. Each reader lists these, and the letters and stops restored at the
  gutter and the edge (1100 col. 1, 1101 col. 0, 1102 col. 1, 1115 col. 0, 1123 col. 0, 1124 col. 1).
- **No *G.*/*L.*/*H.* marks**, unlike Tobit, Judith, Wisdom and Sirach; 14 parentheses kept where printed; no asterisks (a blot after
  13:54 *Gazæ habitauit.* the vote took for one).
- **Eleven footnotes** (`%` rows of the read lines, their calls taken out), Castellio's glosses: 1:20 *l)*, 3:50 *a)*, 7:1 *b)*,
  7:8 *c)*, 8:5 *d)*, 8:8 *e)*, 9:15 *f)*, 9:37 *g)*, 10:30 *a)*, 12:50 *b)*, 13:54 *c)*. Six cite Josephus; 10:30's says *Hoc
  verbum ex Iosepho adiecimus.* **8:8**: Castellio's text reads *et Lycaoniam, Myliada, Lydiam* where the Vulgate has *regionem
  Indorum, et Medos, et Lydos*, and his note gives the reason: *Et in Græco, et in Latino legitur, Indiam et Mediam: sed est locus
  alioqui corruptus, et hoc quum omnes, tum Liuii refellit historia.* For phase 2's notes.
- **Paragraphs**: 27, each chapter's opening and eleven indents (1:12, 11:44, 11:52, 11:57, 12:28, 12:35, 13:27, 13:43, 13:49, 14:4,
  15:37), all checked on the page by the readers and the four the hOCR missed by Claude.
- **Kept as printed** (decision 58), for phase 2 to correct in the edited text: 7:5 *adpe-/tebet* (for *adpetebat*; 1750
  *appetebat*), 8:23 *ab ei* (1750 *eis*), 9:9 *inquinnt* (a turned u), 10:49 *que ugna* and *fuge-/run*, 10:68 *dolorc*, 11:6
  *consalu arunt*, 11:9 *lege, v Ptolemæus* and *elocare,*, 11:14 *ea empestate*, 11:49 *dexre-*, 14:35 *eláborauit* (the accent
  printed), 14:48 *adfigerentnr*, 15:10 *ad cum* (1750 *ad eum*; perhaps a worn e), 16:2 *idue* (for *idque*), 3:44 *Itaque con*
  with no hyphen, 6:28 *copiarum* with a turned m; commas with no space after them. Names as printed: 2:1 *Matthathias* (1750
  *Mattathias*), 3:38 *Dorimenis*, 4:15 *Assaremotha*, 15:23 *Sampsaci*, *Sidan*.
- **The book's end**: 1129 col. 1 line 3, *est.* (16:24); no FINIS, a blank, a woodcut ornament, then *MACHABAEORVM / LIBER II.*

## Points to read in another copy of 1738 (not questions)

The verse starts the readers placed with least certainty, kept as placed: 1:20–22, 1:26, 1:46, 2:4–5, 2:33, 2:36, 3:9, 3:12, 3:19,
3:21, 3:24, 3:28–29, 3:31, 3:50, 4:13–15, 4:59, 5:3, 5:45, 5:50, 5:65, 6:29, 6:41, 6:61, 7:2, 7:35, 7:49, 8:10, 9:4, 9:18, 9:24,
9:56, 10:17, 10:29, 10:71, 11:46, 12:12, 12:29, 12:46, 13:15, 13:46, 13:50, 14:22, 14:32, 15:14, 15:23. Also the restored gutter
and edge letters and four stops taken from 1750 (1102 col. 1), all listed in the readers' notes.
