# 2 Maccabees: the printed text (phase 1 summary)

*2026-12-17. Decision 85's phase 1 for 2 Maccabees, 1738's* MACHABAEORVM LIBER II. *(OSIS `2Macc`, USFM `2MA`), leaves 1129–1154.
Nothing is committed. 1 Maccabees is being done on another workstation; no 1Macc file was touched.*

## What was done

- `books.py` already had `2Macc` (no Wikisource, no 1726). Parallels: the WEB (555 verses), the Clementine Vulgate, Brenton's Greek.
- `lines 2Macc 1-15 --leaves 1128-1154`: 2,407 rows voted from 1738's OCR and 1750 (the OCR missed chapter 7's heading).
- **Thirteen readers**, two leaves each (`2macc1-15-readers/`, `BRIEF.md`, `STATUS.md`, `reader-NN.md`): every line read on the page;
  2,387 rows, 1,882 changed from the vote; 1 Maccabees' end on 1128, the running heads, page numbers, chapter summaries and the closing
  *VETERIS TESTAMENTI FINIS.* taken out; `\c 7` set; 24 lines the vote lost at the foot of leaf 1139 added (reader 06). The vote's verse
  numbers were wrong through most of the book; every numeral was taken from the margin. `merge.py`: no problems →
  `data/witnesses/read-1738/2Macc1-15.tsv`, `.corrections.tsv`.
- `draft 2Macc 1-15 --from-ocr` → `text/draft/2MA.usfm`; `orig 2Macc 1-15 --read-lines` → **`text/orig/draft/2MA.usfm`** and
  `data/orig/2Macc.pages.tsv`; title `\mt1 MACHABAEORVM LIBER II.` as printed (leaf 1129, seen), `\h Machabaeorum II`.
- Paragraphs: one at each chapter's start and seven indents read on the page (1:19, 3:7, 3:13, 11:16, 12:21, 13:10, 14:39); the hOCR's
  indent at 1:4 is a flush line and is taken away, and the four it missed are added (`data/decisions/2Macc.orig.tsv`; 12:21 and 13:10
  seen by Claude on leaves 1148 and 1149).

## The text as printed

- **557 verses** in 1738's own numbering (decision 90): 36, 33, 40, 50, 27, 31, 41, 36, 29, 38, 38, 46, 26, 46, 40. The chapter
  totals are the Clementine Vulgate's, the divisions differing in places, each in the readers' notes: 1:25, 4:20–25 (one ahead, as 1750),
  4:35, 5:2–3 (the Vulgate's 2 split), 6:22, 6:24, 7:14, 7:22, 8:8, 9:7, 11:37–38, 14:9 (the numeral three lines early, as 1750), 14:24;
  in 15:37–40 one ahead of the WEB, which joins the Vulgate's 36–37.
- **1738 has no verse for the Vulgate's 11:38** (the date): its 12:1 begins with it, *IGitur anno centesimo quadragesimo octauo,
  Xantici vicesimaquinta, …*, then the Vulgate's 12:1; 1750 the same (reader 10). Its chapter 11 still counts 38, by dividing earlier.
- **The margin has no 7:7** (reader 06; the left margin is clean between 6 and 8): 7:6 runs on through *Hoc pacto quum primus
  occubuisset …*, where 1750 prints 7. Kept as printed, like 4 Esdras 8:3–4; numbering it in the edited text is a phase 2 question.
- **15:38 is printed *83***, the digits swapped (reader 13; 1750 has 38): written as verse 38, as the sequence requires.
- **Three footnotes** kept as `%` rows in the read lines: 6:1 *a) Latinus habet Antiochenum.*, 7:24 *b) suspicans ex pronuntiatione
  matris, (nam ipse hebraice nesciebat,) eam sibi maledicere.*, 13:15 *a) Latinus quatuordecim.*; their calls taken out of the text. No
  *G.*/*L.*/*H.* marks, no asterisks.
- **The book ends** *Atque hic finis erit.*; then *VETERIS TESTAMENTI FINIS.*, a tailpiece and the catchword *NOVVM* (not transcribed).
- **Kept as printed** (decision 58): a tall *i* with no dot read as *l* where no dot shows (*ricordlam*, *beneficli*, *patlenter*,
  *venlendum*, *scribls*, *mlrarentur*, *potentlam*, *Domlnum*, *Antiochl*, *omnls*, *agl* and others, each listed; they may be worn
  *i*'s, to be weighed in phase 2), *Sositheo* (12:24; *Dositheus* elsewhere), *adposititios*, *Zacchæo*, *pæanibus*, *eum solum* (7:37,
  1750 the same), *fas, esset*, *TitusManlius*, *IgiturNicanor*, and missing spaces and stops.
- **The scan cuts the page** on several leaves (the gutter on the inner column, the edge on the outer): tens and units of margin numerals
  at 8:10–16, 9:10–21, 11:24–38, 12:9–10, 12:32–42, 14:20–26, 15:18–21 and 15:39–40 are restored from the sequence and **1750**, which
  prints 2 Maccabees line for line with the same margin numbers (`sources/archive/1750/text.txt` ~147900–151200).
- **Points to read in another copy of 1738** (not questions): the restored numerals, the verse starts placed by sense where a numeral
  stands between lines (6:10, 8:3–4, 8:15, 8:26, 9:4, 9:14, 9:19, 9:26–29, 12:17–20, 13:23–24, 14:2, 14:6), 8:16 (perhaps a second
  *15*), and the damaged letters each reader lists (1644 *responsum*, 1268 *eo*), all in `2macc1-15-readers/STATUS.md` and the notes.

## Questions

1. **Approve the printed text** (`text/orig/draft/2MA.usfm` → `text/orig/2MA.usfm`), in 1738's own numbering, with the gap at 7:7 and
   the date verse inside 12:1 as printed? **Recommended.**
2. **Then phase 2** (maps for the Vulgate, the Greek and the WEB; propose; notes; a proofread)? **Recommended.**

**Decision:** Approved, and phase 2 to follow (Nathan, "Approve, phase 2", 2026-12-17; decision 142). `text/orig/2MA.usfm`.
