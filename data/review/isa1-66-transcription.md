# Isaiah 1–66, phase 1: the transcription

*2026-12-04. Decision 85's phase 1 (PLAN.md §4), begun on Nathan's "Start transcribing the next book. Pace yourself,
so we don't run out of our quota before it resets." and continued on "Continue now", "Yes, merge now" and "Start it
now". Gate: the printed text `text/orig/draft/ISA.usfm` approved → `text/orig/ISA.usfm`. The readers' and versifiers'
own notes, with Claude's settlements at their head: `isa1-66-transcription-readers.md`; their rows, the briefs
(`BRIEF.md`, `VERSIFY.md`), `STATUS.md` and the merge script: `isa1-66-readers/`.*

## For you

1. **Approve the printed text for now?** `text/orig/draft/ISA.usfm` (built with `orig Isa 1-66 --read-lines`): every
   word comes from the lines read on the page, on the KJV's numbering. Every chapter has the KJV's verse count (1,292
   verses), and the words match the draft verse for verse (`versify` checks: same words, KJV verse counts).
   `data/orig/Isa.pages.tsv` gives each verse's leaf. The 183 footnotes are not printed (kept as `%` rows of the read
   lines for phase 2). There are no *G.*, *L.* or *H.* marks in Isaiah; 36 asterisks without a note were taken out
   (below). Recommended, with points 2–6.
2. **The versification** (256 edits, `data/versification/Isa1-66.draft.edits.tsv`, all applied to the draft and the
   printed text; decision 30's standing rule): 131 splits, 123 merges, one `chapter`, one `opens`, in four blocks
   (below). Claude made them, reading every verse of both texts against the KJV. The two chapter breaks that move:
   1738's 3:1 *Desinite hominem* is the KJV's **2:22**, and its 3:24–25 *adeo vt septem feminæ … nos sumtu nostro
   viuemus* the KJV's **4:1**. 61 KJV boundaries fall inside one of Castellio's sentences and are placed at the word
   that opens the KJV's clause; 1738's boundary was **kept against the KJV** at 7:9–11, 17:9–10, 32:11–12, 37:18–19,
   47:12–13, 57:12–13 and 62:6–7, each where a split would cut a clause from its verb (below). **Accept?**
3. **The title**: leaf 819 prints, under an ornament, ***VATES.*** in large spaced capitals, a rule, then
   ***ESAIAS.*** in smaller capitals (seen, `sources/archive/crops/1738-page-0819.jpg`). *ESAIAS.* is the book's
   title; *VATES.* ("The Prophets") is a part title over the prophetic books, set above the rule. Genesis' first
   leaf (61) has only its ornament above *GENESIS* (seen), and no title in `orig-titles.md` has one. Recommended: the
   printed text gets `\mt2 VATES.` and `\mt1 ESAIAS.`, in that order, so the book's own name stays the main title
   (`orig-titles.md` sets the larger line as `\mt1`, but there every line belongs to one title); the draft keeps `\h`,
   `\toc1`/`\toc2`, `\mt1 Esaias` (phase 2 decides the edition's title, and phase 3 whether the site groups the
   prophets under *Vātēs*). The other choices: `\mt1 VATES.` / `\mt2 ESAIAS.` by the size rule as written; or
   leave *VATES.* out of `ISA.usfm` and record it only. **Which?**
4. **51:17 *Expergi cere*** (862 col. 0 l. 46): a clear letter-wide blank where the ſ did not print, with
   *expergiscere* whole beside it (reader 16; Claude on the page). The printed text has *Expergi cere* as the page
   shows it, as Ecclesiastes' *angui.*, and phase 2 has *Expergiscere*. Recommended: keep. If you would rather print
   *Expergiscere* as a letter the type lost, say so.
5. **Two footnotes this scan cannot give whole**: **828's *l)***, whose foot line the scan's bottom edge cuts in half
   (written as a placeholder: `% l) [the foot line is cut in half by the scan: this note's words not legible]`;
   *m)* and *n)* beside it read from the letters' tops, reader 05), and **858's *d)***, cut in the gutter (`% d)
   copiam […] edit, […]`, its call perhaps at *tantam vim*, 47:9, reader 15). They are not in the printed text
   (footnotes are not printed), so the text can be approved without them. They need another copy of 1738: the only
   one in hand is archive.org's `bibliasacraexseb01cast`. Do you know of another scan? Recommended: approve now, the
   two notes left open for phase 2.
