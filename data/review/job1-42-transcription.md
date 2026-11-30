# Job 1–42, phase 1: the transcription

*2026-11-29. Decision 85's phase 1 (PLAN.md §4), begun 2026-11-27 after Esther's reading on Nathan's "Keep working
until the weekly quota has been exhausted", continued on the Windows workstation 2026-11-28/29 ("Can you continue
reading Job?"). Gate: the printed text `text/orig/draft/JOB.usfm` approved → `text/orig/JOB.usfm`. The readers' own
notes, with Claude's settlements at their head: `job1-42-transcription-readers.md`; their rows, the readers' and
aligners' briefs and reports, `STATUS.md` and the merge script: `job1-42-readers/`.*

**Decision:** approved for now (Nathan, 2026-11-29: "Yes, approve", after the summary above, with its recommendations: the speech introductions kept as split (point 3), the title as recommended (point 4)); `text/orig/draft/JOB.usfm` moved to `text/orig/JOB.usfm`, its title set to `\h Iobus`, `\mt1 IOBVS.` as the page prints it.

## For you

1. **Approve the printed text for now?** `text/orig/draft/JOB.usfm`: every word from the lines read on the page, on
   the KJV's numbering, every chapter the KJV's verse count (1,070 verses; 3:1–2 one range, point 3), the same words
   as the draft verse for verse (11,403 words each); 43 paragraphs (each chapter's start and 1738's one indent, 42:7
   *Postquam*). The footnotes are not printed (231, kept as `%` rows of the read lines for phase 2). 1738 has no
   *G.*, *L.* or *H.* marks in Job.
2. **The versification** (86 edits, `data/versification/Job1-42.draft.edits.tsv`: 44 split, 38 merge, 1 range, 1
   chapter, 2 opens; applied to the draft and the printed text; decision 30's standing rule). Made by four aligners
   one after another (`job1-42-readers/align-1.md` … `align-4.md`), each tested on both texts and read verse by verse
   against the KJV; the checks pass. Calls you may want to see:
   - **Three chapter breaks moved** (38–41): 1738's chapter 39 begins at the KJV's 38:39 (*NVm tu leænæ*), its 39:34
     is the KJV's 40:1 and its 40:20 the KJV's 41:1 (*An tu balænam*); 1738's chapter 41 (*NEmo tam ferox*) is the
     KJV's 41:10. The printed text opens the KJV's chapters 39, 40 and 41 with a paragraph, and has none at 38:39,
     41:10 or the other places where 1738's chapters began.
   - **1738 divides otherwise** in chapters 3, 4, 6, 7, 9, 11, 16, 20, 22, 26, 30, 33, 34, 36 and 37 (the readers'
     tables): each verse split where the KJV verse's words begin, or merged where the KJV has no break.
   - **Splits inside one of Castellio's sentences** in 36–37 (36:22–23, 36:29–30, 36:32–33, 37:6–7, 37:21–22): the
     KJV verse's words stand clear in each (`align-4.md`).
   - **Left as Castellio divides** where one clause holds the end of one KJV verse and the start of the next: 9:15–16,
     17:11–12, 20:2–3, 21:19–20, 30:11–12, 32:21–22 (the reasons in `align-1.md` to `align-3.md`).
3. **Speech introductions.** **3:1 as a range `1-2`**: KJV 3:2 (*And Job spake, and said*) is *hujusmodi verbis
   loquens* inside Castellio's one sentence, so no split could keep it whole. **12:1, 16:1, 23:1, 26:1, 40:1, 40:3**:
   Castellio names the speaker and sets *inquit* inside the speech (*Ad hæc Iobus: …, inquit, …*); the aligners split
   where the speech begins, so verse 1 holds the speaker's name alone and *inquit* falls in verse 2. Recommended: keep
   these (each verse says what its KJV verse says). **Or** number each as a range `1-2`, as at 3:1.
4. **The title**: the page prints ***IOBVS.*** (leaf 618, under the ornament). Recommended, as the other books: the
   draft `\h Jobus`, `\toc1 Jobus`, `\toc2 Jobus`, `\mt1 Jobus` (as built; the macrons in phase 2); the printed text
   `\mt1 IOBVS.` as the page prints it (2026-11-28, `orig-titles.md`). **Accept?**
5. Nothing else waits on you in phase 1. Phase 2 has the misprints, the 231 footnotes, eighteen asterisks and the
   wording against 1750 (below).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **618–646** (pp. 546–574). The book begins on leaf
  618 col. 0 under the ornament, *IOBVS.*, *CAPVT I.* and its summary (drop capital *VIR*), below the end of Esther;
  it ends on leaf 646 col. 1 with 42:17 *… mortuus / est.*, then the catchword *PSAL.* and an ornament, with no
  *FINIS*. Leaf 647 is the Psalms (its rows removed). Wikisource has Job (a 1738 transcript) and 1750 has it; `TXT/1`
  has not.
- **Voted** with `python -m pipeline lines Job 1-42 --leaves 618-647`: 2,572 lines; 1,256 words the OCR's alone, 500
  from 1750, 218 from Wikisource; 246 doubts, each read on the page by its reader. The vote found no `\c 14` and no
  `\c 31` and mislabelled two chapter rows; the readers set all 42 where the page's *CAPVT* stands.
- **Read** on the page by ten readers (three leaves each), one or two at a time with the quota checked before each
  (2026-11-27 to 2026-11-29), each saving after every column; then four aligners, one at a time.
- **Result**: `data/witnesses/read-1738/Job1-42.tsv`, 2,710 rows: 42 chapter rows, 231 lettered footnotes and the
  signatures and catchwords as `%` rows. `Job1-42.corrections.tsv`: 2,079 changed lines, 257 added, 119 removed.
  **Lines the OCR lost or misplaced, restored from the page**: 23:1–2's two lines (633), eight lines the OCR put in
  the other column's rows (636, 638), 35:1's line and a 35:10–11 line (640), 37:1's line and the lower half of leaf
  642 read across both columns (21 halves), the lower half of 646 col. 0 (25 lines, 41:34–42:10, among them 42:10
  *omnia,quæ habuerat,conduplicauit*). The vote's verse numbers were placed again from 1738's margins throughout.
- **Margins lost in the gutter or misprinted**: 2:2 and 1:19–21 (fragments), 9:33 printed *25*, 23:2–3 printed with
  no numerals (placed by 1750 and Wikisource), 34:25–39 (units digits only), 40:19–20: placed by the sequence, the
  sense and 1750's and Wikisource's margins.

## Checked by Claude on the page

Every place the readers asked about that bears on a word or a stop, cut out of the page images at 3× and 6–7×
(`job1-42-transcription-readers.md`, its head). **Four corrections** (`merge.py` `FIXES`): 14:2's verse start moved
from the middle of *mise-riæ* to *qui ceu*; 3:19 *nis*, no stop printed; 13:3 *argumentarî*, an arch over the last
*i* unlike the line's dots (written as the circumflex it looks like; perhaps a damaged dot); 27:17 *innocens:*, a
colon. The rest kept as the readers read them, among them the misprints *quanstum* (4:14), *infectamini* (19:22, a
clear *f*), *ilios* (32:5), *tecnm* (41:4).

## Paragraphs (checked 2026-11-29)

1738 sets Job as running prose in two columns; every reader checked each column's left edge, and reader 10 found the
one indent, **42:7 *Postquam huiusmodi verbis*** (seen: indented after the short line *pœnitet.*). `orig
--read-lines` took three paragraphs from the hOCR that are not 1738's: 22:2 and 36:2 (the third lines beside 22:1's
and 36:1's drop capitals, seen) and 38:39 (where 1738's chapter 39 began). Set in `data/decisions/Job.orig.tsv`:
42:7 added, the three taken out. Phase 2 lays out the poetry from the BSB (`\q`), as 1738 gives no lines to follow.

