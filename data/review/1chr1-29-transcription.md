# 1 Chronicles 1–29, phase 1: the transcription

*2026-11-25. Decision 85's phase 1 (PLAN.md §4), begun 2026-11-24 on Nathan's "Start the transcription for the next
book". Gate: the printed text `text/orig/draft/1CH.usfm` approved → `text/orig/1CH.usfm`. The readers' own notes, with
Claude's settlements at their head: `1chr1-29-transcription-readers.md`; their rows, the readers', checker's and
aligners' briefs, the checker's verdicts (`checks.md`), `STATUS.md` and the merge script: `1chr1-29-readers/`.*

**Decision:** approved for now (Nathan, 2026-11-25: "Approve for now"); `text/orig/draft/1CH.usfm` moved to
`text/orig/1CH.usfm`, its title set to *Paralipomenon / Liber Prior* (as *Regum* and *Samuelis*). Phase 2 next.

## For you

1. **Approve the printed text for now?** `text/orig/draft/1CH.usfm`: every word from the lines read on the page, on
   the KJV's numbering, 942 verse ids (the KJV's 942), 12,281 words, the same as the draft's verse for verse (2:31
   *Sesanem.Sesan*, printed with no space after the stop, is spaced in the printed text as 2 Kings' *Illi, iniectis*
   was). 70 paragraphs: each chapter's start and the readers' 41 indents, checked (below). Castellio's seven
   footnotes are not printed in it, as before; there is no *G. L. … H.* mark in this book.
2. **The versification** (108 edits, `data/versification/1Chr1-29.draft.edits.tsv`: 46 split, 61 merge, 1 chapter;
   applied to the draft and the printed text; decision 30's standing rule). Made by three aligners one after another
   (1–9, 10–19, 20–29), each tested on both texts; the checks pass (the same words, the KJV's verse counts). Calls you
   may want to see:
   - **One chapter break moved**: 1738's ch. 13 opens with KJV 12:39–40 (*Illic postquam triduum … ; præterea eorum
     vicini …*); the break now stands at *consilium iniit Dauid* (KJV 13:1), as 1 Kings 2/3. The new ch. 13 begins
     mid-sentence; phase 2's layout settles the edited text's paragraph there.
   - **1738's extra or missing verses**: ch. 5 has 27 (1738's 27 joins 26), ch. 9 has 45 (43 *Zamris Mosam* joins
     42), ch. 21 has 29 (KJV 27 *angeloque iussit* has no numeral: split there, so 1738's 27–29 are KJV 28–30), and
     **ch. 27 is numbered 1–47** on the page: the months' captains (3–14 → KJV 4–15, after a split at 2 *a Phare
     genus*), the tribes two to a verse (16–28 paired), the officers paired (34–47), 1738's 27:47 *Regii exercitus
     dux erat Ioabus.* = KJV 27:34. Reader 09's table and aligner 3's agree.
   - **Equal counts, different divisions**: chs. 6, 10–12, 14–19, 22–24, 29 (e.g. 22:10–18 shifted; 23:18–28 one
     ahead, 1738's 28 holding KJV 27–28; 29:4 at *tria millia*, the printer's *et septem*).
   - **The printer's margins moved to the KJV's starts** where they differ, among them 6:59 (*Asan*, not *Dabir*),
     7:21 (*Zabadus*, not *Zabadi Suthela*), 15:3, 16:38, 17:4, 21:11, 24:31, 27:34, 27:40, 29:4.
   - Left as Castellio divides, one Latin sentence across two KJV verses: 3:4–5 (*Hierosolymæ autem, vbi triginta
     tres annos regnauit, hos filios procreauit*), 10:13–14, 19:7–8, 19:9, 29:26–28; speech introductions ending a
     verse stay there (12:16, 13:1, 15:11, 16:34, 19:11, 21:16, 22:6, as 2 Kgs 2:11).
3. **One proposal against 2 Samuel**, found here: 2 Sam 12:31 *serris*, not *ferris* (`2sam-orig-serris.md`,
   `HUMAN.md`).
4. Nothing else waits on you in phase 1. Phase 2 has the misprints, the footnotes and asterisks, the accents, and the
   draft's *adivvarent* (16:26, 22:17: 1738 prints *adiuuarentur*, *adiuuarent*; the draft's u/v step made *vv*).

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **461–490** (pp. 389–418). The book begins on leaf
  461 under its title (*PARALIPOMENON … LIBER PRIMVS*) and ends on leaf 490 (29:30 *vna cum omnî*), above the rule
  and 2 Chronicles' title. Leaves 470 and 476 had no running head in the OCR; both were looked at and are the right
  pages (catchwords run on). No leaf is missing or photographed twice.