6. **The paragraphs** (below). The draft has 78 `\p`: one per chapter and twelve from the hOCR's indents. Claude
   looked at all twelve on the page: six are the second or third line beside a chapter's drop capital, not
   paragraphs, and one indent the readers saw (37:21 *Tum Esaias*) and two set-off headings with a drop capital
   (14:28–29, 38:9–10) are missing. Recommended: rows in `data/decisions/Isa.orig.tsv` (not yet written) taking away
   the six and adding the missing ones, and a paragraph at each drop capital that follows a heading line, as
   Ecclesiastes 1:2 (Nathan approved, 2026-12-03). **Accept?**
7. Nothing else waits on you in phase 1. Phase 2 has the footnotes, the three that cite the first edition, the
   misprints and the wording against 1750 (below). The places the readers flagged that Claude did not check on the
   page are listed under "Not checked".

## How the lines were read

- **Leaves**: 1738 (archive.org `bibliasacraexseb01cast`) leaves **819–873**. Leaf 819 opens with the ornament,
  *VATES.*, *ESAIAS.*, *CAPVT I.* and its italic summary; every chapter has a summary. None of these is text
  (decision 67). 1:1 *Oraculum Esaiæ, Amosi filii, …* is text, set apart with its last lines centred, then the drop
  capital of *AVDITE* (1:2). The book ends on leaf 873 col. 1 with 66:24 *… spectaculum.*, an ornament and the
  catchword *IERE-*. Wikisource has chapters 1–5 only, so 1750 (set line for line like 1738 over long stretches) was
  the other witness throughout.
- **Leaves 830 and 831 are archive.org's re-photographed leaves** (`archive.SKIPPED`; no page images): their OCR is a
  second, scrambled reading of 832 and 833, with false `\c 15`–`\c 17`. Reader 06 removed all 188 rows; 829's
  catchword *genti-* runs into 832's *gentibus*, and reader 07 found 831's *scilicet mendicis.* is 833's note *t)*,
  so 830–831 hold nothing 832–833 lack.
- **Voted** with `python -m pipeline lines Isa 1-66 --leaves 819-873`: 5,079 lines; 19,032 words the OCR's, 753
  from 1750, 22 from Wikisource, 2,552 unknown; 28 doubts (all on leaves 819–822, chapters 1–5: at each the page has
  the other witnesses' word, e.g. *meus*, *natos*, *totum*, *nisi*, *candidiora*, *sic*, *nec*, *deturbabitur*,
  *suum*, *multitia*, *omnes*, *quam*, *vineæ*, *sim*). The vote found no `\c 34` and no `\c 37`: both were there,
  each mislabelled `\c 30` (readers 11 and 12).
- **Read** on the page by twenty readers, one at a time (01–20; 03 and 04 one leaf each, 20 two, the rest three),
  each line against the whole page images and zooms of every doubtful letter and stop. **Result**:
  `data/witnesses/read-1738/Isa1-66.tsv`, 5,026 rows, `\c 1`–`\c 66` in order: 183 footnotes, 56 catchword and
  signature rows (*Bbb* to *Ddd 5*). `Isa1-66.corrections.tsv` records 3,910 changed lines, 180 added and 233
  removed (188 of them leaves 830–831; the rest running heads, summary lines, rules, OCR noise and one show-through
  *Vdp,* on 872).
- **Columns the vote had joined**, split back (`merge.py`'s `MOVED`): 820 (six col.-1 lines of 2:3 in col. 0's
  rows), 823 (col. 1's first eight lines among col. 0's), 848 (two col.-1 lines in 2740–2741), **864** (col. 0's 23
  lines run onto col. 1's, reader 17) and 871 (col. 1's first four lines, the end of ch. 64, run onto col. 0's,
  reader 19). Words the vote lost, restored from the page: e.g. 2:12 *deturbabitur*, 5:11 *statim*, 6:3 *CVIVS
  GLORIA PLENVS EST*, 9:20's last line *num.*, 37:32 *armipotentis*, 65:24 *ego exorabor*.
