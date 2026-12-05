# Jeremiah 1–52, phase 1: the transcription

*2026-12-05. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Another workstation is working on Isaiah. Start
the next book." (2026-12-04, after "No, pull first. Song of Songs is already complete.") and carried through on his
"Set a timer so you continue after the quota resets. Continue all the way through the end of the book, applying your
recommendations at each step. Then commit and push your work." (2026-12-04). Gate: the printed text
`text/orig/draft/JER.usfm` approved → `text/orig/JER.usfm`. The readers' and versifiers' own notes, with Claude's
settlements at their head: `jer1-52-transcription-readers.md`; their rows, the briefs (`BRIEF.md`, `VERSIFY.md`),
`STATUS.md`, `CHECKS.md` and the merge script: `jer1-52-readers/`.*

## For you

1. **Approve the printed text for now?** `text/orig/draft/JER.usfm` (built with `orig Jer 1-52 --read-lines`): every
   word comes from the lines read on the page, on the KJV's numbering. Every chapter has the KJV's verse count (1,364
   verses, two of them ranges: 39:1-2 and 41:13-14), and the words match the draft verse for verse (`versify` checks:
   same words, KJV verse counts). `data/orig/Jer.pages.tsv` gives each verse's leaf. The 156 footnotes are not printed
   (kept as `%` rows of the read lines for phase 2). There are no *G.*, *L.* or *H.* marks in Jeremiah; the asterisks
   without a note were taken out (each listed in the readers' notes). Recommended, with points 2–5.
2. **The versification** (173 edits, `data/versification/Jer1-52.draft.edits.tsv`, all applied to the draft and the
   printed text; decision 30's standing rule): 85 splits, 86 merges, two ranges, in four blocks (below). No chapter
   break moves. Two places are numbered as ranges because Castellio's sentence cannot be divided at the KJV's
   boundary: **39:1-2** (*Qua quidem capta, (irruptum est autem … anno Sedeciæ vndecimo, … quum quidem … anno nono …
   obsedisset,)*: the breach before the siege, the reverse of the KJV's order, as Esther 1:10) and **41:13-14** (one
   clause). 1738's boundary was **kept against the KJV** at 21:11–12, 25:3–4, 32:9, 34:5, 34:16, 36:12, 38:7–8 and
   39:13–14, each where a split would cut a clause from its verb or Castellio's order differs. Recommended: accept.
3. **The title**: leaf 874 prints, under the ornamental head, ***IEREMIAS.*** in large capitals (seen,
   `sources/archive/crops/1738-page-0874.jpg`). Recommended: `\mt1 IEREMIAS.` in the printed text, as the other
   books' titles (`orig-titles.md`); the draft keeps `\mt1 Jeremias` for phase 2.
4. **The paragraphs** (below): rows in `data/decisions/Jer.orig.tsv` (15), already built into the printed draft (70
   `\p`). Recommended: accept.
5. Nothing else waits on you in phase 1. Phase 2 has the footnotes, the misprints and the wording against 1750
   (below). The places the readers flagged that Claude did not check on the page are listed under "Not checked".

**Decision** (Claude, 2026-12-05, on Nathan's 2026-12-04 "Continue all the way through the end of the book, applying
your recommendations at each step"): 1–4 accepted as recommended; the printed text approved for now and moved to
`text/orig/JER.usfm` with `\mt1 IEREMIAS.`.

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **874–932**. Leaf 874 opens with the ornamental
  head, *IEREMIAS.*, *CAPVT I.* and its italic summary; every chapter has a summary. None of these is text (decision
  67). 1:1 *Verba Ieremiæ Helciæ filii … mense quinto.* (the KJV's 1:1–3) is set apart in roman, its last lines
  centred, then the drop capital of *IOVA mecum* (1738's 1:2, the KJV's 1:4). The book ends on leaf 932 in col. 1's
  upper half with 52:34 *… quamdiu vixit.*; below an ornament *IEREMIAE / LAMENTATIONES.* begins. Wikisource has three
  chapters only, so 1750 (set line for line like 1738 over long stretches) was the other witness throughout.
- **Voted** with `python -m pipeline lines Jer 1-52 --leaves 874-932`: 5,585 lines; 21,069 words the OCR's, 879
  from 1750, 19 from Wikisource, 2,895 unknown; 29 doubts. The vote found no `\c 11`, `\c 12`, `\c 27`, `\c 38` or
  `\c 44`: `\c 11` and `\c 27` were added where the page's *CAPVT* stands (readers 04 and 10), and four chapters were
  there under the wrong number: *CAPVT XII.* read as 39 (reader 05), *XXXVIII.* as 36 (reader 14), *XLIIII.* as 42
  (reader 16), *LII.* as 1 (reader 20). The first vote stopped at 51:64, taking *CAPVT LII.* (read as chapter 1) for
  a new book; `ocrdraft.book_rows` (new, with tests) now ends a book at a chapter 1 only after its last chapter.
- **Read** on the page by twenty readers, two or three at a time as the quota allowed (01–19 three leaves each, 20
  two), each line against the whole page images and zooms of every doubtful letter and stop. **Result**:
  `data/witnesses/read-1738/Jer1-52.tsv`, 5,662 rows, `\c 1`–`\c 52` in order: 156 footnotes, 60 catchword and
  signature rows. `Jer1-52.corrections.tsv` records 4,497 changed lines, 173 added and 96 removed (running heads,
  summary lines, Lamentations' opening on 932 (rows 5563–5586), repeated OCR lines, and the stray *te* of row 1252).
- **Columns the vote had joined**, split back: 875 (five col.-1 lines in 86–90), 879, 891 (three in 1629–1631), 897,
  898 (three col.-0 lines in 2345–2347), 903, 906 (seven col.-0 lines), 909 (eleven col.-1 lines in 3340–3357), 913,
  929–930 (eight lines), 927. Words the vote lost, restored from the page: e.g. 10:14 *inanima sint*, 12:9 *ad*,
  12:11 *apud*, 35:14 *Obe-/ditur* (vote *Obediuit*), 48:6 *obducta*, 49:18 *commorabitur*, 49:24 *Damascus*,
  52:5 *in eamque* (vote *meamque*).
- **Long s read as f**, corrected on the page by the crossbar: e.g. 14:… *sit pernicies*, 17:… *salsa*, *solium*,
  31:27–28 *conseram*, *con-/serendis* (Claude, below), 39:3 *Sareser*, 42:10 *conseram*.

## Checked by Claude on the page

`jer1-52-readers/CHECKS.md` gives each with its zoom. Three readings corrected in `merge.py`'s FIXES:

- **31:27 *conseram*, 31:28 *con-/serendis*** (906 col. 1): reader 11 read f; the nub is on the left of the stem only,
  as the long s of *exstruendis* two lines above, while *profi-* shows the f's bar both sides; the sense (KJV *sow*,
  *plant*) agrees.
- **50:31 *o superbe*** (928 col. 0): reader 19's *superbc*; the worn letter's eye is closed.

Confirmed as the readers read them: 3:10–13's margin (four numerals at *Habet*, *I*, *Redi*, *quippe*); 3:16
*fedificaueritis* (an f); 10:14 *quorum* and 16:5 *Ioua.:* (no accent: show-through); 19:7 *manum radam* (no t); 22:1
*ita di-* (a hairline, not a comma); 25:38 *redacta.* (a full stop); 34:1 *popul s,* (the i did not print); 42:17
*maiorum* (an i under a stain, not an l).

## The versification

Four versifiers, one block each (`versify-01.md` … `versify-04.md`), every verse of every chapter compared with the
KJV, each block checked with `versify Jer --draft --to` a scratch copy. Then `versify Jer --draft --apply`: 173 edits,
171 boundaries moved, 76 verses renumbered, checks passed (same words, KJV verse counts).

- **1–13** (44 rows): 1738's 1:1 (the heading) split into the KJV's 1:1–3, its 1:2 into 4–5; 11:22 holds KJV 22–23;
  13:8–12 one behind. Shifts no reader listed: 5:23–24, 9:4–5. 13:10 starts at *efficiamque* (the *vt* clause kept
  with its verb).
- **14–26** (35 rows): 15:15–21 (1738's 16 = KJV 15b); 17:14–27; 19:2–11; 22:1–2, 22:16; 23:3; 25:4–5, 25:26; 26:5,
  26:10–11. Speech introductions moved with their speech (17:20, 19:3, 19:11, 22:2, 25:5; 16:1 keeps *his verbis:*).
  Kept: 21:11–12 (the vocative *dauidica familia* with *audite*), 25:3–4 (Castellio's order).
- **27–39** (33 rows + Claude's two at 39:1–2): 28:11–17 (1738's 18 verses to 17); 29:13–23; 32:16–19; 35:13; 36:15,
  27, 29; 37:8, 16; 38:13; 39:6. Kept: 32:9, 34:5, 34:16, 36:12, 38:7–8, 39:13–14. The KJV's 38:28b is 1738's 39:1
  *Qua quidem capta*, opening the sentence of 39:1–3 (no chapter edit).
- **40–52** (59 rows): 40:2–3, 14–15; 41:4–5, 13-14 (range), 17–18; 42:9, 15, 21; 43:7–13; 44:8–23; 45:5; 47:3–7;
  48:4–5, 32–47 (1738's 48 verses to 47); 49:7, 23, 28–39 (1738's 40 to 39; the headings *De Idumæis.*, *De Damasco.*,
  *De Cedare …* open the KJV's 7, 23, 28); 51:62.

## Paragraphs

1738 sets Jeremiah as running prose in two columns. The readers found two indented lines inside a chapter: **34:8**
*Sermo ad Ieremiam habitus* (910/1, reader 13) and **52:12** *Mensis autem quinti* (931/1, reader 20); and they list
the headings set apart (a line to itself, or a last line centred) and the drop capitals. The printed draft's nine `\p`
inside chapters came from the hOCR's indents; Claude looked at the three not on the readers' lists on the page:

| Verse (KJV) | Line | On the page | Row |
|---|---|---|---|
| 1:4 *IOVA* | 874/0 | drop capital after the heading 1:1–3 | kept |
| 1:7 *Et Ioua* | 874/0/30 | flush, the margin's 4 set close (seen) | `¶-` |
| 1:9 *en mea dicta* | 874/0/38 | flush, the margin's 7 set close (seen) | `¶-` |
| 34:8 *Sermo* | 910/1 | indented (reader 13) | kept |
| 35:19 *non deerit* | 912/0/41 | after a short line, not indented (reader 13) | `¶-` |
| 48:1 *SIc dicit* | 923/0 | drop capital after *De Moabitis.* | kept |
| 49:1 *SIc dicit soua* | 925/0 | drop capital after *De Ammonitis.* | kept |
| 49:28 *De Cedare* | 926 | heading, its last line centred (reader 18) | kept |
| 52:12 *Mensis* | 931/1 | indented (reader 20) | kept |

**Added** (`¶`), for one rule with Isaiah and Ecclesiastes 1:2 (Nathan approved, 2026-12-03 and 2026-12-04): a
paragraph at each drop capital that follows a chapter's heading line — **7:2 *STato***, **11:2 *AVdite***, **14:2
*LVget***, **18:2 *AGe***, **30:2 *SIc***, **46:2 *IN Aegyptios***, **47:2 *SIc***, **50:2 *PVblicate*** — and at
each heading set off inside a chapter, as Isaiah 21:11: **46:13 *Sermo, quem habuit***, **49:7 *De Idumæis.***,
**49:23 *De Damasco.***, **49:34 *Habitus Iouæ sermo*** (Elam). The printed text has 70 `\p`. The headings stay in
their verses; how the edition sets them is phase 2's.

## Footnotes, asterisks and calls

156 lettered footnotes (`% a) …` rows after each leaf's col. 1), the letters running a–z and starting again, each
call taken out of the text and named in the readers' notes. A few notes' letters are lost in the gutter and were taken
from the calls and the sequence (e.g. 881 *m)*, 889 *k)*, 891 *a)*, 903 *e)*, 905 *g)*, 925 *l)*); 890 and 891 each
have a note *a)*. Some notes end on a comma where a full stop is expected (906 *l) … epulentur,*, 929 *e)* and *f)*,
927 *q)*, *t)*, *u)*), kept as printed. Note 881 *f) Vide Mich. 3.* (restored, reader 02). Asterisks with no note
were taken out (each listed with its word in the readers' notes: e.g. 10:11 *Quì* with an upright bar, 11:15
*Quid*, *facessant*, 15:13, 16:7, 17:16, 18:7, 18:14, 18:18, 22:6, 27:… *bellum*, 33:6 *pacis*, 36:… *eique*,
46:… *quam*, 51:1, 52:15).