- **Voted** with `pipeline lines 1Chr 1-29 --leaves 461-490`: 2,888 lines, voted with 1750 and Wikisource's
  fragment (12 rows); 1 doubt. The plain command stopped after chapter 1: chapter 2's *CAPVT* was voted as a second
  `\c 1` and taken for the next book (`make_lines` stops at a chapter 1 after the book's rows). Claude ran it once with
  that stop limited to leaf 490; the code is unchanged. A `lines` option for this may be worth adding.
- **Read** on the page by ten readers, three leaves each. All ten were launched together on 2026-11-24 at Nathan's
  request to use the quota before a reset; the limit stopped them before any had written, and they were resumed one
  at a time. One checker then looked at the 38 places the readers flagged; three aligners ran one after another;
  the rest was done here.
- **Result**: `data/witnesses/read-1738/1Chr1-29.tsv`, 2,900 rows: 29 chapter rows, 7 lettered footnotes and 29
  signatures or catchwords as `%` rows. `1Chr1-29.corrections.tsv`: 2,272 changed lines, 29 added, 17 removed
  (running heads, the last lines of chapter summaries, a page number, chapter 6's drop-capital fragments, the rule
  above 2 Chronicles). The vote's verse numbers were wrong almost throughout and were placed again from 1738's
  margins. About ten words or lines the vote had lost were read back from the page (*translati* 9:1, *peruenit*
  11:25, *Theglatphalnasarem* 5:26, *fuit*, *mandatum*, *Isaarianis*, *anno*, *in singulos* in 24–27, a whole line
  at 22:9).

## Checked on the page

The checker looked at every flagged place (`checks.md`); Claude looked again at the letters corrected and at every
paragraph difference. Six corrections, in `merge.py` (`FIXES`, `REPLACE`); the readers' files stay as they read:
- **2:21 at *Postea***, **6:7 at *Meraiothus***, **11:28 at *Ira***: the numeral's line, or the wide space in it.
- **15:3 at *omnes*** (found by aligner 2): the reader's `#3` stood at the head of a line that opens mid-word
  (*elegis-/set:)*), splitting *elegisset*; the numeral's line has its start after the stop, where the KJV's 3
  begins. A scan of the whole book found no other verse mark inside a word.
- **7:6 *ladiael*** and **20:8 *Danide***: printed so (a lowercase *l*; a turned *u*), kept as misprints (decision 58).
- **Footnote c)** placed after column 1's text, where its call stands (24:23), as f) and g).

Kept as read, the page agreeing: 32 places, listed at the head of the readers' notes. What the page cannot settle
(the readers' choice stands): the numbers of 1:1–20 (the margin is lost entirely; placed from 1750 and Wikisource),
12:35–38, 17:24–27, 18:2–4, 29:27–30 (no trace; starts clear); 8:31, 13:15, 6:37 (two possible starts); row 1641
*Iouam,* (comma or full stop); 29:30 *omnî* (an accent printed, circumflex or grave).

## Paragraphs (checked 2026-11-25)

`orig --read-lines` took 71 paragraphs from the hOCR's indents; the readers list 70 (the 29 chapter openings and 41
indents, every column's left edge looked at). Every difference was seen on the page and recorded in
`data/decisions/1Chr.orig.tsv` (¶ and ¶-); the printed text rebuilt: 70 paragraphs, the words unchanged.
- **Three false**: 6:4 *Eleazarus* and 6:9 *Azarias Ioannem* (flush beside their margins, leaf 466); 29:1 *Solomonem
  filium meum v-* (the third line set in beside the drop capital *D*).
- **Two the hOCR missed**: 12:26 *Ex Leuitis* (leaf 474; the tribes' list, one paragraph each from 12:23) and 28:12
  *Tum exemplar* (leaf 488).
- Tests pass.

## Footnotes and asterisks (inputs for phase 2's notes)

- **7 lettered footnotes**, each a `%` row with its printed text, its letter taken out of the text row: *a)* 15:21
  *octauæ* (*hoc non intelligo.*), *b)* 20:6 *senos* (*scilicet in singulis manibus et pedibus.*), *c)* 24:23 (*hic
  veterem versionem secutus sum.*), *d)* 25:1 *numerus* (*videlicet 288, vt postea dicitur.*), *e)* 25:3 *qui,* (*deest
  vnus.*), *f)* 26:23 (*imperfecta est oratio.*), *g)* 26:29 *operi* (*profano.*). Unlike 2 Kings' glosses, *a)*,
  *c)*, *e)* and *f)* are Castellio's remarks on the text itself (a word he could not construe, the older version
  followed, a name missing, a broken sentence): candidates for the notes.
- **No *G. L. … H.* mark.**
- **Asterisks with no footnote**, taken out and listed in the readers' notes: nine, at rows 133 (2:18), 150, 212,
  237 (after *Bethsaba*, 3:5), 271 (reader 01), 1101 (after *Eleazarus*, 11:12), 2312 (after *familiæ.*, 24:6), 2366
  (before *nablis*, 25:1) and before *cuius* (26:22).
  Phase 2 checks them against Castellio's annotations.

## Wording (the printed text keeps 1738; the edition's choice is phase 2's)

- **Against 1750**: 21:29 *eo in conspectum* (1750 *in Dei conspectum*); 29:25 *ante eum fuerat* (1750 *ante
  fuerat*); names in ch. 24 (*Achimelechus*/*Abimelechus*, *Semeias*/*Semaias*, *ex Amrami*/*et Amrami*,
  *Iehedeias*/*Iehedias*) and 26–27 (*Achias*, *transiordaninorum*, *Saphatus*). 1738 clear on the page in each.
- **The page lacks what the Hebrew has**, and 1750 too: 11:40 *Gareb* (only *Ira Iethræus*), 18:4 *millia* after
  *septem equitum*. Castellio's or his printer's; for phase 2.
- **Misprints kept** (by the readers' rows): *Seliumum* (182, 2:40), *ladiael* (695), *Cim* for *Cis* (843, 988; 1750
  too), *Banaam* (997; the vote and 1750 *Baanam*), *Chanaæam* (1607), *damascenis* and *adarezeriani* in lower case
  (1806, 1925), *venit,* with a comma for a stop (1920), *Danide* (1979), and others in the readers' notes. The omission checks against the BSB found no clause lost in the reading.