- **Long s read as f by the OCR**, corrected on the page by the crossbar: e.g. *sontes* (1:28, 5:23, 46:8), *exsules*, *sata*,
  *serent*, *adserere*, *sugas*, *soli*, *sui*, *sontibus*.

## Checked by Claude on the page

Line crops at 3×, the doubtful letter at 4–7× (`archive.line_box`). **Two corrections** (`merge.py` `FIXES`,
`ADDED`):

- **40:15 *situ-*** (852 col. 0 l. 20; *pro gutta situlæ*): the first letter has its nub on the left only, no bar
  right of the stem, the same ſi as 35:7's *ſit*. Reader 13 had read an fi ligature, *fitu-*.
- **850's note *a) vt amputat textor fitum.*** (on 38:12): the crossbar runs through both sides of the stem: *fitum*,
  a misprint for *filum* (t for l). Reader 12 had read *situm*.

**Kept as the readers read them**: 9:20 *famentes* (826 col. 1 l. 70; a full crossbar; "hungry" fits); 35:7 *in ea
sit arundinis* (847 col. 1 l. 65; ſ, nub left only); 42:20 *nee obseruantur* (an *e*, plainly; a misprint for
*nec*); 61:10 *sponsa fuo* (a full crossbar, unlike the ſ of *sponsa* beside it; a misprint for *suo*); 51:17
*Expergi cere* (point 4).

**Paragraphs** (point 6), each indent the hOCR found cut from the page at full size (2026-12-04, for this summary).

## The versification

256 edits in four blocks (`isa1-66-readers/versify-01.md`–`04.md`), each block checked with `versify Isa --draft
--to` a scratch copy (no word changed, every anchor found, the block's counts the KJV's), then applied. Before them
the draft had 1,283 verses, fourteen chapters' counts differing from the KJV's (2 20/22, 3 25/26, 7 24/25, 9 20/21,
14 33/32, 17 15/14, 19 24/25, 22 22/25, 23 19/18, 26 22/21, 27 12/13, 28 27/29, 33 25/24, 41 27/29) and boundaries
differing inside most of the others. Seventeen chapters are unchanged: 15, 29, 31, 34, 39, 40, 43, 45, 47, 50,
52–55, 60, 61, 64.

| Block | Chapters | Edits | Most moved | Mid-sentence breaks |
|---|---|---|---|---|
| 1 | 1–16 | 121 (61 split, 58 merge, `chapter`, `opens`) | 2, 3, 5 (1738 divides the song otherwise), 14 (1738 one ahead from its 14 to 33) | 14 |
| 2 | 17–33 | 69 (36 split, 33 merge) | 22 (11 splits, 5 merges: 1738's 22 verses over the KJV's 25) | 23 |
| 3 | 34–49 | 48 (25 split, 23 merge) | 37; 41:27 split into KJV 27–29 (1738 prints no 28 or 29) | 17 |
| 4 | 50–66 | 18 (9 split, 9 merge) | one boundary each in 51, 56, 57, 58, 59, 62, 63, 65, 66 | 7 |

**Doubts, kept as the versifiers decided** (their notes give the words):

- 1738's boundary kept, a KJV clause left in the verse before: **7:9–11** (*pete tibi signum* in 10, so Castellio's
  parenthesis carrying KJV 10 stays whole; KJV 11's first clause sits in 10); **17:9–10** (*Quae quidem vastitas*,
  answering KJV 9's end, opens the sentence of KJV 10; Claude, 2026-12-04); **32:11–12** (*lugubresque mammas*, KJV
  12's start, a second object of *succingite* in 11; Claude, 2026-12-04); **47:12–13** (*prae multitudine …
  fatigata* hangs on 12's *corroborari*); **57:12–13** and **62:6–7** (one clause answers both KJV verses).