## Misprints and odd forms kept as printed (for the draft's fixes in phase 2)

*Ego vere* (2:35), *irreuocabilis* (2:24), *fedificaueritis* (3:16), *me auocareris* (3:19), *viatorium* (9:2),
*vt-* (row 962), *caussam* without its stop (11:20), *a dorandique* (13:10), *somuiculo-* (turned n, 14:…), *suas
filios suos* (17:2), *dìcit* (18:…), *Hierosolimytanorum* (19:…), *in manum radam* (19:7, for *tradam*), *cedrorum
tuorum* (22:7), *Ierameeli* (36:26), *Abdemelchus*/*Abdemelecho* (38:7–11), *abstinerunt* (38:27), *ad-/loutus*
(40:15), *eum illo* (41:3), *Ita Ioua dicto* (43:4), *maiorum* (42:17), *infa-/mnes* (44:8), *Moobitam* (48:…),
*Cariathai-/nam* (48:1), *SIc dicit soua* (49:1, a long s for the I), *quorum snp-/plicii* (50:…), *Ita-/quo* (51:36),
*Lebnensi* (52:1), *incunde* (31:…), *tibe* (31:…), *Sophaniam* (29:25), *Israel:aliquando* (31:…), notes
*Nabuchodanosoris* (923 a), *cum* for *eum* (928 y).

## Words read from 1750, not from the page

Where the gutter or the scan's edge hides letters, the readers supplied them from 1750 (line for line there) and the
sense, each listed in their notes: 888 col. 1's line ends (14:…; the commas at *reuertuntur,* and *ruri,*), 890 col.
1's right edge (*efficiam,*, *decreuerit,*), 901 and 903 col. 0's first letters (*ita*, *a Ioua*), 902 col. 1's line
ends (27:20–21 *Iudæos et*, *regia et*), 908 col. 1 (*gratia,)*, *ætate:*), 913 col. 0 (*eum foculo*, *sua
vestimenta*, *re-/giique*), 917 col. 0, 926 col. 1 (*hostibus,*, *inueham,*, *Ioua.*, *modum:*, *Bel:*, *viam,*), 928
col. 1 (51:1–9: *eam mali*, *circumsidentes,*, *deleamini:*, *præmium,*, *fracta est:*).

## Not checked by Claude on the page

The verse numbers the readers placed by sense or from 1750 where the margin is lost (every block's list in
`versify-0N.md`): the edits put every boundary at the KJV's start, so they do not affect the text. Stops the readers
read and flagged (e.g. 3828 *carcerem.*, 3952 *cremabit.*, 3789 *dæi.qui*, 3813 *Beniamitidem.vt*, the colons at
3868, 3889, 3906, 3913, 5438 *decias.*, 5517 *summa,*, 4969 *moliatur, Agite*), the slanting i-dots (*cæli*,
*Ioacimi*, *meri-*, *videbitur*, *mihi*), and the faint marks after *hominum* (4173) and under *Dauidi* (2184): each as
the reader read it.

## For phase 2 (found in phase 1, not decided here)

- **Wording against 1750**: 29:3 *Babylonem ad Babyloniæ regem* (1750 without *Babylonem*); 46:23 lacks 1750's
  *inquit Ioua*; 40:10 *ad nos* (1750 *vos*; the Hebrew has *us*); 47:7 *quum* (1750 *dum*); 25:13 *aduersus* (1750
  *aduersum*); 48:22 *Bethdiblathima* (1750 *-aima*); 17:2 *suas filios suos* (1750 *suos filios suas*).
- **Against the Hebrew**: 52:15 lacks *certain of the poor of the people* (1750 the same; 2 Kings 25:11 also lacks
  it); 50:21 has no *inquit Ioua* for the KJV's *saith the LORD*; 52:31 *die vicesimoquarto* (with the Septuagint,
  against the Hebrew and the Vulgate's 25th).
- **Castellio's dates in 39:1–2** (the breach before the siege), now one verse.
- The headings Castellio prints as verses (1:1, 7:1, 11:1, 14:1, 18:1, 30:1, 46:1, 46:13, 47:1, 48:1 *De Moabitis.*,
  49:1, 49:7, 49:23, 49:28, 49:34, 50:1): how the edition sets them.
- The footnotes (156), for the notes pass.