## For phase 2 (found in phase 1, not decided here)

- **Footnotes**: 231, lettered a–z in runs on each page, kept as `%` rows after their columns (the readers name the
  word each hangs on). Among the battered or odd ones: *qum* (o, 621: for *quam*), *laeriment* (b, 629: for
  *lacriment*?), *formidolosissima* (l, 629), *minites* (x, 628), *nequidquam* (y, 631), *inontem* (h, 635), *multet*
  (i, 641: for *mulctet*?), *regere* (c, 646). Two calls (r, s on 637) are lost in the fold.
- **Asterisks without a footnote** (taken out, for the notes; 1738's verse numbers, as the readers give them): 3:8 *eam*, 5:1 *quis*, 6:2 *impatientia*, 6:25
  *caussa*, 14:18 *et rupes*, 17:3 *Depone*, 21:4 *An*, 21:16 *Si non habent*, 24:1 *Cur*, 24:18 *Celeres*, 28:1 *Est*,
  28:11 *Ex lacrima*, 29:4 *qualis*, 31:35 *mea quidem*, 33:12 *Nam*, before *ramosis* and *adeoque* (40–41), 42:13.

- **Misprints kept in the printed text** (for the draft's fixes): 4:14 *quanstum*, 19:22 *infectamini*, 21:14
  *vobis* (1750 *nobis*; KJV "we"), 32:5 *ilios*, 36:12 *annis* (1750 *armis*), 36:15 *cis* (1750 *eis*), 37:7
  *intelligaet*, 41:4 *tecnm*, 42:14 *Iemiam* (1750 *Ieminam*); accents printed: 1:7 *Iouà*, 13:3 *argumentarî*,
  36:6 *tàm*; 8:2 *vehementis* (1750 *vehementius*).
- **Wording against 1750** (1738 kept throughout): 3:3 *sit ille dies* (1750 without *dies*), 4:7 *sint* (*sunt*),
  6:19 *venirent* (*venerint*), 7:18 *sim* (*sum*), 20:10 no *suas* (1750 *manibus suas vires*), 24:15 *oculus*
  (*oculis*), 26:11 *labefiant* (*labefiunt*), 27:16 *Si tantum argenti* (*Si argenti*), 29:8 *abdebant* (*addebant*;
  the note fits 1738), 36:17 *Sed si* (*Si*).
- **Omissions against the Hebrew**: none found by the readers' verse-by-verse checks against the BSB and KJV; 20:10's
  missing *suas* leaves the sense whole.