- Split against the verb's reach, by the rule: **37:18–19** (*terras deosque* share *incenderunt*), **37:37–38**
  (*ubi postquam consedit* kept in 37), **63:8–9** and **66:3–4** (a dependent clause from its main clause).
- Moved against the readers' seen margins, by the rule: **41:23**, **44:11**, **49:6** (*dicit, inquam:* into 6).
- **3:18–23**, the ornaments: Castellio's list does not match the KJV's item for item; the KJV's starts are placed
  at the nearest item (19 *pastillos*, 20 *mitras*, 21 *annulos*, 22 *ricas*, 23 *specula*).
- **Verse starts placed by sense** where the gutter or the scan's edge took 1738's margin (the readers' numbers, not
  the edits; the KJV's starts decide the edition's numbering in any case): 1:2–9, 2:4–17, 5:10–30, 7:14–24, 8:1–12,
  9:15–20, 10:2–18, 11:12–16, 12, 13:1–17, 14:24–33, 19:2–16, 21:9–17, 22:2–4, 28:1–10, 29:8–20, 30:1–6, 30:30–33,
  32:1–11, 33:21–25, 34:1–17, 35:1–3, 37:1–6, 38:3–16, 40:27–31, 41:1–22, 43:1–23, 44:20–28, 47:3–15, 48:2–12,
  50:1–8, 51:19–23, 52:1–15, 53:1–3, 54:13–17, 55:1–13, 56:1–3, 58:8–14, 59:1–2, 60:6–17, 63:19, 64:1–11, 65:23–25,
  66:15, 66:20. 1738's own numbering there is unverified.
- 1738's margin misprints: 31:6's numeral printed **5** (reader 11); no numeral printed at 62:3 (reader 19).

## Paragraphs

1738 sets Isaiah as running prose in two columns. The readers found no indented line inside a chapter except 30:6's
heading (reader 10), 37:16 *O Ioua armipotens* and 37:21 *Tum Esaias* (reader 12); they list the centred headings and
the drop capitals. The draft's twelve `\p` inside chapters come from the hOCR's indents (`orig --read-lines`); Claude
looked at each on the page:

| Verse (KJV) | Line | On the page | Recommended |
|---|---|---|---|
| 5:1 *Habebat* | 822/0/37 | third line beside 5:1's drop capital *VOlo* (reader 02: no indent) | `¶-` |
| 13:2 *IN edito* | 829/0/6 | drop capital after 13:1's heading line (hanging indent, reader 05) | keep, as Eccl 1:2 |
| 21:11 *In Dumam oraculum.* | 836/1/59 | centred heading (reader 08) | keep |
| 21:13 *In Arabiam oraculum.* | 836/1/65 | centred heading (reader 08) | keep |
| 23:1 *id quod eis* | 837/1/56 | third line beside the drop capital *EIulate* (reader 08) | `¶-` |
| 26:1 *VRbem habemus* | 839/1/81 | drop capital after the heading *Eo tempore canetur carmen hoc in / Iudæa.* (reader 09) | keep, as Eccl 1:2 |
| 30:6 *In iumenta australia oraculum.* | 843/0/48 | indented heading, *Per difficilem* flush (reader 10) | keep |
| 36:1 *regis Ezechiæ* | 847/1/84 | second line beside the drop capital *ANno* (reader 11) | `¶-` |
| 37:16 *O Ioua armipotens* | 849/0/46 | indented, after the short line *in hunc modum:* (reader 12; 1750 runs on) | keep |
| 44:2 *Sic mandat* | 855/1/78 | third line beside the drop capital *QVamobrem* (reader 14) | `¶-` |
| 53:1 *et Iouæ brachium* | 863/0/42 | second line beside the drop capital *QVis* (reader 17) | `¶-` |
| 53:2 *Quum creuerit* | 863/0/43 | third line beside the same drop capital | `¶-` |

