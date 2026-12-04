# Isaiah 1–66, phase 1: the readers' and versifiers' notes

The twenty readers' notes and the four versifiers' notes as written (2026-12-03 to 2026-12-04), for
`isa1-66-transcription.md`. Row numbers are those of `data/witnesses/read-1738/Isa1-66.voted.tsv` (and of the `row`
column of `Isa1-66.corrections.tsv`); the readers' verse numbers are 1738's, the versifiers' the draft's and the
KJV's. The readers' rows, the briefs (`BRIEF.md`, `VERSIFY.md`), `STATUS.md` and `merge.py` are in
`data/review/isa1-66-readers/`; the versification edits in `data/versification/Isa1-66.draft.edits.tsv`.

## Settled by Claude after the reading (2026-12-04)

Each place looked at on the page image (`sources/archive/crops/1738-page-0LLL.jpg`), the line cut out at 3× and the
doubtful letter at 4–7× (line boxes from `archive.line_box`).

- **Corrected** (`merge.py` `FIXES` and `ADDED`, merged, both drafts rebuilt):
  - row 3081 (40:15; 852 col. 0 line 20) ***situ-***: the first letter has its nub on the left only, no bar to the
    right of the stem, the same ſi as 35:7's *ſit* (847 col. 1 line 65); the sense wants *situlæ*. Reader 13 had read
    an fi ligature, *fitu-*.
  - 850's note *a)* (on 38:12) ***vt amputat textor fitum.***: the crossbar runs through both sides of the stem:
    *fitum*, a misprint for *filum* (t for l; "as a weaver cuts the thread"). Reader 12 had read *situm*.
- **Looked at and kept as the readers read them**:
  - row 684 (1738's 9:19, KJV 9:20; 826 col. 1 line 70) ***famentes***: a full crossbar; the sense "hungry" fits;
  - row 2651 (35:7; 847 col. 1 line 65) ***in ea sit arundinis***: ſ, the nub on the left only;
  - row 3304 (42:20) ***nee obseruantur***: an *e*, plainly; a misprint for *nec*;
  - row 4704 (61:10) ***sponsa fuo***: a full crossbar, unlike the ſ of *sponſa* beside it; a misprint for *suo*;
  - row 4059 (51:17) ***Expergi cere***: a clear blank where the ſ did not print (*expergiſcere* follows whole), kept
    as the page shows it, as Ecclesiastes' *angui*: for Nathan (`isa1-66-transcription.md`, point 4).
- **The versification** (`versify-01.md`–`04.md`): the two places versifier 2 left for Claude were both kept as 1738
  divides them: 17:9–10 (*Quae quidem vastitas ideo continget, quoniam …* opens the sentence that carries KJV 10's
  "Because") and 32:11–12 (*succingite latera lugubresque mammas*: *mammas* is a second object of *succingite*, so
  moving it to 12 would cut a clause).
- **Paragraphs** (for the summary): the twelve lines the hOCR read as indented inside a chapter, 37:21 *Tum Esaias*
  (reader 12), 14:28–29 and 38:9–10 were cut from the page at full size; see `isa1-66-transcription.md`, "Paragraphs".
  Leaf 819's title (*VATES.*, a rule, *ESAIAS.*) and leaf 61's (only the ornament above *GENESIS*) were looked at for
  point 3.
- **Not checked further**: the rest of each reader's list (verse starts placed by sense where the margin is lost,
  stops, accents, blotted letters), listed in `isa1-66-transcription.md`, "Not checked by Claude on the page". The verse
  starts are settled by the KJV in the versification. Notes *l)* on 828 and *d)* on 858 need another copy of 1738.

Two places in `STATUS.md` and `HUMAN.md` give the wrong verse (the second also `merge.py`'s comment on row 3081):
*famentes* is 9:20 (1738's 9:19), not 9:13; *sit arundinis* is 35:7, not 34:13 (847 col. 1 line 65 is in chapter 35).

---

# Reader 01: rows 2–255 (Isaiah 1:1 *Oraculum* – 3:25 *… aboleas.*, catchword *CAPVT*), leaves 819–821

Every row was read on the whole page images (`1738-page-0819/0820/0821.jpg`), first at half size for the layout,
then each column in bands of eight to ten lines at 1.15–1.3×, and doubtful letters, stops, footnote calls and
margin numerals at 3–4×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
105530–105860) is line-for-line with 1738 on these leaves; Wikisource (`data/witnesses/wikisource/Isa.tsv`, ch. 1–5,
from 1738) was used for wording and for the verse starts the scan cuts off.

## Leaves and what is on them

- **819** (p. 747, recto; no running head): ornament, *VATES.*, rule, *ESAIAS.*, *CAPVT I.* and its italic summary
  (*Esaiæ vatis tempus. Idem in Iudæos pertinaces. Hostiarum abominatio. Pro Hierosolyma lacrimæ. Impiorum
  superstitiones.*), none of them text and none in the vote. `\c 1` (row 2) kept where *CAPVT I.* stands. Col. 0:
  rows 3–34 (1:1 *Oraculum* – 1:9 *Quod nisi Ioua armipo-*). Col. 1: rows 36–72 (1:9 *tens reliquias* – 1:20
  *ferro con-*). Footnote *t)* in one line under col. 0 (vote row 35, labelled 819/0/40): moved after col. 1 as
  `35 819 1 900`. Catchword *ficiemi-* at col. 1's foot, not in the vote: added `+ 819 1 901`. No signature.
- **820** (p. 748, verso; running head *ESAIAS.* / *Cap. 1. 2.*): col. 0: 1:20 *ficiemini* – 1:31, a rule, *CAPVT
  II.* (`\c 2`, row 102) and its summary (*Ecclesiæ restauratio. E Sione salutis doctrina. Iudicium vltimum.
  Superstitiones tandem ablegandæ. In homine spes non reponenda.*, not in the vote), 2:1 *Effatum* – 2:3 *multi po-*.
  Col. 1: 2:3 *puli* – 2:17 *terro-*, then the catchword *rem,* (right-aligned under the column). Footnotes *u) x)*
  (one line) and *y) z)* (second line) across the page foot. **The scan is cut at the gutter (1680 px wide): col. 1's
  right edge is shaved (the last letter or hyphen of some lines) and all its margin numerals are lost.**
- **821** (p. 749, recto; running head *Cap. 2. 3.* / *ESAIAS.*): col. 0: 2:18 *rem, et eius* – 2:20 *consurget.*, a
  rule, *CAPVT III.* (`\c 3`, row 175) and its summary (*Discrimen frustra gaudentibus impendens. Iudæorum status
  prauus. Iusti gratia, praui miseria. In proceres Deus, in feminas Hierosolymæ. In præfectorum auaritiam.*, not in
  the vote), then 3:1 *DEsinite* – 3:9 *Eorum*. Col. 1: 3:9 *vultus* – 3:25 *aboleas.*, then the catchword *CAPVT*.
  Footnotes *a) b)* in two lines across the page foot, not in the vote. No signature. The gutter (left of col. 0)
  cuts the first letter of a few lines and most of col. 0's numerals.

**The vote's rows 113–118** (labelled 820/1/4–9) each join a col. 0 line and a col. 1 line (the first six lines of
both columns, e.g. row 113 `ficieurini, quoniam loquitur Oslo- puli, atque ita dicent: agite, ad`). I kept the row
numbers for **col. 0** (relabelled `820 0 4–9`: 1:20 *ficiemini* – 1:22 *Argentum … muta-*) and added the col. 1
halves as `+ 820 1 905–910` (2:3 *puli, atque ita dicent* – *disciplina pro-*), placed in page order before row 119.
(Their line numbers 905–910 are above the footnotes' 900–904: the file's order is the page order.)

## Verse numbers

Margins: on the rectos (819, 821) col. 0's numerals are at the left (gutter) and col. 1's at the right; on the verso
820, col. 0's at the left (outer edge) and col. 1's at the right (gutter, cut off by the scan). On these leaves the
numerals stand **on the line where the verse begins** (not half a line low): e.g. 819 col. 1 *10* beside *mus Gomorræ
similes. Audite*, 820 col. 0 *21* beside *uæ. Ergone*. Within a line, the start is after a stop and a wide space. The
vote's numbers were wrong almost throughout (e.g. its `#2 Quod`, `#3 Audite`, `#11 3 tum`, `#12 itaque`, `#12 I rem`);
every `#N` was placed again.

Lost numerals: **819 col. 0** (all of 2–9: the gutter shows only fragments) and **820 col. 1** (all of 2:4–17: the
scan is cut): placed by sense, each start after a stop and a wide space, and checked against 1750's margins (1750
has 2:4–11, 14, 15, 17–20 legible) and Wikisource; all three agree except where noted. **821 col. 0**: fragments
visible beside rows 164, 166, 170 (18, 19, 20), 178 (2) and 184 (3); 4–9 legible. 3:1 has no numeral to be seen
(lost in the gutter beside the drop capital).

- **Ch. 1** (31 verses, as the KJV): **1** *Oraculum* (3), **2** *AVDITE* (8), **3** *Nouit* (12), **4** *Heu*
  (16), **5** *Qua iam* (20), **6** *a pedis* (23), **7** *Terra* (28), **8** *restat* (31, *re-/stat*), **9** *Quod
  nisi* (34), **10** *Audite* (38), **11** *quid mihi* (41), **12** *Quum* (46), **13** *Ne deinceps* (49), **14**
  *Nouilunia* (52), **15** *defessus* (54), **16** *Lauamini* (59), **17** *discite* (62: the numeral beside *ctu:
  desinite malefacere, discite*; the wide space is before *discite*, and Wikisource starts 17 there), **18** *Agite*
  (66), **19** *Si obedire* (70), **20** *sin autem* (71), **21** *Ergone* (114), **22** *Argentum* (118), **23**
  *principes* (74), **24** *Itaque* (79), **25** *Heu vt* (81), **26** *et tibi* (86), **27** *Sion* (89), **28**
  *sontes* (91), **29** *Eos* (93), **30** *Eritis* (96), **31** *et numen* (98).
  **Against the KJV:** 1738's 17 begins at *discite* (KJV 17 "Learn to do well"; *desinite malefacere*, "cease to do
  evil", ends KJV 16, as in 1738). 1738's 25 begins at *Heu vt in meos aduersarios* (KJV 24b "Ah, I will ease me of
  mine adversaries") and takes in KJV 25; 26–31 = KJV 26–31.
- **Ch. 2** (1738 numbers 20, the KJV 22): **1** *Effatum* (103), **2** *FIet* (106), **3** *et venient* (110),
  **4** *Ille* (119), **5** *O iacobea* (124), **6** *Tu quidem* (125), **7** *vtque* (130), **8** *adeoque* (133),
  **9** *suarum* (135), **10** *Verum* (137), **11** *Ingredere* (139), **12** *Deprimentur* (142), **13** *Nam Iouæ*
  (145), **14** *in omnes Basanæ* (149), **15** *denique* (154), **16** *et solus* (157), **17** *Itaque* (159),
  **18** *et eius* (164), **19** *Tum quidem* (166), **20** *vt subeant* (170).
  **Against the KJV:** 1–7 = KJV 1–7a; 1738's 8 (*adeoque equis abundat … plena diuis est*) = KJV 7b–8a; 9 (*suarum
  manuum opus colunt*) = KJV 8b; 10–13 = KJV 9–12 (13 takes in KJV 13a, the cedars); 14 (*in omnes Basanæ ilices …
  cilicas naues*) = KJV 13b–16a; 15 (*denique in omnes res elegantes … altitudo*) = KJV 16b–17a; 16 (*et solus Ioua …
  euertet*) = KJV 17b–18; 17–18 = KJV 19; 19 = KJV 20; 20 = KJV 21. KJV 22 (*Cease ye from man*) is 1738's 3:1.
  **20**: the margin's 20 stands beside *inque cuniculos, vt subeant in an-*; I put it at ***vt subeant*** (after the
  comma and a wide space; KJV 21 "To go into the clefts of the rocks"); 1750's margin and Wikisource put 20 at
  *inque cuniculos* (the line's start). Please look.
- **Ch. 3** (1738 numbers 25; the KJV 26 + 4:1): **1** *DEsinite* (176), **2** *Etenim* (178), **3** *semi-*
  (184, *semi-/centuriones*: after the wide space following *senatores,*; Wikisource starts 3 at *diuinos*, the line's
  start), **4** *Itaque* (189), **5** *ita vt* (193), **6** *est tibi* (195), **7** *Ac tum* (197), **8** *vsque*
  (202), **9** *Eorum* (206), **10** *Ah miseri* (209), **11** *Iustos* (210), **12** *Væ* (213), **13** *Mei*
  (215), **14** *O mi* (217), **15** *Adest* (219), **16** *Ioua* (221), **17** *Vos* (223), **18** *quid quod*
  (225), **19** *Tum hæc* (228), **20** *aliquando* (235), **21** *mitras* (238), **22** *eritque* (242), **23** *Tui
  mortales* (247), **24** *adeo vt* (250), **25** *nos* (252).
  **Against the KJV:** 1738's 3:1 = KJV 2:22; 2 = KJV 3:1–2a; 3 (*semicenturiones … infantium imperio subiiciam*) =
  KJV 3–4; 4 = KJV 5; 5–6 = KJV 6; 7–8 = KJV 7–8; 9–10 = KJV 9; 11–12 = KJV 10–11; 13–14 = KJV 12; 15 = KJV 13;
  16–17 = KJV 14; 18 = KJV 15; 19 = KJV 16–17; 20–21 = KJV 18–23 (the ornaments); 22 = KJV 24; 23 = KJV 25–26; 24–25
  = KJV 4:1 (the seven women). Wikisource has 24 verses here (its 24 = 1738's 24–25); the page's **25** stands clearly
  beside *prehensent, atque ita dicant: nos*.

## Letters lost in the gutter or to the scan

- 819 col. 0 (recto gutter): the first letter or two of rows 14–34 are shaved or faint (*præsepe*, *nouerunt*,
  *Heu*, *vitiis*, *natos*, *runt*, *ti*, *iam*, *perrexeritis*, *est*, *dis*, *sanum*, *que*, *rata*, *mitigata*,
  *vrbes*, *in*, *ni*, *stat*, *tugurium*, *obsessa*); read from what shows and the sense (1750 the same). The
  footnote's letter *t* is lost: supplied from the call in row 33 (below).
- 820 col. 1 (scan cut): line ends shaved, written whole from what shows, 1750 and the sense: *ad-* (905), *nos*
  (907), *semitis* (908), *ex* (909, 1750 *ex*), *dicet,* (119), *vt* (120), *et* (121), *aliæ* (122), *amplius*
  (123), *domus,* (124), *Tu* (125), *iacobeam* (126), *quum* (127), *hario-* (128), *pen-* (129), *eorum* (130),
  *est,* (131), *sit* (133). The hyphens and stops at those line ends are supplied.
- 821 col. 0: first letters of rows 164–166 and 170 (*rem*, *tem*, *consurget*, *inque*) partly in the gutter.

## Misprints and odd forms kept as printed

- Row 36 ***reliquias nobis reliquas fecisset*** (1:9): 1738 prints *reliquas* (zoomed at 3×, no *i* between *l*
  and *q*); 1750 and Wikisource *reliquias … reliquias*. A misprint; kept.
- Row 20 ***recesserunt, Qua*** (1:4/5): a comma with a clear tail (4×), before a capital *Qua* opening verse 5;
  1750 has a full stop. Kept.
- Row 76 ***cupidi. atque nummarii*** (1:23): a round point (4×), then lower-case *atque*; kept.
- Row 46 ***delector.*** (1:11): a round point with a very short tail (4×), read as a full stop (capital *Quum*
  follows, verse 12).
- Row 41 *gomorrane*, row 39 *sodomitani*, row 124 *iacobea*, row 126 *iacobeam*, rows 229–230 *si-/oniæ*:
  lower-case as printed. Row 233 ***Sioniarum*** (3:16/19; zoomed, an *i* after *Sion*): as printed.
- Row 215–216 ***in-/fantes*** (3:12/13): 1738 *infantes* (Wikisource *infames*, its slip or OCR).
- Row 94 ***adpetitis*** (1750 *appetitis*); row 37 ***pæne***; row 95 ***pœnitebit***; row 243 ***fœtor***; rows
  65, 78 ***caussas***; row 49 ***fertum*** (f, crossbar on both sides at 4×; the sacrificial cake); rows 91 and 90
  ***sontes***, ***exsules*** (long s, zoomed; the vote had *Pontes* / 1750 OCR *fontes*); row 101 ***stinguente***
  (*ex-/stinguente*; the vote had *tinguente*); row 169 ***talparum*** without accent (zoomed at 3×; the vote and 1750
  *tálparum*).
- Row 74 *tum:* and row 243 *fœtor:* have italic colons, as printed; written as colons.
- Row 7 ***dææ.*** (1:1 *Iu-/dææ*): as printed.
- Commas with no space after them, kept: 8 *AVDITE,o*, 19 *runt,sanctum*, 21 *feriemini,si*, 32 *Sion,vt*, 33
  *cucumerario,vt*, 39 *dicta,principes*, 40 *disciplinam,populus*, 66 *Agite,corrigamus*, 82 *vlciscar,et,*, 89
  *iustitiæ,ciuitas*, 109 *tissimus,confluentque* (the comma set against the next word, a space before it, 3×), 125
  *agite,gradiamur*, 128 *pleni,vtuntur*, 152 *turres,in*, 172 *pium,ob*, 187 *tos,et*, 246 *cutis,pro*; notes
  *146,3.* and *infestantur,nemo*.
- Tight settings written with their space: 6 *et Ezechiæ*, 42 *tot sacrificiis*, 75 *et furum*, 249 *tu destituta*,
  217 *O mi*.
- Line-end hyphens printed as a raised dot (e.g. 9 *lo·*, 67 *pecca·*, 72 *con·*, 155 *morta·*, 253 *ve·*, 254
  *denomine·*) written as hyphens. Spaces before stops dropped.
- Vote rows rebuilt from the page (garbled or mis-divided): e.g. 5–8, 19, 25, 31, 36, 39–42, 58, 63, 68–69, 74–76,
  86–89, 106–110, 113–118, 128–129, 143 (*deturbabitur*, lost in the vote), 155–156 (*morta-/lium*, the vote
  *mort-/alium*), 164–165 (*maiesta-/tem*), 190–191 (*ali-/os facient*), 197–201 (*il-/le sic referet: … vesti-/
  tum*), 242 (*multitia*, the vote *miliaria*), 248 (*dolentibusque*, the vote *dolentibus*), 252–255.

## Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 8 ***AVDITE*** (A over
six lines, the rest in capitals; rows 8–13 set beside it), row 106 ***FIet*** (F over two lines, then a capital *I*),
row 176 ***DEsinite*** (D over three lines, then a capital *E*). The superscriptions are set apart: 1:1 (rows 3–7)
with its last two lines centred (*chazi, et Ezechiæ, regum Iu-* indented, *dææ.* centred); 2:1 (rows 103–105) the
same (*mosi filius, … Hiero-* indented, *solymis.* centred).

## Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **t)** (819; call in col. 0, row 33, before ***cucumerario***, 1:8): `% t) horto cucumerum, 1. ed.` The note's
  letter is lost in the gutter (only `)` shows); *t* from the call (an italic *t*, zoomed at 4×) and the sequence
  (820's notes are *u) x) y) z)*). Vote row 35 (`) horto cucumcrnm , I, ed.`), moved after col. 1.
- **u)** (820; call in col. 0, row 115, before ***fidelis***, 1:21 *est vrbs fidelis*): `% u) hoc est casta: nam
  castæ fidem seruant.` Vote row 111 (labelled 820/0/95), moved after col. 1.
- **x)** (820; call in col. 0, row 81, before ***meos*** (*Heu vt in meos aduersarios*), 1:25): `% x) scilicet
  Israelitas. vt et Psal. 9, 6.` The stop after *Israelitas* is a round point (2.2×), kept. Vote row 162
  (820/1/98), which ran the end of *u)* and *x)* together: written as *x)* alone.
- **y)** (820; call in col. 1, row 128, before ***pleni*** (*sint iam olim pleni*), 2:6): `% y) diuites.` Added
  `+ 820 1 902`.
- **z)** (820; call in col. 1, row 158, before ***deastrosque***, 2:16): `% z) diuosque, 1. ed.` Added `+ 820 1
  903`.
- **a)** (821; call in col. 0, row 176, after the drop capital's word, before ***hominem*** (*DEsinite hominem*),
  3:1): `% a) ne pendete ab homine, qui potest exstingui. Vide Lament. 4. ad finem, et Psal. 146,3.` (two lines).
  *pendete*: the letter after *pende-* is worn; it reads as *t* (3×), and the imperative fits *Desinite*. Please look
  (*pendere*?). Added `+ 821 1 900`.
- **b)** (821; call in col. 0, row 198, before ***non ego is ero***, 3:7): `% b) vbi magnates infestantur,nemo vult
  esse princeps.` Added `+ 821 1 901`.

The letters run *t) u) x) y) z)* then start again at *a)* on 821 (no *w*).

## G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 819 col. 1, row 59 ***\*Lauamini*** (1:16) and row 66 ***\*Agite***
  (1:18). Row 3, 1:1: a small raised mark before ***Oraculum***, its left half in the gutter: by its strokes the
  right half of an **asterisk** (zoomed at 4×), not a letter; there is no note for it (the page's one note is *t)*),
  so I took it out as an asterisk. Please look.

## Rows lost, added, removed

- **Removed (2)**: row 112 (820/1/3, `Cap. i. a`) and row 163 (821/0/1, `Tap. a. 3.`), the running heads.
- **Added (13)**: `+ 819 1 901` catchword *ficiemi-*; `+ 820 1 905–910` the six col.-1 lines the vote joined to col.
  0's (2:3 *puli* – *disciplina pro-*); `+ 820 1 902–903` footnotes *y) z)*, `904` catchword *rem,*; `+ 821 1
  900–901` footnotes *a) b)*, `902` catchword *CAPVT*.
- **Moved / relabelled**: 35 → `819 1 900` (note *t)*); 111 → `820 1 900` (*u)*); 162 → `820 1 901` (*x)*); 113–118
  relabelled `820 0 4–9`.
- No other text line lost: each column's lines counted against the page (819 col. 0 32, col. 1 37; 820 col. 0 43,
  col. 1 49; 821 col. 0 42, col. 1 49).

## Wording doubts (1738 against 1750 and Wikisource)

1. **1:9 (row 36)** 1738 *reliquias nobis reliquas fecisset*; 1750 and Wikisource *reliquias … reliquias*. A
   misprint by the sense (the figure is *reliquias … reliquias*). Kept as printed.
2. **3:13 (rows 215–216)** 1738 *Mei populi magistratus infantes sunt* (1750 OCR *in-/fantes*); Wikisource
   *infames*. KJV "children are their oppressors": *infantes* is right; kept.
3. **1:4 (row 20)** *recesserunt,* (comma) where 1750 has a full stop; **1:23 (row 76)** *cupidi.* where the sense
   wants a comma (1750 *cupidi,*). Stops only.
4. **3:7 (row 198)** 1738 *il-/le sic referet*; the vote had *ii* / *referet is ero*: the page has *non ego is ero*.

Otherwise 1738, 1750 and Wikisource agree in wording on these leaves (OCR noise aside).

## Omission check (against the BSB/KJV)

Each verse read against the KJV: every clause of 1:1–31, 2:1–22 and 3:1–26 + 4:1 is present in my reading (Castellio
moves KJV 2:22 to 3:1 and KJV 4:1 to 3:24–25; his ornament list in 3:20–21 is his own set of 21 items for the KJV's
21). The vote's losses restored: *deturbabitur* (2:12, row 143), *-que* of *dolentibusque* (3:23, row 248), and
the six col.-1 lines of 2:3 the vote ran into col. 0's rows.

## Uncertain readings for Claude to check on the page

1. Row 3: the half-asterisk before *Oraculum* (1:1) in the gutter, taken out as an asterisk.
2. Note *a)* on 821: *pendete* or *pendere*.
3. 2:20 (row 170) at *vt subeant* (my reading) or *inque cuniculos* (1750, Wikisource); 3:3 (row 184) at *semi-*
   or *diuinos*; 1:17 (row 62) at *discite*.
4. 820 col. 1's numerals (2:4–17) are all lost to the scan; placed by sense with 1750 and Wikisource.
5. Row 46 *delector.* (a point with a tiny tail) and row 20 *recesserunt,* (a comma).

## Summary

265 rows written: 252 of the vote's 254 rows in my range, plus 13 added. 191 rows changed from the vote. 2 removed
(112, 163, running heads). 13 added (4 footnotes: *y) z)* on 820, *a) b)* on 821; 3 catchwords *ficiemi-*, *rem,*, *CAPVT*; 6 col.-1 lines split from rows 113–118). Chapters: `\c 1`, `\c 2`,
`\c 3` kept where the page's *CAPVT* stands; *CAPVT IIII.* is on 822 (the catchword *CAPVT* on 821).

---

# Reader 02: rows 256–527 (Isaiah 4:1 *EO tempore* – 7:24 *… terantur.*, catchword *CAPVT*), leaves 822–824

Every row was read on the whole page images (`1738-page-0822/0823/0824.jpg`): first at half size for the layout,
then each column in bands of about ten lines at full size, and doubtful letters, stops, footnote calls and the
footnotes at 2–5×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines 105925–106330) is
line-for-line with 1738 on 822 and most of 823 (not in 7:11–15); Wikisource (`Isa.tsv`, from 1738) covers 4:1–5:20
and was used for wording and verse starts.

## Leaves and what is on them

- **822** (p. 750, verso; running head *ESAIAS.* / *Cap. 4. 5.*, not in the vote): col. 0: *CAPVT IIII.* (`\c 4`,
  row 256) and its italic summary (*Vrbis excidium. Seruandorum paucitas. Piorum consolatio. Christi aduentus.
  Ecclesiæ liberatio propinqua.*, not in the vote), 4:1 *EO tempore* – 4:6 *pluuias.*, a rule, *CAPVT V.* (`\c 5`, row
  278) and its summary (*Vineæ et Iudæorum comparatio. … Babylonii de Iudæis triumphantes.*, not in the vote), 5:1
  *VOlo* – 5:9 *vt proteratur, eamque in tantam*. Col. 1: 5:9 *redigam* – 5:21 *et in amarum*, catchword *dulce*. No
  footnotes, no signature. Col. 1's margin numerals are lost (the scan is cut at the gutter, 1680 px).
- **823** (p. 751, recto; running head *Cap. 5. 6.* / *ESAIAS.*): col. 0: 5:21 *dulce mutant* – 5:30 *obscuretur.*, a
  rule, *CAPVT VI.* (`\c 6`, row 396) and its summary (*Esaiæ visum. Peccati cognitio. Absolutio culparum, vatis
  munus. Excidium Iudæorum.*, not in the vote), 6:1 *QVo anno* – *Domi-*. Col. 1: 6:1 *num vidi* – 6:13 *semen
  sanctum.*, catchword *CAPVT*. Footnotes *c) d) e) f)* in three lines across the page foot. Col. 0's numerals are
  in the gutter (fragments only); col. 1's are legible at the right.
- **824** (p. 752, verso; running head *ESAIAS.* / *Cap. 7.*): col. 0: *CAPVT VII.* (`\c 7`, row 439) and its summary
  (*Vrbis Iudæorum obsidio. Ad regem Esaias. Christus venturus. Assyriorum in Iudæos impetus. Calamitates non
  remotæ.*, not in the vote), 7:1 *TEmporibus* – 7:13 *Dauididæ: Pa-*. Col. 1: 7:13 *rumne* – 7:24 *rantur.*,
  catchword *CAPVT*. Footnotes *g) h) i) k) l)* in three lines across the page foot, not in the vote. Col. 1's
  numerals are lost to the scan (gutter).

**The vote's leaf 823 was scrambled**: rows 357–364 (col. 1's first eight lines) stand among col. 0's; rows 367 and
368 each join a col. 0 line with a col. 1 line (*nis abibit: qui armipotentis Iouæ* + *postibus, totaque æde
repleta fumo,*; *repudiauerint legem, et Sancti Isra-* + *ego ita dixi: hei mihi, perii, qui*); rows 397 and 399 join
6:1's first two lines with col. 1's last two (*foliis habent statum: sic istius ter-*, *ræ status erit semen
sanctum.*), and rows 398 and 400 repeat 6:1's two lines clean. I kept 367, 368 as the col. 0 lines and added the col.
1 halves as `+ 823 1 906–907`; kept 398, 400 as 6:1's col. 0 lines and rewrote 397, 399 as col. 1's last two lines
(`823 1 60–61`); moved 357–364 to col. 1 in page order. Col. 0's rows 367–401 relabelled with their page line
numbers (15–47; the vote had 26, 27, 62–95). Rows 402–404 (the footnotes) moved after col. 1.

## Verse numbers

Margins: 822 (verso) col. 0's numerals at the left (outer edge, legible), col. 1's at the right (gutter, cut off);
823 (recto) col. 0's at the left (gutter, fragments only), col. 1's at the right (legible); 824 (verso) col. 0's
legible at the left, col. 1's lost. The numerals stand on the line where the verse begins; within a line, the start
is after a stop and a wide space, but justification makes wide spaces elsewhere too (4:5's line *fumumque,  no-*).
The vote's numbers were wrong or missing in many places (e.g. its `#4 id est` (7:5); no 6:2, 6:5, 6:9, 6:11, 6:13;
7:14–24 almost all missing): every `#N` placed again. Where numerals are lost (822 col. 1, 823 col. 0, 824 col. 1)
they were placed by sense, 1750's margins (legible for nearly all) and, for ch. 4–5, Wikisource; all agree.

- **Ch. 4** (1738 numbers 6; = KJV 4:2–6, KJV 4:1 being 1738's 3:24–25): **1** *EO tempore* (257), **2** *videlicet*
  (260), **3** *ii sancti* (262), **4** *creabitque* (268), **5** *nubem* (270), **6** *sitque* (273).
  **3**: the numeral stands beside *perfuerint, ii sancti dicentur,  vi-*, with a wide space before *vi-*; Wikisource
  starts 3 at *ii sancti*, and the KJV's v. 3 ("shall be called holy") is there in sense; I followed it. Please look
  (the alternative is *videlicet omnes*).
  **Against the KJV:** 1 = KJV 2a; 2 (*videlicet elapsi … superfuerint*) = KJV 2b–3a; 3 (*ii sancti … ardoris*) =
  KJV 3b–4; 4 = KJV 5a; 5 (*nubem … nobilitatem*) = KJV 5b; 6 = KJV 6.
- **Ch. 5** (30, as the KJV, divided differently): **1** *VOlo* (279), **2** *Habebat* (281), **3** *in eaque* (284),
  **4** *et ecce* (286), **5** *Nunc* (288), **6** *Cur* (291), **7** *Itaque* (293), **8** *eius sepem* (295), **9**
  *eamque* (+822 0 900), **10** *tum* (299), **11** *Iam* (301), **12** *Væ, qui domos* (306), **13** *Faxo* (310),
  **14** *Nam* (313), **15** *Væ, qui mane* (316), **16** *Quamobrem* (322), **17** *Itaque* (325), **18**
  *demissisque* (330), **19** *Tum agni* (335), **20** *Væ, qui scelera* (337), **21** *Væ, qui malum* (343), **22**
  *Væ, qui sibi* (348), **23** *Væ,qui ad potandum* (350), **24** *Quamobrem* (354), **25** *Hac* (369), **26** *Tum
  signum* (376), **27** *nemo* (381), **28** *Erunt* (385), **29** *iam fremitus* (388), **30** *Sic illi* (391).
  10–21 (822 col. 1) placed by sense, 1750's margins and Wikisource (18–21 partly visible at the cut); 22–30 (823
  col. 0) by 1750 and the gutter fragments beside rows 348, 350, 354, 369, 376, 381.
  **Against the KJV:** 1 = KJV 1a; 2 = 1b–2a (*Habebat … conseuit*); 3 = 2b (tower, winepress); 4 = 2c; 5 = 3–4a; 6 =
  4b; 7 = 5a; 8 = 5b; 9 = 6a; 10 = 6b; 11 = 7; 12 = 8; 13 = 9; 14 = 10; 15 = 11–12; 16 = 13; 17 = 14; 18 = 15–16; 19 =
  17; 20 = 18–19; 21 = 20; 22 = 21; 23 = 22–23; 24–25 = 24–25; 26 = 26–27a (*ita vt nullus … impingat*); 27 = 27b;
  28–30 = 28–30.
- **Ch. 6** (13, as the KJV): **1** *QVo* (398), **2** *adstantibus* (358), **3** *SANCTVS* (363), **4** *Ad huius*
  (405), **5** *hei mihi* (+823 1 907), **6** *Tum* (411), **7** *simulatque* (415), **8** *Hic* (418), **9** *Atque
  ille* (421), **10** *Oblima* (424), **11** *Atque ego* (429), **12** *Quumque* (435), **13** *sic istius* (397).
  All numerals legible (col. 1, right). Placed by the wide space: **5** at *hei mihi* (after *ego ita dixi:*, the
  line's start, which closes Castellio's period of v. 4); **9** at *Atque ille: i* (the wide space is before *Atque*;
  1750's numeral is beside the same line); **11** at *Atque ego*. Please look at 9 (*Atque* or *i*).
  **Against the KJV:** 1–3 = KJV 1–3; 4 = 4 + 5a (*ego ita dixi*); 5 = 5b; 6 = 6–7a; 7 = 7b; 8–10 = 8–10; 11 = 11–12;
  12 = 13a; 13 = 13b.
- **Ch. 7** (24; the KJV 25): **1** *TEmporibus* (440), **2** *Postquam* (446), **3** *Et Ioua* (451), **4** *cura*
  (456), **5** *id est* (459), **6** *statuentes* (463), **7** *Sic dicit* (466), **8** *nam* (468), **9** *quorum*
  (472), **10** *Quod si* (474), **11** *idque* (478), **12** *Hic quum* (479), **13** *audite* (481), **14** *Ergo*
  (485), **15** *qui butyro* (488), **16** *Prius* (491), **17** *Inuehet* (494), **18** *Ac tum* (499), **19** *quæ
  venient* (502), **20** *Tum radet* (505), **21** *atque ita* (510), **22** *Itaque tum* (516), **23** *adeo vt*
  (519), **24** *adeoque tota* (521). 1–13 legible (col. 0); 14–24 lost to the scan, placed by 1750's margins and the
  wide spaces. **19**: 1750's numeral is beside *Assyria, quæ venient, et omnes*; the wide space is before *quæ*,
  where the KJV's v. 19 ("And they shall come") begins: put there.
  **Against the KJV:** 1–3 = 1–3; 4 = 4a; 5 (*id est, propter iram … moliantur*) = 4b–5; 6–8 = 6–8; 9 = 9a; 10 (*Quod
  si non creditis … a Ioua Deo tuo*) = 9b–11a; 11 = 11b; 12–20 = 12–20; 21 = 21–22; 22 = 23; 23 = 24; 24 = 25.

## Letters lost in the gutter or to the scan

- 822 col. 1: line ends whole; only the numerals are lost. 823 col. 0: first letters close to the gutter but
  legible. 824: none. Footnote *c)* on 823: its letter is in the gutter (only `)` shows); *c* from the call (row 383)
  and the sequence (821 ended *a) b)*).

## Misprints and odd forms kept as printed

- Row 286 ***quum, vuas*** (5:4): a comma after *quum* (2×); 1750 *quum vuas*. Row 287 ***edituram, speraret,edidit***:
  both commas as printed, the second set tight.
- Tight commas kept: 288 *Nunc,Hierosolymitani* and *Iudæi,iu-*, 308 *vt,nul-*, 350 *Væ,qui*, 443
  *Phacea,Romeliæ filius,Israelitarum*, 484 *negotium,nisi*, 509 *pilos,etiam-*; note *e)* *Nabuchudonosor,qui* and
  *Iothamo,sub*. Words set tight written with their space: note *e)* *abduxit Nabuchudonosor*, *qui Sedecias*.
- Row 302 ***israelitica*** (5:7) lower-case, as printed (1750 the same). Row 368 *Sancti Isra-* with a capital, row
  342 *sancti Israelitarum* without: as printed.
- Row 265 ***Sioniarum*** (4:4; the vote and Wikisource *Sionarum*, 1750 *Sioniarum*): the page has the *i*.
- Row 266 ***cædes*** (the vote *cedes*). Row 370 ***caussa*** (printed *causſa*). Rows 352–353 ***sontes***,
  ***insontibus*** (long s, 3×); row 351 ***funden-*** and row 357 ***fanum*** (f, the bar across both sides, 3×).
- Row 315 ***reddent*** (5:10): 1738 and 1750 *reddent*; Wikisource *reddunt*.
- Row 310 ***habeatis.***: the stop is blotted into the *s* (3×); read as a full stop (capital *Faxo* follows).
- Row 304 *a quibus*: no accent (3×; 1750 *à*).
- Rows 475, 477 *(vt estis increduli,)*, *adloquens,)*: commas inside the brackets, as printed.
- Note *i)* ends with a comma (*reddent,*) and note *l)* with a comma (*metu,*): both clear at 3×; kept.
- Note *f)*: *superest·adhuc*, a raised dot between the words (a stray mark, not a stop): written *superest adhuc*.
- Note *e)* ***hæc***: the vowel is blotted and wide, read as *æ* at 5× (*hac*?). Please look.

## Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 257 ***EO*** (E over
three lines, then a capital *O*), row 279 ***VOlo***, row 398 ***QVo***, row 440 ***TEmporibus***, each over three
lines with the next letter a capital.

## Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **c)** (823; call in col. 0, row 383, before ***cuius*** (*nemo, cuius aut laterum balteus soluatur*), 5:27):
  `% c) quem res vlla remoretur.` Vote row 402 (which ran *c)*, *d)* and the start of *e)* together): written as *c)*
  alone, `823 1 900`.
- **d)** (823; call in col. 1, row 420, before ***nobis*** (*quis nobis ibit?*), 6:8): `% d) erit noster nuntius.`
  Added `+ 823 1 901`.
- **e)** (823; call in col. 1, row 436, before ***denarius*** (*in ea denarius numerus*), 6:12): `% e) decem reges:
  nam sub Sedecia captiuos abduxit Nabuchudonosor,qui Sedecias fuit decimus a Iothamo,sub quo hæc dicit vates.`
  Vote row 403 (the note's middle line) written as the whole note, `823 1 902`.
- **f)** (823; call in col. 1, row 397, before ***habent*** (*foliis habent statum*), 6:13): `% f) non plane
  perierunt, sed superest adhuc eis vita.` Vote row 404 (the end of *e)* and *f)*): written as *f)* alone, `823 1 903`.
- **g)** (824; call in col. 0, row 470, before ***sexagintaquinque***, 7:8): `% g) videlicet ab Amoso prædictis, Am.
  5.` Added `+ 824 1 900`.
- **h)** (824; call in col. 0, row 482, before ***Dauididæ***, 7:13): `% h) Hierosolymitani.` Added `+ 824 1 901`.
- **i)** (824; call in col. 1, row 500, before ***muscas***, 7:18): `% i) hostes acerrimos et infestissimos, qui
  omnia occupabunt et infesta reddent,` Added `+ 824 1 902`.
- **k)** (824; call in col. 1, row 506, before ***conductitia*** (*conductitia nouacula*), 7:20): `% k) vide
  Ezechielem 29. ad finem.` Added `+ 824 1 903`.
- **l)** (824; call in col. 1, row 520, before ***cum*** (*vt eo cum sagittis*), 7:24): `% l) scilicet ferarum
  metu,` Added `+ 824 1 904`.

The letters run *c) d) e) f)* (823), *g) h) i) k) l)* (824): no *j*; 822 has none.

## G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: row 260 ***\*videlicet*** (4:2; beside the margin's 2), row 423
  ***\*audite*** (6:9), row 474 ***\*Quod si*** (7:10), row 482 ***\*Pa-*** (*Parumne*, 7:13). The vote's other `*`
  (rows 257, 281, 436) are OCR noise.

## Rows lost, added, removed

- **Removed**: none (no running head or summary rows in the vote here).
- **Added (13)**: `+ 822 0 900` col. 0's last line (*vt proteratur, eamque in tantam*, 5:8–9, lost by the vote); `+
  822 1 900` catchword *dulce*; `+ 823 1 905` col. 1's line *CVIVS GLORIA PLENVS EST* (6:3, lost by the vote); `+ 823
  1 906–907` the col.-1 halves of rows 367, 368; `+ 823 1 901` note *d)*; `+ 823 1 904` catchword *CAPVT*; `+ 824 1
  900–904` notes *g) h) i) k) l)*; `+ 824 1 905` catchword *CAPVT*.
- **Moved / relabelled**: 357–364 to col. 1 (page order); 397, 399 rewritten as col. 1's last two lines (`823 1
  60–61`); 402–404 → `823 1 900, 902, 903`; 367–401 relabelled with their page line numbers.
- Each column's lines counted against the page: 822 col. 0 43 text lines (besides two headings), col. 1 51; 823
  col. 0 43, col. 1 47; 824 col. 0 43, col. 1 45.

## Wording doubts (1738 against 1750 and Wikisource)

1. **5:10 (row 315)** 1738 and 1750 *reddent*; Wikisource *reddunt*. Kept *reddent*.
2. **5:11 (row 317)** *et statim a diluculo*: the vote lost *statim*; the page, 1750 and Wikisource have it.
3. **7:12 (row 480)** *se signum petiturum*: the vote had *periturum*; the page and 1750 *petiturum*.
4. **4:4 (row 265)** *Sioniarum* (1738, 1750) against Wikisource *Sionarum*.
5. Stops only: 4:2 *ac, qui* (1750, Wikisource *ac qui*); 5:4 *quum, vuas* (1750 *quum vuas*); 7:10 *increduli,)*
   (1750 no comma).

Otherwise 1738, 1750 and Wikisource agree in wording on these leaves (OCR noise aside).

## Omission check (against the BSB/KJV)

Each verse read against the KJV: every clause of KJV 4:2–6, 5:1–30, 6:1–13 and 7:1–25 is present in my reading. The
vote's losses restored: col. 0's last line on 822 (5:8–9 *vt proteratur, eamque in tantam*), *CVIVS GLORIA PLENVS
EST* (6:3), *statim* (5:11), *negotium* (7:13, row 484), *vineæ* (5:5, row 291; the vote repeated *meæ*), and the two
col.-1 lines of 6:4–5 the vote ran into col. 0's rows.

## Uncertain readings for Claude to check on the page

1. 4:3 (row 262): verse start at *ii sancti* (Wikisource; my choice) or *videlicet omnes* (the wide space).
2. 6:9 (row 421): at *Atque ille* (wide space; my choice) or *i nuntiatum*; likewise 6:5 at *hei mihi* rather than
   *ego ita dixi*, 7:19 at *quæ venient* rather than *et omnes*.
3. Note *e)* on 823: *hæc* or *hac* (blotted).
4. Row 310 *habeatis.* (stop blotted into the *s*).
5. 822 col. 1's, 823 col. 0's and 824 col. 1's numerals are lost or fragmentary; placed by sense with 1750.

## Summary

285 rows written: all 272 of the vote's rows in my range, plus 13 added. 218 rows changed in text from the vote (and
38 relabelled or moved). None removed. 13 added (6 footnotes: *d)* on 823, *g) h) i) k) l)* on 824; 3 catchwords
*dulce*, *CAPVT*, *CAPVT*; 4 text lines: 822 col. 0's last, *CVIVS GLORIA PLENVS EST*, and two col.-1 halves split
from rows 367–368). Chapters: `\c 4`, `\c 5`, `\c 6`, `\c 7` kept where the page's *CAPVT* stands; *CAPVT VIII.* is
on 825 (the catchword *CAPVT* on 824).

---

# Reader 03: rows 528–616 (Isaiah 8:1 *TVm mihi* – 9:2 *… videant,*, catchword *et te-*), leaf 825

Read on the whole page `1738-page-0825.jpg`: at half size for the layout, then each column in bands of about eight
lines at 1.3–1.6×, the chapter's last stop and the footnotes at 1.6–3×. 1750 (`sources/archive/1750/text.txt` lines
106295–106410) is line-for-line with 1738 on this leaf and was used for col. 0's lost margin numerals.

## Leaf and what is on it

- **825** (p. 753, recto; running head *Cap. 8. 9.* / *ESAIAS.*, not in the vote). Col. 0: *CAPVT VIII.* (`\c 8`, row
  528) and its italic summary (*In Iudæos Assyrii: istorum calamitas. … verum ad Iouam confugiendum.*, not in the
  vote), 8:1 *TVm mihi* – 8:12 *… dicit: neue*. Col. 1: 8:12 *eius metu* – 8:22 *caliginem.*, a rule, *CAPVT IX.*
  (`\c 9`, row 606) and its summary (*Gentium religio, euangelium, lætitia. …*, not in the vote), 9:1 *QVamquam* –
  9:2 *videant,*; catchword *et te-* (row 616). Footnotes *a) b)* in two lines across the page foot; signature
  *Bbb* centred below them.
- The gutter is at col. 0's left: col. 0's margin numerals are lost and the first letter of most lines is cut or
  gone (rows 532, 533, 534, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 550, 551,
  552, 553, 554, 555, 556, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571: e.g. *lo:*,
  *tem:*, *filium*, *tur.*, *cutus*, *quoniam*, *Dominus*, *collum*, *docuit*, *iurationem*, *lus*). Each restored
  from the visible fragment, the sense and 1750 (line-for-line); none is in doubt. Col. 1's numerals legible at the
  right.

## Verse numbers

- **Ch. 8** (22, as the KJV): **1** *TVm* (529), **2** *Itaque* (533), **3** *quæ quum* (536), **4** *fore* (539),
  **5** *Præterea* (544), **6** *quoniam* (546), **7** *propterea* (548), **8** *qui, superatis* (552), **9**
  *Conspirate* (559), **10** *inite* (563), **11** *Sic enim* (566), **12** *ne coniurationem* (569), **13** *sed*
  (573), **14** *Is erit* (575), **15** *impingentque* (579), **16** *Preme* (582), **17** *Ergo* (584), **18**
  *Ecce* (586), **19** *Quod si* (590), **20** *Ad legem* (595), **21** *regionemque* (598), **22** *quum quidem*
  (601). 1–12 (col. 0) lost in the gutter: placed by 1750's margins (all legible there, beside the same lines) and
  the sense. 13–22 legible. The vote lacked 8 and 10–13 and had 9 at *necon-* and 10–12 one late.
  **8** 1750's numeral is beside *omni suo apparatu, qui superatis*; placed at *qui* (KJV 8 "he shall pass through
  Judah"). **10** 1750's numeral beside *gite vos, et profligabimini: inite*; placed at *inite* (KJV 10 "Take counsel
  together"). **3** at *quæ quum* (1750's numeral on that line), not *accessi*.
  **Against the KJV:** 1–2 = 1–2a; 2 (*Itaque … accessi ad vatem*) = 2–3a; 3 (*quæ quum grauida … nominarem*) = 3b;
  4–22 = 4–22.
- **Ch. 9**: **1** *QVamquam* (607), **2** *Nam* (611), both legible. **Against the KJV:** 1738's 9:1 = KJV 9:1a; 9:2
  (*Nam postea mare versus … magnam lucem videant*) = KJV 9:1b–2a; the rest follows on 826.

## Misprints and odd forms kept as printed

- Row 529 *mandauit, vt,* (comma after *vt*, as printed; 1750 the same). Row 540 ***puer is sciret***: the page sets
  *puer is* as two words (the vote *puerisfciret*; 1750 *puer 1$*): kept with the space.
- Row 573 *metuite,aut* and row 614 *erit,ita*: tight commas, kept.
- Row 578 ***israeliticis*** lower-case (1750 *Ifracliticis*, OCR); row 610 ***zabuloniæ*** lower-case (1750 the same).
- Row 535 *Zacha-ria,* then a tiny stray dash before *Barachiæ* (`,-`): a stray mark, not written. Row 536 a stray
  raised mark before *quum*, row 543 a stray vertical mark after *ab*: not written.
- Row 552 *adparatu* (1750 *apparatu*): as printed.
- Row 555 *fluens*: the s is malformed but clear.
- Row 605 *caliginem.*: a round point on the line (3×), full stop.
- Row 607 ***cæcutiet*** (the vote *excutiet*; 1750 *caecutiet*), row 608 ***accidet*** (the vote *accidec*).

## Paragraph indents and drop capitals

No indent on the leaf beyond the chapter openings. Drop capitals: row 529 ***TVm*** (T over three lines), row 607
***QVamquam*** (Q over three lines). Row 607's asterisk stands before the drop capital (see below).

## Footnotes

- **a)** (call in col. 0, row 565, before ***nobis*** (*quoniam a nobis adest Deus*), 8:10): `% a) Hebraice,
  Emmanuel, propter nomen pueri superius positum.` The letter is lost in the gutter (only `)` shows); *a* from the
  call (italic *a* clear in the text).
  Vote row 572 (825/0/99, which ran *a)* and the start of *b)* together): written as *a)* alone and moved to `825 1 900`.
- **b)** (call in col. 1, row 595, before ***mortuos*** (*pro viuis ne mortuos?*), 8:19): `% b) scilicet consulere
  debent.` Added `+ 825 1 901` (its first word on the line with *a)*, its end on the next line under col. 0).
- The letters restart at *a)* on 825 (824 ended *l)*): the call in the text is clearly *a*, the second *b*.
  Note *a)*: *nomen* is printed blotted (*nomeu*?), *superius* blotted: read by sense, worth a glance.

## G./L./H. marks and asterisks

- No *G.*, *L.*, *H.* marks.
- Asterisks taken out (no note): row 533 *Itaque,\* adhibitis* (before ***adhibitis***, 8:2), row 566 ***\*Sic enim***
  (8:11), row 607 before the drop capital ***QVamquam*** (9:1).

## Rows lost, added, removed

- **Removed**: none.
- **Added (2)**: `+ 825 1 901` note *b)*; `+ 825 1 903` the signature *Bbb*.
- **Moved / rewritten**: row 572 (footnote line, 825/0/99) → `825 1 900`, note *a)* only; row 616 (*et te.*, the
  vote's text line 98) is the catchword: written `% et te-` and moved after the footnotes (`825 1 902`).
- Lines counted against the page: col. 0 43 text lines (after heading and summary), col. 1 54 (incl. 9:1–2's nine).

## Wording doubts

None beyond OCR noise: 1738 and 1750 agree in wording on the whole leaf (checked line by line), including
*cæcutiet*, *puer is*, *adparatu*/*apparatu* (spelling only).

## Omission check (against the KJV)

Every clause of KJV 8:1–22 and 9:1–2a is in the reading. The vote's losses restored: *cæcutiet* (9:1), and the
vote's garbles (*abj*, *ni pater* → *mi pater*, *ii vobis* → *si vobis*).

## Uncertain readings for Claude to check

1. Col. 0's verse starts 1–12 (gutter): placed by 1750; esp. 8 at *qui* and 3 at *quæ quum*.
2. Note *a)*'s letter (lost in the gutter) and its blotted *nomen*, *superius*.
3. Row 540 *puer is* (two words on the page).

## Summary

91 rows written: all 89 of the vote's rows in range, plus 2 added (note *b)*, signature *Bbb*). About 75 rows changed
in text from the vote; 2 moved/rewritten as `%` rows (572, 616). None removed. `\c 8`, `\c 9` kept where the page's
*CAPVT* stands.

---

# Reader 04: rows 617–710 (Isaiah 9:2 *et tetræ noctis* – 10:6 *… man-*, catchword *dabo*), leaf 826

## Leaf 826 (page 754, verso)

- Running head *754 ESAIAS. Cap. 9. 10.*; col. 0 opens *et tetræ noctis* (continuing 825's catchword *et te-*);
  col. 1 ends *populum, (cui infensus sum,) man-*, catchword *dabo* below it. No signature on this page.
- Col. 0's margin (left) is clear. **Col. 1's margin (right) is cut off by the page crop**: no numeral is visible
  there. Col. 1's verse starts are placed by sense, the wide spaces in the line and the sequence, checked against
  1750's margin (1750's text, `sources/archive/1750/text.txt` ~106485–106560, is set line for line as 1738 here).
- *CAPVT X.* and its italic summary (*In legislatores Deus. … plaga.*) are not text: the vote had already taken them
  off (only the `\c 10` row, 691).

## Verse numbers

**Chapter 9** (1738 has 20 verses; KJV 21). Margin, col. 0: 3 beside *adfulgeat lux,* (start *te gentem*, after a
wide space), 4 *Nam eorum*, 5 *Quumque*, 6 *Nam puer*, 7 *ad principatus*, 8 *Rem mittet*, 9 *lateritia*,
10 *Enimuero*, 11 beside *Syri,* (start *a tergo Palæstini*, after a wide space after *Syri,*), 12 *Et quia non*,
13 *Caput senes*, 14 *Quoniam istius*. Col. 1 (margin lost; by sense, wide spaces and 1750): 15 *quandoquidem*,
16 *ne sic quidem pacata* (1750's 16 beside the line *que ore … loquuntur, ne*; the vote had #16 at the line's start
*que*, mid-word *omnes-que*: moved), 17 *Nam ardens*, 18 *vt ea*, 19 *vt dextra*, 20 *Manassensi*.
- Against the KJV: 1738's 8 holds KJV 8–9 (*quam sciet vniuersus …*); 1738's 9 = KJV 10; 10 = KJV 11 + 12a
  (*vt a fronte Syri*); 11 = KJV 12b; 12 = KJV 13–14; 13 = KJV 15; 14 = KJV 16–17a; 15 = KJV 17b; 16 = KJV 17c;
  17–20 = KJV 18–21.

**Chapter 10**: drop capital V (*VAe,*), three lines deep. Vote placed #2 at *Quid vero*, #3 *Aut vbi*, #4 *quem ego*:
**changed** (margin lost) to #2 *ad tenuium euertendas* (KJV 10:2), #3 *Quid vero*, #4 *Aut vbi*, #5 *O Assyrie*,
#6 *quem ego*, as 1750's margin and the KJV have them (1750: 2 beside *facinorosa, ad tenuium euer-*, 3 *Quid vero*,
4 *Aut vbi*, 5 *O Assyrie*, 6 *quem ego*). 1738 = KJV here.

## Readings (vote → page)

Corrected throughout: *Ioua/Iouæ* capital I as printed (vote *ioua*); long s read as s (*sicut, solet, suis, sunt,
succisæ, sedata, securus, sic, absu-, sui*); *&* forms; garbles: *l.ctuia* → *lætitia*, *ficut inmesfi-* → *sicut in
messi-*, *bu> gatideri* → *bus gauderi*, *vestiumqueinfanguine* → *vestiumque in sanguine*, *ilagrantis* →
*flagrantis*, *seterni-* → *æterni-*, *aiupliricationem* → *amplificationem*, *eronem* → *omnem*, *fhfant* →
*ctitant*, *latentia* → **lateritia**, *froiuc* → *fronte*, *funtdeeepto-* → *sunt decepto-*, *marium* → *manum*,
*sementes* → **famentes** (f: crossbar both sides, zoomed; = hungry), *fui* → *sui*, *Ephrai mi te* → *Ephraimita*,
*didtant* → *dictant*, *mitrata* → *mittam*, *cassique* → *cæsique*, *pce-* → *pœ-*, *caussas* printed *causſas*.
Line 646 is *ctitant:* (end of *di-ctitant*). 618's *3* and 622's *4*, 669's margin junk, removed from the text.

## Footnotes, marks

- **c)** *quum Madianitæ a Gedeone victi sunt,* (row 667, the vote's 826/0/54; moved after col. 1 as `826 1 901`).
  Its call, a small italic *c*, stands in 625 *vt c) die Madianitarum*: taken out. The letter is **c**, not a: the
  letters run on from 825's *a) b)* (they do not restart on this leaf). The note ends in a mark with a curved tail
  below the line: read as a comma (*sunt,*), uncertain.
- No G./L./H. marks; no asterisks.

## Rows lost, added, removed

- Removed: 668 (`826 1 3 Cap. 9. tdi`, the running head).
- Added: `+ 826 1 900` *num.* (9:20's last line, lost by the vote between 690 and `\c 10`); `+ 826 1 902` catchword
  `% dabo` (leaf 827's first line *labo, vt spolia* is *dabo*'s continuation; its own reader should take it).

## Indents

None inside the chapters. Chapter 10 opens with a three-line drop capital (692–694 set beside it).

## Wording doubts

- 701 *Aut vbi vestram* then a mark at the cut right edge (vote: *vestram,*): too far from the word for a comma,
  read as the tip of the cut margin numeral 4; 1750 has no comma. Written without comma; **check**.
- 1750 matches 1738 in wording on this leaf (*lateritia, famentes, caussas* (1750 *caufas*), *cæsique*).

## Omission check

Every KJV verse 9:2b–10:6a is present (see mapping above); no clause missing against the BSB.

## Summary

95 rows written: the 94 of the vote's range less 1 removed (668), plus 2 added (900 *num.*, 902 *dabo*). 68 rows
changed from the vote (text, verse marks or place).

---

# Reader 05: rows 711–997 (Isaiah 10:6 *dabo* – 14:6 *irate*, catchword *genti-*), leaves 827–829

Every row was read on the whole page images (`1738-page-0827/0828/0829.jpg`), each column cut into bands of eight to
nine lines at 1.4–1.8× with ffmpeg, and doubtful letters, stops, footnote calls, footnotes and the margin numerals
zoomed at 2.5–4×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` ~106550–106900) is set
line for line as 1738 through 827–828 (not on 829 col. 0's first lines); I used it for the verse numbers in margins the
scan cuts off, and as a check on wording. 1750's OCR has none of the footnotes.

## Leaves and what is on them

- **827** (p. 755, recto; head *Cap. 10.*, the vote's row 711 `Jap. io.`, removed). Col. 0: rows 712–758 (10:6 *dabo,
  vt spolia* – 10:18 *segetis no-*), continuing 826's catchword *dabo*. Col. 1: rows 763–809 (*bilitatem* – 10:33
  *Verum Dominus Ioua*), then signature and catchword *Bbb 2 armi-* (row 810, made a `%` row). Footnotes *d)–k)* in four
  lines across the page foot (the vote's rows 759–762, labelled col. 0 lines 99–102): split into seven `%` rows and
  moved after col. 1 (`827 1 900–906`). **Col. 0's margin (the gutter, left) is cut off by the scan, with the first
  letter or two of most lines** (below).
- **828** (p. 756, verso; head *756 ESAIAS. Cap. 11. 12.*, the vote's row 856 `Cap. ii. i».`, removed). Col. 0: rows
  811–815 (10:33 *armipotens* – 10:34 *generose cadat.*), a rule, *CAPVT XI.* (`\c 11`, row 816) and its summary
  (*Christi aduentus, origo, stirps, regnum, virtus. Gentium gratia. Euangelium, concionatores.*, not in the vote), then
  rows 817–855 (11:1 *EXsistet* – 11:11 *Hematha, et*). Col. 1: rows 857–879 (11:11 *marinis insulis* – 11:16 *sunt.*), a
  rule, *CAPVT XII.* (`\c 12`, row 880) and its summary (*Piorum gratiarum actio ad Iouam. In fideles clementia per
  Christum.*, not in the vote), rows 881–901 (12:1 *ATque* – 12:6 *stus Israelitarum.*), a rule, *CAPVT XIII.* (`\c 13`,
  row 902) and its summary (*Per Medos victores Babylon diripienda.*, not in the vote), then the catchword *In* (added,
  `828 1 903`). Footnotes *l) m) n)* in one line across the page foot, **cut through the middle by the bottom edge of
  the scan** (below); added as `828 1 900–902`. Col. 1's margin (the gutter, right) is cut off: only fragments of 12:2–6's
  numerals show.
- **829** (p. 757, recto; head *Cap. 13. 14.*, not in the vote). Col. 0: rows 903–953 (13:1 *In Babylonem* – 13:17
  *elidentur,*), the vote's row 924 (*eius dies.*) taken out (it is col. 1's line 73) and row 934 (`Ms`, a stray) removed.
  Col. 1: rows 956–975 (13:17 *et domus* – 13:22 *protraheretur*), 924 *eius dies.* (moved here), a rule, *CAPVT XIIII.*
  (`\c 14`, row 976) and its summary (*Iudæorum absolutio. In patriam reditus. Regis Babyloniorum calamitas, nex. Regiæ
  stirpis cædes. Iusiurandum Iouæ in Senacheribum et Assyrios. In Philistæos Ezechias.*, not in the vote), rows 977–996
  (14:1 *MIserebitur* – 14:6 *irate*), signature and catchword *Bbb 3 genti-* (row 997, made a `%` row). Footnotes *o) p)
  q)* in two lines across the foot (the vote's rows 954–955, labelled col. 0 lines 102–103): split into three `%` rows,
  moved after col. 1 (`829 1 900–902`). Col. 0's margin (gutter) is mostly cut off: fragments of 8–17 show.

**Chapter rows.** `\c 11` (816), `\c 12` (880), `\c 13` (902, on 828 col. 1, its text beginning on 829) and `\c 14` (976)
each stand where the page's *CAPVT* stands; all kept.

## Verse numbers

Margins: on the rectos (827, 829) col. 0's numerals are in the gutter (left), col. 1's at the right (outer edge, clear);
on the verso 828 col. 0's are at the left (outer edge, clear), col. 1's in the gutter (right, cut). Where visible the
numeral stands beside the line holding the start (827 col. 1, 828 col. 0), on 829 col. 1 sometimes half a line low (3,
4, 5 of ch. 14). The vote's numbers were wrong almost everywhere (it numbered from #5 at 10:7, #26 at 10:34, etc.):
every `#N` was placed again.

- **Ch. 10** (continued; 1738 has 34, as the KJV). **Col. 0 of 827 (7–18): margin lost in the gutter**; placed by sense
  and by 1750's margin (same line breaks): **7** *Quamquam* (714), **8** *Dicet enim* (718), **9** *An non* (720),
  **10** *Quum ego* (723), **11** *quod Samariæ* (726), **12** *Enimuero* (729), **13** *qui quidem* (734, end of
  line), **14** *manuque hac* (740), **15** *Securimne* (745), **16** *quamobrem* (751), **17** *ita vt* (754), **18**
  *eiusque siluæ* (758). **Doubt:** 1750 sets its 11 beside the next line (*eiusque diuis feci, idem scilicet*, 727) and
  its 12 beside *diuerit: puniet* (732), three lines below *Enimuero*; I placed 11 and 12 where the KJV's verses and the
  sense begin (*quod Samariæ* = "as I have done unto Samaria"; *Enimuero postquam* = "Wherefore it shall come to pass").
  If 1738's lost numerals stood as 1750's do, 11 is *idem scilicet* and 12 *puniet*: please decide. Col. 1 (margin
  clear): **19** *eruntque* (765), **20** *Atque ita fiet* (768), **21** *Reliquiæ* (773), **22** *Nam sit licet*
  (775), **23** *Nam stragem* (779), **24** *Quamobrem* (782), **25** *cædet* (785), **26** *Verum perquam* (787),
  **27** *et, elata* (792; see below), **28** *Venit* (796), **29** *Traiecto* (799), **30** *ede vlulatum* (802; see
  below), **31** *Adhuc* (805), **32** *Manum* (807), **33** *Verum Dominus* (809; the numeral half a line low, beside
  the catchword), **34** *et ita siluæ* (828/0, 813; margin clear).
  **Against the KJV:** 1738's 25 *cædet ille quidem te baculo* = KJV 24b; 1738's 26 (*Verum perquam … Orebi rupe,*) =
  KJV 25–26a; 1738's 27 (*et, elata in mare sua virga, eum auferet …* through *corrupto.*) = KJV 26b–27. The 27 stands
  beside row 792 (*et, elata in mare sua virga, eum*), aligned with it; I put the start at the line's head *et,* (the
  clause *elata … virga, eum auferet* = "as his rod was upon the sea, so shall he lift it up"); the vote had it at *eum*.
  The 30 stands beside row 802 (*ede vlulatum puella Gallima: at-*): placed at *ede* (= KJV 30 "Lift up thy voice"; the
  line's start), though a wide space stands before *at-*; the vote had *at-*. Otherwise 1738 = KJV.
- **Ch. 11** (16 verses, as the KJV). Col. 0 margin clear: **1** *EXsistet* (817), **2** *in quo* (819), **3** *per
  quem* (823), **4** *Sed terrarum* (826), **5** *habens* (831), **6** *Itaque* (833), **7** *et vacca* (836, end of
  line), **8** *et lu-det* (839: the 8 beside *more boum palea vescetur, et lu-*), **9** *Nusquam* (843), **10** *Atque
  illo* (847), **11** *Atque illo* (850). **Col. 1 (828) margin lost in the gutter**, placed by 1750's margin (same line
  breaks) and the vote's rows: **12** *Elatoque* (857), **13** *neque Ephraimitæ* (864), **14** *Idumæis* (868), **15**
  *Itemque* (870), **16** *peruadendum* (874).
  **Against the KJV:** 1738's 7 begins at *et vacca* (KJV 7) and holds *et leo more boum palea vescetur*; 1738's 8 =
  KJV 8 (*et ludet*). 1738's 12 = KJV 12–13a (*Ac facesset … neque Iudæo æmulabitur Ephraimita*); 13 (*neque
  Ephraimitæ aduersabitur Iudæus, quin statim in Palæstinorum …*) = KJV 13b–14a; 14 (*Idumæis et Moabitis*) = KJV 14b;
  15 = KJV 15 less its end; 16 (*peruadendum etiam calceatis, quo via sit …*) = KJV 15c ("make men go over dryshod") +
  16. These rest on 1750; 1738's own numerals are not visible.
- **Ch. 12** (6, as the KJV). Col. 1 gutter, fragments: **1** *ATque* (881), **2** *Quum* (884), **3** *Et aquam* (891),
  **4** *agite* (893), **5** *Can-tate* (896), **6** *Exclama* (899). The 4 stands beside *dicetis: agite Iouæ gratias:
  hu-* (893): I put it at *agite* (after the colon and a wide space); the vote had *hu-ius*. **Against the KJV:** KJV 4
  begins at *atque ita tum dicetis* (892); 1738 puts it in the next line. Please check (*agite* or *hu-ius*).
- **Ch. 13** (22, as the KJV, but numbered differently inside). 13:1 *In Babylonem oraculum, quod e-/didit Esaias,
  Amosi filius.* is text (the superscription, with a hanging indent: row 904 indented), then the drop capital *IN*
  (13:2). Col. 0 (829) gutter: numerals 1–7 lost, fragments of 8–17 visible (8 *Itaque* 922, 9 *cruciatibusque* 925,
  10 *Aduentat* 928, 11 *adeo* 932, 12 *Animad-* 936, 13 *et arrogan-* 938, 14 *Quin* 942, 15 *Ac quasi* 946, 16
  *Quisquis* 950, 17 *Eorum* 952). 1–7 by 1750's margin (line breaks the same from 13:2 on) and sense: **1** *In
  Babylonem* (903), **2** *IN edito* (905), **3** *Ego meis* (908), **4** *Tu-multuosus* (911), **5** *so-nus
  strepentium* (913, end of line), **6** *Veniunt* (916), **7** *Eiula-te* (919). Col. 1 clear: **18** *Ego in eos*
  (957), **19** *pueros* (960), **20** *Numquam* (966), **21** *ibi sal-tabunt* (971), **22** *cantabunt* (972).
  **Against the KJV** (1738 runs one ahead from 4 to 19): 1738's 4 *Tumultuosus … populi* = KJV 4a, 5 *sonus
  strepentium regnorum … copias* = KJV 4b; 6–12 = KJV 5–11a; 13 (*et arrogantium fastum … ophirio præponantur auro*) =
  KJV 11b–12; 14–18 = KJV 13–17; 19 (*pueros arcubus … ruina est*) = KJV 18–19; 20 = KJV 20; 21 (*ibi saltabunt
  satyri*) = KJV 21b (KJV 21 begins at *sed et cubabunt*, row 969); 22 = KJV 22. In detail: 1738's 8 *Itaque omnes …
  remollescent* = KJV 7, 9 *cruciatibusque …* = KJV 8, 10 *Aduentat* = KJV 9, 11 *adeo vt* = KJV 10.
- **Ch. 14** (to 6). Col. 1 clear: **1** *MIserebitur* (977), **2** *arcessitosque* (982), **3** *Itaque* (987; the 3
  half a line low), **4** *qui fit, vt cesset* (992; the 4 half a line low, between 992 and 993), **5** *Fregit* (993),
  **6** *qui populos* (995). **Against the KJV:** KJV 4 begins at *vteris in babylonium regem* (990); 1738's 4 begins
  with the taunt itself (*qui fit, vt cesset exactor?*).

## Letters lost in the gutter or to the paper

- **827 col. 0**: the gutter takes the first letter (sometimes part of the second) of nearly every line: *d*abo, *q*ue,
  *l*utum, *i*pse, *s*ic, *p*aucas, *h*abebit, *n*onne, *A*n, *C*harcami, *A*rphado, *m*asco, *r*egnis, *m*ulacris,
  *a*mque, *e*iusque, *H*ierosolymæ, *f*aciam, *m*inus, *S*ionem, *d*iuerit, *a*nimi, *q*ue, *q*uidem, *v*iribus,
  *p*rudentia, *l*orum (twice), *r*iperem, *d*eturbaui, *c*tus, *o*ua, *n*ullo, *t*ridente, *r*iari, *a*ut, *q*ui,
  *c*ulus, *v*irgam, *q*uamobrem, *u*a, *c*iem, *i*ncendii, *I*sraelitarum, *g*ustus, *m*et. Each word written whole by
  the sense and 1750 (*virgulta*, 757, shows whole). Lowercase *quamobrem* (751) after *attollat?*, as 1750.
- **829 col. 0**: the same: *I*n (903), *c*ipum, *a*d (twice), *d*e, *m*ultuosus, *n*us (twice), *b*us, *r*ecenset,
  *e*x, *I*oua, *m*nem, *t*e, *a*duentans, *I*taque, *r*esoluentur, *c*ruciatibusque, *v*exationibus, *t*ium (two
  letters), *n*iti, *e*cce, *a*rdens, *r*edigat, *e*uertat (two), ***et*** *sidera* (933) and ***et*** *in ortu* (935)
  (only a colon-like trace shows; *et* by 1750 and the sense), *n*a, *u*ertamque (two), ***in*** *impiorum* (938, one
  stem of the *n* shows; 1750 *in*), *t*ium, *b*iamque, *c*iens, ***o****phirio* (942: 1750 lower-case *ophirio*; the
  case is not visible), *et* (943, before *cælum*: lost but for a trace; 1750 *et caelum*), *q*ue, *s*æuiente, *i*ras,
  *c*tæ, *u*es, *r*as, *Q*uisquis, *r*it, *c*umbetque, *u*uli. u/v in the lost first letters of line-initial
  word-parts (*uertamque*, *ues*, *uuli*) written u as 1738 prints mid-word (cf. reader 04's *e-/uertendas*).
- Footnote letters lost in the gutter: *d)* (827) and *o)* (829), the call letters in the text being clear.

## Misprints and odd forms kept as printed

- Row 780 ***drm atrocem*** (10:23, *et qui-/drm*): 1738 prints *drm* for *dem* (4×); 1750 *qùi-/dem*.
- Row 803 ***tenpe Laisa*** (10:30, *at-/tenpe*): 1738 prints *tenpe* for *tende* (4×); 1750 *attende*.
- Row 804 ***Mademena*** (vote *Medemena*), row 720 ***Calano***, 721 ***Hemathæ***, 797 *Aiatham*, *Magronem*.
- Row 766 ***reliquæ*** (10:19 *re-/liquæ eius siluæ arbores*), not *reliquiæ* (2.2×), as 1750.
- Row 847 ***isæam stirpem*** (11:10): a lower-case dotted *i* (4×); 1750 *Isaeam* (OCR). Row 818 *Isæi* has a capital.
- Row 899 *Exclama et oua* (12:6), as printed (1750 *oua*). Row 889 *Ia Ioua*. Row 991 *babylonium* lower-case. Row 963
  *chaldaicæ-/que* lower-case. Row 755 *Au-/gustus* capital.
- Row 763 *corpora,*: the comma rides high, at x-height (2.5×). Row 732 *puniet, (vt dignum erit,)* as printed.
- Commas with no space after them, kept: 763 *bilitatem,tum animas,tum*, 774 *tur,reliquiæ*, 784 *pulus,Sionis*, 858
  *vexillo,colliget*, 877 *runt,quemadmodum*, 884 *cohibita,consolatus*, 913 *nus,qualis*.
- Row 826 *auditu.* a full stop (4×; a faint speck after it). Row 863 *rii,* a comma, not a semicolon (4×). Row 995
  *dominantium,* a light comma with a tail (4×; the vote had a point).
- Row 930 *in vastitatem*: an ink blot over the *n* (4×), not an asterisk.
- Row 988 *a tuo labo-*: the *u* of *tuo* broken (looks *t ıo*). Row 962 *abstinebunt* with a speck.
- f and long s decided by the crossbar: *sit* (756, 764, 775, 806, 875, 885), *sic*, *sed*, *signifer*, *succendet*,
  *siluæ*, *segetis*, *sua*, *suo*, *sol*, *sese* long s; *fiet* (768, 844), *fit* (992 *qui fit*), *fuit*, *fili-* f.
- Hyphens at line end printed as a raised dot or blotted (789 *armi-*), written as hyphens.

## Paragraph indents and drop capitals

No paragraph indent inside a chapter (each column's left edge checked; on 827 and 829 col. 0 the edge is in the gutter,
but no line starts visibly further in). **Row 904** *didit Esaias, Amosi filius.* is indented (13:1's superscription set
with a hanging indent, as Ecclesiastes 1:1). Drop capitals: **817** *EXsistet* (E over three lines), **881** *ATque* (A
over three lines), **905** *IN edito* (I over three lines), **977** *MIserebitur* (M over three lines).

## Footnotes

Calls are small italic letters before the word; taken out of the rows. Letters run on from 826's *c)*.

- **d)** (827; call in col. 0, row 753, before ***nobilitatem***, 10:16): `% d) nobilem exercitum.`
- **e)** (827): `% e) milites.` **Its call was not found** in the text of 827 (both columns zoomed at 1.8–2.5×):
  perhaps lost in the gutter of col. 0 or never printed. By sense it glosses *virgulta et vepres* (757) or *siluæ et
  segetis* (758) or *arbores* (766): **please look.**
- **f)** (827; call in col. 1, row 771, before ***eo nitantur, a quo cæsi fuerint***, 10:20): `% f) Assyrio.`
- **g)** (827; call in col. 1, row 773, before ***Reliquiæ reuertentur***, 10:21): `% g) adludit ad nomen Sariasub
  positum cap. 7. quod significat, reliquiæ reuertentur, hoc est pauci.` (*Sariasub* as printed; *quod* with a worn *o*.)
- **h)** (827; row 786, before ***ægyptiaco more***, 10:24): `% h) vt olim Pharao.`
- **i)** (827; row 792, before ***et, elata in mare sua virga***, 10:26): `% i) eum perimet, vt Pharaonem fisso virga
  mari peremit,` (the stop after *peremit* has a short tail: read as a comma, 4×; uncertain).
- **k)** (827; row 795, before ***iugo præ pinguitudine corrupto***, 10:27; the vote's `*`): `% k) eius imperio ob nimias
  opes et superbiam deleto,` (the last mark is cut by the scan's bottom edge; it seems to have a tail: comma? uncertain).
- **l)** (828; call in col. 0, row 814, before ***Libanus***, 10:34): **the note is illegible**: the footnote line is
  cut through the middle of the letters by the bottom edge of the scan, and only the tops of its first words show
  (something like *l) ſ… …h… …iti…*). Written `% l) [the foot line is cut in half by the scan: this note's words not
  legible]`. Needs another copy of 1738.
- **m)** (828; call in col. 1, row 889, before ***Ia Ioua est***, 12:2): `% m) Ia idem qui Ioua dicitur decurtato verbo.`
  (read from the tops of the letters; fairly sure).
- **n)** (828; call in col. 1, row 899, before ***Sionis habitatrix***, 12:6): `% n) hoc est Sion.` (tops only; the
  final stop not certain).
- **o)** (829; call in col. 0, row 907, before ***principum portas intrent***, 13:2): `% o) Babyloniorum.`
- **p)** (829; row 941, before ***viri obrizo***, 13:12): `% p) milites malint eos interficere, quam auro pacisci,` (the
  stop after *pacisci* has a short tail: comma; uncertain).
- **q)** (829; col. 1, row 967, before ***Arabs***, 13:20): `% q) Arabes erant pastores vagi, sedemque subinde mutantes.`

## G./L./H. marks and asterisks

None on these leaves. The vote's `*` before *iugo* (795) is the call *k*.

## Rows lost, added, removed

- **Removed (6)**: 711 (827 running head), 856 (828 running head), 886 *idam*, 887 *en**, 890 *ii sa-* (fragments of
  rows 885, 888, 889 that the OCR split off: the three lines are whole in their own rows), 934 *Ms* (a stray).
- **Added (8)**: `827 1 901` *e)*, `902` *f)*, `905` *i)* (split from the vote's footnote rows 759–762, which became *d)*,
  *g)*, *h)*, *k)*); `828 1 900–902` footnotes *l) m) n)*, `903` catchword *In*; `829 1 901` *p)* (split from 954, which
  is *o)*; 955 is *q)*).
- **Moved**: 924 *eius dies.* from 829 col. 0 to col. 1 line 73 (13:22's last line, before `\c 14`); footnote rows
  759–762 and 954–955 after col. 1. **Changed into `%` rows**: 810 `% Bbb 2 armi-`, 997 `% Bbb 3 genti-`.
- Lines the vote cut short, completed: 884 *ista cohibita,consolatus es.* (vote lost *cohibita*), 885 *confidam*, 888
  *potentia*, 889 *qui mihi sa-*, 923 *resoluentur, et animi remollescent,* (vote *Mefoluentur, et,*).

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording on these leaves (OCR noise aside), except the two misprints above: 10:23 *drm* (1750
*dem*), 10:30 *tenpe* (1750 *tende*). 1750's 10:13 *meaeque sapientia* is its OCR. No other difference in more than
spelling.

## Omission check (against the KJV/BSB)

Each verse 10:6b–14:6a read against the KJV: every clause is present (10:12 "the fruit of the stout heart" = *animi …
fastum*; 13:21 "owls … satyrs" = *struthiones … satyri*; 14:2 all present). Nothing the page has is missing from my rows;
the vote's losses (*cohibita*, 12:1; *et animi remollescent*, 13:7) are restored.

## Uncertain readings for Claude to check on the page

1. **Footnote l)** on 828: illegible in this scan (bottom edge cuts it); *m)* and *n)* read from letter tops.
2. **Footnote e)**'s call on 827: not found.
3. Verse starts placed in lost margins: 10:11–12 (827 col. 0; KJV starts used, 1750's margin is three lines lower
   for 12), 11:12–16 (828 col. 1, by 1750), 13:1–7 (829 col. 0, by 1750).
4. Starts inside the numeral's line: 10:27 *et, elata* (or *eum*), 10:30 *ede* (or *at-tende*), 12:4 *agite* (or
   *hu-ius*).
5. Stops in the footnotes: *peremit,* (i), *deleto,* (k, cut by the edge), *pacisci,* (p).
6. 829 col. 0 gutter words: *in impiorum* (938), *ophirio* (942, case unseen), *et* before *cælum* (943) and before
   *sidera*, *in ortu* (933, 935).

## Summary

289 rows written: 281 of the vote's 287 rows in my range, plus 8 added. 245 rows' text changed from the vote (all 281
kept rows differ in text, verse mark, column or line number). 6 removed (711, 856, 886, 887, 890, 934). 8 added (7
footnote rows: *e) f) i)* on 827, *l) m) n)* on 828, *p)* on 829; 1 catchword *In* on 828). Chapters: `\c 11`–`\c 14` kept where the page's *CAPVT* stands.

---

# Reader 06: rows 998–1282 (Isaiah 14:6 *gentibus* – 15:2 *eiulans*, catchword *Moabi-*), leaves 830–832

**Leaves 830 and 831 have no page of their own.** They are the two leaves archive.org leaves out of its page images
(`pipeline/archive.py` `SKIPPED`: "830–831, pages photographed again"); there is no `1738-page-0830/0831.jpg` and no
reading sheet for their rows (sheets 072–083 are missing). Their hOCR is a second, worse OCR of the next two leaves:
830 col. 1 holds 832 col. 0's lines (*gentibus imperans, inclementer in-* … *Achazo succedet Alius*) interleaved with
the first words of 832 col. 1's lines (*festatis*, *nepotes, et*, *quit Ioua*, *rum habit* …, *\c 15*, *In M*, *NEmp*,
*Dibonis*); 831 holds 833's text (15:2 *Moabita, omnibus eius capitibus* – 17:2 *pri-*, with *\c 16* and *\c 17*) in
the same scramble, and 833's foot. 832 col. 0 follows 829's catchword *Bbb 3 genti-* directly. So **all 188 rows of
830 and 831 (998–1185) are removed** as duplicates; their text is read from 832 (here) and 833 (the next reader). The
vote's `\c 15` (1077), `\c 16` (1148) and `\c 17` (1162) on those leaves go with them; the real `\c 15` is row 1275
on 832, and `\c 16`/`\c 17` are 833's rows 1311 and 1368.

**For the reader of 833:** 831's foot (rows 1171–1172) has two footnote lines, *OPcnditembi… vt olim, 1 Regum 8 …
3 Reg. 1.* and ***1) scilicet mendicis.*** (a second note, probably *t)*), while 833's vote has only one foot row
(1328). Please look for the second note on 833's page.

Leaf 832 (p. 758, verso; head *758 ESAIAS. Cap. 14. 15.*, not in the vote) was read on the whole page image
(`1738-page-0832.jpg`), each column in seven bands at 1.6×, doubtful places at 3–5×. 1750
(`sources/archive/1750/text.txt` 106924–107110) is set line for line with 1738 through the whole page.

## Leaves and what is on them

- **832** (p. 758, verso). Col. 0: rows 1186–1235 (14:6 *gentibus imperans* – 14:23 *(inquit armipotens Ioua,) Ba-*),
  then the footnote *r)* across the foot (the vote's row 1236, labelled col. 0 line 102: moved after col. 1 as
  `832 1 900`). Col. 1: rows 1237–1274 (14:23 *bylonisque* – 14:33 *tutos esse.*), the superscription *Quo anno mortuus
  est rex Achazus, editum est hoc minax oraculum.* (1256–1258) set centred inside the chapter, a rule, *CAPVT XV.*
  (`\c 15`, row 1275) and its summary (*Moabitarum clades atque ruina.*, not in the vote), rows 1276–1282 (15:1 *In
  Moabitas oraculum.* – 15:2 *eiulans*), the catchword *Moabi-* (added, `832 1 901`; no signature on this verso).
  Col. 1's margin (the gutter, right) is cut off by the scan; col. 0's (left, outer) is clear.

**Chapter rows.** `\c 15` (1275) stands where the page's *CAPVT XV.* stands; kept. No other `\c` on 832.

## Verse numbers

Col. 0 margin clear; the numeral stands beside the line holding the start. Col. 1's are lost in the gutter but for
fragments beside rows 1239 (*erinacio-*) and 1243 (*Ioua*): 1750 (same line breaks) prints 24 and 25 there, 26
beside *niet, vt Assyrium*, 27 beside *meris. Hoc est*, 28 beside *omnes porrecta gentes. Nam*; its OCR shows no
numerals after 28. The vote's numbers were wrong throughout (#6 *Placide*, #8 *depressaque* …, #18 *vt Assyrium*):
every `#N` placed again.

- **Ch. 14** (continued). **7** *Placide* (1187), **8** *etiam* (1188, end of line), **9** *Infernus* (1191), **10**
  *tune etiam* (1197: the 10 beside *tur: tune etiam nostri similis*; placed at the speech, after *adloquantur:*),
  **11** *depressaque* (1198), **12** *Quo pacto* (1201), **13** *Atqui sic* (1204), **14** *ego cælum* (1205: the 14
  beside *cum animo tuo dicebas: ego cæ-*; placed at *ego*, the line holding no other break), **15** *Excelsa*
  (1209), **16** *Immo vero* (1211), **17** *hiccine* (1214: the 17 beside *que contemplantes, dicent: hic-*, placed at
  *hic-* after the colon and a wide space), **18** *Omnes plane* (1219), **19** *at tu* (1221), **20** *Non
  coniungeris* (1226), **21** *Nulla fiat* (1229), **22** *paretur* (1231, line start), **23** *Equidem* (1234).
  Col. 1, by 1750 and the fragments: **24** *eamque* (1239), **25** *Iurat* (1243), **26** *vt Assyrium* (1246), **27**
  *Hoc est* (1250), **28** *Nam* (1252). **By sense only** (no numeral visible in 1738 or in 1750's OCR): **29** *Quo
  anno* (1256), **30** *NE ideo* (1259), **31** *pascenturque* (1263, mid-line), **32** *Eiula* (1267), **33** *Quid
  vero* (1271).
  **Against the KJV:** 1738 = KJV through 13; then 1738 runs one ahead: 1738's 14 *ego cælum scandam … regionibus* =
  KJV 13b ("I will ascend into heaven …"; KJV 13 begins at *Atqui sic*), 15 *Excelsa* = KJV 14, 16 *Immo vero … vbi qui
  te videbunt, ad te conquiniscent, teque contemplantes, dicent:* = KJV 15–16a, 17 *hiccine* = KJV 16b–17, 18 = KJV
  18, 19 = KJV 19 (to *cadauer*), 20 *Non coniungeris … occideris* = KJV 20a, 21 *Nulla fiat vmquam* = KJV 20b, 22
  *paretur* = KJV 21, 23 = KJV 22, … 33 *Quid vero* = KJV 32. If 1738's own (lost) numerals 29–33 stood otherwise,
  please check against another copy; the KJV starts are certain by the sense.
- **Ch. 15**: **1** *In Moabitas oraculum.* (1276, the superscription, as 13:1), **2** *Adscendit* (1280; gutter
  lost; KJV 2 "He is gone up to Bajith"). The vote's `#1` at 1276 kept.

## Letters lost in the gutter or to the paper

None of the text: col. 1's right edge is cut only beyond the last letters (the *et* of 1237, *in* of 1251, *eo* of
1273 show whole or nearly). Only the margin numerals are lost.

## Misprints and odd forms kept as printed

- Row 1208 ***septemtrionali-*** (1750 *septentrionali-*), as printed.
- Row 1220 ***suæ quisque domi*** (1750 *suae quisque domi*; the vote *sua:*).
- Row 1202 *lucifer* lower-case. Row 1282 ***Nabone*** (the vote *Nebone*; 1750 *Nabone*). Row 1263 *prester*, *fetus*.
- Row 1188 *etiam*: the *i* has its dot run into the stem, so the word looks like *etlam* (4×); the stroke rises no
  higher than the *t*: read *i*.
- Row 1244 *in hæc*: a small raised stray mark between the words (1.6×), not a letter or stop; not written.
- Row 1221 *extra*: an ink blot over the *t*. Several *e*'s carry a hook below (*honorifice*, *esse* 1273, *Nabone*,
  *Medaba* area): broken type, read *e*.
- Commas with no space after them, kept: 1190 *occubuisti,nullus*, 1248 *ram,facessatque*. Row 1190 *ex quo* set
  tight, written with its space.
- f and long s by the crossbar: *sector*, *sic*, *suis*, *sedibus*, *similis*, *superbia*, *solium*, *solemnitatum*,
  *sedebo*, *scandam*, *suæ*, *stolo*, *sepultura*, *stirpis*, *sacella*, *super* long s; *fili*, *fiat*, *fiet*,
  *fetus*, *fame*, *fumus*, *fundatam*, *fractus* f.

## Paragraph indents and drop capitals

No paragraph indent in col. 0 (left edge clear). Col. 1: the superscription **1256–1258** (*Quo anno … oraculum.*)
is set centred (indented lines, the last centred); **1259** *NE ideo* a drop capital N over three lines (1259–1261
indented beside it); **1276** *In Moabitas oraculum.* indented (centred); **1277** *NEmpe* a drop capital N over
three lines (1277–1279 indented beside it).

## Footnotes

- **r)** (832; call in col. 1, row 1261, a raised italic *r* before ***ex colubri stirpe***, 14:30 = KJV 29):
  `% r) Achazo succedet alius, qui in te sæuiat acrius.` The note's own letter is a blot before *)* (5×); *r* by the
  call and the sequence (829 ends at *q)*). Final stop a point (1.8×).

## G./L./H. marks and asterisks

None on 832.

## Rows lost, added, removed

- **Removed (188)**: 998–1185, all the rows of leaves 830 and 831 (duplicates of 832 and 833, no page image; above).
- **Added (1)**: `832 1 901` catchword *Moabi-*.
- **Moved**: 1236 (footnote *r)*) from col. 0 line 102 to `832 1 900`, after col. 1.
- No line lost or joined on 832: the vote's rows 1186–1282 are its lines one for one.

## Wording doubts (1738 against 1750)

None: 1738 and 1750 agree word for word on 832 (OCR noise aside; 1750 *septentrionali-* for *septemtrionali-*).

## Omission check (against the KJV)

14:6b–14:32 and 15:1–2a read against the KJV: every clause present (14:9 "the chief ones of the earth" = *terrarum
gubernatores*; 14:19 "as a carcase trodden under feet" = *tamquam protritum cadauer*; 14:23 "besom of destruction" =
*exscidialibusque scopis*; 14:29 "cockatrice … fiery flying serpent" = *vipera … prester volucris*). Nothing missing.

## Uncertain readings for Claude to check on the page

1. Leaves 830–831 removed as duplicates (no image exists): please confirm nothing of theirs is unique (831's second
   foot note *scilicet mendicis* should be on 833).
2. Ch. 14's numerals 29–33 (col. 1 gutter) placed by sense; 24–28 by 1750 and fragments. 15:2 at *Adscendit* by sense.
3. Starts inside a numeral's line: 14:10 *tune* (or *qui te omnes*, line above), 14:14 *ego*, 14:17 *hic-cine*.
4. Row 1188 *etiam* (looks *etlam*).

## Summary

98 rows written: 97 of the vote's 285 rows in my range (1186–1282), plus 1 added. 66 kept rows changed from the vote
(text, verse marks, or place). 188 removed (998–1185, leaves 830–831). 1 added (catchword *Moabi-*). Chapter: `\c 15`
kept where the page's *CAPVT XV.* stands; the vote's duplicate `\c 15`, `\c 16`, `\c 17` on 830–831 removed.

---

# Reader 07: rows 1283–1566 (Isaiah 15:2 *Moabita* – 20:2 *discalcea-tus*), leaves 833–835

Read on the whole page images (`1738-page-0833/0834/0835.jpg`), each column in five bands at 1.3–1.4×, doubtful
letters and stops at 4–7×. 1750 (`sources/archive/1750/text.txt` about 107100–107460) is set line for line with 1738
and was used for the gutter numerals of 835 col. 0.

## Leaves and what is on them

- **833** (p. 759, recto; head *Cap. 15. 16. 17. ESAIAS. 759*, not in the vote). Col. 0: rows 1283–1310 (15:2
  *Moabita, omnibus* – 15:9 *leones.*), rule, *CAPVT XVI.* and its summary (*Cur Moabita percutiendus et
  profligandus.*, not in the vote), `\c 16` (1311), rows 1312–1327 (16:1 *MIttite* – 16:5 *tabernacu-*). Col. 1:
  rows 1329–1366 (16:5 *lo fideliter* – 16:14 *quiæ.*), rule (vote row 1367, removed), *CAPVT XVII.* and summary
  (not in the vote), `\c 17` (1368), rows 1369–1374 (17:1 *In Damascum oraculum.* – 17:3 *pri-*). Foot: two notes
  s) and t) (below), signature *Bbb 4* and catchword *uabi-*. Margins: col. 0 left (outer edge), col. 1 right; both
  clear on this page.
- **834** (p. 760, verso; head *760 ESAIAS. Cap. 17. 18. 19.*). Col. 0: rows 1377–1426 (17:3 *uabiturque* – 17:15
  *qui nos de-*). Col. 1: rows 1428–1429 (*populantur … deprædantur.*), rule, *CAPVT XVIII.* and summary (*Gentes
  per Christum seruandæ. Diuulgatum salutis verbum.*; its second line was the vote's row 1431 *fiilnth ver/'um.*,
  **removed**), `\c 18` (1430), rows 1432–1465 (18:1 *OAlis* – 18:7 *Sionem.*), rule, *CAPVT XIX.* and summary (not
  in the vote), `\c 19` (1466), rows 1467–1470 (19:1 *In Aegyptum oraculum.* – *ægyptii diui,*). Foot: note u)
  (vote row 1427, labelled col. 0 line 103: moved after col. 1 as `834 1 900`); catchword *et* (added, `834 1 901`;
  no signature on this verso). Margins: col. 0 left, col. 1 right, both clear.
- **835** (p. 761, recto; head *Cap. 19. 20. ESAIAS. 761*). Col. 0: rows 1471–1519 (19:1 *et Aegyptiorum* – 19:16
  *ad mo-*). Col. 1: rows 1520–1555 (19:16 *tum manus* – 19:24 *Israelita.*), rule, *CAPVT XX.* and summary
  (*Aegyptiorum captiuitas atque Aethiopum.*, not in the vote), `\c 20` (1556), rows 1557–1565 (20:1 *QVo anno* –
  20:2 *discalcea-*). Foot: notes x) y) z) (added, none in the vote), signature and catchword *Bbb 5 … tus* (vote row
  1566, written as `%`). **Col. 0's margin is the gutter here and is mostly cut**: only the right-hand tips of the
  numerals show; read with 1750 (same line breaks, numerals legible).

**Chapter rows.** `\c 16` (1311), `\c 17` (1368), `\c 18` (1430), `\c 19` (1466), `\c 20` (1556) each stand where
the page's *CAPVT* stands; kept as voted.

**831's second note** (*1) scilicet mendicis.* in the vote's rows on the removed leaf 831): found on 833's foot as
note **t)**, under note s). So 831 holds nothing that 833 lacks.

## Verse numbers

The vote's numbers were wrong or shifted in most places (16:2–5 missing; 17:3–15 one behind or missing; 18:1
on a summary row; 19:1 split, 19:2 *INuectus*; 19:4 at *dedamque* but 19:5 at *arundo* etc.): every `#N` placed again.

- **Ch. 15** (continued): **3** *per eius compita* (1284; the 3 beside *rasis*, start after the colon, an asterisk
  before *per*), **4** *adeoque* (1288), **5** *Mens* (1291), **6** *nempe Nemrimæ* (1298), **7** *Ergo* (1300), **8**
  *Nempe tantus* (1303), **9** *Nempe Dimonis* (1307). 1738 = KJV throughout (9 verses).
- **Ch. 16**: **1** *MIttite* (1312), **2** *Nam* (1315; the numeral half a line low), **3** *Vtere consilio* (1317,
  mid-line: the 3 stands beside the next line *adhibe rationem*; placed by sense and the KJV "Take counsel", after
  *Arnonis.* and a wide space), **4** *commorentur* (1321, after *prode vagos:*), **5** *componiturque* (1326: the 5
  stands beside the next line *lium, in quo*; placed by sense, KJV "And in mercy shall the throne be established"),
  **6** *Audimus* (1331), **7** *Itaque* (1334), **8** *Nam hese-* (1337), **9** *Itaque iazerensi* (1343), **10**
  *quoniam cecidit* (1346), **11** *Hanc ob rem* (1352), **12** *Ita fiet* (1355), **13** *Hæc res est* (1358), **14**
  *tribus annis* (1361, after *pronuntiat:*).
  **Against the KJV:** 1738's 10 begins at *quoniam* (KJV 9b "for the shouting for thy summer fruits … is fallen";
  KJV 10 begins at *sublatumque*); 1738's 14 begins at *tribus annis* (KJV 14 begins at *et nunc ita pronuntiat*, so
  that clause is in 1738's 13). Otherwise = KJV.
- **Ch. 17**: **1** *In Damascum oraculum.* (1369; the margin's 1 stands beside *FVturum*, the superscription kept in
  verse 1 as reader 06 did for 15:1), **2** *Desertas* (1372), **3** *priuabiturque* (1374, *pri-*), **4** *Illo
  tempore autem* (1380), **5** *aut perinde ac* (1386), **6** *Relinquetur* (1388), **7** *Illo tempore intuebuntur*
  (1393), **8** *Neque aras* (1396), **9** *Illo tempore eorum* (1400), **10** *Quæ quidem* (1403), **11** *propterea*
  (1407), **12** *O nationum* (1414), **13** *qui populi* (1419), **14** *Sub vesperum* (1424), **15** *Hoc est eorum
  fatum* (1426).
  **Against the KJV:** 1738 has 15 verses, the KJV 14. 1738's 4 = KJV 4–5a (KJV 5 begins at *et accidet perinde*),
  5 *aut perinde* = KJV 5b; 6–10 = KJV 6–10a; 1738's 11 *propterea* = KJV 10b–11 (KJV 10b "therefore shalt thou plant
  pleasant plants" opens 1738's 11); 12–14 = KJV 12–14a; **15** *Hoc est eorum fatum
  … deprædantur* = KJV 14b.
- **Ch. 18**: **1** *OAlis* (1432), **2** *Ite senes* (1436; numeral beside the line), **3** *o omnes* (1442), **4**
  *Sic enim* (1445), **5** *Nam ante* (1449), **6** *Relinquentur* (1453), **7** *Eo tempore* (1457).
  **Against the KJV:** 1738's 2 begins at *Ite senes nuntii* (KJV 2 begins at *quæ dimittis per mare legatos*, in
  1738's 1). Otherwise = KJV.
- **Ch. 19**: **1** *In Aegyptum oraculum.* (1467; the margin's 1 beside *INuectus*; the vote's `#2` there removed),
  **2** *Atque ita* (1472), **3** *et exinaniti* (1477), **4** *dedamque* (1481), **5** *Ac deficiente* (1484), **6**
  *arundo* (1487), **7** *Ita mærebunt* (1491), **8** *quique super aquas* (1493, mid-line: the 8 beside *ciunt in
  flumen hamum, quique*; placed after the comma, the line's only break; 1750's numeral stands beside the same line),
  **9** *et pudebit* (1495), **10** *Stulti sane* (1499), **11** *audebitisne* (1502), **12** *Vbinam* (1504), **13**
  *Delirant* (1507), **14** *Ioua eam* (1511), **15** *nec vllum* (1515), **16** *Per id tempus* (1518), **17**
  *tantoque* (1521), **18** *Ea tempestate* (1526), **19** *Tunc erit ara* (1530), **20** *quæ argumento* (1533),
  **21** *Innotescetque* (1538), **22** *Quumque* (1542), **23** *Eo tempore patebit* (1545), **24** *Eo tempore erit*
  (1549). Col. 0's numerals 2–16 are gutter fragments only (tips at the lines of rows 1472, 1477, 1481, 1484, 1487,
  1491, 1493, 1495, 1499, 1502, 1504, 1507, 1511, 1515, 1518), each confirmed by 1750's numeral beside the same line
  (1750's 3 and 5 not legible in its OCR; 1738's tips present). Col. 1's clear.
  **Against the KJV:** 1738's 5 = KJV 5–6a (KJV 6 "turn the rivers far away" = *et destitutis fluuiis
  exhausti arebunt*), 6 *arundo* = KJV 6b–7 (KJV 7 "The paper reeds" inside 1738's 6); 1738's 7
  *Ita mærebunt … hamum* = KJV 8a, 8 *quique super aquas … peribunt* = KJV 8b; 9 *et pudebit … artifices* = KJV
  9–10; 10 *Stulti sane … consilium* = KJV 11a, 11 *audebitisne* = KJV 11b; 12–24 = KJV 12–24; **no 25**: 1738's
  24 = KJV 24–25 (*quam eis conciliabit … Israelita* = KJV 25).
- **Ch. 20**: **1** *QVo anno* (1557), **2** *eo tempore* (1560). = KJV so far.

## Letters lost in the gutter or to the paper

None of the text. Only 835 col. 0's margin numerals (above).

## Misprints and odd forms kept as printed

- Row 1483 ***Dominns*** (a turned *u*; 7× zoom: *minns*, both arches on top; 1750 *Dominus*).
- Row 1481 ***duo-*** / *rum dominorum* = *duorum dominorum* (1750 *duro-rum*, the sense and KJV "a cruel lord" want
  *durorum*; 1738 clearly *duo-* at 3×). Kept; see wording doubts.
- Note x) ***Aegyptj.*** (the last letter descends below the line, a *j*; 5×).
- Note s) *3 Reg. 1.* (the Moabites' revolt is 2 Kings 1:1 = *4 Reg.* in the Vulgate's numbering; as printed).
- Row 1330 *properet* with no stop (16:5 ends there; nothing on the paper at 4×; 1750 *properet.*).
- Row 1373 *aroerenses* lower-case (the *o* faint). Row 1316 *moabiticæ*, 1470 *ægyptii diui*, 1522 *iudæa*, 1534
  *ægyptia*, 1553 *ægyptius* lower-case, as printed. Row 1407 *amœna* with œ (the vote *amoena*).
- Commas or colons with no space after them, kept: 1316 *cres,sic erunt*, 1451 *fructu,abscinden-*, 1479
  *consilio,diuos,hariolos,ven-*, 1485 *fluuius:et*, 1492 *lugebunt,quicumque*, 1506 *sciantque,quid*.
- Row 1497 *nec non o-* (two words, the vote *necnono-*).
- Stray marks not written: 1299 a paper flaw after *nempe* (4×: no stop); 1373 a small raised tick before *vrbes*;
  1443 grey show-through between *habitatores,* and *elato*; 1460 a small speck before *qui* (*eorum, .qui* in the
  vote; smaller than any point, not on the line); 1482 grey tick between *ferusque* and *rex*; 1505 a speck between
  *sunt* and *tui*; 1515 a risen quad between *nec* and *vllum*.
- f and long s by the crossbar: 1338 *saba-* and 1344 *sabamensem* long s (Sibmah; 1344 clear, 1338 heavier ink but
  the same); *sunt*, *super*, *sedeat*, *sinunt*, *succiduntur*, *siluas*, *sanguine*, *sic*, *stirpes*, *salicum*,
  *suam*, *sarmenta*, *superque*, *sedes*, *sermone* long s; *fines*, *flendo*, *fluuii*, *fideliter*, *fastuosam*,
  *fastus*, *ferocitas*, *facultates*, *fecere*, *flagellis*, *fluuios*, *flori*, *fructu*, *falcibus*, *facessent*,
  *frater*, *ferusque*, *fluuius*, *flumen*, *fecerit*, *felix*, *fecisset*, *filium* f.

## Paragraph indents and drop capitals

No paragraph indent in any column apart from chapter openings. **1312** *MIttite* a drop capital M over three lines
(1312–1314 indented beside it); **1369** *In Damascum oraculum.* centred; **1370** *FVturum* a drop capital F over
three lines (1370–1372); **1432** *OAlis* a drop capital O over three lines (1432–1434), an asterisk before it;
**1467** *In Aegyptum oraculum.* centred; **1468** *INuectus* a drop capital I over three lines (1468–1470); **1557**
*QVo* a drop capital Q over three lines (1557–1559).

## Footnotes

The letters run on from 832's r).

- **s)** (833; call a raised *s* before the drop capital of ***MIttite***, 16:1): `% s) Pendite tributum Iudæis, vt
  olim, 2 Regum 8. quod facere desiistis; 3 Reg. 1.` (vote row 1328, moved to `833 1 900`). *2* (not *1*) and the
  semicolon after *desiistis* read at 5×.
- **t)** (833; call before ***mutilis***, row 1335, 16:7): `% t) scilicet mendicis.` (added, `833 1 901`; the line the
  vote had only on 831).
- **u)** (834; call before ***peregrina***, row 1408, 17:10): `% u) excellenti, quales aliunde importari solent.` (vote
  row 1427, moved to `834 1 900`). The final stop a round point with a hairline (5×), against the comma's tail after
  *excellenti*.
- **x)** (835; call before ***illius***, row 1497, 19:9): `% x) scilicet Aegyptj.` (added, `835 1 900`).
- **y)** (835; call before ***caput***, row 1516, 19:15): `% y) primarius aut plebeius: potens aut inops.` (added,
  `835 1 901`).
- **z)** (835; call at the line start before ***colent***, row 1549, 19:23): `% z) scil. Iouam.` (added, `835 1 902`;
  *scil.* ends the foot line under col. 1, *Iouam.* stands on a second line under col. 0).

(No *w)*: the letters go u) x) y) z), as 1738's italic alphabet.)

## G./L./H. marks and asterisks

No G./L./H. marks. **Asterisks** (taken out): 1284 before *per* (15:3), 1346 before *cecidit* (16:9/10), 1380 before
*Illo* (17:4), 1432 before the drop capital *OAlis* (18:1).

## Rows lost, added, removed

- **Removed (3)**: 1367 (the rule before *CAPVT XVII.*, OCR noise), 1375 (*Bbb 4*, a duplicate of the signature in
  1376), 1431 (*fiilnth ver/'um.*, the second line of ch. 18's summary *salutis verbum.*; its `#1` moved to 1432).
- **Added (5)**: `833 1 901` note t); `834 1 901` catchword *et*; `835 1 900–902` notes x) y) z).
- **Moved**: 1328 (note s) from col. 0 line 52 to `833 1 900`), 1376 (signature/catchword, `833 1 902`), 1427 (note
  u) from col. 0 line 103 to `834 1 900`), 1566 (*Bbb 5 tus*, written as `%`, `835 1 903`).
- No text line lost or joined: the vote's rows are 1738's lines one for one.

## Wording doubts (1738 against 1750)

- **19:4** (1481) 1738 *duo-rum dominorum* ("two lords"), 1750 *duro-rum dominorum* ("cruel lords"; KJV "a cruel
  lord", Vulgate *dominorum crudelium*). 1738 looks misprinted against the sense.
- **19:4** (1483) 1738 *Dominns*, 1750 *Dominus* (turned letter).
- **16:5** (1330) 1738 *properet* without a stop, 1750 *properet.*
- Otherwise 1738 and 1750 agree word for word (OCR noise aside).

## Omission check (against the KJV)

15:2b–20:2 read against the KJV: every clause present (15:5 "a heifer of three years old" = *vitulam triennem*; 15:9
"lions upon him that escapeth" = *leones*; 16:8 "they are gone over the sea" = *traduces mare transeunt*; 17:6 "two
or three berries in the top of the uppermost bough" = *duæ tresue baccæ in summa arbore*; 18:2 "vessels of bulrushes"
= *in scirpeis … nauigiis*; 19:15 "head or tail, branch or rush" = *caput caudaue, ramus iuncusue*; 19:18 "the city
of destruction" = *Heliopolis*; 20:2 "loose the sackcloth … put off thy shoe" = *exutum … centonem, calceosque …
detraheret*). Nothing missing.

## Uncertain readings for Claude to check on the page

1. 835 col. 0's numerals 2–16 from gutter tips plus 1750; especially **19:8 at *quique*** (mid-line) and 19:3 *et
   exinaniti*.
2. Starts placed by sense where the numeral stands a line low: **16:3 *Vtere consilio*** (numeral beside *adhibe*),
   **16:5 *componiturque*** (numeral beside *lium*), 16:14 *tribus annis* vs *et nunc*.
3. 17:1 and 19:1 *In … oraculum.* kept in verse 1, though the margin's 1 stands beside the drop-capital line.
4. 19:4 *duo-* and *Dominns* as printed; note x) *Aegyptj.*; note u)'s final point; 1338 *saba-* long s.

## Summary

286 rows written: 281 of the vote's 284 rows in my range (1283–1566), plus 5 added. 204 kept rows changed from the
vote (text, verse marks, or place). 3 removed (1367 rule, 1375 duplicate signature, 1431 summary line). Chapters
`\c 16`–`\c 20` kept where the page's *CAPVT*s stand. Footnotes s) t) u) x) y) z).

---

# Reader 08: rows 1567–1841 (Isaiah 20:2 *-tus ambulasset* – 24:18 *pauoris ef-*), leaves 836–838

Read on the whole page images (`1738-page-0836/0837/0838.jpg`), each column in bands of about eleven lines at
1.25–1.5×, doubtful letters, stops and f/ſ at 3–6×. 1750 (`sources/archive/1750/text.txt` about 107440–107870, set
line for line with 1738 here) was used for 836 col. 1's verse numbers, which the scan cuts off.

## Leaves and what is on them

- **836** (p. 762, verso; head *762 ESAIAS. Cap. 20. 21. 22.*, not in the vote). Col. 0: rows 1567–1584 (20:2 *tus
  ambulasset* – 20:6 *mus nos?*), rule, *CAPVT XXI.* and its summary (*Babylonis, Idumæorum, Arabumque minæ.*, not in
  the vote), `\c 21` (1585), rows 1586–1609 (21:1 *In siluam marinam oraculum.* – 21:8 *… clamat leo. In*). Col. 1:
  rows 1610–1640 (21:8 *specula* – 21:17 *litarum fatur.*), rule, *CAPVT XXII.* and its summary (*Hierosolymæ
  excidium. Sobnæ cum Senacheribo interitus. Eliacimus pro Sobna substitutus.*; its last line *substitutus.* was the
  vote's row 1642 *#1 fubfiitutM.*, **removed**), `\c 22` (1641), rows 1643–1651 (22:1 *In fatidicam vallem
  oraculum.* – 22:3 *omnes, qui in te inuenti sunt, vin-*). Foot: notes a)–m) in five lines across the page (none in
  the vote; added as `836 1 900–911`, one row per note), catchword *cti* (added, `836 1 912`). No signature (verso).
  Margins: col. 0 left, clear; **col. 1 right, cut off by the scan** (no numeral visible).
- **837** (p. 763, recto; head *Cap. 22. 23. ESAIAS. 763*). Col. 0: rows 1652–1699 (22:4 *cti pariter* – 22:18
  *Atque*; the vote's line numbers jump 27 → 78, the rows are in order). Col. 1: rows 1700–1722 (22:18 *ita, tum te* –
  22:22 *quoniam fatur Ioua.*), rule, *CAPVT XXIII.* and its summary (*Tyri ruina, instauratio, salus.*, not in the
  vote), `\c 23` (1723), **the centred line *In Tyrum oraculum.* (lost by the vote; added as `837 1 900`)**, rows
  1724–1743 (23:1 *EIulate* – 23:9 *Quis istud de-*). Foot: notes n)–q) in three lines (added, `837 1 901–904`),
  catchword *creuit* (vote row 1744, written as `%` and moved after the notes, `837 1 905`). No signature seen. Both
  margins clear (col. 0 left, col. 1 right).
- **838** (p. 764, verso; head *764 ESAIAS. Cap. 23. 24.*). Col. 0: rows 1745–1785 (23:9 *creuit in coronatam* –
  23:19 *egregie vestiantur.*), rule, *CAPVT XXIIII.* and summary (*Terræ sanctæ vastatio. Christus a popularibus
  reiectus.*, not in the vote), `\c 24` (1786), rows 1787–1789 (24:1 *IOua* – *dissipatu-*). Col. 1: rows 1791–1837
  (24:1 *rus incolas* – 24:18 *Ac qui vocem pauoris ef-*). Foot: notes r) s) t) in four lines: the vote had them as
  rows 1839–1841 plus row 1790 (labelled col. 0 line 102: the last foot line *ad verba monilis … super Leu.*). Written
  one row per note: 1839 = r), 1840 = s) (whole, joined from the end of 1839 and 1840 and the start of 1841), 1841 =
  t) (joined with 1790's text); **1790 removed** (joined into 1841). Catchword *fu-* (vote row 1838, written as `%`,
  moved after the notes as `838 1 900`). Both margins clear here.

**Chapter rows.** `\c 21` (1585), `\c 22` (1641), `\c 23` (1723), `\c 24` (1786) each stand where the page's *CAPVT*
stands; kept as voted.

## Verse numbers

The vote's numbers were one behind or misplaced through most of the range (20:3–6 each one low; 21 nearly all lost;
22:2–5 one high; 23:1–19 mostly missing; 24 placed at line starts). Every `#N` placed again. As reader 07 did, the
centred superscriptions (*In siluam marinam oraculum.*, *In Dumam …*, *In Arabiam …*, *In fatidicam …*, *In Tyrum
…*) open the verse whose numeral stands beside the next line.

- **Ch. 20** (continued): **3** *quemadmodum* (1568; numeral level with that line), **4** *sic abiget* (1572), **5**
  *eosque* (1576), **6** *quum eiusmodi* (1580; numeral level with *insulæ: quum*, the wide space after the colon).
  **Against the KJV:** KJV 3 begins at *sic dixit Ioua* (row 1567, in 1738's 2); KJV 6 begins at *atque ita tum
  dicent* (1578, in 1738's 5). Each numeral here stands level with the line holding its start (4 and 5 mid-line), so
  I followed the page.
- **Ch. 21** (17 verses, as the KJV): **1** *In siluam marinam oraculum.* (1586; the 1 beside *SImilis*), **2**
  *Durum* (1589), **3** *Ergo* (1594), **4** *cor mihi* (1598), **5** *adornatur* (1601), **6** *Nam ita* (1603),
  **7** *Videt autem* (1606), **8** *In specula* (1609, after *leo.* and a wide space; the 8 stands beside that
  line). Col. 1's numerals (9–17) are cut off: placed by sense and 1750's margin (same line breaks): **9** *Ecce autem*
  (1612), **10** *O tritura* (1616; 1750's 10 beside that line), **11** *In Dumam oraculum.* (1621; 1750's 11 beside
  *Ad me clamatur*), **12** *Et custos* (1624; 1750's 12 beside *cte? Et custos: venit*; *Et custos … inquit* is one
  clause, KJV "The watchman said"), **13** *In Arabiam oraculum.* (1627; 1750's numeral beside *In Arabiæ silua*),
  **14** *Occurrite* (1629; 1750's 14), **15** *excipite* (1631; 1750's numeral, OCR *U*, beside *soli Themani:
  excipite*), **16** *Nam sic* (1634; 1750's 16), **17** *reliquusque* (1637; 1750's 17).
  **Against the KJV:** KJV 8 begins at *clamat leo* (KJV "And he cried, A lion"), in 1738's 7; KJV 15 begins at *qui
  arma* (1632, "For they fled from the swords"), so 1738's 15 *excipite pane profugos* = KJV 14b–15.
- **Ch. 22** (1738 numbers 22, the KJV 25): **1** *In fatidicam vallem oraculum.* (1643), **2** *Tui non* (1647),
  **3** *Omnes tui primates* (1649), **4** *omnes, qui in te* (1651): 2–4 on 836 col. 1, margin cut, placed by 1750
  (its 2 beside *losa, ciuitas exsultans? Tui non*, 3 beside *tui; Omnes*, 4 beside *omnes, qui in te*); **5**
  *Pro-pterea* (1652, the 5 beside *cti pariter … Pro-*), **6** *Nam tumultus* (1655), **7** *Et Elamitæ* (1660),
  **8** *ho-mines* (1661: the 8 stands level with *ferunt pharetras in curribus: ho-*, one line below the 7; the only
  break in the line is the wide space after the colon), **9** *Ac tum, ablato* (1665), **10** *numeratisque* (1670),
  **11** *neque in eius auctorem* (1674), **12** *Ac tum vocante* (1677), **13** *occidi boues* (1681), **14** *Itaque
  faxo* (1684), **15** *Sic dicit* (1687), **16** *Quid hic habes?* (1690), **17** *En Ioua* (1694), **18** *Atque
  ita* (1699), **19** *dauidicæque* (1707), **20** *eumque figam* (1710), **21** *omnem minimam* (1715), **22**
  *Tunc, (inquit* (1718).
  **Against the KJV:** 1738's 2 begins at KJV 2b (*Tui non ense saucii*; KJV 2 at *turbarum plena*); 3 *Omnes tui
  primates … vincti* = KJV 3a, 4 *omnes, qui in te … fugerunt* = KJV 3b; 5–7 = KJV 4–6a; **8** *homines, equites …
  inuadunt* = KJV 6b–7; 9 *Ac tum ablato … piscinæ* = KJV 8–9; 10 *numeratisque … ad aquam piscinæ veteris* = KJV
  10–11a; 11 *neque in eius auctorem* = KJV 11b; 12–16 = KJV 12–16; 17 *En Ioua … Domini* = KJV 17–18; 18 *Atque ita
  … pater* = KJV 19–21; 19 = KJV 22; 20 *eumque figam … gloriam, nepotes et posteri* = KJV 23–24a; 21 *omnem minimam
  supellectilem …* = KJV 24b; 22 *Tunc* = KJV 25.
- **Ch. 23** (1738 numbers 19, the KJV 18): **1** *In Tyrum oraculum.* (added row; the 1 beside *in quas*), **2**
  *Obmutescite* (1727), **3** *cu-ius* (1729), **4** *Erubesce* (1733), **5** *Non enixa* (1734; the 5 between that
  line and the next), **6** *Quod vbi* (1736), **7** *Transite* (1739), **8** *Ergone* (1740), **9** *Quis istud*
  (1743), **10** *Id armipotens* (1748), **11** *Peragra* (1752), **12** *Manum* (1754), **13** *non iam deinceps*
  (1757, after *pronuntians:*; numeral level with that line), **14** *En terram* (1761), **15** *Eiulate* (1766), **16**
  *Ac tum* (1767), **17** *Sume citharam* (1772), **18** *Ac præteritis* (1775), **19** *sic tamen* (1779).
  **Against the KJV:** 1738's 4 *Erubesce … potentia* = KJV 4a, 5 *Non enixa … educaui* = KJV 4b; from 6 on 1738 is
  one ahead (6 = KJV 5 … 19 = KJV 18). 1738's 13 begins at *non iam deinceps* (KJV 12 "And he said" = *atque ita
  pronuntians*, in 1738's 12).
- **Ch. 24** (so far): **1** *IOua* (1787), **2** *vt nihil plebeius* (1791), **3** *Luget collapsa* (1798), **4**
  *Et quia* (1800), **5** *Quoniamque* (1805), **6** *Luget mustum* (1809), **7** *cessat tympanorum* (1811), **8**
  *cum cantu* (1814), **9** *fracta est* (1816), **10** *clamor est* (1818), **11** *ex-sulat* (1819, after the colon
  and a wide space; numeral level with the line), **12** *Nam tale* (1822), **13** *Ipsi* (1825), **14** *Ergo Iouam*
  (1828), **15** *Ab extremo* (1830), **16** *hei mihi* (1833, after *sentio:* and a wide space), **17** *Tibi pauor*
  (1835), **18** *Ac qui vocem* (1837).
  **Against the KJV:** 1738's 2 = KJV 2–3 (KJV 3 = *adeo exhaurietur … pronuntiat*); 3 *Luget collapsa* = KJV 4; 4
  *Et quia … calamitas* = KJV 5–6a; 5 *Quoniamque … hominibus* = KJV 6b; 6–9 = KJV 7–10; 10 *clamor … gaudium* = KJV
  11a; 11 *exsulat … porta* = KJV 11b–12; 12–14 = KJV 13–15; 15 *Ab extremo … sentio* = KJV 16a, 16 *hei mihi …
  agunt* = KJV 16b; 17, 18 = KJV 17, 18.

## Letters lost in the gutter or to the paper

836 col. 1's right edge is at the scan's edge: the line ends *vt* (1644), *conscenderis,* (1645), *non* (1647) are
partly cut; read from what shows and 1750 (same words). No other text letter lost.

## Misprints and odd forms kept as printed

- Row 1834 ***agnnt*** (first *perfide agnnt*; 1750 *agunt*; the second, row 1835, *agunt*): a turned *u* (3×).
- Row 1821 ***vastitáte*** with an acute over the second *a* (4×; 1750 *vastitate*). Castellio's accent, kept.
- Row 1629 *Doda*ⁱ*m*: the *i* set raised (displaced type), written *Dodanim*. Row 1651 *qui* ⁱ*n te*: same, written
  *in*.
- Note a) ***Iudææ.*** (two æ; 4×). Rows 1706 *Iudææ*, 1756 *Cha-nanææ* likewise (æ æ).
- Lower case as printed: 1631 *themani*, 1638 *cedariensium*, 1668 *dauidicæ*, 1707 *dauidicæque*, 1724/1766
  *cilicæ*, 1728 *sidonii*, 1731 *niliacæ*; note t) *christiani*.
- No space after a comma, kept: 1578 *Aegypti,sui*, 1590 *oppressor,va-*, 1619 *Deo,audiui*, 1696 *pilam,versando*,
  1697 *terram,vbi*, 1702 *Eliacimum,Helciæ*.
- Row 1718–1719 *Tunc, ( inquit … Io-/ua, )*: written *Tunc, (inquit* and *ua,)* (the spaces inside the parentheses
  dropped as spaces before punctuation).
- Stops: 1625 *nox:* a colon with a small speck after it (4×; not written); 1699 *Domini.* and 1722 *Ioua.* round
  points on the line with a hairline (3–4×, against the commas beside them); 1736 *educaui.* the same (5×; *Quod*
  follows with a capital); 1682 *vinum:* a colon (3×).
- f and long s by the crossbar: 1631 ***soli*** (Tema's soil) long s (4×: nub on the left only); 1742 ***sui ferent
  pedes*** long s; 1693 *in saxo* long s, 1592 and 1684 ***faxo*** f (crossbar both sides). Also long s: *sic*,
  *spei*, *sui*, *sit*, *sinatis*, *statione*, *sepulcrum*, *sculpens*, *sede*, *solio*, *suspendent*, *supellectilem*,
  *sementis*, *sidonii*, *sum*, *surge*, *siluanis*, *suis*, *septuaginta*, *scortabitur*, *sacer*, *satietatem*,
  *seruus*, *sub*, *superstitibus*, *sublata*, *sentio*; f: *fenderemur*, *fugerunt*, *fletu*, *fatidica*, *ferunt*,
  *faxo*, *figam*, *firmo*, *frangetur*, *fatur*, *flatur*, *fluuialis*, *ferent*, *fluminis*, *fœdandam*, *fœdus*,
  *feneratur*, *facientibus*, *fracta*, *fit*, *fouea*.
- Stray marks not written: 1669 a tick between *inferioris* and *pisci-*; 1769 a reddish speck between *est* and
  *vnius*; note t) a raised dot after *33*.

## Paragraph indents and drop capitals

No paragraph indent apart from chapter openings. Centred lines: **1586** *In siluam marinam oraculum.*, **1621** *In
Dumam oraculum.*, **1627** *In Arabiam oraculum.*, **1643** *In fatidicam vallem oraculum.*, **added 837 1 900** *In
Tyrum oraculum.* Drop capitals over three lines: **1587** *SImilis* (1587–1589), **1644** *QVid* (1644–1646),
**1724** *EIulate* (1724–1726), **1787** *IOua* (1787–1789).

## Footnotes

The letters restart at a) on 836 (835 ended with z)) and run on across the three leaves (no j).

- **a)** (836; call before ***insulæ***, 1580, 20:5): `% a) Iudææ.`
- **b)** (call before ***nostra***, 1580, 20:6): `% b) Aegyptus.`
- **c)** (call before ***oppressoris***, 1590, 21:2): `% c) Assyrii.`
- **d)** (call before ***adornatur***, 1601, 21:5): `% d) epulabuntur Babylonii qua nocte capietur Babylon.`
- **e)** (call before ***leo***, 1609, 21:7): `% e) speculator, leonis more speculans.`
- **f)** (call before ***tritura***, 1617, 21:10): `% f) hos quos ego triturandos, hoc est, malis opprimendos prædico.`
- **g)** (call before ***custos***, 1622, 21:11): `% g) trepidationis summique pauoris descriptio.`
- **h)** (call before ***pernoctabitis***, 1628, 21:13): `% h) scilicet fugientes.`
- **i)** (call before ***vt sunt anni***, 1635, 21:16): `% i) certo et definito.`
- **k)** (call before ***fatidicam***, 1643, 22:1): `% k) Hierosolymam.`
- **l)** (call before ***emigra-runt***, 1649, 22:3): `% l) in exsilium.`
- **m)** (call before ***sine arcubus***, 1650, 22:3): `% m) sine prœlio. Idem ante dixerat: Non ense saucii.`
  (836's notes added as `836 1 900–911`.)
- **n)** (837; call before ***domus siluestris***, 1667, 22:9): `% n) erat a Solomone constructa domus Hierosolymis,
  in qua arma ponebantur, 3 Regum 7.`
- **o)** (call before ***cogetis***, 1669, 22:9): `% o) scilicet ad intritam.` The final stop a point with a short
  tail (6×), taken as a full stop like *educaui.*; it could be read as a comma.
- **p)** (call before ***mare***, 1733, 23:4): `% p) Tyrus.`
- **q)** (call before ***Non enixa***, 1734, 23:5): `% q) nullos iam habeo natos, perinde ac si numquam peperissem.`
  (837's notes added as `837 1 901–904`.)
- **r)** (838; call before ***Peragra***, 1752, 23:11): `% r) liquesce in lacrimas: nam Tyrus, nauium tuarum
  potestas periit.` (row 1839)
- **s)** (call before ***En terram***, 1761, 23:14): `% s) etiam Babylon ab Assyriis condita vastabitur, eamque
  hominibus desertam incolent siluani: nedum vt Tyrus tanto minor euadat.` (row 1840)
- **t)** (call before ***per claritatem***, 1829, 24:14): `% t) hoc est facti christiani: Adludit ad verba monilis
  pontificis, de quibus vide Deut. 33 super Leu.` (row 1841, joined with 1790). *pontificis,* a comma (5×); *Deut.*
  a point with a hairline.

## G./L./H. marks and asterisks

None. (The vote's `*` and `^` marks at 1589, 1590, 1622, 1628, 1650, 1669, 1789 were footnote calls or noise.)

## Rows lost, added, removed

- **Removed (2)**: 1642 (*fubfiitutM.*, the last line of ch. 22's summary *substitutus.*), 1790 (the last foot line
  of 838, joined into note t), row 1841).
- **Added (18)**: `836 1 900–911` notes a)–m), `836 1 912` catchword *cti*; `837 1 900` the centred *In Tyrum
  oraculum.* (a text line the vote lost); `837 1 901–904` notes n)–q).
- **Moved / rewritten as `%`**: 1744 catchword *creuit* (`837 1 905`, after the notes), 1838 catchword *fu-* (`838 1
  900`, after the notes), 1839–1841 notes r) s) t) re-divided one per note.
- No text line joined or split otherwise; the vote's rows are 1738's lines one for one.

## Wording doubts (1738 against 1750)

- **24:16** (1834) 1738 *agnnt*, 1750 *agunt* (turned letter).
- **24:11** (1821) 1738 *vastitáte* (accent), 1750 *vastitate*.
- **22:11** (1675) 1738 *neque in eum* (the vote had *neque meum*); 1750 *neque in eum*: agree.
- **23:19** (1782, 1784) 1738 *habeant … vnde et ad satietatem epulentur, et* (the vote had *abeant* and lost *ad
  satietatem epulentur*); 1750 the same as 1738.
- Otherwise 1738 and 1750 agree word for word (OCR noise aside).

## Omission check (against the KJV)

20:2b–24:18a read against the KJV: every clause present (20:4 "with their buttocks uncovered" = *detectis natibus*;
21:5 "anoint the shield" = *polite clipeos*; 21:7 "a chariot of asses, and a chariot of camels" = *currus asinorum,
currus camelorum*; 21:16 "according to the years of an hireling" = *vt sunt anni mercenarii*; 22:9 "the waters of the
lower pool" = *aquam inferioris piscinæ*; 22:11 "a ditch between the two walls" = *conceptaculum … inter duos muros*;
22:13 "let us eat and drink; for to morrow we shall die" = *comedamus et potemus, nam cras moriemur*; 22:24 "from the
vessels of cups, even to all the vessels of flagons" = *a peluibus vasis, ad omnia instrumenta musica* (Castellio's
reading); 23:3 "the seed of Sihor, the harvest of the river" = *fluuialis messis, niliacæ … sementis*; 23:16 "Take an
harp" = *Sume citharam*; 24:2 "as with the taker of usury, so with the giver of usury" = *qui feneratur a feneratore*;
24:13 "as the gleaning grapes" = *racematio*). Nothing missing.

## Uncertain readings for Claude to check on the page

1. **836 col. 1's verse numbers** (21:9–17, 22:2–4) are cut off by the scan: placed by sense and 1750's margin.
   Especially 21:12 *Et custos* (vs *venit*), 21:15 *excipite* (1750's numeral read as *U*), 22:2 *Tui non* (vs
   *ciuitas* or KJV's *turbarum*), 22:4 *omnes, qui in te*.
2. Starts that follow the page against the KJV: 20:3 *quemadmodum*, 20:6 *quum eiusmodi*, 21:8 *In specula* (vs
   *clamat leo*), 22:8 *homines*, 23:13 *non iam*, 24:11 *exsulat*.
3. Note o)'s final stop (*intritam.* or *intritam,*) and 1736 *educaui.*: points with short tails.
4. Misprint kept: 24:16 *agnnt*; accent *vastitáte* (24:11); note a) *Iudææ.*

## Summary

291 rows written: 273 of the vote's 275 rows in my range (1567–1841), plus 18 added. 226 kept rows changed from the
vote (text, verse marks or place). 2 removed (1642 summary line, 1790 joined into note t)). Chapters `\c 21`–`\c 24`
kept where the page's *CAPVT*s stand. Footnotes a)–t) (no j).

---

# Reader 09: rows 1842–2126 (Isaiah 24:18 *fugerit* – 28:23 *Auscultate,*, catchword *et*), leaves 839–841

Read on the whole page images (`1738-page-0839/0840/0841.jpg`), each column in bands of about ten lines at
1.1–1.5×, doubtful letters, stops, f/ſ and marks at 3–4×. 1750 (`sources/archive/1750/text.txt` about 107855–108260,
line for line with 1738 here) used only as a check on wording and on 25:4's margin. No Wikisource for these chapters;
`Isa1-66.doubts.tsv` has no rows on these leaves.

## Leaves and what is on them

- **839** (p. 765, recto; head *Cap. 24. 25. 26. ESAIAS. 765*, not in the vote). Col. 0: rows 1842–1861 (24:18
  *fugerit* – 24:23 *senatores.*), rule, *CAPVT XXV.* and its summary (*Synagogæ iudaicæ dissipatio. Fidelium salus.
  Impiorum condemnatio.*; its last line was the vote's row **1863** *#1 ImpiorttiU condemnatio.*, **removed**),
  `\c 25` (1862), rows 1864–1888 (25:1 *TE Ioua* – 25:6 *adipes adpo-*). Rows **1872** *V eu;* and **1873** *T iol*
  (labelled col. 0 lines 74–75) are OCR noise, no printed line: **removed**. Col. 1: rows 1892–1915 (25:6 *nentur* –
  25:12 *humi pessumdabit.*), rule, *CAPVT XXVI.* and summary (*Fidelium cœtus. Vnde fidelium salus, adflictiones,
  consolationes.*; its last line was the vote's row **1917** *#1 iliones , consolationes.*, **removed**), `\c 26`
  (1916), rows 1918–1936 (26:1 *Eo tempore* – 26:8 *memoriæ cu-*). Foot: notes u) x) y) z) in three lines across the
  page: the vote had the three lines as rows 1889–1891 (col. 0 lines 99–101). Written one row per note, moved after
  col. 1: 1889 = u), 1890 = x) (whole, joined across its line break *in-/terim*), 1891 = y) (whole), z) added as
  `+ 839 1 900`. Catchword ***pido.*** (row 1937, the vote's last line of col. 1, right-aligned at the column foot;
  840 begins *pido. Animo*): written `% pido.`, moved after the notes as line 901. No signature. Col. 0's margin is
  the gutter, its numerals cut to fragments; col. 1's clear.
- **840** (p. 766, verso; head *766 ESAIAS. Cap. 26. 27.*). Col. 0: rows 1938–1982 (26:8 *pido.* – 26:22 *cæsos
  operiet.*). Col. 1: *CAPVT XXVII.* and its summary (*Regnorum excidia. Christi aduentus. Pax in omnibus orbis
  partibus. Populorum ad Iouam confugium et salus.*, not in the vote), `\c 27` (1984), rows 1985–2027 (27:1 *TVnc* –
  27:12 *et clan-*). Foot: notes a)–f) in four lines: the vote had them as rows 2029–2031 (col. 1 lines 97–99) and 1983
  (col. 0 line 100, the last foot line). Written one row per note: 2029 = a), b) and c) added (`+ 840 1 900, 901`),
  2030 = d) (whole), 2031 = e) (whole), 1983 = f) (moved after col. 1, relabelled col. 1). Catchword ***gente***
  (row 2028, right-aligned; 841 begins *gente tum*): written `%`, moved after the notes as line 902. Both margins
  legible (col. 0 left; col. 1 right, partly cut but every numeral readable at least in part).
- **841** (p. 767, recto; head *Cap. 27. 28. ESAIAS. 767*; the vote's row **2032** *ap. 27. a&.* is this running
  head: **removed**). Col. 0: rows 2033–2036 (27:12 *gente tum* – *adorabunt.*), rule, *CAPVT XXVIII.* and summary
  (*Contra luxum et libidinem, vates, contra sacerdotes, pseudouates, contra vatum irrisores. Impiorum infelicitas.
  Piorum salus. Impiorum damna. Angustiæ multæ.*, not in the vote), `\c 28` (2037), rows 2038–2074 (28:1 *HEu* –
  28:10 *adloquendus est ei*). Col. 1: rows 2078–2125 (28:10 *hic populus* – 28:22 *Auscultate,*). Foot: notes g) h)
  i) k) in three lines: the vote's rows 2075–2077 (col. 0 lines 99–101). Written 2075 = g) (whole), 2076 = h), 2077 =
  i) (whole), k) added (`+ 841 1 900`). Catchword ***et*** (row 2126, right-aligned): written `%`, line 901. Col. 0's
  margin (gutter) is cut off almost wholly; col. 1's clear.

**Chapter rows.** `\c 25` (1862), `\c 26` (1916), `\c 27` (1984), `\c 28` (2037) each stand where the page's *CAPVT*
stands; kept as voted.

## Verse numbers

The vote's numbers were mostly missing on 840–841 and often misplaced elsewhere; every `#N` placed again from the
margins. Numerals stand level with, or half a line below, the line holding the start.

- **Ch. 24** (continued; 1738 numbers 23, as the KJV): **19** *Rumpetur* (1846; fragment *9* in the gutter), **20**
  *nutabit* (1848; fragment), **21** *Ac tum* (1851), **22** *vinctique* (1854), **23** *Erubescet* (1857). The vote
  had 18–21 for these (one low). As the KJV.
- **Ch. 25** (12 verses, as the KJV; col. 0's numerals cut to fragments in the gutter, col. 1's clear): **1** *TE*
  (1864), **2** *qui vrbem* (1867, the *qui* at the line end), **3** *Hanc ob* (1871), **4** *qui tenuibus* (1876:
  the 4 stands beside *rebitur ciuitas, qui tenuibus, qui*; the vote put it before the second *qui*; I put it at the
  first, since *qui tenuibus, qui sis pauperibus firmamentum* is one clause, KJV "a strength to the poor, a strength to
  the needy"; 1750 also has its 4 beside that line. **Please check**), **5** *Vt æstus* (1881), **6** *Habebit*
  (1884), **7** *Conficietque* (1892), **8** *Conficiet mortem* (1896), **9** *Itaque* (1901), **10** *Quiescet*
  (1905), **11** *passis* (1908), **12** *vsque adeo* (1911).
  **Against the KJV:** 1738's 12 begins at *vsque adeo illorum fastum manusque membrosas deprimet* (KJV 11b, "he shall
  bring down their pride together with the spoils of their hands") and runs through KJV 12. Otherwise as the KJV.
- **Ch. 26** (1738 numbers 22, the KJV 21): **1** *Eo tempore canetur carmen hoc in / Iudæa.* (1918; the
  superscription, its second line centred), **2** *VRbem* (1920), **3** *Aperite* (1922), **4** *Natura* (1924), **5**
  *Confidite* (1926), **6** *Deprimit* (1928; the 6 stands beside *Ia Ioua … sempiterni.*, half a line low), **7**
  *Iustorum* (1932), **8** *Sane* (1934), **9** *Animo* (1938, after *pido.*), **10** *Quod si* (1942), **11** *O Ioua*
  (1946), **12** *Tu Ioua* (1950), **13** *Ioua Deus* (1952), **14** *Mortui* (1955), **15** *propterea* (1957), **16**
  *Auges* (1959), **17** *Vt prægnans* (1964), **18** *Prægnantes* (1966), **19** *Reuiuiscent* (1969), **20** *Nam
  tuus* (1972), **21** *Recipe* (1974), **22** *Nam Ioua* (1977; the 22 beside *subito … Nam*).
  **Against the KJV:** 1738's 1 = KJV 1a (the superscription), 2 = KJV 1b (*Vrbem habemus potentem*), 3–5 = KJV 2–4,
  6 = KJV 5–6 (*ita vt eam pes, pedes inopum … proculcent* is KJV 6), 7–14 = KJV 7–14a, 15 (*propterea tu eos pœnis
  euertes*) = KJV 14b, 16 = KJV 15–16 (*Ioua, in aduersis habetur tui cura* is KJV 16), 17–19 = KJV 17–19a, 20 (*Nam
  tuus ros*) = KJV 19b, 21 (*Recipe te*) = KJV 20, 22 = KJV 21.
- **Ch. 27** (1738 numbers 12, the KJV 13): **1** *TVnc* (1985), **2** *Tunc eam* (1990), **3** *Non sum* (1994),
  **4** *alioqui* (1998), **5** *Erit, quum* (2000), **6** *Numquid* (2003), **7** *Eam* (2006), **8** *Quapropter*
  (2009), **9** *Nam vrbs* (2015), **10** *quoniamque* (2021; the 10 between *crematum veniant: quoniamque* and
  *indocilis*), **11** *Ac tum* (2025), **12** *et clangente* (2027; the 12 beside *et clan-* / the catchword).
  **Against the KJV:** 1738's 2 = KJV 2–3, then 3–9 = KJV 4–10, 9 runs through KJV 11a (*Nam vrbs … crematum
  veniant*), 10 (*quoniamque indocilis est populus*) = KJV 11b, 11 = KJV 12, 12 = KJV 13.
- **Ch. 28** (to 1738's 22 on these leaves): col. 0's numerals (1–10) are lost in the gutter of 841; only fragments
  show beside *bustusque* (2), *decidua* (4) and *lum ibi* (10). 1750's OCR gives no margin here. Placed by sense and
  the KJV: **1** *HEu* (2038), **2** *ecce fortis* (2042, fragment), **3** *Pedibus* (2047), **4** *accidetque*
  (2049, fragment), **5** *Tunc erit* (2054), **6** *mensque* (2057, after a wide space), **7** *At isti* (2059),
  **8** *quippe* (2064), **9** *Quem docebit* (2066), **10** *Nam ridiculo* (2073, fragment). Col. 1's clear: **11**
  *suntque* (2081), **12** *Quamobrem* (2087), **13** *et ita vobis* (2091: the 13 level with *morte fœdus, et ita
  vobis prospe-*, after a wide space), **14** *Quocirca* (2095), **15** *statuamque* (2100), **16** *rescindeturque*
  (2104), **17** *ac,quamdiu* (2108), **18** *Erit enim* (2112), **19** *angustiusque* (2114), **20** *Nam vt* (2116),
  **21** *Quamobrem nolite* (2121), **22** *Auscultate* (2125).
  **Against the KJV:** 1738's 10 is at KJV 11 (fragment), so one KJV verse is joined in 1–9: I took it to be KJV 10
  (*ita vt ad præcipe, præcipe …*, a clause of the sentence *Deliculos … remotos, ita vt …*), so 1738's 9 = KJV 9–10;
  6–8 placed at the KJV's starts. **Please check 3 and 5–9 if a better scan is available.** 1738's 10 = KJV 11–12, 11
  = KJV 13, 12 (*Quamobrem audite … qui dicitis, percussisse vos cum morte fœdus,*) = KJV 14–15a, 13 (*et ita vobis
  prospexisse cum orco …*) = KJV 15b, 14–20 = KJV 16–20a … : 14 = 16, 15 = 17, 16 = 18, 17 = 19, 18 = KJV 20a, 19
  (*angustiusque tegumentum*) = KJV 20b, 20 = KJV 21, 21 = KJV 22, 22 = KJV 23.

## Letters lost in the gutter or to the paper

No text letter lost. Faint grey specks (not ink) before *adeo* (1858), after *telluris.* (1846) and before *pas-*
(1908), zoomed at 3–4×. A dotted vertical mark (an inked space or rule) after *Israel* (2002) and after *perditi*
(2034), and a faint stroke before *populi* (1948): not text.

## Misprints and odd forms kept as printed

- **Note call *g* for note *f)***: on 840 the call before *a fluminis* (2025, 27:12) is printed ***g*** (zoomed 4×),
  but 840's last note is ***f) Euphratis.*** and no *f* call stands on the page; 841's call *g* (before *Deliculos*)
  has its note *g)*. A misprinted call; the note hangs on *a fluminis alueo*.
- Note x) on 839: a small raised tick, like an apostrophe, stands before ***æstu*** (*Deus quasi 'æstu stirpes*,
  zoomed 3×): not written (no sense as a mark); please look.
- Row 2119 ***faciendum;*** a semicolon (the vote had a comma); row 2100 ***properabit,)*** comma inside the
  parenthesis, as printed.
- Commas with no space after them, kept: 1929 *terram,deie-*, 1993 *eam,ne*, 2026 *fluuium,et*, 2093 *inuadat,quip-*,
  2108 *ac,quamdiu … grassabitur,vos*, note b) *Psalmo,90 18.*, note d) *terra,qua*. Note k) and z) end with a comma
  (*mirabile,*, *Ioua,*), as printed.
- Tight settings written with their space: 1842 *et qui*, 1843 *ex fouea*, 1954 *ter te*, 2078 *in eo*, note d) *vt
  ros* (*vtros*, with a broken sort between).
- Italic colon/question marks (1903 *seruauit:*, 2006 *occisione?*, 2068 *intelligat?*, 2083 *cipe:*): written as
  plain stops.
- Row 1858: nothing before *adeo* (speck). Row 2081 ***eis*** (zoomed 3×; the vote *cis*). Row 2057 ***mensque***
  (the vote *meusque*; 1750 *mensque*).
- f and long s zoomed: 1899 ***sui*** (long s, nub left only; the vote *fui*); 2007 *so-/nans*; 1982 *cæsos*
  (the vote *esses*); 2104 *rescindeturque*; the rest as the sense and the crossbars give.
- Line-end hyphens set as raised dots written as hyphens.

## Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: 1864 ***TE*** (T over three
lines), 1920 ***VRbem*** (V over three lines; above it the superscription *Eo tempore canetur carmen hoc in* flush and
*Iudæa.* centred), 1985 ***TVnc*** (T over three lines), 2038 ***HEu*** (H over three lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 839: **u)** *fastus et violentia.* (call before *spiritus*, 1880); **x)** *Deus quasi æstu stirpes, superbos
  exstirpat, suos interim contra æstum illum quasi nubis vmbra tegens.* (before *æstus*, 1881); **y)** *iusta gens ad
  permanendum creata.* (before *Natura*, 1924); **z)** *Ia idem qui Ioua,* (before *Ia*, 1927).
- 840 (the letters restart after z): **a)** *in hac vita, in qua est pœnitentiæ locus.* (before *in terra
  correctionis*, 1943); **b)** *vide Psalmo,90 18.* (before *qui nobis*, 1951); **c)** *scil. improbi in priore
  resurrectione. Vide Apoc. 20.* (before *Mortui*, 1955); **d)** *vt ros herbas, sic tu manes in vitam elicis deiecta
  et reclusa terra,qua teguntur.* (before *tuus*, 1972); **e)** *Hos duos versus non intelligo, ideoque de mea
  translatione dubito.* (before *Numquid*, 2003); **f)** *Euphratis.* (call printed *g*, before *a fluminis*, 2025).
- 841: **g)** *non plus intelligunt, quam infantes, qui docendi sunt balbutiendo, et syllabas præeundo.* (before
  *Deliculos*, 2068); **h)** *non prius intelligetur quam sentiatur.* (before *vexatio*, 2111); **i)** *mendacium, in
  quo tamquam in lecto iacetis, non vos proteget.* (before *Erit*, 2112); **k)** *ingens et mirabile,* (before
  *insuetum*, 2118, the call after *facinus,*). 841 ends at k).

No *G.*, *L.*, *H.* marks and no asterisks on these leaves.

## Lost, added and removed rows

- Removed (5): 1863 and 1917 (the last lines of the summaries of 25 and 26), 1872 and 1873 (OCR noise), 2032 (841's
  running head).
- Added (4): `+ 839 1 900` (note z), `+ 840 1 900–901` (notes b, c), `+ 841 1 900` (note k).
- Written as `%` and moved: 1889–1891 (839's notes), 1937 (catchword *pido.*), 1983 and 2029–2031 (840's notes), 2028
  (catchword *gente*), 2075–2077 (841's notes), 2126 (catchword *et*). The vote had joined notes across their line
  breaks; each row now holds one whole note.
- Word lost by the vote: 2068 *Deliculos,* (the vote *s et*), restored from the page (1750 has it).

## Wording doubts

None found where 1738 and 1750 differ in more than spelling. 1750 lacks 1738's comma in 1844 *nam,* (1750 *nam
patefactis*) and has *eis*, *mensque*, *Deliculos* as 1738 does. 1750 *properabit)* without 1738's comma.

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB in the
mapping above. Nothing the Hebrew has is missing from the page; no clause lost in the reading.

## Summary

284 rows written (280 of the vote's 285 rows in range, less 5 removed, plus 4 added); 232 of the vote's rows changed
(mostly OCR letters, ſ/f, æ, stops, verse numbers, note calls taken out, note rows rewritten).

---

# Reader 10: rows 2127–2406 (Isaiah 28:23 *et meam vocem* – 31:5 *Hieroso-*, catchword *lymam:*), leaves 842–844

Read on the whole page images (`1738-page-0842/0843/0844.jpg`), each column in bands of about fifteen lines at 1.4×,
doubtful letters, stops, accents and f/ſ at 3–4×. 1750 (`sources/archive/1750/text.txt` about 108290–108700, line
for line with 1738 here) used only as a check on wording and, where 1738's margin is cut, on the verse numerals. No
Wikisource for these chapters; `Isa1-66.doubts.tsv` has no rows on these leaves.

## Leaves and what is on them

- **842** (p. 768, verso; head *768 ESAIAS. Cap. 28. 29.*, not in the vote). Col. 0: rows 2127–2146 (28:22 *et meam
  vocem audite* – 28:27 *ratione magnus est.*), rule, *CAPVT XXIX.* and its summary (*Proxima Hierosolymæ ruina.
  Iudæorum stupor et reiectio. Inter alienos euangelium. Gentes Christi munus celebrantes.*; its last line was the
  vote's row **2148** *#1 Genta Chrifii mums cclebranut.*, **removed**), `\c 29` (2147), rows 2149–2169 (29:1 *HEu* –
  29:7 *turbæ contra*). Col. 1: rows 2170–2216 (29:7 *Leodeum* – 29:18 *libri, et*). Foot: notes l)–q) in four lines
  across the page: the vote had them as rows 2217–2220 (col. 1 lines 98–101), joined across lines. Written one row per
  note: 2217 = l) (whole, joined across *tri-/turat*), 2218 = m) (whole, *do-/cente*), 2219 = n), 2220 = o) (whole,
  *dignu-/m*), p) and q) added (`+ 842 1 900, 901`). Catchword ***ex*** (right-aligned at col. 1's foot, cut at the
  page edge to *e*; 843 begins *ex caligine*): not in the vote, added `+ 842 1 902` `% ex`. No signature. Col. 0's
  margin (left) clear; col. 1's margin (right) is off the scan: no numeral visible from 29:8 to 29:18.
- **843** (p. 769, recto; head *Cap. 29. 30. ESAIAS. 769*, not in the vote). Col. 0: rows 2221–2242 (29:18 *ex
  caligine* – 29:24 *disciplinam.*), rule, *CAPVT XXX.* and its summary (*Contra Iudæos vates. Ab Aegyptiis auxilium
  frustra postulatum. Hostes iouani verbi Iudæorum proceres. Assyrii dissipandi.*, not in the vote), `\c 30` (2243),
  rows 2244–2264 (30:1 *HEu* – 30:6 *tigresque sunt,*). Col. 1: rows 2265–2313 (30:6 *item viperæ* – 30:18 *Atque
  eam*). Foot: notes a) b) (two lines; not in the vote): added `+ 843 1 900, 901`. Signature and catchword ***Ccc***
  … ***ob*** (row 2314, the vote's *Ccc ob*): written `% Ccc ob`, moved after the notes as line 902. Col. 0's margin is
  the gutter, cut to slivers (tips only beside 2222, 2225, 2231); col. 1's clear.
- **844** (p. 770, verso; head *770 ESAIAS. Cap. 30. 31.*: the vote's row **2363** *r. 30. 3 1* (labelled col. 1
  line 3) is this running head: **removed**). Col. 0: rows 2315–2362 (30:18 *ob caussam* – 30:29 *ire per-*). Col. 1:
  rows 2364–2379 (30:29 *gunt* – 30:33 *incendente.*), rule, *CAPVT XXXI.* and its summary (*Infirma ex Aegypto
  præsidia. A Ioua virtus et victoria pro Sione et pro Hierosolyma. Detestanda simulacra. Assyrius a Ioua
  profligandus.*, not in the vote), `\c 31` (2380), rows 2381–2405 (31:1 *VAe* – 31:5 *Hieroso-*). Foot: notes c)–f)
  in three lines (not in the vote): added `+ 844 1 900–903`. Catchword ***lymam:*** (row 2406, which the vote took as
  a text line 98; right-aligned under col. 1, and 845 begins *lymam: et ita proteget*): written `% lymam:`, moved after
  the notes as line 904. Col. 0's margin clear; col. 1's (right) off the scan, and the scan cuts the last letter or
  stop of several col. 1 lines (below).

**Chapter rows.** `\c 29` (2147), `\c 30` (2243), `\c 31` (2380) each stand where the page's *CAPVT* stands; kept as
voted.

## Verse numbers

The vote had almost none right on these leaves (many missing, the rest on the wrong word or with wrong numbers, e.g.
*#4 nolit*, *#5 defleflite*, *#7 immo*); every `#N` placed again.

- **Ch. 28** (continued; 1738 numbers 27, the KJV 29): margin clear. **23** *Num semper* (2128; the 23 beside *mea
  audite dicta. Num semper*), **24** *Nonne* (2131), **25** *Neque enim* (2137), **26** *Panificia* (2140), **27**
  *Hoc quoque* (2143). With reader 09's 22 at *Auscultate* (KJV 23): 1738's 23 = KJV 24, 24 = KJV 25–26 (*suo eum Deo
  ad rationem instruente ac docente* is KJV 26), 25 = KJV 27, 26 = KJV 28, 27 = KJV 29.
- **Ch. 29** (24 verses, as the KJV): col. 0's margin clear: **1** *HEu* (2149), **2** *et Leodeum* (2152), **3** *et
  te obsidens* (2154), **4** *vt deiecta* (2156), **5** *Sed hostium* (2160), **6** *ab armipotente* (2164), **7** *Ac
  quod in* (2167). Col. 1 (842) has no margin on the scan, and col. 0 of 843 only slivers; **placed by sense and the
  KJV** (1750's OCR gives no numerals for 8–18 either; it shows 21–24 beside the same lines as mine): **8** *Vt enim*
  (2172), **9** *Dubitate* (2181), **10** *Nam vos* (2183), **11** *vt sit vobis* (2187), **12** *rursum si* (2192),
  **13** *Ergo sic* (2194), **14** *propterea* (2200), **15** *Væ, qui* (2204), **16** *O vos* (2208), **17** *E-/nimuero*
  (2212), **18** *au-/dientque* (2215), **19** *adquirentque* (2222, sliver), **20** *quippe deletis* (2225, sliver),
  **21** *qui verbis* (2228), **22** *Quare* (2231, sliver), **23** *sed quum* (2235), **24** *quumque* (2240). As the
  KJV. **Please check 8–18 if a scan with the right margin of 842 exists.**
- **Ch. 30** (33 verses, as the KJV): **1** *HEu* (2244), **2** *qui pergunt* (2249), **3** *Verum* (2253), **4**
  *Fuerunt* (2255), **5** *pudet omnes* (2257) (1–5 in the gutter, placed by sense; 1750 has 3, 4, 5 beside the same
  lines), **6** *In iumenta australia oraculum.* (2262; see below), then col. 1's clear numerals: **7** *Aegyptii*
  (2269), **8** *Nunc i* (2273), **9** *videlicet* (2276), **10** *qui præuidentibus* (2279), **11** *deflectite*
  (2283), **12** *Quamob-* (2285), **13** *pro-/pterea* (2289; the 13 beside *que confiditis ac innitimini: pro-*),
  **14** *et quidem* (2294), **15** *Quum enim* (2300), **16** *at-/que ita dicitis* (2304; see below), **17** *ac
  milleni* (2309), **18** *Atque eam* (2313), then 844 col. 0's clear margin: **19** *Nam in Sione* (2319), **20**
  *Quumque* (2323), **21** *et auribus* (2328), **22** *Fœdabitisque* (2331), **23** *Dabit* (2334), **24** *Tum*
  (2337), **25** *eruntque* (2342), **26** *Erit* (2346), **27** *Ecce* (2350), **28** *et fla-/tus* (2354; the 28
  beside *et lingua igni voraci similis, et fla-*), **29** *Carmine* (2359); col. 1 off the scan, placed by sense (1750
  has 30–33 beside the same lines): **30** *so-/nabitque* (2364), **31** *Nam Iouæ* (2369), **32** *ac quacumque*
  (2371), **33** *Est enim* (2375).
  - **30:6** stands where 843's gutter has cut every numeral. The KJV's 6 begins with *The burden of the beasts of the
    south*, so I put it at the indented line *In iumenta australia oraculum.*; **1750's 6 stands beside the next line,
    *Per difficilem*.** Please check.
  - **30:16**: the 16 is level with *que ita dicitis: immo fugiemus* (a line opening mid-word, *at-/que*). I put 16 at
    *at-* (KJV 16 "But ye said, No"), so 15 ends *recusatis,* (KJV "and ye would not"); the alternative is *immo*.
    Please check.
  - **30:28**: the numeral stands beside *et lingua … et fla-*; *et lingua igni voraci similis* is KJV 27, so 28 at
    *et fla-*.
- **Ch. 31** (to 5 on these leaves; margin off the scan; placed by sense): **1** *VAe* (2381), **2** *Et ipse*
  (2387), **3** *Et Aegyptii* (2392), **4** *Sic enim* (2397), **5** *Vt aues* (2404). As the KJV. (Seen in passing:
  845's first column has a numeral *5* (gutter-cut, perhaps 6) beside *iens liberet ac defendat. Redite*; for reader
  11.)

## Letters lost in the gutter or at the page edge

- 842 col. 1's right edge cuts line ends: *au[t]* (2207), *scilice[t]* (2208), *d[e]* (2209), *aucto[re]* (2210),
  *adpel[-]* (2211), *E[-]* (2212), *pos[t]* (2213), *Carmelu[m]* and its stop (2214; comma written, as 1750), *au[-]*
  (2215), *e[t]* (2216), the catchword *e[x]*; footnotes *tri[-]*, *do[-]*, *dignu[m]*, *repudiatu[m]* and its stop
  (full stop written). Written whole; the words are sure.
- 844 col. 1's right edge cuts the hyphens and stops of most lines: *so[-]*, *maiestatis[,]*, *osten[-]*, *gran[-]*,
  *transi[-]*, *incutiet[,]*, *eo[-]*, *de[-]*, *ordina[-]*, *lateque*, *ar[-]*, *sulphureo*, *incendente[.]*, *Aegy[-]*,
  *confi[-]*, *Io[-]*, *sapi[-]*, *ne[-]*, *consurget[-]*, *do[-]*, *auxilium[.]*, *dii[;]*, *spiri[-]*, *exten[-]*,
  *concidet[-]*, *conficientu[r]*, *Ioua[:]*, *iu[-]*, *pa[-]*. Written with 1750's stops where one is lost: **2392
  *dii;*** and **2397 *Ioua:*** are 1750's (the edge shows nothing); please check if a better scan exists.
- No letter lost in col. 0 of any leaf.

## Misprints and odd forms kept as printed

- Commas with no space after them: 2129 *seminandum,humum*, 2153 *angam,eoque*, 2313 *ce,aut*, 2319 *pendent,beati*.
- 2184 ***obruit vo-***: no comma after *obruit* (zoomed 2×; 1750 *obruit,*).
- 2193 *illitterato:* a colon (1750 a comma); 2208 *nouit:* a colon (1750 a question mark); 2189 *literarum* with one t
  beside *litteras* (2194) and *illitterato*: as printed.
- 2135 ***suo eum Deo*** (zoomed 3×; 1750 also *eum*; the sense wants it, "his God instructing him").
- 2242 ***disciplinam.*** ends ch. 29: the stop is a round blob with a short tail (zoomed 4×); I took it as a full stop.
  Please look.
- 2316 *Ioua,* is followed by a small raised speck (*Ioua ,·*), zoomed 4×: not written.
- 2361 *citur* (*indi-/citur*): its c is an inked blob; the sense is sure.
- 2281 *effamini*: marks above *mi* (zoomed 4×) look like ink, not accents; not written.
- 2349 *sui* (*Ioua sui populi*; the vote *(hi*): the long s/f stroke is faint; the sense gives *sui*.
- Italic colons (2234 *erubescent:*, 2257 *legati:*, 2282 *fallacias:*, 2283 *via:*, 2308 *persequentur:*) written as
  plain colons.
- Note b) ***dè silua***: a grave accent on *de* (zoomed 3×), written *dè*.
- Note c) ends *1. ed.* (the figure set like an I): a note citing the first edition, written whole.
- Notes o) and p) end with a comma (*vt dignum est,*, *nulla sit,*: zoomed 3×, tails below the line), as printed;
  *sit* is long s (no crossbar to the right).
- **Note letters on 843 restart at a)** after 842's q): 842 has l)–q), 843 a) b), 844 c)–f). As printed.
- Tight settings written with their space: 2207 *ecquis nos*, 2317 *quippe qui*, 2364 *ad numen*.

## Paragraph indents and drop capitals

One indent: row **2262** *In iumenta australia oraculum.* (30:6, a heading line set in from the left, the next line
*Per difficilem* flush). No other indent on the three leaves (each column's left edge checked). Drop capitals: 2149
***HEu*** (H over three lines), 2244 ***HEu*** (H over three lines), 2381 ***VAe*** (V over three lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 842: **l)** *vt agricola omnibus suis operibus ordine et ratione perfunctus, postremo triturat: sic Deus postremo
  puniet.* (call before *Num*, 2128); **m)** *idem faciet Deus, quod agricola ipso docente facit.* (after *terit*,
  before its stop, 2143); **n)** *hoc est altero abhinc anno, vt patet cap. 32, 10.* (before *addite*, 2150); **o)** *vt
  dignum est,* (before *Leodeo*, 2153); **p)** *nulla sit,* (before *prudentia*, 2204); **q)** *extranei ad Christum
  se conuertent a Iudæis repudiatum.* (before *Libanus*, 2214).
- 843: **a)** *Hierosolymam.* (before *istam*, 2271); **b)** *paucissimi, vt si vna arbor dè silua restet ad
  faciendam malum.* (before *quasi nauis*, 2312).
- 844: **c)** *Nam sionio populo Hierosolymis habitante. 1. ed.* (before *Nam in Sione*, 2319); **d)** *videntur
  secta eorum capita, quæ in aqua sunt vsque ad collum.* (before *vsque secat*, 2356); **e)** *vt ventilantur, quæ vana
  sunt.* (before *vanitatis*, 2356); **f)** *duriter, sicut frenantur equi de via deflectentes.* (before
  *aberrationis*, 2358).

## G./L./H. marks and asterisks

No *G.*, *L.*, *H.* marks. One asterisk: before ***adquirentque*** (2222, 29:19), no note for it: taken out.

## Lost, added and removed rows

- Removed (2): 2148 (the last line of ch. 29's summary), 2363 (844's running head).
- Added (9): `+ 842 1 900–902` (notes p, q; catchword *ex*), `+ 843 1 900–901` (notes a, b), `+ 844 1 900–903`
  (notes c–f).
- Rewritten and moved: 2217–2220 (842's notes, one note per row), 2314 (`% Ccc ob`, line 902), 2406 (`% lymam:`, the
  catchword, line 904).
- The vote's 2312/2313 (*quasi nau-* / *is t in colle pertica. Atque eam*) had lost most of two lines: read as *quasi
  nauis malus in montis verti-* / *ce,aut in colle pertica. Atque eam*. 2371/2372: the vote ran *transi-* into the
  next line; split as printed (*fixa transi-* / *bit virga*).

## Wording doubts

None where 1738 and 1750 differ in more than spelling or stops. Differences in stops only: 2184 (1738 no comma after
*obruit*), 2193 *illitterato:* (1750 comma), 2208 *nouit:* (1750 ?), 2244–2245 and 2306 (1738's commas inside the
parentheses, *(inquit Ioua,)*, *(itaque fugietis,)*; 1750 none), 2287 *vos,* (1750 none), 2183 *titubantes.* (1750
comma). 1750 *acquirentque*, *appetitus*, *appellet* where 1738 has *adq-*, *adp-*.

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB as
mapped above (28:24–29; 29:1–24; 30:1–33; 31:1–5a). Nothing the Hebrew has is missing from the page; no clause lost
in the reading.

## Summary

287 rows written (278 of the vote's 280 rows in range, less 2 removed, plus 9 added); 226 of the vote's rows changed
(OCR letters, ſ/f, æ, stops, verse numbers, note calls and the asterisk taken out, note and catchword rows rewritten).

---

# Reader 11: rows 2407–2682 (Isaiah 31:5 *lymam: et ita proteget* – 36:4 *qua tu*, catchword *confi-*), leaves 845–847

Read on the whole page images (`1738-page-0845/0846/0847.jpg`), each column in bands of about fifteen lines at
1.3–1.5×, doubtful letters, stops, accents, f/ſ and margin numerals at 4–7×. Reading sheets used only to identify
row 2623. 1750 (`sources/archive/1750/text.txt` about 108690–109060, line for line with 1738 on these leaves) used as
a check on wording and, where 1738's margin is in the gutter, on the verse numerals. No Wikisource for these
chapters; `Isa1-66.doubts.tsv` has no rows on these leaves.

## Leaves and what is on them

- **845** (p. 771, recto; head *Cap. 31. 32. ESAIAS. 771*, not in the vote). Col. 0: rows 2407–2421 (31:5 *lymam: et
  ita proteget* – 31:9 *Hierosolymis.*), rule, *CAPVT XXXII.* and its summary (*Principis pii regnum. Sapiens, auarus
  nobilis. Ad mulieres vaticinium. Pacis vaticinium.*, not in the vote), `\c 32` (2422), rows 2423–2451 (32:1
  *REgnabit* – 32:11 *Pa-*). Col. 1: rows 2453–2479 (32:11 *uete quietæ* – 32:20 *pedem.*), rule, *CAPVT XXXIII.*
  and its summary (*Minæ in vastatores. Iouæ clementia, maiestas. Iustus homo ac verus, is integer et felix. Oraculum
  de Hierosolymæ pace.*, not in the vote), `\c 33` (2480), rows 2481–2497 (33:1 *O Tu* – 33:6 *sa-*). Foot: notes
  g) h) in one line across the page: the vote had them as row 2452 (labelled col. 0 line 52): written 2452 = g),
  h) added (`+ 845 1 901`), both moved after col. 1 (lines 900–901). Signature and catchword ***Ccc 2*** … ***pien-***
  (row 2498): `% Ccc 2 pien-`, line 902. Col. 0's margin is the gutter (numerals cut or hidden from 32:2 on); col.
  1's (right) clear.
- **846** (p. 772, verso; head *772 ESAIAS. Cap. 33. 34.*, not in the vote). Col. 0: rows 2499–2544 (33:6
  *pientia* – 33:20 *abrumpentur:*). Col. 1: rows 2546–2559 (33:21 *quin ibi* – 33:25 [KJV 24] *ea manenti.*), rule,
  *CAPVT XXXIIII.* (so printed) and its summary (*Ad creaturas omnes vatis oratio. Iouana in Idumæos ira, plagæ, pro
  Sione patrocinium. Idumææ excisio. Iouanus liber veritatis.*, not in the vote), `\c 34` (2560), rows 2561–2585
  (34:1 *ACcedite* – 34:7 *con-*). Foot: notes i)–q) in five lines across the page; the vote had them as rows
  2587–2590 (col. 1 lines 95–98) and 2545 (labelled col. 0 line 99: the fifth line), several notes to a row. Written
  one row per note: 2587 = i), k) and l) added; 2588 = m), n) added; 2589 = o) (whole, across two lines); 2590 = p)
  (whole, *ho-/stium*); 2545 = q), moved here (lines 900–907). Catchword ***sper-*** (row 2586, which the vote took as
  a text line 94; right-aligned under col. 1; 847 begins *spergetur*): `% sper-`, line 908. No signature. Col. 0's
  margin (left) clear; col. 1's (right) is the gutter, no numeral visible.
- **847** (p. 773, recto; head *Cap. 34. 35. 36. ESAIAS. 773*, not in the vote). Col. 0: rows 2591–2627 (34:7
  *spergetur* – 34:17 *ris.*), rule, *CAPVT XXXV.* and its summary (*Gaudia noua, Iouæ maiestas, vltio in suos hostes.
  Consolationes adflictorum variæ, securitas. Pax in Sione.*, not in the vote), `\c 35` (2628), rows 2629–2636 (35:1
  *LAetabuntur* – 35:3 *ma-*). Col. 1: rows 2638–2663 (35:3 *nus languidas* – 35:10 *gemitu.*), rule, *CAPVT XXXVI.*
  and its summary (*Senacheribus contra Iudæos. Rabsacis ad Hierosolymitanos oratio, minæ, iurgia, insolentia. Legati
  ad Ezechiam redeuntes.*; its last word *tes.* was the vote's row **2623** *res.* (labelled col. 0 line 82):
  **removed**), `\c 36` (2664), rows 2665–2681 (36:1 *ANno* – 36:4 *qua tu*). Foot: notes r) s) t) in one line: the
  vote's row 2637 (labelled col. 0 line 101) = r); s), t) added (lines 900–902). Signature and catchword ***Ccc 3***
  … ***confi-*** (row 2682): `% Ccc 3 confi-`, line 903. Col. 0's margin (left, gutter) shows only the numerals'
  right halves; col. 1's (right) clear.

**Chapter rows.** `\c 32` (2422), `\c 33` (2480), `\c 35` (2628), `\c 36` (2664) stand where the page's *CAPVT*
stands; kept. **`\c 34`: the vote has it, as row 2560, but labelled `\c 30`**: corrected to `\c 34` (846 col. 1,
where *CAPVT XXXIIII.* stands); so no row added for it.

## Verse numbers

The vote's numbers were almost all wrong on these leaves (it restarts at #2 after each chapter's #1, e.g. *#2
Redite*, *#5 donec*, *#2 Audite*, *#7 Potentem*); every `#N` placed again.

- **Ch. 31** (continued; 9 verses, as the KJV). 845 col. 0, gutter margin: the numeral beside *iens liberet ac
  defendat. Redite* is printed **5**, whole (zoomed 7×: flag top, straight left stem, bowl open at the lower left;
  paper shows between it and the gutter edge, and the *7* two lines below stands at the same place uncut). It cannot
  be 5 (31:5 began on 844 at *Vt aues*; 7 follows), so it is a **misprinted 6**: written **#6** *Redite* (2408).
  **7** *Nam eo tempore* (2410, numeral clear), **8** *cadet-* (2413, right half of the 8), **9** *ipse præ ter-*
  (2417, right edge of the 9 beside *eiusque deleta pube, ipse*; KJV 9 "he shall pass over to his strong hold").
- **Ch. 32** (20 verses, as the KJV). Col. 0's margin is the gutter: only a fragment beside *bunt, eritque* (2).
  Placed by sense, the KJV and 1750's numerals (1750 shows 4, 6, 7, 8, 9 beside the same lines): **1** *REgnabit*
  (2423), **2** *eritque* (2425), **3** *ne-/que* (2429), **4** *et temerariorum* (2432), **5** *Non iam* (2435), **6**
  *Nam vesanus* (2437), **7** *Auarus* (2441), **8** *At nobilis* (2445), **9** *Mu-/lieres* (2446), **10** *Aliquanto*
  (2449), **11** *Pa-/uete* (2451). Col. 1, margin clear: **12** *In elegan-/ti agro* (2455), **13** *quinimmo* (2458),
  **14** *munitione* (2461), **15** *donec* (2465), **16** *habitabitque* (2468), **17** *et erit iustitiæ* (2470),
  **18** *manebitque* (2472), **19** *Grandinabit* (2475), **20** *Fe-/lices* (2476).
  - Where 1738 differs from the KJV: 1738's 13 begins at *quinimmo* (the KJV's 13 at *in terra mei populi*, which is
    in 1738's 12); 1738's 14 begins at *munitione* (the KJV's 14 at *quippe arce deserta*, which is in 1738's 13).
    Both numerals stand level with their lines, beside the wide space before the word.
- **Ch. 33** (1738 numbers 25, the KJV 24). 845 col. 1, clear: **1** *O Tu* (2481), **2** *Ioua miserere* (2486),
  **3** *Ad turbæ* (2489), **4** *et tamen* (2491), **5** *Extollendus* (2494), **6** *vt tui temporis* (2496). 846 col.
  0, clear: **7** *Ecce* (2500), **8** *desolata* (2502), **9** *luget* (2505), **10** *Iam surgam* (2509; numeral half
  a line high, beside *spoliatusque*), **11** *vos* (2510), **12** *Eruntque* (2513), **13** *Audite* (2515), **14**
  *Pa-/uent* (2517), **15** *Qui* (2521), **16** *Is* (2527), **17** *Regem* (2530), **18** *et attonito* (2532: the
  18 stands beside *gitabis animo. Vbi est scriba?*, a line opening mid-word, so the verse begins on the line above;
  KJV 18 "Thine heart shall meditate terror"), **19** *Potentem* (2535), **20** *Adspi-/cies* (2538). 846 col. 1 is in
  the gutter: **placed by sense and 1750** (whose numerals 1–20 match every one of 1738's visible ones): **21** *quin
  ibi* (2546), **22** *Nam Ioua* (2550), **23** *Remissi* (2552), **24** *at-/que ita multa* (2554), **25** *nec
  ægrotare* (2557). 1750 has 24 beside *suam, neque velum extendent, at-* and 25 beside *piant: nec ægrotare*; so
  1738's 23–24 = KJV 23, 1738's 25 = KJV 24. **Please check 21–25 if a scan with 846's gutter margin exists.**
- **Ch. 34** (17 verses, as the KJV). 846 col. 1 in the gutter, placed by sense and the KJV (1750's OCR gives no
  numerals here): **1** *ACcedite* (2561), **2** *Nam incensus* (2565), **3** *ita vt,* (2567), **4** *tabescentque*
  (2570), **5** *Etenim* (2574), **6** *Iouæ gladius* (2577), **7** *occumbentque* (2583). 847 col. 0 (gutter; right
  halves of the numerals visible): **8** *quoniam* (2592), **9** *Ergo* (2594), **10** *noctes* (2597), **11**
  *Occupabunt* (2601), **12** *Eius* (2604), **13** *crescentque* (2607), **14** *Occurrentque* (2611), **15** *Illic
  bubo* (2614), **16** *Sciscitamini* (2617), **17** *atque* (2621; the 17 beside *dat,et spiritus … atque*; KJV 17
  "And he hath cast the lot").
- **Ch. 35** (10 verses, as the KJV, but two starts differ). 847 col. 0 (gutter): **1** *LAetabuntur* (2629), **2**
  *Florebit* (2631), **3** *Confirmate* (2636, a fragment). Col. 1, clear: **4** *dicite* (2639), **5** *Tunc* (2643),
  **6** *Nam e-/rumpet* (2646), **7** *ita vt stagnent* (2648), **8** *Erit autem* (2652), **9** *Non erit* (2656),
  **10** *et sempiterna* (2660).
  - 1738's 6 stands level with *uabitque lingua muti. Nam e-* (wide space before *Nam*): 1738's 5 = KJV 5 + 6a
    (*tunc cerui ritu … muti*); 1738's 6 begins at KJV 6b ("for in the wilderness shall waters break out").
  - 1738's 10 stands level with *Sionem, ouantes: et sempiterna*: *Iouæque clientes reuersi venient in Sionem,
    ouantes* (KJV 10a) is in 1738's 9.
- **Ch. 36** (to 4 on these leaves; col. 1 margin clear): **1** *ANno* (2665), **2** *eisque captis* (2669), **3**
  *prodiit* (2674), **4** *ad quos* (2678). As the KJV.

## Letters lost in the gutter or at the page edge

None in the text: 846's col. 1 right edge and 845's and 847's col. 0 left edge cut only margin numerals. All words
whole.

## Misprints and odd forms kept as printed

- Commas or colons with no space after them: 2446 *cernit,et*, 2484 *vastationem,vastaberis*, 2551 *noster,Ioua*,
  2571 *copiæ,et*, 2621 *dat,et*, 2620 *derabitur:quoniam* (the colon set after a space and tight to *quoniam*).
- 2639 ***festi*** (*festi-/nis*): no hyphen at the line end (zoomed 5×; nothing after the *i* before the margin's 4).
- 2658 ***redemti*** as printed. 2478 ***immitentes*** with one *t* (1750 *immittentes*). 2458 *quinimmo* (1750
  *quinimo*). 2493 *adpeti* (1750 *appeti*).
- 2502 ***acerbe***: the *c* has an ink blob in its bowl and looks like *e* at low zoom (vote and 1750 *acerbe*); at 7×
  it has no e-bar, a filled *c*. Written *acerbe*.
- 2673 ***in semita***: the *n* is broken, only its right stem printed (*i ı*); written *in*.
- 2670 *magnis*: the *g* damaged; sure.
- **Line-final *i* with an arched mark** where the dot should be: 2486 *nostri*, 2494 *qui*, 2501 *legati*, 2655
  *stulti*, 2678 *huiusmodi* (zoomed 5× on *nostri*: an arc like a circumflex, wider than the round dots of the
  other *i*s on the line). It falls only on the last letter of a full line, so I take it as the type's or the
  justification's, not an accent: written plain. **Please look** (if it is a circumflex, *î* in five places).
- 2485 ***tuæ***: a small speck above the *u*'s right stem (5×); taken as dirt, not a grave accent. Please look.
- 2596 *et in ardentem*: a thin vertical mark between the words (5×), a risen space, not a letter or a call; not
  written.
- 2527 ***continet; Is***: a semicolon (5×), then a capital.
- 2611 *statio.* and 2663 *gemitu.*: full stops (round, no tail).
- Italic colons (2429 *terra:*, 2671 *Ezechiam:*, 2678 *sis:*) and italic question marks (2534) written plain.
- 1738 prints *CAPVT XXXIIII.* for ch. 34 (a heading, not text).
- Note r) ends with a comma (*Idumææ,*, 4×: tail below the line), as printed. Note s) *incultumque*: the *m* damaged
  (*incultu nque*), written whole.
- **Note letters**: 845 g) h); 846 i) k)–q) (no j); 847 r) s) t): continuing from 844's f), as printed.
- Tight settings written with their space: 2456 *ti agro*, 2527 *da continet*, 2658 *ambulabunt redemti*.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: 2423 ***REgnabit*** (R over
three lines), 2481 ***O*** (over three lines; the word is *O*, then the call h), then *Tu*: written *O Tu*), 2561
***ACcedite*** (A over three lines), 2629 ***LAetabuntur*** (L over three lines), 2665 ***ANno*** (A over three
lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 845: **g)** *erunt principes suis, cet.* (before *eritque*, 2425); **h)** *Senacheribum adloquitur.* (after the
  drop capital *O*, before *Tu*, 2481).
- 846: **i)** *de pace ad Senacheribum missi.* (before *pacis*, 2502); **k)** *scilicet Senacheribus.* (before
  *violat*, 2504); **l)** *boni beati futuri sunt. Psal. 15, 2.* (before *Qui*, 2521); **m)** *ne ei persuadeatur, vt
  iniuriam faciat.* (before *ne sanguinem*, 2525); **n)** *cælestem Hierosolymam, quæ nunc abest.* (before *remotam*,
  2531); **o)** *miraberis iam nusquam esse scribas, cet. hoc est, vos esse alienarum gentium, seruitute liberatos.*
  (before *attonito*, 2532); **p)** *adloquitur hostium classem.* (before *Remissi*, 2552); **q)** *scilicet
  Hierosolyma.* (before *ea manenti*, 2559).
- 847: **r)** *scilicet Idumææ,* (before *illius*, 2594); **s)** *in vastitatem incultumque redactam.* (before
  *vastitatis*, 2603); **t)** *recte viuent.* (before *via*, 2655).

## G./L./H. marks and asterisks

No *G.*, *L.*, *H.* marks. Asterisks (no notes for them), taken out: before ***fugæ*** (2415, *ense,\* fu-*; 31:8),
***donec*** (2465; 32:15), ***Felices*** (2476; 32:20), ***quorum*** (2487; 33:2).

## Lost, added and removed rows

- Removed (1): 2623 *res.* (the last line, *tes.*, of ch. 36's summary).
- Added (6): `+ 845 1 901` (note h), `+ 846 1 901, 902, 904` (notes k, l, n), `+ 847 1 901, 902` (notes s, t).
- Rewritten and moved: 2452 (note g), 2545 (note q), 2587–2590 (notes i, m, o, p), 2637 (note r), one note each;
  2498 `% Ccc 2 pien-`, 2586 `% sper-` (catchword), 2682 `% Ccc 3 confi-`, each after its leaf's notes.
- 2560 `\c 30` corrected to `\c 34`.

## Wording doubts

- 2523 ***suam manum*** (33:15): long s, no crossbar (5×); 1750's OCR reads *tuam* (likely its misreading of ſ; KJV
  "his hands").
- 2651 ***in ea sit arundinis*** (35:7): long s without crossbar (6×; the left nub only); the vote and 1750's OCR
  *fit*. The sense allows either; *sit* as the page prints it. Please look.
- 2557 *nec ægrotare se querentur* (the vote's *nee nec se querentur*): as 1750.
- Otherwise 1738 and 1750 agree except in spelling and stops (1750 *immittentes*, *quinimo*, *appeti*; 1750
  *Hierosolymis:* where 1738 has a full stop, 2421).

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB as
mapped above (31:5b–9; 32:1–20; 33:1–24; 34:1–17; 35:1–10; 36:1–4). Nothing the Hebrew has is missing from the page;
no clause lost in the reading.

## Summary

281 rows written (276 of the vote's rows in range, less 1 removed, plus 6 added); 227 of the vote's rows changed
(OCR letters, ſ/f, æ/œ, stops, verse numbers, note calls and asterisks taken out, the `\c 34` row, note and catchword
rows rewritten).

---

# Reader 12: rows 2683–2969 (Isaiah 36:4 *confidis, fiducia?* – 38:16 *tam paucis annis*, catchword *spiri-*), leaves 848–850

Read on the whole page images (`1738-page-0848/0849/0850.jpg`), each column in bands of about twelve lines at
1.35–1.5×; doubtful letters, stops, f/ſ, note letters and margin numerals at 3–6×. Reading sheets not needed (every
row placed on the page). 1750 (`sources/archive/1750/text.txt` about 109093–109520, line for line with 1738 on these
leaves) used as a check on wording and on the verse numerals where 1738's margin is cut. No Wikisource for these
chapters; `Isa1-66.doubts.tsv` has no rows on these leaves.

## Leaves and what is on them

- **848** (p. 774, verso; head *774 ESAIAS. Cap. 36. 37.*, not in the vote). Col. 0: 49 lines, 36:4 *confidis,
  fiducia?* – 36:15 *permissurus,*: rows 2683–2691, then **2740, 2741** (*dices, vos Iouæ …* / *dere: an non is
  est …*, which the vote had joined to col. 1's lines and labelled col. 1 lines 22–23), then 2692–2729. Col. 1: rows
  2731–2739 (36:15 *Nolite Ezechiæ* – 36:17 *neue vos E-*), **two lines split off 2740 and 2741** and added (`+ 848 1
  900` *zechias spe defensionis a Ioua fal-*, `+ 848 1 901` *lat. Num reliquarum gentium dii*), rows 2742–2760 (to
  36:22 *referunt.*), rule, *CAPVT XXXVII.* and its italic summary (*Ezechiæ lacrimæ. Ad Esaiam legati regii. Vatis
  responsum, consolatio, ad Iouam preces. Ioua contra Senacheribum. Assyrii a Iouæ angelo trucidati.*, not in the
  vote), **`\c 37` (2761, the vote's `\c 30`: corrected)**, rows 2762–2773 (37:1 *HIs auditis* – 37:3 *nec
  suppetentibus ad*). Foot: note u) in two lines across the page: the vote's rows 2775 (col. 1 line 99) and 2730
  (labelled col. 0 line 100, the note's second line): **joined** into 2775 (one row for the note), **2730 removed**.
  Catchword ***parien-*** (row 2774, the vote's *panen*): `% parien-`. No signature. Col. 0's margin (left, outer)
  clear; col. 1's (right) at the page edge: the numerals cut to fragments or lost from 36:20 on.
- **849** (p. 775, recto; head *Cap. 37. ESAIAS. 775*, not in the vote). Col. 0: rows 2776–2787, 2789–2825 (37:4
  *Pariendum viribus.* – 37:16 *audi omnia verba*), 49 lines. Col. 1: rows 2826–2836, **2788** (*esse.*, a short line,
  37:20's end, labelled col. 0 line 65 in the vote: moved to its place in col. 1 after 2836), 2837–2873 (37:20 *Tum
  Esaias* – 37:29 *et iste fastus*). Foot: notes x) and y) in one line and a half across the page, not in the vote:
  added (`+ 849 1 900, 901`). Signature and catchword ***Ccc 4*** … ***ad*** (row 2874, the vote's *C0C4 ad.*):
  `% Ccc 4 ad`. Col. 0's margin (left) is the gutter: only the numerals' right halves; col. 1's (right) clear.
- **850** (p. 776, verso; head *776 ESAIAS. Cap. 37. 38.*, not in the vote). Col. 0: rows 2875–2912 (37:29 *ad
  aures meas* – 37:38 *Esaradon eius filius.*), rule, *CAPVT XXXVIII.* and its summary (*Ezechiæ morbus, ad Iouam
  preces. Exoratus Ioua. Solarii recessus. Iam releuati regis dicta ad Iouam.*, not in the vote), `\c 38` (2913),
  rows 2914–2919 (38:1 *PEr eos dies* – 38:2 *vultu*). Col. 1: rows 2921–2968 (38:2 *ad parietem* – 38:16 *tam paucis
  annis*), with 38:9's heading *Scriptum Ezechiæ Iudææ regis, …* (2942–2944) as text. Foot: notes z)
  a) in one line: the vote's row 2920 (labelled col. 0 line 101) = z); a) added (`+ 850 1 901`). Catchword
  ***spiri-*** (row 2969): `% spiri-`. No signature. Col. 0's margin (left) clear; col. 1's (right, gutter) shows only
  fragments from 38:10 on.

**Chapter rows.** `\c 37`: **the vote had it as row 2761, labelled `\c 30`**: corrected to `\c 37` (848 col. 1, where
*CAPVT XXXVII.* stands); no row added. `\c 38` (2913) stands where *CAPVT XXXVIII.* stands; kept.

## Verse numbers

The vote's numbers were mostly wrong (restarting #2, #3 … after each chapter's first, e.g. *#2 ed qua*, *#3 An
Videlicet*, *#5 Sane*); every `#N` placed again.

- **Ch. 36** (continued; 1738 numbers 22, as the KJV, but several starts differ). 848 col. 0, margin clear: **5** *Sed
  qua* (2685), **6** *An videlicet* (2686), **7** *Quod si mihi* (2691), **8** *Age iam* (2695), **9** *Tune* (2700),
  **10** *An ego* (2704), **11** *Hic Eliacimus* (2708), **12** *Quibus* (2713), **13** *Audite* (2720), **14** *hæc
  dicit rex* (2723), **15** *neue ab* (2725). Col. 1 (right margin, page edge; 16, 17, 18, 19, 20, 21, 22 visible as
  fragments, 1750 the same): **16** *nam ita edicit* (2731), **17** *donec veniam* (2736), **18** *Num reliquarum*
  (`+ 848 1 901`), **19** *Vbi sunt dii* (2743), **20** *Quis tandem* (2747), **21** *Ad hæc* (2751), **22** *Tum E-*
  (2755).
  - Where 1738 differs from the KJV: *verba orationis, credo, consilium, et virtus bellica* (KJV 5a "I say, sayest
    thou … I have counsel and strength for war") is in 1738's 4; *Nolite Ezechiæ obtemperare:* (KJV 16a) is in 1738's
    15; *neue vos Ezechias spe defensionis a Ioua fallat* (KJV 18a) is in 1738's 17.
  - **17**: the numeral stands beside *donec veniam, ad vos in terram ve-*; placed at *donec* (line start, after
    *viuite,*; KJV 17 "Until I come"). It could be meant at *ad vos* (after the comma); the vote put it there. 1750
    has its 17 beside the same line (*donec veniam ad vos*, no comma).
- **Ch. 37** (1738 numbers 38, as the KJV, but its divisions differ widely). 848 col. 1, numerals cut at the page
  edge: **1** *HIs* (2762), **2** *misitque* (2765), **3** *sic dicit Ezechias* (2770), placed by sense and the KJV.
  849 col. 0 (gutter; right halves visible): **4** *Mirum, ni* (2776), **5** *Hæc postquam* (2783), **6** *hæc
  dicetis* (2785; fragment beside *hunc modum: hæc dicetis domi-*), **7** *Nam ego* (2790), **8** *Rabsaces* (2793),
  **9** *Qui quum* (2796), **10** *Sic* (2800), **11** *Tutemet* (2805), **12** *Numquid* (2807), **13** *Vbi* (2811),
  **14** *Has vbi* (2814), **15** *O Ioua* (2819), **16** *audi omnia verba* (2825). 849 col. 1, clear: **17** *Sane*
  (2827), **18** *sed humanarum* (2831; numeral beside *vtpote non deos, sed humanarum*; 1750's 18 beside *pote non
  deos, sed humanarum*, a line opening mid-word, so *sed*), **19** *At* (2833), **20** *Tum Esaias* (2837), **21**
  *Sic dicit Io-/ua* (2838), **22** *hoc est, quod dicit* (2841: the 22 stands beside *lum Ioua: te contemnit*, a line
  opening mid-word (*il-/lum*), so the verse begins on the line above at *hoc est*; KJV 22 "This is the word which the
  LORD hath spoken"), **23** *In quem* (2844), **24** *tu per seruos* (2848), **25** *Ego effodi* (2855), **26**
  *Numquam-/ne* (2858), **27** *earum-/que* (2863), **28** *Tuas ego* (2869), **29** *Quoniam tu* (2872). 850 col. 0,
  clear: **30** *Tu vero* (2878), **31** *Ac* (2884), **32** *Nam a* (2888), **33** *Quare* (2891), **34** *Qua venit*
  (2895), **35** *Igitur* (2900), **36** *Mane* (2903), **37** *vbi postquam* (2906; numeral beside *Niniuem repetiit,
  vbi postquam*), **38** *atque in Armeniam* (2910; beside *runt, atque*, a line opening mid-word, but the line above,
  *Sarasar … obtrunca-*, has no break: *atque*).
  - Where 1738 differs from the KJV: 1738's 6 = KJV 6b (*Esaias illis respondit in hunc modum* is in 1738's 5);
    1738's 14 = KJV 14–15 (*apud eum precatur in hunc modum*); 1738's 15 *O Ioua* = KJV 16 + 17a; 1738's 16 *audi
    omnia verba* = KJV 17b; 1738's 17 *Sane* = KJV 18 + 19a; 1738's 18 *sed humanarum* = KJV 19b; 1738's 19 *At tu* =
    KJV 20; 1738's 20 *Tum Esaias* = KJV 21a; 1738's 21 *Sic dicit Ioua … precatus es* = KJV 21b; from 22 to 33 as the
    KJV; 1738's 34 = KJV 34–35; 1738's 35 *Igitur* = KJV 36a; 1738's 36 *Mane* = KJV 36b–37; 1738's 37 *vbi
    postquam* = KJV 38a; 1738's 38 *atque in Armeniam* = KJV 38b. Also 1738's 27 *earumque incolas* begins with the
    KJV's 27, the numeral beside *dinis … earum-*.
- **Ch. 38** (to 1738's 16 on these leaves). 850 col. 0, clear: **1** *PEr* (2914), **2** *At Ezechias* (2919). Col. 1
  (right margin): **3** *quæso* (2922), **4** *Tum Ioua* (2926), **5** *i, et* (2927), **6** *en ego* (2931), **7**
  *Atque hoc* (2934), **8** *en ego retraham* (2936), **9** *Scriptum* (2942), all clear; then only fragments: **10**
  *EGo* (2945), **11** *Iam non* (2948), **12** *Abit* (2952), **13** *Exspecto* (2956), **14** *Hirundinis* (2960),
  **15** *Quid* (2963), **16** *O Domine* (2967), each fragment beside its line and placed by sense and the KJV.
  - Where 1738 differs from the KJV: 1738's 6 *en ego ætati tuæ annos addo* = KJV 5b ("behold, I will add unto thy
    days fifteen years") + 6.

## Letters lost in the gutter or at the page edge

None in the text: the cuts take only margin numerals (848 col. 1, 849 col. 0, 850 col. 1). All words whole.

## Misprints and odd forms kept as printed

- 2776 ***Pariendum*** with a capital P at the head of 849 (5×: the stem stands on the baseline and rises to cap
  height, as a capital; the catchword on 848 is *parien-*). Written as printed; it might be a lowercase *p* raised in
  the forme (the *a* of *audiuit* on the next line is visibly raised). **Please look.**
- 2777 ***audiuit***: its *a* stands raised above the line (5×); a raised sort, not a note call (849's notes are x) and
  y), called elsewhere). Written plain.
- 2691 ***confidunt, Quod si mihi***: a comma (tail below the line, 3×), then a capital; 1750 the same.
- Commas with no space after them: 2780 *uenti,tam*, 2790 *adflabo,vt,*, 2858 *flumina,siccaui*, 2881 *eo,quod*,
  2894 *bitur,neque*, 2943 *morbo,quo*, 2963 *iniuria,pacare*.
- 2783 *Ezechiani* (Hezekiah's men; 1750 the same). 2828 *assyrii* lower case. 2744 *hemathenses*: its second *e* of
  *ses* broken (looks like *c*); written *e*. 2787 *tuere*: last *e* broken; written *e*.
- 2810 ***Haranem*** (1750's OCR *Haronem*; 1738 clear *a*), *Resepham*. 2907 ***Nesrochi*** (the vote *Nesrechi*).
  2911–2912 *Esar-/adon*.
- 2900 ***Dauidem***: a small tick above, between *a* and *u* (4×); taken as dirt, not an accent.
- 2727 ***sit*** (*quasi vos Ioua sit defensurus*): ſ, no crossbar right of the stem (6×). 2963 ***fit*** (*mihi fit
  iniuria*): the crossbar runs through the stem into the *i* (6×), an f; the sense (KJV "I am oppressed") agrees.
- Stops checked at 3×: 2729 *permissurus,* a comma (1750 a full stop); 2757 *domus,* a comma; 2860 *parasse,* a
  comma; 2928 ***dicito;*** a semicolon; 2917 *dixit:* a colon; 2944 *conualuisset.* a full stop (the vote a comma);
  2941 *derat.* a full stop.
- Italic colons (2723 *rex:*, 2785 *modum:*, 2786 *Ioua:*, 2801 *Iudææ:*) written plain.
- Tight settings written with their space: 2693 *Iudæis et*, 2720 *Audite regis*, 2756 *liacimus Helciæ*, 2794 *a
  Lachi*, 2829 *las gentes*, 2905 *Senacheribus Assyriæ*, 2928 *Ioua Da-*, 2930 *ces exaudiui*.
- Note x) ends ***magnâ.***: a mark over the final *a* like a circumflex (4×), ink-heavy; written *magnâ*. **Please
  look** (it may be a blot: *magna.*).
- Note a) ***situm.***: italic ſi ligature, no l (5×); *situm* as printed (sense would expect *filum*?). Note u) ends
  with a comma (*habet,*, 3×), as printed.
- **Note letters**: 848 u); 849 x) y); 850 z), then **a)** (the letters restart on 850, as printed), continuing from
  847's t).

## Paragraph indents and drop capitals

- 849 col. 0: **2819** *O Ioua armipotens* (37:16 KJV, the prayer) indented, after the short line 2818 *in hunc
  modum:*. 849 col. 1: **2837** *Tum Esaias* indented, after the short line 2788 *esse.*.
- 850 col. 1: **2942–2944** the heading *Scriptum Ezechiæ Iudææ regis, / quum ex morbo,quo ægrotauerat, /
  conualuisset.* set apart, the second and third lines centred; spaces above and below.
- Drop capitals: 2762 ***HIs*** (H over three lines), 2914 ***PEr*** (P over three lines), 2945 ***EGo*** (E over
  three lines). No other indented line (each column's left edge checked).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 848: **u)** *tantus est noster dolor, quantus parturientis feminæ, quæ ad eiiciendum fetum, iam ad vuluæ fauces
  progressum, vires non habet,* (before *iam fetu*, 2772; *fe-/tum* across the note's two lines, written whole).
- 849: **x)** *hoc est magnâ.* (before *aggeribus*, 2857; the vote read the call as `*`); **y)** *istarum vastitatum
  auctorem esse, de quibus tu te iactas?* (before *hoc olim*, 2859; set in one line and a half after x)).
- 850: **z)** *in hac vita.* (after *Iouam*, before *in terra*, 2949); **a)** *vt amputat textor situm.* (before
  *more textoris*, 2954).

## G./L./H. marks and asterisks

None on these leaves (the vote's `*` in 2857 and 2949 are note calls x and z).

## Lost, added and removed rows

- Removed (1): **2730** (note u)'s second line, joined into 2775).
- Added (5): `+ 848 1 900`, `+ 848 1 901` (col. 1's lines split off the vote's 2740 and 2741), `+ 849 1 900, 901`
  (notes x, y), `+ 850 1 901` (note a).
- Relabelled/moved: 2740, 2741 to 848 col. 0 lines 13–14 (between 2691 and 2692); 2788 *esse.* to 849 col. 1 after
  2836; 2775 (note u), 2920 (note z) as `%` rows after col. 1; 2774 `% parien-`, 2874 `% Ccc 4 ad`, 2969 `% spiri-`.
- 2761 `\c 30` corrected to `\c 37`.
- Text the vote lost within lines: 2756 *liacimus*; 2890 *armipotentis* (1750 has it); 2929/2930 *pre-/ces*.

## Wording doubts

- 2890 ***Iouæ armipotentis studio*** (37:32): the vote had *Iouae studio*; the page has *armipotentis* (clear), as
  1750.
- 1738 and 1750 otherwise agree except in spelling and stops (1750 *confidunt, Quod* as 1738; 1750 *permissurus.*
  where 1738 has a comma; 1750 *quæ exstant,* where 1738 has a full stop; 1750 *in hunc modum: o Ioua armipotens*
  run on, 1738 a new paragraph).
- No wording doubt otherwise.

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB as
mapped above (36:4b–22; 37:1–38; 38:1–16 (to *tam paucis annis*)). Nothing the Hebrew has is missing from the page; no clause lost in the
reading (the vote's losses, *liacimus*, *armipotentis*, *ces*, and the two col.-1 lines buried in 2740/2741, are
restored).

## Uncertain, for Claude to check on the page

- 2776 *Pariendum* (capital P or a raised lowercase p).
- Note x) *magnâ* (circumflex or blot) and note a) *situm*.
- 36:17's start (*donec* or *ad vos*), 37:37's (*vbi postquam* or *Niniuem*), and the verse starts placed from
  fragments or by sense alone (37:1–3 on 848; 38:10–16 on 850).

## Summary

291 rows written (287 of the vote's rows in range, less 1 removed, plus 5 added); 224 of the vote's rows changed in
text (OCR letters, ſ/f, æ, stops, verse numbers, note calls taken out, `\c 37`, note and catchword rows rewritten),
others relabelled or moved.

---

# Reader 13: rows 2970–3257 (Isaiah 38:16 *spiritus mei vita terminatur* – 42:5 *qui terram eiusque progeniem*, catchword *porrexit*), leaves 851–853

Read on the whole page images (`1738-page-0851/0852/0853.jpg`), each column in bands of about ten lines at
1.1–1.45×; doubtful letters, stops, f/ſ, note letters and calls, accents and the margins at 4–12×. Reading sheets not
needed. 1750 (`sources/archive/1750/text.txt` about 109518–109800; line for line with 1738 on 851–852, its margin
numerals mostly lost in its OCR) used as a check on wording. No Wikisource for these chapters; `Isa1-66.doubts.tsv`
has no rows on these leaves.

## Leaves and what is on them

- **851** (p. 777, recto; head *Cap. 38. 39. 40. ESAIAS. 777*: **row 2970, the head, removed**). Col. 0: rows
  2971–2991 (38:16 *spiritus mei vita terminatur* – 38:22 *in Iouæ templum.*), rule, *CAPVT XXXIX.* and its summary
  (*Merodaci ad Ezechiam legati. … Regis submissio.*, not in the vote), `\c 39` (2992), rows 2993–3014 (39:1 *SVb id
  tempus* – 39:5 *Et Esaias:*). Col. 1: rows 3017–3029 (39:5 *audi armipotentis* – 39:8 *promissorum fides.*), rule,
  *CAPVT XL.* and its summary (*Iouæ clementia erga suos adflictos. Vox clamorem imperans. Mortalium vanitas. A Deo
  refugium, præsidium, solatium. Deus æternus, indefessus.*): **rows 3031 and 3032 are this summary: removed**;
  `\c 40` (3030), rows 3033–3062 (40:1 *COnsolamini* – 40:10 *et suo sibi bra-*). Foot: note b) in one line and a bit
  across the page: the vote had it in three pieces, **3015** (its start, labelled col. 0 line 52), **3064** (the rest of
  its first line, labelled col. 1 line 103) and **3016** (its second line *Ier. 16, 18.*): **joined into 3015**, 3016
  and 3064 removed, moved after col. 1 as `851 1 900`. Signature and catchword ***Ccc 5*** … ***chio*** (row 3063):
  `% Ccc 5 chio`. Col. 0's margin (left, the gutter) is cut off entirely: no numeral visible from 38:17 to 39:5. Col.
  1's (right) clear.
- **852** (p. 778, verso; head *778 ESAIAS. Cap. 40*, not in the vote). Col. 0: rows 3065–3114 (40:10 *chio
  dominantem* – 40:26 *et ad-*), margin (left) clear. Col. 1: rows 3116–3136 (40:26 *spicite* – 40:31 *lantes.*),
  rule, *CAPVT XLI.* and its summary (*Iouæ omnipotentis verba ad creaturas. Consolatio ad Iacobidas. Bona futura
  pacis, copiæ, lætitiæ.*, not in the vote), `\c 41` (3137), rows 3138–3162 (41:1 *COnticescite* – 41:8 *quem elegi,
  se-*). Col. 1's right edge is the gutter: the margin numerals are all lost and some line ends are cut (below). Foot:
  notes c) d) e) f) in one line: the vote had two rows, 3115 (*c) … d) …*, labelled col. 0 line 55) and 3163 (*e) …
  f) …*, labelled col. 1 line 107): **split** into one row per note (3115 c), `+ 852 1 901` d), 3163 e), `+ 852 1
  903` f)), after col. 1. Catchword ***men*** (no signature), not in the vote: added `+ 852 1 904` `% men`.
- **853** (p. 779, recto; head *Cap. 41. 42. ESAIAS. 779*, not in the vote). Col. 0: rows 3164–3191, 3193–3213 (41:8
  *men Abrahami* – 41:22 *Præter-*); the gutter takes the first letter of most lines (below) and every margin numeral.
  The vote's **3209 *egisse, atque fecisse*** lacked the rest of its line, *Adferte caus-*, which it had run into col.
  1's 3252 (*Adferte ceus- non languescet …*): moved back to 3209 (no row added). Col. 1: rows 3215–3241, **3192**
  (*lia.*, the short last line of 41:29, which the vote had as *Ua.* labelled col. 0 line 76: moved to its place in
  col. 1), rule, *CAPVT XLII.* and its summary (*Iouæ seruus qualis in lenitate, clementia, potestas, Iouæ gloria
  nulli communis. Virtus in hostem. Ad surdos ac cæcos verba. Calamitates a peccatis.*, not in the vote), `\c 42`
  (3242), rows 3243–3256 (42:1 *ECce* – 42:5 *qui terram eiusque progeniem*). Foot: notes g) h) in one line and a half:
  the vote's row **3214** (both notes, labelled col. 0 line 101) **split** (3214 g), `+ 853 1 901` h)), after col. 1.
  Catchword ***porrexit*** (row 3257, which the vote had as a text line): `% porrexit`. No signature.

**Chapter rows.** `\c 39` (2992, 851 col. 0), `\c 40` (3030, 851 col. 1), `\c 41` (3137, 852 col. 1), `\c 42`
(3242, 853 col. 1): each where the page's *CAPVT XXXIX.* / *XL.* / *XLI.* / *XLII.* stands; all four labels right;
none added.

## Verse numbers

The vote's numbers were mostly wrong or missing (e.g. *#2 consolamini*, *#3 Vox* at the wrong places, *#10 cuius*,
*#2 sciemus*); every `#N` placed again. The numerals on 852 col. 0 and 853 col. 1 stand beside the line they mark
(sometimes half a line low).

- **Ch. 38** (end; 1738 numbers 22, as the KJV). 851 col. 0: margin lost to the gutter (nothing at all visible; 1750's
  OCR has no numerals there either); placed by sense and the KJV: **17** *Quum mihi* (2973), **18** *Neque enim*
  (2978), **19** *Viui, viui* (2981), **20** *O Ioua, intende* (2983), **21** *Iussit autem* (2986), **22** *Et
  Ezechias* (2989).
- **Ch. 39** (8 verses, as the KJV). 851 col. 0 (margin lost): **1** *SVb* (2993), **2** *Quibus delectatus* (2997),
  **3** *Tum Esaias* (3005), **4** *Quid autem* (3010), **5** *Et Esaias:* (3014), by sense and the KJV. Col. 1, clear:
  **6** *Scito* (3018), **7** *Quin et* (3023), **8** *Cui Ezechias* (3026). (1738's 3 includes *Cui Ezechias: procul
  … a Babylone*, as the KJV's 3.)
- **Ch. 40** (31 verses, as the KJV). 851 col. 1, clear: **1** *COnsolamini* (3033), **2** *Adloquimini* (3035),
  **3** *Vox clamat* (3040), **4** *omnis et vallis* (3043), **5** *patefietque* (3046), **6** *Vox dicit* (3048),
  **7** *Aret herba:* (3052), **8** *Aret herba, cadit* (3054), **9** *Altum* (3056), **10** *Ecce Dominum* (3061).
  852 col. 0, clear: **11** *Vt pastor* (3067), **12** *Quis vola* (3070), **13** *Quis Iouæ mentem* (3074), **14**
  *cuius consilio* (3077), **15** *En gentes* (3081), **16** *nec Libanus* (3084), **17** *Omnes gentes* (3086), **18**
  *Et cui Deum* (3088), **19** *Simulacrum* (3090), **20** *Qui ignobilius* (3093), **21** *An nescitis?* (3097),
  **22** *Qui terræ* (3100), **23** *Qui optimates* (3105), **24** *ita vt quasi* (3107; the numeral beside *abolet,
  ita vt quasi non plan-*, the start after *abolet,* and a wide space; KJV 24 "Yea, they shall not be planted"),
  **25** *Cui me vero* (3112), **26** *Attollite* (3113). 852 col. 1 (gutter; no numeral visible): **27** *Cur dicas*
  (3120), **28** *An nescis* (3124), **29** *vires dare* (3128), **30** *Quumque* (3129), **31** *qui in Ioua* (3131):
  by sense and the KJV; 1750's margin (OCR) has 27 by *vt nullum desit.* [*Cur dicas*], 28 by *An nescis*, 29 by
  *dentiæ, vires dare*, 30 by *misque robur augere? Quumque*, 31 by *factique cadant adolescentes: qui*, agreeing.
- **Ch. 41** (1738 numbers **27**; the KJV 29). 852 col. 1 (gutter, numerals lost): **1** *COnticescite* (3138),
  **2** *Quis excitam* (3142), **3** *Ita vt* (3147), **4** *Quis agit* (3149), **5** *Quo viso* (3152), **6** *Alii
  alios* (3154), **7** *et fictorem* (3156), **8** *At tu* (3161), by sense and the KJV. 853 col. 0 (gutter, numerals
  lost), by sense and the KJV: **9** *tu, quem* (3164), **10** *ne metue* (3168), **11** *Pudore* (3171), **12** *ita
  vt, eos quærens* (3175; could equally be *homines, qui contendunt*, 3176: KJV 12 "Thou shalt seek them, and shalt
  not find them"), **13** *Nam ego Ioua* (3179), **14** *Ne formida* (3182), **15** *Ego ex te* (3185), **16** *quos
  ventus* (3189; KJV 16 "Thou shalt fan them"; the sentence runs on from 15, so the start is by sense only), **17**
  *Inopes* (3193), **18** *Aperiam* (3198), **19** *Dabo* (3202), **20** *vt adpareat* (3205), **21** *Adferte* (3209),
  **22** *Adsint* (3212). 853 col. 1, clear: **23** *aut ventura* (3217), **24** *Vos vero* (3222), **25** *Excitatus*
  (3224), **26** *Quis hoc* (3228), **27** *Primus* (3233).
  - **Against the KJV:** 1738 prints **no 28 or 29** (853 col. 1's margin is clear beside *tium do. Nam istorum* …
  *lia.*: only faint grey show-through, zoomed); 1738's 27 = KJV 27–29 (KJV 28 *Nam istorum quidem*, 3236; KJV 29
  *adeo et omnes ipsi vani*, 3239). 1738's 22 *Adsint indicentque nobis, quæ sint euentura. Præterita, quæ sunt,
  præsignificate, et animum aduertemus, eorumque sciemus exitum:* = KJV 22; 23 begins at *aut ventura*, as the KJV.
- **Ch. 42** (to 1738's 5 on these leaves). 853 col. 1, clear: **1** *ECce* (3243), **2** *non clamabit* (3247),
  **3** *quassatam* (3248; the 3 half a line low beside *tam arundinem*, the line opening mid-word), **4** *non
  languescet* (3252), **5** *Sic dicit* (3254). As the KJV.

## Letters lost in the gutter or at the page edge

- **852 col. 1** (right edge, gutter): line ends cut, written whole from what shows, 1750 and the sense: *eo[-]*
  (3116), *educit[,]* (3117), *tan[-]* (3118), *viribus[,]* (3119), *Iacobi[-]* (3120), *tuo[s]* (3121), *vlla[m]*
  (3122), *tuum[?]* (3123), *audiuisti[,]* (3124), *vltimaru[m]* (3125), *indefessum[,]* (3126), *pru[-]* (3127),
  *infir[-]* (3128), *Quumque* (3129, last letter half cut), *labe[-]* (3130), *qu[i]* (3131), *ado[-]* (3132),
  *aquilini[s]* (3133), *delassan[-]* (3134), *ambu[-]* (3135), *e[t]* (3138), *disceptationem[.]* (3141), *mi* (3161).
  The commas and hyphens supplied are 1750's (same line breaks).
- **853 col. 0** (left edge, gutter): the first letter (sometimes two) of most lines is shaved: *[q]uem* (3165),
  *[a]dscitum* (3166), *[t]um* (3167), *[re]pudiaturus* (3168), *[e]go* (3169, 3170), *[u]o* (3171), *[d]ore* (3172),
  *[t]ur* (3173), *[n]ihilum* (3174), *[q]ui* (3175), *[r]ens* (3176), *[n]es* (3177), *[g]entur* (3178), *[q]ue*
  (3179), *[D]eus* (3180, 3197), *[d]o* (3181), *[v]eto* (3182), *[m]ortales* (3183), *[i]nquit* (3184), *[s]tus*
  (3185), *[h]am* (3186), *[d]entatam* (3187), *[q]ue* (3188), *[b]eas* (3189), *[a]uferat* (3190), *[i]nterea*
  (3191), *[s]to* (3193), *[p]es* (3194), *[p]ræ* (3195), *[n]anciscentes* (3196), *[A]periam* (3198), *[m]ediis*
  (3199), *[s]iticulosaque* (3200), *[g]na* (3201), *[g]am* (3202), *[d]rum* (3203), *[s]um* (3204), *[v]lmum* (3205),
  *[p]areat* (3206), *[q]ue* (3207), *[l]itarum* (3208), *[e]gisse* (3209), *[s]am* (3210), *[t]e* (3211), *[b]eorum*
  (3212), *[n]obis* (3213). Each written whole from what shows, 1750 and the sense. Note g)'s letter is lost to the
  gutter (only `)` shows): *g* from the call (3213) and the sequence.
- 851: none in the text (col. 0's left margin is cut, but only beyond the text).

## Misprints and odd forms kept as printed

- 3081 ***fitu-*** (40:15 *pro gutta situlæ*): the crossbar runs through the stem on both sides into the *i* (12×), an
  *fi* ligature, not *ſi* (compare *quaſi* in 3083, whose ſi has no bar). Written *fitu-*, as printed; the sense wants
  *situ-*. **Please look.**
- 3155 ***adiuant*** (41:6 *Alii alios adiuant*): printed so (4×); 1750 *adiuuant*. A misprint, kept.
- 3220 ***prodeste*** (41:23 *saltem prodeste aut officite*): printed so (1750 the same); kept.
- 3235 ***Hierosolýmæ*** (41:27): an acute over the *y* (5×), written as printed.
- 3213 ***sint*** (41:22 *quæ sint euentura*): clear; 1750 *sunt* (see wording doubts).
- 3025 *babylonii* lower case (1750 *Babylonii*).
- Note e) on 852: its letter looks like ***c)*** (5×: no eye, the same shape as note c)'s); the call in 3148 (*semita
  e suis*) is a clear italic *e* (8×). Written `e)` by the call and the sequence. **Please look.**
- Note b) on 851: a tiny low dot after *17.* (*51, 17. . cap.*), taken as a speck; written *51, 17. cap. 61, 7.*.
- Commas with no space after them: 2990 *uit,quonam*, 3024 *sumentur,qui*, 3038 *culpam,quippe*, 3072 *uit,et*, 3116
  *spicite,quis*, 3121 *da,cur*, 3148 *incolumis,semita*, 3166 *adscitum,et*, 3167 *pronuntiaui,et*, 3171 *uo,te*,
  3182 *formida,vermis*, 3213 *nobis,quæ*, 3221 *id,simul*; note g) *prædixissetis,esset causa,cur*.
- Tight settings written with their space: 2985 *in æde*, 3023 *Quin et*, 3022 *omissa re*, 3089 *cum eo*, 3096
  *conquirit ad*, 3144 *eos eius*, 3230 *ab eo*, 3221 *simul ac*.
- Italic colons (3026 *Ezechias:*, 3173 *irati:*, 3246 *donaui:*, 3217 *exitum:*) written plain.
- 3028 ***dummodo***: a faint hairline over the second *m* (4×), taken as a speck, not an accent.
- Stops checked at 4–5×: 2989 *conualesceret.*, 3040 *peccata.*, 3049 *clama.*, 3050 *quit.*: full stops (round
  point, hairline hook); 3251 ***stinguet;*** a semicolon (the vote a colon); 3199 ***fontes:*** a colon (the lower
  dot only slightly drawn out; the vote had a semicolon; 1750 a colon): **please look**; 3216 *eorumque* with no stop
  (a grey speck after it, not ink; the vote had a full stop); note g) ends ***cet,*** and note h) ***exstingui,***:
  commas, as printed.
- f/ſ checked: 2987 *sumi* (ſ), 3191 *exsultabis* (ſ; no umlaut, the *t* broken; the vote *exsültabis*), 3176 *sis*,
  3148 *suis*; *ficuum*, *fictor*, *fides* f.
- 3091 *opifex,* is followed by a small raised tick (5×): a stray mark, not a note call (852's calls are c–f, all
  placed); left out. A stray dash before *congregatos* (3069) and a speck before *Nam ego* (3179) in the margin/space:
  left out.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked; on 853 col. 0 against the gutter, the lines
all start at the same shaved edge). Drop capitals: 2993 ***SVb*** (S over three lines, then a capital V), 3033
***COnsolamini*** (C over three lines), 3138 ***COnticescite*** (C over three lines), 3243 ***ECce*** (E over three
lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 851: **b)** *Iouæ duplices, hoc est graues pœnas dederit. Vide Esaiæ 51, 17. cap. 61, 7. Ier. 16, 18.* (before *ex
  Iouæ manu*, 3038; continuing 850's a)).
- 852: **c)** *scilicet sidera.* (before *illa*, 3116); **d)** *hoc est iustum.* (before *iustitiam*, 3142); **e)**
  *insolita.* (before *suis*, 3148; its letter looks like *c*, above); **f)** *videlicet simulacrum.* (before *illud*,
  3160).
- 853: **g)** *si Senacheribi casum prædixissetis,esset causa,cur animum, cet,* (before *Præterita*, 3213); **h)** *quod
  incipit exstingui,* (before *languescens*, 3250).

## G./L./H. marks and asterisks

No G./L./H. marks. Asterisks (taken out): 2980 before *non tuam fidem prædicabunt* (38:18); 3138 before the drop
capital of *COnticescite* (41:1), in the margin; 3233 before *Primus ego Sioni* (41:27).

## Lost, added and removed rows

- Removed (5): **2970** (running head *Cap. 38.39.40.*), **3031, 3032** (ch. 40's italic summary), **3016, 3064**
  (pieces of note b), joined into 3015).
- Added (4): `+ 852 1 901` (note d), `+ 852 1 903` (note f), `+ 852 1 904` (catchword *men*), `+ 853 1 901` (note h).
- Moved/relabelled: 3015 (note b) to `851 1 900`; 3063 `% Ccc 5 chio`; 3115 (note c) to `852 1 900`, 3163 (note e) to
  `852 1 902`; 3192 *lia.* from 853 col. 0 to col. 1 after 3241; 3214 (note g) to `853 1 900`; 3257 `% porrexit` as
  `853 1 902`. *Adferte caus-* moved from 3252 back to the end of 3209.
- Text the vote lost within lines: 3167 *pronuntiaui*; 3209 *Adferte caus-* (in 3252);
  3110 *eo in* (the vote *com*).

## Wording doubts

- 3213 (41:22) 1738 ***quæ sint euentura***; 1750 *quae sunt euentura*. Mood only; 1738 is clear (*ſint*).
- 3155 (41:6) 1738 ***adiuant***, 1750 *adiuuant* (a dropped *u*: a misprint in 1738).
- 3081 (40:15) 1738 ***fitu-*** (fi ligature), sense *situlæ*; 1750's OCR *fitu-* (it reads every ſ as f, so it proves
  nothing).
- 3205 (41:20) *ad-/pareat*, 1750 *ap-/pareat* (spelling only).
- Otherwise 1738 and 1750 agree in wording on these leaves.

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB:
38:16b–22; 39:1–8; 40:1–31; 41:1–29 (1738's 1–27); 42:1–5a (*qui terram eiusque progeniem porrexit*, the
catchword, continues on 854). Nothing the Hebrew has is missing from the page, and no clause is lost in the reading
(the vote's losses, *pronuntiaui*, *Adferte caus-*, *lia.*, are restored).

## Uncertain, for Claude to check on the page

- 3081 *fitu-* (fi ligature or ſi) and note e)'s letter (*c* on the page, *e* by call and sequence).
- 3199 *fontes:* (colon or semicolon).
- Verse starts placed by sense only (margins lost): 38:17–22 and 39:1–5 (851 col. 0); 40:27–31 and 41:1–8 (852
  col. 1); 41:9–22 (853 col. 0), especially **41:12** (*ita vt* or *homines*) and **41:16** (*quos ventus*).
- 41:28–29: no numerals printed (1738's 27 runs to the chapter's end).

## Summary

287 rows written (288 of the vote's rows in range, less 5 removed, plus 4 added); 239 of the vote's rows changed in
text (OCR letters, ſ/f, æ, stops, verse numbers, note calls and asterisks taken out, note and catchword rows
rewritten), others relabelled or moved. All four `\c` rows (39–42) correct as labelled.

---

# Reader 14: rows 3258–3545 (Isaiah 42:5 *porrexit, flatum incolentibus* – 45:2 *ferreaque clau-*, catchword *stra*), leaves 854–856

Read on the whole page images (`1738-page-0854/0855/0856.jpg`), each column in four bands at 1.3–1.4×; doubtful
letters, stops, accents and the note lines at 2–6×. Reading sheets not needed. 1750 (`sources/archive/1750/text.txt`
109975–110400) is line for line with 1738 over most of these leaves and its OCR keeps many margin numerals: used as a
check on wording and, where 1738's margin is lost to the gutter, on verse starts. `Isa1-66.doubts.tsv` has no rows on
these leaves; no Wikisource for these chapters.

## Leaves and what is on them

- **854** (p. 780, verso; head *780 ESAIAS. Cap. 42. 43.*, not in the vote). Col. 0: rows 3258–3306 (42:5
  *porrexit, flatum* – 42:21 *magnam le-*), margin (left) clear. Col. 1: **row 3307 (*am. 4». 4*, the running head
  *Cap. 42. 43.*) removed**; rows 3308–3323 (42:21 *gem condet* – 42:25 *aduertunt.*), rule, *CAPVT XLIII.* and its
  summary (*Consolatio Iacobidarum a Deo. … Sponte, gratis delictorum a Deo venia.*, not in the vote), `\c 43` (3324),
  rows 3325–3350 (43:1 *QVamobrem* – 43:8 *Edu-*). Col. 1's right edge is the gutter: line ends cut and every margin
  numeral lost (below). Foot: notes i) k) in one line, not in the vote: added `+ 854 1 900`, `901`. Catchword
  ***cantur***, not in the vote: added `+ 854 1 902`. No signature.
- **855** (p. 781, recto; head *Cap. 43. 44. ESAIAS 781*, not in the vote). Col. 0: rows 3351–3367, 3369–3401
  (43:8 *cantur homines* – 43:23 *attule-*); its left margin is the gutter: numerals all lost, first letters slightly
  shaved but legible. Col. 1: rows 3403–3419, **3368** (*addixi.*, the short last line of 43:28, which the vote had
  labelled col. 0 line 71: moved to its place as `855 1 71`), rule, *CAPVT XLIIII.* and its summary (*Clemens in
  Iacobeos Deus. Vnus est Ioua et solus. In simulacra et fictores eorum. Idololatriæ fœditas. Cyrus Iouæ pastor.*, not
  in the vote), `\c 44` (3420), rows 3421–3447 (44:1 *QVamobrem* – 44:8 *(cuius vos mihi testes*); right margin clear.
  Foot: notes l) m) n) in one line: the vote's row **3402** (labelled col. 0 line 104) **split** into one row per note
  (3402 l), `+ 855 1 901` m), `+ 855 1 902` n)) and moved after col. 1. Catchword ***estis***, not in the vote: added
  `+ 855 1 903`. No signature.
- **856** (p. 782, verso; head *782 ESAIAS Cap. 44. 45.*). Col. 0: rows 3448–3496 (44:8 *estis, nullum* – 44:19
  *assaui:*), margin (left) clear. Col. 1: **row 3497 (*Cap.44.4f.*, the running head) removed**; rows 3498–3532
  (44:19 *ex reliquo feci* – 44:28 *mando.*), rule, *CAPVT XLV.*, its summary (*Ad Cyrum Ioua in hostes propter
  Iacobeorum salutem. Dei potentia, facta, iuramentum.*): **rows 3534 (*#1 salutem. Dti potentia, facia, suramin-*)
  and 3535 (*turn.*) are this summary: removed**; `\c 45` (3533), rows 3536–3543 (45:1 *SIc* – 45:2 *ferreaque
  clau-*). Right margin (gutter) mostly lost: only the *2* of 45:2 partly shows. Foot: notes o) p) q) r) in a line and
  a bit: the vote's row **3545** (labelled col. 1 line 101) kept as o) at `856 1 900`, p) q) r) **split** into `+ 856 1
  901–903` (r) runs onto the second line *exarmo et subigo.*). Catchword ***stra*** (row 3544, which the vote had as a
  text line, col. 1 line 100): `% stra` as `856 1 904`; 857 begins *stra conuellam*. No signature.

**Chapter rows.** `\c 43` (3324, 854 col. 1), `\c 44` (3420, 855 col. 1), `\c 45` (3533, 856 col. 1): each where the
page's *CAPVT XLIII.* / *XLIIII.* / *XLV.* stands; all three labels right; none added.

## Verse numbers

The vote's numbers were mostly missing or misplaced (*#9 deatis*, *#10 patent*, *#2 non tu*, *#3 Primus*, *#4
Itaque*, *#2 nam pertundam*, *#6 (qui quidem* …); every `#N` placed again.

- **Ch. 42** (25 verses, as the KJV). 854 col. 0, clear (numerals beside the line holding the start): **6** *Ego Ioua*
  (3260), **7** *ad aperiendos* (3263), **8** *Ego, cuius* (3266), **9** *Præterita* (3269), **10** *Canite* (3271),
  **11** *Clament* (3275), **12** *ouent Petræ* (3277), **13** *Ioua herois* (3281), **14** *Qui iamdiu* (3284), **15**
  *deuastabo* (3288), **16** *et cæcos* (3291), **17** *quas me res* (3295), **18** *O surdi* (3298), **19** *Quis
  cæcus* (3300), **20** *Cernuntur* (3303), **21** *Ioua pro sua* (3305). 854 col. 1 (gutter, numerals lost), by sense,
  the KJV and 1750's margin (22 *Sed ii*, 23 *Quis vestrum*, 24 *hac? Quis*, 25 *Itaque*): **22** *Sed ii* (3308),
  **23** *Quis vestrum* (3313), **24** *Quis populationi* (3315), **25** *Itaque in eos* (3319).
  - **Against the KJV:** **42:12**: the margin's 12 stands beside *habitati Cedarianis pagi: ouent Petræ* (3277; 1750
    the same line), whose only break is *pagi: ouent*: so 1738's 12 begins at *ouent Petræ incolæ*; the KJV's 12
    ("Let them give glory") begins at *adficiatur* (3279). **42:17**: 1738's 17 at *quas me res illis faciente* (3295,
    after *eos:*, numeral beside the line); the KJV's 16 ends "and not forsake them", so the KJV's 17 begins at
    *cedent retro* (3296).
- **Ch. 43** (28 verses, as the KJV). 854 col. 1 (gutter), by sense and the KJV: **1** *QVamobrem* (3325), **2** *Si
  per aquam* (3329), **3** *Nam ego* (3334), **4** *Quandoquidem* (3338), **5** *Ne metue* (3341), **6** *Iubebo*
  (3344), **7** *videlicet omnes* (3347: the line ends *adducere, vi-*, so `#7` stands before *vi-*), **8** *Educantur*
  (3350). 855 col. 0 (gutter, numerals lost), by sense and the KJV: **9** *Congregentur* (3353), **10** *Vos mihi*
  (3358), **11** *Ego, ego sum* (3364), **12** *Ego et indico* (3365), **13** *Equidem* (3370), **14** *Sic dicit Ioua
  vindex* (3373), **15** *Ego Ioua, vester* (3378), **16** *Sic dicit Ioua,* (3379), **17** *qui quadrigas* (3381),
  **18** *Ne prisca* (3385), **19** *ego sum nouum* (3387), **20** *Honorabunt* (3391), **21** *quem populum* (3395),
  **22** *Nec id vero* (3397), **23** *Non tu mihi tuorum* (3400). 855 col. 1, clear: **24** *non tu mihi pecunia*
  (3406), **25** *Ego, ego tua* (3410), **26** *Reduc* (3412), **27** *Primus* (3415), **28** *Itaque sacrarii* (3417).
- **Ch. 44** (28 verses, as the KJV). 855 col. 1, clear: **1** *QVamobrem* (3421), **2** *Sic mandat auctor* (3423),
  **3** *nam perfundam* (3426), **4** *ita vt* (3430), **5** *Hic* (3432), **6** *Sic mandat Ioua* (3436), **7** *Quod
  si* (3440), **8** *Ne pauete* (3444). 856 col. 0, clear: **9** *Simulacrorum* (3450), **10** *Quis Deum* (3454),
  **11** *vtque artifices* (3458), **12** *Faber ferrarius* (3461), **13** *Faber lignarius* (3466), **14** *Cædit*
  (3472), **15** *His homo* (3475), **16** *Partim* (3480), **17** *Ex reliquo* (3484), **18** *Non intelligunt* (3488),
  **19** *huius partem* (3493). 856 col. 1 (gutter, numerals lost), by sense and 1750's margin (20 *Cinerem*, 21 *Hæc
  memineris*, 22 beside *es. O Israelita*, 23 *Ouate*, 24 *Sic pronuntiat*, 25 *qui diuinorum*, 26 *qui serui*
  (1750's 26 a line low, beside *stultam reddo*, its breaks differing there), 27 *qui gurgitem*, 28 *qui Cyrum*):
  **20** *Cinerem* (3499), **21** *Hæc memineris* (3502), **22** *O Israelita* (3505), **23** *Ouate* (3509), **24** *Sic
  pronuntiat* (3514), **25** *qui diuinorum* (3518), **26** *qui serui* (3521), **27** *qui gurgitem* (3526), **28**
  *qui Cyrum* (3527).
  - **Against the KJV:** **44:11**: the 11 stands beside *deat, vtque artifices* (3458), the start after *deat,* and a
    wide space; the KJV's 11 ("Behold, all his fellows shall be ashamed") begins at *vt omnes eius socios* (3457).
    **44:19**: the 19 stands beside *aut solertiæ, vt ita cogitet: huius* (3493; 1750 the same line), so 1738's 19
    begins at *huius partem*; the KJV's 19 ("And none considereth in his heart") begins at *Non reuocat* (3491).
    **44:22**: placed at *O Israelita, ne obliuiscere mei* by 1750's margin and the sense; the KJV puts "O Israel,
    thou shalt not be forgotten of me" in 21 and begins 22 at *qui delicta* (3506).
- **Ch. 45** (to 2 on this leaf). 856 col. 1: **1** *SIc* (3536), **2** *Ego te* (3541; the *2* partly visible at the
  gutter). As the KJV.

## Letters lost in the gutter or at the page edge

- **854 col. 1** (right edge, gutter; written whole from what shows, 1750 (same line breaks) and the sense): *h[o-]*
  (3308), *depopula[n-]* (3309), *et [in]* (3310), *p[o-]* (3311), *defenden[te]* (3312), *ha[c]* written *hæc* (3313;
  1750 *hæc*), *po[st-]* (3314), *Iacobeo[s,]* (3315), *Israelita[s?]* (3316), *peccauimu[s,]* (3317), *nolun[t,]*
  (3318), *[in]* (3319), *v[i-]* (3320), *v[n-]* (3321), *ani[m-]* (3322), *cre[-]* (3325), *condi[-]* (3326), *me[-]*
  (3327), *meu[m]* (3328), *aqua[m]* (3329), *pe[r]* (3330), *submergent[:]* (3331), *crema[-]* (3332), *comburet[.]*
  (3333), *Israe[-]* (3334), *tuus[,]* (3335), *Aethi[-]* (3336), *addicam[.]* (3337), *pre[-]* (3338), *nam* (3341,
  last letter half cut). The stops and hyphens supplied are 1750's or the sense's; 3316's *?* is the sense's (1750's
  OCR has a stray *2* there), 3331's colon 1750's.
- **855 col. 0** (left edge, gutter): first letters shaved but legible throughout; nothing supplied.
- **856 col. 1**: line ends whole.

## Misprints and odd forms kept as printed

- 3304 ***nee obseruantur*** (42:20): the third letter has the bar of an *e* (5×), unlike *nec auditur* in the next
  line; 1750 *nec*. A misprint for *nec*, kept. **Please look.**
- 3376 ***cláustra*** (43:14): a thin slanted stroke above the *a* (5×), lighter than the letters; written as an
  acute. **Please look** (could be a speck).
- 3518 ***pórrexi*** (44:24): a clear acute over the *o* (4×); 1750 *porrexi*. Kept.
- 3262 *fœderi*, 3418 *fœde*: œ as printed. 3525 *Iudææ*.
- 3530 *Hierosoly-*: the *i* is broken (looks like *Hl*); written *Hierosoly-*. 3531 *refici*, *fundari*: the
  i-dots sit askew, not accents.
- 3353 *gentes o-/mnes*: lower-case *o* as printed.
- Commas with no space after them: 3264 *oculos,ad*, 3273 *terrarum,qui*, 3278 *incolæ,ex*, 3295 *faciente,nec*,
  3300 *est,nisi*, 3380 *viam,per*, 3416 *peccauit,tuique*, 3425 *Iacobee,tu*, 3537 *ro,cuius*.
- Tight settings written with their space: 3265 *ex ergastulo*, 3280 *insulis prædicetur*, 3260 *ea dans*, 3464 *vi
  agit*, 3471 *in æde*; 855's note *n)Moses* written `n) Moses`.
- Italic colons and question marks (3330 *adsum:*, 3356 *gnificabit?*, 3303 *seruus?*, 3461 *pudeat?*, 3508 *leo:*)
  written plain.
- Stops checked: 3456 ***flet,*** and *profuturum,*: commas, each with a faint grey dot above (6×), taken as
  show-through, not semicolons (1750 commas); the faint mark after *quum* (3456) is a speck, no comma (1750 none).
  **Please look.** 3518 *pórrexi:* a colon. Note o) ends with a full stop.
- Thin grey vertical marks (inked spaces) after *liberat,* (3501) and before *qui gurgitem* (3526; the vote read it
  as `[`): not text, left out. A faint dash before *Faber ferrarius* (3461): a speck.
- f/ſ checked: 3474 *sata* (ſ, no bar on the right), 3464 *esuriens*, 3465 *fessus*, 3290 *stagnaque*, 3527
  *exsiccans*; *futiles*, *fessus* (f) f.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked; 3417 *me deliquerunt* starts a hair right, not
an indent). Drop capitals: 3325 ***QVamobrem*** (43:1, Q over three lines), 3421 ***QVamobrem*** (44:1, Q over three
lines), 3536 ***SIc*** (45:1, S over three lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 854: **i)** *vrbs est Arabiæ caput.* (before *Petræ*, 3277); **k)** *Israelitæ, qui deberent esse serui mei.*
  (before *seruus*, 3300).
- 855: **l)** *scilicet Deus.* (before *alienus*, 3367; the letter mostly lost in the gutter, *l* by the call and the
  sequence); **m)** *de exitu ex Aegypto.* (before *qui per mare*, 3380); **n)** *Moses et Aharon.* (before
  *interpretes*, 3416).
- 856: **o)** *nefarium simulacrum.* (before *nefas*, 3498); **p)** *frustra laborat.* (before *Cinerem*, 3499); **q)**
  *terra quæ infima est.* (before *ima*, 3510); **r)** *reges exarmo et subigo.* (before *regumque*, 3539).

## G./L./H. marks and asterisks

No G./L./H. marks. Asterisks (taken out): 3375 before *mittam Babylonem* (43:14); 3397 before *Nec id vero* (43:22);
3443 before *futura venturaque* (44:7); 3502 before *se falso agere* (44:20).

## Lost, added and removed rows

- Removed (4): **3307** and **3497** (running heads), **3534, 3535** (ch. 45's italic summary).
- Added (9): `+ 854 1 900, 901` (notes i, k), `+ 854 1 902` (catchword *cantur*), `+ 855 1 901, 902` (notes m, n),
  `+ 855 1 903` (catchword *estis*), `+ 856 1 901–903` (notes p, q, r).
- Moved/relabelled: 3368 *addixi.* from 855 col. 0 to `855 1 71`; 3402 (note l) to `855 1 900`; 3545 (note o) to
  `856 1 900`; 3544 `% stra` to `856 1 904`.
- Line break 3306/3308: the vote's *magn-* / *legem*; printed *magnam le-* / *gem*.
- Text the vote lost within lines: 3527 *eius* (*iubeo, eius exsiccans*); 3426 *perfundam* (vote *pertundam*).

## Wording doubts

- 3304 (42:20) 1738 ***nee obseruantur***, 1750 *nec*: a misprint in 1738.
- 3518 (44:24) 1738 ***pórrexi*** (accent), 1750 *porrexi*.
- 3313 (42:23) *hæc*: cut at the gutter after *ha*; *hæc* from 1750.
- Otherwise 1738 and 1750 agree in wording on these leaves.

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB:
42:5b–25; 43:1–28; 44:1–28; 45:1–2a (*ferreaque claustra*, the catchword *stra*, continues on 857). Nothing the Hebrew
has is missing from the page, and no clause is lost in the reading (the vote's losses, *eius* in 44:27, *magnam* in
42:21 and the misplaced *addixi.*, are restored).

## Uncertain, for Claude to check on the page

- 3304 *nee* (misprint), 3376 *cláustra* (accent or speck), 3456 *flet,* / *profuturum,* (comma or faint semicolon).
- Verse starts where 1738's margin is lost: 42:22–25 and 43:1–8 (854 col. 1), 43:9–23 (855 col. 0), 44:20–28 (856
  col. 1; by 1750's margin).
- 1738's numbering against the KJV: 42:12, 42:17, 44:11, 44:19, 44:22 (above).

## Summary

293 rows written (288 of the vote's rows in range, less 4 removed, plus 9 added); 233 of the vote's rows changed in
text (OCR letters, ſ/f, æ, stops, verse numbers, note calls and asterisks taken out, note and catchword rows
rewritten), 4 relabelled or moved. All three `\c` rows (43–45) correct as labelled.

---

# Reader 15: rows 3546–3823 (Isaiah 45:2 *stra conuellam* – 49:2 *simile red-*, catchword *didit*), leaves 857–859

Read on the whole page images (`1738-page-0857/0858/0859.jpg`), each column in five bands at 1.1–1.4×; doubtful
letters, stops, accents, f/ſ and the note lines at 3–5×. Reading sheets not needed. 1750
(`sources/archive/1750/text.txt` 110385–110830) used as a check on wording, on the words lost at 858 col. 1's cut edge,
and on margins (its OCR keeps a few numerals: 45:3, 4, 5, 7; 47:9–14; 48:20–22). `Isa1-66.doubts.tsv` has no rows on
these leaves; no Wikisource for these chapters.

## Leaves and what is on them

- **857** (p. 783, recto; head *Cap. 45. 46. ESAIAS. 783*, not in the vote). Col. 0: rows 3546–3585, 3587–3593 (45:2
  *stra conuellam* – 45:14 *quo exce-*); its left margin is the gutter: every numeral lost. Stray marks at the margin
  (*:* before *tamen ignores*, *'* before *quam*) are not text. **Row 3586 (*raelis.*, labelled col. 0 line 89) is the
  last line of 45:25 in col. 1**: moved to `857 1 89`. Col. 1: rows 3597–3635, 3586 (45:14 *pto Deus* – 45:25
  *Israelis.*), rule, *CAPVT XLVI.* and its summary (*Simulacrorum indignitas. … salus pro Iacobeis.*, not in the vote),
  `\c 46` (3636), rows 3637–3639 (46:1 *SVccumbit* – *sarcinas vestras*), then the catchword ***adeo*** (row 3640,
  which the vote had as a text line; 858 begins *adeo ponderosas*): `% adeo` at `857 1 906`. Right margin clear.
  Foot: notes s) to z) in four lines across the page: the vote's rows 3594–3596 (labelled col. 0 lines 98–100) kept as
  s) t) u) (`857 1 900–902`, re-split one note per row: 3594 held s) t) and the start of u)), x) y) z) added as `+ 857
  1 903–905` (z) is a fourth line the vote lacked). No signature.
- **858** (p. 784, verso; head *784 ESAIAS. Cap. 46. 47.*). Col. 0: rows 3641–3679 (46:1 *adeo ponderosas* – 46:13
  *donabo.*), rule, *CAPVT XLVII.* and its summary (*Vates ad Babylonem, … In astrologos futiles, et gloriosos.*, not in
  the vote), `\c 47` (3680), rows 3681–3685 (47:1 *DEscende* – 47:2 *Prehende*); left margin clear. Col. 1: rows
  3686–3734 (47:2 *molam* – 47:14 *ad quem se-*), then the catchword ***deatur*** (row 3735, which the vote had as a
  text line): `% deatur` at `858 1 904`. **Col. 1's right side is cut by the gutter/scan edge**: the last one to four
  letters of most lines and every margin numeral lost (below). Foot: notes a) b) c) d) (letters restart at a)), in a
  line and a bit, not in the vote: added `+ 858 1 900–903`. No signature.
- **859** (p. 785, recto; head *Cap. 48. 49. ESAIAS. 785*). Col. 0: rows 3736–3739 (47:14 *deatur.* – 47:15
  *indefensa.*), **row 3740 (*ii — — +m—mmt —*, the rule) removed**, *CAPVT XLVIII.* and its summary (*Ad Iacobidam
  Ioua iratus. … ad Iouam redimentem captiuos.*, not in the vote), `\c 48` (3741), rows 3742–3778 (48:1 *AVdite* – 48:12
  *Audi me*); left margin (gutter): numerals all lost. Col. 1: rows 3781–3816 (48:12 *Iacobida* – 48:22 *impiis.*),
  rule, *CAPVT XLIX.* and its summary (*Ad populos longinquos Christus. … Ioua promissiones clementiæ plenæ.*, not in the
  vote), `\c 49` (3817), rows 3818–3822 (49:1 *AVdite* – 49:2 *simile red-*), catchword ***didit*** (row 3823, as a text
  line in the vote): `% didit` at `859 1 906`. Right margin clear. Foot: notes a) to f) (letters restart at a) again)
  in three lines: the vote's rows 3779 (a), b), start of c)) and 3780 (end of c), d) e), start of f)), labelled col. 0
  lines 97–98, kept as a) and b) at `859 1 900–901`, and c) d) e) f) **split** off as `+ 859 1 902–905` (f) runs onto a
  third line the vote lacked). Signature ***Ddd*** at the foot, not in the vote: added `+ 859 1 907`.

**Chapter rows.** `\c 46` (3636, 857 col. 1), `\c 47` (3680, 858 col. 0), `\c 48` (3741, 859 col. 0), `\c 49` (3817,
859 col. 1): each where the page's *CAPVT XLVI.* / *XLVII.* / *XLVIII.* / *XLIX.* stands; all four labels right; none
added.

## Verse numbers

The vote's numbers were mostly missing or wrong (*#2 aperta-que*, *#3 Pudebit*, *#7 seque*, *#2 Audite*, *#6
portatumque* …); every `#N` placed again.

- **Ch. 45** (25 verses, as the KJV). 857 col. 0 (gutter, numerals lost), by sense, the KJV and 1750's margin (3 beside
  *stra conuellam*, 4 *qui te, inquam*, 5 *Ego Ioua*, 7 *qui lumen*): **3** *et tibi occultos* (3546), **4** *qui te,
  inquam* (3550), **5** *Ego Ioua* (3554), **6** *vt sciatur* (3557), **7** *qui lumen* (3560), **8** *Rorate* (3563),
  **9** *Væ, qui contendit* (3567), **10** *Væ, qui quærit* (3571), **11** *Sic dicit Israelitarum* (3573), **12**
  *Ego, qui terram* (3577), **13** *ego idem illum* (3581), **14** *Sic dicit Ioua: Aegyptiorum* (3587). 857 col. 1,
  clear: **15** *Sane* (3597), **16** *Pudebit* (3599), **17** *Israelitæ* (3601), **18** *Sic enim* (3604), **19** *non
  occulte* (3609), **20** *Coite* (3613), **21** *Declarate* (3618), **22** *Recipite* (3624), **23** *Per me iuro*
  (3627), **24** *seque in Ioua* (3631), **25** *in Ioua iustum* (3634). As the KJV.
- **Ch. 46** (13 verses, as the KJV). 857 col. 1: **1** *SVccumbit* (3637). 858 col. 0, clear: **2** *vt collapsa*
  (3642; the 2 beside *tudinis, vt*), **3** *Audite* (3644), **4** *Etiam* (3648), **5** *cui me* (3651), **6** *Qui
  profundunt* (3654), **7** *Tollunt* (3658), **8** *Recordamini* (3662), **9** *recordamini iam olim* (3664), **10**
  *Deum,* (3666), **11** *qui ex oriente* (3671), **12** *Audite* (3674), **13** *Iustitiam* (3676).
  - **Against the KJV:** **46:10**: 1738's 10 begins at *Deum, cuius nullus sit similis* (the margin's 10 beside *præter quem sit
    nullus: Deum,*); the KJV's 9 ends "there is none like me", so the KJV's 10 begins at *qui secutura præsignifico*
    (3667).
- **Ch. 47** (15 verses, as the KJV). 858 col. 0: **1** *DEscende* (3681), **2** *Prehende* (3685). 858 col. 1 (cut
  edge, numerals lost), by sense, the KJV and 1750's margin (9 *Atqui eue-*, 10 *quae ista*, 11 *Atqui eueniet*, 12
  *Sta*, 13 *Adsint*, 14 *Illi*): **3** *Detegentur* (3688), **4** *Vindex* (3692), **5** *Sede tacita* (3694), **6**
  *quæ quum ego* (3696), **7** *te semper dominam* (3701), **8** *Quapropter* (3704), **9** *Atque euenient* (3708),
  **10** *quæ ista improbitate* (3713), **11** *Atqui eueniet* (3717), **12** *Sta* (3722), **13** *Adsint* (3727),
  **14** *Illì vero* (3731). 859 col. 0 (gutter): **15** *Tales* (3736), by sense. As the KJV (47:13's "Thou art wearied
  in the multitude of thy counsels" is inside 1738's 12, *et, præ multitudine … corroborari*; 1738's 13 at *Adsint*
  by 1750's margin, = the KJV's 13b "Let now the astrologers … stand up").
- **Ch. 48** (22 verses, as the KJV). 859 col. 0 (gutter, numerals lost), by sense and the KJV only (1750's OCR keeps
  no numerals here): **1** *AVdite* (3742), **2** *vtpote* (3747), **3** *Superiora* (3750), **4** *Quoniam* (3753),
  **5** *ea tibi prædixi* (3756), **6** *Quod si* (3759), **7** *quæ nunc fiunt* (3763), **8** *quæ nec audiueras*
  (3766), **9** *Mei nominis* (3770), **10** *Explorabo* (3773), **11** *Mea caussa* (3775), **12** *Audi me* (3778).
  859 col. 1, clear: **13** *ego, cuius manus* (3783), **14** *Coite* (3786), **15** *Ego, ego* (3791), **16**
  *Accedite* (3793), **17** *Sic dicit* (3798), **18** *Quod si* (3801), **19** *esset et tuum* (3804), **20** *Exite*
  (3808), **21** *redemit* (3811), **22** *Pacem* (3815).
  - **Against the KJV:** **48:21**: the margin's 21 stands beside *diuulgate terras: dicite: redemit* (3811); the
    widest space on that line is before *redemit*, so placed there (*dicite* is the other candidate; please look). The
    KJV puts "The LORD hath redeemed his servant Jacob" in 20 and begins 21 at *neque sitiunt* (3812). 1738's 5–8 (col.
    0) placed at the KJV's starts; 1738 may differ there and the margin is lost.
- **Ch. 49** (to 2 on this leaf). 859 col. 1: **1** *AVdite* (3818; the 1 faint beside *atten-*), **2** *meumque os*
  (3822; the 2 stands half a line low, beside the catchword *didit*). As the KJV.

## Letters lost in the gutter or at the page edge

- **858 col. 1** (right edge cut): written whole from what shows, 1750 and the sense: *dete[ge]* (3686), *de[-]* (3687),
  *Dete[-]* (3688), *adparebuntqu[e]* (3689), *ne[c]* (3690; 1750 *nec*), *occurre[t.]* (3691; 1750 *occurret.*), *ar[-]*
  (3692), *Israelitaru[m.]* (3693), *tenebra[s,]* (3694), *deincep[s]* (3695), *qu[æ]* (3696), *pro[-]* (3697),
  *tib[i]* (3698), *i[n]* (3699), *tu[o]* (3700), *dominam* (3701, last letter cut), *ho[c]* (3702), *exitu[s]* (3703),
  *de[-]* (3704), *cogitan[s]* (3705), *es[-]* (3706), *ne[c]* (3707), *eue[-]* (3708), *eode[m]* (3709), *plen[e]*
  (3710), *præstigia[s,]* (3711), *vi[m,]* (3712), *nega[s,]* (3713), *sapienti[a]* (3714), *cogita[s]* (3715),
  *præte[r]* (3716), *tib[i]* (3717), *ac[-]* (3718), *po[t-]* (3719), *d[e]* (3720), *vasti[-]* (3721),
  *astrologi[a]* (3722), *i[n]* (3723), *[si]* (3724), *multi[-]* (3725), *fatiga[-]* (3726), *teque* (3727, cut),
  *con[-]* (3728), *luni[s]* (3729), *casibus[.]* (3730), *ign[i]* (3731), *[a]* (3732), *calescen[-]* (3733), *se[-]*
  (3734). The stops supplied are 1750's (it has *nec*, *occurret.*, *Israelitarum.*, *tenebras,*, *præstigias,*, *vim,*,
  *negas,*, *casibus.*).
- **857 col. 0, 859 col. 0** (left edge, gutter): first letters slightly shaved but legible; nothing supplied.

## Misprints and odd forms kept as printed

- 3645 ***omnnes*** (46:3): two *n* clear (4×); 1750 *omnes*. Kept.
- 3597 ***is Deus*** (45:15): *is*, blotted but plain (4×); 1750 the same.
- 3611 ***iacobeam***, 3645 *iacobea*, 3742 *iacobea*, 3645–3646 *is-/raeliticæ*: lower-case as printed (zoomed).
- 3731 ***Illì***: a grave over the *i* (4×). Kept.
- 3658 ***humeris***: the *e* is a broken sort set high (*humᵉris*); written *humeris*.
- 3572 ***gignat,, aut***: after the comma a second, smaller and lighter comma on the line (4×); 1750 one comma. Kept
  as two. **Please look** (could be a spacing sort inked).
- 3566 *me Ioua*: a speck between *m* and *e* (4×), not an accent; written *me*.
- 3678 ***abfuturam***: the crossbar crosses the stem (f, 4×); 1750 *abfuturam*.
- 3688 *Dete-/gentur*; 3768–3769 *a-/cturum* (the *ct* ligature).
- Commas with no space after them: 3592 *tibus,et*, 3598 *es,qui*, *occultes,Deus*, 3676 *præsentabo,non*, 3727
  *ta,corroborari*, 3776 *faciam,(alioqui*, 3808 *Babylone,fugite*.
- Tight settings written with their space: 3550 *qui te*, 3598 *Deus Israelitarum*, 3764 *aut ante hac*, 3802
  *intenderes, esset* (the note call stands in the space).
- Italic colons (3592 *suppliciter:*, 3638 *bo:*, 3666 *nullus:*) and the italic question mark written plain.
- f/ſ checked: 3559 *sit* (nub on the left only), 3663 ***sontes*** (ſ), 3656 *fusore* (f then ſ); 3779 note a)
  *fonte* (f).
- 3708 ***Atque euenient*** (47:9): 1738 *Atque*, 1750 *Atqui* (see wording doubts).

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: 3637 ***SVccumbit*** (46:1, S
over three lines), 3681 ***DEscende*** (47:1, D over three lines), 3742 ***AVdite*** (48:1, A over three lines), 3818
***AVdite*** (49:1, A over three lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 857 (letters run on from 856's r)): **s)** *videlicet bellum, pestem, famem.* (before *malumque*, 3562); **t)**
  *scilicet iusti.* (before *illius*, 3566); **u)** *perinde indignum est, a Deo facti rationem exigere, ac si quis ex
  parentibus rationem suæ generationis exigat.* (before *Væ, qui quærit*, 3571); **x)** *facultates,* (ends with a
  comma, as printed; before *labor*, 3588); **y)** *scilicet vt necromantes aut Apollonis vates.* (before *occulte*,
  3609); **z)** *simulacrum ligneum.* (before *simulacri*, 3616).
- 858 (letters restart at a)): **a)** *scilicet iumenta.* (before *collapsa*, 3642); **b)** *inexpugnata.* (before
  *virgo*, 3681); **c)** *nullo mihi resistente.* (after the asterisk, before *nec*, 3690); **d)** *copiam* … then the
  line is cut at the gutter; a second line under col. 0 reads *edit,* and a blotted letter (an *n* or a numeral?).
  Written `% d) copiam […] edit, […]`. **Its call is not visible** (probably in a cut line end of col. 1; *tantam vim*,
  3712, is the likeliest word, *copiam* glossing *vim*). **Please look**, and whether *edit, …* belongs to d) or is
  another note.
- 859 (letters restart at a)): **a)** *fonte, semine.* (before *aqua*, 3744); **b)** *videlicet de Senacheribi casu.*
  (before *Superiora*, 3750); **c)** *hoc est esse, vt Matth. quinto.* (before *vocari*, 3770); **d)** *Cyrum.* (before
  *illum amat*, 3788); **e)** *abundaret.* (before *esset tua*, 3802); **f)** *Hoc dicit vt intelligatur, hanc
  felicitatem solis piis promitti,* (ends with a comma, as printed; before *Pacem*, 3815).

## G./L./H. marks and asterisks

No G./L./H. marks. Asterisks (taken out): 3643 before *nec onus* (46:2); 3690 before *nec mihi* (47:3, with the call
c)); 3759 before *Quod si audiueras* (48:6); 3794 before *Non tecte* (48:16).

## Lost, added and removed rows

- Removed (1): **3740** (the rule above *CAPVT XLVIII.*).
- Added (12): `+ 857 1 903–905` (notes x, y, z); `+ 858 1 900–903` (notes a–d); `+ 859 1 902–905` (notes c–f); `+ 859
  1 907` (signature *Ddd*).
- Moved/relabelled: 3586 *raelis.* from 857 col. 0 to `857 1 89`; 3594–3596 (notes s–u) to `857 1 900–902`; 3640 `%
  adeo` to `857 1 906`; 3735 `% deatur` to `858 1 904`; 3779–3780 (notes a, b) to `859 1 900–901`; 3823 `% didit` to
  `859 1 906`.
- Text the vote lost within lines: 3777 *gloriam*, 3808 *fugite*, 3769 *cturum* (vote *Sturum*), 3567 *Væ*.

## Wording doubts

- 3708 (47:9) 1738 ***Atque euenient tibi hæc duo***, 1750 *Atqui eue-/nient*: the *e* plain in 1738 (the line end is
  cut but *Atque* is whole).
- 3645 (46:3) 1738 *omnnes*, 1750 *omnes*: a misprint in 1738.
- 3572 (45:10) 1738 *gignat,,*, 1750 *gignat,*.
- Otherwise 1738 and 1750 agree in wording on these leaves (1750 reads *dicens* for *dicent* at 45:24, an OCR or 1750
  slip; 1738 *dicent*, clear).

## Omission check

Every printed line read and linked to the next by its hyphen or sense; each verse checked against the KJV/BSB: 45:2b–25;
46:1–13; 47:1–15; 48:1–22; 49:1–2a. Nothing the Hebrew has is missing from the page (48:12–13's "I am he; I am the
first, I also am the last" = *Ego sum, ego primus et idem postremus*). No clause lost in the reading; the vote's losses
(*gloriam* 48:11, *fugite* 48:20, the misplaced *raelis.*) are restored.

## Uncertain, for Claude to check on the page

- 858's note d) (*copiam […] edit, […]*) and its call, both cut at the gutter.
- 3572 *gignat,,* (second comma or a spacing sort).
- 48:21 at *redemit* or *dicite* (3811).
- Verse starts where 1738's margin is lost: 45:3–14 (857 col. 0), 47:3–14 (858 col. 1; by 1750's margin from 9), 47:15
  and 48:2–12 (859 col. 0; by sense and the KJV only).
- 1738's numbering against the KJV: 46:10 (at *Deum,*), 48:21.

## Summary

289 rows written (278 of the vote's rows in range, less 1 removed, plus 12 added); 225 of the vote's rows changed in
text (OCR letters, ſ/f, æ, stops, verse numbers, note calls and asterisks taken out, note and catchword rows rewritten),
8 relabelled or moved. All four `\c` rows (46–49) correct as labelled.

---

# Reader 16: rows 3824–4109 (Isaiah 49:2 *didit acuti gladii* – 52:7 *O quam elegantes*, catchword *sunt*), leaves 860–862

I read every row on the whole page images (`1738-page-0860/0861/0862.jpg`), each column in four or five bands at
1.2–1.4×, and zoomed doubtful letters, stops, accents, f/ſ and the note lines at 4–6×. The reading sheets were not
needed. I used 1750 (`sources/archive/1750/text.txt` 110860–111290) to check the wording, the letters lost at 861
col. 0's gutter and 862 col. 1's cut edge, and the margins (its OCR keeps 49:24–26, 50:2–4 and 51:20–22).
`Isa1-66.doubts.tsv` has no rows on these leaves, and Wikisource has none of these chapters.

## Leaves and what is on them

- **860** (p. 786, verso; head *786 ESAIAS. Cap. 49.*, not in the vote). Col. 0: rows 3824–3870 (49:2 *didit acuti
  gladii* – 49:12 *alii ab au-*). Its left margin is clear and numerals 3–12 can all be read. Col. 1: rows 3872–3918
  (49:12 *strali terra* – 49:25 *et captus forti auferetur:*), then the catchword ***et fe-*** (row 3919, which the vote
  labelled line 98 as text), written `% et fe-` at `860 1 906`. The right margin is at the scan's edge: numerals 20–25
  show only as fragments, and I placed them by the fragments, the sequence and the sense. Foot: notes g) to m) in four
  lines across the page. I kept the vote's rows 3920–3922 (lines 99–101) as g), h) and i) (`860 1 900–902`), one note
  per row (3920 held g) and the start of h); 3922 held the end of i), plus k) and l)). I added k) and l) as `+ 860 1
  903–904` and moved row 3871 (labelled col. 0 line 102: the note line *m) tui quæ fueris orba.*) to `860 1 905`. No
  signature.
- **861** (p. 787, recto; head *Cap. 50. 51. ESAIAS. 787*). Col. 0: rows 3923–3931 (49:25 *et feroci* – 49:26
  *numen.*), a rule, *CAPVT L.* and its summary (*Scelera sunt calamitatum caussæ. … Rixantium et seditiosorum pœna in
  dissidio.*). **Rows 3933–3934 removed**: they are the summary's last line, with the vote's `#1`. Then `\c 50`
  (3932) and rows 3935–3940, 3942–3968 (50:1 *SIc dicit* – 50:8 *acce-*). **Row 3941 (*gendttf.*, labelled col. 0 line
  71) removed**: it is *gendus.*, the last word of chapter 51's summary in col. 1. The left margin is the gutter: every
  numeral is lost and the first letter of several lines is shaved (see below). Col. 1: rows 3971–3983 (50:8 *dat ad me*
  – 50:11 *in dolore ia-*), then **`+ 861 1 64` *cebitis.***, a line the vote lost. Then a rule, *CAPVT LI.* and its
  summary (*Ad iustos Deus, consolandus est Sionis mons. … calix non amplius attingendus.*). **Rows 3985–3988 removed**:
  they are that summary, the first of them with the vote's `#1`. Then `\c 51` (3984) and rows 3989–4015 (51:1 *AVdite*
  – 51:6 *mea sa-*). The right margin is clear. Foot: the vote's row 4016 (*Ddd a ius*) is the catchword ***lus*** and
  the signature ***Ddd 2***, written `+ 861 1 903 % lus` and 4016 as `861 1 904 % Ddd 2`. Notes n), o) and p) in two
  lines across the page: I kept rows 3969–3970 (labelled col. 0 lines 100–101) as n) and p) at `861 1 900` and `902`,
  and split o) off as `+ 861 1 901`.
- **862** (p. 788, verso; head *788 ESAIAS. Cap. 51. 52.*). **Row 4066 (*Cap. 51.52*, the running head) removed.**
  Col. 0: rows 4017–4065 (51:6 *lus semper* – 51:18 *quos educa-*). The left margin is clear and numerals 7–18 can be
  read. Col. 1: rows 4067–4085 (51:18 *sti, nullus est* – 51:23 *transeuntibus.*), a rule, *CAPVT LII.* and its summary
  (*Ad adflictam Hierosolymam Ioua. … Hierosolymæ restauratio.*, not in the vote), `\c 52` (4086), and rows 4087–4109
  (52:1 *EIa* – 52:7 *O quam elegantes*). The catchword ***sunt*** is not in the vote: added as `+ 862 1 903`. **The
  scan's edge cuts col. 1's right side**: many lines lose their last one or two letters, and every margin numeral is
  lost (see below). Foot: notes q), r) and s) in a line and a bit, not in the vote: added as `+ 862 1 900–902`. No
  signature.

**Chapter rows.** `\c 50` (3932, 861 col. 0), `\c 51` (3984, 861 col. 1) and `\c 52` (4086, 862 col. 1) each stand
where the page's *CAPVT L.* / *LI.* / *LII.* stands. The labels are right and none was added.

## Verse numbers

The vote's numbers were mostly missing or wrong (*#2 mihique*, *#3 Atqui*, *#4 parum*, *#5 exire*, *#6 adeo*, *#7
eruntque*, *#2 dat ad me*, *#3 En*, *#2 Solabitur*, *#5 Ergo*, *#6 At ego*, *#7 verba*, *#8 Expergiscere*, *#9
quam*), so I placed every `#N` again.

- **Ch. 49** (26 verses, as the KJV). 860 col. 0 (margin clear; each numeral sits half a line low): **3** *mihique ita
  dixit* (3827), **4** *Atqui* (3829), **5** *Itaque dicit* (3834), **6** *parum est* (3840), **7** *Sic adloquitur*
  (3845), **8** *Sic dicit Ioua* (3852), **9** *vt vinctos* (3858), **10** *Non esurient* (3862), **11** *reddamque*
  (3866), **12** *Alii* (3869). 860 col. 1 (at the edge: 13–19 lost, 20–25 as fragments), all placed by sense and the
  KJV: **13** *Ouate* (3872), **14** *Et dicit Sion* (3876), **15** *Scilicet* (3878), **16** *Ego te* (3882), **17**
  *Adproperant* (3884), **18** *Conii-/ce* (3886), **19** *adeo vt* (3892), **20** *Adhuc* (3896), **21** *Et tu sic*
  (3899), **22** *Sic dicit* (3904), **23** *eruntque* (3909), **24** *Aufereturne* (3916), **25** *Et tamen* (3917).
  1750's margin agrees at 24 and 26. 861 col. 0 (gutter): **26** *et eos* (3926; 1750's margin has 26 there).
  - **Against the KJV:** 1738's 49:5 keeps *dicit, inquam:* (the KJV's 6 opens "And he said"), and its 6 begins at
    *parum est*. Otherwise as the KJV.
- **Ch. 50** (11 verses, as the KJV). 861 col. 0 (gutter, numerals lost), placed by sense, the KJV and 1750's margin
  (2, 3, 4): **1** *SIc* (3935), **2** *Cur* (3942), **3** *qui pullo* (3950), **4** *Dominus Ioua mihi linguam*
  (3952), **5** *Dominus Ioua mihi aurem* (3957; it follows the comma of *audiam,*, zoomed 5×), **6** *Tergum* (3959),
  **7** *et Dominus* (3962), **8** *Adest* (3966). 861 col. 1 (margin clear): **9** *Quum Dominus* (3971), **10** *Qui
  vestrum* (3975), **11** *En* (3979).
- **Ch. 51** (23 verses, as the KJV). 861 col. 1 (clear): **1** *AVdite* (3989), **2** *Spectate* (3992), **3**
  *Solabitur* (3996), **4** *Attendite* (4002), **5** *Aduentat* (4006), **6** *Attollite* (4010). 862 col. 0 (clear):
  **7** *Audite* (4018), **8** *Etenim* (4022), **9** *Eia* (4027), **10** *Nonne tu is es, qui marinas* (4031), **11**
  *Ergo* (4035), **12** *Ego, ego* (4039), **13** *oblitusque* (4044), **14** *Vbi vero* (4048), **15** *At ego*
  (4051), **16** *verba* (4054), **17** *Expergi cere* (4059), **18** *quam qui* (4063). 862 col. 1 (cut edge, numerals
  lost), placed by sense, the KJV and 1750's margin (20 *Nati*, 21, 22): **19** *Duo hæc* (4067), **20** *Nati*
  (4070), **21** *Quapropter* (4073), **22** *Sic dicit* (4075), **23** *quin eum* (4080; by sequence and the KJV only).
  - **Against the KJV:** **51:14**: the margin's 14 stands beside *ad perdendum? Vbi vero est ty-*, so 1738's 14
    begins at *Vbi vero est tyranni furor* (= the KJV's 13b, "and where is the fury of the oppressor?"). The KJV's 14
    begins at *vltro citroque solui festinantis*.
- **Ch. 52** (to 7 on this leaf). 862 col. 1 (cut edge), placed by sense and the KJV: **1** *EIa* (4087), **2**
  *Excute* (4092), **3** *Nam sic* (4094), **4** *Sic enim* (4096), **5** *Iam vero* (4101), **6** *Quocirca* (4106),
  **7** *O quam* (4109).

## Letters lost in the gutter or at the page edge

- **861 col. 0** (left edge, gutter): first letters shaved; I wrote each word whole from what shows, the sense and
  1750: *[h]i* (3953), *[D]ominus* (3957), *[n]ec* (3958), *[g]enasque* (3960), *[c]iem* (3961), *[q]ue* (3962),
  *[I]oua* (3963), *[i]nturbatus* (3964), *[m]oreum* (3965), *[i]ri* (3966), *[c]ui* (3967; 1750 *cui*), *[s]i*
  (3968).
- **862 col. 1** (right edge cut): last letters supplied from the sense and 1750, which breaks these lines as 1738
  does: *eue[-]* (4067), *dolet[?]* (4068), *e[t]* (4069), *Nat[i]* (4070), *vica[-]* (4071), *De[i]* (4072), *Qua[-]*
  (4073), *e[t]* (4074), *Domi[-]* (4075), *popul[i]* (4076), *tæ[-]* (4077), *fæce[m]* (4078), *de[-]* (4079),
  *eu[m]* (4080), *exstinctori[-]* (4081), *im[-]* (4082), *dorsumqu[e]* (4083), *suppona[s]* (4084), *deco[-]*
  (4088), *impurus[.]* (4091), *commorandum[:]* (4099), *im[-]* (4100), *eiu[-]* (4103), *audiat[?]* (4105), *me[-]*
  (4106), *e[-]* (4107). The edge letters of *colli*, *Nam*, *nulla* and *elegantes* are faint but there. The *?* in
  4068 is 1750's.
- 860 col. 1: the line ends are whole; only the margin numerals are cut.

## Misprints and odd forms kept as printed

- 4059 ***Expergi cere*** (51:17): there is a letter-wide gap between *Expergi* and *cere* with no ink in it (5×), so
  the long s did not print (or was pulled). Written as seen, with the space; 1750 has *Expergiscere*. **Please look and
  decide.**
- 3831 ***consumô*** (49:4): a circumflex-shaped accent over the *o* (4×). Kept.
- 3999 ***Iouanî*** (51:3, *quales Iouanî sunt horti*): a circumflex over the final *i* (5×). Kept.
- 4033 *qui maris*: the *i*'s dot is heavy and slightly peaked (5×). I read it as a plain dot (*qui*), but it may be a
  circumflex like *Iouanî*'s. **Please look.**
- 3896 *ratoribus.*: the last *s* is a small sort set low (*ratoribuₛ*); written *ratoribus*.
- 3836 *Iacobeos*: a capital I (chapter 48 has lower-case *iacobea*).
- 3946 ***adserere*** (50:2): long s, with the nub on the left only (5×); the vote and 1750's OCR have *adferere*.
- 3968 and 4077 *caussam* (ſſ); 3912 *dimisso* (1750 *demisso*).
- 3935 ***SIc***: the drop capital S, then a capital I, then lower case.
- Stops with no space after them, kept: 3840 *est,vt*, 3847 *animam,hominibus*, 3848 *natum,dominantium*, 3876
  *Sion,se*, 3879 *sui,immisericors*, 3926 *eos,qui*, 4029 *temporibus.Nonne*, 4030 *es,qui* and *exscidisti,qui*,
  4089 *tui,Hierosolyma*, 4094 *vinculis,captiua*, and note p)'s *Saræ,prolem*. Row 3876 is ***pes. #14 Et***: the page
  prints *pes.Et* with no space, and the space is written only so the verse mark can stand.
- Tight settings written with their space: 3824 *acuti gladii*, 3862 *Non esurient*, 3882 *Ego te*, 4041 *tu es*.
- Line-end hyphens printed as a raised dot (3854 *tuta·*, 3872 *ex·*) are written as hyphens.
- Italic colons (3839 *inquam:*, 4058 *Sioni:*, 4080 *potabis:*) and italic question marks are written plain.
- f/ſ and stops checked: 3946 *adserere* (ſ). 3862 *sitient,* ends in a comma (its tail drops below the line, 4×),
  not a semicolon.

## Paragraph indents and drop capitals

No indented line on the three leaves (I checked each column's left edge). Drop capitals: 3935 ***SIc*** (50:1, S over
three lines), 3989 ***AVdite*** (51:1, A over three lines), 4087 ***EIa*** (52:1, E over three lines).

## Footnotes (the word each hangs on; calls taken out of the text rows)

- 860 (letters run on from 859's f)): **g)** *Israelitam vocat Christum Israele prognatum.* (before *Israelita*,
  3828); **h)** *licet frustra doceam Israelitas, at non frustra seruio Iouæ, quem penes est me remunerari.* (before
  *tametsi*, 3831; *Israe-/litas* joined); **i)** *Christum.* (before *contemtam*, 3846); **k)** *molliter premam et
  informabo, vt solet recens natus infans.* (after *palmis*, before *imprimam*, 3882); **l)** *curans.* (before *in
  conspectu*, 3883); **m)** *tui quæ fueris orba.* (before *orbitatis*, 3897). The *r* of *fueris* is broken; read by
  sense at 5×.
- 861: **n)** *Christo.* Only the *)* shows; the letter is lost in the gutter, and *n* comes from the call before
  *seruo* (3976). **o)** *vide finem cap. 1. et cap. 47, 14* (before *vos*, 3979). The note has no final stop, and the
  mark after *47* is a round blob, read as a comma (6×). **p)** *Sicut seni Abrahamo, et sterili Saræ,prolem dedi, sic
  et vos, (qui steriles videmini,) propagabo.* (before the second *Spectate*, 3992).
- 862: **q)** *Pharaonem.* (before *cetum*, 4030); **r)** *quid tibi noceat, qui ipse sibi metuit?* (before *Vbi*,
  4048); **s)** *a Ioua sæuiter tractari.* (before *Iouæ Dei*, 4072).

## G./L./H. marks and asterisks

No G./L./H. marks. Asterisks (taken out): 3837 before *et Israelitas* (49:5); 3916 before *captus* (*aut * ca-/ptus*,
49:24).

## Lost, added and removed rows

- **Removed (8):** 3933 and 3934 (the end of ch. 50's summary), 3941 (*gendttf.*, the end of ch. 51's summary),
  3985–3988 (ch. 51's summary), 4066 (the running head).
- **Added (9):** `860 1 903` k) and `904` l); `861 1 64` *cebitis.* (a lost text line); `861 1 901` o) and `903` the
  catchword *lus*; `862 1 900–902` q), r) and s), and `903` the catchword *sunt*.
- **Moved or rewritten as `%` rows:** 3920–3922 and 3871 (notes), 3919 (catchword), 3969–3970 (notes), 4016
  (signature).

## Wording doubts (1738 against 1750)

None beyond spelling and stops: 49:23 *dimisso* (1750 *demisso*); 50:2 *adserere* (1750's OCR *adferere*, which is an
f/ſ question only); 51:17 *Expergi cere* (1750 *Expergiscere*); 51:20 *irretiti viri,* (1750 *irretiti, viri,*); 52:2
*surge: sede* (1750 *surge; sede*); 49:5 *potentia, dicit* (1750 *potentia: dicit*).

## Omission check (against the KJV)

I read every verse from 49:2 to 52:7 against the KJV. Nothing is lost: each clause of the Hebrew has its Latin on the
page.

## Uncertain (for Claude to check on the page)

1. 4059 *Expergi cere* (the missing long s): keep the gap or write the word whole?
2. 4033 *qui* or *quî* (862 col. 0, line 20).
3. 51:23 `#23` at *quin eum* (4080), placed by sequence and the KJV only (the margin is cut).
4. 861 note o) *cap. 47, 14*: a comma or a full stop between 47 and 14.

## Summary

287 rows written (278 voted rows and 9 added); 8 removed; 222 voted rows changed in text and 56 unchanged; 8 rows
moved to a new place (notes, catchwords, signature).

---

# Reader 17: rows 4110–4355 (Isaiah 52:7 *sunt in montibus* – 57:3 *Et vos*), leaves 863–865

I read every row on the whole page images (`1738-page-0863/0864/0865.jpg`). Each column was cut into bands of about
twelve lines at 1×, and doubtful letters, stops and note calls were zoomed at 2–3×. Here 1750
(`sources/archive/1750/text.txt` lines 111270–111640) is set line for line like 1738. I used it only for the cut
margins and line ends.

## Leaves and what is on them

- **863** (p. 789, recto; running head *Cap. 52. 53. 54.*, not in the vote): col. 0 has rows 4110–4140 (52:7 *sunt
  in montibus* – 52:15 *contemplabuntur.*), a rule, *CAPVT LIII.* (`\c 53`, row 4141) and its summary (*Iouanum
  brachium celebre. … preces pro sontibus.*, not in the vote), then 53:1 *QVis* – 53:3 *homo dolo-* (rows
  4142–4150). Col. 1: rows 4153–4193 and **4145** (*uerit.*, which the vote had put in col. 0 after row 4144; moved
  to its place as col. 1's last text line), a rule, *CAPVT LIIII.* (`\c 54`, row 4194) and the first lines of its
  summary. Footnotes t) u) x) y) z) across the page foot; signature *Ddd 3* and catchword *cum* (a summary word).
- **864** (p. 790, verso; *Cap. 54. 55.*): the end of the summary (*cum Iouæ fœdus cum adflicto cœtu. Cultorum
  Iouæ patrimonium.*, rows 4195–4196: **removed**), then col. 0 54:1 *OVa* – 54:12 *ex ele-* (47 lines), col. 1 54:12
  *gantibus* – 54:17 *inquit Ioua.*, a rule, *CAPVT LV.* (`\c 55`, 4241) and its summary (not in the vote), 55:1
  *HEus* – 55:6 *dum*, and the catchword *adest* (row 4265). Footnotes a) b).
  **The vote lost 864 col. 0's lines 4–17 and 27–35 by joining them to col. 1's lines**: rows 4227–4240 and
  4244–4252 each held a col.-0 line followed by a col.-1 line. I kept each row as its col.-1 half and added the 23
  col.-0 halves as `+ 864 0 900–913` (54:1 *ris: nam plures* – 54:4 *recordabere.*) and `+ 864 0 914–922` (54:7
  *liqui, et prolixa* – 54:9 *non sæuitu-*). This is why 864 had only 72 voted rows.
- **865** (p. 791, recto; *Cap. 55. 56. 57.*): col. 0 rows 4267–4297 (55:6 *adest.* – 55:13 *interiturum.*), *CAPVT
  LVI.* (`\c 56`, 4298) and its summary (not in the vote), 56:1 *SIc* – 56:3 *arbor arida.* (4299–4310). Col. 1 rows
  4312–4347 (56:4 *Etenim* – 56:12 *celeberrimus.*), *CAPVT LVII.* (`\c 57`, 4348) and its summary (not in the
  vote), 57:1 *IVsti* – 57:3 *Et vos* (4349–4354). Footnotes c) d); signature *Ddd 4* and catchword *huc* (row 4355).

**Chapter rows.** `\c 53` (4141), `\c 54` (4194), `\c 55` (4241), `\c 56` (4298), `\c 57` (4348): each matches the
page's *CAPVT LIII.–LVII.*, and every label is right.

## Verse numbers

Margins: 863 and 865 are rectos. Col. 0's numerals stand in the gutter and are **cut off entirely** on both leaves,
except for a fragment of 56:3's numeral beside *Nec vero*. Col. 1's stand at the outer edge and are clear. 864 is a
verso: col. 0's numerals are at the outer left (clear) and col. 1's in the gutter (**cut off**). Each numeral stands
level with its line or up to half a line low. The vote's numbers were mostly wrong (e.g. its `#2 Sane`, `#3 Mul-`,
`#2 Etenim sie dicit`, `#6 * item`).

- **Ch. 52** (on from 862): **8** *Voce* (4113), **9** *Exclamate* (4117), **10** *Exserit* (4120), **11**
  *Discedite* (4124), **12** *Non enim* (4127), **13** *En sapiet* (4131), **14** *Quam fuerint* (4133), **15** *tam
  gentes* (4136). All by sense and the KJV, since the margin is cut. 1750's margin agrees: 12 at *Non*, 13 at *En*,
  14 at *Quam*, and 15 beside *vnus … tam*. As the KJV.
- **Ch. 53** (12 verses, as the KJV): **1** *QVis* (4142), **2** *Quum creuerit* (4144), **3** *Contemtus* (4149):
  by sense (gutter). Then from the margin: **4** *Sane* (4156), **5** *Atque ipse* (4160), **6** *Omnes nos* (4163),
  **7** *Mul-/tatus* (4166), **8** *Ex vinculis* (4171), **9** *sitque ei* (4175), **10** *Libuit* (4179), **11**
  *Per animæ* (4184), **12** *Itaque impertiar* (4188). As the KJV.
- **Ch. 54** (17 verses): from the margin **1** *OVa* (4197), **2** *Di-/lata* (+901), **3** *Nam dextra* (+906),
  **4** *Ne metue* (+909), **5** *Nam maritus* (4200), **6** *Etenim* (4204), **7** *Breui* (4208: the numeral stands
  beside *dicit Deus tuus:Breui*, and *dicit Deus tuus* closes KJV 6), **8** *Momentanea* (+915), **9** *Nam idem*
  (+918), **10** *Ac licet* (4209), **11** *O inops* (4214), **12** *et tua lumina* (4217). For 12, the numeral
  stands beside *teque in sapphiris fundabo: et*. I put the start at *et*, the only break on the line, which matches
  KJV 12 "And I will make thy windows". It could be *teque*; 1750's numeral stands beside the same line. Col. 1, by
  sense and 1750's margin: **13** *eruntque* (4222), **14** *Iustitia* (4224), **15** *Quod si* (4228), **16** *Quum
  ego* (4231), **17** *o-/mne telum* (4234). As the KJV.
- **Ch. 55** (13 verses): 864 col. 1 by sense (gutter cut): **1** *HEus* (4242), **2** *Cur ita* (4247), **3**
  *Præbete* (4252), **4** *quem populorum* (4256; KJV 4 "I have given him for a witness to the people"), **5** *Tu
  igno-/tam* (4258), **6** *Quærite* (4263). 865 col. 0 by sense (gutter cut): **7** *Relinquat* (4267), **8** *Non
  enim* (4272), **9** *Nam quan-/tum* (4275), **10** *Vt enim* (4278), **11** *ita accidet* (4283), **12** *Nam cum
  lætitia* (4288), **13** *Pro spina* (4294). As the KJV. Verse 4 is the weakest placing.
- **Ch. 56** (12 verses): by sense **1** *SIc* (4299), **2** *Felix homo* (4302), **3** *Nec vero* (4307, with a
  fragment of the numeral visible). From the margin: **4** *Etenim* (4312), **5** *iis ego* (4315), **6**
  *Peregri-/nos* (4319), **7** *hos ego* (4325), **8** *ait Dominus* (4331: the numeral beside *mnibus nationibus,
  ait Dominus*), **9** *item præter eos* (4333: the numeral half a line low beside *litarum: \* item … colli-*),
  **10** *Eo-/rum* (4336), **11** *Et canes* (4340), **12** *Adeste* (4344).
  **Against the KJV:** 1738's 9 begins at *item præter eos colligam* (KJV 8b "Yet will I gather others to him") and
  takes in KJV 9 (*bestias omnes agrestes …*). Otherwise as the KJV.
- **Ch. 57** (to verse 3): **1** *IVsti* (4349), **2** *Quum ad-/ueniet* (4352), **3** *Et vos* (4354), all from the
  margin.

## Letters lost in the gutter or to the paper

863 col. 0: the gutter shaves the first letter of rows 4146–4150 (*vt*, *terra*, *vt*, *eum*, *minus*) and of 4140
*contemplabuntur*; I read them by sense and 1750. 864 col. 1: the scan's edge cuts the line ends of rows 4244–4262
(*quod*, *pecu-*, *lac.*, *vt*, *aut*, *Au-*, *opi-*, *ve-*, *ad*, *vestra,*, *æter-*, *benignitate,*, *monitorem,*,
*igno-*, *igna-*, *pro-*, *Au-*, *de-*). Most letters show to the last one. The hyphens and the stops after *lac*,
*benignitate* and *monitorem* show only in part; I took them with 1750. 865 col. 1, rows 4352–4353: *Quum* and *suis*
are faint (*Q..m*, *.uis*), read by sense.

## Misprints and odd forms kept as printed

- Row 4283 ***ita accidet In verbo*** (55:11): a tall capital *I* without a dot (3×), unlike the dotted *i* of *ita*
  beside it. I kept *In*. 1750's OCR has *1n*. Please look.
- Row 4120 ***Hierosolymam, Exserit*** (52:9–10): a comma with a short tail (2.5×), before a capital. 1750 has a
  full stop. I kept the comma. Please look.
- Row 4238 *condemnabis, Hæc* (54:17): a comma (3×), as in 1750.
- 863's calls: the call after *iudicio* (53:8) is printed ***z*** and the one after *atque* is printed ***a*** (3×).
  The notes at the page foot are lettered ***y)*** *scilicet ad supplicium* and ***z)*** *quis eum dicat Deo
  natum…*, so the two calls are misprinted one letter ahead (the notes run on in order after t) u) x)). I took the
  calls out and wrote the notes with their printed letters y) z).
- 863 note u): a raised tick after *u)* (*u)'nam*), left out as a stray mark. Please look.
- 864 note a): the *fa* of *fabrorum* is blotted to a smudge; *-brorum* is clear. I read *fabrorum* by sense (the
  text has *fabrum*). The note's *con-/tra* runs across its two lines and is written *contra*.
- Commas without a following space, kept: 4128 *emigrabitis,aut*, 4172 *est,atque*, +901 *maritæ,natos,promittit*,
  4235 *telum,contra*, 4249 *laboratis,non*, 4250 *me,et*; and 4208 *tuus:Breui* (a colon with no space).
- Tight settings written with their space: 4110 *pedes nuntiantis*, 4156–4157 *ac do-*, *ac tolerauit*, 4200 *tuus
  creator*, 4231 *Quum ego*, 4134 *tam eius*, 4148 *vt in eo*.
- Row 4262: a raised dot after *gustumque* (stray, left out). 865 note d): a tick before *in suis* (left out).
- f and long s, decided by the crossbar: 4191 and 4193 ***sontibus*** (ſ, the nub on the left only, 2.5×); 4135
  *sit … sit*, 4173 *sit*, 4175 *sitque* (ſ); 4237 *sur-/rexerit* (ſ); 4282 *seminandum* (ſ, 2×); +905
  *obfir-/mans* and 4281 *fecundet* (f).
- Italic colons and question marks are written plain (4143 *patefit?*, 4201 *armipotens:*, 4249 *satiemini?*).
- Line-end hyphens printed as a raised dot (4123 *no·*, 4150 *dolo·*, 4172 *elo·*) are written as hyphens.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals, each over three lines: 4142
***QVis*** (53:1), 4197 ***OVa*** (54:1), 4242 ***HEus*** (55:1), 4299 ***SIc*** (56:1), 4349 ***IVsti*** (57:1).

## Footnotes (the word each hangs on; calls taken out of the text rows)

The letters run on from 862's s) through 863's t)–z), then **restart at a) on 864** and run on to d) on 865.

- 863: **t)** *scilicet Babylone.* (before *ea*, 4126; the letter is lost in the gutter and only `)` shows, so *t*
  comes from the sequence and the call); **u)** *nam templi vasa Babylone reportata sunt.* (before *supellectilis*,
  4127); **x)** *adludit ad emigrationem ex Aegypto, et hæc omnia ad Christi regnum refert.* (before *trepide*, 4128;
  *adlu-/dit* joined); **y)** *scilicet ad supplicium.* (its call printed *z*, after *iudicio*, 4171); **z)** *quis
  eum dicat Deo natum, quum sit infra omnes infimos homines.* (its call printed *a*, after *atque*, 4172).
- 864: **a)** *creator sim et fabrorum, qui tela cudunt, et eorum, qui iis vtuntur, facile te contra illa defendam.*
  (before *fabrum*, 4231); **b)** *Christum adloquitur.* (before *Tu*, 4258).
- 865: **c)** *sunt insatiabiles.* (before *saturitatem*, 4341); **d)** *eam ignorabunt impii, nec eius erunt
  participes, dormientes in suis peccatis.* (before *quiescent*, 4353).

## G./L./H. marks and asterisks

No G./L./H. marks. One asterisk (taken out): 4333, before *item præter eos* (56:8b). The vote's `*` before *trepide*
(4128) is note x)'s call.

## Lost, added and removed rows

- **Removed (2):** 4195–4196, the end of ch. 54's summary at the head of 864.
- **Added (28):** 863's notes u) y) z) (`+ 863 1 901, 903, 904`) and its signature and catchword `% Ddd 3 cum`
  (`905`); the 23 lines of 864 col. 0 that the vote had joined to col. 1 (`+ 864 0 900–922`); 865's note d)
  (`+ 865 1 901`).
- **Moved or rewritten:** 4145 *uerit.* moved from col. 0 to the foot of col. 1. 4151 and 4152 (863's note lines)
  rewritten as t) and x). 4266 and 4221 (864's two note lines) rewritten as a) and b), with a) first. 4265 *adest*
  is the catchword (865 opens *adest. Relinquat*) and is written `% adest`. 4311 is note c), and 4355 is
  `% Ddd 4 huc`.

## Wording doubts (1738 against 1750)

None beyond spelling and stops, since 1750 is set line for line like 1738: 52:10 *Hierosolymam,* (1750 *.*); 55:1
*adpetitus* (1750 *appetitus*); 52:15 *indicta* (1750's OCR *indicla*); 55:11 *In verbo* (1750 *1n*).

## Omission check (against the KJV)

I read every verse from 52:7 to 57:3 against the KJV. Each clause has its Latin on the page, and the rows lose
nothing the page has: the 23 lines of 864 col. 0 that the vote had dropped into col. 1 are restored.

## Uncertain (for Claude to check on the page)

1. 4283 *accidet In verbo*: a capital *I* or a blotted *i*?
2. 4120 *Hierosolymam,*: a comma or a full stop (before *Exserit*)?
3. 863's misprinted calls *z* and *a* against the notes *y)* and *z)*.
4. Verse starts placed by sense in cut margins: 52:8–15, 53:1–3, 54:13–17, 55:1–13, 56:1–3. Weakest: 54:12 (*et* or
   *teque*), 55:4 *quem populorum*, 56:9 *item* (or *bestias*).
5. 864 note a) *fabrorum* (the *fa* blotted).

## Summary

272 rows written (244 voted rows and 28 added); 2 removed; 201 voted rows changed in text and 43 unchanged; 8 rows
moved or rewritten as `%` rows (notes, catchwords, signatures).

---

# Reader 18: rows 4356–4642 (Isaiah 57:3 *huc accedite* – 60:17 *iustitia.*), leaves 866–868

I read every row on the whole page images (`1738-page-0866/0867/0868.jpg`), each column cut into bands of about ten
lines at 1×, with doubtful letters, stops, f/ſ and note calls zoomed at 2–6×. The reading sheets were not needed.
1750 (`sources/archive/1750/text.txt` lines 111675–112075) is set line for line like 1738 here; I used it only for
the cut margins and the line ends the scan cuts on 868 col. 1. Wikisource has none of these chapters.

## Leaves and what is on them

- **866** (p. 792, verso; running head *Cap. 57. 58.*, not in the vote): col. 0 rows 4356–4405 (57:3 *huc accedite*
  – 57:16 *non perpetuo*). Col. 1 rows 4407–4421 (57:16 *sæuiam* – 57:21 *piis.*), a rule, *CAPVT LVIII.* (`\c 58`,
  4422) and its italic summary (*Ieiunia impiorum. … Piorum constans felicitas a Ioua.*, not in the vote), then 58:1
  *CLama* – 58:7 *Nimirum vt* (4423–4451). Footnotes e) f) in one line under col. 0 (row 4406); catchword *esuri-*
  (4452; the vote had *esu-*). No signature.
- **867** (p. 793, recto; *Cap. 58. 59.*): col. 0 rows 4453–4489 (58:7 *esurienti* – 58:14 *loquitur.*), a rule,
  *CAPVT LIX.* (`\c 59`, 4490) and its summary (*Iouæ perpetua erga suos benignitas. … Hominum delicta.*, not in the
  vote), 59:1 *NOn* – 59:2 *eius* (4491–4496). Col. 1 rows 4497–4545 (59:2 *vultum* – 59:14 *in vi-*). Footnotes g)
  h) i) k) across the page foot in two lines (k) runs on into the second), not in the vote: added. Signature *Ddd 5*
  and catchword *cis,* (row 4546).
- **868** (p. 794, verso; *Cap. 59. 60.*): col. 0 rows 4547–4574 (59:14 *cis* – 59:21 *æternitatem.*), a rule,
  *CAPVT LX.* (`\c 60`, 4575) and its summary (*Iouæ lux. … Perpetua cæli luminaria.*, not in the vote), 60:1 *AGe* –
  60:5 *tibi gentium* (4576–4590). Col. 1 rows 4593–4642 (60:5 *copiæ venient* – 60:17 *iustitia.*). Footnotes l) m)
  in one line under col. 0 (row 4591). Catchword *Non* (not in the vote: added). Row 4592 (*Cap. 59. 6c*) is the
  running head: **removed**.

**Chapter rows.** `\c 58` (4422), `\c 59` (4490), `\c 60` (4575) each stand where the page's *CAPVT LVIII.–LX.*
stands; all labels right. The vote's leaf and column labels match the pages here (no joined columns).

## Verse numbers

Margins: 866 and 868 are versos (col. 0's numerals at the outer left, clear; col. 1's in the gutter, cut to slivers
on 866 and wholly lost on 868, whose col. 1 the scan also cuts at the right edge). 867 is a recto (col. 0's in the
gutter, cut off entirely; col. 1's at the outer right, clear). The vote's numbers were mostly wrong (e.g. its `#2 In`,
`#4 Tibi`, `#6 neque me`, `#6 vt`, `#7 Quo viso`): every `#N` placed again.

- **Ch. 57** (from 4): from the margin **4** *In quem* (4357), **5** *Qui diuis* (4361), **6** *Tibi* (4364), **7**
  *Sublimi* (4368), **8** *et post* (4371), **9** *At-/que* (4376), **10** *Quum-/que* (4380), **11** *Quem vero*
  (4384), **12** *Ego* (4388), **13** *neque te quiritantem* (4390), **14** *dicentque* (4395, the numeral beside
  *occupabit, dicentque*), **15** *Sic enim* (4398), **16** *Non enim* (4404). Col. 1 (gutter slivers, placed by the
  sliver's line and sense): **17** *Vitio* (4409), **18** *eius vias* (4411, sliver beside *… vía, eius*), **19** *Pax
  pax* (4415, sliver beside *nem. Pax pax … tum*), **20** *At impii* (4417), **21** *Pacem* (4420).
  **Against the KJV:** 1738's 19 begins at *Pax pax*; KJV 19 begins "I create the fruit of the lips" = *hanc creans
  orationem* (4414), which 1738 keeps in 18. Otherwise as the KJV.
- **Ch. 58** (14 verses): 866 col. 1 from gutter slivers: **1** *CLama* (4423), **2** *qui me quotidie* (4427,
  sliver beside *de, qui me quotidie quærunt,*), **3** *Cur nos* (4432), **4** *En ad lites* (4437), **5** *Hoccine
  est ieiunium* (4441), **6** *Hoccine vocandum* (4445, sliver beside *puluere. Hoccine vocandum est*), **7**
  *Nimirum* (4451). 867 col. 0, gutter cut, by sense and 1750's margin (12 *Ac per te*, 13 *Si sabbato*, 14 beside
  *loquendo*): **8** *Tunc erumpet* (4457), **9** *Tunc te vocantem* (4461), **10** *Si te ipsum* (4465), **11** *et
  Ioua* (4468: KJV "And the LORD shall guide thee"; could be *Ioua*, 4469), **12** *Ac per te* (4474), **13** *Si
  sabbato* (4478), **14** *tunc deliciis* (4485).
  **Against the KJV:** 1738's 6 begins at *Hoccine vocandum est ieiunium* (KJV 5b "wilt thou call this a fast"), and
  takes in KJV 6 (*Enimuero hoc est …*, 4447). Otherwise as the KJV.
- **Ch. 59** (21 verses): 867 col. 0 by sense (gutter) and 1750's margin: **1** *NOn* (4491), **2** *Verum* (4494).
  Col. 1 from the margin: **3** *Nam vobis* (4498), **4** *Nullus* (4502), **5** *Viperæ* (4506), **6** *Eo-/rum*
  (4509), **7** *Eorum pedes* (4514), **8** *Viam pa-/cis* (4519), **9** *Itaque* (4523), **10** *Attrectamus* (4527),
  **11** *Fremimus* (4531), **12** *Sunt enim* (4534), **13** *Peccauimus* (4539), **14** *Ergo retro* (4544). 868
  col. 0 from the margin: **15** *adeoque deficit veritas* (4548, numeral beside *est, adeoque …*), **16** *Quo viso*
  (4550), **17** *ac iustitia loricatus* (4554, numeral beside *fultus iustitia, ac …*), **18** *vt ad pœnas* (4557),
  **19** *Ac time-/bunt* (4560), **20** *Veniet* (4565), **21** *Atque hoc* (4567).
  **Against the KJV:** 1738's 16 begins at *Quo viso, Ioua dolet* (KJV 15b "and the LORD saw it"). Otherwise as the
  KJV.
- **Ch. 60** (to 17): col. 0 from the margin: **1** *AGe* (4576), **2** *Nam futurum* (4578), **3** *am-/bulentque*
  (4581), **4** *Cir-/cumiice* (4583), **5** *Quo tum viso* (4587). Col. 1, numerals wholly lost (gutter), by sense,
  the KJV and 1750 (whose margin shows 10 and 11 on the same lines): **6** *Te camelorum* (4593), **7** *Tibi omnes*
  (4598), **8** *Quinam* (4602), **9** *Nam me sperabunt* (4604), **10** *Exstruentque* (4610), **11** *Patebunt*
  (4614), **12** *Nam gens* (4618), **13** *Ad te gloria* (4620), **14** *Itaque* (4624), **15** *Pro eo, quod*
  (4630), **16** *adeo vt* (4633; KJV "Thou shalt also suck"; could be *vt*, 4634), **17** *Pro ære* (4637). As the
  KJV as far as can be told.

No misprinted numeral seen.

## Letters lost in the gutter or to the scan's edge

867 col. 0: the gutter shaves the first letter of 4489 *loquitur.* (*oquitur.*), 4494 *quo*, 4495 *crimina*, 4496
*disiungunt*; read by sense and 1750. 868 col. 1: the scan's right edge cuts the line ends of most rows 4593–4642;
read with 1750 (line for line): *camelorum* (last letter), *ma-*, *Sa-*, *adferen-*, *prædicantes.*, *congrega-*,
*nabaiothenses*, *mei*, *vt*, *in*, *sperabunt*, *primis,*, *vna*, *Israelita-*, *decoraue-*, *mini-*, *misere-*,
*portæ*, *Israeli-*, *iustitia.* and the hyphens and stops at line end. The catchword *Non* shows whole.

## Misprints and odd forms kept as printed

- 4411 ***vía*** (57:17): an acute over the *i* (6×; the dot of *mentis* beside it is round). Kept. Please look.
- 4550 ***beatur, Quo viso*** (59:15–16): a comma with a clear tail (4×) before a capital; 1750 has a full stop.
- 4404 ***mentes.*** (57:15): a round point with a faint hook (3×); 1750 has a comma. Kept as a full stop.
- 4400 ***habens, Excelsus*** (57:15): a comma (3×); 1750 a full stop.
- 4436 *facitis,*: a small mark with a faint tail; taken as a comma (as 1750). 4542 *suadendo,* a comma (3×).
- 4391 *fendentue* (= *defendentve*), 4584 *Cir-/cumiice*, 4603 *columbi in* (1750's OCR *columbain*), 4580
  *populos* (vote *populus*), 4586 *tuæque natæ* (vote *tuaque nata*): all as printed.
- Stops without a following space, kept: 4373 *prostes:conscendens-* (colon), 4411 *te,auersus*, 4486 *Ioua,teque*,
  4570 *dicta,quæ*.
- Tight settings written with their space: 4409 *ciam. Vitio*, 4595 *et ephani*, 4600 *ministrabunt arietes*, 4630
  *Pro eo*.
- Three damaged *i*'s on 868 that look like *l* (the dot run into the stem): 4570 ***dicta*** (*dlcta*), 4598
  ***Tibi*** (*Tibl*), 4621 ***Libani*** (*Libanl*). At 6× the stem of *Tibl* bends where the dot should be; I read
  them as *i*. Please look.
- 4636 *seruatorem, vindicemque*: an ink blot covers the stop; a comma by sense (1750's OCR *seruatorem.*). Please look.
- Stray marks left out: a dot far after 4394 *montem*; a tick before 4520 *est*; a tick through 4504 *confiditur*
  (between *n* and *fi*).
- 867 note k) ends *vt Deut. 32,*: the mark after *32* has a tail (3×), kept as a comma.
- f and long s by the crossbar: 4635 ***sugas*** (ſ, nub left only, 5×), 4407 *sæuiam*, 4366 *sors* (ſ); 4360
  *falsaque*, 4500 *falsum*, 4554 *fultus* (f).
- Italic question marks written plain (4358 *luditis?*, 4388 *timeas?*, 4442 *adprobem?*, 4604 *forulos?*).

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked, including 4565 *Veniet*). Drop capitals:
4423 ***CLama*** (58:1), 4491 ***NOn*** (59:1), 4576 ***AGe*** (60:1; the vote's *I A Ge refuce*).

## Footnotes (the word each hangs on; calls taken out of the text rows)

The letters run on from 865's d): e) f) on 866, g) h) i) k) on 867 (no j), l) m) on 868.

- 866 (one line under col. 0; vote row 4406 split into 4406 and `+ 866 1 901`): **e)** *an sis innocens.* (before
  *tuam*, 4388); **f)** *in cælo.* (before *in alto*, 4440; the call is an italic *f*).
- 867 (added, `+ 867 1 900–903`): **g)** *Hoc non intelligo.* (before *digiti*, 4463; the note's letter lost in the
  gutter, only `)` shows: *g* from the call and the sequence); **h)** *sunt perennes.* (before *non sunt fallaces*,
  4473); **i)** *habueris pro.* (before *vocauerisque*, 4480); **k)** *in terrarum excellentissimam, vt Deut. 32,*
  (before *in terræ fastigia*, 4486; two lines joined).
- 868 (one line under col. 0; vote row 4591 split into 4591 and `+ 868 1 901`): **l)** *vitium.* (before *malum*,
  4549); **m)** *in sinu, in vlnis.* (before *ad latus*, 4586).

## G./L./H. marks and asterisks

No G./L./H. marks. Asterisks (taken out): 4404 before *Non enim* (57:16); 4435 after *ieiunatis,* before *libidini*
(58:3; written *ieiunatis, libidini*); 4439 before *isto pacto* (58:4).

## Lost, added and removed rows

- **Removed (1):** 4592, the running head *Cap. 59. 60.* of 868.
- **Added (7):** 866 note f) (`+ 866 1 901`); 867 notes g) h) i) k) (`+ 867 1 900–903`); 868 note m)
  (`+ 868 1 901`) and catchword `% Non` (`+ 868 1 902`).
- **Moved or rewritten:** 4406 and 4591 (note lines) moved after col. 1 as `% e)` and `% l)` (line 900). 4452 is the
  catchword `% esuri-`; 4546 `% Ddd 5 cis,`. 4453 is the whole word *esurienti* (vote *rienti*).

## Wording doubts (1738 against 1750)

None beyond spelling and stops (1750 is line for line): 57:15 *habens,* / *mentes.* (1750 *habens.* / *mentes,*),
59:15 *beatur,* (1750 *.*), 60:2 *populos* (1750's OCR *populus*), 60:8 *columbi* (1750's OCR *columbain*), 58:5
*adprobem* (1750 *approbem*), 60:2 *adpareat* (1750 *appareat*).

## Omission check (against the KJV)

Every verse from 57:3 to 60:17 read against the KJV: each clause has its Latin on the page, and the rows lose nothing
the page has.

## Uncertain (for Claude to check on the page)

1. 4570 *dicta*, 4598 *Tibi*, 4621 *Libani*: damaged *i* or a printed *l*?
2. 4411 *vía*: an accent or a slanted dot?
3. 4404 *mentes.* (full stop or comma) and 4636 *seruatorem,* (blotted).
4. Verse starts placed by sense in cut margins: 58:8–14 and 59:1–2 (867 col. 0), 60:6–17 (868 col. 1). Weakest: 58:11
   *et Ioua* (or *Ioua*), 60:16 *adeo* (or *vt*); also 57:19 at *Pax pax* and 58:6 at *Hoccine vocandum*, from slivers.
5. 868 col. 1's cut line ends, taken with 1750.

## Summary

293 rows written (286 voted rows and 7 added); 1 removed; 244 voted rows changed in text and 42 unchanged; 4 voted
rows written as `%` rows (two note lines, two catchword/signature rows).

---

# Reader 19: rows 4643–4911 (Isaiah 60:18 *Non iam crudelitas* – 65:11 *At vos, qui reli-*), leaves 869–871

I read every row on the whole page images (`1738-page-0869/0870/0871.jpg`). I cut each column into six bands at 2×
and zoomed doubtful letters, stops, f/ſ, margins and note calls at 3–6×. The reading sheets were not needed.
1750 (`sources/archive/1750/text.txt` lines 112070–112420) is set line for line like 1738 here. I used it only to
check readings: its margin numerals are scattered by the OCR and placed nothing. Wikisource has none of these
chapters.

## Leaves and what is on them

- **869** (p. 795, recto; running head *Cap. 60. 61.*, not in the vote): col. 0 rows 4643–4660 (60:18 *Non iam* –
  60:22 *accelerabo.*), a rule, *CAPVT LXI.* (`\c 61`, 4661) and its italic summary (*Iouanus in Christo spiritus. …
  Iouæ iustitia, gloriaque.*, not in the vote), then 61:1 *SPiritu* – 61:6 *earum glo-* (4662–4687). Col. 1 rows
  4688–4709 (61:6 *ria efferetis* – 61:11 *gentibus.*), a rule, *CAPVT LXII.* (`\c 62`, 4710) and its summary
  (*Hierosolyma recreanda. … Pax et otium futurum.*, not in the vote), 62:1 *SIonis* – 62:7 *nolite vel vobis*
  (4711–4733). Footnote n) on its own line at the page foot: added. Catchword *ipsis,*: added. No signature.
- **870** (p. 796, verso; *Cap. 62. 63.*): col. 0 rows 4734–4756 (62:7 *ipsis* – 62:12 *indeserta.*), a rule, *CAPVT
  LXIII.* (`\c 63`, 4757) and its summary (*Victoriosus ab Idumæa veniens, … Deus pater, ac vindex, et dominus.*, not
  in the vote), 63:1 *QVis* – 63:6 *po-* (4758–4776). Col. 1 rows 4777–4825 (63:6 *pulosque* – 63:18 *tuum con-*).
  Footnotes o) p) across the page foot in two lines (p) runs on into the second): added. Catchword ***clu-*** (row
  4826; the vote's *du-*). No signature.
- **871** (p. 797, recto; *Cap. 64. 65.*): col. 0 rows 4827–4830 (63:18 *culcauere* – 63:19 *nominati.*), a rule,
  *CAPVT LXIIII.* (`\c 64`, 4831) and its summary (*Vnicus Deus, probis fauens. … Fanum incensum.*, not in the vote),
  64:1 *VTinam* – 64:11 *elegantissima quæ-* (4832–4870). **Col. 1 opens with four lines ending ch. 64** (*que
  nostra in vastitatem redacta / sunt. An ad hæc … Io- / ua, conniuens, … adeo / adfligens?*). **The vote had joined
  them onto col. 0's first four rows** (4827–4830, e.g. `i culcanere sacrarium. Sumus quasi que nostra in vastitatem
  redaela`). I split them off as `+ 871 1 900–903` and put them before `\c 65`. Then a rule, *CAPVT LXV.* (`\c 65`,
  4871) and its summary (*Vltro se tradens Deus, … Cælum ac terra noua.*, not in the vote), then 65:1 *PEruestigor* –
  65:11 *At vos, qui reli-* (4872–4910). Footnotes q)–x) across the page foot in two lines: added. Catchword *cto*
  (row 4911; the vote's *ero*). No signature.

**Chapter rows.** `\c 61` (4661), `\c 62` (4710), `\c 63` (4757), `\c 64` (4831) and `\c 65` (4871) each stand where
the page's *CAPVT LXI.–LXV.* stands. All the labels are right. The vote's leaf and column labels match the pages,
apart from the join on 871 described above.

## Verse numbers

Margins: 869 and 871 are rectos. Col. 0's numerals are in the gutter, wholly lost on both. On 871 a dark sliver shows
beside 4865 *tui sumus* and 4867 *rosolyma*, which fits 10 and 11. Col. 1's numerals are at the outer right and
clear. 870 is a verso: col. 0's numerals stand at the outer left, clear; col. 1's are at the right edge, partly cut
but readable. The vote's numbers were mostly wrong or missing (e.g. its `#5 et portas`, `#2 Etenim`, `#2 Quinillud`,
`#3 ecce`, `#4 Ac`, `#2 qui torcular`): I placed every `#N` again.

- **Ch. 60** (18–22; 869 col. 0, gutter lost; placed by sense and the KJV): **18** *Non iam* (4643), **19** *Non
  amplius* (4647), **20** *Non occumbet* (end of 4650), **21** *Tuus autem* (4653), **22** *Mi-/nimus* (4657). As the
  KJV.
- **Ch. 61** (11 verses): col. 0, gutter lost; placed by sense, the KJV and the wide spaces before each start: **1**
  *SPiritu* (4662), **2** *ad edicendum fauorabilem* (4668), **3** *ad conciliandum* (4671), **4** *Exstruentur*
  (4677), **5** *aderuntque alieni* (4681), **6** *Vos vero* (4684). Col. 1, from the margin: **7** *Pro duplici*
  (4688), **8** *Nam ego* (4692), **9** *Atque* (4695), **10** *De-/lectabor* (4699), **11** *Etenim* (4705). As the
  KJV.
- **Ch. 62** (12 verses): 869 col. 1, from the margin (the numerals stand about half a line low): **1** *SIonis*
  (4711), **2** *Videbuntque* (4715), **3** *eius-/que decoris corona* (4718). **No 3 is printed**: at 3× the margin
  there holds only show-through from the other side. I placed it by sense and the KJV ("Thou shalt also be a crown").
  Then **4** *Non iam dicere* (4721), **5** *Vt enim* (4725), **6** *Muris tuis* (4730), **7** *Qui Iouam memoratis*
  (4732). 870 col. 0, from the margin: **8** *Iu-/rat* (4736), **9** *Quin illud* (4742), **10** *Transite* (4746),
  **11** *ecce aduentantem* (4751; the numeral stands beside *ni: ecce aduentantem*, and a wide space follows the
  colon), **12** *Ac vocabuntur* (4754).
  **Against the KJV:** 1738's 7 begins at *Qui Iouam memoratis* (KJV 6b, "ye that make mention of the LORD"). Its 11
  begins at *ecce aduentantem seruatorem* (KJV 11b, "Behold, thy salvation cometh"); KJV 11's opening, *Ecce Ioua
  nuntiat … dicite puellæ Sioni*, stays in 1738's 10.
- **Ch. 63** (19 verses): 870 col. 0, from the margin: **1** *QVis* (4758), **2** *Cur tua* (4762), **3** *Prelum*
  (4764), **4** *Nam mihi* (4770), **5** *Quumque* (4772), **6** *po-/pulosque* (4776). Col. 1, from the right
  margin (partly cut but legible): **7** *Iouæ benefi-/centiam* (4779), **8** *Quos quum* (4785), **9** *proque suo
  amore* (4790), **10** *Sed illi* (4792), **11** *Ergo* (4795), **12** *qui Mosem* (4800), **13** *qui eos* (4804),
  **14** *Quemadmodum* (4806), **15** *Adspice* (4810), **16** *Atqui* (4815), **17** *Cur nos* (4819), **18** *Quum
  paul-/lisper* (4823). 871 col. 0, gutter lost: **19** *Sumus quasi* (4827), placed by sense.
  **Against the KJV:** 1738's 9 begins at *proque suo amore* (KJV 9b, "in his love and in his pity"). KJV 9a ("the
  angel of his presence saved them" = *vt in tot periculis … conseruante*) stays in 1738's 8. Otherwise as the KJV.
- **Ch. 64** (12 verses): 871 col. 0, gutter lost; placed by sense and the KJV: **1** *VTinam* (4832), **2** *et quasi
  incendio* (4834, after a wide space; it could also be *ad declarandum*, 4836, also after a wide space), **3** *Quum
  miracula* (4839), **4** *nec vmquam* (4841), **5** *Ades vltro* (4845), **6** *qui cuncti* (4850), **7** *Nec est*
  (4855), **8** *Atqui tu Ioua* (4859), **9** *Ne sæui* (4862), **10** *Vrbes* (4865), **11** *Nostra domus* (4867).
  Col. 1, from the margin: **12** *An ad hæc* (`+ 871 1 901`). As the KJV as far as can be told.
- **Ch. 65** (to 11): 871 col. 1, from the margin (half a line low): **1** *PEruestigor* (4872), **2** *pan-/do*
  (4875), **3** *populum, qui me coram* (4879), **4** *qui manent* (4882), **5** *qui dicunt* (4885), **6** *Hoc
  equidem* (4889), **7** *Vestra* (4892), **8** *Sic dicit Ioua* (4898), **9** *educamque* (4903), **10**
  *præbebitque* (4907), **11** *At vos* (4910). As the KJV.

I saw no misprinted numeral.

## Letters lost in the gutter or to the scan's edge

None in the text. Only the margins of 869 col. 0 and 871 col. 0 are lost. 870 col. 1's numerals are cut at the right
edge but readable.

## Misprints and odd forms kept as printed

- 4657 ***qnod*** (60:21, for *quod*): a turned *u*, clear. Kept.
- 4704 ***sponsa fuo ornatur*** (61:10, for *suo*): at 4× the first letter has a crossbar on both sides of the stem
  (unlike the ſ of *sponsa* beside it). Read as f, a misprint. Please look.
- Catchword ***clu-*** (870, row 4826) for 871's *culcauere*: clear at 4×. Kept as printed.
- Damaged *i*'s that look like *l* (the dot run into the stem, as reader 18 found on 868): 4653 ***finita***
  (*finlta*, 5×), 4700 *animo* (*anlmo*), 4718 *pronuntiabit* (*pronuntlabit*), 4722 *dicetur* (*dlcetur*). Read as
  *i*. Please look at *finita*.
- 4684 ***vero, Iouæ***: a faint thin mark between the words (6×), with a dot at the top and a hairline tail; taken
  as a lightly printed comma (1750 has none). Please look.
- 4841 ***montes, nec***: faint dots above and below the line before the comma (like a broken colon). Left out as
  specks; the comma is clear.
- 4837 *tuis nomen*: a low dot before *nomen*, left out as a speck.
- Stops without a following space, kept: 4650 *æterna,Deusque*, 4653 *æterna,finita*, 4737 *Ioua,perque*, 4738
  *lacertum,ni*, 4742 *illud,qui*, 4748 *elapidate,extollite*, 4758 *Idumæa,ru-*, 4760 *vestitu,summa*, 4766
  *adfuit:quumque*, 4797 *est,qui*, 4825 *populus,hostes*, 4843 *te,qui*, 4884 *suilla,et*.
- Tight settings written with their space: 4742 *quod elaboraueris*, note p) *adludit ad*.
- As printed: 4782 *israeliticam* (lower case), 4881 *suffien-/tes* and 4895 *suffiuerunt* (vote *sustulerunt*; 1750
  *suffiuerunt*), 4711–4712 *caussa*, 4755 *redemti*, 4759 *Bosra*.
- Line-end hyphens printed small, like points (4688 *pu-*, 4689 *vi-*, 4779 *benefi-*): written as hyphens.
- The vote's *Mosi** (4796) is *Mosis*: there is no asterisk on the page.
- f and long s by the crossbar: 4655 ***sata*** (ſ, nub left only, 4×), 4738 *suæ* (ſ), 4657 *sit*, 4900 *sit* (ſ);
  4699 *faueat*, 4806 *falsuros* (f).
- Italic question marks written plain.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: 4662 ***SPiritu*** (61:1),
4711 ***SIonis*** (62:1), 4758 ***QVis*** (63:1), 4832 ***VTinam*** (64:1), 4872 ***PEruestigor*** (65:1).

## Footnotes (the word each hangs on; calls taken out of the text rows)

The letters run on from 868's m): n) on 869, o) p) on 870, q)–x) on 871 (no v, no w).

- 869 (one line, added `+ 869 1 900`): **n)** *eum sine intermissione orate.* (before *nolite*, 4733; *eum* clear at
  5×).
- 870 (two lines; added `+ 870 1 900–901`, one row per note): **o)** *Christus.* (before *iste*, 4758; the letter
  blotted, *o* by sequence and the call); **p)** *adludit ad nomina, nam Idumæa a rubendo, et Bosra a vindemiando
  nomen habet.* (before *rubet*, 4762; two lines joined).
- 871 (two lines; added `+ 871 1 904–909`): **q)** *scil. viis.* (before *eis*, 4848); **r)** *latericiis aris.*
  (before *lateribus*, 4881); **s)** *alios à se tamquam sacri profanos arcent. Vide Lam. 3.* (before *dicunt*, 4886;
  two lines joined; a small accent over the *a*, written *à*: please look); **t)** *iram.* (before *fumum*, 4888);
  **u)** *non obliuiscar.* (before *ob oculos*, 4890); **x)** *digna factis præmia rependam.* (before *pristinum*,
  4897).

## G./L./H. marks and asterisks

None on these leaves.

## Lost, added and removed rows

- **Removed:** none.
- **Added (14):** 871 col. 1's first four lines (`+ 871 1 900–903`), split from rows 4827–4830 where the vote had
  joined them; notes n) (869), o) p) (870), q) r) s) t) u) x) (871); catchword *ipsis,* (869).
- **Rewritten as `%` rows:** 4826 (catchword *clu-*), 4911 (catchword *cto*). Row 4736's `%` (the vote's) is taken
  out; it is text.

## Wording doubts (1738 against 1750)

None beyond spelling, stops and misprints. 1750 is line for line: 60:21 *qnod* (1750 *quod*), 61:10 *fuo* (1750's OCR
*fuo*, which cannot tell f from ſ), 62:10 *æquate, æquate* (1750 *aequate aequate*), 62:7 *vero, Iouæ* (1750 no
comma), 61:7 *infamia ouabunt* (1750 *infamia, ouabunt*), 63:8 *adparitore* (1750
*apparitore*).

## Omission check (against the KJV)

I read every verse from 60:18 to 65:11 against the KJV. Each clause has its Latin on the page, and the rows lose
nothing the page has. The vote's join on 871 would have lost 64:11–12's ending (*que nostra … adfligens?*) as a
separate column; it is restored.

## Uncertain (for Claude to check on the page)

1. 4704 *fuo* (61:10): f (misprint) or a heavy ſ?
2. 4653 *finita* (and *animo*, *pronuntiabit*, *dicetur*): damaged *i* or a printed *l*?
3. 4684 *vero, Iouæ*: a faint comma or a crack?
4. Note s) *à se*: an accent or a speck?
5. Verse starts placed by sense in lost margins: 60:18–22, 61:1–6 (869 col. 0), 63:19, 64:1–11 (871 col. 0). The
   weakest is 64:2 (*et quasi incendio* or *ad declarandum*). Also 62:3 at *eius-/que*, where no numeral is printed.

## Summary

283 rows written (269 voted rows and 14 added); none removed; 208 voted rows changed in text and 61 unchanged
(including the five `\c` rows); 2 voted rows written as `%` catchword rows.

---

# Reader 20: leaves 872–873 (rows 4912–5080), Isaiah 65:11–66:24

## Leaves

- **872** (verso, page 798, head *ESAIAS. Cap. 65. 66.*): col. 0 rows 4912–4956 (65:11 *…cto Ioua* to 65:22 *Non
  ædificabunt, quod*); col. 1 rows 4957–4971 (65:22–25), the rule, *CAPVT LXVI.* and its italic summary (not in the
  vote; nothing to remove), then 66:1–4 (rows 4973–4995); catchword *eli-* (4996). Eight notes y)–f) across the foot.
- **873** (recto, page 799, head *Cap. 66. ESAIAS.*): col. 0 rows 4998–5038 (66:4 *eligunt* to 66:15 *incandescens*);
  col. 1 rows 5040–5080 (66:15 *flammis* to 66:24 *spectaculum.*); three notes g) h) i) on one line; ornaments (asterisks
  in a triangle); catchword *IERE-*. No Jeremiah title or summary is on the page or in the vote.
- Every voted row sits in its right column and line: the vote's column split on 872 (4956 | 4957) and 873
  (5038 | 5040) is right; no join across columns here.

## Verse numbers

1738's margins: 872 col. 0 left, col. 1 right (cut by the trim, only first digits *2* show for 23–25); 873 col. 0 left
(the gutter cuts the tens: *o*, *1*, *2*, *3*, *4* for 10–14), col. 1 right. All the vote's numbers in this range were
wrong (it ran 5–12 for 65 and 1–8 for 66) and are replaced.

- **65**: 12 *vos ego gladio* (4914; numeral by *peragitis*); 13 *Quare* (4920); 14 *ouantibus* (4924); 15 *vestrumque*
  (4927); 16 *et, qui iurabit* (4932, after a wide space; **1738's 16 starts later than the KJV's**, whose 16 begins at
  *ita vt, qui sibi placebit*, 4931: 1738 keeps that clause in 15); 17 *Nam ego* (4936); 18 *Quin* (4940); 19 *et ita*
  (4944, wide space); 20 *Non erit* (4948); 21 *Quasque* (4953); 22 *Non ædificabunt* (4956); 23 *Non frustra* (4961);
  24 *Ac prius* (4964); 25 *Lupus* (4966). 23–25 numerals cut at the right edge, placed by the visible *2* and sense.
- **66**: 1 *SIc* (4973, drop capital, no numeral); 2 *Quumque* (4978); 3 *Qui bouem* (4983); 4 *Quam ipsi* (4988;
  **differs from the KJV**: 1738's 4 begins with the KJV's 3b "Yea, they have chosen their own ways"); 5 *Audite*
  (4998); 6 *Auditur* (5004); 7 *Antequam* (5006); 8 *Quis huic* (5009); 9 *Scilicet* (5013); 10 *Gaudete* (5016);
  11 *vt eius solatiorum* (5020, wide space); 12 *Nam sic* (5023); 13 *Vt aliquem* (5029); 14 *Quo viso* (5031);
  **15 *Est enim* (5035): the numeral is lost in the gutter (a fragment beside *uientis*), placed by sequence and
  sense**; 16 *Nam igne* (5040); 17 *Qui lustrati* (5043); 18 *Atque* (5047); 19 *eisque* (5051, wide space);
  **20 *vestrosque fratres* (5058)**: the numeral stands beside 5059 (*omnes ex omnibus gentibus, Io-*), which has no
  break; placed at the sense break on the line above (KJV 20 "And they shall bring all your brethren"); 21 *Et ex*
  (5065); 22 *Vt enim* (5067); 23 *Ac singulis* (5071); 24 *egressique* (5075).

## Odd forms and spacing kept as printed

- No space after the comma: 4922 *meis,vos esuriatis,bibentibus*; 4925 *meis,vos*; 4952 *sons,centum … annos,adfici-*;
  4976 *est,quam*; 4995 *doleat,et,quæ*; 5019 *voluptatem,quicumque*; 5032 *membra ,stir-* (space before the comma,
  none after: written *membra,stir-*).
- 5060 *aduehant* (subjunctive; 1750 the same); 5063 *(inquit Ioua,)*; 5021 *sugatis* (the t damaged, looks like *r*;
  1750 *sugatis*).
- Tight settings given their space: 4936 *ex meo*, 4965 *ego exorabor* (the vote lost *ego*), 4931 *in terra*, 5028
  *in genibus*, 4964 *que eorum*.
- f/ſ by the crossbar: 4957 ***serent*** (ſ; the vote's *ferent*; KJV "plant"), 4963 *faueat* (f), 4985 *fertum* (f),
  5021 *sugatis* (ſ), 4959 *sua-* (ſ).

## Paragraph indents and drop capitals

No indented line on either leaf (each column's left edge checked). Drop capital: 4973 ***SIc*** (66:1).

## Footnotes (calls taken out of the text rows)

Letters run on from 871's x): y) z) on 872, then restart a)–f) on the same page, g)–i) on 873.

- 872 (four printed lines; added `+ 872 1 900–907`, one row per note): **y)** *sunt qui putant fortunam.* (before
  *Gadi*, 4913); **z)** *Nescio quis Deus a numero denominatus: quidam Mercurium arbitrantur.* (before *Meni*, 4913);
  **a)** *Adludit ad nomen Meni.* (before *peragitis*, 4914; the call faint, the vote's *i*); **b)** *Hoc est eorum,
  qui illic erunt. Vide animaduer. in Psal. 68.* (after *erit*, before *illinc*, 4948); **c)** *ita diu viuent, vt qui
  centenarius morietur, puer moriatur.* (before *qui centum*, 4950); **d)** *facta sint.* (before *exstiterint*, 4979);
  **e)** *non magis mihi gratus est, quam si hominem occideret, cet.* (before *occidit*, 4983); **f)** *in eos adeo
  grauiter animaduertam, vt etiam infantes ad pœnam desumam.* (before *eorum*, 4990).
- 873 (one line; the vote's row 5039, which it set as col. 0 line 94, moved after col. 1 as `873 1 900` for g), with
  h) and i) split off as `+ 873 1 901–902`): **g)** *mei odio.* (before *propter*, 5000); **h)** *defendat vos, quod sit
  ei gloriæ. Vide cap. 5.* (before *adficiatur*, 5002; the vote's `*`); **i)** *in vlnis.*: **no call found in the
  text** (zoomed 5027–5028 *lactentes ad latus … in genibus*); it must gloss *in genibus* (or *ad latus*), 66:12.

## G./L./H. marks and asterisks

None in the text. The ornament of asterisks after 66:24 is not text.

## Lost, added and removed rows

- **Removed (1):** 4997 `873 0 9 Vdp,`: not text (show-through/margin of the facing page in the gutter strip).
- **Added (11):** notes y)–f) (872, 8 rows); notes h), i) (873); catchword *IERE-* (`+ 873 1 903`).
- **Rewritten as `%` rows:** 4996 (catchword *eli-*), 5039 (note g)).
- No Jeremiah rows in the vote.

## Wording doubts (1738 against 1750)

None beyond spelling, stops and spacing; 1750 (line for line here) agrees on *serent*-line (OCR *ferent*), *ego
exorabor*, *sugatis*, *aduehant*-line, *inopem*, *eligunt*. 1750 lacks some of 1738's commas (65:12 *libamina ;*, *quod
me vocante non*), its own resetting.

## Omission check (against the KJV)

Read 65:11–66:24 against the KJV: every clause has its Latin on the page and in the rows (66:3's four pairs, 66:19's
nations as Castellio's *Cilicia, Africa, Lydia, Hesperia, Græcia*). The vote had lost only *ego* (4965).

## Uncertain (for Claude to check on the page)

1. Note i) *in vlnis*: no call found on 873; which word it hangs on.
2. 4914 *vos ego*: a thin acute-like stroke over the *e* of *ego*; written plain (taken as a speck). Likewise a mark over
   *placebit* and a speck before *in terra* (4931), and specks after *uet,* (4986) and before *sacrificat* (4984).
3. 5021 *sugatis*: the *t* damaged (could be read *r*).
4. Verse starts placed without a clear numeral: 66:15 (gutter), 66:20 (*vestrosque*, numeral a line low), 65:23–25
   (cut numerals).

## Summary

179 rows written (168 voted rows and 11 added); 1 removed (4997); 132 voted rows changed in text, 36 unchanged
(including the `\c 66` row); 2 voted rows written as `%` rows (4996 catchword, 5039 note g)).

---

# Isaiah 1–16: versification (versifier 1)

*Claude, 2026-12-04.* 121 rows in `data/versification/Isa.draft.edits.tsv` (the file created with this block), all
`approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that number,
using the readers' notes (`reader-01.md`–`reader-07.md`, "Against the KJV"). Anchors carry 1738's printed spelling after
`|` where it differs (u/v, i/j, æ), taken from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` runs with no word changed and no anchor
missing. Chapters 1–16 then have the KJV's verse counts (31, 22, 26, 6, 30, 13, 25, 22, 21, 34, 16, 6, 22, 32, 9, 14), and
every moved boundary was read in the copy beside the KJV. The problems the check still reports are all in chapters 17
and later, which belong to other blocks.

Row order matters for the tool: when several splits fall in one verse, the later anchor comes first; a split comes
before a merge at the same `at`; 3:2's split, which follows the chapter row, is written `Isa.3.2+chapter`.

## Per chapter

- **1**: 15 starts at *vobisque manus* (*defessus sum ferendo,* goes to 14, KJV 'I am weary to bear them'); 25 starts
  at *et, conversa in te* (*Heu ut … ulciscar,* goes to 24, KJV 24b).
- **2**: 1738 has 20 verses. Its 8 is split at *sic etiam plena divis*, and its 9 is merged. 13 is split at *in omnes proceras*. 1738's 14 is
  merged and divided into the KJV's 14–16 (*et in omnes arduos*, *in omnes excelsas*, *in omnes cilicas*); its 15 is merged and
  split at *atque ita dejicietur*. 16 is merged and split at *deastrosque*. 17–18 are merged. 1738's 3:1 (*Desinite hominem*) is
  made the KJV's 2:22 by moving the chapter break to *Etenim Dominus* (`chapter` + `merge` of the empty 3:2, as in
  2 Kings and Ezra). Margins of 2:4–17 were lost to the scan (reader 01, by sense and 1750).
- **3**: 2 is split at *milites et bellatores*, 3 at *eisque pueros*. 6, 10, 14 and 17 are merged; 19 is split at
  *glabrabit Dominus* (mid-sentence). 23 is split at *dolentibusque*. 24–25 open chapter 4 (`opens` + merge) as KJV 4:1.
- **3:18–23, the ornaments** (doubt): Castellio's two-verse list does not match the KJV item for item. The KJV's starts
  are placed at the nearest item: 19 *pastillos*, 20 *mitras* (1738's 21), 21 *annulos*, 22 *ricas*, 23 *specula*.
- **4**: 2 is merged and split at *ac, qui in Sione*, 3 merged and split at *quum abluerit Dominus*, and 5 merged.
- **5**: 1738 divides the song differently (reader 02). The edits are 2 split at *quam sepivit* and merged, 3–4 merged, 5 split at
  *quid amplius*, 6, 8 and 10 merged, 15 split at *qui convivia*, 18 at *extolletur* (mid-sentence), 20 at *atque ita
  dicunt*, 23 at *qui sontes*, 26 at *ita ut nullus sit eorum*, and 27 merged. Margins 10–30 were placed by sense and 1750.
- **6**: 2 is split at *et alius ad alium* and 3 merged; 4 is split at *ego ita dixi* and 5 merged. Both breaks fall mid-sentence
  before the clause that introduces the speech. 6 is split at *quem admovit ori* and 7 merged, 11 is split at *adeo
  remotis*, and 13 merged.
- **7**: 3 is split at *et ei sic dicito* and 4 merged; 5 is split at *quod tibi Syri* and merged. 21 is split at *is prae copia*
  (mid-sentence), and 24 is split at *ut montes omnes* (mid-sentence) and merged. Here reader 02 wrote "23 = 24, 24 = 25", but 1738's 24 opens with
  KJV 24b, 'because all the land shall become briers and thorns'.
- **7:9–11** (doubt): *Quod si non creditis, (ut estis increduli,) pete tibi signum, (inquit Jova, Achazum porro
  adloquens,) a Jova Deo tuo, idque rei …* is one sentence, and KJV 7:10 ('the LORD spake again unto Ahaz') is its
  parenthesis. I put 10 at *pete tibi signum*, so the parenthesis stays whole in 10 and 1738's 11 stays 11. The cost is
  that KJV 11's first clause ('Ask thee a sign of the LORD thy God') sits in 10.
- **8**: 2 is split at *accessi ad vatem* and 3 merged. 8 is split at *redundabit in Judaeam* (mid-sentence: *qui, superatis …
  supergressus,* is KJV 7's end; 8's margin was placed by 1750 at *qui*) and merged. 22 is split at *et terram
  despicientes* (between paired participles) and merged.
- **9**: 2 is split at *ita ut versantes* and merged; 8 is split at *quam sciet universus*. 10 is split at *ut a fronte Syri* and 11
  merged; 12 is split at *abscindet*. 14 is split at *propterea ejus neque*, and 15 and 16 are merged (margins 15–20 by sense).
- **10**: 4 is split at *ne vinculis succumbant* (mid-sentence; margin by 1750) and merged. 25 is merged, 26 split at *uteturque*,
  and 27 split at *atque ita illius* and merged. 29 is split at *ede ululatum*: the draft has the vote's 30 at *attenpe*, while reader 05 read
  the margin's 30 on the *ede ululatum* line; this edit gives the KJV's start either way. 30 is merged and split at *migrat
  Mademena*, and 32 merged. Reader 05's doubt about 10:11–12 (1750's margin one line lower) needs no edit, since the
  draft's 11 and 12 already begin where the KJV's do.
- **11**: 12 is split at *Ac facesset*; 13 is split at *quin statim in* (mid-sentence) and merged. 14 is merged, and 16 is split at *quo via sit*
  (mid-sentence) and merged. Margins 12–16 were placed by 1750.
- **12**: 3 is split at *atque ita tum dicetis* and 4 merged (reader 05's doubt about *agite* / *hu-ius* does not matter after this edit).
- **13**: 5 is merged; 13 is split at *efficiens, ut viri* (mid-sentence) and merged. 19 is split at *eritque Babylon*, 20 at *sed et
  cubabunt*, and 21 merged. Margins 1–7 were placed by 1750, and 8–17 come from fragments.
- **14**: 3 is split at *uteris in babylonium* and 4 merged; 9 is split at *qui te omnes sic* and 10 merged. 14 is merged, 16 split
  at *ubi qui te videbunt*, and 17 split at *orbem redegit* (mid-sentence) and merged. 21 is merged. 1738's 22–33 are
  then the KJV's 21–32 (margins 29–33 placed by sense only, reader 06).
- **15**: no edit (1738 = KJV).
- **16**: 10 is split at *sublatumque est gaudium* and merged; 13 is split at *et nunc ita pronuntiat* and 14 merged.

## Doubts

1. 7:10–11, where Castellio's parenthesis carries the KJV's 7:10 (see above).
2. 3:18–23, the ornaments, which are placed item by item without a one-to-one match.
3. The mid-sentence breaks: 3:17, 5:16, 6:3, 6:5, 7:22, 7:25, 8:8, 8:22, 10:4, 11:14, 11:16, 13:12, 14:10, 14:17.
   Each is placed at the word that opens the KJV's clause.
4. Margins lost in the gutter or to the scan, so 1738's own numbers there rest on 1750 or on sense: 1:2–9, 2:4–17,
   5:10–30, 7:14–24, 8:1–12, 9:15–20, 10:2–18, 11:12–16, 12, 13:1–17 and 14:24–33. The edits follow the KJV's sense
   in any case.

---

# Isaiah 17–33: versification (versifier 2)

*Claude, 2026-12-04.* 69 rows appended to `data/versification/Isa.draft.edits.tsv` after versifier 1's 121 (rows
123–191), all `approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that
number (first and last words side by side, then read closely where they disagreed), using the readers' notes
(`reader-07.md`–`reader-11.md`, "Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs
(u/v, i/j, æ), taken from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft) runs with no
word changed and no anchor missing. Chapters 17–33 then have the KJV's verse counts (14, 7, 25, 6, 17, 25, 18, 23, 12,
21, 13, 29, 24, 33, 9, 20, 24); the only problem left is 41 (27/29), in a later block. Every chapter of the copy was
read verse by verse beside the KJV, every moved boundary included.

## Per chapter

- **17**: 4 split at *et accidet perinde* and 5 merged (1738's 4 = KJV 4–5a). 11 split at *posteaquam curaveris*
  (mid-sentence) and merged: *propterea quum … conseveris* is KJV 10b. 15 merged (= KJV 14b).
- **18**: 1 split at *quae dimittis* (KJV 2 'That sendeth ambassadors') and 2 merged.
- **19**: 5 split at *et destitutis fluviis*, 6 split at *virentes secundum* and merged; 8 merged (1738's 7–8 = KJV 8);
  9 split at *laceris illius* (mid-sentence); 11 merged (1738's 10–11 = KJV 11); 24 split at *quam eis conciliabit*
  (mid-sentence; 1738 has no 25). Margins 2–16 rest on gutter fragments and 1750 (reader 07).
- **20**: 2 split at *sic dixit Jova* and 3 merged; 5 split at *atque ita tum dicent* and 6 merged. Margins seen; 1738's
  numerals stand beside the lines and differ from the KJV by a clause.
- **21**: 7 split at *clamat leo* (mid-sentence) and 8 merged; 15 split at *qui arma, qui strictos* (mid-sentence) and
  merged. Margins 9–17 by 1750 and sense.
- **22**: 1738's 22 verses spread over the KJV's 25. 1 split at *turbarum plena* (mid-sentence, the vocatives) and 2
  merged; 4 merged; 8 split at *estque vallium* and merged; 9 split at *videntesque tot*; 10 split at *et
  conceptaculum* and 11 merged; 12 split at *erit voluptas* (mid-sentence) and 13 merged; 17 split at *convolutumque
  tamquam*; 18 split at *eumque tuo et vestitu* and *adsciscam meum* (mid-sentence, after the ablative absolute
  *tum te … everso*); 20 split at *atque in eo suspendent* and 21 merged. 22:12–13 is not in reader 08's list: 1738's
  12 ends *erit voluptas et laetitia:*, the KJV's 13 'And behold joy and gladness'.
- **23**: 5 merged (1738's 4–5 = KJV 4); 12 split at *atque ita pronuntians* (mid-sentence) and 13 merged.
- **24**: equal counts, different boundaries. 2 split at *adeo exhaurietur* (mid-sentence); 4 split at *ideo terram
  conficit* (Castellio's *quia … ideo*, mid-sentence) and 5 merged; 11 split at *superest in urbe* and merged; 16
  merged (1738's 15–16 = KJV 16).
- **25**: 12 split at *arduamque murorum* (mid-sentence) and merged (1738's 12 opens with KJV 11b).
- **26**: 2 merged (the superscription and *Urbem habemus potentem* = KJV 1); 6 split at *ita ut eam pes*
  (mid-sentence); 15 merged; 16 split at *Jova, in adversis*; 20 merged.
- **27**: 2 split at *quam ego Jova tuens* (mid-sentence, the relative clause); 9 split at *et arefactos*
  (mid-sentence) and 10 merged.
- **28**: 9 split at *ita ut ad praecipe* (mid-sentence); 10 split at *qui ab eo moniti* (mid-sentence); 12 split at
  *qui dicitis* (mid-sentence) and 13 merged; 19 merged (1738's 18–19 = KJV 20); 24 split at *suo eum Deo*
  (mid-sentence, the ablative absolute).
- **29**: no edit. 1738 = KJV (margins 8–20 placed by sense, reader 10).
- **30**: 24 split at *bovesque et asini* (mid-sentence) and merged: *Tum pingue opimumque vestrum pecus amplo
  pascetur in pascuo* is KJV 23b. Reader 10's doubts at 30:6 (*In jumenta australia oraculum.* or *Per difficilem*) and
  30:16 (*atque* or *immo*) need no edit; the draft's starts are the KJV's either way.
- **31**: no edit (1738 = KJV; 31:6's numeral printed 5, reader 11).
- **32**: 12 split at *in terra mei populi* (mid-sentence); 13 split at *quippe arce deserta* (mid-sentence) and
  merged; 14 merged.
- **33**: 24 merged (1738's 23–24 = KJV 23; margins 21–25 placed by 1750, reader 11).

## Doubts

1. **17:9–10**: 1738's 10 opens *Quae quidem vastitas ideo continget, quoniam …*. The phrase *Quae quidem vastitas*
   answers KJV 9's last clause, 'and there shall be desolation', but it begins the sentence that holds KJV 10's
   'Because thou hast forgotten'. I kept 1738's boundary (margin seen) and made no edit.
2. **32:11–12**: KJV 12's first words, 'They shall lament for the teats', are Castellio's *lugubresque mammas* at the
   end of 1738's 11. 1738's 12 keeps *In eleganti agro, in fructuosa vinea* ('for the pleasant fields, for the fruitful
   vine'), and I left that boundary unmoved.
3. **Mid-sentence breaks**: 17:11, 19:10, 19:25, 21:8, 21:15, 22:2, 22:13, 22:18, 22:20, 23:12, 24:3, 24:6, 25:12,
   26:6, 27:3, 27:11, 28:10, 28:12, 28:15, 28:26, 30:24, 32:13, 32:14. Each is at the word that opens the KJV's clause.
4. **Margins placed by sense or by 1750** (the readers' numbers, not the edits): 19:2–16, 21:9–17, 22:2–4, 28:1–10,
   29:8–20, 30:1–6, 30:30–33, 32:1–11, 33:21–25. The edits follow the KJV's sense in any case.

---

# Isaiah 34–49: versification (versifier 3)

*Claude, 2026-12-04.* 48 rows appended to `data/versification/Isa.draft.edits.tsv` after versifiers 1–2's 190 (rows
192–239), all `approved` under decision 30's standing rule. Each draft verse was compared with the KJV's verse of that
number (first and last words side by side, then the full text where they disagreed or where the readers' notes,
`reader-11.md`–`reader-16.md`, "Against the KJV", named a difference). Anchors carry 1738's printed spelling after `|`
where it differs (u/v, i/j, æ), from `data/witnesses/read-1738/Isa1-66.tsv`; where the anchor runs over a printed
line break (*neue vos E-/zechias*, *digres-/sus*, *quum fu-/turum*) the joined word is given.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft): 238 edits,
"checks passed (same words, KJV verse counts)". Chapters 34–49 then have the KJV's counts (17, 10, 22, 38, 22, 8, 31,
29, 25, 28, 28, 25, 13, 15, 22, 26). Every moved boundary was read in the copy beside the KJV.

## Per chapter

- **34**: no edit (1738 = KJV; margins 1–17 in the gutter, placed by sense, reader 11).
- **35**: 5 split at *tunc cervi ritu* and 6 merged (KJV 6 'Then shall the lame man leap'); 9 split at *Jovaeque
  clientes* (mid-sentence) and 10 merged (KJV 10 'And the ransomed of the LORD shall return'). Margins seen.
- **36**: equal counts, four boundaries moved. 2 split at *misit Lachi* (mid-sentence; *eisque captis* = KJV 1 'and
  took them') and merged; 4 split at *verba orationis* and 5 merged; 15 split at *Nolite Ezechiae* and 16 merged; 17
  split at *neve vos Ezechias* (mid-sentence) and 18 merged.
- **37**: the most moved. 5 split at *Esajas illis respondit*, 6 merged; 14 split at *apud eum precatur*
  (mid-sentence); 15 split at *praebe Jova aurem* (mid-sentence), 16 merged; 17 split at *deosque flammis*
  (mid-sentence), 18 merged; 21 merged (1738's 20–21 = KJV 21); 34 split at *me eam meo praesidio* (mid-sentence,
  the ablative absolute); 36 split at *digressus illinc* (mid-sentence) and merged (*Mane ubi surrectum est, conspecta
  tanta strage* = KJV 36b); 37 split at *eum, in aede Nesrochi* (mid-sentence) and merged; 38 merged.
- **38**: 6 split at *teque et urbem* (mid-sentence) and merged: *en ego aetati tuae annos addo quindecim* is KJV 5b.
- **39, 40**: no edit.
- **41**: 23 split at *significate futura* (mid-sentence) and merged: *aut ventura eloquimini nobis* is KJV 22b 'or
  declare us things for to come'. 27 split at *adeo et omnes* (KJV 29) and *Nam istorum quidem* (KJV 28): 1738 prints
  no 28 or 29 (reader 13).
- **42**: 12 split at *adficiatur Jova gloria* and merged (*ovent Petrae incolae, ex montium vertice vociferantes* = KJV
  11b); 17 split at *cedent retro* (mid-sentence) and merged (*quas me res illis faciente, nec eos deserente* = KJV 16
  'These things will I do unto them, and not forsake them').
- **43**: no edit (margins 1–23 placed by sense, reader 14; they agree with the KJV).
- **44**: 10 split at *quum futurum sit* (mid-sentence) and 11 merged; 18 split at *Non revocat in mentem* and 19
  merged; 22 split at *qui delicta peccataque* (mid-sentence) and merged (*O Israelita, ne obliviscere mei* = KJV 21b).
- **45**: no edit.
- **46**: 10 split at *qui secutura praesignifico* (mid-sentence) and merged (*Deum, cujus nullus sit similis* = KJV 9
  'there is none like me').
- **47**: no edit (see doubt 3).
- **48**: 21 split at *neque sitiunt* (mid-sentence) and merged (*redemit suos Jova Jacobidas* = KJV 20 'The LORD hath
  redeemed his servant Jacob').
- **49**: 5 split at *dicit, inquam* and 6 merged (KJV 6 'And he said, It is a light thing').

## Doubts

1. **37:37–38**: 1738's 37 *ubi postquam consedit, eum, in aede Nesrochi dei sui adorantem, …* Reader 12 takes it
   all as KJV 38a. I read *ubi postquam consedit* ('where, after he had settled') as KJV 37's last clause 'and dwelt
   at Nineveh', after *Ninivem repetiit*, and began KJV 38 at *eum, in aede Nesrochi* ('as he was worshipping in the
   house of Nisroch'). That splits a *postquam* clause from its main clause; the other choice is a split at *ubi
   postquam* (KJV 37 ending at *repetiit,*).
2. **37:18–19**: *earumque terras deosque flammis incenderunt*: *terras* and *deos* share one verb, so the KJV's 18
   ('and their countries') ends without its verb and 19 opens at *deosque flammis incenderunt*.
3. **47:12–13**: no edit. KJV 13 opens 'Thou art wearied in the multitude of thy counsels', Castellio's *et, prae
   multitudine tuorum consiliorum fatigata, corroborari.* at the end of 1738's 12; but *corroborari* is KJV 12's 'if
   so be thou mayest prevail' and the participle hangs on it, so a split at *prae multitudine* would carry KJV 12's
   verb into 13. 1738's boundary kept (margin lost at 858 col. 1's cut edge; placed by 1750 and sense, reader 15).
4. **41:22–23, 44:10–11, 49:5–6**: boundaries moved against the readers' seen margins, by the rule. 41:23: 1738's 23
   *aut ventura eloquimini nobis* is KJV 22's 'or declare us things for to come' (reader 13 took 1738's start as the
   KJV's). 44:11: reader 14 put the KJV's start at *ut omnes ejus socios*; the clause begins at *quum futurum sit*.
   49:6: *dicit, inquam:* (Castellio's resumptive 'saith he, I say') moved into 6 as KJV 6's 'And he said'.
5. **Mid-sentence breaks**: 35:10, 36:2, 36:18, 37:15, 37:17, 37:19, 37:35, 37:37, 37:38, 38:6, 41:23, 41:29, 42:17,
   44:11, 44:22, 46:10, 48:21. Each is at the word that opens the KJV's clause.
6. **Margins placed by sense or by 1750** (the readers' numbers, not the edits): 34:1–17, 35:1–3, 37:1–6, 38:3–16,
   40:27–31, 41:1–22, 43:1–23, 44:20–28, 47:3–15, 48:2–12. The edits follow the KJV's sense in any case. 48:21's
   numeral (*redemit* or *dicite*, reader 15) does not matter: the KJV's 21 begins at *neque sitiunt* either way.

---

# Isaiah 50–66: versification (versifier 4)

*Claude, 2026-12-04.* 18 rows appended to `data/versification/Isa.draft.edits.tsv` after versifiers 1–3's 238 (rows
240–257), all `approved` under decision 30's standing rule. Each draft verse was
compared with the KJV's verse of that number (first and last words side by side, then the full text where they
disagreed or where the readers' notes, `reader-16.md`–`reader-20.md`, "Against the KJV", named a difference). Anchors
carry 1738's printed spelling after `|` where it differs (u/v, i/j), from `data/witnesses/read-1738/Isa1-66.tsv`.

**Check:** `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (on a fresh copy of the draft): 256 edits,
255 boundaries moved, "checks passed (same words, KJV verse counts)". Every chapter 1–66 of the copy has the KJV's
count; 50–66: 11, 23, 15, 12, 17, 13, 12, 21, 14, 21, 22, 11, 12, 19, 12, 25, 24. Every moved boundary was read in the
copy beside the KJV.

## Per chapter

- **50**: no edit (margins 1–8 in the gutter, placed by sense and 1750, reader 16; they agree with the KJV).
- **51**: 14 split at *ultro citroque* (mid-sentence) and merged: *Ubi vero est tyranni furor,* is KJV 13's 'and
  where is the fury of the oppressor?' (reader 16).
- **52, 53, 54, 55**: no edit. 52:14–15 already divides Castellio's *Quam … tam* as the KJV's 'As … So'.
- **56**: 9 split at *bestias omnes agrestes* (mid-sentence) and merged: *item praeter eos colligam ad eorum
  collectitios* is KJV 8's 'Yet will I gather others to him' (reader 17).
- **57**: 18 split at *hanc creans orationem* (mid-sentence) and 19 merged: KJV 19 opens 'I create the fruit of the
  lips' (reader 18).
- **58**: 6 split at *Enimvero hoc est* and merged: *Hoccine vocandum est jejunium, et favorabilis Jovae dies?* is KJV
  5's 'wilt thou call this a fast' (reader 18).
- **59**: 16 split at *neminemque animadvertens* (mid-sentence) and merged: *Quo viso, Jova dolet, non esse jus* is
  KJV 15's 'and the LORD saw it, and it displeased him' (reader 18).
- **60, 61**: no edit.
- **62**: 10 split at *Ecce Jova nuntiat* and 11 merged (KJV 11 'Behold, the LORD hath proclaimed unto the end of the
  world'; reader 19). 6–7 kept: see doubt 1.
- **63**: 8 split at *ut in tot periculis* (mid-sentence) and 9 merged: KJV 9's 'the angel of his presence saved them'
  is *ejus adparitore angelo eos conservante* (reader 19).
- **64**: no edit (margins 1–11 in the gutter, placed by sense, reader 19; they agree with the KJV).
- **65**: 15 split at *ita ut, qui sibi placebit* (mid-sentence) and 16 merged: KJV 16 'That he who blesseth himself in
  the earth'. No reader named it.
- **66**: 4 split at *tam ego eorum* (mid-sentence) and merged: *Quam ipsi suos mores deligunt, suisque flagitiis
  animo delectantur* is KJV 3's 'Yea, they have chosen their own ways' (reader 20).

## Doubts

1. **62:6–7, no edit.** 1738's 7 opens *Qui Jovam memoratis, nolite vel vobis ipsis, vel ei intermissionem dare*:
   *Qui Jovam memoratis* and *vel vobis ipsis* answer KJV 6's last clause 'ye that make mention of the LORD, keep not
   silence', *vel ei* KJV 7's 'And give him no rest'. Both halves hang on one *nolite … dare*, so any split cuts the
   clause from its verb: 1738's boundary kept (reader 19 noted the difference; margin seen).
2. **57:12–13, no edit.** *neque te quiritantem juvabunt defendentve tui cateruarii* answers both KJV 12's end 'for they
   shall not profit thee' and KJV 13's 'When thou criest, let thy companies deliver thee' in one clause; 1738's
   boundary kept.
3. **63:8–9 and 66:3–4** split a dependent clause from its main clause: *ita praebuit, | ut in tot periculis …* and
   *Quam ipsi … delectantur, | tam ego … deligam*. Each part keeps its own verb, so the rule was applied; the
   alternative is to keep 1738's boundaries (KJV 9a in 63:8, KJV 3b in 66:4).
4. **57:19**: *hanc creans orationem* is a participle phrase on *reddam*'s subject, moved into 19 by the KJV's 'I create
   the fruit of the lips'. **65:16**: *ita ut* begun with *ita*, the KJV's 'That'.
5. **Mid-sentence breaks**: 51:14, 56:9, 57:19, 59:16, 63:9, 65:16, 66:4. Each is at the word that opens the KJV's
   clause.
6. **Margins placed by sense** (the readers' numbers, not the edits): 50:1–8, 51:19–23, 52:1–15, 53:1–3, 54:13–17,
   55:1–13, 56:1–3, 58:8–14, 59:1–2, 60:6–17, 63:19, 64:1–11, 65:23–25, 66:15, 66:20. The edits follow the KJV's
   sense in any case; reader 17's weak calls (54:12 *et*, 55:4 *quem populorum*) and reader 19's (64:2 *et quasi
   incendio*) agree with the KJV's starts.
