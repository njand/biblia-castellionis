# 4 Esdras: the printed text (phase 1 summary)

*2026-12-15. Decision 85's phase 1 for 4 Esdras (in scope by decision 116), 1738's* ESDRAE LIBER IIII. *(OSIS `2Esd`, USFM `2ES`; the
KJV's 2 Esdras), leaves 1068–1096. Nothing is committed.*

## What was done

- `books.py`: `2Esd` after Bel, before 1 Maccabees (1738 prints it after Malachi, before *MACHABAEORVM LIBER I.*). The WEB's 2 Esdras
  parsed; the Clementine Vulgate here and Brenton lack 4 Esdras; no Wikisource, no 1726.
- `lines 2Esd 1-16 --leaves 1068-1095`: 2,739 rows voted from 1738's OCR and 1750 (the OCR missed the headings of chapters 3 and 4).
- **Fourteen readers**, two leaves each (`2esd1-16-readers/`, `BRIEF.md`, `STATUS.md`, `reader-NN.md`): every line read on the page;
  2,750 rows, 2,365 changed from the vote; the end of Malachi, the running heads, page numbers and chapter summaries taken out;
  `\c 3` and `\c 4` set; the book's last ten lines, on leaf 1096 above *MACHABAEORVM LIBER I.*, added (reader 14). `merge.py`: no
  problems. → `data/witnesses/read-1738/2Esd1-16.tsv`, `.corrections.tsv`.
- `draft 2Esd 1-16 --from-ocr` → `text/draft/2ES.usfm`; `orig 2Esd 1-16 --read-lines` → **`text/orig/draft/2ES.usfm`** and
  `data/orig/2Esd.pages.tsv`; title `\mt1 ESDRAE LIBER IIII.` as printed (leaf 1068, reader 01), `\h Esdrae IV` as 3 Esdras's.

## The text as printed

- **872 verses** in 1738's own numbering (decision 90): 40, 48, 37, 52, 55, 59, 70, 60, 47, 60, 46, 51, 58, 48, 63, 78. Chapter 7 is
  numbered as the KJV, without the passage found in 1875 (1738's 7:36–70 are the WEB's 7:106–140); elsewhere 1738 mostly follows
  the WEB's numbers, dividing otherwise in places (3:31 split, so 37 verses; 5:52 = WEB 52–53; 8:48–62 one behind; 9:13–21; 10:59
  split; 11:13–16, 30–31, 40–41; 14:46–48; 16 several, KJV 77–78 joined), each in the readers' notes.
- **1738's margin has no 8:3 and 8:4** (reader 07): its 8:2 runs on through the WEB's 8:3–4, and the next numeral is 5. Kept as printed;
  whether the edited text should number them is a phase 2 question.
- **34 footnotes** kept as `%` rows (Castellio's glosses: *c) Addirim…*, *e) Malacbias* (b or a worn h) *ad verbum est Iouæ nuntius*, *o) In vetere
  legitur…*, *c) imperium Romanum*, *d) duodecim Cæsares*, *k) Christus* …); five asterisks with no footnote taken out
  (rows 742, 945, 1440, 1739 and 16:50, listed by readers 04, 05, 08, 09, 14); no *G.*/*L.*/*H.* marks; one indent (1:37).
- **The scan cuts the page** on many leaves (the right edge of the outer column, the gutter of the inner): margin numerals, and some
  line-end letters and stops, are placed or restored from **1750**, which prints 4 Esdras line for line with its margin numbers
  (`sources/archive/1750/text.txt` ~140000–143000; readers 01–03, 05, 07–13; readers 04 and 06 missed it), the visible fragments, the
  spacing and the WEB. Each reader lists what was placed this way. Misprints kept (decision 58): *He is*, *iusſisſti*, *mnndum*,
  *merccdem*, *perlculorum*, *ereuerit*, *tnr*, *ædfiicium*, *ca po*, *ibi* (1750 *tibi*), *teram* and others; accents as printed
  (*misére*, *díco*, *Hîc*).
- **Points to read in another copy of 1738** (not questions): the gutter and edge letters each reader restored, and the doubtful
  verse starts (e.g. 4:5, 5:15, 7:23, 7:30, 9:14, 10:26, 11:46, 14:25, 15:17, 16:23), all in `2esd1-16-readers/STATUS.md`.

## Questions

1. **Approve the printed text** (`text/orig/draft/2ES.usfm` → `text/orig/2ES.usfm`), in 1738's own numbering, with the gap at 8:3–4 as
   printed? **Recommended.**
2. **Then phase 2** (maps for the WEB; propose; notes; a proofread)? **Recommended.**

**Decision:** approved as recommended, items 1–2 (Nathan, 2026-12-15, "Approve, phase 2"; decision 119): `text/orig/2ES.usfm`, the gap at 8:3–4 as printed; phase 2 begun.