**Missing**, to add (`¶`): **37:21 *Tum Esaias*** (849/1/66; indented after the short line *esse.*, reader 12;
seen); **14:28 *Quo anno mortuus est rex Achazus*** (832/1/73), a centred heading with space above, and **14:29
*NE ideo*** (832/1/76) its drop capital; **38:9 *Scriptum Ezechiæ*** (850/1/73), the heading of Hezekiah's writing,
centred with space above, and **38:10 *EGo cogitaui*** (850/1/76) its drop capital (all seen). For one rule with 13:2
and 26:1 (and Ecclesiastes 1:2), also a paragraph at each drop capital that follows a heading line at a chapter's
start, inside verse 1 or before verse 2: **1:2 *AVDITE*** and **2:2 *FIet*** (after the superscriptions 1:1 and
2:1, reader 01), **15:1 *NEmpe***, **17:1 *FVturum***, **19:1 *INuectus***, **21:1 *SImilis***, **22:1 *QVid*** and
**23:1 *EIulate*** (after the centred *In … oraculum.*, readers 06–08; 23:1 seen). With these the printed text would
have 85 `\p`. The headings themselves stay in their verses as 1738 numbers them (15:1, 17:1, 19:1, 21:1, 22:1, 23:1,
21:11, 21:13, 30:6, 14:28, 38:9; reader 07); how the edition sets them is phase 2's.

## Footnotes, asterisks and calls

- **183 footnotes**, lettered without *j*, *v* or *w* (*u) x) y) z)*), restarting at *a)* on 821, 825, 836, 840, 843,
  850 (after *z)*), 858, 859, 864 and 872, as printed. Per leaf: 819 1, 820 4, 821 2, 823 4, 824 5, 825 2, 826 1, 827
  7, 828 3, 829 3, 832 1, 833 2, 834 1, 835 3, 836 12, 837 4, 838 3, 839 4, 840 6, 841 4, 842 6, 843 2, 844 4, 845 2,
  846 8, 847 3, 848 1, 849 2, 850 2, 851 1, 852 4, 853 2, 854 2, 855 3, 856 4, 857 6, 858 4, 859 6, 860 6, 861 3, 862 3,
  863 5, 864 2, 865 2, 866 2, 867 4, 868 2, 869 1, 870 2, 871 6, 872 8, 873 3 (822 none). Each call was taken out of
  the text; the readers name the word each hangs on.
- **Three cite the first edition**: 819 *t) horto cucumerum, 1. ed.* (1:8), 820 *z) diuosque, 1. ed.* (2:18), 844
  *c) Nam sionio populo Hierosolymis habitante. 1. ed.* (30:19). The first such notes in the books read so far.
- **Calls misprinted or missing**: 27:12's call printed *g* for note *f) Euphratis.* (840; reader 09); 863's calls
  printed *z* and *a* for notes *y)* and *z)* (53:8; reader 17); no call found for 827's *e) milites.* (reader 05) or
  873's *i) in vlnis.* (66:12, reader 20). 819's *t)* has only its `)` (the letter from the call, reader 01); 852's
  *e)* is printed like *c)* (reader 13).
- **Asterisks without a note**, taken out (36; 1738's verse numbers, as the readers give them): 1:1 before
  *Oraculum* (half in the gutter, taken as an asterisk: unchecked), 1:16 *Lauamini*, 1:18 *Agite*; 4:2 *videlicet*,
  6:9 *audite*, 7:10 *Quod si*, 7:13 *Parumne*; 8:2 *adhibitis*, 8:11 *Sic enim*, 9:1 before *QVamquam*; 15:3 *per*,
  16:9/10 *cecidit*, 17:4 *Illo*, 18:1 before *OAlis*; 29:19 *adquirentque*; 31:8 *fugæ*, 32:15 *donec*, 32:20
  *Felices*, 33:2 *quorum*; 38:18 *non tuam*, 41:1 before *COnticescite*, 41:27 *Primus*; 43:14 *mittam*, 43:22 *Nec
  id vero*, 44:7 *futura*, 44:20 *se falso*; 46:2 *nec onus*, 47:3 *nec mihi*, 48:6 *Quod si audiueras*, 48:16 *Non
  tecte*; 49:5 *et Israelitas*, 49:24 *captus*; 56:8 *item præter eos*; 57:16 *Non enim*, 58:3 *libidini*, 58:4
  *isto*.

## Misprints and odd forms kept as printed (for the draft's fixes in phase 2)

1:9 *reliquas* (1750 *reliquias*); 10:23 *quidrm* (*dem*); 10:30 *attenpe* (*attende*); 11:10 *isæam* (lower case);
16:5 *properet* with no stop at the verse's end; 19:4 *duorum dominorum* (1750 *durorum*, the KJV "a cruel lord")
and *Dominns*; 24:12 *vastitáte*; 24:16 *agnnt* (the second *agunt*); 37:3 *Pariendum* (capital P; perhaps a raised
p); 41:6 *adiuant* (1750 *adiuuant*); 41:23 *prodeste*; 41:27 *Hierosolýmæ*; 42:20 *nee*; 43:14 *cláustra* (faint);
44:24 *pórrexi*; 45:10 *gignat,,*; 46:3 *omnnes*; 47:14 *Illì*; 49:4 *consumô*; 51:3 *Iouanî*; 51:17 *Expergi
cere*; 55:11 *In verbo* (a capital I); 57:17 *vía*; 60:21 *qnod*; 61:10 *fuo*; 65:7 *suffiuerunt*; the catchword *clu-*
on 870 for 871's *culcauere*. In the notes: 850 *a) fitum* (*filum*), 835 *x) Aegyptj.*, 833 *s) 3 Reg. 1.* (2 Kings
1:1), 838 *a) Iudææ.*, 842 *b) dè silua*, 849 *x) magnâ.* (or a blot). Capitals and lower case as printed throughout
(*iacobea*, *israelitica*, *sidonii*, *babylonii* …), commas set tight (*AVDITE,o*), *caussa*, *adp-*, *adq-* (1750
*app-*, *acq-*).

## Words read from 1750, not from the page

Where the gutter or the scan's edge cut letters, the readers wrote each word whole from what shows, 1750 (same line
breaks there) and the sense; most are a line's last letter, hyphen or stop (each listed in the reader's notes): 820
col. 1, 827 col. 0, 829 col. 0 (*et sidera*, *et in ortu*, *in impiorum*, *ophirio*: only traces), 836 col. 1, 842
col. 1, **844 col. 1** (*dii;* and *Ioua:*, 31:3–4, wholly 1750's), 852 col. 1, 853 col. 0, **854 col. 1** (42:23
*hæc* cut after *ha*), **858 col. 1** (ch. 47, some 50 line ends), 861 col. 0, 862 col. 1, 863 col. 0, 864 col. 1,
867 col. 0, **868 col. 1** (ch. 60, most line ends). Another copy of 1738 would check them with notes *l)* and *d)*.

## Not checked by Claude on the page

The readers' remaining "for Claude to check" places (voted row numbers, 1738's verse numbers). The verse starts among
them are settled by the KJV in the versification; the rest are letters, stops and marks:

- 01: the mark before 1:1 *Oraculum*; 821 note *a) pendete*/*pendere*.
- 02: 823 note *e) hæc*/*hac*; row 310 *habeatis.*'s stop.
- 03: 825 note *a)*'s letter; stray marks at rows 535, 536, 543 left out.
- 04: row 701 *Aut vbi vestram* (comma or the tip of the cut numeral); note *c)*'s last stop.
- 05: notes *m) n)* (828) from the letters' tops; stops in notes *i) k) p)*; 829 col. 0's gutter words.
- 06: row 1188 *etiam* (dot run into the stem).
- 07: note *u)*'s stop; row 1338 *saba-* (ſ); specks at 1460, 1505, 1515.
- 08: note *o) intritam.*; row 1736 *educaui.*
- 09: the tick before *æstu* in note *x)*; rows 2081 *eis*, 2057 *mensque*, 2119 *faciendum;*.
- 10: 844 col. 1's stops (above); 2214 *Carmelum,*; note *q)*; 2242 *disciplinam.*; 2349 *sui*.
- 11: an arched mark over a line-final *i* at 2486 *nostri*, 2494 *qui*, 2501 *legati*, 2655 *stulti*, 2678
  *huiusmodi* (written plain; *î*?); 2485 *tuæ* speck; 2523 *suam* (1750 *tuam*); 2502 *acerbe*; 2639 *festi* with
  no hyphen.
- 12: 2776 *Pariendum*'s capital; note *x) magnâ.*
- 13: note *e)* printed like *c)*; 3199 *fontes:* colon or semicolon.
- 14: 3376 *cláustra*, 3518 *pórrexi*; 3456 *flet,* *profuturum,* (semicolons?).
- 15: 3572 *gignat,,*; 858 col. 1's line ends (above).
- 16: 4033 *qui* or *quî*; note *o) cap. 47, 14*'s stop; 3876 *pes.Et* with no space.
- 17: 4283 *In verbo*; 4120 *Hierosolymam, Exserit* (1750 a full stop); 863's calls; the tick after *u)*; note *a)
  fabrorum* (blotted).
- 18: 4570 *dicta*, 4598 *Tibi*, 4621 *Libani* (damaged *i*); 4411 *vía*; stops 4404 *mentes.*, 4636 *seruatorem,*,
  4550 *beatur,*, 4400 *habens,*; 868 col. 1's line ends.
- 19: damaged *i* in 4653 *finita*, *animo*, *pronuntiabit*, *dicetur*; 4684 *vero, Iouæ* (hairline comma); note *s)
  alios à se*.
- 20: specks over *ego* (4914) and *placebit* (4931); 5021 *sugatis*.

## For phase 2 (found in phase 1, not decided here)

- **The footnotes**: 183, kept as `%` rows after their columns; *l)* (828) and *d)* (858) to read in another copy;
  the three citing the first edition.
- **The misprints** above, for the draft (e.g. *reliquias*, *quidem*, *attende*, *durorum*, *Dominus*, *agunt*,
  *adiuuant*, *nec*, *omnes*, *quod*, *suo*, *Expergiscere*).
- **Wording against 1750** (1738 kept throughout; 1750 read in its OCR): 19:4 *duorum* (1750 *durorum*); 33:15 *suam
  manum* (1750's OCR *tuam*); 41:22 *quæ sint euentura* (1750 *sunt*); 47:9 *Atque euenient* (1750 *Atqui*); 49:23
  *dimisso* (1750 *demisso*). Against Wikisource (1–5): 3:12 *infantes* (Wikisource *infames*), 4:4 *Sioniarum*
  (*Sionarum*), 5:10 *reddent* (*reddunt*). Otherwise 1738 and 1750 differ only in spelling and stops.
- **The headings** inside verses (*In … oraculum.*, 14:28, 38:9) and 6:3's *CVIVS GLORIA PLENVS EST* in capitals:
  how the edition sets them.
- **Omissions against the Hebrew**: the readers' verse-by-verse checks against the KJV and BSB found none.

**Decision:** approved for now (Nathan, 2026-12-04: "Yes, as recommended", to the summary's points 1–6): the versification accepted; the title set to `\mt2 VATES.` and `\mt1 ESAIAS.` (`\h Esaias` kept); 51:17 *Expergi cere* kept as printed; 828 *l)* and 858 *d)* left open for another copy of 1738; the paragraphs as recommended, in `data/decisions/Isa.orig.tsv` (13 rows: six `¶-` at the lines beside drop capitals, 5:1, 23:1, 36:1, 44:2, 53:1, 53:2; seven `¶` at 1:2, 2:2, 14:28, 14:29, 37:21, 38:9, 38:10), 79 `\p`. The six drop capitals after an *In … oraculum.* heading inside verse 1 (15:1, 17:1, 19:1, 21:1, 22:1, 23:1) are not set: `orig` sets a paragraph only at a verse's start, and each chapter's own paragraph stands just before the heading; phase 2's layout may set them. `text/orig/draft/ISA.usfm` moved to `text/orig/ISA.usfm`; ledger `corrected`.
