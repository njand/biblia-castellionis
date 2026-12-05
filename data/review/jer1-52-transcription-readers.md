# Jeremiah 1–52, phase 1: the readers' and versifiers' notes

*2026-12-05. The notes of the twenty readers (`jer1-52-readers/reader-NN.md`), the four versifiers (`versify-0N.md`) and the maps (`maps.md`), gathered here with Claude's settlements at their head. Summary and decisions: `jer1-52-transcription.md`.*

## Settled by Claude after the reading

### Readers 01–04 (checked 2026-12-04, while readers 05–06 ran)

- **R01, 3:10–13** (876 col. 1, rows 255–265; `1738-page-0876.jpg`, zoom of the column's lower half): the margin
  shows a *9* beside *impu-* (row 249, *Quumque*), then the first digit *1* of four numerals beside *Habet* (255), *I,
  et hæc* (258), *Redi* (260) and *quippe* (262); none beside *Tantum*. Reader 01's 10 *Habet*, 11 *I*, 12 *Redi*, 13
  *quippe* stands (Wikisource's 11 *Redi* … 13 *Tantum* does not follow the page). 1738's 9 holds the KJV's 9–10, its
  10 the KJV's 11; the KJV's 13 begins at *Tantum*, inside 1738's 13: left to versification.
- **R02, row 280 *fedificaueritis*** (3:16; 877 col. 0, zoom 3×): the first letter's crossbar runs both sides of the
  stem, an f, as the *fi* ligature later in the word. Kept as printed (Wikisource has the same; 1750's OCR
  *fcdificaueritis*). Against the sense (KJV *multiplied and increased*): a phase-2 question.
- **R04, row 1030 *quorum*** (10:14; 884 col. 1, zoom 4×): a faint slanting speck over the *o*, paler than the type and
  than the show-through around it; not an accent. *quorum* stands.

### Readers 05–08 (checked 2026-12-05, while reader 09 waited for the quota)

- **R07, row 1922 *manum radam*** (1738 19:7; 894 col. 0, the column's foot): *manum radam,* with a wide space and no
  *t*; a misprint of *tradam* (1750 *tradam*), kept as printed (decision 58).
- **R06, row 1555 *Ioua.:*** (16:5; 890 col. 1, zoom 6×): a round point at the foot of the *a*, then a space and the
  colon: written as printed. A faint slanting stroke above the *a*, paler than the type, as over 10:14 *quorum*: not an
  accent.
- **R08, row 2050 *ita di-*** (22:1; 895 col. 1, zoom 5×): between *ita* and *di-* a thin hairline dropping from the
  baseline, far lighter than the heavy-tailed commas on the same column (*Iudææ,* above): a stray mark, not a comma.
  *ita di-* stands.
- **R11, rows 3102 *conferam*, 3106 *con-/ferendis*** (31:27–28; 906 col. 1, zoom 6–8×): both letters show the nub on
  the left of the stem only, nothing crossing to the right, as the long s of *exstruendis* (line 81); the *fi* of
  *profi-* (line 70) crosses both sides. Read **ſ**: *conseram*, *con-/serendis* (KJV *I will sow*, *to plant*; 1750's
  OCR has f, as it reads every ſ). Corrected in `merge.py`'s FIXES.
- **R13, row 3441 *ac popul s,Hierosolymam*** (34:1; 910 col. 0, zoom 4×): a blank the width of an *i* between *popul*
  and *s* (the *i* did not print; no trace of it), and the comma set tight against *Hierosolymam*: written as the page
  shows, as 1 Kings' *Iou mque*. Kept.
- **R09, row 2510 *redacta.*** (25:38, the chapter's last word; 900 col. 1, zoom 4×): a round point sitting on the
  baseline with a short thin hook; the commas on the same column (*fæuitiam, in*, three lines up) have the dot raised
  and a long heavy tail well below the line. A full stop, as reader 09 read it.
- **R16, row 4284 *maiorum*** (42:17; 919 col. 0 line 23, zoom 6×): under a brown stain the third letter's stem stops
  at x-height, with a separate dot above it at the dot height of the *i*s in the line below; an *l* would rise
  unbroken to the ascender (as the *t* of *perierit* above). An *i*: *maiorum*, a misprint of *malorum* (1750, the
  sense, KJV *the evil*). Kept as printed; a phase-2 question.

### Readers 14–20 (checked 2026-12-05, after the merge)

- **R19, row 5131 *o superbc*** (50:31; 928 col. 0 line 9, zoom 6×): the letter after *superb* is worn, but its eye is
  closed at the top: an *e*, not a *c*. *o superbe* (1750; KJV *O thou most proud*). Corrected in `merge.py`'s FIXES.

## Reader-01


Every row was read on the whole page images (`1738-page-0874/0875/0876.jpg`): first at half size for the layout, then
each column in bands of about eight lines at 1.07–1.45×, and doubtful letters, stops, footnote calls, footnotes and
margin numerals at 2.5–8×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
112799–113230) is line-for-line with 1738 on these leaves; Wikisource (`data/witnesses/wikisource/Jer.tsv`, ch. 1–3
to 3:16, from 1738) was used for wording and for the verse starts the scan cuts off.

### Leaves and what is on them

- **874** (p. 800, verso; running head *Cap. 1. 2.*, not in the vote): ornamental head, the title *IEREMIAS.*,
  *CAPVT I.* and its italic summary (*Ad Ieremiam Ioua. Prophetæ infirmitas, per Deum confirmatio, munus, legatio.
  Baculus amygdalinus. Aestuans olla, Hierosolymæ ruina.*): none text. The title was in the vote as row 44
  (`874 1 3 IEREMIAS*`): **removed**. `\c 1` (row 2) kept where *CAPVT I.* stands. Col. 0: rows 3–42 (1:1 *Verba* –
  1:10 *quid vi-*). Col. 1: rows 45–71 (1:10 *des? inquit* – 1:16 *gratia.*), a rule, *CAPVT II.* (`\c 2`, row 72,
  kept) and its summary (*Missus vates ad Iudæos, in istos Dei beneficia. Iudæorum ingratitudo, pertinacia, furor.
  Vana ex Aegypto præsidia, idololatriæ damnatio, et crudelitatis in insontes.*, not in the vote), then rows 73–84
  (2:1 *TVm* – 2:4 *Au-*). Footnote *k)* in one line across the page foot (vote row 43, labelled 874/0/95): moved
  after col. 1 as `43 874 1 900`. Catchword *dite* at col. 1's foot (its end at the scan's edge), not in the vote:
  added `+ 874 1 901`. No signature. **The scan is cut at the right edge (1680 px): col. 1's margin numerals are all
  lost, and the last letter of some col.-1 lines is shaved** (below).
- **875** (p. 801, recto; running head *Cap. 2.* / *IEREMIAS.*, in the vote as row 85 `Lap. 2.`: **removed**). Col. 0:
  rows 86–132 (2:4 *dite Iouæ* – 2:16 *Iouam De-*). Col. 1: 2:16 *um tuum* – 2:28 *si te tuo*, then the catchword
  *malo* (row 178). Footnotes *a) – f)* in three lines across the page foot (vote rows 133–135, labelled 875/0/94–96),
  then the signature *Eee* (not in the vote: added `+ 875 1 911`). Col. 0's numerals are in the gutter and mostly
  lost (fragments only); col. 1's at the right are clear.
- **876** (p. 802, verso; running head *Cap. 2. 3.*, not in the vote): col. 0: rows 179–212 (2:28 *malo tempore* –
  2:37 *prospere.*), a rule, *CAPVT III.* (`\c 3`, row 213, kept) and its summary (*Mœchatam gentem cum amatoribus
  inuitans Ioua. Defector Israel a Ioua, Iudæa cum simulacris scortata. Peccatores ad sanitatem inuitati.
  Hierosolymæ pax et maiestas.*, not in the vote), then rows 214–218 (3:1 *SIc accipe* – *quum mœchata sit ista*).
  Col. 1: rows 219–265 (3:1 *terra, tuque* – 3:13 *Tantum recognosce tuam culpam,*), then the catchword *quæ* (row
  266). Footnotes *g) – p)* in four lines across the page foot, not in the vote: added `+ 876 1 900–908`, before the
  catchword. No signature. Col. 0's numerals (left, outer edge) clear; col. 1's (right) cut to their first digit.

**The vote's rows 86–90** (labelled 875/0/4–8) each join a col.-0 line and a col.-1 line (the first five lines of
both columns, e.g. row 86 `dite Iouae dictum, iacobea dotnus, um tuum reUnquens, quo tempore`). I kept the row
numbers for **col. 0** (2:4 *dite* – 2:5 *va-*) and added the col.-1 halves as `+ 875 1 900–904` (2:16 *um tuum
relinquens* – 2:17 *bibas a-*), placed in page order before row 136. Row 91 (labelled 875/0/9) is col. 0's sixth line
and the vote's col. 0 runs on correctly from there.

### Verse numbers

Margins: 874 (verso) col. 0's numerals at the left, clear; col. 1's at the right, **lost to the scan**. 875 (recto)
col. 0's at the left in the gutter, **lost except fragments** beside rows 108 (9), 110 (*ɔ* of 10), 114, 118, 124;
col. 1's at the right, clear (17–28). 876 (verso) col. 0's at the left, clear (29–37); col. 1's at the right, cut to
their first digit but every one there (2–9, then *1* beside rows 255, 258, 260, 262). Within a line, every start is
after a stop and a wide space. The vote's numbers were wrong or missing almost throughout; every `#N` placed again.

- **Ch. 1** (1738 numbers 16; the KJV 19): **1** *Verba* (3), **2** *IOVA* (15), **3** *At ego* (20), **4** *Et Ioua*
  (23), **5** *Ne illos* (27), **6** *Tum promissa* (29), **7** *Adspice* (31; the margin's 7 beside *en mea dicta …
  trado.Adspi-*; KJV 10 *See, I have this day set thee*), **8** *Tum mecum* (36), **9** *Et Ioua, recte* (39), **10**
  *Et iterum* (41), then on col. 1 (numerals lost, placed by sense, 1750's margin and Wikisource): **11** *Et Ioua: ab
  aquilone* (47), **12** *Nam ego* (49), **13** *et vndique* (53: 1750's 13 stands beside *pro portis Hierosolymæ, et
  vndi-*, and Wikisource starts 13 there; the wide space is before *et*), **14** *Tu vero* (59), **15** *Ego vero*
  (63), **16** *ita vt* (68).
  **Against the KJV:** 1738's 1 = KJV 1–3 (one superscription, as the brief says); 2 = KJV 4–5; 3–12 = KJV 6–15a; 13
  (*et vndique ad omnes … muros, ab eisque … poenas expetam, qui …*) = KJV 15b–16; 14–16 = KJV 17–19.
- **Ch. 2** (37, as the KJV): **1** *TVm* (73, drop capital; numeral lost), **2** *i, et clama* (74), **3** *Quum
  sint* (80), **4** *Audite* (84, *Au-/dite*) — 2–4 placed by sense and Wikisource (874 col. 1's margin is lost);
  **5** *Sic dicit* (88), **6** *neque* (91), **7** *Perduxi* (98), **8** *Non cogitauere* (103), **9** *Itaque* (108),
  **10** *Transite* (110), **11** *an mutauerit* (114), **12** *Obstupescite* (118), **13** *Nam duo* (120), **14**
  *Seruusne* (124), **15** *eiusque terram* (127), **16** *Memphitici* (129) — 9–16 by the gutter's fragments, sense
  and Wikisource (13, 15, 16 have no fragment at all); **17** *Et nunc* (+901), **18** *Tua te* (136), **19** *Etenim*
  (142), **20** *tamen* (145, *ta-/men*), **21** *Quumque ego* (148), **22** *Quod si* (152), **23** *Potesne* (155),
  **24** *Adspice* (157), **25** *Prohibe* (164), **26** *Vt pudet* (167), **27** *Qui quum* (172), **28** *Vbi vero*
  (176), **29** *Cur mecum* (181), **30** *Nequidquam* (183), **31** *O sæculum* (187), **32** *Obliuiscetur-ne* (192),
  **33** *Quid tuam* (196), **34** *exstatque* (199), **35** *Et te dicis* (202), **36** *Quid tantopere* (206), **37**
  *ac istinc* (209).
  **Against the KJV:** same count, different boundaries: 1738's 14 (*Seruusne … leonibus,*) = KJV 14–15a; 15 (*eiusque
  terram … incolis?*) = KJV 15b; 16 (*Memphitici … per viam deducit.*) = KJV 16–17; 17 (*Et nunc quid*) = KJV 18; 18
  (*Tua te improbitas*) = KJV 19; 19–20 = KJV 20 (*Etenim … promiseris: | tamen passim …*); 21–23 = KJV 21–23a; 24
  (*Adspice tuam in valle viam … cita camelus … onagra …*) = KJV 23b–24; 25–26 = KJV 25–27a (26 ends *qui lignum
  patrem, qui lapidem genitorem adpellant suum*); 27 (*Qui quum mihi tergum obuerterint …*) = KJV 27b; 28–37 = KJV
  28–37.
- **Ch. 3** (to 3:13 here): **1** *SIc* (214, drop capital; the margin's 1 at the left), **2** *Attolle* (221), **3**
  *Quumque interceptæ* (226), **4** *Nonne* (229), **5** *Numquid* (232), **6** *Ioua mihi* (235), **7** *meque* (240),
  **8** *videns* (244: the margin's 8 beside *Iudæa, \* videns, vt ego defectricem*; I put it at *videns*, after the
  comma and the asterisk; Wikisource starts 8 at *vt ego*), **9** *Quumque illa* (250), **10** *Habet* (255), **11**
  *I, et hæc* (258), **12** *Redi* (260), **13** *quippe* (262). The four numerals beside rows 255, 258, 260, 262 show
  only their first digit *1*; 10–13 by the sequence (1750's margin has the same four, then *14* at *Redite*, next
  leaf). **No numeral beside *Tantum recognosce*** (row 265): it stays in 13.
  **Against the KJV:** 1–8 = KJV 1–8; 9 (*Quumque illa … sed fallaciter, inquit Ioua.*) = KJV 9–10; 10 (*Habet vero …
  perfidiosa Iudæa.*) = KJV 11; 11 (*I, et hæc verba … pronuntia.*) = KJV 12a; 12 (*Redi … meum vultum,*) = KJV 12b; 13
  (*quippe qui … iniuriæ. Tantum recognosce …*) = KJV 12c–13. **Wikisource numbers otherwise** (its 10 = *Habet …
  pronuntia*, 11 *Redi*, 12 *quippe*, 13 *Tantum*): the page's numerals stand beside *I, et hæc* and *quippe*, not
  beside *Tantum*. Please look (876 col. 1, right edge).

### Letters lost to the scan or the gutter

- 874 col. 1 (scan cut at the right): line ends shaved, written whole from what shows, 1750 and the sense: *malum*
  (47), *collocabunt* (52), *Iudææ* (66, the second *æ* half there), *defendendi* (70), *Ioua* (73), *sponsamque* (77),
  *tu* (78), *Israelitæ* (80: *Israelita* shows, the *æ* lost; 1750 *Israelitæ*, the plural of *sint*), *consumunt*
  (82), *eisque* (83), *pri-* (81) and *Au-* (84: the hyphen is beyond what shows; supplied), and the catchword *dite*.
- 875 col. 0: nothing of the text lost (only the margin numerals).
- 876 col. 1: only the margin numerals cut.

### Misprints and odd forms kept as printed

- Row 45 ***Cui ego? ollam*** (1:10/KJV 13): a clear question mark after *ego* (3×), where 1:8 has *Cui ego:*; 1750 has
  the same *?* (*Cuicgo?ollam*). Kept.
- Row 161 ***irreuocabilis,*** (2:24): *-ilis* (4×), agreeing with *onagra*; 1750 and Wikisource *irreuocabiles*.
  Kept.
- Row 204 ***Ego vere hoc*** (2:35): *vere* (3×, a clear *e*); 1750 and Wikisource *vero*. Kept (see doubts).
- Row 80 ***terram, Quum sint*** (2:2/3): a comma with a tail (3×) before capital *Quum*; 1750 a full stop. Kept.
- Row 31 ***trado.#7 Adspi-*** (1:6/7): the point set tight against *Adspice*, a space before it (4×); written with
  no space, as printed.
- Row 187 ***exsitiabili*** (2:30), row 111 ***cittias*** (lower-case), rows 87, 124 *israeliticæ*, *Israelita*;
  row 86 *iacobea*; row 235 ***Osiæ*** (3:6, KJV Josiah; 1750 and Wikisource the same); row 231 ***adpella-*** (the
  vote *appella-*; 1750 *appellabis*); row 172 *adpellant*; rows 246, 257 *caussas*, *caussam*; row 259
  *septemtriones*; row 181 *Iudæe* (vocative); rows 218, 252 *mœchata*; row 55 *pœnas*; row 6–11 *Iosiæ*,
  *Iudææ*; row 7 *dææ* (*Iu-/dææ*).
- Row 21 ***Domine***: a light round speck above the *o* (4× and 8×), not an accent (no *Dómine* anywhere else in the
  printed text); read *Domine*.
- f/ſ checked at 5–6×: row 227 ***serus*** (a nub on the left only; the vote *ferus*, 1750 OCR *ferus*; Wikisource
  *serus*, the late rain); row 52 *solium* (the vote and 1750 OCR *folium*: a long s, by the shape at 1.45×; the sense
  is the throne).
- Commas or colons with no space after them, kept: 24 *puerum:nam*, 48 *aperietur,inquit*, 54 *omnes,tum*, 62
  *pertimesce:ne*, 64 *vrbem,ferream*, 68 *tes,et*, 70 *adsum,(inquit Ioua,)tui* (*inquitIoua* tight: space
  written), 79 *deserta,per*, 125 *est,rugienti-*, 159 *vias,adsueta*, 197 *captandum,et*, 216 *gressa,facta*, 224
  *stans,tamquam*.
- Tight settings written with their space: 8 *Fuit autem*, 53 *pro portis*, 70 *inquit Ioua*, 90 *a me*, 102 *est in*
  (+903), 192 *rum ad*.
- Spaces after an opening parenthesis (*( inquit*, *( quamuis*, *( postquam*, *( inquis,)*) and before stops dropped.
- Line-end hyphens worn to a dot or a low point (e.g. 4 *Benia-*, 16 *prius-*, 45 *ebul-*, 49 *na-*) written as
  hyphens.
- Light marks that are no letter or stop (inked spacing, 5×), left out: row 129 before *Memphitici*; row 193 after
  *ornatum*; note *k)* on 876 after *k)*.
- Vote rows rebuilt from the page (garbled, mis-divided or with words lost): e.g. 15 (*'OVA* → *IOVA*), 24, 27, 31,
  45, 52–53, 57, 59–60, 63, 70, 79–80 (*seque-/rere terram*: the vote lost *rere*), 86–90 (split), 111–112, 116, 128–
  129, 144–145 (*te ni-/hil*), 151–153 (*et quan-/tumuis*: the vote lost *tumuis*), 167, 188–189, 199–204, 209,
  214–218, 221–227, 232–235, 253, 255.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 15 ***IOVA*** (I over
four lines, *OVA* in capitals; 1:2 with the margin's 2), row 73 ***TVm*** (T over three lines, then a capital *V*;
2:1), row 214 ***SIc*** (S over three lines, then a capital *I*; 3:1). 1:1 (rows 3–14) is set apart as a
superscription in roman: row 12 *in captiuitatem acti sunt Hie-* indented, row 13 *rosolymitani mense* and row 14
*quinto.* centred.

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **k)** (874; call in col. 0, row 41, before ***maturabo***, 1:9 *exsequi maturabo*): `% k) amygdalus hebraice a
  maturando nomen habet.` Vote row 43, moved after col. 1 (`874 1 900`).
- **a)** (875; call row 111, before ***cittias*** (*cittias insulas*), 2:10): `% a) græcas.` Vote row 133.
- **b)** (875; row 112, before ***mittite*** (*in Cedar mittite*), 2:10): `% b) scilicet nuntios.` Added `+ 875 1 906`.
- **c)** (875; row 116, before ***gloriam*** (*meus populus gloriam suam*), 2:11): `% c) Deum.` Added `+ 907`.
- **d)** (875; col. 1 +904, before ***fluminis*** (*vt fluminis bibas aquam*), 2:17): `% d) Euphratis.` (4×: *-tis*,
  the vote *Euphrates*). Added `+ 908`.
- **e)** (875; row 164, before ***Prohibe*** (*Prohibe tuos discalceari pedes*), 2:25): `% e) Caue ne committas, vt tibi
  in captiuitatem nudis pedibus procul eundum sit.` (two lines, *com-/mittas* joined). The *i* of *tibi* has a
  little hook below (worn type); read *tibi*. Vote rows 133–134, written as row 134.
- **f)** (875; row 167, before ***Vt*** (*Vt pudet furem*), 2:26): `% f) non magis pudet Israelitas quam fures.` Vote
  rows 134–135, written as row 135.
- **g)** (876; row 188, before ***Desertane***, 2:31): `% g) inutilisne fui Israelitis, vt me relinquant?` The
  letter is blotted; *g* by the call (*g De-*) and the sequence.
- **h)** (876; row 199, before ***exstatque***, 2:34): `% h) homicida es et hominum exitii caussa.` (*exitii*: the
  last *i* smudged at the line's end.)
- **i)** (876; row 201, before ***scrobibus***, 2:34): `% i) occultis locis.`
- **k)** (876; row 209, before ***manus*** (*ma-/nus habens in capite*), 2:37): `% k) cum probro, vt stuprata ab
  Amnone Thamar.`
- **l)** (876; row 221, before ***cacumina***, 3:2): `% l) scilicet montium.`
- **m)** (876; row 224, before ***Arabs***, 3:2): `% m) pastores erant vagi.`
- **n)** (876; row 226, before ***interceptæ***, 3:3): `% n) scilicet ob tuum peccatum.`
- **o)** (876; row 233, before ***memor***, 3:5): `% o) scilicet Ioua.`
- **p)** (876; row 261, before ***non coniiciam***, 3:12): `% p) non sæuiam.`

876's notes added as `+ 876 1 900–908`. The letters: *k)* on 874 (continuing the sequence from the leaves before),
*a)–f)* on 875, *g)–p)* on 876 (no *j*).

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 876 col. 0, row 196 ***\*Quid*** (2:33, *Quid tuam rationem*); 876 col.
  1, row 244 ***\* videns*** (3:8, *Iudæa, \* videns, vt ego defectricem*).

### Rows lost, added, removed

- **Removed (2)**: row 44 (`874 1 3 IEREMIAS*`, the book's title) and row 85 (`875 0 1 Lap. 2.`, the running head).
  The chapter summaries were not in the vote.
- **Added (19)**: `+ 874 1 901` catchword *dite*; `+ 875 1 900–904` the five col.-1 lines the vote ran into rows
  86–90; `+ 875 1 906–908` footnotes *b) c) d)*; `+ 875 1 911` signature *Eee*; `+ 876 1 900–908` footnotes *g)–p)*.
- **Moved / relabelled**: 43 → `874 1 900` (note *k)*); 133 → `875 1 905` (*a)*), 134 → `875 1 909` (*e)*), 135 → `875
  1 910` (*f)*), placed after row 177 and before the catchword row 178 (`% malo`); rows 178 and 266 (catchwords *malo*,
  *quæ*) written as `%` rows.
- No other text line lost: each column's lines counted against the page (874 col. 0 40, col. 1 39; 875 col. 0 47,
  col. 1 47; 876 col. 0 39, col. 1 47).

### Wording doubts (1738 against 1750 and Wikisource)

1. **2:35 (row 204)** 1738 *Ego vere hoc ipsum in te animaduertam*; 1750 and Wikisource *Ego vero*. The page has a
   clear *e*. A misprint by the sense (*vero*, as at 1:15 *Ego vero ex te*)? Kept as printed.
2. **2:24 (row 161)** 1738 *auras irreuocabilis* (with *onagra*); 1750 and Wikisource *irreuocabiles*. Kept.
3. **1:10 (row 45)** *Cui ego? ollam* (1750 the same; Wikisource *Cui ego ollam*): the stop only.
4. **2:2 (row 80)** *terram, Quum* (1750 *terram.*): the stop only.

Wikisource's own slips against the page (1738 confirmed): 1:2 *consacraveram* (1738 *consecraueram*), 1:15 *ahenum*
(*aheneum*), 2:15 *vastitatis* (*vastatis*), 2:21 *Quum ego* (*Quumque ego*), 2:28 *quod tibi fecisti* (*quos*), 2:31
*populus meus* (*meus populus*), 3:1 *redi a me* (*redi ad me*, 1750 the same as 1738).

### Omission check (against the BSB/KJV)

Each verse read against the KJV: every clause of 1:1–19, 2:1–37 and 3:1–13a is present in my reading (3:13's end,
*… neque mihi dicto audientes estis*, is on 877). The vote's losses restored: *rere* (2:2, row 80), *tumuis* (2:22,
row 153), the five col.-1 lines of 2:16–17 the vote ran into col. 0's rows 86–90 (*um tuum relinquens … bibas a-*),
and the catchword *dite*.

### Uncertain readings for Claude to check on the page

1. 3:10–13 (876 col. 1, rows 255–265): the four cut numerals (first digit *1* only) beside *Habet*, *I, et hæc*,
   *Redi*, *quippe*; none beside *Tantum*. Mine: 10 *Habet*, 11 *I, et hæc*, 12 *Redi*, 13 *quippe* (Tantum in 13);
   Wikisource 10 *Habet*, 11 *Redi*, 12 *quippe*, 13 *Tantum*.
2. 3:8 (row 244) at *videns* (mine, after the asterisk) or *vt ego* (Wikisource).
3. 1:11–16 and 2:1–4 (874 col. 1): all numerals lost to the scan; 1:13 at *et vndique* from 1750's margin and
   Wikisource. 2:13, 15, 16 (875 col. 0): no fragment in the gutter; by sense and Wikisource.
4. Row 204 *vere* (2:35) and row 161 *irreuocabilis* (2:24): read clearly, but against 1750 and Wikisource.
5. Row 21 *Domine*: a speck above the *o*, taken as not an accent.
6. Row 84 *Au-*: the hyphen is beyond the scan's edge (supplied).

### Summary

282 rows written: 263 of the vote's 265 rows in my range, plus 19 added. 207 rows changed from the vote (text). 2
removed (44 the title, 85 the running head). 19 added (12 footnotes: *b) c) d)* on 875, *g)–p)* on 876; the
catchword *dite*; the signature *Eee*; 5 col.-1 lines split from rows 86–90). Chapters: `\c 1`, `\c 2`, `\c 3` kept
where the page's *CAPVT* stands.

## Reader-02


Every row was read on the whole page images (`1738-page-0877/0878/0879.jpg`), first at 0.45× for the layout, then
each column in bands of eight to nine lines at 1.2–1.3×, and doubtful letters, stops, footnote calls and letters and
the margin numerals at 3–8×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
113195–113640) is line-for-line with 1738 on most of these leaves and was used for wording and for the margin
numerals the scan cuts off. Wikisource (`data/witnesses/wikisource/Jer.tsv`) has 3:13–16 of my range only.

The foot of 876 ends col. 1 with *Tantum recognosce tuam culpam, / quæ* (*quæ* a catchword set at the column's
right): 3:13 begins on 876 at *Tantum*, so row 267 (*quæ a Ioua Deo tuo desciueris,*) continues 3:13.

### Leaves and what is on them

- **877** (p. 803, recto; running head *Cap. 3. 4.* / *IEREMIAS.*, not in the vote): col. 0: rows 267–315 (3:13
  *quæ a Ioua* – 3:24 *… iam a pue-*). Col. 1: rows 318–324 (3:24 *ritia nostra turpitudo* – 3:25 *obtemperauimus.*),
  a rule, *CAPVT IIII.* (`\c 4`, row 325) and its italic summary (*Ad meliorem frugem vates inuitans. Circumcisio
  Iouæ accepta. Ad centones et planctus inuitans Ioua. Pro populo supplex Ieremias. Puellæ Sionis eiulatus.*, not in
  the vote), then rows 326–360 (4:1 *SI redieris* – 4:9 *… et vates*). Signature and catchword *Eee 2* / *con-*
  (row 361). Footnotes *q) r)* (first line) and *s) t) u)* (second line) across the page foot.
- **878** (p. 804, verso; running head *804 / IEREMIAS. / Cap. 4. 5.*): col. 0: rows 362–410 (4:9 *consternabuntur*
  – 4:25 *video neminem adesse, aeriasque*). Col. 1: rows 411–436 (4:25 *volucres* – 4:31 *terfectoribus.*), a rule,
  *CAPVT V.* (`\c 5`, row 437) and its summary (*Iudæorum iniustitia, periuria, peruicacia, calamitates meritæ.
  Vates ventosi. In Iudæos ira diuina, vastationes impendentes, et propter idololatriam. Vates falsiloqui.*, not in
  the vote), then rows 438–453 (5:1 *PErlustrate* – 5:4 *… sententiam igno-*), then the catchword *rant.*
  (right-aligned under the column; row 455). Footnotes *x) y) z)* and *a) b)* in two lines across the page foot, not
  in the vote. No signature. **The scan cuts col. 1's right (gutter) margin**: its numerals show only as fragments
  beside the first six lines, none below.
- **879** (p. 805, recto; running head *Cap. 5.* / *IEREMIAS.*): col. 0: rows 456–502 (5:4 *rant.* – 5:18
  *Quamquam*). Col. 1: rows 506–548 (5:18 *ne tum quidem* – 5:31 *facietis?*). Signature and catchword *Eee 3* /
  *CAPVT* (row 549). Footnotes *c) – f)* in four lines across the page foot (vote rows 503–505, the fourth line *Mich.
  3.* lost). Col. 0's numerals are in the gutter (left), most of them cut to fragments; col. 1's at the right, all
  legible.

**The vote's rows 465, 466, 491, 492** (labelled 879/0/22, 23, 73, 74) each join a col.-0 line and a col.-1 line. I
kept the row numbers for col. 0 (*peccata atque peruersitas. Possum-* / *ne tibi istud ignoscere? …* / *gentem
adducam, domus Israelis,* / *inquit Ioua, quæ gens immanis,*) and added the col.-1 halves as `+ 879 1 905–906`
(*te his verbis: audite hoc, o insani* / *et excordes homines,qui oculos ha-*, placed after row 514) and `+ 879 1
907–908` (*scuntque: tanto magis in improbi-* / *tate progrediuntur, non patroci-*, placed after row 538).

### Verse numbers

Margins: on the rectos (877, 879) col. 0's numerals are at the left (gutter, mostly cut) and col. 1's at the right
(outer edge, legible); on the verso 878 col. 0's at the left (outer edge, legible) and col. 1's at the right (gutter,
cut). The numerals stand **on the line where the verse begins** (e.g. 877 col. 1 *25* beside *ritia nostra turpitudo.
Iacemus in*, 878 col. 0 *10* beside *consternabuntur. At ego*), each start after a stop and a wider space. The
vote's numbers were wrong or missing almost everywhere (e.g. its `#8 ( inquit`, `#9 ritia`, `#2 Nam`, `#9 Vehtrfs`,
`#2 audite` in col. 0, no `#14`–`#24` in ch. 3, `#12 ne9.`); every `#N` was placed again.

- **Ch. 3** (from 3:13; as the KJV): **14** *Redite* (271; fragment *4*), **15** *vobisque* (276; fragment), **16**
  *Ac* (278; fragment), **17** *Illo* (284; fragment), **18** *Per illa* (290; no numeral to be seen, by sense),
  **19** *Equidem* (294; fragment), **20** *Enimuero* (300; fragment), **21** *Vox* (303), **22** *Redite filii*
  (307), **23** *Certe* (310), **24** *Ergo* (313), **25** *Iacemus* (318, legible). 21–24 are lost in the gutter;
  placed by sense (each after a full stop and a wide space) and 1750's margins (14, 21, 23, 24 legible there). 1738's
  verses = the KJV's.
- **Ch. 4** (31 verses): **1** *SI* (326), **2** *ac viuen-* (329, the numeral beside *flagitia, non exsulabis, ac
  viuen-*; after the comma and a wide space), **3** *Nam sic* (332), **4** *Circumci-* (335), **5** *Nun-* (340),
  **6** *Efferte* (345), **7** *Adscendit* (349), **8** *Hanc ob* (354), **9** *Atque* (358), **10** *At ego* (362),
  **11** *Illo* (366), **12** *ventus* (368), **13** *Ventus plenior* (371), **14** *Perlue* (377), **15** *Auditur*
  (381), **16** *Commemorate* (384), **17** *tamquam* (388), **18** *Tui mo-* (390), **19** *Viscera* (393), **20**
  *Calamitas* (398), **21** *Quousque* (401), **22** *Quoniam* (403), **23** *video terram* (406), **24** *video
  commoueri* (408), **25** *vi-/deo culta* (411), **26** *Sic enim* (414), **27** *eamque ob* (416), **28** *Ad
  equitum* (421), **29** *omnia derelinquuntur* (424), **30** *Tu vero* (425), **31** *Etenim* (431).
  - 1–24 legible (col. 1 of 877 and col. 0 of 878). **No numeral stands beside row 410 *video neminem adesse*** (KJV
    25; the left margin there zoomed at 2×: blank). 878 col. 1's numerals are cut by the scan: fragments only beside
    rows 411, 414 and 416, none below. I numbered 25–29 as **1750** prints them on the same lines (1750: *25* beside
    *volucres … vi-*, *26* beside *Sic enim dicit*, *27* beside *eamque ob*, *28* beside *Ad equitum*, *29* beside
    *omnia derelinquuntur … ne-*, *30* *Tu vero*, *31* *Etenim*), which fits 1738's blank margin at row 410 and the
    three fragments. Please look (if 1738 had 25 at *video neminem* the fragments would be 26–28 and 29 at *Ad
    equitum*).
  - **17** (row 388): the numeral is beside *eam vndique,      tamquam custodes*; the line has one wide space, after
    *vndique,*: I put 17 at ***tamquam*** (KJV 17 "As keepers of a field"). By the sense *eam vndique … circumdantes*
    is one phrase and 17 could stand at *eam* (the line's start). Please look.
  - **14** (row 377): the numeral is beside *hei nobis, periimus. Perlue a pra-*; 14 at *Perlue* (after the full stop
    and a wide space; KJV 13 ends "Woe unto us! for we are spoiled").
  - **Against the KJV:** 1–10 = KJV 1–10; 1738's 11 (*Illo tempore dicetur … Hierosolymitanis:*) = KJV 11a; 12
    (*ventus æstuosus … euellendum.*) = KJV 11b; 13 (*Ventus plenior … periimus.*) = KJV 12–13; 14–24 = KJV 14–24; 24
    takes in KJV 25 (*video neminem … extorres esse*) if 1750's numbering is 1738's; 25–27 = KJV 26–28; 28 (*Ad equitum
    … scandunt:*) = KJV 29a; 29 (*omnia derelinquuntur … remanente.*) = KJV 29b; 30–31 = KJV 30–31.
- **Ch. 5** (31 verses, as the KJV): **1** *PErlustrate* (438), **2** *Quod si* (443), **3** *O Ioua* (445), **4**
  *E-/quidem* (450), **5** *Adgrediar* (456), **6** *Hanc ob* (460), **7** *Possum-/ne* (465), **8** *Equi* (469),
  **9** *In istane* (471), **10** *Scandite* (474), **11** *Nam mihi* (478), **12** *Iouam abnegant* (480), **13**
  *Vates* (483), **14** *I-/taque* (485), **15** *En ego* (490), **16** *cuius pharetra* (495), **17** *Ea comedet*
  (497), **18** *Quamquam* (502), **19** *Quod si* (507), **20** *Nuntiate* (513), **21** *audite* (`+ 905`), **22**
  *Nonne* (516), **23** *At homines* (522), **24** *metuamus* (525), **25** *Has res* (529), **26** *Inueniuntur*
  (531), **27** *Vt cauea* (535), **28** *Ac* (537), **29** *In istane* (541), **30** *Stupenda* (544), **31** *vates*
  (545). 2–4 (878 col. 1, cut) by sense and 1750 (*2*, *3*, *4* on the same lines there); 5–17 from fragments in
  879's gutter (8 legible), sense and 1750; 18 (no numeral seen) by sense; 19–31 legible. 1738's verses = the KJV's.

### Letters lost in the gutter or to the scan

877 col. 0 and 879 col. 0 lie against the gutter, but their text is whole (only the numerals are cut). 878 col. 1's
right edge is whole for the text; the full stop after *peierant* (row 444) is at the cut edge, a round point. No
letter supplied.

### Misprints and odd forms kept as printed

- Row 280 ***fedificaueritis*** (3:16 *multiplicati fedificaueritis in terra*): the first letter has the crossbar on
  both sides of the stem (f, zoomed at 7×), then *d*. Wikisource also *fedificaveritis*, 1750 OCR *fcdificaueritis*.
  Not a Latin word as it stands (perhaps for *fetificaueritis*, "breed"; KJV "multiplied and increased"); kept.
- Row 384 ***en significate*** (4:16 *Commemorate gentibus, en significate*): as printed (1750 *en* too).
- Rows 471 and 541 ***In istane vt ego non animaduertam?*** (5:9 and 5:29): *istane* (= *ista-ne*), the last letter
  an *e* with its bar (8× and 6×), in both places; 1750 *istane*. The vote had *istanc* at 541.
- Row 387 ***Iudææ***, row 290 *iudæa*, 291 *israeliticam*, 333 *iudæos*, 337 *iudæi*, 479 *iudæaque*: lower case as
  printed (333 and 337 zoomed at 3×).
- Row 529 ***auertunt***: the *u* very faintly inked (5×) but there.
- Row 468 ***a me satiati***: set tight (*ame*), written with its space.
- Commas with no space after them, kept: 275 *nationibus,perducam*, 330 *vere,iure,iusteque*, 343 *clamate,in*, 351
  *proficiscitur,ex*, 371 *plenior,quam*, 372 *talia,mihi*, 399 *matur,vastata … terra,meis*, 404 *dementes,non*,
  453 *viam,quod*, 506 *vos,(inquit Ioua,)ad* (no space either side of the parenthesis), 522 *ctus,superare*, 546
  *vaticinantur,et*, `+ 906` *homines,qui*.
- *caussam* (355, 508, 541), *pœnas* (373, 473), *pœnitebit* (420), *pœ-/nas* (543–544), *peruersitas*, *adscitos*
  (275; 1750 *ascitos*), *Adscendit*, *adspiciam*: as printed.
- Row 270 *arboribus:*, 525 *cogitant:* and `+ 905` *verbis:* have italic colons; written as colons.
- Row 475 *sic tamen, 'vt ad in-*: a small raised speck before *vt* (4×), not a letter and not a note call (879's
  calls are *c d e f*, all placed); not written.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 326 ***SI*** (4:1; S
over three lines, then a capital *I*; rows 327–328 set beside it) and row 438 ***PErlustrate*** (5:1; P over three
lines, then a capital *E*; rows 439–440 set beside it).

### Footnotes

Each call (a small italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text, before the
catchword.

- **877** (vote rows 316–317, two lines labelled col. 0 lines 103–104, rewritten one row per note and moved after col.
  1): **q)** `coniugi.` (call in row 301 before ***amico***, 3:20 *femina amico suo*): row 316. **r)** `ob istam
  perfidiam calamitas accidit Israelitis, vnde ploratus exstitit,` (call in row 303 before ***Vox***, 3:21): added
  `+ 877 1 901`; *exstitit,* ends with a comma (5×), kept. **s)** `hoc dicite: ecce cet.` (call in row 308 before
  ***ecce***, 3:22): row 317. **t)** `scilicet deorum,` (call in row 311 before ***turba***, 3:23 *turba montana*):
  added `+ 903`; *deorum,* with a comma (5×), kept. **u)** `si te corriges.` (call in row 326 after the drop capital's
  *SI*, before ***redieris***, 4:1): added `+ 904`.
- **878** (none in the vote; added `+ 878 1 900–904`): **x)** `ciuitatem, videlicet Hierosolymam.` (call in row 369
  before ***puellam***, 4:11). **y)** `ad ventilandum.` (call in row 372 at the line's start before ***ad talia***,
  4:12). **z)** `Nabuchodonosor.` (call in row 374 before ***adscendit***, 4:13; the note is broken *Nabuchodo-/nosor.*
  over the two lines, written whole). **a)** `illac Babyloniis erat iter in Iudæam.` (call in row 382 before ***a
  Dane***, 4:15). **b)** `ardua loca.` (call in row 423 before ***nubila***, 4:29).
- **879** (vote rows 503–505, three lines labelled col. 0 lines 97–99, rewritten one row per note; the fourth line
  lost): **c)** `equi mane, collecto per noctem semine, sunt libidinosiores.` (call in row 470 before ***matutini***,
  5:8): row 503. **d)** `quæ ego tibi dicenda mando, damnabunt eos, et per ea punientur.` (call in row 488 before
  ***verba*** *mea*, 5:14): row 504. **e)** `stata messis tempora. Vide Deut. 16.` (call in row 528 before
  ***statos***, 5:24): row 505. **f)** `videlicet munera, mercede docentes. Vide Mich. 3.` (call in row 546 before
  ***mani-/bus***, 5:31): added `+ 879 1 903`.

The letters run *q)–u)* (877, after 876's *g)–p)*), *x) y) z) a) b)* (878; no *w*), *c)–f)* (879).

### G./L./H. marks and asterisks

None on these leaves.

### Rows lost, added, removed

- **Removed (1)**: row 454 (`' rent.`, 878/1/101), a second OCR of 878's catchword *rant.* (kept as row 455).
- **Added (13)**: `+ 877 1 901, 903, 904` notes *r) t) u)*; `+ 878 1 900–904` notes *x) y) z) a) b)*; `+ 879 1 903`
  note *f)*; `+ 879 1 905–908` the four col.-1 lines the vote joined to col. 0's rows 465–466 and 491–492.
- **Moved / relabelled**: 316 → `877 1 900` (*q)*), 317 → `877 1 902` (*s)*), 361 → `877 1 905` (signature and
  catchword *Eee 2 con-*), 455 → `878 1 905` (catchword *rant.*), 503–505 → `879 1 900–902` (*c) d) e)*), 549 → `879
  1 904` (*Eee 3 CAPVT*; the vote had only *E ec 3*). Rows 465–466 and 491–492 cut to their col.-0 halves.
- No other text line lost: each column's lines counted against the page (877 col. 0 49, col. 1 42; 878 col. 0 49,
  col. 1 42; 879 col. 0 47, col. 1 47).
- No summary, running-head or *CAPVT* rows in my range of the vote; `\c 4` (325) and `\c 5` (437) stand where the
  page's *CAPVT IIII.* and *CAPVT V.* stand, kept.

### Wording doubts (1738 against 1750)

1. **3:19 (row 300)** 1738 *nec a sequendo / me auocareris*; 1750 *neca fequendo / auocareris* (no *me*; its line
   break differs). 1738 kept.
2. **3:16 (row 280)** *fedificaueritis* (above): 1750 and Wikisource the same; a probable misprint carried from an
   earlier printing.
3. **4:16 (row 384)** *en significate* where the sense wants *et*; 1750 the same. Kept.

Otherwise 1738 and 1750 agree in wording (OCR noise aside); differences of spelling and stops only (1750 *ascitos*,
*Iudaeos*, *Iudaei* capitalized).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 3:13–25, 4:1–31 and 5:1–31 is in my reading. Castellio's renderings
differ in places (4:19 *quippe quum ego ipse tubæ sonitum … audiam* for "because thou hast heard, O my soul"; 5:13
*nec est eorum quisquam, qui, quid sit eis futurum, ante denuntiet* for "the word is not in them: thus shall it be
done unto them"; 5:17 *comedet tuos filios et filias*), but nothing is missing. The vote's losses restored: the four
col.-1 lines of 5:20–21 and 5:28 run into col. 0's rows, *CAPVT* in 879's catchword, and the
note line *Mich. 3.*

### Uncertain readings for Claude to check on the page

1. **4:25–29 numbering** (878 col. 1, rows 410–424): no numeral at row 410 *video neminem*; 25–29 placed as 1750
   prints them (25 *vi-/deo culta*, 26 *Sic*, 27 *eamque*, 28 *Ad equitum*, 29 *omnia derelinquuntur*); 1738's
   numerals there are cut by the scan.
2. **4:17** (row 388) at *tamquam* (the wide space) or *eam vndique* (the line's start).
3. Row 280 ***fedificaueritis***: f or long s at the start (7×: crossbar both sides, read f).
4. Rows 471, 541 ***istane*** (e, not c).
5. Ch. 3:14–24 and 5:5–17 placed from gutter fragments, the sense and 1750.

### Summary

295 rows written: 282 of the vote's 283 rows in my range, plus 13 added. 243 rows changed from the vote (text), 8 of
them also relabelled (notes, catchwords). 1 removed (454, a duplicate of the catchword *rant.*). 13 added (9
footnotes: *r) t) u)* on 877, *x) y) z) a) b)* on 878, *f)* on 879; 4 col.-1 lines split from rows 465–466 and
491–492). Chapters: `\c 4`, `\c 5` kept where the page's *CAPVT* stands; *CAPVT VI.* is on 880 (the catchword
*CAPVT* on 879).

## Reader-03


Every row was read on the whole page images (`1738-page-0880/0881/0882.jpg`): first at half size for the layout, then
each column in bands of seven to eight lines at 1.35–1.6×, and doubtful letters, stops, footnote letters, footnotes and
the margins at 2.2–6×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines 113654–114040)
is close to 1738 in wording but not line-for-line; I used it only as a check on wording and on the verse numbers the
scan cuts off. Wikisource has none of these chapters. The foot of 879 (reader 02) ends 5:31 *… quid denique
facietis?* with the catchword *CAPVT*: chapter 6 begins clean at the head of 880.

### Leaves and what is on them

- **880** (p. 806, verso; running head *IEREMIAS. Cap. 6.*, in the vote as rows 595 `IERE'MfAS,` and 596 `Cap. 6*.`:
  **both removed**). Col. 0: *CAPVT VI.* (`\c 6`, row 550, kept) and its italic summary (*A septemtrionibus ærumna in
  Iudæos. Hierosolyma exscindenda. Iouana bilis vatem exagitans. Iudæorum discrimina, calamitates, captiuitas. Vana
  impiorum sacrificia.*), whose last word was in the vote as row 551 (`#1 Jhcri/fcfa.`, = *sacrificia.*): **removed**.
  Then rows 552–593 (6:1 *ELuctamini* – 6:12 *quum ego*). Col. 1: rows 597–644 (6:12 *manum incolis* – 6:25 *gladii
  terror*), catchword ***cir-*** (vote row 645 `en-`: written `% cir-`, relabelled `880 1 903`). Footnotes *g) h) i)*
  in three lines across the page foot (vote rows 646, 647 and 594: rewritten one note per row and moved after col. 1,
  below). No signature. **The scan is cut at the right edge (1680 px): col. 1's margin numerals are lost** (fragments
  of the first digit only beside rows 598, 600, 603).
- **881** (p. 807, recto; running head *Cap. 6. 7. IEREMIAS. 807*, in the vote as row 648 `v-a^.`: **removed**). Col. 0:
  rows 649–665 (6:25 *circumsidet.* – 6:30 *Ioua.*), a rule, *CAPVT VII.* (`\c 7`, row 666, kept) and its summary (*Ad
  probitatem reuocans vates. Templi fiducia nulla sceleratis. Idololatria Iudæorum. Pro iis non orandum ad Iouam.
  Sacrificia malorum irrita. Ad surdos et rebelles missus vates.*, not in the vote), then rows 667–692 (7:1 *Sermo* –
  7:9 *peiera-*). Col. 1: rows 694–743 (7:9 *re, suffire* – 7:22 *de re*), then signature and catchword *Eee 4 … solidi*
  (row 744, written `% Eee 4 solidi`). Footnotes *k) l) m)* in one line across the page foot (vote row 693, labelled
  881/0/106): split into three rows (below). Col. 0's numerals are in the gutter: fragments for 6:26–29, the rest lost;
  col. 1's at the right, clear (10–22).
- **882** (p. 808, verso; running head *IEREMIAS. Cap. 7. 8.*, not in the vote). Col. 0: rows 745–793 (7:22 *solidi
  sacrificii* – 7:34 *cta terra.*). Col. 1: *CAPVT VIII.* (`\c 8`, row 794, kept) and its summary (*Miserandæ Iudæorum
  idololatrarum calamitates. Bestiis Iudæi peiores, pertinaciores. In iuris peritos minæ, serpentes a Ioua immissi ad
  conficiendos impios. Medicus nullus adfligente Ioua.*, not in the vote), then rows 795–838 (8:1 *EO tempore* – 8:11
  *dictitantes, quum*). Footnote *n)* under col. 0 only (not in the vote: added `+ 882 1 900`); catchword ***non*** at
  col. 1's foot (not in the vote: added `+ 882 1 901`). No signature. Col. 0's numerals (left, outer edge) clear;
  **col. 1's (right) wholly lost to the scan's edge** (no fragment at all).

No lines of the two columns were run together in the vote on these leaves, and its leaf/column labels match the pages.
Each column's lines checked against the page band by band (overlapping bands): 880 col. 0 42, col. 1 48; 881 col. 0
17 + 26, col. 1 50; 882 col. 0 49, col. 1 44.

### Verse numbers

The vote's numbers were wrong or missing almost throughout (e.g. none for 6:13–30, 7:5–9, 7:12–13, 8:2–11; 7:9/10 on
882 at the wrong lines); every `#N` placed again.

- **Ch. 6** (30, as the KJV): **1** *ELuctamini* (552, drop capital; numeral 1 at the left), **2** *Speciosæ* (557),
  **3** *ad quam* (558: the margin's 3 stands beside row 559 *quam venient cum suis pastores*, half a line low; the
  sense break is before *ad* on the row above, after the footnote call *g*), **4** *Indicite* (562), **5** *Agite*
  (565), **6** *Sic enim* (567), **7** *Vt puteus* (571), **8** *Emendare* (574, *E-/mendare*), **9** *Sic dicit* (578),
  **10** *Ecquos* (581), **11** *Ergo Iouæ* (586), **12** *Nam viri* (590), then col. 1 (numerals cut; first-digit
  fragments beside 598, 600, 603; placed by sense and 1750's margin): **13** *Nam parui* (598), **14** *leuiterque*
  (600), **15** *Pudore* (603), **16** *Sic dicit Ioua: state* (609), **17** *Ergo statuam* (614), **18** *Igitur* (616),
  **19** *audi terra* (618), **20** *Quorsum* (623), **21** *Itaque* (628), **22** *Sic dicit Ioua: venturus* (632), **23**
  *qui arcus* (635), **24** *Eorum* (640), **25** *Ne exite* (643); 881 col. 0 (gutter fragments: the right half of 6 beside
  649, 7 beside 654, of 8 beside 657, of 9 beside 660): **26** *O puella* (649), **27** *Castellum* (654), **28** *omnes
  degeneres* (657), **29** *Inardescit* (660), **30** *Argentum* (663: **no numeral or fragment visible** beside *tur.
  Argentum*; placed by sense and the KJV).
  **Against the KJV:** same count; one boundary differs: 1738's 12 begins at *Nam viri iuxta ac feminæ* (KJV 11b, *for
  even the husband with the wife shall be taken*), so 1738 11 = KJV 11a, 12 = KJV 11b–12. All else as the KJV.
- **Ch. 7** (34, as the KJV): 881 col. 0's numerals all lost in the gutter (the text runs into it); placed by sense and
  1750's margin: **1** *Sermo* (667), **2** *STato* (669, drop capital), **3** *Sic dicit* (673), **4** *Nolite* (677),
  **5** *Etenim* (680), **6** *peregrinos* (683; 1750's 6 beside its line *…egrinos*), **7** *collocabo* (687), **8** *En
  vos* (690), **9** *furari* (691, *fu-/rari*). Col. 1 (clear at the right): **10** *et postea* (695), **11** *Pro
  spelunca* (699), **12** *Adite* (703), **13** *Quamobrem* (708), **14** *faciam* (712), **15** *vosque* (716), **16**
  *Tu vero* (719), **17** *Nonne* (723), **18** *Nati* (725), **19** *Quasi* (730), **20** *Itaque* (733), **21** *Sic dicit
  ar-* (737), **22** *Nec enim* (741). 882 col. 0 (clear at the left): **23** *Quin* (745; the numeral beside row 746,
  half a line low), **24** *Sed* (751), **25** *Ex quo* (755), **26** *non obtemperauere* (759: the numeral beside *ter
  missiculauerim, non obtem-*, a line opening mid-word; the sense break, a comma and a wide space, is inside it, before
  *non*), **27** *Eloqueris* (762), **28** *Hæc gens* (766), **29** *Tonde* (770), **30** *quoniam offenderunt* (773),
  **31** *exstruxeruntque* (777), **32** *Itaque tempus* (781), **33** *et erunt* (785: the numeral between rows 785 and
  786; *et* ends row 785), **34** *atque ex oppidis* (788: the same, *atque* ends row 788).
  **Against the KJV:** same count; one boundary differs: 1738's 27 runs on to *et sic adloqueris* (KJV 28a *Therefore
  you must say to them*), and its 28 begins at *Hæc gens* (KJV 28b). All else as the KJV.
- **Ch. 8** (to 8:11 here): **all of 882 col. 1's numerals are lost** (no fragment); every start placed by sense (each
  after a stop and a wide space, at the KJV's boundary): **1** *EO tempore* (795, drop capital), **2** *exponentur-*
  (799), **3** *et præponetur* (805), **4** *Dices* (810), **5** *Qui fit* (813), **6** *Attendo* (816), **7** *Etiam*
  (821), **8** *Potestis* (825), **9** *pudebit* (829), **10** *Itaque* (831), **11** *leuiterque* (836). 1750's OCR also
  lost its numbers for 8:1–12 (its 13 stands at *Perdam eos*, as the KJV's 13). Please check on another copy if
  wanted: nothing on 1738's page shows them.

### Letters lost to the scan or the gutter

Only margin numerals (above). No text letters lost: 880 col. 1's line ends are inside the scan; 881 col. 0's first
letters stand clear of the gutter.

### Misprints and odd forms kept as printed

- Row 808 ***vbicumqe*** (8:3): printed without the *u* (4×); 1750 *vbicumque*. Kept.
- Row 826 ***Pote-/stis ne dicere*** (8:8): a clear space between *stis* and *ne* (1750 *Potestisne*). Kept as printed.
- Row 564 *Hei*; row 652 ***garis*** (6:26; the vote *geris*; 1750 *garis*); row 654 ***uadet*** (*in-/uadet*, u as
  printed); row 821 ***aeria*** (8:7, *a* and *e* separate, 4×; not *æria*); rows 724, 789, 797 *Iudææ*; row 814
  *hierosolymitanus* (lower-case); rows 704, 715 *Silunte*, *Silunti*; row 733 *Dominus Ioua*; row 776 *caussa*; row
  591 *æuo*; row 660 *consumtum*.
- f/ſ checked: row 555 *signum*, 568 *secate*, 694 *suffire*, 734 ***fluet*** (crossbar both sides; the vote *ftuet*),
  761 *obfirmata*, 561 *figent*, 590 *feminæ*.
- Commas or colons with no space after them, kept: 566 *noctu,et*, 695 *deos,vobis*, 714 *co,(quem*, 718
  *fratres,scilicet*, 721 *vtere,neue*, 745 *sacrificii,aut*, 775 *æde,a*, 801 *copiis,quas*, 810 *eis:sic*, 830
  *capientur,qui*.
- Tight settings written with their space: 566 *eius euer-*, 681 *si ius ho-*, 688 *hoc loco*, 724 *tum in*, 813 *vt
  non*.
- Spaces before stops dropped throughout.
- Row 719 *progeniem.*: a thin diagonal stroke after the point (worn spacing material or a hair, 5×), left out.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 552 ***ELuctamini***
(E over three lines, then a capital *L*; 6:1), row 669 ***STato*** (S over three lines, then a capital *T*; 7:2), row
795 ***EO*** (E over three lines, *O* a capital; 8:1). 7:1 (rows 667–668) is set apart as a heading line before the
drop capital, like 1:1: row 667 *Sermo ad Ieremiam habitus a Ioua* full width, row 668 ***hunc in modum:*** centred.

### Footnotes

Each call (a small italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **g)** (880; call row 558, before ***ad*** (*Sionem, g ad quam venient cum suis pastores*), 6:3): `% g) vt pastores
  lætum pascuum vndique depascunt, sic hostes Sionem.` Vote row 646 (its first line, which also held the start of
  *h)*), relabelled `880 1 900`.
- **h)** (880; call row 564, before ***Hei*** (*Hei nobis, quod, inclinante die*), 6:4): `% h) tam auide inuadent
  vrbem hostes, vt malint noctu pergere, quam crastinum exspectare.` (*exspe-/ctare* joined.) Vote row 647, relabelled
  `880 1 901`.
- **i)** (880; call row 580, before ***refer*** (*refer manum tuam*), 6:9): `% i) crebros capiendo, vt solent leguli.`
  (a point with a hairline, 4×). Vote row 594 (labelled 880/0/103), relabelled `880 1 902`.
- **k)** (881; call row 728, before ***cæli*** (*cæli reginæ placentas*), 7:18): `% k) Iunonem puto.` Vote row 693,
  relabelled `881 1 900`.
- **l)** (881; call row 739, before ***hostias*** (*hostias vestras solidas legite*), 7:21): `% l) habete vobis istas
  victimas.` Split from row 693: added `+ 881 1 901`.
- **m)** (881; call row 741, before ***Nec*** (*Nec enim dixi aut præcepi*), 7:22): `% m) lege 4 Esdr. 3.` Split from
  row 693: added `+ 881 1 902`. The stop after *3* is blurred (a point or a comma; 5×): written as a point.
- **n)** (882; call row 775, before ***flagitia*** (*posuere sua flagitia in æde*), 7:30): `% n) nefarios deos`, set
  under col. 0 only, **with no stop after *deos*** (3×): kept so. Not in the vote: added `+ 882 1 900`.

The letters run on from reader 02's 879 (*c)–f)*): *g)–i)* on 880, *k)–m)* on 881 (no *j*), *n)* on 882.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* marks and no asterisks on these leaves (the vote's `*` in rows 580 and 669 were the call *i* and a
garbled *ædis*).

### Rows lost, added, removed

- **Removed (4)**: row 551 (`#1 Jhcri/fcfa.`, the last word *sacrificia.* of ch. 6's summary), rows 595–596 (880's
  running head), row 648 (881's running head).
- **Added (4)**: `+ 881 1 901–902` notes *l) m)* (split from row 693); `+ 882 1 900` note *n)*; `+ 882 1 901` catchword
  *non*.
- **Relabelled / moved (5)**: 646 → `880 1 900` (*g)*), 647 → `880 1 901` (*h)*), 594 → `880 1 902` (*i)*), 645 → `880 1
  903` (catchword, now after the notes); 693 → `881 1 900` (*k)*), placed after row 743 and before row 744 (`% Eee 4
  solidi`).
- No text line lost by the vote; words it lost and restored from the page include: 6:3 (558) the line rebuilt, 7:2 (671)
  *dictum*, 7:3 (674) *dicit*, 7:5 (683) *peregrinos*, 7:17 (724) ***tum*** (*Iudææ, tum in vicis*), 7:18 (728) *cæli
  reginæ*, 7:22 (743) *de re*, 7:23 (747) *et ego vobis Deus* (the vote *perate perare, mihi*), 7:32 (781) ***Itaque
  tempus***, 8:6 (820–821) ***equus ruens*** (the vote *vt / mens*), 7:29 (771) *et ede* (the vote *crede*).

### Wording doubts (1738 against 1750)

None in more than spelling or stops. The places where they differ:
1. **8:3 (row 808)** 1738 *vbicumqe*, 1750 *vbicumque*: a misprint, kept.
2. **8:8 (row 826)** 1738 *Pote-/stis ne*, 1750 *Potestisne*: word division only.
3. **6:18 (row 616)** 1738 *inquiunt. Igitur* (a round point with a hairline, 6×, before a capital), 1750 *inquiunt,
   Igitur*: the stop only.
4. **6:24 (row 640)** *Sion. Eorum*: a point with a hairline (as 3); 1750 *Sion. Eorum* too.
5. **7:28 (row 769)** *veritas.*: a round point with a short hook (5×), lighter than the comma after *loci,* in row 785;
   1750 *veritas.* Read as a full stop.

### Omission check (against the BSB/KJV)

Each verse read against the KJV and BSB: every clause of 6:1–30, 7:1–34 and 8:1–11a is present in my reading (8:11's
end, *… non sit pax*, is on 883 after the catchword *non*). The page itself lacks nothing the Hebrew has here.

### Uncertain readings for Claude to check on the page

1. **8:1–11** (882 col. 1, rows 795–838): the margin is wholly cut off; every verse start placed by sense at the KJV's
   boundaries (1750's OCR has no numbers there either).
2. **6:13–25** (880 col. 1): numerals cut (first-digit fragments only at 13–15); **6:30** (row 663) no numeral visible
   in 881's gutter; **7:1–9** (881 col. 0) all lost in the gutter (placed by sense and 1750).
3. Row 586 ***eis.*** (6:10): a tiny faint point after *eis*, at 4×, then a wide space and *Ergo* with the margin's 11;
   read as a full stop (1750 *eis.*).
4. Row 616 *inquiunt.* and row 769 *veritas.*: points with a hairline hook, read as full stops (brief's rule).
5. Note *m)* (`881 1 902`) *Esdr. 3.*: the last stop blurred; note *n)* (`882 1 900`) ends without a stop.
6. 6:3 at *ad* (row 558) and 7:26 at *non* (row 759): placed at the sense break, not at the line the numeral stands
   beside.

### Summary

289 rows written: 285 of the vote's 289 rows in my range, plus 4 added. 236 rows changed from the vote (text); 5
relabelled (notes and a catchword). 4 removed (551 the summary's last word, 595–596 and 648 running heads). 4 added
(notes *l) m) n)*, catchword *non*). Chapters: `\c 6`, `\c 7`, `\c 8` kept where the page's *CAPVT* stands.

## Reader-04


Every row was read on the whole page images (`1738-page-0883/0884/0885.jpg`): first at 0.4× for the layout, then
each column in bands of nine to ten lines at 1.05–1.2×, and doubtful letters, stops, footnote calls and letters, f/ſ
and the margin numerals at 3–8×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
114035–114430) is line-for-line with 1738 on 883–885 (except a few lines of 9:10 and 10:25) and was used for wording
and for the numerals the gutter cuts off. Wikisource has only Jeremiah 1–3, none of my range. The doubts file has no
place on these leaves.

The foot of 882 (reader 03) ends col. 1 with *… pax, pax, dictitantes, quum* and the catchword *non*: 8:11 began on
882 at *leuiterque* (reader 03's `#11`), so row 840 (*non sit pax.*) continues 8:11.

### Leaves and what is on them

- **883** (p. 809, recto; running head *Cap. 8. 9.* / *IEREMIAS* / *809*): col. 0: rows 840–879 (8:11 *non sit pax.*
  – 8:22 *… valetudo non procedat?*), a rule, *CAPVT IX.* (`\c 9`, row 880, right) and its italic summary (*Ieremiæ
  planctus adflictis Iudæis. Iouana iustitia in peccatores pertinaces. Næniæ vatis pro popularibus. Draconum
  Hierosolyma domicilium. Se venditantium futile ingenium.*, not in the vote), then rows 881–883 (9:1 *VTinam* –
  *… mei populi*). Col. 1: rows 885–934 (9:1 *occisos dies* – 9:14 *sed animi sui*). Footnotes *o) p) q)* in one line
  across the page foot (vote row 884, labelled 883/0/104: split into three `%` rows and moved after col. 1).
  Signature and catchword *Eee 5* / *peruer.* (vote row 935 had only *Eee 5*). Col. 0's numerals are in the gutter
  (left): only fragments show, beside rows 840, 846, 849, 854, 857, 863/864, 867, 872, 874, 876. Col. 1's (right)
  all legible.
- **884** (p. 810, verso; running head *810* / *IEREMIAS.* / *Cap. 9. 10.*): col. 0: rows 936–984 (9:14
  *peruersitatem* – 9:26 *… præputiato corde.*). Col. 1: *CAPVT X.* (`\c 10`, row 986, right) and its summary (*Ad
  Israelem vates a Ioua missus. Chaldeorum scientia vana. Idololatria detestanda. Vnus Deus Ioua, rex æternus.
  Iudeorum dissipationes. Ad Iouam Ieremias pro Iudæis in gentes.*, not in the vote), then rows 987–1030 (10:1
  *AVdite* – 10:14 *… quorum falsa*), then the catchword *et*. Footnotes *r) s) t)* in one line across the page
  foot. Neither notes nor catchword in the vote: added. No signature. Col. 0's numerals (left, outer edge) all
  legible; **the scan cuts col. 1's right margin**: numerals of 10:2–5 lost entirely, 6–14 as fragments.
- **885** (p. 811, recto; running head *Cap. 10. 11.* / *IEREMIAS.* / *811*): col. 0: rows 1032–1069 (10:14 *et
  inanima sint fusilia* – 10:25 *sedem.*), a rule, *CAPVT XI.* and its summary (vote rows 1070–1075, removed), then
  11:1 (rows 1076–1077, *Sermo qui ad Ieremiam habitus est / a Ioua in hunc modum,*, the second line centred).
  `\c 11` added as `+ 885 0 900` before row 1076, where *CAPVT XI.* stands. Col. 1: rows 1080–1127 (11:2 *AVdite* –
  11:12 *deos, qui*), then the catchword *eos* (added). Footnotes *u)* and *x)* (two lines across the page foot; vote
  rows 1078–1079, labelled 885/0/99–100): rewritten one row per note and moved after col. 1. No signature. Col. 0's
  numerals in the gutter: fragments only (beside rows 1042/1043, 1047, 1051, 1054, 1059, 1062, 1063); col. 1's
  (right) all legible.

No columns run together on these leaves; the vote's leaf/column labels match the pages.

### Verse numbers

On these leaves the numerals stand **on the line where the verse begins** (e.g. 883 col. 1 *3* beside *adulteri
proditorum caterua, qui*; 884 col. 0 *19* beside *aqua. Nam lamentabilis*), except 9:14 (883 col. 1: *14* stands
beside the catchword line *peruer.*, half a line low; the start is *sed animi sui* above it) and 10:20 (885 col. 0:
the fragment beside *meum tabernaculum*, a line below *Perditum est*). Each start is after a stop (or comma) and a
wider space. The vote's numbers were wrong or missing almost everywhere (no numbers in ch. 8; ch. 9 `#1 Tinam`, `#2
qui`, `#3 Ac`, `#5 Super`, `#6 quae`, `#8 loquere`, `#11 Futurum`; ch. 10 only `#1`, `#2 Voce`, `#3 Insanit`; ch. 11
`#4 his verbis`, `#6 pronuntia`, `#10 ibuntque`); every `#N` was placed again.

- **Ch. 8** (from 8:11; 883 col. 0, numerals cut, fragments beside each line named): **12** *Pudore* (840), **13**
  *Perdam* (846), **14** *Quid nos* (849), **15** *Speratur* (854, *Spe-/ratur*), **16** *Vsque* (857), **17** *Nam
  ego* (863), **18** *Dum mærorem* (865, *mæ-/rorem*), **19** *Ecce* (867), **20** *Præteriit* (872), **21**
  *Calamitate* (874), **22** *Num resina* (876). Placed by the fragments, the sense (each after a full stop and a
  wide space) and 1750's margins (13–22 legible there, at the same lines). = KJV 8:12–22.
- **Ch. 9** (26 verses, as the KJV): **1** *VTinam* (881, drop capital; numeral hidden by it), **2** *Vtinam in
  solitudine* (886), **3** *qui fallacem* (890), **4** *Ac suum* (895), **5** *Nam omnis* (897), **6** *Tibi* (902),
  **7** *Itaque sic* (904), **8** *Qui acuta* (908), **9** *Egone* (911), **10** *Super* (914), **11** *Redigam*
  (921), **12** *Ecquis* (925), **13** *Et Ioua:* (930), **14** *sed animi sui* (934; numeral half a line low, see
  above), **15** *propterea* (938), **16** *eosque* (942), **17** *Sic dicit* (945), **18** *quæ næniam* (947; the
  numeral beside *entesque arcessendas curetis, quæ*: after the comma and a wide space; KJV 18 "And let them make
  haste"), **19** *Nam lamentabilis* (951), **20** *Audite* (955), **21** *Nam mors* (960), **22** *(sic, inquit
  Ioua, loquere,)* (964; the numeral beside *tis, (sic …*: after *compitis,*), **23** *Sic dicit* (968), **24** *sed
  in eo* (971), **25** *Futurum* (976), **26** *in Ammonitas* (980).
  **Against the KJV:** 1–25 = KJV 1–25. **26**: the margin's 26 stands clearly beside the line *in Ammonitas, in
  Moabitas,* (zoomed 2×; 1738's numerals on this column all stand on their verse's first line), so 1738's 26 begins
  at *in Ammonitas*; KJV 26 begins with "Egypt", i.e. at *in Ae-/gyptios* (978), which 1738 leaves in 25. Please look.
- **Ch. 10** (25 verses, as the KJV): **1** *AVdite* (987), **2** *Sic dicit* (988), **3** *Nam populorum* (992),
  **4** *argento* (995), **5** *Illi* (997), **6** *Nullus* (1001), **7** *Quis te* (1004), **8** *Insaniunt* (1008),
  **9** *Diductum* (1010, *Di-/ductum*), **10** *At Ioua* (1016), **11** *Quì dii* (1020), **12** *Qui terram*
  (1022), **13** *Voce* (1024), **14** *Insanit* (1028), **15** *Vana sunt* (1032), **16** *Non talis* (1034), **17**
  *Collige* (1038), **18** *Nam sic* (1040), **19** *Hei* (1042), **20** *Perditum* (1046), **21** *Insaniunt enim*
  (1051), **22** *Auditur* (1054), **23** *Scio* (1059), **24** *Castiga* (1062), **25** *Effunde* (1063).
  2–5 (884 col. 1, no fragment) and 15–18 (885 col. 0, no fragment) placed by sense at the KJV's starts, each after a
  full stop or colon and a wider space; 6–14 by their fragments; 19–25 by fragments and 1750's margins (19–25
  legible there at the same lines). = KJV 10:1–25.
- **Ch. 11** (from 11:1): **1** *Sermo* (1076; gutter), **2** *AVdite* (1080, drop capital; numeral *2* beside the
  line), **3** *sic dicit* (1082, numeral beside *his verbis adloquimini; sic*), **4** *quo ego* (1085), **5** *vt
  præstem* (1092, beside *ero, vt præstem*), **6** *Et Ioua:* (1097, beside *Ioua. Et Ioua: pronuntia, (inquit*),
  **7** *Quum* (1102), **8** *non obediuerunt* (1106), **9** *Deprehensa* (1112), **10** *redierunt* (1115), **11**
  *Itaque* (1122), **12** *ibuntque* (1125). = KJV 11:1–12 (12 continues on 886).

### Letters lost in the gutter or to the scan

No text letter lost: the gutter on 883 and 885 cuts only the margin numerals, and 884's cut right edge only col. 1's
numerals. 885's note *u)*: its letter is lost in the gutter (only `)` and a trace show); *u* from the call (row
1039, an italic *u*) and the sequence (*o) p) q)* on 883, *r) s) t)* on 884, *x)* after it; no *w*).

### Misprints and odd forms kept as printed

- Row 886 ***viatorium*** (9:2 *in solitudine viatorium habeam diuersorium*): printed so (3×; the *i* between *r*
  and *u* clear); 1750 *viatorum*. A misprint by the sense; kept.
- Row 962 ***vt-*** (9:21 *vt infantes ex vicis, vt-/iuuenes*): a hyphen printed after the whole word *vt* at the line
  end (4×). Written as printed; the draft must not join it into *vtiuuenes*. Please look.
- Row 1020 ***Quì*** (10:11): a grave accent on the *i* (3×, strong); kept. 10:11 (rows 1020–1022 *Quì dii … tollentur.*,
  the verse in Aramaic in the Hebrew) is set **in italic**; the rest of the column roman.
- Row 1041 ***disiiciam***: a round *s*, then two dotted *i*'s; the mark under the first *i* is a smudge like those
  under *nunç*, *Çollige* on this page (8×), not a *j*.
- Lower case as printed: 1057 *ad iudæas vrbes*, 1119 *israelitica iudæa-/que*. Capital: 1125 *Iudææ* (vote *iudaeae*).
- Rows 850 *coeatur* (o e separate, 3×); 914 *pœnas*; 1081, 1084, 1101, 1110, 1120 *fœderis/fœdere/fœdus*; 1056
  *septemtrionali*; 873 *messis*; 959 *et alias aliæ* (the vote *alias alias*).
- **f / ſ**: 840 ***sit*** (8:11 *non sit pax*: ſ, nub on the left only, 3×); 878 ***fit*** (*qui fit ergo*: crossbar
  through, 3×); 881 *sit*, 1001 *sit*, 1008 *sit* by the same test.
- Commas with no space after them, kept: 858 *ronchi,et*, 864 *tam,aspides*, 865 *mordeant,inquit*, 875
  *rumpor,pullatus*, 892 *dunt,et*, 918 *transeat,nec*, 946 *videte,vt*, 956 *enim,mulieres,Iouæ*, 997
  *similes,ne-*, 1025 *cælo,at-*, 1059 *Scio,Ioua*, 1060 *viam,non*, 1111 *quoniam,quod*, 1112 *re,non*. Row 1042
  *vrgebo, vt*: the comma is followed directly by the call *x*, then *vt*; with the call out I wrote a space.
- Tight settings written with their space: 1004 *te non* (printed *tenon*), 846 *Perdam eos*.
- Stops read at 3–6× (compared with sure ones on the same column): 854 *Iouam.*, 925 *inhabitet.*, 967 *nullo.*, 1095
  *est.* (round points with a hairline hook: full stops; the vote had commas at 925, 967, 1095); 903 *fraudibus;*,
  905 *Ioua;*, 937 *sunt;*, 952 *vox;*, 975 *terris;*, 1082 *adloquimini;* (semicolons: the lower mark pointed with a
  tail; 1750 has colons at 903, 937, 952, 1082); 1055 *fama:* (colon, its upper dot faint); 1051 *dat,* (comma,
  faint; the vote *dat-*); 1077 ***modum,*** (11:1: a comma with a short tail below the line, 4×; 1750 *modum.*);
  902 ***Tibi, sedes*** (a faint comma with a curved tail, 6×; 1750 *Tibi sedes*).
- Vote rows rebuilt from the page (garbled or lost words): e.g. 847 (*nec vuæ in vitibus*), 851, 854–859, 864, 873–875,
  902, 923–924, 928–929, 938–946, 952, 956, 959, 964, 966, 976–984, 989–991, 1004–1005, 1010–1011, 1017–1022,
  1032 (*inanima sint*, lost in the vote), 1039–1063, 1082–1085, 1097–1098 (*Et Ioua:* … *me adloquens,)*, the vote
  *<inquit / me haec*), 1100, 1112, 1117, 1119, 1124–1127.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 881 ***VTinam*** (V over
three lines, then a capital *T*; rows 881–883 set beside it), row 987 ***AVdite*** (10:1; A over three lines, then a
capital *V*), row 1080 ***AVdite*** (11:2; the same). 11:1 (rows 1076–1077) is set as a superscription: *Sermo qui ad
Ieremiam habitus est* full width, *a Ioua in hunc modum,* centred.

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **o)** (883; call in col. 0, row 849, before ***peritura*** (*eisque peritura dedero*), 8:13): `% o) quæ dedero
  peribunt.` From vote row 884 (labelled 883/0/104, all three notes in one row), moved to `884 883 1 900`.
- **p)** (883; call in col. 0, row 857, before ***eius*** (*audiuntur eius equorum ronchi*), 8:16): `% p) Assyrii.`
  Split from row 884: `+ 883 1 901`.
- **q)** (883; call in col. 0, row 872, before ***vanitatibus*** (*cur peregrinis irritauere vanitatibus?*), 8:19):
  `% q) vanis diis.` Split from row 884: `+ 883 1 902`.
- **r)** (884; call in col. 0, row 981, before ***extremum*** (*et in omnes extremum solitudinis tractum incolentes*),
  9:26): `% r) Cedarianos. Vide cap. 49.` Added `+ 884 1 900`.
- **s)** (884; call in col. 1, row 997, before ***Illi*** (*Illi, solidæ palmæ similes*), 10:5): `% s) scilicet
  lignei dii.` The last *i* of *dii* short and broken (4×); written *dii.* Added `+ 884 1 901`.
- **t)** (884; call in col. 1, row 1025, before ***in cælo*** (*dat aquæ multitudinem in cælo*), 10:13): `% t) in
  aere.` Added `+ 884 1 902`.
- **u)** (885; call in col. 0, row 1039, before ***quæ degis*** (*Collige ex terra tuam mercem, quæ degis in
  munitione*), 10:17): `% u) Hierosolymitani.` Vote row 1078 (which also held the start of *x)*), moved to `885 1 900`.
- **x)** (885; call in col. 0, row 1042, between *vrgebo,* and ***vt digni sunt***, 10:18): `% x) ad verbum, vt
  inueniant, scilicet quod quærunt, hoc est, vt dignas dent pœnas.` (two lines on the page). Vote rows 1078 (its
  second half) and 1079, joined in row 1079, moved to `885 1 901`.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 884 col. 0, row 977 ***\*in omnes*** (9:25 *vt animaduertam \* in
  omnes*); 884 col. 1, row 1020 ***\*Quì*** (10:11), where the asterisk is followed by **a heavy upright bar** (like
  the stem of an opening bracket, 8×; no closing bracket after *tollentur.*), set before the italic verse. I took out
  both, the bar with the asterisk, as marks that are not words. Perhaps Castellio's sign for the Aramaic verse; please
  look (`1738-page-0884.jpg`, about x 950, y 2060).

### Rows lost, added, removed

- **Removed (9)**: running heads 839 (883/0/2, `ltRtMlA>`), 985 (884/1/3, `Cap. 9. i`), 1031 (885/0/2, `lERtMlAS.`);
  *CAPVT XI.* and its summary, 1070–1075 (885/0/42–47).
- **Added (8)**: `+ 883 1 901–902` notes *p) q)* (split from row 884); `+ 884 1 900–902` notes *r) s) t)*, `+ 884 1
  903` catchword *et*; `+ 885 0 900` `\c 11`; `+ 885 1 902` catchword *eos*.
- **Moved / relabelled**: 884 → `883 1 900` (note *o)*); 935 → `883 1 903` (`% Eee 5 peruer.`, the catchword added
  to the signature); 1078 → `885 1 900` (*u)*); 1079 → `885 1 901` (*x)*, joined).
- No text line lost: each column's lines counted against the page (883 col. 0 40 + 3, col. 1 50; 884 col. 0 49, col.
  1 44; 885 col. 0 38 + 2, col. 1 48). Words lost inside a line: 1032 *inanima sint*, 1097–1098 *Et Ioua:* / *adloquens,)* (restored).
- Chapters: `\c 9` (880) and `\c 10` (986) right; `\c 11` added where *CAPVT XI.* stands (885 col. 0). *CAPVT XII.*
  is not on these leaves.

### Wording doubts (1738 against 1750)

1. **9:2 (row 886)** 1738 *viatorium*, 1750 *viatorum*: a misprint by the sense ("a lodging place of wayfaring
   men"); kept.
2. **9:19 (row 954)** 1738 *reliquerimus*; 1750 OCR *relinquerimus* (probably its OCR).
3. **10:22 (row 1056)** 1738 *motus*; 1750 OCR *modus* (its OCR).
4. Stops only: 9:6 *Tibi,* / 1750 *Tibi*; 9:22 *loquere,)* / 1750 *loquere)*; 11:1 *modum,* / *modum.*; 11:4
   *vestris, (quum … eduxissem,)* / 1750 without the commas; 11:6 *pronuntia, (inquit me adloquens,)* / 1750 without
   the commas; 11:9 *est, (inquit … Ioua,)* / the same; semicolons listed above.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 8:11b–22, 9:1–26, 10:1–25 and 11:1–12a is present in my reading.
The vote's losses restored: *inanima sint* (10:14, row 1032), *Et Ioua:* … *me adloquens,)* (11:6, rows 1097–1098),
*et alias aliæ* (9:20, the vote *alias alias*). 10:11 (the Aramaic verse) is in the text, in italic. 11:12 runs on to
886 (*eos periculoso eorum tempore …*).

### Uncertain readings for Claude to check on the page

1. **9:26 (row 980)**: the margin's 26 at *in Ammonitas* (my reading, as the numeral stands) or *in Ae-/gyptios*
   (978, the KJV's start).
2. **10:11 (row 1020)**: the asterisk and heavy upright bar before *Quì*, both taken out; the italic verse.
3. **Row 962** *vt-*: a hyphen after a whole word at the line end, kept as printed.
4. **Row 1030** *quorum*: a faint slanting stroke over the *o* (8×), lighter than the type and like the show-through
   on this page; not written as an accent. *quórum*?
5. Stops: 902 *Tibi,* (faint comma), 903 *fraudibus;*, 937 *sunt;*, 1082 *adloquimini;*, 1077 *modum,*.
6. Numerals placed by sense: 8:12–22 (883 col. 0, fragments only), 10:2–5 and 10:15–18 (no fragment); 10:19–25 by
   fragments and 1750.

### Summary

288 rows written: 280 of the vote's 289 rows in my range, plus 8 added. 218 rows' text changed from the vote (and 4
rows moved: 884, 935, 1078, 1079). 9 removed (839, 985, 1031: running heads; 1070–1075: *CAPVT XI.* and its
summary). 8 added (5 footnotes: *p) q)* on 883, *r) s) t)* on 884; 2 catchwords *et*, *eos*; `\c 11`). Chapters
`\c 9`, `\c 10` kept where the page's *CAPVT* stands; `\c 11` added.

## Reader-05


Every row was read on the whole page images (`1738-page-0886/0887/0888.jpg`): first at 0.45× for the layout, then
each column in bands of nine lines at 1.1–1.3×, and doubtful letters, stops, footnote calls and letters, f/ſ and the
margin numerals at 3–6×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
114452–114920) is line-for-line with 1738 on 886–888 except chapter 14 (its breaks differ there); its OCR shows few
margin numerals on these pages, so it helped with wording only. Wikisource has none of my range. The doubts file has
no place on these leaves.

The foot of 885 (reader 04) ends col. 1 with *… quibus suffiunt, deos, qui* and the catchword *eos*; nothing of a
footnote or line runs over onto 886 (885's notes *u) x)* end on 885). Row 1128 (*eos periculoso eorum tempore non*)
continues 11:12, which reader 04 began at *ibuntque*.

### Leaves and what is on them

- **886** (p. 812, verso; running head *812* / *IEREMIAS.* / *Cap. 11. 12.*, vote row 1173, removed): col. 0: rows
  1128–1172 (11:12 *eos periculoso* – 11:22 *… tantum mali im-*). Col. 1: rows 1174–1175 (11:22 *portabo
  Anathothensibus anno eo-/rum supplicii.*), a rule, *CAPVT XII.* (`\c 12`, row 1176: the vote's `\c 39`, corrected)
  and its italic summary (*Cum Deo vatis colloquium de scelestorum gaudiis. Terræ damna. Peccatorum pœnæ. Iouæ gladius
  omnia conficiens. Plectendi Iudæi, reuocandi ad meliorem frugem. Perdendi funditus rebelles perpetuo.*, not in the
  vote), then rows 1177–1211 (12:1 *QVamquam* – 12:9 *… qualis est versicolor*), then the catchword ***ales?*** (row
  1212: the vote had it as a text line; it is set flush right below the column like any catchword, and 887 opens
  *ales? Estne*; made a `%` row and moved after the notes). Footnotes *y) z) a) b) c) d) e)* in six lines across the
  page foot (vote rows 1213–1217, five lines; the sixth, *auibus.*, lost): rewritten one row per note (below). No
  signature. Col. 0's numerals (left, outer edge) all legible; col. 1's (right, outer edge) legible but shaved by the
  scan's edge: *2* only as a fragment, *3* half.
- **887** (p. 813, recto; running head *Cap. 12. 13.* / *IEREMIAS.* / *813*, vote row 1218, removed): col. 0: rows
  1219–1254 (12:9 *ales? Estne* – 12:17 *… inquit Ioua.*), a rule, *CAPVT XIII.* (`\c 13`, row 1255, right) and its
  summary (*Cauerna. Cinctus corruptus. Corrumpenda sic Iudæa. Dissidium in Iudæos a Ioua perdendos. Ad regem vates
  atque reginam. Dissipandi nefarii Iudæi.*, not in the vote), then rows 1256–1264 (13:1 *SIc* – 13:4 *… quem
  comparasti, quem*). Vote row 1252 (887/0/41, *te*), between 12:17's last line and the chapter heading, is a stray
  of the OCR (no such line on the page): removed. Col. 1: rows 1266–1315 (13:4 *habes in lateribus* – 13:16 *…
  caliginosis mon-*), then the catchword *tibus* (added). Footnote *f)* in one line under col. 0 (vote row 1265,
  labelled 887/0/56): moved after col. 1. No signature. **Col. 0's numerals are entirely lost in the gutter** (a
  dark fold, then 886's edge): no fragment of any. Col. 1's (right) all legible.
- **888** (p. 814, verso; running head *814* / *IEREMIAS.* / *Cap. 13. 14.*, not in the vote): col. 0: rows
  1316–1355 (13:16 *tibus pedes vestri* – 13:27 *purgaberis.*), a rule, *CAPVT XIIII.* (`\c 14`, row 1356, right)
  and its summary (vote rows 1357–1359, removed: *Siccitas miserabilis in Iudæa. Pro suis vates. Preces refellens
  Deus. Pseudouates frustra solantur. Conficiendi, perdendi. Lacrimæ vatis perpetuæ.*). Col. 1: rows 1360–1406 (14:1
  *Iouæ sermo habitus ad Ieremiam / super siccitate.* – 14:14 *… meo nomine va-*), then the catchword ***tes,*** (row
  1407: set flush right below the column; 889 opens *tes,(inquit mihi,)*; made a `%` row after the notes). Footnotes
  *g) h) i)* in four lines across the page foot (vote rows 1408–1409 hold *g)* and *h)*; *i)*'s two lines are not in
  the vote: added). No signature. Col. 0's numerals (left, outer edge) all legible. **The scan cuts col. 1's right
  side**: the margin numerals are wholly lost and most line ends lose a letter or the hyphen (below).

No columns run together on these leaves; the vote's leaf/column labels match the pages.

### Verse numbers

Where legible, the numerals stand on the line where the verse begins (886 col. 0 *13* beside *tuebuntur. Nam quot
habetis*, *21* beside *tefeci caussam Itaque*; 887 col. 1 *10* beside *ad nihil est idoneus. Vt enim ad-*), the start
after a stop and a wider space. The vote's numbers were wrong or missing almost everywhere (ch. 11 `#11 Atque`, `#12
Ego`, `#13 Atque`, `#14 At`; ch. 12 only `#1`–`#6`, misplaced; ch. 13 `#6 Vt enim`, `#7 Atque`, `#8 Et tu`, `#9 CUI`,
`#10 Quid`…; ch. 14 none): every `#N` was placed again.

- **Ch. 11** (from 11:13; 886 col. 0, all legible): **13** *Nam quot* (1129), **14** *Tu vero* (1133), **15** *Quid
  meo* (1137), **16** *Pulchre* (1141), **17** *Atque idem* (1145), **18** *Ego vero* (1150), **19** *Atque equidem*
  (1152), **20** *At, o* (1159), **21** *Itaque sic* (1163), **22** *en ego* (1168: the numeral beside *quam, dicit
  armipotens Ioua: en*; 1750 has its 22 beside the same line).
  **Against the KJV:** 13–21 = KJV 13–21. **22**: KJV 22 begins *Therefore thus saith the LORD of hosts* = *sic,
  in-/quam, dicit armipotens Ioua* (row 1167, after *mori:*); 1738's numeral stands on the next line, beside *quam,
  dicit … en*, so I put 1738's 22 at *en*. **No 23**: the margin beside 1172 (*persint reliquiæ: tantum mali im-*) and
  col. 1's beside 1174–1175 are blank (zoomed 3×); 1738's 22 = KJV 22–23 (KJV 23 *And there shall be no remnant* = *nec
  ex eis supersint reliquiæ*, row 1171). Chapter 11 has 22 verses in 1738.
- **Ch. 12** (17 verses, as the KJV): **1** *QVamquam* (1177, drop capital; a trace of a numeral at the edge beside
  *si*), **2** *Cur ita* (1179: a fragment of a numeral, the left stroke of a *2*, directly after *Cur* at the cut edge,
  6×), **3** *Tu vero* (1185; half the *3*), **4** *Quousque* (1189), **5** *Si, cum* (1194), **6** *Nam tui* (1199),
  **7** *Deserui* (1204), **8** *Est mi-/hi* (1207). On 887 col. 0 (numerals lost): **9** *Estne* (1219), **10**
  *Multi pastores* (1222), **11** *Is in vastam* (1226), **12** *Omnia saltu-/um* (1229), **13** *Triticum* (1234),
  **14** *Sic minatur* (1237), **15** *ac, postquam* (1243), **16** *Quod si* (1246), **17** *Sin non* (1251): placed by
  sense at the KJV's starts, each after a full stop (15 after *euellam:*).
  **Against the KJV:** 1738's 2 begins at *Cur ita* (KJV 1b *Wherefore doth the way of the wicked prosper?*), so its 1
  = KJV 1a, its 2 = KJV 1b–2; 3–8 = KJV 3–8. **9**: the KJV's 9 begins at *Habeone tale patrimonium* (886 row 1210),
  but 886's right margin beside that line is blank and clear (3×; the *8* above it is whole), so 1738 does not number
  9 there; its 9 must stand in 887 col. 0's lost gutter. I put it at *Estne alitibus* (1219), the first sentence start
  on 887; it could as well be *agite*. Please look. 10–17 by sense = KJV 10–17.
- **Ch. 13** (27 verses, as the KJV): **1** *SIc* (1256, drop capital), **2** *Igitur* (1259), **3** *Et Ioua mecum*
  (1262), **4** *sume, inquit* (1263) (887 col. 0: lost; by sense at the KJV's starts); then col. 1 (legible): **5**
  *Itaque iui* (1268), **6** *Deinde* (1271), **7** *Ego ad Euphratem* (1275), **8** *Et Ioua me adloquens* (1280),
  **9** *vt homines isti* (1283: the *9* stands clearly beside *pam, efficiamque, vt homines isti*), **10** *Vt enim*
  (1289), **11** *Itaque hanc rem* (1295), **12** *Atque illi* (1298), **13** *Et tu eis* (1300), **14** *eosque inter
  sese* (1306: the *14* stands beside and a little below *dam, parentes simul et liberos,*, a line that opens
  mid-word; the start is on the line above after *implebo,*, as KJV 14), **15** *Audite* (1311), **16** *tribuite*
  (1313); 888 col. 0 (legible): **17** *Cui rei* (1319), **18** *Dic regi* (1323), **19** *Australes* (1326), **20**
  *Attollite* (1328, *At-/tollite*), **21** *Quid dices* (1332), **22** *Quod si* (1336), **23** *Si muta-/bit* (1340),
  **24** *Itaque vos* (1344), **25** *Hæc tibi* (1345), **26** *Ego quoque* (1348), **27** *Tua adulteria* (1351).
  **Against the KJV:** 1–8 and 13–27 = KJV. **1738's 8 = KJV 8–9** (KJV 9 *Thus saith the LORD, After this manner will I
  mar* = *sic dicit Ioua, (inquit,) sic ego tantum …*, inside 1738's 8); **1738's 9 = KJV 10** (*vt homines isti mali*,
  KJV *This evil people*; I put the start at *vt*, the KJV's, not at *efficiamque* before it); **10 = KJV 11**; **11
  = KJV 12a**; **12 = KJV 12b** (*Atque illi tibi dicent*, KJV *and they shall say unto thee*); 13 resyncs. Please
  look at 9's start (*efficiamque* or *vt homines*).
- **Ch. 14** (from 14:1; 888 col. 1, numerals all lost to the scan): **1** *Iouæ sermo* (1360, the superscription,
  as 11:1), **2** *LVget* (1362, drop capital), **3** *nobiles* (1365, after *clamore,*), **4** *Quoniam* (1370), **5**
  *Quinetiam* (1373), **6** *et onagri* (1375, after *penuria,*), **7** *Si nos* (1378), **8** *O Israelitarum* (1382),
  **9** *Cur sis* (1386), **10** *Sic dicit his* (1390), **11** *Et Ioua mihi* (1395), **12** *quorum ego ieiunantium*
  (1397, after *vtilitate,* and a wide space), **13** *At ego* (1401), **14** *Et Ioua:* (1405). All by sense at the
  KJV's starts. 14 continues on 889.

### Letters lost to the scan or the gutter

- 888 col. 1 (scan cut at the right): line ends shaved, written whole from what shows, 1750 and the sense:
  *Ieremiam* (1360, the last stroke of *m*), *eius* (1362, *s*), *et* (1363, half the *t*), *Hierosolymitanorum*
  (1364, *m* half), *miserunt* (1365, *t*), *ad* (1366, *d* half), *inuenta* (1367, *a* half), *reuertuntur,* (1368:
  the *r* half, the comma beyond the edge, supplied from 1750 *reuer-/tuntur, tanto*), *sibi* (1369, *i*), *vitia-*
  (1370, the hyphen), *plu-* (1371), *caput* (1372, *t*), *ruri,* (1373, the comma; 1750 *ruri,*), *pe-* (1374),
  *cacu-* (1375), *draconum* (1376, *m* half), *con-* (1377), *accu-* (1378), *gra-* (1379), *a* (1380, half), *offen-*
  (1381), *et* (1382, *t*), *sis* (1383, *s*), *quasique* (1384, *e* half), *via-* (1385), *somuiculo-* (1386), *memor*
  (1393, *r* half), *animad-* (1394), *Domi-* (1401), *eos* (1402), *in* (1404), *va-* (1406): the hyphens at these
  line ends are beyond the edge, supplied. Footnote *i)*'s *necessitu-* (first line's end) the same.
- 886 col. 1: only the margin numerals shaved (*2*, *3*). 887 col. 0: only the numerals lost (gutter). No text letter
  lost elsewhere.

### Misprints and odd forms kept as printed

- Row 1163 ***caussam*** (11:20 *tibi meam pa-/tefeci caussam   Itaque*): no stop after the word, only a wide space
  before *Itaque* (4×, nothing on the line or above it); 1750 *caufam.* A missing full stop; kept as printed. Please
  look.
- Row 1287 ***colendi a dorandique*** (13:10): *adorandique* printed split, *colendia* set tight and a clear space
  between *a* and *dorandique* (4×); 1750 *adorandique*. Written with the printed spaces; the draft must join
  *adorandique*. Please look.
- Row 1386 ***somuiculo-*** (14:9 *vir somuiculo-/sus*): the letter after *m* is a *u* (open at the top, round at the
  foot, unlike the *n* of *non* in the next line, 4×): a turned *n*; 1750 *fomniculo-*. Kept as printed; please look.
- Row 1228 *regio,* (12:11): a brown speck above the *o*, lighter than the ink and off its axis (4×): a stain, not an
  accent.
- Row 1130 *oppida*: the first *o* is worn to a slanting shape (4×), the same size as the text; not a footnote call.
- Row 1135 *precibusue*: the *s* blotted (4×); 1750 *precibusue*.
- Row 1362 *Iudæa*: the *I* broken at its top (a tick over it, 4×), not a mark.
- Row 1388 *inter*: the *t* a little raised (worn), not *in'er*.
- Lower case as printed: 1147 *israeliticæ iu-/dææque*, 1242 *iudæam*, 1292 *israeliticam iudæamque*, 1313
  *tribuite* (after a colon).
- Spelling as printed: 1209 *sil-/uestris* (u); 1345 *siluestri*; 1291 *adplicaueram* (1750
  *applicaueram*); 1350 *adpareant* (1750 *appareant*); 1341 *Aethiops* (A and e separate, 4×); 1192,
  1378 *consumtis*, *sumtis*; 1330 *septemtrionibus*; 1352 *sub dio*; 1409 note *h) foedo* (o and e separate, 3×);
  1408 note *g) pœnas* (œ).
- **f / ſ**: 1263 ***sume*** (13:4: ſ, the nub on the left only, 4×), 1311 ***sine*** (13:15 *sine arrogantia*: ſ by
  its shape, 4×; 1750 *fine* is its OCR), 1273 *sumito* ſ; 1348 ***falsis*** (f crossed through, 4×), 1399 ***ferto***
  (f crossed through, 4×), 1199 *fastigio* f.
- Commas with no space after them, kept: 1154 *intelligebam,eos*, 1208 *patrimonium,quasi*, 1309 *temperans,neque*
  (4×), 1372 *uia,agricolæ*, 1388 *nos,Ioua,*; notes *h) es,vt*, *meretrici,subductis*.
- Stops read at 3–4× (compared with sure ones on the same column): 1139 *flagitia?*; 1179 *experiar.*; 1334
  ***præcipuos:*** (a colon, two round points, 4×; the vote *;*); 1379 *Ioua;* (semicolon); 1389 *nos.* (a point
  at the cut edge; 1750 *nos.*); 1396–1397 *inquit,* and *litate,* (commas, 4×; 1750 *inquit;* *litate;*).
- Spaces inside the parentheses (*( inquit Ioua, )*, 1308; *( cui non placent, )*, 1393) are the compositor's and
  were dropped.
- Row 1317 *feralem tætram-*: a grey mark between the words is show-through (4×), not a comma.
- Vote rows rebuilt from the page (garbled or lost words): e.g. 1129, 1133, 1136–1139, 1146, 1153–1156, 1163,
  1168–1170, 1179–1186, 1194–1202, 1206, 1210–1211, 1221 (*venite ad epulan-*: the vote lost *ad*), 1227 (*luget
  apud me*: the vote lost *apud*), 1236, 1241, 1251, 1256–1264, 1266–1267 (the vote *Euphratem.* / *rem profectus*:
  the page *Euphra-/tem*), 1276, 1281–1290, 1300–1310, 1319–1323, 1328–1345, 1360–1406.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 1177 ***QVamquam***
(12:1; Q over three lines, then a capital *V*; rows 1177–1179 beside it), row 1256 ***SIc*** (13:1; S over three lines,
then a capital *I*), row 1362 ***LVget*** (14:2; L over three lines, then a capital *V*). 14:1 (rows 1360–1361) is
set as a superscription: *Iouæ sermo habitus ad Ieremiam* full width, *super siccitate.* centred.

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **y)** (886; call in col. 0, row 1138, before ***ea*** (*quum ea tot committat flagitia*), 11:15): `% y)
  Hierosolyma.` Vote row 1213 (which also held *z)*'s start), relabelled `886 1 900`.
- **z)** (886; call in col. 0, row 1155, before ***Corrumpamus*** (*Corrumpamus arborem cum suo cibo*), 11:19): `% z)
  Ieremiam interficiamus, vt pereant eius actiones. Cibum arboris vocant fructum.` Split from rows 1213–1214: `+ 886 1
  901`.
- **a)** (886; call in col. 1, row 1194, before ***exitum*** (*me visurum esse ipsorum exitum*), 12:4): `% a)
  supplicium, sicut minari soleo, vt cap. 11. hoc est putant se impune peccare.` Vote row 1214 → `886 1 902`. *cap*
  is followed by a raised point (4×), written as the full stop it stands for; *11.* is set in old-style figures that
  look like *II.* (the reference is to 11:23).
- **b)** (886; call in col. 1, row 1194, before ***Si*** (*Si, cum peditibus currens*), 12:5): `% b) si te fatigant
  Anathotenses, quid facient Hierosolymitani?` (*Anathotenses* without *h*, as printed). Vote row 1215 → `886 1 903`.
- **c)** (886; call in col. 1, row 1197, before ***pacato*** (*in pacato solo*), 12:5): `% c) patria tua.` Vote row
  1216 → `886 1 904`.
- **d)** (886; call in col. 1, row 1199, before ***fastigio*** (*quid in Iordanis fastigio facies?*), 12:5): `% d)
  montibus, in quibus sunt leones, vt est cap. 49. hoc est Hierosolymæ.` Split from rows 1216–1217: `+ 886 1 905`.
- **e)** (886; call in col. 1, row 1210, before ***Habeone*** (*Habeone tale patrimonium*), 12:9): `% e) Mea patria sic
  infestatur a multis, vt noctua ab auibus.` Vote row 1217 (the last line, *auibus.*, lost in the vote) → `886 1 906`.
- **f)** (887; call in col. 0, row 1236, before ***pudet*** (*eosque suorum pudet prouentuum*), 12:13): `% f) habent
  minimos prouentus.` Vote row 1265 (887/0/56) → `887 1 900`.
- **g)** (888; call in col. 0, row 1320, before ***flebo*** (*Cui rei nisi obtemperaueritis, flebo ego*), 13:17): `%
  g) dabitis superbiæ pœnas, id quod mihi Ieremiæ dolebit.` Vote row 1408 (which also held *h)*'s start) → `888 1
  900`.
- **h)** (888; call in col. 0, row 1339, before ***tui calces*** (*ob tui criminis magnitudinem tui calces*), 13:22):
  `% h) foedo adfecta supplicio es,vt si meretrici,subductis vestis finibus, detegantur ad ignominiam obscena.` Vote
  row 1409 → `888 1 901`.
- **i)** (888; call in col. 1, row 1383, before ***cur sis*** (*seruator aduerso tempore, cur sis quasi peregrinus*),
  14:8): `% i) cur adeo auersus es, vt nos non magis cures, quam si nulla nobiscum necessitudine coniunctus esses.`
  (two lines; *necessitu-/dine*). Not in the vote: added `+ 888 1 902`.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 886 col. 0, row 1137 ***\*Quid*** (11:15 *in malis. \*Quid meo dilecto*),
  row 1139 ***\*facessant*** (11:15 *flagitia? \*facessant a te sacræ carnes*). Both plain asterisks (4×), at the
  verse's two hard clauses (the Hebrew of 11:15 is obscure).

### Rows lost, added, removed

- **Removed (6)**: running heads 1173 (886/1/3, `Cap. is. 1%`), 1218 (887/0/1, `uap.iz.i5>`); 1252 (887/0/41, `te`,
  no such line on the page); *CAPVT XIIII.*'s summary 1357–1359 (888/0/46–48).
- **Added (4)**: `+ 886 1 901` note *z)*, `+ 886 1 905` note *d)* (both split from the vote's note lines), `+ 887 1
  901` catchword *tibus*, `+ 888 1 902` note *i)*.
- **Moved / relabelled (10)**: 1212 → `886 1 907` (`% ales?`, the catchword); 1213–1217 → `886 1 900, 902, 903, 904,
  906` (notes *y) a) b) c) e)*); 1265 → `887 1 900` (*f)*); 1408–1409 → `888 1 900–901` (*g) h)*); 1407 → `888 1 903`
  (`% tes,`, the catchword).
- No text line lost: each column's lines counted against the page (886 col. 0 45, col. 1 2 + 35; 887 col. 0 35 + 9,
  col. 1 50; 888 col. 0 40, col. 1 47). Words lost inside a line and restored: 1221 *ad*, 1227 *apud*.
- Chapters: the vote's `\c 39` (1176) is *CAPVT XII.* (886 col. 1, read on the page): written `\c 12`. `\c 13` (1255,
  887 col. 0) and `\c 14` (1356, 888 col. 0; its text begins at the head of col. 1) stand where the page's *CAPVT*
  stands: kept.

### Wording doubts (1738 against 1750)

1. **13:10 (row 1287)** 1738 *colendi a dorandique* (word division), 1750 *adorandique*: the same word; a misdivision
   in 1738.
2. **14:9 (row 1386)** 1738 *somuiculo-/sus* (turned *n*), 1750 *fomniculo-/fus*: a misprint in 1738.
3. **11:20 (row 1163)** 1738 *caussam* without a stop, 1750 *caufam.*; spelling and the stop only.
4. Spelling only: 13:11 *adplicaueram* / 1750 *applicaueram*; 13:26 *adpareant* / *appareant*.
5. Stops only: 11:13 *compita,* / 1750 *compita;*; 11:20 *At, o* / *At o*; 12:1 *Ioua,* / *Ioua;*; 12:5 *Si, cum* /
   *Si cum*; 13:8 *Io-/ua, (inquit,)* / *(inquit)*; 13:25 *quæ, oblita* / *quae oblita*; 13:27 *adulteria,* /
   *adulteria;*; 14:10 *Ioua iam, (cui non placent,)* / *iam (cut non placent)*; 14:11–12 *inquit,* *litate,* /
   *inquit;* *litate;*.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside: 1750 *pauores*, *vatam*).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 11:12b–23, 12:1–17, 13:1–27 and 14:1–14a is present in my reading.
The vote's losses restored: *ad* (12:9, row 1221), *apud* (12:11, row 1227), note *e)*'s last word *auibus.*, note
*i)* entire. 11:23 is in the text (*nec ex eis supersint reliquiæ … supplicii.*, rows 1171–1175) inside 1738's 22.
14:14 runs on to 889 (*tes,(inquit mihi,)…*).

### Uncertain readings for Claude to check on the page

1. **12:9 (row 1219)**: 1738's 9 placed at *Estne* (887 col. 0's numerals lost in the gutter); 886's right margin
   beside *Habeone* (row 1210, the KJV's start) shows no numeral.
2. **13:9 (row 1283)**: the margin's 9 beside *pam, efficiamque, vt homines isti*; start put at *vt homines* (= KJV
   10). 1738's 13:8–12 differ from the KJV's (above).
3. **11:22 (row 1168)**: start at *en* by the numeral's line; the KJV's at *sic, in-/quam* (1167). No 23.
4. **Row 1163** *caussam* with no stop; **row 1287** *colendi a dorandique*; **row 1386** *somuiculo-*: kept as
   printed.
5. **888 col. 1** (rows 1360–1406): line ends supplied where the scan cuts them (list above), notably the commas at
   1368 *reuertuntur,* and 1373 *ruri,* (from 1750).
6. Numerals placed by sense: 12:9–17 and 13:2–4 (887 col. 0, gutter), 14:1–14 (888 col. 1, scan).

### Summary

280 rows written: 276 of the vote's 282 rows in my range, plus 4 added. 224 rows' text changed from the vote (10
rows relabelled to their place after col. 1: the notes and the catchwords *ales?* and *tes,*). 6 removed (1173, 1218:
running heads; 1252: a stray *te*; 1357–1359: *CAPVT XIIII.*'s summary). 4 added (notes *z) d)* on 886, *i)* on 888;
catchword *tibus* on 887). `\c 39` (1176) corrected to `\c 12`; `\c 13` and `\c 14` kept where the page's *CAPVT*
stands.

## Reader-06


Every row was read on the whole page images (`1738-page-0889/0890/0891.jpg`): first at 0.4× for the layout, then
each column in bands of eight to nine lines at 1.0–1.1×, and doubtful letters, stops, footnote calls and letters, f/ſ
and the margin numerals at 3–12×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines
114915–115360) is line-for-line with 1738 on most of 890 col. 1 and 891 col. 1 (not on 889) and was used for wording,
for the letters the scan cuts off at 890 col. 1's right edge, and as a check on the numerals the gutter hides.
Wikisource has none of my range; the doubts file has no place on these leaves.

The foot of 888 (reader 05) ends col. 1 with *… meo nomine va-* and the catchword *tes,*; its notes are *g) h) i)*.
14:14 began on 888 at *Et Ioua:* (reader 05's `#14`), so row 1410 (*tes,(inquit mihi,)…*) continues 14:14.

### Leaves and what is on them

- **889** (p. 815, recto; running head *Cap. 14. 15.* / *IEREMIAS.* / *815*, not in the vote): col. 0: rows
  1410–1451 (14:14 *tes,(inquit mihi,)* – 14:22 *… spem habemus?*), a rule, *CAPVT XV.* (`\c 15`, row 1452, right)
  and its italic summary (*Iouana in Iudæos ira. Tremenda Iouæ in Iudæos iudicia. Clades impendentes Iudæis a Deo. Ad
  frugem bonam inuitans Deus, clementiam promittens.*; its last line was vote rows 1453–1454, **removed**). Col. 1:
  rows 1458–1504 (15:1 *AT Ioua* – 15:13 *Vestras ego copias et fa-*), then the catchword *cultates* (row 1505, set
  right; it was in the vote as a text line: written `% cultates`). Footnotes *k)–t)* in four lines across the page
  foot (vote rows 1455–1457, labelled 889/0/100–102: rewritten one row per note, three kept, seven added, moved after
  col. 1). No signature. **Col. 0's left edge is in the gutter**: the margin numerals are lost entirely and the first
  one or two letters of many lines (below).
- **890** (p. 816, verso; *816* / *IEREMIAS.* / *Cap. 15. 16.*): col. 0: rows 1506–1540 (15:13 *cultates prædæ* –
  15:22 *… vindicabo.*), a rule, *CAPVT XVI.* (`\c 16`, row 1541) and its summary (*Negatæ vati nuptiæ. Triste Iudæis
  excidium impendens. Prohibitus a parentatione Ieremias. Calamitates proximæ propter idololatriam. Exigendi ex patria
  deastricolæ praui.*, not in the vote), then rows 1542–1546 (16:1 *ITem* – 16:3 *… in isto loco na-*). Col. 1: rows
  1547–1593 (16:3 *scentur* – 16:13 *… et maioribus ve-*), then the catchword (row 1594, `% stri`, see below).
  Footnotes *u) x) y) z) a)* in four lines (vote rows 1595–1597, labelled 890/1/100–102: one row per note, three kept,
  two added). No signature. Col. 0's numerals (left, outer edge) all legible. **The scan cuts col. 1's right edge**:
  its numerals are lost entirely, and the last letter or hyphen of many lines (below).
- **891** (p. 817, recto; *Cap. 16. 17.* / *IEREMIAS.* / *817*): col. 0: rows 1598–1633 (16:13 *stris ignotam* –
  16:21 *meum nomen esse Ioua.*), a rule, *CAPVT XVII.* (`\c 17`, row 1634) and its summary (*Iudæorum noxæ permanentes.
  Hinc excidia impendentia. Ab hominibus vana spes. Cordis natura latens. Contra insectatores. Ad vatem Ioua. Sabbati
  cultus.*, not in the vote), then rows 1635–1640 (17:1 *IVdæorum* – 17:2 *… et frondentes arboribus*). Col. 1: rows
  1643–1687 (17:2 *lucos* – 17:16 *… neque sæuam diem cupio:*), the catchword *tute* (row 1688, vote *rute*). Footnotes
  *a)–d)* in two lines (vote rows 1641–1642, labelled 891/0/99–100, and 1689 *() fieri-*, labelled 891/1/98: one row
  per note, moved after col. 1, *b)* added). Signature *Fff* (not in the vote; written with the catchword as `% Fff
  tute` in row 1688, as reader 04's `% Eee 5 peruer.`). Col. 0's numerals in the gutter: lost (one fragment beside
  17:2); col. 1's (right) all legible.

**Joined columns**: vote rows 1629–1631 (labelled 891/0/66–68) each held a col.-0 line and the col.-1 line beside it
(*minem ne sibi facere deos, qui dii* + *quod non peperit, talis est, qui di-*; *non sint? Itaque … me-* + *uitias non
iure comparat, eas me-*; *am manum … osten-* + *dia relicturus ætate, et ad extre-*). Split: the col.-0 halves kept in
1629–1631, the col.-1 halves added as `+ 891 1 66–68` between rows 1673 and 1674. Otherwise the vote's leaf/column
labels match the pages.

### Verse numbers

Where the numerals show (889 col. 1, 890 col. 0, 891 col. 1) they stand on the line where the verse begins, each
start after a stop and a wider space. The vote's numbers were wrong or missing almost everywhere (ch. 14 `#2 xoque`,
`#3 Agnoscimus`; ch. 15 `#2 etiamsi`, `#5 sit`, `#7 Hei` … `#15 Non ego`, each one verse off from 7 on; ch. 16 `#2
Sed ita`, `#3 litas` … `#11 vt me`; ch. 17 `#2 ve-`, `#3 vosque` … `#10 O Israelitarum`); every `#N` placed again.

- **Ch. 14** (from 14:14; 889 col. 0, numerals in the gutter, none visible): **15** *Itaque sic* (1414), **16** *et
  homines* (1419, inside the line after *conficientur,*), **17** *Dices* (1425), **18** *Si rus* (1430), **19** *Iu-/
  dæamne* (1433), **20** *Agnoscimus* (1439), **21** *Ne detestare* (1442), **22** *Numquid* (1446). Placed by sense at
  the KJV's starts; 1750's margins (not line-for-line here) agree for 20 (*Agnoscimus*) and 22 (*Numquid*). = KJV
  14:14–22.
- **Ch. 15** (22 verses in 1738, 21 in the KJV): **1** *AT Ioua* (1458, drop capital), **2** *Quod si* (1462), **3**
  *in eosque* (1466), **4** *efficiamque* (1471, *efficiam-/que*), **5** *Quis enim* (1475), **6** *Tu relicto* (1478),
  **7** *et eos ventilabro* (1481, the last word of the line), **8** *Efficiam* (1485), **9** *Interit* (1490), **10**
  *Hei mihi* (1494), **11** *Enimuero* (1499), **12** *Scilicet* (1502), **13** *Vestras* (1504), **14** *vosque* (1508),
  **15** *Tu rem nosti* (1511), **16** *No-/li me* (1514), **17** *Inuenta* (1517), **18** *Non ego* (1521), **19** *Cur
  in dolore* (1524), **20** *Ergo sic* (1528), **21** *efficiamque* (1533), **22** *quippe* (1536). All legible.
  **Against the KJV:** 1–15 = KJV 1–15a; **1738's 16** (*Noli me tua lentitudine tollere: cognosce, me tua caussa ferre
  ignominiam.*) is the second half of KJV 15 ("take me not away in thy longsuffering: know that for thy sake I have
  suffered rebuke"); 1738's 17–22 = KJV 16–21. The *16* clearly beside *meis insectatoribus vlciscaris. No-* (890 col.
  0; the *17* beside *niam. Inuenta*).
- **Ch. 16** (21 verses, as the KJV): **1** *ITem* (1542, drop capital; numeral *1* beside it), **2** *vxorem* (1543,
  numeral beside *his verbis:*), **3** *Sic enim* (1545), then 890 col. 1, numerals cut by the scan: **4** *tristi
  morte* (1549), **5** *Nam sic dicit* (1554), **6** *morienturque* (1560), **7** *neque panis* (1564), **8** *Igitur*
  (1568), **9** *Sic enim* (1571), **10** *Quum autem* (1577), **11** *dices eis* (1583), **12** *et ecce* (1588),
  **13** *Itaque exigam* (1592), placed by sense at the KJV's starts (1750's margins legible for 10 and 13, at the same
  places); then 891 col. 0, gutter: **14** *Ergo futurum* (1600), **15** *Sed ita* (1604), **16** *Ego multis* (1609),
  **17** *Verumtamen* (1614), **18** *pensabo* (1618), **19** *O Ioua* (1623), **20** *Ho-/minem* (1628), **21** *Itaque
  ego* (1630), by sense and 1750's margins (14, 15, 16, 18, 19, 21 legible there at the same places). = KJV 16:1–21.
- **Ch. 17** (from 17:1): **1** *IVdæorum* (1635, drop capital), **2** *qui quantum* (1639; a fragment in the gutter),
  **3** *Meus mons* (1644, numeral beside the line), **4** *vosque istinc* (1648), **5** *Sic dicit* (1653, *Sic di-/
  cit*), **6** *Hic incultæ* (1657), **7** *Fe-/lix* (1660), **8** *Is arboris* (1662), **9** *Quum* (1667), **10** *Ego
  Ioua* (1670), **11** *Qualis perdix* (1673), **12** *Gloriosum* (1674), **13** *O Israelitarum* (1676), **14** *Sana
  me* (1681), **15** *\*Atqui* (1685). **Against the KJV:** 1–13 = KJV 1–13; **1738's 14** runs on through *Illi quidem
  sic ex me quærunt: vbi est Iouæ prædictio? eueniat sane.* (KJV 15); the *15* stands beside the line *prædictio?
  eueniat sane. \*Atqui* (1750 the same), so **1738's 15 = KJV 16** (*Atqui non ego …*). The vote's next leaf (892,
  reader 07) shows *16* beside *Ne mihi sis* (KJV 17), confirming the offset. 17:16 runs on to 892.

### Letters lost in the gutter or to the scan

- **889 col. 0** (gutter, left): the first letter or two of rows 1428 *c|alamitate*, 1429 *p|opuli*, 1430 *S|i*, 1431
  *b|em*, 1432 *t|es*, 1433 *g|notam*, 1434 *d|æamne*, 1435 *n|em*, 1436 *v|t*, 1437 *r|antes*, 1438 *p|roque*, 1439
  *p|ore*, 1440 *o| Ioua*, 1441 *a|uitam*, 1442 *m|us*, 1443 *m|inis*, 1444 *l|ium*, 1445 *ti|bi*, 1446 *s|oluas*, 1447
  *r|um*, 1448 *plu-/|ant*, 1449 *im-/b|res*, 1450 *st|er*, 1451 *re| spem*, faint or lost; written in full (the words
  are sure by the hyphenation and sense; 1750 agrees).
- **890 col. 1** (scan cut, right): the line ends of rows 1563 *lugebun[-]*, 1564 *distri[-]*, 1566 *po[-]*, 1567
  *i[n]*, 1568 *Igi[-]*, 1569 *n[e]*, 1570 *su[-]*, 1571 *Si[c]*, 1572 *Deu[s]*, 1573 *videnti[-]*, 1574 *efficiam[,]*,
  1575 *au[t]*, 1576 *audia[-]*, 1577 *illi[s]*, 1578 *interro[-]*, 1579 *Io[-]*, 1580 *decreueri[t,]*, 1581 *au[t]*,
  1582 *De[-]*, 1583 *quo[-]*, 1585 *secu[ti]*, 1586 *mequ[e]*, 1587 *serua[-]*, 1588 *vestro[-]*, 1589
  *s[ui]*, 1590 *improbita[ti]*, 1591 *obediati[s.]*, 1592 *i[n]*, 1593 *ve[-]*. Supplied from the sense and 1750,
  which is line-for-line here; **the commas after 1574 *efficiam* and 1580 *decreuerit* are 1750's, not seen** (please
  look if another scan exists). Catchword row 1594: only *stri* shows at the cut edge; 891 begins *stris ignotam*, so it
  may be *stris*: written `% stri` as seen.
- **891 col. 0** (gutter): first letters faint or lost in rows 1622 *q|ue*, 1623 *r|epleuerint*, 1624 *t|ia*, 1625
  *a|duerso*, 1626 *g|entes*, 1627 *e|t*, 1628 *i|ores*, 1629 *m|inem*, 1630 *n|on*, 1631 *a|m*, 1632 *d|am*, 1633
  *m|eum*, 1638 *d|is*, 1639 *q|ui*, 1640 *l|unt*; written in full (1750 agrees).
- Footnote letters: 889's first note (*vanis diis.*) and 891's first (*foedis suis diis.*) have their letters in the
  gutter: *k)* and *a)* from their calls (italic *k* in row 1447, italic *a* in row 1620) and the sequence.

### Misprints and odd forms kept as printed

- **Two notes *a)*** on facing leaves: 890's last note is *a)* (call in row 1555, an italic *a* before *parentalium*,
  6–7×; after *u) x) y) z)*), and 891's notes run *a) b) c) d)* (call *a* in row 1620 before *flagitiorum*, 6×). The
  letter sequence restarts twice; both written as printed.
- Row 1555 ***Ioua.:*** (16:5 *Nam sic dicit / Ioua.: ne domum*): a round point at the foot of the *a* (8×; other
  *Ioua*'s on the column have none), then the colon; and a faint stroke over the *a*, lighter than type (not written).
  Written *Ioua.:* as the vote read it; 1750 *Ioua:*. Please look.
- Row 1639 ***suas filios suos*** (17:2 *qui quantum suas filios suos recolunt aras*): printed so (2.5–3×); 1750 *suos
  filios suas* (the sense: "as much as their sons, they cherish their altars"). A transposition; kept.
- Row 1514 ***insectatoribus***: the *i* sunk below the line (its stem reaching below the baseline, its dot lower than
  its neighbours'; 4×), not a *j*.
- Row 1422 *sepultore* (1750 the same). Row 1488 *meridie* (no accent, 5×). Row 1492 *pudet eam* (set tight;
  space written). Row 1529 *reconciliabo te* (set tight; space written).
- **f / ſ** (by the crossbar, compared with sure letters on the same line): 1411 ***falsas*** (f then ſ: *falſas*,
  4×); 1439 ***sit pernicies*** (ſ, nub on the left only, 4×; vote and 1750 OCR *fit*); 1660 ***salsa terra*** (both ſ,
  4×; vote *falsa*; note *c) sterili.* glosses it); 1669 ***sit cor*** (ſ, 4×); 1675 ***solium*** (ſ at 12×, beside
  *futurus*'s crossed f and *sublimitatis*'s ſ; at 5× it looked like an f; vote *folium*). 1627 *falsa possedere*
  (f, crossed).
- Commas with no space after them, kept: 1410 *tes,(inquit mihi,)non missione,non*, 1430 *cæsos:sin* (colon), 1440
  *Ioua,impietatem nostram,culpam*, 1480 *manum,teque*, 1494 *mea,quæ*, 1506 *exponam,nullum*, 1601 *est,(inquit*,
  1620 *tum,qui*, 1659 *sentit,sed,*, 1666 *foliis,secura*.
- Hyphens printed as a raised point: 1423 *eos-* (a mid-height point, 4×; *eos-/que*), 1426 *lacri-*.
- Stops read at 3–4×: 1462 *dixerint:* (colon); 1475 *Hierosolymis.* (a round point with a small hook: full stop);
  1491 *exhalat:*; 1651 *ignota:*; footnote *s) … Vide finem capitis.* (a point with a short tail; taken as a full stop);
  note *u) … differendo,* (comma).
- Vote rows rebuilt from the page (garbled or lost words): e.g. 1412–1413, 1422–1423, 1430–1451, 1458, 1466,
  1478–1504, 1506, 1508, 1511, 1514–1516, 1524–1531, 1542–1548, 1555, 1563–1594, 1598–1640, 1660, 1668, 1674–1689.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked; 889 col. 0's and 891 col. 0's edges in the
gutter, but no line there starts visibly short). Drop capitals: row 1458 ***AT Ioua*** (15:1; A over three lines, then a
capital *T*), row 1542 ***ITem*** (16:1; I over three lines), row 1635 ***IVdæorum*** (17:1; I over three lines, then a
capital *V*, the rest lower case).

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **k)** (889; call in col. 0, row 1447, before ***vanitatibus*** (*in ceterarum gentium vanitatibus*), 14:22): `% k)
  vanis diis.` Letter in the gutter. Vote row 1455 (which held *k)–o)*'s first line), moved to `889 1 900`.
- **l)** (889; col. 1, row 1459, before ***staret*** (*coram me staret Moses*), 15:1): `% l) pro eis oraret.` Added.
- **m)** (889; row 1478, before ***petere*** (*quis tibi pacem petere adgrediatur?*), 15:5): `% m) salutem.` Added.
- **n)** (889; row 1481, before ***temperando*** (*teque corrumpam, temperando defessus*), 15:6): `% n) a pœnis me
  continendo.` Added.
- **o)** (889; row 1487, before ***matrem*** (*adducam eis in matrem sobolis vastatorem*), 15:8): `% o)
  Hierosolymam.` (*Hie-/rosolymam.* across two lines). Added.
- **p)** (889; row 1490, before ***septipara*** (*Interit septipara*), 15:9): `% p) fecunda.` Vote row 1456, moved.
- **q)** (889; row 1491, before ***sol*** (*occidit sol eius de die*), 15:9): `% q) lætæ res.` Added.
- **r)** (889; row 1497, before ***quum*** (*qui quum neque creditor sim*), 15:10): `% r) quum sim a litibus alienus.`
  Added.
- **s)** (889; row 1502, before ***Scilicet*** (15:12)): `% s) Quum te ferreum æneumque fecerim, tibi noceri non
  potest. Vide finem capitis.` Vote row 1457 (its second half; the start *Quum* was in 1456), moved.
- **t)** (889; row 1503, before ***septemtrionale*** (*ferrum rodetur septemtrionale*), 15:12): `% t) quod ex
  septemtrione importatur, hoc est durissimum.` Not in the vote: added.
- **u)** (890; col. 0, row 1515, before ***tua lentitudine*** (*Noli me tua lentitudine tollere*), 1738's 15:16): `%
  u) hostium pœnas differendo, qui mihi perniciem moliuntur.` Letter blotted; *u* by the sequence. Vote row 1595.
- **x)** (890; row 1527, before ***tu mihi*** (*dum tu mihi, sicut infidelis aqua*), 1738's 15:19): `% x) speratum a
  te auxilium non adipiscor, vt si quis speratam in fonte aquam non inueniat.` Added.
- **y)** (890; row 1529, before ***adparituram*** (*reconciliabo te, adpari-/turum mihi*), 1738's 15:20): `% y)
  ministraturum.` (*min…* at the line's end, cut by the scan, *straturum.* on the next line; *mini-* supplied). Vote
  row 1596.
- **z)** (890; row 1530, before ***pretiosum*** (*et si pretiosum a vili discernes*), 15:20): `% z) prudens eris.` Vote
  row 1597 (which also held *a)*).
- **a)** (890; col. 1, row 1555, before ***parentalium*** (*ne domum parentalium ingredere*), 16:5): `% a) in qua fiunt
  parentalia, hoc est funebre conuiuium.` (*co-* cut at the scan's edge, *uiuium.* on the next line). Added.
- **a)** (891; col. 0, row 1620, before ***flagitiorum*** (*qui flagitiorum suorum cadauere*), 16:18): `% a) foedis
  suis diis.` (*o e* separate). Vote row 1641, moved to `891 1 900`.
- **b)** (891; row 1639, before ***quantum*** (*qui quantum suas filios suos recolunt aras*), 17:2): `% b) non minus
  amant aras, quam solent amari liberi.` Split from row 1641: added.
- **c)** (891; col. 1, row 1660, before ***salsa*** (*in siluestri salsa terra*), 17:6): `% c) sterili.` (*steri-* at
  the end of the first foot line, *li.* opening the second). Vote row 1689 (*() fieri-*), moved.
- **d)** (891; row 1679, before ***inscribentur*** (*et defectores inscribentur terræ*), 17:13): `% d) in terram
  redibunt, hoc est, morientur.` Vote row 1642, moved.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 889 col. 1, row 1504 ***\*Vestras*** (15:13; the words of 15:13–14 recur
  at 17:3–4, and note *s)* says *Vide finem capitis*); 890 col. 1, row 1564 ***\*neque panis*** (16:7); 891 col. 1,
  row 1685 ***\*Atqui*** (1738's 17:15 = KJV 17:16).

### Rows lost, added, removed

- **Removed (2)**: 1453 (*DtM,*) and 1454 (*clementia»i prominent.*), the last line of *CAPVT XV.*'s italic summary
  (*… Deus, clementiam promittens.*). No running head or *CAPVT* line was in the vote on these leaves.
- **Added (13)**: notes `+ 889 1 901–904, 906, 907, 909` (*l) m) n) o) q) r) t)*); `+ 890 1 901, 904` (*x)*, the
  second *a)*); `+ 891 1 901` (*b)*); the col.-1 halves split from 1629–1631, `+ 891 1 66–68`.
- **Moved / relabelled** (for `merge.py`'s `MOVED`): 1455 → `889 1 900` (*k)*), 1456 → `889 1 905` (*p)*), 1457 →
  `889 1 908` (*s)*), 1505 → `889 1 910` (catchword *cultates*), 1595–1597 → `890 1 900, 902, 903` (*u) y) z)*), 1594
  → `890 1 905` (catchword, after the notes), 1641 → `891 1 900` (*a)*), 1689 → `891 1 902` (*c)*), 1642 → `891 1 903`
  (*d)*), 1688 → `891 1 904` (`% Fff tute`). `merge.py` flags 1455, 1456, 1457, 1594, 1641, 1642, 1688 as out of order:
  they need adding to `MOVED`.
- No text line lost: each column's lines counted against the page (889 col. 0 42, col. 1 47; 890 col. 0 35 + 5, col.
  1 47; 891 col. 0 36 + 6, col. 1 48). Words lost inside a line: none beyond the garbles.
- Chapters: `\c 15` (1452), `\c 16` (1541), `\c 17` (1634) each where the page's *CAPVT* stands.

### Wording doubts (1738 against 1750)

1. **17:2 (row 1639)** 1738 *suas filios suos*, 1750 *suos filios suas*: a transposition in 1738; kept.
2. **15:13 (row 1506)** 1738 *prædæ exponam,nullum ob pretium*; 1750 the same (*exponam*): the vote's *praedae praedae*
   was its OCR.
3. **16:5 (row 1555)** 1738 *Ioua.:* (a stray point), 1750 *Ioua:*.
4. **14:19 (row 1439)** 1738 *sit pernicies* (ſ); 1750 OCR *fit* (its OCR does not tell ſ from f).
5. Stops only: 15:6 *me, (inquit Ioua,)* / 1750 *me (inquit Ioua)*; 15:10 *mea,quæ*; 16:5 *hominibus, (inquit Ioua,)* /
   1750 without the commas; 16:5 *ito, ne-/ue* / 1750 *ito;*; 16:11 *relicto me (inquit Ioua,)* / 1750 *(inquit
   Ioua)*; 17:14 *saluus ero; tu* / 1750 the same.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 14:14b–22, 15:1–21, 16:1–21 and 17:1–16a is present in my reading
(KJV 15:15b as 1738's 15:16; KJV 17:15 inside 1738's 17:14). The vote's losses restored: 889 col. 0's gutter letters
and 890 col. 1's line ends (above); 15:13 *exponam* (the vote *praedae praedae*); 16:13 *noctesque* (1599, the vote
*I seruiatis*); 17:11 *quod non peperit … ad extre-* (the col.-1 lines joined into 1629–1631). 17:16 runs on to 892
(*tute scis …*).

### Uncertain readings for Claude to check on the page

1. **Row 1555 *Ioua.:*** (890 col. 1, about x 1040, y 525): the point at the foot of the *a* (and a faint stroke over
   it).
2. **Rows 1574 *efficiam,* and 1580 *decreuerit,*** (890 col. 1, right edge): the commas are beyond the scan's cut,
   taken from 1750; and catchword 1594 *stri* (or *stris*).
3. **Row 1675 *solium*** (891 col. 1, x 780, y 1810): ſ at 12× (no crossbar right of the stem), though it looks like f
   at 5×; and 1439 *sit pernicies* (889 col. 0, x 120, y 1510), ſ at 4×.
4. **1738's verses against the KJV**: 15:16 (*Noli me …*, = KJV 15b) and 17:15 at *Atqui* (= KJV 16); both by legible
   numerals.
5. **Numerals placed by sense**: 14:15–22 (889 col. 0, gutter, no fragment; *16* inside row 1419 at *et homines*);
   16:4–13 (890 col. 1, scan cut); 16:14–21 (891 col. 0, gutter; 1750's margins agree).
6. **The two *a)* notes** (890 and 891).

### Summary

291 rows written: 278 of the vote's 280 rows in my range, plus 13 added. 242 rows changed from the vote (text or place,
the moved `%` rows included). 2 removed (1453–1454: the end of ch. 15's summary). 13 added (10 footnotes: *l) m) n)
o) q) r) t)* on 889, *x)* and *a)* on 890, *b)* on 891; 3 col.-1 lines split from 1629–1631; no catchword or chapter
row needed adding). Chapters `\c 15`, `\c 16`, `\c 17` right where the page's *CAPVT* stands.

## Reader-07


Every row was read on the whole page images (`1738-page-0892/0893/0894.jpg`): first at 0.45× for the layout, then
each column in bands of eight to nine lines at 1.2–1.3×, and doubtful letters, stops, footnote calls and letters,
f/ſ and the margin numerals at 4–8× (line boxes from `archive.line_box`). The reading sheets were not needed. 1750
(`sources/archive/1750/text.txt` lines 115375–115790) is line-for-line with 1738 on 892 and through 18:23 on 893,
its margin numerals standing beside the same lines; from chapter 19 its breaks differ. I used it for wording and,
on 892 col. 1, for the lines of the numerals the scan cuts. Wikisource has none of my range. The doubts file has no
place on these leaves.

The foot of 891 (reader 06) ends col. 1 with *… neque sæuam diem cupio:* and the catchword *tute* (reader 06's
`% Fff tute`); 891's notes *a)–d)* end on 891. Nothing runs over onto 892. Row 1690 (*tute scis, quod ego pronuntio,
id*) continues 1738's 17:15 (reader 06's *Atqui*, = KJV 16); no numeral beside it.

### Leaves and what is on them

- **892** (p. 818, verso; running head *818* / *IEREMIAS.* / *Cap. 17. 18.*, not in the vote): col. 0: rows
  1690–1739 (17:15 *tute scis* – 17:27 *… ingrediendo: incen-*). Col. 1: rows 1741–1742 (17:27 *dam igne … inexstinctus.*),
  a rule, *CAPVT XVIII.* (`\c 18`, row 1743) and its italic summary (*Ad vatem Iouana verba de vase fictili. Iouana
  clementia. Ad Iudæos Iouæ mandata. Israelitarum scelera, calamitates prædictæ.*, not in the vote), then rows
  1744–1784 (18:1 *Sermo qui ad Ieremiam habitus est / a Ioua his verbis.* – 18:13 *… ecquis talia audi-*), then the
  catchword ***uerit,*** (not in the vote: added `+ 892 1 901`). Footnote *e)* in one line under col. 0 (vote row 1740,
  labelled 892/0/54, garbled): moved after col. 1 as `892 1 900`. No signature. Col. 0's numerals (left, outer edge)
  all legible. **The scan cuts col. 1's right margin**: only fragments of 6–13 show; the text's line ends are whole
  (only *qui*, row 1741, shaved but legible).
- **893** (p. 819, recto; running head *Cap. 18. 19.* / *IEREMIAS.* / *819*, vote row 1785, removed): col. 0: rows
  1786–1829 (18:13 *uerit, quam improbe* – 18:23 *ita tractabis.*), a rule, *CAPVT XIX.* (`\c 19`, row 1830) and its
  summary (*Ad vatem Ioua de testacea fidelia. Damna Iudæis impendentia. Idololatria Iudæorum. Fideliæ collisio. In
  Hierosolymam Iouanæ minæ.*, not in the vote). Col. 1: rows 1832–1881 (19:1 *SIc mandauit* – 19:12 *… loco. Sic
  ego*). Then the signature and catchword ***Fff 2*** … ***isti*** on one line (vote row 1882, `Fff» m`) and below it,
  across the page foot, footnotes *f) g)* in one line (vote row 1831, labelled 893/0/55 with a stray `#1`): split into
  two `%` rows (`893 1 900`, `+ 893 1 901`) and the catchword row after them (`893 1 902`, `% Fff 2 isti`), in the
  brief's order although the page sets the signature line above the notes. **Col. 0's numerals are in the gutter**:
  fragments of 14, 15, 16, 17, 21, 22, 23 (the second digit, or the whole of a *2*); none of 18, 19, 20. The gutter
  also takes the first letter of rows 1824–1829 (below). Col. 1's numerals (right, outer edge) all legible.
- **894** (p. 820, verso; running head *820* / *IEREMIAS.* / *Cap. 19. 20.*, not in the vote): col. 0: rows
  1883–1902 (19:12 *isti loco faciam* – 19:15 *perarent.*), a rule, *CAPVT XX.* (`\c 20`, row 1903) and its summary
  (*Verberatus a pontifice vates, in vincula coniectus. Ad eum vates productus. Vaticinium contra Iudæos. Canendæ Iouæ
  laudes. Vatis gemitus.*, not in the vote), then rows 1904–1926 (20:1 *HAs res* – 20:5 *… Iudææ faculta-*). Col. 1:
  rows 1927–1976 (20:5 *tes hostibus* – 20:17 *… sepulcrum, et*), then the catchword ***eius*** (not in the vote:
  added `+ 894 1 902`). Footnotes *h) i)* in one line across the page foot, not in the vote: added `+ 894 1 900–901`.
  No signature. Col. 0's numerals (left) legible; col. 1's (right) cut by the scan to their first digit or a fragment.

No columns run together on these leaves; the vote's leaf/column labels match the pages (save the footnote rows,
labelled col. 0).

### Verse numbers

The vote had only a few `#N`, mostly wrong (17:11–16 for 1738's 20–26, ch. 18 `#1`–`#3`, ch. 19 `#1`–`#10`
misplaced, ch. 20 `#1`–`#7` misplaced): every `#N` was placed again. On these leaves the start within a line is
usually marked by a **wider space** (17:21 *feratis,   neue*, 17:22 *obediuerunt,   neque*, 17:25 *Hierosolymitani,
habitabi-*, 17:26 *meridie,   qui victimas* among tight *victimas,qui*; 19:2 *senatoribus,   exito*, 19:3 *dicito:
audite*, 19:9 *sibilet,   et eos*, 19:11 *dices:   sic dicit*, 20:14 *tium:   infelix*), and I followed it.

- **Ch. 17** (from 1738's 16; 892 col. 0, all legible): **16** *Ne mihi sis* (1691), **17** *Frustrentur* (1693),
  **18** *Sic mihi dixit* (1697), **19** *audite* (1702), **20** *Sic dicit Ioua* (1706), **21** *neue onera* (1709),
  **22** *neque aurem* (1714), **23** *Quod si* (1717), **24** *ingredientur* (1722), **25** *habitabiturque* (1727),
  **26** *qui victimas* (1732), **27** *Sin autem* (1735). 1750 has the same numerals beside the same lines.
  **Against the KJV:** 1738 is one behind from its 15 (reader 06: *Atqui* = KJV 16): **16 = KJV 17**, 17 = 18, 18 =
  19, **19 = KJV 20 from *Hear ye*** (the KJV's *And say unto them* = *atque eis ita dicito:*, the end of 1738's 18;
  the numeral stands beside *eis ita dicito: audite*), 20 = 21, 21 = 22, **22 = KJV 23 from *neither inclined their
  ear*** (*qui sane non obediuerunt,* in 1738's 21), 23 = 24, **24 = KJV 25a**, **25 = KJV 25b–26a** (*habitabiturque
  hæc vrbs …* and *venientque … meridie,*), **26 = KJV 26b** (*qui victimas …*), **27 = KJV 27**. Chapter 17 has 27
  verses in both.
- **Ch. 18** (23 verses, = KJV): **1** *Sermo* (1744, the superscription: *Sermo qui ad Ieremiam habitus est*
  full width, *a Ioua his verbis.* centred), **2** *AGe* (1746, drop capital), **3** *Igitur* (1748), **4** *Quumque*
  (1751), **5** *Tum mecum* (1754), **6** *scilicet ego* (1755), **7** *Verbi gratia* (1760), **8** *si ea gens*
  (1763), **9** *Rursum* (1766), **10** *si me offenderit* (1769), **11** *Quapropter* (1772), **12** *Minime vero*
  (1779), **13** *Itaque* (1783) (892 col. 1: 1–5 wholly cut, placed as 1750's numerals and the sense; 6–13 by the
  fragments at the cut edge, each on 1750's line); **14** *Niuemne* (1787), **15** *Atqui* (1790), **16** *vt in
  vastitatem* (1794), **17** *Eos ego* (1797), **18** *Illi vero* (1800), **19** *At-/tende* (1806), **20** *Itane*
  (1808), **21** *Ergo* (1813), **22** *audiatur* (1818), **23** *Tu vero* (1823) (893 col. 0: 14–17 and 21–23 by
  fragments in the gutter, 18–20 lost, placed by sense at the KJV's starts and 1750's numerals).
- **Ch. 19** (15 verses; 893 col. 1 and 894 col. 0, legible): **1** *SIc* (1832, drop capital), **2** *exito* (1835),
  **3** *audite* (1839), **4** *quoniam* (1845), **5** *eumque locum* (1849), **6** *Itaque tempus* (1855), **7**
  *Rescindamque* (1859), **8** *Redigamque* (1865), **9** *et eos* (1869), **10** *Franges* (1874), **11** *sic dicit
  armi-/potens* (1876), **12** *Sic ego* (1881), **13** *ita vt sint* (1885), **14** *Reuersus* (1891), **15** *sic
  dicit ar-/mipotens* (1895).
  **The numeral 6 stands one line high**, beside *mandaui, neque mihi venit in* (1854; 2.5×), with *mentem.   Itaque*
  on the next line; nothing in 1854 can begin a verse (it ends KJV 5), so I put 6 at *Itaque* (KJV 6). Please look.
  **Against the KJV:** 3 = KJV 3 from *Hear ye* (*atque ita dicito:* in 1738's 2); **5 = KJV 4b–5** (*eumque locum
  sanguine repleuerunt innocentum* is KJV 4's last clause); 11 = KJV 11 from *Thus saith* (*et eis ita dices:* in
  1738's 10); otherwise = KJV.
- **Ch. 20** (from 20:1 to 17; 18 is on 895): **1** *HAs* (1904, drop capital), **2** *Ieremiam vatem* (1908),
  **3** *Deinde* (1912), **4** *Etenim* (1916), **5** *et omnes* (1924) (894 col. 0: the numerals stand half a line
  high or low, between two lines: 3 between *dum Iouæ ædem. Deinde* and *ridie*, 4 between *Omniterrium. Etenim* and
  *Ioua:*, 5 between *et omnes istius* and *labore*; each start placed after the stop on the upper line, at the
  KJV's start); col. 1 (fragments): **6** *Tu* (1929), **7** *Decepisti* (1935), **8** *Nam* (1938), **9** *Sin*
  (1941), **10** *Ete-/nim* (1946), **11** *At Ioua* (1954), **12** *O armi-* (1959), **13** *Canite* (1963), **14**
  *infelix meus* (1966), **15** *Infelix homo* (1968), **16** *Sit* (1970), **17** *quod* (1974). **The fragment of
  10 stands one line high**, beside *meis conclusus artubus, quem la-* (1945), as 19:6's; *quem laborans continere
  nequeam* ends KJV 9, so I put 10 at *Etenim* (KJV 10). Please look. 1–17 = KJV.

### Letters lost to the scan or the gutter

- 893 col. 0, gutter: the first letter of rows 1824 *eorum* (half the *e*), 1825 *sti* (the ſ's top only), 1826
  *eorum*, 1827 *oblitterato* (half the *o*), 1828 *dum* (the *d*'s bowl lost), 1829 *ita* (the *i*): written whole
  from what shows, 1750 (*eorum*, *sti*, *eorum*, *oblitterato*, *dum*, *ita*) and the sense. Note *f)*'s letter is
  lost in the gutter (only its parenthesis shows): *f* by the call (row 1789) and the sequence (*e)* on 892, *g)*
  beside it).
- 892 col. 1 and 894 col. 1: only the margin numerals cut (and 1741 *qui*'s *i* shaved).

### Misprints and odd forms kept as printed

- Row 1783 ***dìcit*** (18:13 *Itaque sic dìcit Ioua*): the first *i* carries a short slanting stroke from upper left
  to lower right, a grave accent, where the second *i* has a round dot (8×). A wrong sort; 1750 *dicit*. Kept as
  printed; please look.
- Row 1860 ***Hierosolimytanorum*** (19:7): *-limy-* for *-lymi-*, clear at 4×; 1750 *Hierosolymitanorum*. A
  misprint, kept.
- Row 1922 ***radam*** (20:4 *babylonio regi in manum radam*): no *t*; a wider space before the word where it fell out
  (4×); 1750 *tradam*. A misprint, kept.
- Row 1752 *facie-*: the hyphen is a heavy slanting dash that looks like a comma at 1×; a hyphen at 4×.
- Row 1709 *ex æ-/dibus*: *ex* and *æ* separate; the hyphen at mid-height (4×).
- Lower case as printed: 1757, 1760 *domus israelitica*; 1921 *babylonio regi*; 1910 *portam beniamiti-/cam*.
- Spelling as printed: 1834 *adsumtis*; 1864 *aeriis* (a and e separate, 4×); 1953 *pœnas* (œ, 4×); 1890 *cælestibus*;
  1905, 1915, 1930 *Phassur*, *Phassurem*, *Phassur* (ſs); 1767, 1963 *caussa*, *caussam*; 1880 *Topheto*, 1885
  *Tophethi*, 1887 *Topheti*, 1892 *Tophetho*, 1857 *Tophet*.
- **f / ſ**: 1746 *fi-/guli* (f), 1744 *Sermo*, 1746 *descende* (ſ); 1798 *profligabo* f; 1791 *suffiunt*, 1846
  *suffien-*, 1889 *suffiuerunt* (ſ then ff).
- Commas with no space after them, kept: 1701 *Hierosolymæ,atque*; 1718 *obediueritis,(inquit Ioua,)*; 1732
  *locis,et* and *victimas,qui*; 1733 *sacrificia,qui*; 1763 *fuero,sese*; 1825 *crimini,neue*; 1867
  *solitudinem,ita vt,quicumque*; 1967 *dies,quo* (4×). Row 1701 *portisHierosolymæ* is set tight: written with the
  space.
- Stops read at 4–5×: 892 note *e) … regnum.* (a round point on the line with a hairline hook); 1934 *es.* (a point
  on the line); note *h) … capit,15.*: a comma after *capit* (tail below the line), a raised point after *15*,
  written as a full stop. 1716 *cem, ne* and 1817 *tant, et*: a thin space after the comma (kept with the space).
- Spaces inside the parenthesis (1950 *( inquiunt omnes, …*) are the compositor's and were dropped.
- Vote rows rebuilt from the page (garbled or lost words): most rows; notably 1709 *ex æ-* (vote *exac-*), 1710
  *efferatis* (vote *efferetis*), 1722 *vllum* (vote *ilum*), 1746–1748 (*fi-/guli … di-/cta*), 1790 *aquam?*, 1797
  *stupefactus* (vote *stupefactis*), 1800–1801, 1805, 1813, 1818–1828 (the gutter), 1895, 1904–1906 (the drop
  capital), 1922, 1965 ***peris vitam liberet*** (the vote lost *vitam*), 1966 *meus* (vote *mens*), 1973 *que et
  clamorem* (vote *et i clamorem*: the call).

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). 18:1 (rows 1744–1745) is set as a
superscription: the first line full width, *a Ioua his verbis.* centred. Drop capitals: row 1746 ***AGe*** (18:2; A
over three lines, rows 1746–1748 beside it), row 1832 ***SIc*** (19:1; S over three lines), row 1904 ***HAs*** (20:1;
H over three lines).

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text.

- **e)** (892; call in col. 0, row 1722, before ***ingredientur*** (*vllum opus faciatis: ingredientur*), 1738's 17:24
  = KJV 25): `% e) salua manebit vrbs et regnum.` Vote row 1740 (892/0/54) → `892 1 900`.
- **f)** (893; call in col. 0, row 1789, before ***recentem*** (*aut omitti recentem gelidam manantem aquam?*), 18:14):
  `% f) iugem.` (the letter lost in the gutter; *iugem* clear at 5×: the second letter a *u*). Vote row 1831 → `893 1
  900`.
- **g)** (893; call in col. 0, row 1805, before ***est nobis feriendus*** (*est nobis feriendus in lingua*), 18:18):
  `% g) hoc est, eum occidamus, vt loqui desinat.` Split from row 1831: `+ 893 1 901`.
- **h)** (894; call in col. 1, row 1935, before ***Decepisti*** (*Decepisti me, Ioua*), 20:7): `% h) vide not.
  capit,15. paullo ante finem.` Not in the vote: added `+ 894 1 900`.
- **i)** (894; call in col. 1, row 1973, before ***clamorem*** (*audiatque et clamorem mane*), 20:16): `% i) scilicet
  pereuntium.` Not in the vote: added `+ 894 1 901`.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 892 col. 1, row 1760 ***\*Verbi*** (18:7 *domus israelitica. \*Verbi
  gratia:*); 893 col. 0, row 1787 ***\*Niuemne*** (18:14 *Israel. \*Niuemne relinqui*), row 1802 ***\*neque*** (18:18
  *nam \*neque sacerdoti lex*).

### Rows lost, added, removed

- **Removed (1)**: running head 1785 (893/0/2, `ItKtMlflJ,`).
- **Added (5)**: `+ 892 1 901` catchword *uerit,*; `+ 893 1 901` note *g)* (split from 1831); `+ 894 1 900–901` notes
  *h) i)*; `+ 894 1 902` catchword *eius*.
- **Moved / relabelled (3)**: 1740 → `892 1 900` (note *e)*); 1831 → `893 1 900` (note *f)*); 1882 → `893 1 902` (`%
  Fff 2 isti`, signature and catchword).
- No text line lost: each column's lines counted against the page (892 col. 0 50, col. 1 2 + 41; 893 col. 0 44, col.
  1 50; 894 col. 0 20 + 23, col. 1 50). Word lost inside a line and restored: 1965 *vitam*.
- Chapters: `\c 18` (1743, 892 col. 1), `\c 19` (1830, the foot of 893 col. 0, its text at the head of col. 1) and `\c
  20` (1903, 894 col. 0) each stand where the page's *CAPVT* stands: kept. No summary line was left in the vote as a
  text row on these leaves.

### Wording doubts (1738 against 1750)

1. **20:4 (row 1922)** 1738 *in manum radam*, 1750 *tradam*: a dropped letter in 1738.
2. **19:7 (row 1860)** 1738 *Hierosolimytanorum*, 1750 *Hierosolymitanorum*: a misprint in 1738.
3. **18:13 (row 1783)** 1738 *dìcit* (grave), 1750 *dicit*.
4. **19:11 (row 1880)** 1738 *sepelientur* (clear), 1750's OCR *fepeliuntur*: probably 1750's OCR or a slip there.
5. Stops and spaces only: 17:23 *obediueritis,(inquit Ioua,)* / 1750 *obediueritis (inquit Ioua)*; 17:26
   *victimas,qui* / *victimas; qui*; 18:5 *fendi, opus* / *fendi opus*; 18:15 *Atqui, obliti me, mei* / *Atqui obliti
   me mei*; 18:17 *Eos ego,* the same; 18:18 *adeste,* / *adeste*; 20:10 *accusemus, (inquiunt … ruinam,)* /
   *accusemus (inquiunt … ruinam)*; 20:9 *commemorare, ne-/que* / *commemorare; ne-*.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 17:16–27 (KJV), 18:1–23, 19:1–15 and 20:1–17 is present in my
reading. The vote's loss restored: *vitam* (20:13, row 1965). 20:18 runs on to 895 (*eius vterus … Cur tandem*).

### Uncertain readings for Claude to check on the page

1. **19:6 (row 1855)** and **20:10 (row 1946)**: the numeral (19:6) and the fragment (20:10) stand one line above the
   sentence start (beside 1854 *mandaui, neque mihi venit in* and 1945 *meis conclusus artubus, quem la-*); I put
   both at the KJV's starts (*Itaque*, *Etenim*).
2. **17:19 (row 1702)** at *audite* by the numeral's line (as 19:3's *audite*, with the wide space); the KJV's 20 at
   *atque* (end of 1701). Likewise 17:22 at *neque aurem* and 17:26 at *qui victimas* (wide spaces), not the KJV's
   *qui sane non* / *venientque*.
3. **Row 1783** *dìcit*, **1860** *Hierosolimytanorum*, **1922** *radam*: kept as printed.
4. 892 col. 1 (18:1–13) and 893 col. 0 (18:14–23): numerals cut or in the gutter, placed by fragments, 1750's
   numerals (same lines) and the sense; 18:18–20 wholly lost.
5. Note *f)*'s letter lost in the gutter; *iugem* (5×).

### Summary

291 rows written: 286 of the vote's 287 rows in my range, plus 5 added. 217 rows changed from the vote (3 of them
relabelled to their place after col. 1: notes *e) f)* and the signature/catchword *Fff 2 isti*). 1 removed (1785, a
running head). 5 added (catchwords *uerit,* on 892 and *eius* on 894; notes *g)* on 893, *h) i)* on 894). `\c 18`,
`\c 19` and `\c 20` kept where the page's *CAPVT* stands.

## Reader-08


Every row was read on the whole page images (`1738-page-0895/0896/0897.jpg`): first at 0.45× for the layout, then
each column in bands of about eight lines at 1.3×, the left edges of col. 1 in separate strips, and doubtful letters,
stops, footnote calls and letters, f/ſ and the margin numerals at 3–5×. The reading sheets were not needed. 1750
(`sources/archive/1750/text.txt` lines 115770–116160) is line-for-line with 1738 on most of 895–897 and was used as a
check on wording and margins. Wikisource has none of my range; the doubts file has no place on these leaves.

The foot of 894 (reader 07) ends col. 1 with *… mihi mea mater sepulcrum, et* and the catchword *eius*; its notes are
*h)* and *i)*, both complete on 894 (nothing runs over onto 895). 20:17 began on 894 at *quod* (margin 17), so row
1978 (*eius vterus grauiditas perpetua.*) continues 20:17; the *18* (its *1* cut, `:8`) stands beside *Cur tandem*.

### Leaves and what is on them

- **895** (p. 821, recto; running head *Cap. 21. 22.* / *IEREMIAS.* / *821*, vote row 1977 `ItRtMiAb.`,
  **removed**): col. 0: rows 1978–1981 (20:17 *eius vterus* – 20:18 *… turpiter?*), a rule, *CAPVT XXI.* (`\c 21`,
  row 1982) and its italic summary (*Ad Ieremiam Deus. Pontificem rex ad vatem mittens. Vani impiorum conatus.
  Nabuchodonosoris in Iudæos victoria proxima. Ad iudices verba vatis.*, not in the vote), then rows 1983–2023 (21:1
  *SErmo* – 21:10 *… Etenim ego*). Col. 1: rows 2024–2043 and **1993** (*rat.*, labelled 895/0/76 in the vote:
  col. 1's last line of 21:14, moved after 2043 and relabelled `895 1 76`), a rule, *CAPVT XXII.* (`\c 22`, row
  2044) and its summary (*Ad Ieremiam Deus. Vates ad regem Iudææ. Impendentes impiis calamitates. Fœdus Dei
  neglectum ab Israele. Contra Ioacimum dicta. Planctus Israelitarum.*; its last three lines were vote rows
  2045–2047, **removed**), then rows 2048–2070 (22:1 *SIc* – 22:6 *… ni ego te red-*). Footnote *k)* in one line
  under col. 0 (not in the vote: added `+ 895 1 900`). Signature and catchword *Fff 3* / *igam* (row 2071, written
  `% Fff 3 igam`, moved to `895 1 901`). Margin numerals: col. 0 left, col. 1 right, all legible.
- **896** (p. 822, verso; *822* / *IEREMIAS.* / *Cap. 22. 23.*; the running head was vote row 2122 *Cap. 22. 23.*,
  labelled 896/1/3: **removed**): col. 0: rows 2072–2120 (22:6 *igam* – 22:20 *… et quirita, et in*). Col. 1: rows
  2123–2159 (22:20 *Basana* – 22:30 *imperet Iudææ.*), a rule, *CAPVT XXIII.* (`\c 23`, row 2160) and its summary
  (*Ad improbos pastores propheta. Reliquiæ ouium cogendæ. Iudæus conseruandus. Iouanus dolor de pseudouatibus.
  Sacerdotum impuritas. Vaticinia per Baalem.*, not in the vote), then rows 2161–2163 (23:1 *HEu* – 23:2 *Itaque*),
  and the catchword *sic* (row 2165, written `% sic`, moved after the notes to `896 1 906`). **Row 2164** (*Itaque*,
  labelled 896/1/99) is the end of the printed line 2163 (*patis, inquit Ioua. Itaque*): joined into 2163, **2164
  removed**. Footnotes *l)–q)* in three lines across the page foot (vote rows 2166, 2167 labelled 896/1/101–102, and
  2121 labelled 896/0/103: one row per note, three kept, three added; below). No signature. Numerals: col. 0 left,
  col. 1 right, all legible.
- **897** (p. 823, recto; *Cap. 23.* / *IEREMIAS.* / *823*; vote row 2168 `lEttEMl A &.`, **removed**): col. 0: rows
  2169–2216 (23:2 *sic minatur* – 23:13 *… Israelitasque*). Col. 1: rows 2219–2265 (23:13 *meos in errorem* – 23:27
  *Qui cogitant,*), then the signature and catchword *Fff 4* / *meum* (row 2266, written `% Fff 4 meum`, moved after
  the notes to `897 1 905`). Footnotes *r) s) t) u) x)* in three lines across the page foot (vote rows 2217–2218,
  labelled 897/0/89–90: one row per note, two kept, three added, moved after col. 1). Col. 0's numerals stand in the
  gutter, left of the column, legible but for the first digit of 11 and 12.

**Joined columns**: vote row 2189 (labelled 897/0/60) held col. 0's line *mine: Ioua iustitia nostra. Ita-* and col.
1's *mi sui peruersitati obsequentibus,*. Split: the col.-0 half kept in 2189, the col.-1 half added as `+ 897 1 60`
between rows 2238 and 2239. Otherwise the vote's leaf/column labels match the pages (2189's odd line number 60 and
2190–2216's 92–118 kept as the vote has them).

### Verse numbers

The vote's numbers were wrong or missing almost everywhere (ch. 20 `8` as text; ch. 21 `#2 lea`, `#3 sie dicit` …
`#7 peste`, `#8 Quod item`, `#9 Ego vero`; ch. 22 `#1` on the summary row, `#2 Nam si`, `#3 Sin` … `#13 quos tu`, `#17
scribatur`; ch. 23 `#2 ego in vos`, `#4 sie viuat` …); every `#N` placed again from the margins.

- **Ch. 20** (from 20:17): **18** *Cur tandem* (1979; numeral `:8`, its 1 cut by the gutter). = KJV.
- **Ch. 21** (14 verses, as the KJV): **1** *SErmo* (1983, drop capital), **2** *consule* (1988, numeral beside
  *dato:*), **3** *Quibus* (1994), **4** *sic dicit armipotens* (1996), **5** *et ipse* (2002), **6** *et istius vrbis*
  (2005), **7** *Deinde* (2007), **8** *Isti* (2016), **9** *Qui in ista vrbe* (2019; the numeral beside the next line,
  *rit, is ferro*, which opens mid-word), **10** *Etenim ego* (2023; the numeral, *0* with its *1* in the gutter,
  half a line below), **11** *Quod item* (2028), **12** *Sic dicit Ioua: agite* (2031), **13** *En* (2035), **14** *Ego
  vero* (2040). **Against the KJV:** 1738's 11 ends with the vocative *dauidica familia.*, which the KJV puts at the
  head of its 12 ("O house of David, thus saith"); otherwise = KJV 21:1–14.
- **Ch. 22** (30 verses, as the KJV): **1** *SIc* (2048, drop capital), **2** *audi Iouæ mandatum* (2051, inside the
  line after *cens:*; the KJV's 2 has "And say," i.e. *ita dicens* in 1738's 1), **3** *Sic* (2054), **4** *Nam si*
  (2060), **5** *Sin his verbis* (2065), **6** *Sic enim minatur* (2068), **7** *et aduersum* (2073), **8** *Ac inter
  sese* (2077), **9** *re-/spondebitur* (2081, after *Ioua,* and a wide space), **10** *Ne* (2084), **11** *Etenim*
  (2088), **12** *nam quem* (2092), **13** *Væ* (2095), **14** *qui sibi* (2098), **15** *Tune ergo* (2102), **16**
  *Pater tuus* (2103), **17** *At tu* (2109), **18** *Itaque sic minatur* (2113), **19** *Asini* (2117), **20** *Con-/
  scende* (2119), **21** *Quum ego* (2125), **22** *Omnes tuos* (2129), **23** *De-/gis* (2132), **24** *Ita viuam*
  (2136), **25** *et tibi necem* (2140), **26** *et te,* (2143), **27** *nec in* (2146), **28** *Contemtane* (2148),
  **29** *O terra* (2153), **30** *sic dicit Ioua:* (2154).
  **896 col. 0's numerals 12–18 stand one line above their verses**: *12* beside *qui ex loco isto migrauit: non
  red-*, *13* beside *rietur, neque terram*, *14* beside *vtens aliorum*, *15* beside *cat, cedroque tegit*, *16*
  beside *nit. Tune ergo regnabis*, *17* beside *nimirum est, nosse me*, *18* beside *dum, iniquitatesque*. None of
  those lines has a sense break but *16*'s (*nit. Tune*); each next line has one after a stop and a wide space (*nam
  quem*, *Væ*, *qui sibi*, *Tune*, *Pater tuus*, *At tu*, *Itaque*). Read as set one line high (15 cannot stand at
  *cedroque*, so 16 cannot be *Tune*); 1750, line-for-line here, prints 13 at *Væ*, 14 at *qui sibi*, 15 at *Tune*, 16
  at *Pater tuus*, the same. 25 is beside *eisque, quos tu horres* but placed at *et tibi necem* on the line above (the
  KJV's start; *eisque* cannot start a verse: *tibi … eisque … tradam*); 1750 has its 25 beside *eisque* too.
  **Against the KJV:** **1738's 16** begins at *Pater tuus nonne habebat* (KJV 15b, "did not thy father eat and
  drink"); the KJV's 16 ("He judged the cause of the poor") is inside it at *et inopum pauperumque*. Otherwise = KJV
  22:1–30.
- **Ch. 23** (from 23:1): **1** *HEu* (2161, drop capital), **2** *Itaque* (2163), **3** *ego in vos* (2173), **4** *et
  in eas pastores* (2179), **5** *Futu-/rum* (2182, numeral beside *desiderentur*), **6** *Eius tempore* (2186; the
  numeral looks like a **5**, its top flat, lighter than the 5 above: a misprint or a broken 6; written 6 by
  sequence), **7** *Ita-/que tempus* (2189), **8** *sed: sic viuat* (2193), **9** *De vatibus* (2198), **10** *Nam*
  (2202), **11** *Si-/quidem* (2206; *1* faint), **12** *Itaque viam* (2210; numeral `2`, its 1 in the gutter), **13**
  *Et in samaritanis* (2214), **14** *Et* (2219), **15** *Item* (2226), **16** *Sic dicit armipotens* (2232), **17**
  *Qui meis* (2236), **18** *Quis* (2239), **19** *En prodit* (2243), **20** *non cohibebitur* (2245), **21** *Ego non
  misi* (2249), **22** *Quod si* (2251), **23** *Recensne* (2254), **24** *Videlicet* (2256), **25** *Audio* (2260),
  **26** *Quousque* (2263), **27** *Qui cogitant* (2265). **Against the KJV:** **1738's 3** begins at *ego in vos
  ingenii vestri prauitatem vindicabo* (KJV 2b, "behold, I will visit upon you the evil of your doings"); the KJV's
  3 ("And I will gather") is inside it at *colligamque*. Otherwise = KJV 23:1–27. 23:27 runs on to 898.

### Letters lost in the gutter or to the scan

None in the text: all three leaves show both columns whole. Only margin digits (20:18's *1*, 21:10's *1*, 23:11's
and 23:12's *1*) are lost or faint in the gutter.

### Misprints and odd forms kept as printed

- Row 2030 ***dauidica*** (lower-case *d*), 2194 ***israeliti-/cæ***, 2220 and 2230 ***hierosolymitanis***, 2214
  ***samaritanis***: lower case as printed (1750 the same).
- Row 2192 ***Aegy-*** (*A* and *e* separate, 4×).
- Note *q)* ends ***cet,*** and note *x)* ends ***debeat,***: both with a comma (tails at 5×), not a full stop.
- Commas or colons with no space after them, kept: 2000 *ge,et*, 2030 *dicat,dauidica*, 2032 *caussas,et*, 2053
  *stipatores,et*, 2070 *es,o*, 2096 *iuste,qui*, 2115 *gi.Non* (full stop), 2133 *Libano,nidulata*, 2138
  *filius,mihi*, 2141 *horres,et* (4×), 2200 *vacillant,similisque* (4×; 1750 *vacillant;*), 2222 *sectantibus,et*,
  2226 *incolæ,sicut*, 2228 *bus:ego* (a colon, its upper point small, 4×), 2233 *vatum,vobis*; note *q)*
  *est,istum*.
- Hyphens printed as a raised point at many line ends (*labo-*, *Baby-*, *vtilita-*, *mo-*, *pastio-*, *at-*):
  written `-`.
- **f / ſ** (by the crossbar): 2087 and 2156 ***sit*** (ſ, nub left only, 5×); 2178 ***fetificabuntque*** (f, crossed
  both sides, 5×); 2205 ***saltuum*** (ſ; vote *scituum*); 2221 *falsaque*, 2264 *falsa* (f then ſ).
- Stops read at 3–5×: 1981 *turpiter?*; 2020 *morietur:* (an italic colon); 2068 *de-/sertam.* (a small round
  point: full stop); 2172 *curantes:* (italic colon); 2214 *inquit Ioua.* (full stop).

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked). Drop capitals: row 1983 ***SErmo*** (21:1;
S over three lines, the rest lower case), row 2048 ***SIc*** (22:1; S, then a capital *I*), row 2161 ***HEu*** (23:1;
H, then a capital *E*).

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text. The
letters run on from 894's *h) i)*: *k)* (no *j*), *l)–q)*, *r) s) t) u) x)* (no *v*, *w*).

- **k)** (895; call in col. 1, row 2042, before ***istius*** (*et istius siluam igne incendam*), 21:14): `% k)
  Hierosolymæ.` (set under col. 0 only; the *y* broken, like a *j*). Not in the vote: added `895 1 900`.
- **l)** (896; col. 0, row 2099, before ***perflabiliaque*** (*spatiosas ædes, perflabiliaque cœnacula*), 22:14): `%
  l) alta et ventis exposita.` Vote row 2166 (the first foot line), moved to `896 1 900`.
- **m)** (896; row 2104, before ***habebat*** (*Pater tuus nonne habebat*), 22:15/1738's 16): `% m) satis locuples
  erat.` Added `896 1 901`.
- **n)** (896; row 2115, before ***heu frater*** (*Non plangetur, heu frater*), 22:18): `% n) nec a cognatis, nec a
  subditis lugebitur.` (across the first and second foot lines). Added `896 1 902`.
- **o)** (896; col. 1, row 2130, before ***pascet*** (*Omnes tuos pastores pascet ventus*), 22:22): `% o) ad nihilum
  redigentur.` Vote row 2167 (the second foot line), moved to `896 1 903`.
- **p)** (896; row 2138, before ***annulus*** (*mihi annulus in manu dextra*), 22:24): `% p) carissimus et
  coniunctissimus.` Added `896 1 904`.
- **q)** (896; row 2154, before ***scribatur*** (*sic dicit Ioua: scribatur homo iste orbus*), 22:30): `% q) quæ
  scribuntur, certa sunt. Certum est,istum hominem orbare, cet,` Vote row 2121 (the third foot line, labelled
  896/0/103; *quæ* was at the end of 2167), moved to `896 1 905`.
- **r)** (897; col. 0, row 2182, before ***desiderentur*** (*neque desiderentur*), 23:4): `% r) perdantur.` Vote row
  2217 (the first foot line), moved to `897 1 900`.
- **s)** (897; row 2198, before ***De vatibus***, 23:9): `% s) ob vates.` Added `897 1 901`.
- **t)** (897; row 2209, before ***domi meæ*** (*scelus etiam domi meæ deprehendi*), 23:11): `% t) in templo.` Added
  `897 1 902`.
- **u)** (897; col. 1, row 2222, before ***improborum*** (*et improborum manus corroborantibus*), 23:14): `% u)
  improbos in improbitate confirmantibus.` (*con-/firmantibus*). Added `897 1 903`.
- **x)** (897; row 2256, before ***longinquus*** (*ac non Deus longinquus?*), 23:23): `% x) antiquus, et cuius omnium
  rerum cognitio et maiestas vobis nota esse debeat,` Vote row 2218 (the second foot line; *nota esse debeat,* on a
  third line not in the vote), moved to `897 1 904`.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisk taken out, no note on the page: 895 col. 1, row 2069 ***\*Tu mihi Galaadus es*** (22:6).

### Rows lost, added, removed

- **Removed (7)**: 1977 (running head of 895), 2045–2047 (the last three lines of *CAPVT XXII.*'s summary; 2045 also
  carried the vote's `#1`), 2122 (running head of 896, *Cap. 22. 23.*), 2164 (*Itaque*, joined into 2163: one printed
  line), 2168 (running head of 897).
- **Added (8)**: note *k)* `+ 895 1 900`; notes *m) n) p)* `+ 896 1 901, 902, 904`; notes *s) t) u)* `+ 897 1 901–903`;
  the col.-1 half split from 2189, `+ 897 1 60`.
- **Moved / relabelled** (for `merge.py`'s `MOVED`): **1993** → `895 1 76` (*rat.*, col. 1, after 2043: a text row,
  its place changes column), 2071 → `895 1 901` (`% Fff 3 igam`), 2166 → `896 1 900` (*l)*), 2167 → `896 1 903` (*o)*),
  **2121** → `896 1 905` (*q)*), **2165** → `896 1 906` (catchword *sic*), **2217** → `897 1 900` (*r)*), **2218** →
  `897 1 904` (*x)*), 2266 → `897 1 905` (`% Fff 4 meum`). `merge.py` will flag **1993, 2121, 2165, 2217, 2218** as
  out of order (1993 also as a changed place): they need adding to `MOVED`.
- No text line lost: each column's lines counted against the page (895 col. 0 4 + 40, col. 1 21 + 23; 896 col. 0 49,
  col. 1 37 + 3; 897 col. 0 48, col. 1 48). Words lost inside a line: none beyond the garbles.
- Chapters: `\c 21` (1982), `\c 22` (2044), `\c 23` (2160) each where the page's *CAPVT* stands.

### Wording doubts (1738 against 1750)

1. **22:7 (row 2076)** 1738 *cedrorum tuorum*, 1750 *cedrorum tuarum* (the noun *cedrus* is feminine; 1738 has
   *tuorum* clearly, 2×). Kept.
2. **23:9 (row 2200)** 1738 *vacillant,similisque*, 1750 *vacillant; similisque*: stop only.
3. Stops only, elsewhere: 21:7 *Deinde, (inquit Ioua,)* / 1750 *Deinde (inquit Ioua)*; 21:9 *Chaldæos, (qui vos
   obsident,)* / 1750 without the commas; 21:14 *animaduertam, (inquit Ioua,)* / 1750 *animaduertam (inquit Ioua)*;
   22:11 *de Sellumo, Iosiæ, Iudææ regis, filio* / 1750 without commas; 22:25 *horres,et* / 1750 *horres, et*.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside). The vote's garbles restored from the
page: e.g. 21:12 *mea bilis* (vote *meabilis*), 22:1 *illic* (vote *Ulle*), 22:14 *spatiosas ædes, perflabiliaque
cœnacula exstruere* (vote *fpa-/rioidsa'dei./perdabiliaqiie canacu-/laexftrueie*), 22:18 *heu domine* (vote *heu
frate-/r*), 22:24 *auellam* (vote *euel-*), 22:25 *quos tu horres,et Nabuchodonosori Babyloniæ regi Chaldæisque*
(vote *hortes e-/t Babyloniae regi qu-/e*), 22:28 *transferatur*, 22:30 *Iudææ*, 23:10 *adulteris referta* (vote
*to referta*), 23:10 *saltuum* (vote *scituum*), 23:14 *Gomorrani* (vote *Gomorram*), 23:16 *vaticinantium* (vote
*vaticinandum*), 23:20 *consideratius* (vote *confiderauus*).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 20:17b–18, 21:1–14, 22:1–30 and 23:1–27a is present in my reading.
The vote's losses restored: 23:17 *mi sui peruersitati obsequentibus,* (the col.-1 line joined into 2189);
22:25 *Nabuchodonosori … Chaldæisque*; 23:10 *adulteris*. 23:27 runs on to 898 (*meum populum …*).

### Uncertain readings for Claude to check on the page

1. **Row 2050 *ita di-/cens*** (895 col. 1, about x 1450, y 1540): a thin slanted mark between *ita* and *di-*, lighter
   than the comma after *eloquere* and without its round head; taken as a stray mark and **not written** (1750 *ita
   di-/cens*). If it is a comma, the row reads *ita,di-*.
2. **Row 2041 *mores,*** (895 col. 1, x 1020, y 940): a small, faint round point with a short tail; written as a comma
   (1750 *mores,*).
3. **Row 2184 *Dauidi iustam*** (897 col. 0, x 330, y 820): a faint stroke under the *i* of *Dauidi*, no head; not
   written (1750 no comma). **Row 2258 *Ioua:*** (897 col. 1, x 1290, y 2070): a faint speck at the foot of the *a*
   before the colon, much lighter than type; not written (cf. reader 06's *Ioua.:*). **Row 2198 *mihi***: the last *i*'s
   dot heavy, perhaps a grave; written without.
4. **Ch. 22:12–18** (896 col. 0): numerals one line above the verse starts, read as set high (above); and 22:25 at
   *et tibi necem* with the numeral beside *eisque*.
5. **23:6's numeral** (897 col. 0, x 50, y 925): printed like a 5 (written 6 by sequence).
6. **1738 against the KJV**: 22:16 at *Pater tuus* (KJV 15b); 23:3 at *ego in vos* (KJV 2b); 21:12 after *dauidica
   familia.*

### Summary

291 rows written: 283 of the vote's 290 rows in my range, plus 8 added. 283 rows changed from the vote (text or
place; 236 in their text). 7 removed (1977, 2122, 2168 running heads; 2045–2047 ch. 22's summary; 2164 joined into
2163). 8 added (7 footnotes: *k)* on 895, *m) n) p)* on 896, *s) t) u)* on 897; 1 col.-1 line split from 2189; no
catchword or chapter row needed adding). Chapters `\c 21`, `\c 22`, `\c 23` right where the page's *CAPVT* stands.

## Reader-09


Every row was read on the whole page images (`1738-page-0898/0899/0900.jpg`): first at 0.45× for the layout, then
each column in bands of about eight lines at 1.3×, the gutter strip of 899 col. 0 and the cut right edge of 900 col. 1
at 2–5× with raised contrast for the margin numerals, and doubtful letters, stops, footnote calls and letters, f/ſ at
4–7×. The reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines 116165–116540) was used as a
check on wording, on the letters lost in 899's gutter and on the margins (it is line-for-line with 1738 on 898 and
900 col. 1, not on 899). Wikisource has none of my range; the doubts file has no place on these leaves.

The foot of 897 (reader 08) ends col. 1 with *… vaticinari? Qui cogitant,* (23:27, margin 27) and the catchword
*meum*; its notes *r)–x)* are all complete on 897 (nothing runs over onto 898). So row 2267 (*meum populum in mei
nominis*) continues 23:27.

### Leaves and what is on them

- **898** (p. 824, verso; running head *824* / *IEREMIAS.* / *Cap. 23. 24.*, not in the vote): col. 0: rows
  2267–2304, then three lines the vote had joined to col. 1 (below), then rows 2305–2311 (23:27 *meum populum* – 23:40
  *et vos æterna ignominia, perpetuo-*). Col. 1: rows 2313–2314 (23:40 *que ac numquam oblitterando / probro
  adficiam.*; row **2312** *oblitterando*, labelled 898/1/44, is the end of the printed line 2313: joined into 2313,
  **2312 removed**), a rule, *CAPVT XXIIII.* (`\c 24`, row 2315) and its italic summary (*Ficuum fiscellæ. Captiua
  gens Iudæorum. Ad vatem Ioua. Cura captiuorum a Ioua. Malæ ficus. Calamitates immittendæ in prauos captiuos.*, not
  in the vote), then rows 2316–2355 (24:1 *OStendit* – 24:10 *in eosque*). Footnotes *y) z) a)* in two lines across
  the page foot (not in the vote: three rows added). Catchword *arma* (row 2356, written `% arma`, moved after the
  notes to `898 1 903`). No signature. Numerals: col. 0 left, col. 1 right, all legible.
- **899** (p. 825, recto; *Cap. 24. 25.* / *IEREMIAS.* / *825*, not in the vote): col. 0: rows 2357–2360 (24:10
  *arma, famem* – *ribus dedi.*), a rule, *CAPVT XXV.* (`\c 25`, row 2361) and its summary (*Ad Iudæos Ieremias. Ad
  frugem meliorem adhortatio. Ab aquilone proditio Iudæorum. In Babylonios vindicta Dei. Tætri vini poculum.
  Populorum potio et temulentia. Stercoranda tellus hominum cadaueribus.*, not in the vote), then rows 2362–2399
  (25:1 *SErmo* – 25:9 *… finitimas gen-*). Col. 1: rows 2401–2450 (25:9 *tes inueham* – 25:23 *… omnesque
  vltimas*). Footnote *b)* in one line under col. 0 (vote row **2400**, labelled 899/0/54, moved after col. 1 to `899
  1 900`). Signature and catchword *Fff 5* / *inco-* (not in the vote: added `899 1 901`). Col. 0 lies in the gutter
  (below); col. 1's numerals right, all legible.
- **900** (p. 826, verso; *826* / *IEREMIAS.* / *Cap. 25. 26.*; vote rows **2451** *gi-5* (labelled 900/0/1, the page
  number) and **2503** *Cap.a5.ac»* (900/1/3): **removed**): col. 0: rows 2452–2501 (25:23 *incolentes oras* – 25:36
  *… magistrorum oui-*). Col. 1: rows 2504–2510 (25:36 *um: quoniam* – 25:38 *redacta.*), a rule, *CAPVT XXVI.*
  (`\c 26`, row 2511) and its summary (*Ad vatem Deus. Legis cultus. Comprehensus et vinctus vates. Accusatores
  improbi. Vrias vates in Aegyptum fugiens, comprehensus, necatus. Ieremiæ salus.*, not in the vote), then rows
  2512–2547 (26:1 *INitio* – 26:10 *his rebus au-*). Footnotes *c)* and *d)* in one line across the foot (vote row
  **2502**, labelled 900/0/103, holding both: kept as *c)*, moved to `900 1 900`; *d)* added `900 1 901`). Catchword
  *ditis,* (not in the vote: added `900 1 902`; 901 col. 0 begins *ditis, ex regia*). No signature. Col. 0's numerals
  left, legible; col. 1's right, cut by the scan's edge (below).

**Joined columns**: vote rows 2345–2347 (labelled 898/1/79–81) each held col. 0's line and col. 1's line:
*37 tibi respondit Ioua /aut quid elocu-* + *quales sunt mate ficus, itamate, vt*; *tus est Ioua ? Quod l\ Iouæ minas* +
*comedi non possint , tales ego ted-*; *3^., di.veritis, idcirco sie dicit Ioua:* + *dam,(inquitIoua,)SedeciamIuda:«*.
Split the other way from reader 08's: the **col.-1 halves kept** in 2345–2347 (their labels and place in the file are
col. 1's, so no row moves), the **col.-0 halves added** as `+ 898 0 79`, `80`, `81` between rows 2304 and 2305 (the
vote's col.-0 line numbers jump from 41 to 82 there). Otherwise the vote's leaf/column labels match the pages.

### Verse numbers

The vote's numbers were wrong almost everywhere (ch. 23 `#15 Qui va-` … `#23 ideo`, `#24 perpetuo-`; ch. 25 `#12`–`#22`
on 900 for 1738's 24–36; ch. 26 `#2 obsequen-`); every `#N` placed again from the margins.

- **Ch. 23** (from 23:27, 40 verses as the KJV): **28** *Qui va-/tes* (2271), **29** *Nonne* (2275), **30** *Itaque*
  (2278), **31** *Ego minitor vati-/bus* (2280), **32** *Ego minitor falsa* (2283), **33** *Quod si ex te* (2289), **34**
  *Quod si quis* (2294), **35** *Sic inuicem* (2297), **36** *Iouæ quidem* (2300), **37** *Sic dicetis vati* (2304;
  the numeral beside the next line, *tibi respondit Ioua?*, which opens mid-clause), **38** *Quod si Iouæ minas*
  (`+ 898 0 80`; the numeral beside the next line, *dixeritis*), **39** *ideo* (2307), **40** *et vos æterna* (2311).
  = KJV 23:27–40.
- **Ch. 24** (10, as the KJV): **1** *OStendit* (2316, drop capital), **2** *quarum* (2323), **3** *Et Ioua* (2327),
  **4** *Tum ad-/loquens* (2331), **5** *Ioua, Deus Israelitarum* (2332), **6** *in eosque* (2337), **7** *et eam*
  (2340), **8** *Rursum* (2344), **9** *eosque male* (2351), **10** *in eosque* (2355). = KJV.
- **Ch. 25** (38, as the KJV): **1** *SErmo* (2362, drop capital). **899 col. 0's numerals stand in the gutter**: only
  the right edges of 3–9 show (dark fragments in the fold, at 3× with contrast): **3** beside *tanos in hunc modum: ab
  anno* (2370), **4** between 2377 and 2378 (half a line low: *præbuistis, quum*), **5** beside *ita monerent:
  desciscite* (2380), **6** beside *rum æternitatem. Neue* (2385), **7** beside *irritatus … Sed* (2388), **8** beside
  *lefaciendum irritaretis. Quare* (2391), **9** beside *stis, ego curabo* (2394). Each placed at the line's break:
  **3** *ab anno*, **4** *quum mitteret*, **5** *desciscite*, **6** *Neue*, **7** *Sed*, **8** *Quare*, **9** *ego
  curabo*. **2** shows no fragment (looked at 5×); placed by sense at **quum quidem adfatus** (2367, the KJV's start,
  "The which Jeremiah the prophet spake"; the vote had it at *omnesque*). Col. 1 (legible, right): **10** *effi-/
  ciamque* (2403), **11** *Atque* (2407), **12** *Deinde* (2411), **13** *et in terram* (2416), **14** *quandoquidem*
  (2421), **15** *Sic enim* (2425), **16** *vt bibant* (2429), **17** *Igi-/tur* (2431), **18** *videlicet* (2434),
  **19** *item Pharaonem* (2439), **20** *item omne* (2442), **21** *Idumæos* (2446), **22** *omnes tyrios* (2447),
  **23** *et Dedanem* (2449). 900 col. 0 (left, legible): **24** *omnes tum reli-/quæ* (2452), **25** *omnes Zambrio-/
  rum* (2454), **26** *o-/mnes Mediæ* (2455), **27** *Dices* (2460; the numeral beside *Sesac potabit post illos.
  Dices*), **28** *Quod si* (2465), **29** *Nam quum* (2469), **30** *Tu vero* (2474), **31** *per-/ueniente* (2480),
  **32** *Sic dicit* (2485), **33** *vt sint* (2489), **34** *Eiulate* (2493), **35** *carebuntque* (2498), **36**
  *Auditur* (2500; the numeral beside the next line, *rum, eiulatio*, which opens mid-word). 900 col. 1: **37** and
  **38** are lost with the scan's cut right edge; placed by sense and 1750 (37 beside *pascua Ioua, pereuntque
  pacatæ*, 38 beside the line after *qui qua-*): **37** *pereuntque* (2505), **38** *qui qua-/si leo* (2506).
  **Against the KJV:** **1738's 4** begins at *quum mitteret* (KJV 4a), but the KJV's 4 ends "nor inclined your
  ear to hear", which Castellio sets before it, in 1738's 3 (*aut aures ad audiendum præbuistis*); **1738's 5** begins
  at *desciscite* (KJV 5 "They said, Turn ye", *qui vos ita monerent* in 1738's 4); **1738's 26** begins at *omnes
  Mediæ* (KJV 25b, the Medes; the KJV's 26 is "and all the kings of the north", *aquilonaresque*). Otherwise = KJV 25.
  **25:13–14 on the page**: 1738 follows the Hebrew order; 13 ends *quo vaticinatus est Ieremias aduersus gentes
  omnes:* and 14 *quandoquidem et ipsæ seruierunt eis* follows in the same line (no break, no inserted oracles),
  then 15 the cup. The numeral 14 is printed with its 4 blotted to an ink blob (the 1 clear). Castellio's note *b)*
  on 14's *eis* (*scilicet diis peregrinis, vt et Israelitæ.*) is the only thing out of the way there.
- **Ch. 26** (from 26:1): **1** *INitio* (2512, drop capital). **Col. 1's numerals are cut by the scan's right edge**;
  fragments of each show (2–5×): **2** beside *bitus a Ioua. Sic dicit Ioua: adsta* (2514), **3** beside *dem
  subtracto, si forte audiant,* (2520), **4** beside *prauos cogito. Dices* (2524), **5** beside *quam vobis proposui,
  obsequen-* (2526), **6** beside *non audiatis,) mitto, et quidem* (2529), **7** beside *bus exsecrandam. Audiebant*
  (2533), **8** beside *Iouæ pronuntiantem. Igitur simul* (2536), **9** beside *tem ei minantes, qui Iouæ nomi-*
  (2541), **10** beside *Igitur quum congregaretur* (2545). Placed: **2** *Sic dicit*, **3** *si forte*, **4** *Dices
  igitur*, **5** *obsequen-/do* (the line's only break, after *proposui,* and a wide space; 1750 has its 5 beside the
  same line), **6** *reddam* (2530: the fragment stands beside 2529, whose only break, *mitto,  et quidem*, is inside
  KJV 5's "rising up early, and sending them"; read as set a line high and placed at the sense break, the KJV's start,
  on 2530), **7** *Audiebant*, **8** *Igitur simul*, **9** *qui Iouæ*, **10** *Igitur quum*. **Against the KJV:**
  **1738's 5** begins at *obsequendo* (the last word of KJV 4, "to walk in my law"); **1738's 10** begins at *Igitur
  quum congregaretur ad Ieremiam omnis populus in æde Iouæ* (KJV 9b, "And all the people were gathered against
  Jeremiah"). Otherwise = KJV 26:1–10a. 26:10 runs on to 901 (*ditis, ex regia*).

### Letters lost in the gutter or to the scan

- **899 col. 0** (gutter, left; 898's right edge shows over the fold): the first letter or two of rows 2365
  *f|ilii*, 2366 *m|us* (seen as *nus*), 2367 *n|iæ*, 2368 *e|st*, 2369 *p|opulum*, 2370 *t|anos*, 2371 *I|osiæ*, 2372
  *d|ecimo*, 2373 *p|er*, 2374 *m|e*, 2375 *v|igilanter*, 2376 *u|istis*, 2377 *a|udiendum*, 2378 *m|itteret*, 2379
  *v|ates*, 2380 *it|a*, 2381 *q|uisque*, 2382 *r|umque*, 2383 *te|rra*, 2384 *d|edit*, 2385 *r|um*, 2386 *se|quimini*,
  2387 *d|i*, 2388 *ir|ritatus*, 2389 *n|on*, 2390 *m|e*, 2391 *le|faciendum*, 2392 *d|icit*, 2393 *v|os*, 2394
  *st|is*, 2395 *m|nes*, 2396 *Io|ua*, 2397 *re|m*, 2398 *r|am*, 2399 *la|s*: faint or lost, written in full (each
  sure by the hyphenation and sense; 1750 agrees). Rows 2357–2364 (above and beside the drop capital) are whole. Note
  *b)*'s letter is lost the same way (only `)` shows): *b* by the call (row 2422, an italic *b*) and the sequence
  (*a)* on 898, *c)* on 900).
- **900 col. 1** (scan cut, right): only the margin numerals (above); the text is whole.

### Misprints and odd forms kept as printed

- Row 2282 ***ad inquiendum*** (23:31; 1750 the same).
- Row 2277 ***diffindens*** (1750's OCR *diffundens*, a misreading; 1738 clear at 1.3×).
- Lower case as printed: 2335 *chaldæam*, 2415 *chaldæam*, 2363 and 2368 *iudæum*, 2410 *babylonio*, 2447 *tyrios,
  sido-/niosque*.
- Row 2510 ***redacta.*** (end of ch. 25): a round point with a short thin tail, lighter than the heavy-tailed commas
  of the same column (*sæuitiam, ob* above it, 7×); read as a full stop by the brief's rule (1750 *redacta.*). Row
  2500 ***gistri.***: a round point with a hairline hook, a full stop (4×).
- Commas with no space after them, kept: 2293 *vos,inquit*, 2296 *nas,animaduertam*, 2302 *minæ,dum*, 2329
  *bonæ,valde* (2.5×), 2342 *intelligant,et*, 2347 *dam,(inquit*, 2386 *deos,seruiendi*, 2411 *Deinde,completis* (4×),
  2495 *lutantes,ouium*.
- Words set tight, written with the space: 2302 *viuentis Dei* (*viuentisDei*), 2347 *Ioua,) Sedeciam* (a hair space
  after the parenthesis, 4×), 2427 *hoc tætri* (*hoctætri*).
- **f / ſ** (by the crossbar, 5×): 2447 ***sido-*** (ſ, nub left only); 2443 ***Husæ*** (round-topped ſ); 2464
  ***surrecturi*** and 2489 ***sint*** (ſ). Elsewhere the vote's *f* for ſ (*fifccllarum*, *fupellejr*, *furredturi*,
  *fereris*) restored from the page.
- Row 2538 ***iusserat***: a stray slanting stroke crosses the *i* into the *u* (5×); the stem ends on the line, not a
  *j*. Note *y)* ***inter***: the *i* runs a little below the line (5×), a worn or shifted *i*, written *i*. Row 2545
  ***Igitur***: a plain capital I (vote *Jgitur*).
- Row 2318 *positas* (the line beside the drop capital O): the vote's leading `.` is a mark of the capital's frame,
  not text.
- Row 2345 *malæ ficus*: a hairline joins *æ* to the *f*'s crossbar (4×), a kern, not a hyphen.
- Stray marks not written: 2313 a point below the line before *ac* (4×, below the baseline, like a raised quad);
  2331 a speck after *non* (4×); 2367 a speck between *regis,* and *quum*; 2373 a speck below the line after *hos*
  (4×); 2417 a faint mark before *ei*; 2420 before *aduersus*; 2527 above *au-*; 2546 before *æde*.
- Stops read at 3–4×: 2273 *ret:* and 2274 *narret:* (italic colons); 2286 *decipientibus:*; 2340 *eruam:* (italic
  colon); 2307 *diceretis;*; 2439 *indicat;*.

### Paragraph indents and drop capitals

No paragraph indent on the three leaves (each column's left edge checked; 899 col. 1's *Sic enim* (2425) is flush).
Drop capitals: row 2316 ***OStendit*** (24:1; O over three lines, then a capital *S*), row 2362 ***SErmo*** (25:1; S,
then a capital *E*), row 2512 ***INitio*** (26:1; I, then a capital *N*).

### Footnotes

Each call (a small raised italic letter) taken out of the row; each note a `%` row after the leaf's col.-1 text. The
letters run on from 897's *r)–x)*: *y) z) a)* (898), *b)* (899), *c) d)* (900).

- **y)** (898; col. 0, row 2274, before ***stramini*** (*quid stramini cum farre?*), 23:28): `% y) vanitati cum
  veritate? Plurimum differt inter falsa et vera.` Added `898 1 900`.
- **z)** (898; row 2281, before ***suis linguis*** (*qui suis linguis vtuntur ad inquiendum*), 23:31; the vote's `*`):
  `% z) dicunt illud, inquit Ioua.` (across the first and second foot lines). Added `898 1 901`.
- **a)** (898; row 2292, at the line's start before ***minæ?*** (*ecquæ sint Iouæ minæ?*), 23:33): `% a) minax
  oraculum.` Added `898 1 902`.
- **b)** (899; col. 1, row 2422, before ***eis*** (*seruierunt eis*), 25:14): `% b) scilicet diis peregrinis, vt et
  Israelitæ.` (set under col. 0; letter lost in the gutter). Vote row 2400 (labelled 899/0/54), moved to `899 1 900`.
- **c)** (900; col. 0, row 2460, before ***Sesac*** (*Rex autem Sesac potabit*), 25:26): `% c) Babyloniæ.` (the *B*
  broken). Vote row 2502 (labelled 900/0/103, which held both notes), moved to `900 1 900`.
- **d)** (900; row 2490, before ***ab altero*** (*cæsi ab altero terrarum fine ad alterum*), 25:33): `% d) quam longe
  patet terra.` Split from 2502: added `900 1 901`.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* marks on these leaves. No asterisk (the vote's `*` in row 2281 is the call *z*).

### Rows lost, added, removed

- **Removed (3)**: 2312 (*oblitterando*, joined into 2313: one printed line), 2451 (*gi-5*, the page number of 900's
  running head), 2503 (*Cap.a5.ac»*, 900's running head).
- **Added (9)**: the col.-0 halves of 2345–2347, `+ 898 0 79, 80, 81`; notes *y) z) a)* `+ 898 1 900–902`; signature
  and catchword `% Fff 5 inco-` `+ 899 1 901`; note *d)* `+ 900 1 901`; catchword `% ditis,` `+ 900 1 902`.
- **Moved / relabelled** (for `merge.py`'s `MOVED`): 2356 → `898 1 903` (`% arma`, in order), **2400** → `899 1 900`
  (*b)*), **2502** → `900 1 900` (*c)*). `merge.py` will flag **2400** and **2502** as out of order.
- No text line lost: each column's lines counted against the page (898 col. 0 48, col. 1 2 + 43; 899 col. 0 4 + 38,
  col. 1 50; 900 col. 0 50, col. 1 7 + 36). Words lost inside a line: none beyond the garbles.
- Chapters: `\c 24` (2315), `\c 25` (2361), `\c 26` (2511) each where the page's *CAPVT* stands. No summary line was
  left in the vote as text.

### Wording doubts (1738 against 1750)

1. **25:13 (row 2420)** 1738 *aduersus gentes*, 1750 *aduersum gentes* (both forms of the preposition; 1738 clear).
   Kept.
2. Stops only: 23:38 *hoc verbum, Iouæ minæ* / 1750 *hoc verbum: Iouae minae*; 24:3 *Ficus, (inquam ego,)* / 1750
   *Ficus (inquam ego*; 24:8 *red-/dam,(inquit Ioua,)* / 1750 *reddam (inquit Ioua)*; 25:6 *ne ego, vestris* / 1750
   *ne ego vestris*; 25:12 *in Babyloniæ regem* / 1750 *in babyloniae regem*; 25:27 *cadite, non* / 1750 *cadite non*;
   26:2 *veniunt, o-* / 1750 *veniunt; o-*; 26:6 *istam, vt Siluntem* / 1750 *istam vt Siluntem*.

Otherwise 1738 and 1750 agree in wording (OCR noise aside). The vote's garbles restored from the page: e.g. 23:28
*dicta mea vere narret: quid stramini* (vote *Qa mea vere narret • quid.)' stramini*), 23:31 *suis linguis* (*suis
Unguis*), 23:33 *quum ego sim sublaturus vos,inquit / Ioua* (the line the vote dropped *inquit* from), 24:1 *ante Iouæ
cellam positas*, 24:2 *ficus* (*ficu»*), 24:9 *ignominiæ*, 25:2 *Hierosolymitanos* (the vote's *in nunc modum*), 25:3
*me, et ego* (*ne, etego*), 25:10–11 *in stupendam*, 25:26 *siue finitimos, siue alios* (*Huc alios*), 25:26 *Sesac
potabit post illos* (*Sefac potabic pelt illos*), 26:2 *eloquenda mando* (*illos mando*), 26:6 *efficiam* (*ciliciam*).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 23:27b–40, 24:1–10, 25:1–38 and 26:1–10a is present in my reading.
The vote's losses restored: the three col.-0 lines joined into 2345–2347 (23:37 *tibi respondit Ioua? aut quid
elocu-/tus est Ioua?*, 23:38 *Quod si Iouæ minas / dixeritis, idcirco sic dicit Ioua:*); 23:40 *oblitterando* (split
off as 2312). 26:10 runs on to 901 (*ditis, ex regia adscenderunt …*).

### Uncertain readings for Claude to check on the page

1. **25:2 at *quum quidem adfatus*** (899 col. 0, row 2367, x 190, y 950): no numeral fragment shows in the gutter
   there; placed by the KJV's start (the vote had *omnesque Hierosolymitanos*).
2. **26:6 at *reddam*** (900 col. 1, row 2530): the numeral's fragment stands beside the line above (*non audiatis,)
   mitto, et quidem*, about x 1665, y 1735); read as set a line high.
3. **Row 2510 *redacta.*** (900 col. 1, x 1085, y 495): point with a short thin tail; full stop, or a comma (a
   chapter ending on a comma would be a misprint).
4. **25:37–38** (900 col. 1, rows 2505–2506): numerals lost to the scan's edge; placed by sense and 1750.
5. **Gutter letters on 899 col. 0** (rows 2365–2399): supplied from sense and 1750 (list above).
6. **1738 against the KJV**: 25:4 at *quum mitteret* (the KJV's 4b in 1738's 3), 25:5 at *desciscite*, 25:26 at
   *omnes Mediæ* (KJV 25b), 26:5 at *obsequendo* (KJV 4b), 26:10 at *Igitur quum congregaretur* (KJV 9b).

### Summary

287 rows written: 278 of the vote's 281 rows in my range, plus 9 added. 238 rows changed from the vote (all in their
text; 3 of them also moved: 2356, 2400, 2502). 3 removed (2312 joined into 2313; 2451 and 2503 900's running head).
9 added (3 col.-0 lines split from 2345–2347; notes *y) z) a)* on 898 and *d)* on 900; the signature and catchword of
899 and the catchword of 900). Chapters `\c 24`, `\c 25`, `\c 26` right where the page's *CAPVT* stands.

## Reader-10


Every row was read on the whole page images (`1738-page-0901/0902/0903.jpg`): first at 0.45× for the layout, then
each column in bands of about eight lines at 1.2–1.35×, the gutter and the cut right edge in separate strips at
1–2.5×, and doubtful letters, stops, f/ſ, the footnote and the margin numerals at 2.5–4×. The reading sheets were not
needed (same scan). 1750 (`sources/archive/1750/text.txt` lines 116560–117000) is **not** line-for-line with 1738
here; it was used as a check on wording, on the letters lost in the gutter and at the cut edge, and on verse starts
where 1738's margin is lost. Wikisource has none of my range; the doubts file has no place on 901–903.

The foot of 900 (reader 09) ends col. 1 with *… principes Iudæi, his rebus au-* and the catchword *ditis,*; its notes
*c) d)* are complete on 900 (nothing runs over onto 901). 26:10 began on 900 at *Igitur quum*, so row 2549 continues
26:10.

### Leaves and what is on them

- **901** (p. 827, recto; running head *Cap. 26, 27.* / *IEREMIAS.* / *827*, vote row 2548 `Tap. 16, Vj.`,
  **removed**): col. 0: rows 2549–2599 (26:10 *ditis,ex regia* – 26:21 *… habentur. Eius*), lying in the gutter (below).
  Col. 1: rows 2600–2614 (26:21 *orationem* – 26:24 *ad necandum.*), a rule, *CAPVT XXVII.* and its italic summary (*Ad
  vatem Deus. Vincula collo adaptata. Ad reges mandata Iouæ. Nabuchodonosoris imperium a Deo. In hariolos ac
  somniatores. Pseudouates spem facientes.*): vote rows 2615 (`capvt xxvir.`) and 2616–2619 (the summary's four
  lines), **removed**; **`\c 27` added** where *CAPVT XXVII.* stands (`+ 901 1 71`, the heading row's place); then rows
  2620–2648 (27:1 *INitio* – 27:8 *quæque col-*). Catchword *lum* (not in the vote: added `+ 901 1 900`). No
  footnotes, no signature.
- **902** (p. 828, verso; *828* / *IEREMIAS.* / *Cap. 27. 28.*; vote rows 2700 `#18 IEREMIAS.` and 2701 `Cap. 17. a`,
  labelled 902/1/2–3, **removed**): col. 0: rows 2649–2699 (27:8 *lum suum* – 27:20 *… Nabuchodonosor,*). Col. 1: rows
  2702–2713 (27:20 *quum Iechoniam* – 27:22 *cu-/rem.*), a rule, *CAPVT XXVIII.* (`\c 28`, row 2714, right) and its
  summary (*Ananias vates ad Ieremiam. Babylonia vexanda: Iudæi absoluendi. Ieremiæ desiderium. Abruptum vinculum.
  Ad Ieremiam Deus. Ananias perdendus a Ioua non missus. Eiusdem finis.*, not in the vote), then rows 2715–2746 (28:1
  *EO anno* – 28:9 *eorum va-*). Catchword *tum* (not in the vote: added `+ 902 1 900`). No footnote (the asterisk
  at 2745 has none), no signature. **The scan cuts col. 1's right edge** and its whole margin (below).
- **903** (p. 829, recto; *Cap. 28. 29.* / *IEREMIAS.* / *829*, not in the vote): col. 0: rows 2747–2779 (28:9 *tum
  si quis* – 28:18 *… anni mense septimo.*), a rule, *CAPVT XXIX.* (`\c 29`, row 2780, right) and its summary (*Ad
  captiuos Ieremiæ litteræ. A pseudouatibus discrimina. Euasionis tempus. Orantes Iouam exaudiendi. Calamitates
  adflicturæ dauidicum genus. Pseudouates duo necandi.*, not in the vote), then rows 2781–2790 (29:1 *EXemplar* – 29:2
  *fabrique et opifices Hierosolymis*). Col. 1: rows 2793–2821, the line split from 2776, 2822–2839, the line split
  from 2789 (29:2 *emigrauerant* – 29:16 *gente, qui vestri sunt consanguinei,*), then the catchword *vobis-*. Footnote
  *e)* in two lines across the page foot. Col. 0 again lies in the gutter.

**Joined columns and rows on 903** (the vote's col. 0 rows from line 60 on hold col. 1's lines too):
- **2776** (903/0/60) held col. 0's *bo: morieris hoc anno, quoniam* and col. 1's *curabo vos, et quæ bona promisi,*:
  split, the col.-0 half kept in 2776, the col.-1 half **added as `+ 903 1 60`** between 2821 and 2822.
- **2789** (903/0/78) held col. 0's *cipesque Iudæi et Hierosolymitani,* and col. 1's last line *gente, qui vestri
  sunt consanguinei,*: split, the col.-1 half **added as `+ 903 1 78`** after 2839.
- **2790** (903/0/79) held col. 0's *fabrique et opifices Hierosolymis* and col. 1's catchword *vobis-*: the catchword
  taken out and **added as `+ 903 1 901`** (`% vobis-`), after the note.
- **2791** (903/0/80) is note *e)*'s first line, **2792** (903/0/81) its second: joined into one `%` row in **2791**,
  moved to **`903 1 900`**; **2792 removed**.

Otherwise the vote's leaf and column labels match the pages (the odd line numbers 60–64 and 70–81 in 903 col. 0
kept as the vote has them).

### Verse numbers

The vote's numbers were wrong or missing almost everywhere (ch. 26 none placed in col. 0, `#3 qui eductum`, `#4
Ahicha-`; ch. 27 `#5 et mittas` … `#9 eique`, `#11 1 Quae` with the numeral as text, `#18` on the running head; ch.
28 `#1` only, `#2 tum si quis`; ch. 29 `#2 emigrauerant`, `#3 sie dicit`, `#4 Aedificate` …); every `#N` placed again.

- **Ch. 26** (from 26:10): **901 col. 0's margin is lost in the gutter** (the scan shows the edge of leaf 900 over
  it); fragments of the numerals stand beside *mnia dicerem. Hic* (a *6*), *Tum surrexerunt* (*7*), *runt. Michæas*
  (*8*), *siluestria fastigia. Num* (*9*), *obligabimus? Fuit* (*0*) and *Ieremiæ verbis habentur. Eius* (*1*). Placed:
  **11** *Atque vbi hi* (2550; no fragment; by sense and 1750's 11 there), **12** *Tum Ieremias* (2557), **13**
  *Quapropter* (2562), **14** *Equidem* (2566), **15** *Verumtamen* (2568), 12–15 by sense, 1750 and the KJV; **16**
  *Hic principes* (2573), **17** *Tum surrexerunt* (2578), **18** *Michæas* (2581), **19** *Num eum ideo* (2587), **20**
  *Fuit item* (2594), **21** *Eius* (2599), by the fragments; col. 1 (margin right, legible): **22** *Sed misit* (2604),
  **23** *qui eductum* (2608), **24** *Ahichamus* (2611). **Against the KJV:** 1738's 11 begins at *Atque vbi hi ante
  portam Iouæ nouam constiterunt* (the KJV's 10b, "and sat down in the entry of the new gate"), if 1750's placing is
  1738's; otherwise = KJV 26:10–24.
- **Ch. 27** (22 verses, as the KJV): **1** *INitio* (2620, drop capital), **2** *Sic mihi* (2623), **3** *et mittas*
  (2625), **4** *eisque* (2630), **5** *ego et terram* (2633), **6** *Et nunc* (2637), **7** *eique* (2641), **8** *Ac
  quæ gens* (2646), **9** *Vos vero* (2653), **10** *Nam falsa* (2657), **11** *Quæ vero* (2660), **12** *Sedeciam*
  (2664), **13** *ne tu* (2669), **14** *Neue* (2673), **15** *nec enim* (2676), **16** *Sic dicit Ioua: nolite* (2682),
  **17** *Nolite eos* (2687), **18** *Quod si* (2690), **19** *Sic enim dicit* (2695), **20** *quæ non abstulit* (2698;
  the numeral beside *vrbe restant,* with the break after it); 902 col. 1's margin is lost to the scan: **21** *sic,
  inquam, dicit* (2705) and **22** *ea portatum* (2709) placed by sense and the KJV. **Against the KJV:** **1738's 16**
  begins at *Sic dicit Ioua: nolite audire* (the numeral beside *cutus sum ita. Sic dicit Ioua*, and every other numeral
  of the column stands beside the line where its verse starts); the KJV's 16 ("Also I spake to the priests") begins at
  *Item sacerdotes* (2680), inside 1738's 15. 1750 sets its 16 beside *vobis vaticinantur. Item sacerdo-*, the KJV's
  start. Otherwise = KJV 27:1–22.
- **Ch. 28** (**18 verses; the KJV has 17**): **1** *EO anno* (2715, drop capital); 902 col. 1's numerals lost to the
  scan, placed by sense, 1750 and the KJV: **2** *sic dicit armipotens* (2720), **3** *Hinc ad biennium* (2723), **4**
  *Iechoniam* (2727), **5** *At Ieremias* (2732), **6** *vtinam* (2736; 1750's 6 beside *spondit: vtinam*), **7**
  *Verum audi* (2740), **8** *Qui vates* (2742), **9** *eorum vatum* (2746; 1750's 9 beside *pestem … eorum va-*);
  903 col. 0 (gutter, a fragment *1* beside each line): **10** *At Ananias* (2750), **11** *sic dicit Ioua: hoc ego*
  (2753), **12** *Tum Ieremias* (2757), **13** *i, et ita* (2761), **14** *Nam sic* (2763), **15** *Igitur* (2770), **16**
  *Audi sane* (2772), **17** *Hanc ob rem* (2774), **18** *Itaque* (2777). **Against the KJV:** 1738's 11 begins at *sic
  dicit Ioua: hoc ego pacto* (the fragment beside *populo, dixit: sic dicit Ioua*; the KJV's 11 "And Hananiah spake in
  the presence of all the people" begins at *et, cuncto spectante populo, dixit*, 2752, inside 1738's 10); **1738's 15–16
  = the KJV's 15** (16 at *Audi sane Anania*, "Hear now, Hananiah"), **1738's 17 = KJV 16, 18 = KJV 17**. 1750 numbers
  the same (15 *Igitur*, 16 *Audi*, 17 *Hanc*, 18 *Ita-*).
- **Ch. 29** (from 29:1): **1** *EXemplar* (2781, drop capital), **2** *postquam Iechonias* (2787; the fragment *2* in
  the gutter beside *am deportauerat, postquam Ie-*); col. 1 (margin right, legible): **3** *quam epistolam* (2793),
  **4** *sic dicit* (2798), **5** *Aedificate* (2802), **6** *ducite vxores* (2805; numeral beside that line, which
  opens with it), **7** *et saluti* (2809), **8** *Sic enim* (2812), **9** *Etenim falso* (2817), **10** *Nam simul*
  (2819), **11** *Scio enim* (2823), **12** *Ac vos* (2827), **13** *inuentusque vobis* (2830), **14** *ac, quocumque*
  (2832), **15** *qui dicitis* (2835), **16** *Nam sic dicit Ioua de rege* (2837). **Against the KJV:** **1738's 12 =
  KJV 12–13** (the KJV's 13, "And ye shall seek me", begins at *meque vestigantes*, 2828), **1738's 13 = KJV 14a** (*inuentusque
  vobis … reuocabo vos captiuos*), **1738's 14 = KJV 14b** (*ac, quocumque gentium … reducam*); back in step at 15.
  29:16 runs on to 904.

### Letters lost in the gutter or to the scan

- **901 col. 0** (gutter, left; the edge of leaf 900 lies over it): the first one to three letters of every line lost
  or half there, written whole from what shows, the hyphenation, 1750 and the sense: 2549 *d|itis* (the *d*'s stem
  only; 900's catchword *ditis,*), 2550 and 2551 *I|ouæ*, 2552 *b|ant*, 2553 *c|unctoque*, 2554 *l|um*, 2555 *i|n*, 2556
  *q|uæ*, 2557 *T|um*, 2558 *c|unctumque*, 2559 *I|oua*, 2560 *n|andum*, 2561 *b|em*, 2563 *r|es*, 2564 *v|estri*, 2565
  *t|emperabit*, 2566 *E|quidem*, 2567 *t|e*, 2568 *b|it*, 2569 *m|e*, 2570 *e|t*, 2571 *n|em*, 2572 *u|a*, 2573 *m|nia*,
  2574 *m|nis*, 2575 *t|es*, 2576 *c|apitali*, 2577 *u|æ*, 2578 *T|um*, 2579 *g|ionis*, 2580 *po|puli*, 2581 *r|unt*, 2582
  *t|us*, 2583 *r|e.*, 2584 *a|rmipotentem*, 2585 ***vt| Sion*** (only the foot of the *t*), 2586 *l|yma*, 2587
  *si|luestria*, 2588 *o|ccidit*, 2589 *l|us*, 2590 ***ri|tus*** (*ve-/ritus*; 1750's OCR garbled here), 2591 ***ita***
  (only the *a* shows; below), 2592 *li|s*, 2593 *n|ore*, 2594 *o|bligabimus*, 2595 *da|m*, 2596 ***as| Semeiæ***
  (*Vri-/as*), 2597 *qu|i*, 2598 ***et| terram***, 2599 *Ie|remiæ*.
- **902 col. 1** (the scan cuts the right edge, more toward the head of the page): line ends supplied from what shows,
  1750 and the sense: 2702 *Iudææ* (the second *æ* half there), **2703 *Iudæos et*** (a thin trace at the edge;
  1750 *Iudaeos et*; see uncertain), 2704 *Hiero-* (*Hier* shows), 2705 *sic,* (*si* shows; 1750 *sic,*), 2706 *Ioua,*
  (*Iou*; 1750 *Ioua,*), 2707 *quæ* (*qu*), **2708 *regia et*** (the left edge of an *e* at the cut; 1750 *regia et*),
  2709 *por-* (*po*), 2710 *fore,* (*for*; 1750 *fore,*), 2711 *locum* (*locu*), 2712 *cu-* (*c*), 2715 *Sedeciæ* (the *æ*
  half), 2716 *men-*, 2717 *fi-*, 2718 *Io-*, 2719 *spectante* (the *e* half), 2720 *di-* (*di* shows), 2721
  *Israelita-*, 2722 *Ba-*, 2723 *refe-*, 2724 *Io-*, 2725 *Nabuchodonosor*, 2726 *Baby-*, 2728 *re-*, 2729 *qui*, 2730
  *istuc*. From 2731 down the line ends are whole. All of col. 1's margin numerals are lost.
- **903 col. 0** (gutter, left): 2747 *t|um* (902's catchword *tum*), 2748 *n|atus*, 2749 *e|uenerat*, 2750 *I|oua*,
  2751 *t|es*, 2752 *g|amen*, 2753 *p|opulo*, 2754 *e|go*, 2755 *b|yloniæ*, 2756 *n|ium*, 2757 *b|us*, 2759 *u|a*, 2760
  *e|x*, 2761 *t|ur*, 2762 *d|icit*, 2763 *p|endo*, 2764 *s|ic*, 2765 *r|aelitarum*, 2766 *i|mponam*, 2767 *r|um*, 2768
  *r|i*, 2769 *a|nt*, 2770 *d|edi*, 2771 *v|ate*, 2772 *A|udi*, 2773 *u|a*, 2774 *s|pem*, 2775 *d|icit*, 2776 *b|o*,
  **2777 *a| Ioua*** (the word *a* wholly lost; 1750 *a Ioua deficiendi*, and the sense), 2778 *q|ue*, 2779 *a|nni*, 2784
  ***et| ad*** (only the foot of the *t*), 2785 *m|nem*, 2786 *d|onosor*, 2787 *a|m*, 2788 *c|honias*, 2789 *ci|pesque*,
  2790 *fa|brique*. Note *e)*'s letter is lost in the gutter (below).

### Misprints and odd forms kept as printed

- Lower case as printed: 2583 ***iudæo*** (*omni iudæo populo*), 2605 ***ægyptios***, 2661 ***babylonii*** (*regis
  babylonii iugo*); 1750 the same.
- 2581 ***Morastita*** (1750's OCR *Morafchita*): printed *Moraſtita*, 2×.
- 2749 ***adparebat vatem vere a Ioua***: *vatem* clear (3×); 1750's OCR *apparebat autem vere a* (see wording).
- Commas with no space after them, kept: 2549 *ditis,ex*, 2554 *crimen,qui*, 2569 *interfeceritis,vt*, 2583
  *dixit,sic*, 2603 *audito,veritus*, 2607 *lium,et*, 2613 *præsidio,nec*, 2655 *mniatores,magos*, 2711 ***ea,(inquit
  Ioua,)in*** (comma and parenthesis set tight both sides, 3×), 2744 *regiones,ingentiaque*, 2768 *ri,Babyloniæ
  regi,seruitutem*, 2834 *eodem,vnde*, 2835 *relegaui,reducam,* and *dicitis,Io-*.
- Words set tight, written with the space: 2602 *est eum*, 2604 *in Aegyptum*, 2625 *ad Idu-*, 2647 *uierit ei*, 2649
  *regis Babyloniæ*, 2693 *et in Iudææ*, 2711 *inquit Ioua*, 2760 *ex eius*.
- 2615's *CAPVT XXVII.*: the vote read it `capvt xxvir.`; the page prints *XXVII.* (the brief's missing `\c 27`).
- Hyphens printed as a raised point at line ends (*mul-*, *sacerdo-*, *Babylo-*, *ar-*, *vo-*, *de-*): written `-`.
- **f / ſ** (by the crossbar, 4×): 2663 ***sinam*** (ſ, nub left only); 2678, 2817 *falsa*, *falso* (f then ſ).
- Stops read at 3–4×: 2550 *Iouæ.*, 2565 *statuit.*, 2583 *re.*, 2599 *habentur.* (all round points on the line: full
  stops; 1750 *statuit.*); 2614 *necandum.* (a round point a little below the line's end, set apart: a full stop); 2648
  *regi,* (comma; vote *regi j*); 2555 *esset,* (comma); note *e)* ends *sit.* (a small round point).
- Stray marks not written: 2652 a mid-height point between *Ioua,* and *eo* (3×, smaller than any stop); 2762 a
  mid-height point between *tu* and *lignea* (3×, the same); 2689 a speck over the *a* of *alioquin* (4×, not an
  accent); 2559 *me* blotted (*nre* in the vote; read *me*, 4×).

### Paragraph indents and drop capitals

No paragraph indent where the left edge can be seen (901 col. 1, 902 cols. 0–1, 903 col. 1). 901 col. 0 and 903 col.
0 lie in the gutter, their first letters lost: indents cannot be checked there (by the text, none expected: no verse
there starts a section). Drop capitals: row 2620 ***INitio*** (27:1; I over three lines, *N* capital), row 2715
***EO*** (28:1; E, then a capital *O*), row 2781 ***EXemplar*** (29:1; E, then a capital *X*).

### Footnotes

One note on my leaves; the letters run on from 900's *c) d)*.

- **e)** (903; call in col. 1, row 2835, a small raised italic *e* before ***qui dicitis*** (*relegaui,reducam, ᵉqui
  dicitis, Iouam vobis ad Babylonem suscitasse vates*), 29:15; taken out of the row): `% e) ne forte fidem habeatis
  vatibus, quos Babylone habetis, quasi diuinitus adflatis, quum aliter dicant quam futurum sit.` (*adfla-/tis*).
  **The letter *e)* is lost in the gutter** (the note's first line starts a little right of its second, the space of
  the letter; nothing of it shows): *e* from the call and the sequence. Vote rows 2791–2792 (labelled 903/0/80–81):
  joined in **2791**, moved to `903 1 900`; **2792 removed**.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisk taken out, no note on the page: 902 col. 1, row 2745 ***\*bellum, aut aliquod malum*** (28:8).

### Rows lost, added, removed

- **Removed (9)**: 2548 (running head of 901), 2615–2619 (*CAPVT XXVII.* and its four-line summary), 2700–2701
  (running head of 902), 2792 (note *e)*'s second line, joined into 2791).
- **Added (6)**: `\c 27` `+ 901 1 71`; catchwords *lum* `+ 901 1 900`, *tum* `+ 902 1 900`, *vobis-* `+ 903 1 901`
  (split from 2790); the col.-1 lines split from 2776 (`+ 903 1 60`, *curabo vos, et quæ bona promisi,*) and 2789 (`+
  903 1 78`, *gente, qui vestri sunt consanguinei,*).
- **Moved / relabelled** (for `merge.py`'s `MOVED`): **2791** → `903 1 900` (note *e)*, after col. 1's last row 2839).
  `merge.py` will flag **2791** as out of order: it needs adding to `MOVED`. No text row changes column.
- No text line lost otherwise: each column's lines counted against the page (901 col. 0 51, col. 1 15 + 29; 902 col.
  0 51, col. 1 12 + 32; 903 col. 0 33 + 10, col. 1 49). Words the vote lost, restored from the page: 26:19 *ve-/ritus*;
  27:12 *viuetis* (vote *viues is*); 28:3 *Hinc ad* (vote *byloniac. biennium*); 28:12 *ex eius collo* (vote *ex
  collo*); 29:5 *quorum* (vote *f-/ructu*); the two col.-1 lines of 903 in 2776 and 2789.
- Chapters: `\c 27` added where *CAPVT XXVII.* stands (901 col. 1); `\c 28` (2714, 902 col. 1) and `\c 29` (2780, 903
  col. 0) each where the page's *CAPVT* stands.

### Wording doubts (1738 against 1750)

1. **29:3 (row 2796)** 1738 *Iudææ rex, Babylonem ad Babyloniæ regem Nabuchodonosorem mittebat*, 1750 *Iudaeae rex
   ad Babyloniae regem Nabuchodonosorem mittebat* (without *Babylonem*). 1738 clear (1.3×). Kept.
2. **28:9 (row 2749)** 1738 *adparebat vatem vere a Ioua esse missum*, 1750's OCR *apparebat autem vere a* (probably
   *vatem* misread; *ad-/ap-* spelling). Kept.
3. **26:19 (row 2591)** *ita temperauit Ioua malo*: only the *a* of the first word shows (the gutter); *ita* by the
   space lost (about two narrow letters, as *ri|tus* and *l|us* above it) and the sense; 1750's OCR garbled (*TRECE
   ua malo*). To check if another copy is at hand.
4. Stops only: 26:10 *ex regia adscenderunt* / 1750 *ex regia,adscenderunt*; 27:15 and 27:22 *(inquit Ioua,)* / 1750
   *(inquit Ioua)*; 27:20 *Iechoniam, Ioacimi, Iudææ regis filium* / 1750 without commas; 28:1 *Ananias, Azuris filius,
   vates* / 1750 without commas; 28:7 *quam ego, te et cuncto audiente populo, eloquar* / 1750 without commas; 29:3
   *(quos … mittebat,)* / 1750 *mittebat)*.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside). The vote's garbles restored from the
page: e.g. 26:15 *si me interfeceritis* (vote *ie inferfeeeritis*), *et incolæ* (*tineolx*), 26:17 *gionis
senioribus* (*ionisfenioribus*), 26:19 *obligabimus* (*Iigabinius*), 27:8 *eo vsque, vt per eum* (*eovsque, vtpereum*),
28:1 *anni quarti mense quinto* (*anniquartime\* / fequinto*), 28:11 *ego pacto* (*gopafto*), 28:13 *vincula rum-/pendo*
(*vincularum-/endo*), 28:16 *in falsam spem* (*infalfam / pern*), 29:1 *Exemplar epistolæ, quam misit* (*Xemplarepiftolae,
quammifit*).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 26:10b–24, 27:1–22, 28:1–17 (1738's 1–18) and 29:1–16a is present in
my reading. The page itself lacks nothing the KJV has. 29:16 runs on to 904 (*… de-/gente* then *vobiscum in exsilium
non profecti*).

### Uncertain readings for Claude to check on the page

1. **901 col. 0's verse starts 26:11–15** (rows 2550, 2557, 2562, 2566, 2568): no numeral visible in the gutter; placed
   by sense, 1750 and the KJV. 26:11 at *Atque vbi hi* (1750) rather than the KJV's *Hic* … (KJV 11 "Then spake the
   priests", inside 1738's 11 at *dicebant*).
2. **Row 2591 *ita temperauit*** (901 col. 0, x 90, y 2100): only *a* shows; *ita* supplied.
3. **902 col. 1's line ends** (rows 2702–2730; x 1650–1679, y 180–1480): supplied from 1750; in particular **2703
   *Iudæos et*** and **2708 *regia et***, each from a faint trace at the cut edge (the vote has neither *et*).
4. **902 col. 1's verse starts 28:2–9 and 27:21–22**: margin lost to the scan; placed by sense, 1750 and the KJV.
5. **27:16 at *Sic dicit Ioua: nolite*** (902 col. 0, row 2682; numeral beside *cutus sum ita. Sic dicit*) and **28:11
   at *sic dicit Ioua: hoc ego*** (903 col. 0, row 2753; fragment beside *populo, dixit: sic dicit*): read as the margin
   stands, against the KJV's starts.
6. **Row 2777 *a Ioua*** (903 col. 0, x 70, y 1570): the word *a* wholly in the gutter; supplied from 1750 and sense.
7. **Note *e)***: its letter lost in the gutter; *e* by the call and the sequence.
8. **1738 against the KJV**: 26:11 at KJV 10b (if 1750's place); 27:16 at KJV 16's *Sic dicit*; ch. 28 has 18 verses
   (15–16 = KJV 15, 17 = KJV 16, 18 = KJV 17) and 28:11 a clause later; 29:12 = KJV 12–13, 29:13 = KJV 14a, 29:14 =
   KJV 14b.

### Summary

289 rows written: 283 of the vote's 292 rows in my range, plus 6 added. 248 rows changed from the vote in their text
(2791 also moved). 9 removed (2548 and 2700–2701 running heads; 2615–2619 *CAPVT XXVII.* and its
summary; 2792 joined into 2791). 6 added (`\c 27`; catchwords *lum*, *tum*, *vobis-*; the col.-1 lines split from 2776
and 2789). 1 footnote (*e)*, 903). Chapters `\c 27` (added), `\c 28`, `\c 29` where the page's *CAPVT* stands. For
`merge.py`'s `MOVED`: **2791**.

## Reader-11


Every row was read on the whole page images (`1738-page-0904/0905/0906.jpg`): first at 0.45× for the layout, then
each column in bands of about eight lines at 1.4×, the margins and the gutter in separate strips (with raised
contrast for the gutter), and doubtful letters, stops, f/ſ, the footnotes and the margin numerals at 3–7×. The
reading sheets were looked at for rows 2928–2955 (same scan), chiefly to see what row 2954 is. 1750
(`sources/archive/1750/text.txt` lines 117011–117420) was used as a check on wording and on verse starts where
1738's margin is lost; it breaks its lines almost exactly as 1738 here. Wikisource has none of my range; the doubts
file has no place on 904–906.

The foot of 903 (reader 10) ends col. 1 with *… in hac vrbe de-/gente, qui vestri sunt consanguinei,*, catchword
*vobis-*; its note *e)* ends on 903 (nothing runs over onto 904). 29:16 began on 903, so row 2840 continues it.

### Leaves and what is on them

- **904** (p. 830, verso; running head *830* / *IEREMIAS.* / *Cap. 29. 30.*, not in the vote): col. 0: rows
  2840–2889 (29:16b *vobiscum* – 29:28 *nobis in Babyloniam significauerit,*), 50 lines. Col. 1: rows 2890–2909
  (29:28 *longum fore* – 29:32 *… deficiendi auctor est.*), a rule, *CAPVT XXX.* (`\c 30`, row 2910, right) and its
  italic summary (*Verba in libro describenda. Liberandi captiui. Iacobei non omnino perdendi. Perdendi piorum
  inimici. Curanda per Iouam ecclesiæ vulnera.*, not in the vote), then 30:1 *Sermo ad Ieremiam habitus a Ioua / in
  hæc verba.* (rows 2911–2912, set in the text's type as a heading line, the second line centred, like 1:1), then
  the drop capital *SIc* (30:2, row 2913) to 30:8 *men euadet, eritque dies, inquit* (row 2933). Catchword *armi-*
  (not in the vote: added `+ 904 1 901`). Note *f)* in one line across the page foot (not in the vote: added `+ 904
  1 900`). No signature.
- **905** (p. 831, recto; *Cap. 30. 31.* / *IEREMIAS.* / *831*: vote row **2934** `«^a^. jy/. 31« i i_ >>. u`,
  labelled 905/0/1, **removed**): col. 0: rows 2935–2983 less 2954 (30:8 *armipotens Ioua* – 30:19 *bo, vt non
  decrescant, itaque hono-*), 48 lines, lying in the gutter (its margin numerals lost; below). Col. 1: rows
  2986–3003 and **2954** (30:19 *rabo* – 30:24 *… considera-/bitis.*), a rule, *CAPVT XXXI.* (`\c 31`, row 3004,
  right) and its summary (*Ad Ieremiam Deus. Iacobeorum defensio. Precatio pro Iudæorum salute. Congregandi extorres.
  Gaudia et ouationes proximæ. Rachelis planctus de suis natis.*, not in the vote), then 31:1 *IN illo tempore* (drop
  capital) – 31:7 *tium, ita verba cum laudibus fa-* (rows 3005–3026), then the catchword *cien-* (row 3027). Notes
  *g) h) i) k)* in three lines across the page foot (vote rows 2984–2985). No signature.
- **906** (p. 832, verso; *832* / *IEREMIAS.* / *Cap. 32.* (sic; the page holds ch. 31 only), not in the vote): col.
  0: 31:7 *ciendo* – 31:18 *quoniam tu, Ioua, Deus meus es.* (49 lines). Col. 1: 31:19 *Postquam* – 31:32
  *prehensos eduxi ex Aegypto, quod* (49 lines), catchword *quidem* (not in the vote: added `+ 906 1 901`). Note
  *l)* in two lines across the page foot (row 3119 its first line; the second, *satietatem epulentur,*, not in the
  vote: joined into 3119). **The scan cuts col. 1's right margin** (numerals 19–23 lost, 24–32 as fragments).

**Rows the vote misplaced or joined**

- **2954** (labelled 905/0/68, text `res.`, set between col. 0's lines 20 and 21): its crop on sheet 209 is col. 0's
  *enim dicit Ioua …* line with col. 1's ***bitis.*** beside it, and line 68 is exactly the slot between col. 1's
  line 67 (3003, *… considera-*) and `\c 31` (3004, line 69). It is col. 1's last line before *CAPVT XXXI.*, which
  the vote otherwise lacks: **written `bitis.` and moved to `905 1 68`**, after 3003.
- **906: the two columns run together in seven rows** (the vote's col.-1 rows hold col. 0's line first):
  - **3078** (906/1/20) `ego clementer reportabo, ducens | que, commotis in eum meis visceri-` and **3079**
    (906/1/21) `ad aquæ fluuios recta via, qua non | bus, miserebor eius, inquit Ioua.`: the col.-1 halves kept in
    3078–3079; the col.-0 halves **added as `+ 906 0 12` and `+ 906 0 13`** between 3035 and 3036.
  - **3088** (906/1/30) `nu potentioris, quam sunt ipsi, vin- | aliquando dicetur hoc verbum in` and **3089**
    (906/1/31) `dicabit, venientque triumphatum | Iudæorum terra atque vrbibus,`: the col.-1 halves kept; the col.-0
    halves **added as `+ 906 0 30` and `+ 906 0 31`** between 3043 and 3044.
  - **3116–3118** (906/1/92–94) `ego, te castigante, castigor, vt rudis | non quale fœdus percussi cum eo-`,
    `vitulus: reuoca me, et redibo, | rum maioribus, tum quum manu`, `quoniam tu, Ioua, Deus meus es. | prehensos
    eduxi ex Aegypto, quod`: the col.-1 halves kept; the col.-0 halves (col. 0's last three lines) **added as `+ 906
    0 66–68`** after 3069.
  - The vote's line numbers on 906 (col. 0 4–11, 22–29, 40–65; col. 1 12–21, 32–39, 30–31, 66–94) are kept as it has
    them; the added rows take free numbers in their gaps.
- **Footnote rows**: 2984 (905/0/98) and 2985 (905/0/99) moved to `905 1 900` and `905 1 902` (below); 3119 (906/1/96)
  relabelled `906 1 900` (in place); 3027 (905/1/96, *cien-*) relabelled `905 1 904` as the catchword, after the
  notes.

Otherwise the vote's leaf and column labels match the pages; no text line was lost by the OCR except 905 col. 1's
*bitis.* (row 2954, above) and note *l)*'s second line.

### Verse numbers

The vote's numbers were wrong or missing almost everywhere (ch. 29 `#13 dicit armipotens` with the numeral 17 as
text, `#14 et eos ferro`; ch. 30 `#4 Nempe`, `#6 iugum`, `#7 En excandescentis`, `#8 Non`; ch. 31 `#2 Sic dicit`,
`#3 Quumque`, `#4 Tunc`, …): every `#N` placed again.

- **Ch. 29** (from 29:16b; 904's margins legible, col. 0's on the left, col. 1's on the right, cut but each
  numeral's first digit showing): **17** *sic, inquam* (2841), **18** *et eos ferro* (2845; numeral beside *vt
  edules non sint, et eos ferro*, a wide space before *et*), **19** *quoniam* (2850, *quoni-*), **20** *Vos vero*
  (2855), **21** *Sic dicit armipotens* (2858), **22** *Ego eos* (2861), **23** *adficiat te Ioua* (2867, line
  start), **24** *Semeiæ quoque* (2874), **25** *sic dicit armipotens* (2875), **26** *Quum te Ioua* (2882), **27**
  *cur Ieremiam* (2887), **28** *qui nobis* (2888), **29** *Recitauerat* (2893), **30** *Igitur Ioua* (2895), **31**
  *significa* (2896), **32** *propterea sic* (2902); 29–32 by their first digit at the cut edge (2, 3, 3, 3), the
  sequence and the sense. **Against the KJV:** **1738's 22 = KJV 21b–22a** (*Ego eos Nabuchodonosori … huiusmodi
  imprecatio:*, "behold, I will deliver them …"), **1738's 23 = KJV 22b–23** (*adficiat te Ioua vt Sedeciam … inquit
  Ioua.*, "The LORD make thee like Zedekiah …"); otherwise = KJV 29:17–32. 1750 numbers the same.
- **Ch. 30** (24 verses, as the KJV): **1** *Sermo ad Ieremiam* (2911), **2** *SIc dicit* (2913, drop capital), **3**
  *Nam tempus* (2916), **4** *Hæc sunt autem* (2921), **5** *Nempe sic* (2923), **6** *Sciscitamini* (2925), **7**
  *Heu quanta* (2930), **8** *eritque dies* (2933; numeral beside *men euadet, eritque dies, inquit*): 904 col. 1's
  margin legible. **905 col. 0's margin lies in the gutter**: only the right edge of each two-digit numeral shows, a
  thin upright stroke beside the line (raised contrast, 2.5×): beside *regi suo* (10), *rente nullo* (11), *perdam,
  tametsi* (12), *cruciabile* (13), *res. Omnes* (14), *peccata. Quid* (15), *ciunt, conficientur* (16), *nam
  direptioni* (17), *quam nullus expetat* (18), *tetur in suo statu* (19); no trace for 9 (a single digit, wholly in
  the gutter). Placed: **9** *sed Iouæ* (2938; by sense, the KJV and 1750's 9 beside the same line), **10** *Tu vero*
  (2940), **11** *Siquidem* (2946), **12** *Sic enim dicit* (2952; see uncertain), **13** *non est, qui caussam*
  (2955), **14** *Omnes tui* (2958), **15** *Quid de sæuo* (2962), **16** *Ergo quicumque* (2965; the stroke beside
  the next line *ciunt*, which opens mid-word), **17** *Nam incolumitatem* (2971), **18** *Sic dicit Ioua: ego
  captiuos* (2975), **19** *Atque ab eis* (2980); col. 1 (margin right, legible): **20** *efficiamque* (2986, *effi-*),
  **21** *Erit autem* (2990), **22** *Et vos mihi* (2996), **23** *En excandescentis* (2998), **24** *Non cohibebitur*
  (3000). = KJV 30:1–24 (1738's 7 ends with KJV 7's *ex quo tamen euadet*; 8 at *eritque dies*, the KJV's 8).
- **Ch. 31** (from 31:1): 905 col. 1 (margin right, legible): **1** *IN illo* (3005, drop capital; = KJV 31:1, not
  30:25), **2** *Sic dicit Ioua: carus* (3008), **3** *cui Ioua procul* (3011; numeral between that line and the
  next), **4** *Aliquando structore* (3013, *Aliquan-*; numeral a half line low), **5** *aliquando vineas* (3017),
  **6** *Erit enim* (3019), **7** *Sic enim* (3023); 906 col. 0 (margin left, legible): **8** *Eos equidem* (3029),
  **9** *Quumque* (3035), **10** *Audite* (3038), **11** *Redimet* (3042), **12** *venientque* (`+ 906 0 31`), **13**
  *Tunc* (3049), **14** *et sacerdotum* (3054), **15** *Sic dicit Ioua: auditur* (3057), **16** *Sic dicit Ioua:
  cohibe* (3062), **17** *estque tibi* (3066), **18** *Audio* (3068); 906 col. 1 (**margin cut by the scan**): **19**
  *Postquam* (3070), **20** *Pretiosus* (3074), **21** *Statue* (3080), **22** *Quousque* (3083), **23** *Sic dicit
  armipotens* (3086), 19–23 by sense, the KJV and 1750; then by fragments at the cut edge: **24** *in eaque degent*
  (3092), **25** *Nam ego lassas* (3095), **26** *ad id expergefactus* (3097), **27** *Tempus erit, inquit Ioua, quum
  israeliticam* (3099), **28** *Ac quemadmodum* (3102), **29** *Per ea tempora* (3107; fragment *2*), **30** *sed sua
  quisque* (3110; fragment *3* beside that line), **31** *Tempus erit, inquit Ioua, quum feriam* (3113), **32** *non
  quale fœdus* (3116). = KJV 31:1–32 throughout. 31:32 runs on to 907 (*quidem meum eis imperantis fœdus …*).

### Letters lost in the gutter or to the scan

- **905 col. 0** (gutter, left): the text's first letters are whole except a sliver of the first letter in 2972
  *t|em*, 2978 *t|ationum*, 2979 *s|ua*, 2980 *t|etur*, 2981 *g|ratiarum*, 2982 *p|roficiscetur*, 2983 *b|o* (each
  readable from what shows). All margin numerals lost but the strokes noted above.
- **906 col. 1** (right edge cut): the line ends are whole; the margin numerals lost (19–23) or fragments (24–32).
- **905 note *g)***: its letter lost in the gutter (only *)* shows); *g* from the call (2994 *Etenim ᵍ quis est*)
  and the sequence (*f* on 904, *h i k* beside it).

### Misprints and odd forms kept as printed

- 2879 ***Sophaniam*** (*tum ad Sopha-/niam Maasiæ filium*, 3.5×): so printed; 2894 has *Sophonias*; 1750
  *Sophoniam*.
- 3024 ***incunde*** (*ouetur incunde Iacobeis*, 5×: *i*, then an *n* with its serif at top left, as in *uetur*):
  for *iucunde* (1750 *iucunde*). Kept.
- 3080 ***tibe*** (*Statue tibe cippos, pone tibi cumulos*, 4×): for *tibi* (1750 *tibi*). Kept.
- 3102 ***conferam*** (*humano pecorinoque se-/mine conferam*) and 3106 ***con-/ferendis*** (*sic exstruendis et
  conferendis inuigilabo*): read *f* (the bar crossing the stem toward the *e*, like *felicitet*'s, unlike *se-*'s
  nub), against the sense (*conseram*, *conserendis*: "sow", "plant"); see uncertain. Compare 3017 *conseres* and
  2891 *conse-/ramus*, plain ſ.
- 2853 ***missiculauerim*** (round *s*, then ſ with a left nub only, 3×).
- Lower case as printed: 3100 *israeliticam et iudæam*, 3114 *israelitica / iudæaque* (1750 the same).
- Commas or colons with no space after them, kept: 2863 *regi,dedam*, 2869 *torruit,quoniam*, 2942
  *mida,Israelita*, 2952 *concedens,iure*, 2973 *sanabo,inquit*, 2987 *ciamque,vt*, 3011 *adparuit,et*, 3015
  ***Israel:aliquando*** (4×), 3025 *beis,et*, 3050 *ris,et*, 3082 *redi,virgo*, 3085 ***terra:amb-*** (the asterisk
  taken out from between them).
- Words set tight, written with the space: 2840 *in exsilium*, 2851 *am meis*, 2879 *tum ad*, 2886 *compedes et*,
  2905 *eo quis-*, 2942 *ego te*, 2975 *nullus expetat*, 3007 *Deus ero*, 3057 *Sic dicit*, 3060 *de eis*.
- Hyphens printed as a raised point (*senten·*, *Ne·*, *taber·*, *fa·*, *ideo·*, *stu·*): written `-`.
- Stops read at 3–5×: 2926 *mas?*, 2930 *sos?*, 2932 *Iacobeo?* (question marks); 2952 *castigabo.* (a full stop,
  with a speck after it, not written); 2955 *est:* (colon); 3118 *tu, Ioua,* (a comma and a speck); 2991 *ipsis,*: a
  small raised stroke after *ipsis* (like an apostrophe; no note letter of this page), not written; 3007 *populus.*
- Note *k)*: *editissimo* (the last *o* filled with ink, looking like a stop), then *loco.* on the next line.

### Paragraph indents and drop capitals

No paragraph indent on these leaves (904 cols. 0–1, 905 col. 1, 906 cols. 0–1 checked at the left edge; 905 col. 0
lies against the gutter but its lines start level). Drop capitals: row 2913 ***SIc*** (30:2; S over three lines,
*I* capital), row 3005 ***IN*** (31:1; I over three lines, *N* capital; 3006–3007 set in beside it). Row 2911–2912
(30:1, *Sermo ad Ieremiam habitus a Ioua / in hæc verba.*) is set as a heading line in the text's type, its second
line centred, above the drop capital, as 1:1 is on 874: a layout to keep in mind for the edition (the verse is text,
with the margin's 1).

### Footnotes

Six notes; the letters run on from 903's *e)*.

- **f)** (904; call in col. 1, row 2926, a small italic *f* before ***num pariat mas?*** (*videte, ᶠnum pariat
  mas?*), 30:6; taken out): `% f) quum viri parere non soleant, qui fit, vt parturientium more doleant?` Added `+ 904
  1 900`.
- **g)** (905; call in col. 1, row 2994, before ***quis est, qui mentem suam ad me accedendum libenter adplicet?***,
  30:21; taken out): `% g) nemo nisi adliciente me.` (letter lost in the gutter). Vote row **2984** (905/0/98, which
  held *g)* and *h)*'s first line): kept for *g)*, moved to `905 1 900`.
- **h)** (905; call in col. 1, row 3012, an italic *h* before ***te amore prosecutus sum***, 31:3; taken out): `% h)
  femininum in Hebr. est, quippe relatum ad puellam Israelem.` (*puel-/lam*): **added `+ 905 1 901`** (split from
  2984 and 2985).
- **i)** (905; call in col. 1, row 3019, before ***profanabunt*** (*conseuerint, ⁱprofanabunt*), 31:5; taken out):
  `% i) fructum percipient. Adlud. ad Deut. 8.` Vote row **2985** (905/0/99): kept for *i)*, moved to `905 1 902`.
- **k)** (905; call in col. 1, row 3025, before ***cacumine*** (*clametur in ᵏ cacumine gentium*), 31:7; taken out):
  `% k) editissimo loco.` (*loco.* alone on the note's third line, not in the vote): **added `+ 905 1 903`** (split
  from 2985).
- **l)** (906; call in col. 0, row 3054, a raised italic *l* before ***sacerdotum adpetitum pingui perfundam***
  (*et ˡ sacerdotum*), 31:14; taken out): `% l) terram ita fecundabo, vt primitiis et primogenitis, quæ libabuntur,
  sacerdotes ad satietatem epulentur,` (ending in what looks like a comma; see uncertain). Row **3119** (906/1/96)
  with its second line joined in, relabelled `906 1 900`.

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisks taken out, no note on the page: 905 col. 1, row 3011 ***\*cui Ioua procul adparuit*** (31:3); 906 col.
  0, row 3057 ***\*auditur apud Ramam*** (31:15); 906 col. 1, row 3085 ***terra:\*ambibit femina marem*** (31:22).

### Rows lost, added, removed

- **Removed (1)**: 2934 (905's running head).
- **Added (12)**: note *f)* `+ 904 1 900`; catchwords *armi-* `+ 904 1 901`, *quidem* `+ 906 1 901`; notes *h)*
  `+ 905 1 901` and *k)* `+ 905 1 903`; the seven col.-0 lines of 906 split from 3078, 3079, 3088, 3089, 3116, 3117,
  3118 (`+ 906 0 12, 13, 30, 31, 66, 67, 68`).
- **Moved / relabelled** (for `merge.py`'s `MOVED`): **2954** → `905 1 68` (*bitis.*, from col. 0 to col. 1, after
  3003), **2984** → `905 1 900` (note *g)*), **2985** → `905 1 902` (note *i)*), both after col. 1's last row 3026.
  Relabelled in place (`%` rows, in order): 3027 → `905 1 904` (catchword *cien-*), 3119 → `906 1 900` (note *l)*).
- Lines counted against the page: 904 col. 0 50, col. 1 20 + 23; 905 col. 0 48, col. 1 19 + 23; 906 col. 0 49, col.
  1 49. Words the vote lost or garbled, restored from the page: 29:31 *ticinatus est* (*ticinatugeft*); 30:10 *mi
  Iacobee* (*itii*); 30:13 *non est* (*noti / st*); 30:16 *obiicienturque* (*obiiciens utque*); 30:17 *et te a tuis*
  (*ettcatuis*); 30:18 *tabernaculorum* (*tabet* / *naeuiorum*); 30:24 *bitis.* (row 2954); 31:1 *populus* (missing
  in 3007); 31:3 *clementia* (*dementia*); 31:7 *clametur* (*claraeturin*); 31:12 *musto* (*multo*); 31:13 *simul*
  (*fuuul*), *luctum* (*nn*); 31:14 *meus* (*metis*); 31:17 *ad extremum* (*ad ex-/ternum*); 31:19 *pœnitet me:*;
  31:21 *tuas vrbes* (*mas vrbes*); 31:23 *mons sanctitatis*; note *l)*'s second line.

### Wording doubts (1738 against 1750)

1. **31:7 (row 3024)** 1738 *ouetur incunde*, 1750 *iucunde*: a misprint, kept (above).
2. **31:21 (row 3080)** 1738 *Statue tibe cippos*, 1750 *tibi*: a misprint, kept.
3. **29:25 (row 2879)** 1738 *Sophaniam*, 1750 *Sophoniam* (a name; 1738 itself *Sophonias* at 29:29). Kept.
4. **31:27–28 (rows 3102, 3106)** *conferam*, *conferendis* (f read on the page; 1750's OCR the same letters, which
   cannot tell f from ſ): the sense and the KJV want *conseram*, *conserendis*. Kept as read; for Claude to check.
5. Stops only: 29:22 *Nabuchodonosori, Babyloniæ regi,dedam* / 1750 *Nabuchodonosori Babyloniae regi dedam*; 29:31
   *Semeias (Nehelamita,)* / 1750 *Semeias Nehelamita,*; 30:10 *mi Iacobee, ne formida,Israelita* / 1750 without the
   commas; 30:12 *tametsi, impunitatem* / 1750 *tametsi impunitatem*; 30:6 *cur video viros omnes, admotis ad latera
   manibus, more parturientis,* / 1750 without the first two commas; 31:19 *pœnitet me:* / 1750 *me;*; 31:20 *ideo-/que,
   commotis* / 1750 *ideo-/que commotis*; 31:21 *redi,virgo Israel* / 1750 *redi virgo Israel*; 31:18 *quoniam tu,
   Ioua,* / 1750 *quoniam tu Ioua*.

Otherwise 1738 and 1750 agree in wording on these leaves (OCR noise aside).

### Omission check (against the KJV/BSB)

Each verse read against the KJV: every clause of 29:16b–32, 30:1–24 and 31:1–32 is present in my reading (1738's
29:22–23 divide KJV 21–23 differently, nothing lacking). The page itself lacks nothing the KJV has. 31:32 runs on
to 907 (*quidem meum eis imperantis fœdus violarunt …*).

### Uncertain readings for Claude to check on the page

1. **30:12 (row 2952)**: the gutter stroke for 12 stands beside *perdam, tametsi, impunitatem tibi* (2951), a line
   with no break; placed at the next line's *Sic enim dicit Ioua* (the KJV's and the Vulgate's start; 1750's 12 is
   beside the same line as 1738's). By the "numeral a line low" habit (as 16 beside *ciunt*) it could mean *te tamen
   non prorsum perdam* (2950), which would split a sentence; not taken.
2. **Rows 3102 *conferam* and 3106 *conferendis*** (906 col. 1, x ≈ 1110 y ≈ 1715 and x ≈ 965 y ≈ 1905): f/ſ at the
   scan's limit (6× lanczos beside *felicitet* and *se-*); read f, against the sense.
3. **Note *l)*'s last stop** (906, x ≈ 560 y ≈ 2680): a round dot with a short tail below the line, read as a comma
   (*epulentur,*); a full stop would be expected.
4. **906 col. 1's verse starts 31:19–23** (rows 3070, 3074, 3080, 3083, 3086): margin cut by the scan; placed by
   sense, 1750 and the KJV.
5. **30:9 (row 2938, *sed Iouæ*)**: no trace in the gutter; by sense, 1750 and the KJV.
6. **Note *g)***: its letter lost in the gutter; *g* by the call and the sequence.
7. **Row 2954** taken as col. 1's *bitis.* (the vote's `res.`): from its line slot (905/·/68 between col. 1's 67 and
   69) and the sheet's crop.

### Summary

291 rows written: 279 of the vote's 280 rows in my range, plus 12 added. 220 rows changed from the vote in their
text (2954, 2984, 2985 also moved; 3027, 3119 relabelled). 1 removed (2934, running head of 905). 12 added (note
*f)*; notes *h)*, *k)* split from 2984–2985; catchwords *armi-*, *quidem*; seven col.-0 lines of 906 split from
3078–3079, 3088–3089, 3116–3118). 6 footnotes (*f)* on 904, *g) h) i) k)* on 905, *l)* on 906). Chapters `\c 30`
(2910, 904 col. 1) and `\c 31` (3004, 905 col. 1) each where the page's *CAPVT* stands; no *CAPVT* heading or
summary rows were in the vote here. For `merge.py`'s `MOVED`: **2954, 2984, 2985**.

## Reader-12


Every row was read on the whole page images (`1738-page-0907/0908/0909.jpg`; the foot of 0906 looked at too): first
at 0.4× for the layout, then each column in bands of about eight lines at 1.0–1.2×, the gutter and the cut right edge
in strips at 1–2.5×, and doubtful letters, stops, footnote calls and letters, f/ſ and the margin numerals at 3–8×. The
reading sheets (same scan) were checked only for their labels (sheet 241: rows 3393–3401 mine, 3402 on reader 13's).
**1750 (`sources/archive/1750/text.txt` lines 117390–117880) is line for line with 1738 here** (its breaks differ
only around 32:29–30, 32:40 and 33:2–3, 33:10–11), so it was a good check on the line ends the scan cuts on 908 col. 1
and on the verse starts where 1738's margin is lost. Wikisource has none of my range; the doubts file has no place on
906–910.

The foot of 906 (reader 11): col. 1 ends *… prehensos eduxi ex Aegypto, quod* with the catchword *quidem*; its one
note *f) terram ita fecundabo, … sacerdotes ad satietatem epulentur.* (two lines) is complete on 906. Nothing runs
over onto 907. Row 3120 continues **31:32**: 906 col. 1's margin (cut, right) shows a *3* beside *non quale fœdus
percussi cum eo-*, the KJV's 32 ("Not according to the covenant"); 1738's ch. 31 is in step with the KJV here (its
31–32 at *Tempus erit* and *non quale*, 1750 the same).

### Leaves and what is on them

- **907** (p. 833, recto; running head *Cap. 31. 32.* / *IEREMIAS.* / *833*, not in the vote): col. 0: rows
  3120–3158 (31:32 *quidem meum* – 31:40 *… ruenda aut euertenda.*), a rule, *CAPVT XXXII.* (`\c 32`, row 3159,
  right) and its italic summary (*Hierosolyma obsessa. Vatis vincula. Expugnanda vrbs. Rex captiuus ducendus. Fundus
  emtus a Ieremia. Emtionis obsignata scheda. Ad Iouam propheta pro popularibus obsessis. Tradenda obsidentibus
  vrbs.*, not in the vote), then rows 3160–3163 (32:1 *SErmo* – *… duodeuicesimus,*). Col. 1: rows 3164–3214 (32:2
  *quum quidem* – 32:14 *… Deus Israelita-*), then signature and catchword *Ggg* … *rum,* (row 3215, written `% Ggg
  rum,`). No footnotes. **Col. 0 lies in the gutter**: its margin numerals are lost (below), the text is whole except
  the *b* of 3163 *buchodonosoris* (half there).
- **908** (p. 834, verso; *834* / *IEREMIAS.* / *Cap. 32.*; vote row **3267** `Cap. 3!` (908/1/3) is the running
  head: **removed**): col. 0: rows 3216–3265 (32:14 *rum, vt sumas* – 32:26 *Tum Ioua Ieremiam sic est*). Col. 1:
  rows 3268–3317 (32:26 *adlocutus* – 32:39 *… vt me perpetuo*), then the catchword *verean-* (not in the vote: added
  `+ 908 1 901`). Footnote *a)* in one line under col. 0: vote row **3266** (labelled 908/0/54), written as a `%` row
  and **moved to `908 1 900`**. No signature. **The scan cuts col. 1's right edge** and its whole margin (below).
- **909** (p. 835, recto; *Cap. 32. 33.* / *IEREMIAS.* / *835*, not in the vote): col. 0: rows 3318–3341 (32:39
  *vereantur* – 32:44 *… inquit Ioua.*), a rule, *CAPVT XXXIII.* (`\c 33`, row 3342, right) and its summary (*Ad
  vatem Deus vinctum. Exoratus a rogantibus Ioua. Lætitia Iudæorum promissa. Rex in solio Dauidis. Reuocati in
  libertatem extorres.*, not in the vote), then rows 3343–3361 (33:1 *LOcutus* – 33:6 *… remediumque pari-*). Col. 1:
  rows 3363–3384, one line split from 3340, 3385–3396, ten lines split from 3348–3357, 3397–3400 (33:6 *am, et eis
  medebor* – 33:17 *… ex Dauidicis, qui*), then signature and catchword *Ggg 2* … *sede-* (row 3401, `% Ggg 2
  sede-`). Footnotes *b) c)* in two lines across the page foot: vote row **3362** (909/0/91, both notes' first line
  garbled, the second line *repugnant.* not in the vote): split into one row per note (below). Col. 0 again lies in
  the gutter (margin numerals of ch. 33 mostly lost).

**Joined rows on 909** (the vote's col. 0 rows hold col. 1's lines too):
- **3340** (909/0/48) held col. 0's *ac meridianis, quum reuocauero* and col. 1's line 23 *lebrate armipotentem
  Iouam, quo-*: split, the col.-0 half kept in 3340, the col.-1 half **added as `+ 909 1 48`** between 3384 and 3385.
- **3348–3357** (909/0/72–81) each held a col.-0 line (33:3–5, *ne Ioua: implora me* … *plendas, quos homines*) and a
  col.-1 line (33:13–16, *Hierosolymæ finitima, et oppida* … *terris. Illa tempestate seruabitur*): split, the col.-0
  halves kept, the ten col.-1 halves **added as `+ 909 1 72` … `+ 909 1 81`** (each with its row's line number)
  between 3396 and 3397.
- **3362** (909/0/91): the footnote line, rewritten as note *b)* only (`% b) Sionis.`) and **moved to `909 1 900`**;
  note *c)* **added as `+ 909 1 901`**; the catchword 3401 after them.

Otherwise the vote's leaf and column labels match the pages.

### Verse numbers

The vote's numbers were missing or wrong almost everywhere (ch. 31 none; ch. 32 `#2 ven-`, `#3 Ne-`, `#4 Deinde`,
`#5 eisque`, `#6 inuexisti`, `#7 Et eis` … `#10 quam`; ch. 33 `#2 et Iu-`, `#3 non aberit`); every `#N` placed again.
The margin numerals in this book stand about half a line low (907 col. 1's *8* between *Hana-* and *præ-*): each
was read as beside the line above it where so.

- **Ch. 31** (from 31:32): 907 col. 0's margin lies in the gutter: only **33** (a *3* beside *dus violarunt*; at *Sed
  hoc fœdus*, 3121) and **34** (a *4* beside *mihi populus erunt*; at *nec iam inter*, 3127) show. **35** *Sic dicit
  Ioua, qui et solem* (3134), **36** *Si mutabuntur* (3138), **37** *Sic dicit Ioua: si et superum* (3142), **38**
  *Futurum est* (3147), **39** *præter quam prodibit* (3150; the wide space after *larem,*), **40** *Ac tota* (3152):
  placed by sense, the wide spaces and 1750 (whose 35–40 stand beside the same lines). = KJV 31:32–40 (KJV 39 "And the
  measuring line shall yet go forth" = *præter quam prodibit porro mensoria linea*).
- **Ch. 32** (44 verses, as the KJV, though not in step at 16–18): **1** *SErmo* (3160, drop capital); col. 1 (margin
  right, legible): **2** *quum quidem* (3164), **3** *quem concluserat* (3167), **4** *nec euadet* (3172), **5** *atque
  ille* (3177), **6** *Igitur* (3182), **7** *venturum* (3183), **8** *Ergo venit* (3189), **9** *Tum ego Iouæ* (3196;
  the numeral half a line below *rem. Tum ego*, as the *8* above it; see uncertain), **10** *idque in scheda* (3201),
  **11** *Deinde sumsi* (3203), **12** *eamque Barucho* (3206; the numeral beside *tum apertam eamque Barucho, Ne-*, the
  start by sense: *tum apertam* ends 11's *tum obsignatam … tum apertam*), **13** *atque ita* (3212), **14** *mandat*
  (3213); 908 col. 0 (margin left, legible): **15** *Sic enim* (3219), **16** *Deinde postquam* (3223), **17** *Iouam
  precatus* (3225), **18** *o Domine Ioua* (3226), **19** *Deus magne* (3233), **20** *qui ea ostenta* (3239), **21**
  *Israelitasque* (3243), **22** *eisque terram* (3247), **23** *cuius quum* (3250), **24** *En aggeres* (3255), **25**
  *tamen iubes* (3261), **26** *Tum Ioua* (3265); 908 col. 1's numerals all lost to the scan, placed by sense, the wide
  spaces, the KJV and 1750 (whose numerals stand beside the same lines): **27** *quasi vero* (3268), **28** *Itaque
  sic* (3270), **29** *venientque* (3274), **30** *Nam nihil* (3279), **31** *Nam mihi* (3284), **32** *ob tot*
  (3287), **33** *mihique tergum* (3292; 1750's numeral lost too: by the wide space after *mitani,* and the KJV), **34**
  *sed denominatam* (3296), **35** *Quin* (3298), **36** *Quapropter* (3306), **37** *ego quocumque* (3310), **38** *et
  ipse* (3314), **39** *eisque mentem* (3316); 909 col. 0 (margin left, legible): **40** *Et eis fœdere* (3319), **41**
  *eisque benefaciendo* (3324), **42** *Etenim* (3327), **43** *emeturque* (3331), **44** *Ementur* (3334).
  **Against the KJV:** **1738's 16 = KJV 16a** (*Deinde postquam Barucho … tradidi*), **its 17 = KJV 16b** (*Iouam
  precatus sum in hæc verba:*), **its 18 = KJV 17–18** (*o Domine Ioua … vlcisceris:*; the KJV's 18 "Thou shewest
  lovingkindness" begins at *qui benignitate*, 3229); back in step at 19. 1750 numbers the same. Also: 1738's 9 at
  *Tum ego Iouæ mandatum esse intelligens* (the KJV's 8b "Then I knew"; the KJV's 9 "And I bought" at *emi*, 3197);
  1738's 12 at *eamque Barucho* is the KJV's 12 if the start is by sense (the numeral's line opens with *tum apertam*,
  the end of the KJV's 11).
- **Ch. 33** (from 33:1): **1** *LOcutus* (3343, drop capital), **2** *sic dicit Ioua eius auctor* (3346), **3**
  *implora me* (3348): fragments of the numerals in the gutter beside these lines; **4** *Sic enim dicit* (3350), **5**
  *qui reges* (3354), **6** *Equidem* (3360): lost in the gutter, by sense, the wide spaces and 1750; col. 1 (margin
  right, legible): **7** *et Iudæorum* (3364), **8** *et ab omni* (3367), **9** *Ita fiet* (3370), **10** *Sic dicit
  Ioua: aliquando* (3377), **11** *vox voluptatis* (3382), **12** *Sic dicit armipotens* (3389), **13** *Montana*
  (3395), **14** *Tempus erit* (+909/1/75), **15** *Illa tempestate ac tempore* (+909/1/78), **16** *Illa tempestate
  seruabitur* (+909/1/81), **17** *Sic enim dicit Ioua: non aberit* (3399). = KJV 33:1–17. 33:17 runs on to 910.

### Letters lost in the gutter or to the scan

- **907 col. 0** (gutter, left): the text whole; only 3163 ***b|uchodonosoris*** (the *b* half there). The margin
  numerals are lost but for 33's and 34's.
- **908 col. 1** (the scan cuts the right edge, most toward the head): line ends supplied from what shows, 1750 (line
  for line) and the sense: 3268 *qui* (*qu* shows), 3269 *De-* (*D*), 3270 *sic* (*s*), 3271 *istam* (*ista*), 3272
  *Ba-* (*Ba*), 3273 *dabo,* (*dab*), 3274 *Chal-* (*Chal*), 3275 *oppugnant,* (*oppugnan*), 3276 *tectis* (*tecti*),
  3277 *liba-* (*liba*), **3278 *gratia,)*** (*gratia,* shows, then about one letter's room before the cut: the
  closing parenthesis of *(quarum …* supplied; 1750 *gratia)*; see uncertain), 3279 *Nam* (*Na*), 3280 *offenderunt*
  (*offenderu*), **3281 *ætate:*** (the word whole at the cut, its stop lost: 1750's colon supplied), 3282 *me* (*m*),
  3283 *Ioua.* (*Iou*; 1750 *Ioua.*), 3284 *mouit* (*moui*), 3285 *ad* (*a*), 3286 *ex* (*e*), 3287 *Is-* (*Is*), 3288
  *scelera,* (*scelera*), 3289 *ipsi,* (*ipsi*), 3290 *sacer-*, 3291 *Hierosoly-*, 3292 *obuer-*, 3293 *do-*, 3294
  *docerentur,*, 3295 *castigatio-*, 3296 *denomina-*, 3297 *in* (*i*), 3298 *Quin* (*Qui*), 3299 *filii* (*fili*),
  3300 *suos* (*suo*), 3301 *traiicien-*, 3302 *ius-*, 3304 *quo* (*qu*), 3305 *Iudæi.* (the point half there). From
  3306 down the line ends are whole or nearly; the catchword *verean-* whole with its hyphen at the edge. All of col.
  1's margin numerals are lost.
- **909 col. 0** (gutter, left): the text whole; 3361 *c|olumitatem* (half there). Note *b)*'s letter lost in the
  gutter (only the parenthesis shows; *b* by the call and the sequence). Most of ch. 33's numerals lost.

### Misprints and odd forms kept as printed

- Lower case as printed: 3122 *israeliti-/ca*, 3186 and 3198 *anatho-/thensem*, 3240 and 3244 *ægyptia*, 3352
  *iudæorumque*, +909/1/79 *dauidicum*; 1750 the same.
- Commas with no space after them, kept: 3193 *suum,qui*, 3276 *domosque,(quarum*.
- Words set tight, written with the space: 3152 *Ac to-* (narrow), 3216 *has schedas*, 3297 *suis sceleribus* (once
  the call is out).
- 3163 *duodeuicesimus*, 3209 *emtionis*, 3176 *præsens præsentem*: as printed.
- **f / ſ**: no f-word in my range that could be an s-word; 3277 *suffitum* (ſ then ff, 3×).
- Stops read at 3–8×: **3329 *malum;*** (a semicolon: a round dot at the x-height over a tailed comma, 8×; 1750
  *malum:*); **3384 *sponsæ,*** (a comma; a smaller speck above and to its right, lower than a semicolon's dot (8×): a
  blemish; 1750 *sponsæ,*); 3260 *datur:* (colon; vote `datur .-`); 3305 *Iudæi.*; 3283 *Ioua.*; 3133, 3147, 3341
  full stops.
- Stray marks not written: 3394 a thin diagonal hairline from the *s* of *oues* down into the line below (3×, a
  scratch, not a stop; vote `oues»`); vote's `^` and `$` at line starts of 3219, 3226 and `5`, `0`, `1` at 3223, 3319,
  3324 (margin numerals and gutter specks).
- **3395 *meri-*** (*Montana, campestriaque et meri-/diana*): the *i*'s dot is a little oval, slanting like a grave
  (8×), against the round dot of *campestriaque*'s *i* in the same line; written *meri-* (no accent); see uncertain.
  *campestriaque*'s *st* is blotted (3×), legible.
- 3181 *pugnabitis*: the second *t* damaged (3×), *pugnabitis* by what shows and 1750.

### Paragraph indents and drop capitals

No paragraph indent on any of the six columns where the left edge can be seen (907 col. 1, 908 cols. 0–1, 909 col.
1); 907 col. 0 and 909 col. 0 lie in the gutter, but their first letters show and stand flush (no indent). Drop
capitals: row 3160 ***SErmo*** (32:1; S over three lines, *E* capital; 3161–3162 set in beside it), row 3343
***LOcutus*** (33:1; L over three lines, *O* capital; 3344–3345 set in beside it).

### Footnotes

Three notes; **the letters begin again at *a)* on 908** (906's note is *f)*).

- **a)** (908; call in col. 1, row 3297, a small italic *a* before ***sceleribus*** (*suis ᵃ sceleribus in ea
  ponendis*, 32:34; taken out of the row)): `% a) infandis simulacris.` The letter blotted at the foot (a round blob,
  4×); *a* from the call (clear, 4×). Vote row **3266** (908/0/54, `« ) infandufimHiacriJ.`): rewritten, **moved to
  `908 1 900`**.
- **b)** (909; call in col. 0, row 3346, a small italic *b* before ***eius*** (*sic dicit Ioua ᵇeius auctor*, 33:2;
  taken out)): `% b) Sionis.` The letter lost in the gutter. Vote row **3362** (909/0/91): rewritten as this note,
  **moved to `909 1 900`**.
- **c)** (909; call in col. 0, row 3356, a small italic *c* before ***domos*** (*et ad ᶜdomos cadaueribus hominum
  replendas*, 33:5; taken out)): `% c) Sunt enim in caussa, vt multi occidantur, dum Babyloniæ regi repugnant.` (two
  lines; *causſa*, round s then long, 5×). **Added as `+ 909 1 901`** (its first half was in 3362, its second line
  *repugnant.* not in the vote).

### G./L./H. marks and asterisks

- No *G.*, *L.* or *H.* marks on these leaves.
- Asterisk taken out, no note on the page: 909 col. 1, row 3363 ***\*pacis*** (*et \*pacis fideique ornamentum
  aperiam*, 33:6).

### Rows lost, added, removed

- **Removed (1)**: 3267 (running head of 908).
- **Added (13)**: the col.-1 lines split from 3340 (`+ 909 1 48`, *lebrate armipotentem Iouam, quo-*) and from
  3348–3357 (`+ 909 1 72`–`81`, 33:13 *Hierosolymæ finitima* – 33:16 *terris. Illa tempestate seruabitur*); note *c)*
  (`+ 909 1 901`); catchword *verean-* (`+ 908 1 901`).
- **Moved / relabelled** (for `merge.py`'s `MOVED`): **3266** → `908 1 900` (note *a)*, after col. 1's last row
  3317); **3362** → `909 1 900` (note *b)*, after col. 1's last row 3400, before the catchword 3401). Both need adding
  to `MOVED`. No text row changes column (the split halves are `+` rows).
- No text line lost otherwise: each column's lines counted against the page (907 col. 0 39 + 4, col. 1 51; 908 col. 0
  50, col. 1 50; 909 col. 0 24 + 19, col. 1 49). Words the vote lost or garbled, restored from the page: 31:40 *di-/ruenda
  aut* (vote *ut*); 32:1 *buchodonosoris duodeuicesimus* (vote *uchodoaoforii duodcuicefimiu*); 32:3 *tradam*; 32:19
  *consilio* (vote *conditio*); 32:20 *comparaueris* (vote *comparauerit*); 32:35 *natas* (vote *uates*); 32:37
  *istum* (vote *ilium*); 32:39 *vnam* (vote *vuaru*); 33:7 *Iudæorum* (vote *decorum*); the eleven col.-1 lines of 909.
- Chapters: `\c 32` (3159, 907 col. 0) and `\c 33` (3342, 909 col. 0) each where the page's *CAPVT* stands; no
  summary lines in the vote's text rows.

### Wording doubts (1738 against 1750)

None in wording: 1750 follows 1738 word for word here (the OCR's garbles aside). Spelling and stops only:
32:8 1738 *Beniamitide* / 1750 *Benjamitide*; 32:9–10 *adpendi*, *adpensoque* / *appendi*, *appensoque*; 32:29
*domosque,(quarum … gratia,)* / *domosque (quarum … gratia)*; 32:30 *ætate: nihil aliud Israelitæ, quam* / *ætate:
… Israelitæ; quam*; 32:34 *suis sceleribus in ea ponendis, polluerunt* / without the comma; 32:40 *me ab eis,
beneficentia prosequendis, non* / without the commas; 31:33 *quod quidem meum, eis imperantis, fœdus* / without the
commas; 33:3 *malum;* / *malum:*; 33:10 *dicitis,)* / *dicitis)*.

### Omission check (against the KJV, verse by verse)

Every verse of 31:32–33:17 is there, each clause accounted for: 31:32 "although I was an husband unto them" is *eis
imperantis*; 32:9 "seventeen shekels" *septem siclos, et decem argenteos*; 32:20 "even unto this day … as at this
day" rendered *antehac … tam claram tibi famam* (Castellio's wording); 33:4 "and by the sword" *et machinis*
(Castellio's). Nothing lost by my reading; nothing the page lacks.

### Uncertain (for Claude to check on the page)

1. **3278 *gratia,)*** (32:29; 908 col. 1, the cut edge): the closing parenthesis is supplied (room for one sign
   after the comma before the cut); 1750 *gratia)*. If the page has none, write *gratia,*.
2. **3281 *ætate:*** (32:30; same edge): the stop is lost; 1750's colon supplied.
3. **32:27–39's starts** (908 col. 1, every numeral lost to the scan): placed by sense, the wide spaces and 1750; 33
   at *mihique tergum* (3292) has no numeral in 1750's OCR either.
4. **32:9 at *Tum ego*** (3196) and **32:12 at *eamque*** (3206): the numerals half a line low, as the column's
   others; the KJV's 9 starts at *emi* (3197), its 12 at *eamque* or the line's start.
5. **3395 *meri-***: an oval, slanting dot on the *i* (8×); not written as an accent.
6. **31:35–40 and 33:4–6** (the gutter): placed by sense and 1750; 33:1–3 by fragments.

### Summary

294 rows written (282 of the range, 1 removed, 13 added), 231 changed from the vote; 31:32–33:17; `\c 32` and `\c
33` right; for `merge.py`'s `MOVED`: **3266, 3362**.

## Reader-13


Every row was read on the whole page images (`1738-page-0910/0911/0912.jpg`; the foot of 0909 looked at too): first
at 0.45× for the layout, then each column in bands of about nine lines at 1.0–1.2×, and doubtful letters, stops,
footnote calls and letters, f/ſ, dots on *i* and the margin numerals at 3–8×. The reading sheets were checked only
for their labels (sheet 241 begins my rows at 3402; on sheet 261 my last row is 3681 *proceres sedentes, Elisamam
scri-*, and 913's running head and *bam, Dalaiam* are reader 14's). **1750 (`sources/archive/1750/text.txt` lines
117857–118235) is nearly line for line with 1738 here** (its breaks differ in 33:20–34:2 and 34:10–14 and 36:1–3), and
its margin numerals stand beside the same lines; I used it as a check on wording and verse starts. Wikisource has
none of my range; the doubts file has no place on 910–912.

The foot of 909 (reader 12): col. 1 ends *… non aberit ex Dauidicis, qui* with *Ggg 2* and the catchword *sede-*;
its notes *b) Sionis.* and *c) Sunt enim in caussa … regi / repugnant.* end on 909. Nothing runs over onto 910. Row
3402 continues **33:17** (909 col. 1's margin *17* beside *iustitia nostra. Sic enim dicit Io-*; 910 col. 0's first
numeral is *18*): no `#` in 3402.

### Leaves and what is on them

- **910** (p. 836, verso; running head *836* / *IEREMIAS.* / *Cap. 33. 34.*): col. 0: rows 3402–3435 (33:17 *sedeat*
  – 33:26 *… misertus, reuocauero.*), a rule, *CAPVT XXXIIII.* (`\c 34`, row 3436, right) and its italic summary (*Ad
  Ieremiam Deus. Expugnanda Hierosolyma. Placide moriturus Sedecias. Alius ad vatem Ioua sermo. Absoluendi captiui.
  Rursus ad vatem Deus de fœdere cum patribus Aegypto eductis. Priscorum et viuentium pertinacia contra Iouam. In
  Iudæos calamitates miserabiles impendentes.*, not in the vote), then rows 3437–3443 (34:1 *SErmo* – 34:2 *… i
  nuntia-*). Footnotes *d) e)* in one line **under col. 0 only** (not in the vote). Col. 1: vote rows **3444**
  `IEREMIAS,` and **3445** `Cap.^3.34,` are the running head: **removed**; then rows 3446–3495 (34:2 *tum Sedeciæ* –
  34:14 *… peractis septem*) and the catchword *annis,* (not in the vote). No signature. Notes and catchword added as
  `+ 910 1 900` (*d)*), `901` (*e)*), `902` (*annis,*).
- **911** (p. 837, recto; *Cap. 34. 35.* / *IEREMIAS.* / *837*, not in the vote): col. 0: rows 3496–3539 (34:14
  *annis, dimittetis* – 34:22 *… sit incola.*), a rule, *CAPVT XXXV.* (`\c 35`, row 3540, right) and its summary (*Ad
  Ieremiam Deus. Propinandum Rechabitis vinum. Inuitati negantes potiones haurire. Ionadabus vini vsum damnans. Ad
  vatem Deus. Calamitates in Iudæos impendentes. Ionadabi a Ioua fauor.*, not in the vote), then footnote *f) vatis.*
  under col. 0 (not in the vote: added `+ 911 1 900`). Col. 1: rows 3541–3590 (35:1 *SErmo* – 35:13 *… i, et ita
  dicito*), then signature and catchword *Ggg 3* … *Iu-* (row 3591, written `% Ggg 3 Iu-`). Col. 0 lies by the
  gutter, but its text and margin numerals are whole.
- **912** (p. 838, verso; *838* / *IEREMIAS.* / *Cap. 35. 36.*, not in the vote): col. 0: rows 3592–3630 (35:13
  *Iudæis ac Hierosolymitanis* – 35:19 *… qui coram me duret.*), a rule, *CAPVT XXXVI.* (`\c 36`, row 3631, right)
  and its summary (*Ad vatem Deus. Verba Iouana in volumine scribenda. Ieremias ad Baruchum amanuensem. Ieremiæ
  vincula. Recitanda Iouæ dicta per Baruchum ad populum. Michæas recitata exponens. Ad Baruchum principum mandata
  Iudæis legit ex volumine scripta coram rege. Dissectum et incensum volumen. In vates duos insidiæ. Salus eorumdem a
  Deo. Rescribenda in altero volumine vaticinia. In regem Iouæ minæ.*, not in the vote), then footnote *g) de stirpe
  Ionadabi.* under col. 0 (not in the vote: added `+ 912 1 900`). Col. 1: rows 3632–3681 (36:1 *ANno* – 36:12 *…
  Elisamam scri-*), then the catchword *bam,* (not in the vote: added `+ 912 1 901`). No signature.

Otherwise the vote's leaf and column labels match the pages; **no joined rows** on 910–912 (the col. 0 / col. 1
joins of 909 do not continue).

**Chapter rows.** `\c 34` (3436, 910 col. 0), `\c 35` (3540, 911 col. 0) and `\c 36` (3631, 912 col. 0) each stand
where the page's *CAPVT* stands (each at a col. 0 foot, the chapter's text beginning in col. 1 for 35 and 36, in col.
0 under the summary for 34); all kept. No summary lines were left as text rows.

### Verse numbers

The vote's numbers were wrong almost everywhere (ch. 33 `#3 non aberit` (909), `#4 etiatn`, `#5 Vt`, `#6 videsne`;
ch. 34 `#2 nee tu`, `#3 Verumtamen`, `#4 ac`, `#5 Rursum`, `#6 et`, `#7 Et Sede-`; ch. 35 `#2 Ita`, `#3 eosque`, `#4
iftodU`, `#5 At illi`, `#6 neue`, `#7 Obe-`, `#8 Qiiumque`, `#9 Quapro-`, `#10 hanc ob rem`; ch. 36 `#2 si forte`,
`#3 Igitur` …); every `#N` placed again from the margins, which are legible on all six columns (910 col. 1's 10–14
show only their first digit *1*, the scan cutting the rest, placed by sequence). The numerals stand about half a line
low, as on 907–909.

- **Ch. 33** (from 33:17; margin left of 910 col. 0): **18** *itemque* (3403), **19** *Item cum Ieremia* (3406; the
  numeral beside *crificia faciat perpetuo. Item*), **20** *sic dicit Ioua: si pacti-* (3408), **21** *etiam,quod*
  (3412), **22** *Vt innumerabiles* (3416), **23** *Item Ieremiam* (3421), **24** *videsne* (3422), **25** *Sic dicit
  Ioua: si* (3427), **26** *etiam Iacobi* (3430). = KJV 33:17–26. 1750 the same.
- **Ch. 34** (22 verses, as the KJV): **1** *SErmo* (3437, drop capital), **2** *Sic dicit* (3442); col. 1 (margin
  right): **3** *nec tu* (3450), **4** *Verumtamen* (3454), **5** *ac quemadmodum* (3457), **6** *Igitur elocutus*
  (3464), **7** *quum quidem oppugnarent* (3467), **8** *Sermo ad Ieremiam* (3473, indented), **9** *vt suos quisque*
  (3477), **10** *In quam* (3481), **11** *postea quos* (3487), **12** *Igitur ad Ieremiam* (3489; the *1* half a line
  below), **13** *sic dicit Israelitarum* (3491), **14** *peractis septem* (3495); 911 col. 0 (margin left): **15**
  *Rursum vos hodie* (3501), **16** *et suos quisque* (3506), **17** *Itaque sic* (3510), **18** *tradamque* (3516),
  **19** *principes Iu-* (3521), **20** *eos ego* (3525), **21** *Et Sede-* (3529), **22** *Curabo ego* (3534).
  **Against the KJV:** **1738's 5 begins at *ac quemadmodum*** (the KJV's 5 "But thou shalt die in peace" is *sed
  placide moriturum*, 3457, in 1738's 4); **1738's 16 begins at *et suos quisque*** (3506; the numeral beside *sum
  meum profanastis nomen, et*, a line opening mid-word, but a wide space before *et* as before *Rursum* (15), and 1750
  the same): the KJV's 16 "But ye turned and polluted my name" is *rursum meum profanastis nomen* (3505–3506), in
  1738's 15. Otherwise in step.
- **Ch. 35** (19 verses, as the KJV): **1** *SErmo* (3541, drop capital), **2** *i domum* (3544), **3** *Ita
  arcessiui* (3547), **4** *eosque in Iouæ* (3551), **5** *adposuique* (3557), **6** *At illi* (3560), **7** *neue
  domum* (3565), **8** *Itaque Ionadabo* (3571), **9** *et habitandas* (3576), **10** *et in tabernaculis* (3579),
  **11** *Quum autem* (3582), **12** *Tum Ioua* (3588; the numeral half a line below, beside *quitur: sic dicit*),
  **13** *i, et ita dicito* (3590; the numeral beside the catchword line, half a line below 3590; a wide space after
  *Israelitarum:*; 1750 the same); 912 col. 0 (margin left): **14** *Obe-ditur* (3594), **15** *Quumque mittendis*
  (3601), **16** *Quumque id* (3610), **17** *Quapropter* (3613), **18** *Rechabitarum* (3620), **19** *hanc ob rem*
  (3627). **Against the KJV:** **1738's 13 begins at *i, et ita dicito*** (KJV 13b "Go and tell"); the KJV's 13 "Thus
  saith the LORD of hosts" is *sic dicit armipotens Ioua Deus Israelitarum:* (3589–3590), in 1738's 12. Otherwise in
  step.
- **Ch. 36** (from 36:1; margin right of 912 col. 1): **1** *ANno* (3632, drop capital), **2** *sume* (3635), **3**
  *si forte iudæa* (3640), **4** *Igitur vocauit* (3645), **5** *Tum Ieremias* (3649), **6** *Tu ibis* (3651), **7**
  *si forte,* (3657), **8** *Ita fecit* (3662), **9** *Quumque* (3665), **10** *legit Baruchus* (3671), **11** *Tum
  Mi-chæas* (3676), **12** *et ibi nactus* (3680; the numeral beside this line, a wide space after *cœnaculum,*).
  **Against the KJV:** **1738's 12 begins at *et ibi nactus omnes proceres*** (KJV 12b "and, lo, all the princes sat
  there"); the KJV's 12 "Then he went down into the king's house" is *descendit in regiam in scribæ cœnaculum*
  (3679–3680), in 1738's 11. 1750 the same. 36:12 runs on to 913.

### Letters lost in the gutter or to the scan

None: all six columns and their margins are whole on the scan, except 910 col. 1's numerals 10–14 (only the first
digit *1* before the cut; the second placed by sequence and sense) and 911 col. 0's left edge, which lies by the gutter
but shows every letter.

### Misprints and odd forms kept as printed

- **3441 *ac popul s,Hierosolymam*** (34:1): the *i* of *populis* did not print: a blank the width of a letter
  between *popul* and *s* (5×; no trace of a stem or dot), then *s,* and *Hierosolymam* set tight. Written with the
  blank as a space, as 1 Kings' reader 15 wrote *Iou mque*; 1750 *populis,*. See uncertain.
- Lower case as printed: 3402 *israeliticæ*, 3537 *iudæa* (*oppida iudæa*), 3640 *iudæa* (*iudæa domus*); 1750 the
  first and last the same, the second *Iudae*.
- Commas with no space after them, kept: 3409 *onem,quæ*, 3412 *etiam,quod*, 3451 *traderis,et*, 3479
  *numitterent,ne*, 3491 *Ioua,ego*, 3507 *ancillas,quos*, 3560 *illi,se*, 3593 *admittetis,meis*, 3663
  *lius,quidquid*; and 3441 *s,Hierosolymam*.
- Words set tight, written with the space: 3438 *quum Nabuchodonosor*, 3418 *maris arena*, 3494 *pactionem feci* (a
  speck before *feci*, not written).
- 3405 *fertoque suffiat* (ſ then ff, 3×); 3566 *sementim*; 3542 *Ioacimi, Iosiæ*; 3548 ***Iezoniam*** (a capital
  *I* with both serifs, as *Ieremiæ* beside it, 4×; vote *lezoniaru*); 3553 *Iegedeliæ*; 3556 *Maasiæ*; 3594–3595
  ***Obe-/ditur*** (the *t* weakly inked, a faint stem and bar at 4×; 1750 *Obeditur*; the vote's *diuit* is wrong);
  3596 *vetitique* (the first *t* weakly inked); 3617 *mali mina-*; 3666 *Iosiæ* (the *si* ligature blotted, looks
  like *ß*; *Iosiæ* by the other three on these leaves).
- **Dots on *i***: 3429 ***cæli*** (33:25) and 3666 ***Ioacimi,*** (36:9): the dot of the last *i* is an oblique
  dash, slanting like a grave (5×), where the other *i*'s dots in the line are round; written without an accent, as
  reader 12 wrote *meri-* (3395). See uncertain.
- 3531 *hostibus et* (no comma; the vote's *»* is the heavy *s*); 3537 *comburant* (vote *comburent*); 3570
  *commora-* (vote *conmora-*; *mm* at 4×); 3582 *exsequimur. Quum* (the *u* and *m* worn); 3554 ***diuini, quod***
  (a faint comma after *diuini*, inked thin but with its tail, 8×; 1750 *diuini, quod*).
- Stops read at 3–7×: 3461 *odores;* (a semicolon: a round dot over a tailed comma, 7×; 1750 the same); 3408 *bis
  Ioua:* (colon); 3423 and 3427 *dictitent?*, *videatur?*; 3597 *hactenus;*; 3627 *cistis;*; 3594 *dictis?*; 3601
  *peratis?*.
- Stray marks not written: 3421 a raised speck between *his* and *verbis*; 3533 a speck before *discessere*; 3589 a
  thin vertical mark (an inked space) between *sic* and *dicit* (3×; vote *fic.dicit*); 3594 a speck across the *i* of
  *inquit*; 3625 a speck before *eiusque*; 3497 a speck inside *Hebræum*.

### Paragraph indents and drop capitals

One paragraph indent: **row 3473** *Sermo ad Ieremiam habitus* (34:8, 910 col. 1), set in about two ems. No other
indent on the six columns (each left edge seen whole). Drop capitals: row 3437 ***SErmo*** (34:1; S over three lines,
*E* capital; 3438–3439 set in beside it), row 3541 ***SErmo*** (35:1; the same), row 3632 ***ANno*** (36:1; A over
three lines, *N* capital; 3633–3634 set in beside it).

### Footnotes

Four notes, the letters running on from 909's *b) c)*: *d)–g)*. All four are set **under col. 0 only** (col. 1 runs
to the page foot); each written as its own row after col. 1's last row and before the catchword, as the brief asks.

- **d)** (910; call in col. 0, row 3417, a small italic *d* before ***cælestes*** (*sunt ᵈ cælestes copiæ*, 33:22;
  taken out)): `% d) stellæ.` Added `+ 910 1 900`.
- **e)** (910; call in col. 0, row 3424, a small italic *e* at the line's start before ***familias*** (*quas duas
  Ioua / ᵉ familias elegerit*, 33:24; taken out)): `% e) regalem et sacerdotalem.` (same line as *d)*). Added `+ 910 1
  901`.
- **f)** (911; call in col. 1, row 3554, a small italic *f* at the line's start before ***diuini*** (*Iegedeliæ filii,
  / ᶠ diuini, quod erat*, 35:4; taken out)): `% f) vatis.` Added `+ 911 1 900`.
- **g)** (912; call in col. 0, row 3629, a small italic *g* before ***Ionadabo*** (*non deerit vmquam ᵍ Ionadabo
  Rechabi filio*, 35:19; taken out)): `% g) de stirpe Ionadabi.` Added `+ 912 1 900`.

### G./L./H. marks and asterisks

None on these leaves.

### Rows lost, added, removed

- **Removed (2)**: 3444, 3445 (910's running head, `IEREMIAS,` / `Cap.^3.34,`, labelled 910 col. 1).
- **Added (6)**: notes *d)*, *e)* and catchword *annis,* (`+ 910 1 900–902`); note *f)* (`+ 911 1 900`); note *g)*
  and catchword *bam,* (`+ 912 1 900–901`).
- **Moved out of order** (for `merge.py`'s `MOVED`): **none** (no footnote or catchword was in the vote's rows; 3591's
  catchword stays in place at col. 1's foot).
- No text line lost: each column's lines counted against the page (910 col. 0 34 + 7, col. 1 50; 911 col. 0 44, col.
  1 50; 912 col. 0 39, col. 1 50). Words the vote lost or garbled, restored from the page: 33:20 *noctesque suo
  tempore* (vote *st 10*); 34:1 *SErmo* (vote *OErtno*); 35:1 *Iosiæ* (lost in the vote: *Ioacimi fi-*); 35:4
  *custodis, adposuique* (vote *c: iftodU , fa fa-*); 35:5 *inuitaui* (vote *inulfatu*); 35:13–14 *nonne disciplinam
  admittetis, meis obediendo dictis*; 35:14 *Obeditur*, *vetitique*, *hactenus*; 35:14 *non obtemperatis* (vote *non
  cbrem-/5 petatis*); 35:15 *commonefecerim*; 35:15 *me audiuistis*; 35:19 *armi-/potens Ioua* (vote *I-/oua*); 36:2
  *hunc vsque diem* (vote *nunc*); 36:4 *quæcum-/que ei Ioua* (vote *e-/i ioua*); 36:8 *lius,quidquid ei* (vote *ilus
  ei*); 34:19 *dæos et* (the vote lost *dæos*).

### Wording doubts (1738 against 1750)

None where 1738 is in doubt: 1750 follows 1738 word for word but in one place, where 1750 lost words: **34:10** 1738
*omnes tum principes, tum plebeii* / 1750 *omnes tum plebeii* (1750's eye skipped from *tum* to *tum*; the Hebrew and
the KJV have "all the princes, and all the people": 1738 right). Spelling and stops only: 33:17 *israeliticæ* /
*israeliticae*; 33:21 *etiam,quod* / *etiam quod*; 33:25 *pactionem* the same; 34:1 *popul s,* / *populis,*; 34:6
*Sedeciæ, Iudææ* / *Sedeciae Iudaeae*; 34:7 *hæc oppida,* / *haec oppida*; 34:22 *iudæa* / *Iudae*; 35:4 *diuini,
quod* the same, *adposuique* / *apposuique*; 35:6 *illi,se vinum bibere, negarunt* / *illi se vinum bibere negarunt*;
35:8 *filio parenti nostro in omnibus, nobis ab eo præceptis, obtemperamus* / *filio, parenti nostro in omnibus
nobis ab eo præceptis obtemperamus*; 35:14 *bi-/bere, non biberunt* the same; 36:10 *libro verba* / *libro, verba*;
36:8 *Baruchus, Neriæ* / *Baruchus Neriae*.

### Omission check (against the KJV, verse by verse)

Every verse of 33:17–36:12 is there, each clause accounted for: 34:3 "but shalt surely be taken, and delivered into
his hand" is *quin captus ei traderis*; 34:17 "every one to his brother, and every man to his neighbour" *vt inuicem
alii alios in libertatem vocaretis* (Castellio's one phrase); 35:8 "our sons, nor our daughters" *liberi nostri*;
35:14 and 15 "rising early and speaking … sending" *et vigilanter admonenti … vos sedulo commonefecerim*; 35:7 "nor
have any" *aut haberemus*. Nothing lost by my reading; nothing the page lacks.

### Uncertain (for Claude to check on the page)

1. **3441 *popul s,*** (34:1, 910 col. 0 line 52): the *i* did not print. Written with a space for the blank; if the
   convention is otherwise (e.g. *populis* with a note), change it.
2. **3429 *cæli*** (33:25) and **3666 *Ioacimi,*** (36:9): the last *i*'s dot slants like a grave; written plain, as
   reader 12's *meri-*.
3. **3554 *diuini,*** (35:4): the comma faint (8×); 1750 has it.
4. **Verse starts against the KJV**: 34:5 (*ac quemadmodum*), 34:16 (*et suos*), 35:13 (*i, et ita*), 36:12 (*et
   ibi*): 1738's numerals are clear and placed as they stand; the KJV's starts are 3457 *sed placide*, 3505 *rursum*,
   3589 *sic dicit armipotens*, 3679 *descendit*.

### Summary

284 rows written (280 of the range, 2 removed, 6 added), 235 changed from the vote; 33:17–36:12; `\c 34`, `\c 35`,
`\c 36` right; nothing for `merge.py`'s `MOVED`.

## Reader-14


Every row was read on the whole page images (`1738-page-0913/0914/0915.jpg`; the foot of 0912 looked at too): first
at 0.45× for the layout, then each column in bands of about nine lines at 1.05–1.25×, then single lines (boxes from
`archive.line_box`) at 2× and doubtful letters, stops, gutter letters and margin numerals at 4–8×. The reading sheets
were not needed beyond their labels (my rows begin on sheet 261 at 3682, after reader 13's 3681 *Elisamam scri-*).
**1750 (`sources/archive/1750/text.txt` lines 118233–118606) runs nearly line for line with 1738 here** (its breaks
differ in 36:13–17 and its page break falls in 37:20), and its margin numerals stand beside the same lines; I used it
as a check on wording, on the letters lost in 913's gutter and on verse starts. Wikisource has none of my range; the
doubts file has no place on 913–915. No partial files were kept (the range was finished in one pass; the final files
written directly).

The foot of 912 (reader 13): col. 1 ends *proceres sedentes, Elisamam scri-* with the catchword *bam,*; note *g) de
stirpe Ionadabi.* is under col. 0. Nothing runs over onto 913. Row 3684 continues **36:12** (912 col. 1's margin *12*
beside *cœnaculum, et ibi nactus omnes*; 913 col. 0's first numeral is *13*): no `#` before *bam*.

### Leaves and what is on them

- **913** (p. 839, recto; running head *Cap. 36. 37.* / *IEREMIAS.* / *839*): vote rows **3682** `vop. 3«. s c` and
  **3683** `tum; i>i j. n o»` are the running head: **removed**. Col. 0 (lying in the gutter, below): rows 3684–3735
  (36:12 *bam,* – 36:26 *Quin etiam mandauit Ierameeli A-*), 51 lines; the column ends there, short, with blank paper
  below it. Col. 1: rows 3736–3769 and 3720 (36:26 *melechi* – 36:32 *… generis a-/liis.*), a rule, *CAPVT XXXVII.*
  (`\c 37`, row 3770, right) and its italic summary (*Sedecias pro Iechonia rex impius, ad Ieremiam nuntios mittens.
  Ad vatem Ioua. Aegyptiorum vana spes. Expugnanda a Chaldæis Hierosolyma. Comprehensus vates, in carcerem
  coniectus. Ad regem vates. Infaustum vaticinium.*, not in the vote), then rows 3771–3777 (37:1 *REgnauit* – 37:2
  *… per Ieremiam vatem*), and the signature and catchword ***Ggg 4*** … ***eloque-*** (row 3778, written `% Ggg 4
  eloque-`). No footnotes.
  - **Joined rows split**: vote row **3713** holds col. 0 line *ne in Elisamæ scribæ cœnaculo, et* and col. 1's
    *sumtum aliud volumen tradidit Ba-*; row **3714** holds *audiente rege, rem omnem expo-* and col. 1's *rucho,
    Neriæ filio, notario, in*. The col. 0 halves keep the rows; the col. 1 halves are added as `+ 913 1 900` and `+
    913 1 901` after 3764.
  - **Row 3765** (`#14 Igitur Ieremias`, 913/1/62) is the end of the printed line 3764 *obtemperarunt. Igitur
    Ieremias*: **joined into 3764 and removed**.
  - **Row 3720** (`ge».`, labelled 913 col. 0 line 89) is the OCR of col. 1's last text line ***liis.*** (*a-/liis.*,
    line 89 of col. 1): written `liis.` and **moved** to 913 col. 1 after 3769 (for `merge.py`'s `MOVED`).
- **914** (p. 840, verso; *840* / *IEREMIAS.* / *Cap. 37. 38*, not in the vote): col. 0: rows 3779–3829 (37:2
  *eloquebatur.* – 37:16 *… imamque spe-*). Col. 1: rows 3830–3852 (37:16 *cum deuenisset* – 37:21 *… in atrio
  custodiæ.*), a rule, *CAPVT XXXVIII.* (vote row **3853 `\c 36` written `\c 38`**: the page's *CAPVT XXXVIII.* stands
  there) and its summary (*Ad populum vates de proximo excidio. In vatem proceres. In fossam deiectus vates. Spado pro
  vate. Erutus e fossa vates. Ruina vrbis per vatem prædicta.*); vote row **3854** `#1 pervattmfntditla.` is the
  summary's last line *per vatem prædicta.*: **removed**. Then rows 3855–3874 (38:1 *AVdiuit* – 38:5 *Quibus rex
  Sede-*), and **two lines the vote lost**: col. 1's last text line ***cias: is vero vobis est in manu, in-*** (in the
  hOCR as 914 line 103, dropped by the vote; added `+ 914 1 900`) and the catchword ***quit;*** (hOCR line 104; added
  `+ 914 1 901`). No signature, no footnotes.
- **915** (p. 841, recto; *Cap. 38. 39.* / *IEREMIAS.* / *841*): vote rows **3875** `wF'3B'3y«` and **3876**
  `ItlVCMlflb,` (labelled 915 col. 0 lines 1–2) are the running head: **removed**. Col. 0: rows 3877–3927 (38:5
  *quit: nec enim* – 38:17 *… Babyloniæ proce-*), 51 lines, the column again short with blank paper below. Col. 1:
  rows 3928–3970 (38:17 *res exiueris* – 38:28 *… Hierosolyma est.*), a rule, *CAPVT XXXIX.* (`\c 39`, row 3971,
  right) and its summary (*Hierosolymæ expugnatio per Chaldæos. Regis fuga, captiuitas, deportatio. Cædes nobilium
  Iudæorum. Excæcatus rex Hierosolymæ. Pro vate rex Chaldæus. Abdemelechum conseruans Deus.*, not in the vote), then
  the signature and catchword ***Ggg 5*** … ***Qua*** (not in the vote: added `+ 915 1 900`, after `\c 39`). 916
  (reader 15) opens 39:1 with the drop-capital *Q* of *Quæ quidem capta*. No footnotes.

**Chapter rows.** `\c 37` (3770, 913 col. 1) right; **3853 written `\c 38`** (914 col. 1); `\c 39` (3971, 915 col. 1)
right. Each stands where the page's *CAPVT* stands, at a col. 1 foot for 39 and in mid-column for 37 and 38. One
summary line was left as text (3854, removed).

### Verse numbers

The vote's numbers were wrong almost everywhere (ch. 36 `#9 ne quis`, `#10 et post`, `#11 sie dicit`, `#12
Qyapropter`, `#13 animaduertamque`, `#14 Igitur`; ch. 37 `#2 Is rex`, `#3 Verfaba-`, `#4 et`, `#5 Igitur`, `#6 sie
dicit`, `#7 Sic dicit`, `#8 Profecto`, `#9 Sed`, `#10 qui`, `#11 Sed quid`, `#12 Et vbi`; ch. 38 `#1` on the summary
line, `#2 Tum illi`, `#3 ho-`, `#4 egreditur`, `#5 Tum rex`, `#6 mo-`, `#7 extrahentes`, `#8 Deinde`, `#9 Tum rex`,
`#10 At` … `#16 Man-`); every `#N` placed again from the margins. The numerals stand level with the line of the
verse's start on these leaves (not half a line low), the start after a stop and a wider space.

- **Ch. 36** (from 36:12): **913 col. 0's margin is in the gutter**: **13** *exposuit eis* (3687; the *3* whole beside
  *mnesque primates, exposuit eis*, a wide space before *exposuit*), **14** *Itaque omnes* (3690, *4* whole), **15**
  *Baruchus* (3696, *5* whole, beside *gisset, ad eos veniret. Baruchus*), **16** *Atque illi* (3700, a fragment of the
  *6*), **17** *Tum ex ipso* (3703), **18** *Quibus Baruchus* (3706), **19** *Et proceres* (3709), **20** *Deinde
  regem* (3711), **21** *Tum rex Iudim* (3715): 17–21 wholly lost in the gutter, placed by the sequence, the wide
  spaces, the sense and 1750 (17 *Tum*, 18 *Quibus*, 19 *Et proceres*, 20 *Deinde*, 21 *Tum rex* there too); **22**
  *Sedebat* (3721), **23** *Is lectis* (3723), **24** *tantumque* (3728), **25** *vt ne El-* (3731), **26** *Quin
  etiam* (3735): each shown by the top of a *2* in the gutter beside its line, the second digit by sequence; col. 1
  (margin right, whole): **27** *et post oratio-nem* (3741), **28** *ite-rum* (3743), **29** *sic dicit Ioua: tu*
  (3749), **30** *Quapropter* (3754), **31** *animaduertamque* (3759), **32** *Igitur Ieremias* (3764). 32 verses, as the
  KJV. **Against the KJV:** **1738's 15 begins at *Baruchus Neriæ filius*** (3696; KJV 14b "So Baruch … took the
  roll"; the KJV's 15 "Sit down now" is *et hortantibus, vt sederet*, 3698, inside 1738's 15); **1738's 27 begins at
  *et post orationem*** (3741; the KJV's 27 "Then the word of the LORD came to Jeremiah, after that the king had
  burned the roll" begins at *et Ieremiam post combustum*, 3740, a line above, in 1738's 26); **1738's 29 begins at
  *sic dicit Ioua: tu volumen*** (3749; the KJV's 29 "And thou shalt say to Jehoiakim" is *atque ipsi Ioacimo Iudææ
  regi dicito:*, 3747–3748, in 1738's 28). 1750 the same in all three.
- **Ch. 37** (21 verses, as the KJV): **1** *REgnauit* (3771, drop capital), **2** *nec obtemperauit* (3775; a wide
  space after *re,*); 914 col. 0 (margin left, whole): **3** *Is rex Sedecias* (3779), **4** *Versaba-tur* (3784),
  **5** *et Pharaonis* (3786), **6** *Igitur Ioua* (3790), **7** *sic dicit Ioua Deus* (3792), **8** *Exercitus
  Pharaonis* (3795), **9** *Sic dicit Ioua: nolite* (3800), **10** *Quin licet* (3803), **11** *Profecto* (3809),
  **12** *egressus est* (3812, at the line's start, mid-sentence: *Profecto … exercitum, egressus est Hierosolyma
  Ieremias*), **13** *Sed vbi* (3814), **14** *neque Ieremiæ* (3820), **15** *qui in Ieremiam* (3824), **16** *nam ex
  eis fecerant* (3827; see below); 914 col. 1 (margin right, **cut by the scan**: only the first digit or a sliver
  shows): **17** *curauit* (3831, *1*), **18** *Sed quid in te* (3836, *1*), **19** *Et vbi sunt* (3839, a sliver),
  **20** *Et nunc* (3842, *2*), **21** *Itaque iussit* (3847, *2*), each at a wide space and the KJV's start.
  **Against the KJV:** **1738's 8 begins at *Exercitus Pharaonis*** (3795; KJV 7b "Behold, Pharaoh's army"; the KJV's 8
  "And the Chaldeans shall come again" is *reuersique Chaldæi*, 3798, inside 1738's 8); **1738's 16 begins at *nam ex
  eis fecerant carcerem*** (3827; the numeral level with *scribæ Ionathanis; nam ex eis fe-*, a wide space after the
  semicolon; KJV 15b "for they had made that the prison"; the KJV's 16 "When Jeremiah was entered into the dungeon" is
  *Quum Ieremias*, 3828, the next line, also after a wide space; 1750's *16* stands beside the same line). Otherwise
  in step.
- **Ch. 38** (28 verses, as the KJV): **1** *AVdiuit* (3855, drop capital); 914 col. 1 (margin cut): **2** *sic dicit
  Ioua: qui man-serit* (3860), **3** *Sic dicit Ioua, venturam* (3864, a sliver at the edge), **4** *Hanc ob rem*
  (3867, a sliver), **5** *Quibus rex Sede-cias* (3874, nothing shows): placed at the wide spaces and the KJV's starts,
  as 1750; 915 col. 0 (margin left, whole): **6** *Tum illi captum* (3878), **7** *Sed Abdemelchus* (3884), **8**
  *egreditur* (3887), **9** *domine rex* (3890), **10** *Tum rex Ab-demelecho* (3895), **11** *Itaque Abdemelchus*
  (3900), **12** *mo-nuitque* (3904; numeral level with *Ieremiam in fossam demisit, mo-*, a wide space before
  *mo-*), **13** *subduxerunt* (3908; see below), **14** *Deinde rex* (3910), **15** *Cui Ieremias* (3915), **16** *Tum
  rex Sedecias* (3919), **17** *Et Ieremias Sede-ciam* (3924); 915 col. 1 (margin right, whole): **18** *Sin non
  exiueris* (3930), **19** *At rex* (3933), **20** *Non traderis* (3936), **21** *Quod si exire* (3939), **22** *Omnes
  mulie-res* (3941), **23** *Tum omnes tuæ* (3947), **24** *Et Sedecias* (3952), **25** *Quod si primates* (3954),
  **26** *di-ces eis* (3959), **27** *Igitur quum* (3962), **28** *Man-sit* (3967). **Against the KJV:** **1738's 13
  begins at *subduxerunt*** (3908; the numeral level with *extrahentes, subduxerunt ex fos-*, the wide space after
  *extrahentes,*; 1750 the same line; the KJV's 13 "So they drew up Jeremiah with cords" is *illi, eum funibus
  extrahentes*, 3907, in 1738's 12). The KJV's 38:28b "and he was there when Jerusalem was taken" is not in 1738's 38
  (which ends *quo capta Hierosolyma est.*); 1738's 39:1 opens *Quæ quidem capta …* (reader 15): for the
  versification.

### Letters lost in the gutter or to the scan

- **913 col. 0** (gutter, left; the edge of 912 over the fold): from row 3715 down the first letter or two of the
  lines are lost or half there, written whole from what shows, the hyphenation, 1750 and the sense: 3715 *n|unt.* (the
  *n* half), 3721 *r|e.* (*lege-/re.*), 3722 *r|io*, **3723 *e|um foculo*** (only *um* clear; 1750 *ante eum foculo*;
  the vote *tum*), 3724 *a|ut*, 3725 *p|ro*, 3726 *i|gnem*, 3727 *l|umen*, 3728 *t|ur;*, **3729 *s|ua vestimenta***
  (only *ua*, the *u* half; 1750 *sua*; the vote *Ita*), **3730 *gi|ique*** (*re-/giique*: the *g* half, then *iique*;
  1750 *regiique*; the vote *pique*), 3731 *o|rationem*, 3732 *n|athani* (*El-/nathani*), 3733 *r|iæ* (*Gama-/riæ*),
  3734 *h|ortantibus* (*de-/hortantibus*), 3735 *Q|uin* (the *Q* half). The numerals 17–21 are wholly lost, 22–26 show
  only the top of the *2*.
- **914 col. 1** (the scan cuts the right edge): line ends whole, but the margin numerals 17–21 and 38:2–5 show only a
  first digit or a sliver (above).
- 913 col. 1, 914 col. 0, 915 both columns: whole.

### Misprints and odd forms kept as printed

- **3967 *se abstinerunt,re inaudita*** (38:27): *abstinerunt* without the *u* (4×; 1750 *abstinuerunt*), letter-spaced
  *a bstinerunt*; a misprint, kept (decision 58). The comma tight before *re*.
- **3735 *Ierameeli*** (36:26; *ee*, both *e* with eye and bar at 4×; 1750's OCR *Ieramecli*); the line heavily inked.
- **Abdemelchus / Abdemelecho**: 3884 *Sed Abdemelchus* and 3900 *Itaque Abdemelchus* (38:7, 11), but 3895–3896 *Ab-/
  demelecho* (38:10); 1750 *Abdemelechus* in all three; the summary of ch. 39 *Abdemelechum*. Kept as printed.
- Lower case as printed: 3815 *beniamiticam* (37:13), 3889 *beniamitica* (38:7); but 3813 *Beniamitidem* (37:12)
  capital (1750 *beniamitidem*).
- 3787 *erat ex Aegypto* (37:5; *exAegypto* set tight, *A* and *e* separate, not *Æ*), 3797 *Aegyptum*, 3885
  *Aethiops* (the *t* broken), 3896 *Aethiopi*.
- 3747 *combussit Ioacimus Iudææ rex* (36:28): the first *æ* broken (half its strokes, at 2× looks like an italic
  *a*); written *Iudææ*, as in 3748 and 3755.
- 3737 *vt Baruchum* (36:26): *ru* weakly inked (a faint trace at 3×), written whole.
- 3748 *dicito:* (the *t* weak); 3750 *esse* (the *s* faint); 3775 *ipse,* (the *e* faint, then the comma).
- **3760 *seruos,*** (36:31): the comma is a small subscript blob shaped like an *a* (5×), not the usual tailed comma;
  written as a comma (1750 *seruos,*).
- 3729–3730 *conciderent rex re-/giique omnes* (36:24): *regiique* as printed (= *regii* + *que*).
- Commas with no space after them, kept: 3697 *filius,volumen*, 3716 *illud,ex*, 3743 *Ieremiæ,sic*, 3869
  *quæsumus,is homo,qui* (the second comma thin), 3897 *iis,qui*, 3901 *hominibus,iuit*, 3955 *audiuerint,teque*,
  3960 *eis,te*, 3961 *se,ne*, 3967 *abstinerunt,re*.
- **Full stops set tight**: 3789 ***dæi.qui*** (37:5; a round point on the line, 6×; the sense wants a comma: kept),
  3813 ***Beniamitidem.vt*** (37:12; a small round point on the line beside the heavy commas of *Pharaonis,*, 4×;
  1750 *beniamitidem; vt*).
- Words set tight, written with the space: 3687 *exposuit eis*, 3787 *ex Aegypto*, 3884 *Sed Abdemelchus*, 3929 *hæc
  vrbs*.
- **Stops read at 4–8×** (this type's full stop and the lower dot of its colon often carry a thin hairline hook; I read
  a round dot with a hairline hook as a point, a heavy curved tail as a comma or semicolon, comparing on the same
  column): 3795 *misit.*; 3828 ***carcerem.*** (a small light dot with a short hook, beside the heavy comma of
  *Pharaonis,*; capital *Quum* follows; 1750 *carcerem.*); 3834 *effatum.*; 3852 *custodiæ.*; 3872 ***adloquendo.***
  (a faint small point; 1750 the same); 3874 *malo.*; 3884 *cænum.*; 3952 ***cremabit.*** (dot with a hook; capital
  *Et* follows; 1750 *cremabit.*); 3970 *est.*. Colons (the lower dot with at most a hairline hook, against the heavy
  semicolons of *exposuero;* and *dero;* on the same column): 3868 ***dixerunt:*** (914), 3889 ***adloquitur:***, 3906
  ***supponeret:***, 3909 *sa:*, 3913 ***est:***, 3915 *Ieremias:*, 3917 *me:*, 3920 *iurat:*, 3925 *adloquitur:*,
  3927 *rum:* (915). Semicolons: 3827 *Ionathanis;*, 3861 *vrbe;*, 3863 *exiuerit;*, 3916 *exposuero;*, 3918 *dero;*,
  3928 *exiueris;*, 3930 *exiueris;*, 3728 *tur;*.
- Stray marks not written: 3822 a thin hairline before *au-*; 3865 a slanting speck below the line between *hanc* and
  *in* (not a comma: no head at the baseline; 1750 *hanc in*); 3870 a brown stain (not ink) between *vrbe* and
  *militum*; 3914 a raised point between *te* and *quiddam*; 3951 a small point before *hanc*; 3709 the *i* (*Et
  proceres: i, inquiunt*) is a plain *i* with a blotted dot (6×), not an accent.

### Paragraph indents and drop capitals

No paragraph indent on the six columns (913 col. 0's left edge is in the gutter from 3715 down, but its lines run on
mid-sentence; the others' left edges seen whole). Drop capitals: row 3771 ***REgnauit*** (37:1; R over three lines,
*E* capital; 3772–3773 set in beside it), row 3855 ***AVdiuit*** (38:1; A over three lines, *V* capital; 3856–3857
set in beside it).

### Footnotes

None on 913–915 (no call in the text, nothing at the page feet).

### G./L./H. marks and asterisks

No G./L./H. marks. **One asterisk** with no note: row 3848 (37:21) ***\*eique*** (*poni Ieremiam in atrio custodiæ,
\*eique quotidie panis vnus dabatur*): taken out. No footnote on 914 answers it.

### Rows lost, added, removed

- **Removed (6)**: 3682, 3683 (913's running head); 3765 (joined into 3764, one printed line); 3854 (ch. 38's summary
  line *per vatem prædicta.*); 3875, 3876 (915's running head).
- **Added (5)**: col. 1 halves of 3713 and 3714 (`+ 913 1 900`, `901`: *sumtum aliud volumen tradidit Ba-*, *rucho,
  Neriæ filio, notario, in*); 914 col. 1's last line *cias: is vero vobis est in manu, in-* and catchword *quit;* (`+
  914 1 900`, `901`); signature and catchword *Ggg 5 Qua* (`+ 915 1 900`).
- **Moved out of order** (for `merge.py`'s `MOVED`): **3720** (written *liis.*, placed at 913 col. 1 line 89 after
  3769; the vote has it as 913 col. 0 line 89 between 3719 and 3721).
- **Corrected chapter row**: 3853 `\c 36` → `\c 38`.
- Each column's lines counted against the page (913 col. 0 51, col. 1 36 + 7 under the summary; 914 col. 0 51,
  col. 1 23 + 21; 915 col. 0 51, col. 1 43). Words the vote lost or garbled, restored from the page: 36:12
  *Elnatha-/nem*; 36:14 *quod, audiente populo, le-/gisset* (vote *audiente, popu-/lo gisfet*); 36:22 *eum foculo*
  (vote *tum*); 36:24 *sua vestimenta* (vote *Ita*), *re-/giique* (vote *pique*); 36:30 *Non erit ex eo, qui sedeat*;
  37:3 *Iu-/chalem*, *Maasiæ filium*; 37:5 *erat ex Aegypto*; 37:18 *aut in tuos* (vote *am in tuos*); 38:4
  *totiusque* (lost); 38:5 *cias: is vero vobis est in manu, in-/quit* (lost); 38:6 *custo-/diæ, et* (vote *t*);
  38:9 *hunc animum* (vote *nunc*); 38:12 *illi, eum funibus* (vote *cum*); 38:27 *abstinerunt,re inaudita* (vote *se
  abitinerunt,re Man.*).

### Wording doubts (1738 against 1750)

1750 follows 1738 word for word through my range but in one place: **38:27** 1738 *abstinerunt* / 1750
*abstinuerunt* (1738 misprinted; kept). Names and spelling only: 36:26 *Ierameeli* / *Ieramecli* (OCR), *Quin etiam* /
*Quinetiam*; 38:7, 11 *Abdemelchus* / *Abdemelechus*; 37:12 *Beniamitidem.vt* / *beniamitidem; vt*; 37:16
*Ionathanis;* / *Ionathanis:*; 38:4 *dixerunt:* the same. Stops only elsewhere: 36:13 *orationem, quam, Barucho* /
*orationem, quam Barucho*; 36:14 *quod, audiente populo, legisset* / no commas; 36:16 *Atque illi, audita* / *Atque
illi audita*; 38:25 *primates, me tecum esse locutum, audiuerint* / *primates me … locutum audiuerint*; 38:28 *diem,
quo* / *diem; quo*.

### Omission check (against the KJV, verse by verse)

Every verse of 36:12–38:28 is there, each clause accounted for: 36:14 "the son of Nethaniah, the son of Shelemiah, the
son of Cushi" *Nathaniæ filium, Selemiæ nepotem, Chusis pronepotem*; 36:23 "three or four leaves … with the penknife"
*tribus aut quatuor paginis … scalpro librario*; 36:26 the three names *Ierameeli Amelechi, Saraiæ Azrielis,
Selemiæ Abdeelis filio*; 37:21 "out of the bakers' street" *ex foro pistorio*; 38:1 the four names; 38:6 "Malchiah
the son of Hammelech" *Melchiæ regis filii*; 38:11 "under the treasury" *sub cellam*; 38:22 "thy feet are sunk in
the mire, and they are turned away back" *pedibus in cænum demersis, illis retro regressis*. Nothing lost by my
reading. The only thing the page "lacks" is 38:28b "and he was there when Jerusalem was taken", which Castellio sets as
the opening of 39:1 (*Quæ quidem capta …*, reader 15's leaf): a versification point, not an omission.

### Uncertain (for Claude to check on the page)

1. **913 col. 0's gutter letters** (rows 3715–3735, above), chiefly **3723 *eum foculo*** (vote *tum*), **3729 *sua
   vestimenta*** (vote *Ita*) and **3730 *giique*** (vote *pique*): supplied from the fragments, 1750 and the sense.
2. **36:17–21 placed by sense** (913 col. 0, rows 3703–3715; numerals wholly in the gutter); 36:22–26 by the top of a
   *2*.
3. **37:16 at *nam ex eis fecerant*** (3827; KJV at *Quum Ieremias*, 3828) and **38:13 at *subduxerunt*** (3908; KJV
   at *illi, eum funibus*, 3907): numerals level with these lines, placed at the wide spaces in them.
4. **Stops**: 3828 *carcerem.* and 3952 *cremabit.* (light dots with a hook, before capitals; could be read as
   commas); 3789 *dæi.qui* and 3813 *Beniamitidem.vt* (points where the sense wants commas); the colon/semicolon set
   3868, 3889, 3906, 3913 (read as colons by the hairline hook).
5. **3760 *seruos,*** (the comma an *a*-shaped blob).
6. **914 col. 1's numerals** 17–21 and 38:2–5 (edge cut; placed by first digits, wide spaces and the KJV).

### Summary

289 rows written (290 of the range, 6 removed, 5 added), 234 changed from the vote; 36:12–38:28; `\c 37` right, the
vote's `\c 36` at 3853 written `\c 38`, `\c 39` right; for `merge.py`'s `MOVED`: **3720**.

## Reader-15


I read every row on the whole page images (`1738-page-0916/0917/0918.jpg`), and looked at the foot of 0915 too. I
viewed each page at 0.4× for the layout, then each column in bands of about eight lines at 1.1–1.3×. I zoomed
doubtful letters, stops, footnote calls and letters, f/ſ, dots on *i* and the margin numerals at 2–6×, and looked at
the margins and gutters separately (normalized contrast for the cut ones). I used the reading sheets only for their
labels. Sheet 281 begins with reader 14's rows; I kept strictly to rows 3972–4261. **1750
(`sources/archive/1750/text.txt` lines 118605–119085) is close to line for line with 1738 here for ch. 39–40, less so
after**, and I used it as a check on wording and verse starts. Wikisource has none of my range. The doubts file has
no place on 916–918.

**The foot of 915** (reader 14): col. 1 ends 38:28 *… quo capta Hiero-/solyma est.*; below a rule come *CAPVT XXXIX.*
(the vote's `\c 39`, row 3971, reader 14's) and its italic summary (*Hierosolymæ expugnatio per Chaldeos. Regis fuga,
captiuitas, deportatio. Cædes nobilium Iudæorum. Excæcatus rex Hierosolymæ. Pro vate rex Chaldæus. Abdemelechum
conseruans Deus.*), then signature *Ggg 5* and catchword *Qua*. None of these is in the vote, and all are reader
14's. **No footnote on 915**, and nothing runs over onto 916. So chapter 39's heading and summary are not in my range,
and no summary rows open it.

### Leaves and what is on them

- **916** (p. 842, verso; running head *842* / *IEREMIAS.* / *Cap. 39. 40.*): col. 0: rows 3972–4022 (39:1 *QVa*
  (drop capital Q over three lines) – 39:13 *… omnesque Baby-*). Col. 1: vote rows **4023** `IEREMIAS.` and **4024**
  `#11 Cap. 39. 4` are the running head: **removed**. Then rows 4025–4043 (39:13 *loniæ regis* – 39:18 *… inquit
  Ioua.*), a rule, *CAPVT XL.* (`\c 40`, row 4044, right) and its italic summary (*Hostis ad vatem. Ieremias manicis
  absolutus cum viatico. Ad Godoliam dissipati. Iohannes ad Godoliam contra Ismaelem. Rex ad sicarium pro Ismaele.*;
  not in the vote). Then rows 4045–4068 (40:1 *SErmo* (drop capital S) – 40:5 *… Ahicami fili-*). **The column's last
  line *um, Saphanis nepotem, quem vr-* is not in the vote**: added `+ 916 1 900`. The catchword *bibus* is added `+
  916 1 901`. No signature, no footnote.
- **917** (p. 843, recto; *Cap. 40. 41.* / *IEREMIAS.* / *843*, not in the vote): col. 0: rows 4069–4118 (40:5
  *bibus Iudææ* – 40:14 *… venerunt, eumque*). The column lies in the gutter: its margin numerals from 40:8 on and
  the first letter or two of its lower lines are hidden (below). Col. 1: rows 4119–4132 (40:14 *certiorem* – 40:16
  *… falsum dicis.*), a rule, *CAPVT XLI.* (`\c 41`, row 4133, right) and its summary (*Ismael Godoliam interficiens.
  Eiusdem falsæ lacrimæ. Aduenientes ab Ismaele sicario trucidati. In fossam proiecti. In Ismaelem Iohannes. Ismaelis
  euasio.*; not in the vote). Then rows 4134–4162 (41:1 *SEptimo* (drop capital S) – 41:7 *… trucidauit eos
  Ismael*). Footnote *h) lugentes.* is set across the foot, under col. 0 (not in the vote): added `+ 917 1 900`.
  Catchword *vna* is row 4163 (917 col. 1 line 103 in the vote, in place), written `% vna`. No signature.
- **918** (p. 844, verso; *844* / *IEREMIAS.* / *Cap. 41. 42.*): col. 0: rows 4164–4213 (41:7 *vna cum suis* – 41:17
  *… occidisset Ismael.*). Then footnote *i) suaue siue acerbum.*, set under col. 0: **vote row 4214** (`0 fusut siua
  acerbum.`, labelled 918 col. 0 line 54), **moved** after col. 1's last row as `4214 918 1 900 % i) suaue siue
  acerbum.` Col. 1: vote row **4215** `Cap. 4M*.` is the running head: **removed**. Then *CAPVT XLII.* (`\c 42`, row
  4216, at the head of col. 1, right) and its summary (*Ad populum supplicem vates. Adflictorum promissa pia. Ad
  Iouam Ieremias. Exauditus vates pro populo. In Aegyptum non eundum.*; not in the vote). Then rows 4217–4261 (42:1
  *ACcesserunt* (drop capital A) – 42:12 *… commouebo eius*). Catchword *mise-* added `+ 918 1 901`. No signature.
  The page's right edge cuts col. 1's margin numerals (below).

Otherwise the vote's leaf and column labels match the pages. **No joined rows.** Every page line has its own row.
I counted each column's lines against the page: 916 col. 0 51, col. 1 19 + 25; 917 col. 0 50, col. 1 14 + 29; 918
col. 0 50, col. 1 45. The vote's skips in line numbers (917 col. 1 88 → 90) lose nothing.

**Chapter rows.** `\c 40` (4044, 916 col. 1), `\c 41` (4133, 917 col. 1) and `\c 42` (4216, 918 col. 1) each stand
where the page's *CAPVT* stands. All three are kept unchanged. No heading or summary lines were left as text rows.

### Verse numbers

The vote's numbers were wrong in many places. Examples: ch. 39 `#2 obsedisset`, `#3 Quibus`, `#4 rex Reblathæ`,
`#11` on the running head, `#12 Se-phanis`; ch. 40 `#8 ipsi`, `#9 Iohannes vero`, `#10 Quibus`; ch. 41 `#8
Nathaniæ`, `#11 Iohannes`; ch. 42 `#3 audio`, `#4 siue malum`. I placed every `#N` again from the margins. Where a
margin is lost, I placed the number by its fragment, the sequence and the sense. On these leaves the numerals stand
beside their line or about half a line low.

- **Ch. 39** (18 verses, as the KJV; margin left of 916 col. 0 and right of col. 1):
  - Col. 0: **1** *QVa* (3972). **2** *quum quidem eius-* (3975): the numeral stands beside *sis die nono, quum
    quidem eius-*, a line that opens mid-word; the only break in it is the wide space after *nono,*. 1750 has the 2
    beside the same line. **3** *ingressi* (3980). **4** *Quibus visis* (3986). **5** *Sed eos* (3991). **6** *Is
    Babyloniæ rex* (3997). **7** *tum ipsum* (4000). **8** *Regiam* (4003). **9** *Reliquias* (4006). **10**
    *relictis* (4011). **11** *Mandauit* (4013): the numeral stands beside *autem Nabuchodonosor*, so the verse begins
    on the line above at the sense break. **12** *vt eum arcesseret* (4016). **13** *Itaque curauit* (4019); its
    numeral is printed with an old-style 3 that looks like *19*.
  - Col. 1: only the first digit *1* of each numeral shows before the page edge; I placed them by sequence. **14**
    *eumque Godoliæ* (4027). **15** *Ieremiam autem* (4030). **16** *i, et Abdemele-* (4032). **17** *Sed te* (4037).
    **18** *quin te ita* (4040).
  - **Against the KJV:** Castellio reverses the dates. **1738's 1** (*Qua quidem capta, (irruptum est … quarti mensis
    die nono,*) holds the KJV's 2 (eleventh year, fourth month, ninth day). **1738's 2** (*quum quidem … anno nono,
    mense decimo, Nabuchodonosor … obsedisset,)*) holds the KJV's 1. From 3 on, 1738 is in step.
  - **The KJV's 39:4–13 (absent from the Septuagint) is all on the page**, in the Hebrew's place and order. *Quibus
    visis, Sedecias … aufugerunt* is 4, then the flight, the blinding, the burning, the exile and the poor left
    behind (4–10), Nebuchadnezzar's charge about Jeremiah (11–12) and the officers fetching him (13).
- **Ch. 40** (16 verses, as the KJV):
  - 916 col. 1 (margin right): **1** *SErmo* (4045). **2** *Ioua Deus tuus* (4053). **3** *quo-niam* (4055). **4**
    *Nunc ego* (4058). **5** *Quumque Iere-mias* (4065).
  - 917 col. 0 (margin left, in the gutter): **6** *Ita venit* (4074). **7** *Ceterum quum* (4078). **8** *venerunt
    Maspham* (4087): no numeral to be seen, even at normalized contrast; placed by sense, at the main verb after 7's
    *quum* clause (the KJV's 8 "Then they came"). **9** *Quibus eorumque* (4093): no numeral to be seen; placed by
    sense and by 1750, whose 9 stands beside *ipsi eorumque homines. Quibus co-*. **10** *Equi-dem* (4098): only a
    fragment *1* shows beside *uientes*. **11** *Omnes quoque* (4104). **12** *reuersi sunt* (4111). **13** *Iohannes
    vero* (4115).
  - 917 col. 1 (margin right): **14** *Quibus non creden-te* (4122). **15** *vis vt eam* (4125). **16** *Cui Go-dolias*
    (4130).
  - **Against the KJV:** **1738's 3 begins at *quoniam*.** The KJV's 3 "Now the LORD hath brought it" begins at *et, vt
    prædixerat, intulit* (4054), in 1738's 2. **1738's 14 begins at *Quibus non credente*** (KJV 14b, "But Gedaliah
    believed them not"); the KJV's 14 is *eumque certiorem fecerunt* (4118), in 1738's 13. **1738's 15 begins at *vis
    vt eam*.** The KJV's 15 "Then Johanan … spake to Gedaliah" is *Iohannes Careæ filius eum Masphæ clanculum sic est
    adloutus:* (4123–4125), in 1738's 14. 1750 places 3, 14 and 16 as 1738 does.
- **Ch. 41** (17 verses; the KJV has 18):
  - 917 col. 1 (margin right): **1** *SEptimo* (4134). **2** *sur-git* (4140). **3** *Itemque* (4146). **4** *Secundo
    die* (4149). **5** *vi-delicet octoginta* (4152). **6** *Quibus Ismael* (4156). **7** *Deinde vbi* (4161).
    - For 5: the numeral stands half a line below *Sichema, Silunte et Samaria, vi-* (the same offset as the 4's below
      *Secundo die*, zoom 2×). The only break in that line is the wide space after *Samaria,*.
  - 918 col. 0 (margin left): **8** *Inuenti* (4165). **9** *Fossa autem* (4172). **10** *Deinde reliquum* (4179).
    **11** *Sed Iohannes* (4186). **12** *adhibitis* (4190; wide space after *filius,*). **13** *Ac Iohan-nem* (4194).
    **14** *Is-mael autem* (4198). **15** *Iohannes omnesque* (4201). **16** *videlicet viros* (4206; wide space after
    *Gabaone,*). **17** *ibique* (4209; wide space after *Bethlehemam,*).
  - **Against the KJV:**
    - **1738's 5 begins at *videlicet octoginta*.** The KJV's 5 "That there came certain from Shechem" is *aduenerunt
      homines a Sichema* (4151), in 1738's 4.
    - **1738's 13 = KJV 13–14.** *læti ad Iohannem reuerterunt* covers both "they were glad" and "returned".
    - **1738's 14 = KJV 15.**
    - **1738's 15 = KJV 16a.** **1738's 16** (*videlicet viros milites … venerunt in Geruthchamaam, qui locus est apud
      Bethlehemam,*) **= KJV 16b–17a.** **1738's 17** (*ibique commorati sunt, vt Aegyptum peterent, Chaldæorum metu
      …*) **= KJV 17b–18.**
- **Ch. 42** (to 42:12; margin right of 918 col. 1, cut by the page edge). I saw fragments at normalized contrast
  beside *mi-* (4217), *et* (4221), *os-* (4227), *inquit:* (4230), *At-* (4234), *ma-* (4239), *diebus,* (4244),
  *Io-* (4245) and *sic* (4249, with a tick beside 4250). None shows beside 4252, 4256 or 4261.
  - **1** *ACcesserunt* (4217). **2** *et cum eo egerunt* (4221). **3** *vt nobis os-tendat* (4227). **4** *Quibus
    Ieremias* (4230). **5** *At-que illi* (4234). **6** *siue id bonum* (4239; wide space after *esse,*). **7** *Igitur
    peractis* (4244). **8** *Io-hannem* (4245; wide space after *adlocuto,*).
  - **9** *sic dicit* (4249): a fragment beside the line *ximum,euocat, et sic adfatur: sic*, which opens mid-word. I
    placed it after the colon and the wide space. The KJV's 9 begins at *et sic adfatur* (after *euocat,*); see
    uncertain.
  - **10** *Si remanseritis* (4252), **11** *Ne metuite* (4256), **12** *et erga vos* (4261): no fragment for these;
    placed by sense at the KJV's starts (the KJV's 12 "And I will shew mercies unto you" = *et erga vos eam
    commouebo*).
  - Otherwise in step with the KJV as far as 42:12. 42:12 runs on to 919.

### Letters lost in the gutter or to the scan

- **917 col. 0** lies in the gutter. From about row 4098 down, the first letter or two of each line is hidden or shows
  only as a sliver. I wrote them from the sense, the visible slivers and 1750:
  - 4099 *dem*, 4100 *præsto*, 4101 *vos*, 4102 *percipite*, 4103 *quæque*, 4104 *lite*, 4105 *apud*, 4106 *mæos*;
  - 4107 *terris*, 4108 *byloniæ*, 4109 *dæos*, 4110 *filium* (*fi* hidden), 4111 *cisse*, 4112 *cis*, 4113
    *Maspham*;
  - 4114 *ad*, 4115 *plurimum*, 4116 *vero*, 4117 *duces*, 4118 *ad*, and the note's letter *h*, of which only *)*
    shows (the letter from its call in col. 1).
  - The margin numerals 8 and 9 are hidden entirely, and 10 shows only a fragment.
- **916 col. 1 and 918 col. 1**: the page's right edge cuts the margin numerals (916: only the first digit *1* of 14–18;
  918: fragments only). The text of both columns is whole.

### Misprints and odd forms kept as printed

- **4125 *ad-/loutus:*** (40:15): no *c* (3×). 1750 *adlocutus*. Kept as printed.
- **4147 *qui Masphæ eum illo Godolia erant*** (41:3): an *e* with its eye and bar, like the *æ* beside it (3.5×). A
  misprint for *cum* (1750 *cum*). Kept.
- **4124 *eum Masphæ clanculum*** (40:15): *eum* (an *e*, 3.5×; vote *cum*, 1750 *eum*). The sense ("spake to him")
  agrees.
- **ſ, not f** (nub on the left only, nothing crossing to the right, 3–5×): 3982 and 3984 ***Sareser*** (39:3), 4021–4022
  ***Sare-/ser*** (39:13), 3983 *Sarsachimus*, 4021 *Nabu-/sazbazus*, 4254 ***conseram vos*** (42:10, KJV "I will
  plant you"). The vote and 1750's OCR have *f* in all of them.
- Lower case as printed: 3993 *in hierichuntiis campis*, 3996 *in hemathensem terram*, 4097 *babylonio regi* (1750
  the same).
- Commas with no space after them, kept: 3974 *vndecimo,quarti*, 3976 *regis,anno*, 3982 *media,Neregal*, 3992
  *Chaldæi,Sedeciam*, 3999 *et,eo* and *filios,et*, 4002 *catenis,Babylonem*, 4036 *bona,eaque*, 4081
  *minibus,Godoliam*, 4088 *filius,Iohannes*, 4157 *Ismael,Nathaniæ filius,Maspha*, 4158 *obuiam,flens*, 4159
  *inuitauit,vt*, 4167 *petierunt,ne*, 4207 *spadones,ve-*, 4223 *quæsumus,exorari te,vt*, 4236
  *esto,(inquiunt,Ieremiam*, 4246 *hannem,Careæ*, 4249 *ximum,euocat*, 4253 *terra,construam*. Also 4158
  *eundum:atque* (a colon set tight).
- Words set tight, written with the space: 4065 *ac placebit*, 4068 *reuertere ad*, 4081 *Godoliam Ahicami*, 4176
  *propter Baasam*, 4257 *regem Babyloniæ*, 4260 *ab illius*, 4077 *inter eos*.
- 3972 *(irruptum*: the page sets a space after the parenthesis (*capta, ( irruptum*). I wrote it without the space,
  as the other readers write *(quem*, *(inquit*.
- 3989 *via,*: the *a* is damaged and looks like a *z* (vote *vi2*); *via* by its shape and the sense.
- 4068 *fili-*: the *fi* ligature is blotted and looks like *ffli* (2×). 4022 *Baby-*: the hyphen is short and round,
  at mid-height like the other hyphens of the column (6×; vote *Baby.*).
- 4072 *videbitur*: the dot of the first *i* is an oblique dash slanting like an acute (4×), where the second *i*'s
  dot is round. Written plain, as reader 13's *cæli* and reader 12's *meri-*. See uncertain.
- 4255 *pœnitet* (œ ligature); 4033 *Aethiopi*, 4210 *Aegyptum* (A and e separate).
- **4229 *agamus.*** (42:3): a round point on the baseline with a short hook (4×). The commas of the column have a
  heavy tail well below the line (*reliquiis ,* four lines up). Read as a full stop (vote *agamus,*; 1750
  *agamus.*); *Quibus* follows with its capital.
- **4226 *ex multis vt tute*** (42:2): no comma after *multis* (4×; 1750 *multis, vt*).
- Stray marks not written:
  - 4059: a thin slanting hairline between *hodie* and *manicis* (2.5×; vote *hodie manicis*).
  - 4065: a faint dot between *ito.* and *Quumque*.
  - 4152: a slanting speck above the *S* of *Silunte*.
  - 4173: a pale brown comma-shaped mark between *hominum* and *cor-* (4×), far paler than the type; see uncertain.
  - 4190: a brown fleck after *filius,* (4×; the vote's `*`). It is paper, not ink, and **not an asterisk**.
  - 4193: a faint vertical mark before *fluui-*.
  - 4255: a speck between *pœnitet* and *me*.
- The vote's other misreadings, restored from the page:
  - 4050 *rele-/gabantur* (vote *reie-*); 4056 *nec ei*; 4074 *munus* (vote *5mtmus*); 4085 *nuissimos quosque*.
  - 4091 *phatitæ*; 4119–4120 *Ammo-/nitarum*; 4138 *Maspham*; 4153 *delicet octoginta* (vote *deliceto6roginta,&*);
    4156 *in ædem Iouæ* (vote lost *ædem*).
  - 4170 *ille se ab eis*; 4209 *cus est* (vote `* ens`); 4213 *rege impositum*.
  - **4253–4254 *remanseritis in ista terra,construam / vos, non diruam: conseram vos,*:** the vote moved
    *construam* to the next line.

### Paragraph indents and drop capitals

No paragraph indent on the six columns. I saw each left edge whole except 917 col. 0's lower lines in the gutter,
which as far as the slivers show are flush. Each chapter opens with a drop capital over three lines, the next two
lines set in beside it:
- row 3972 ***QVa*** (39:1);
- row 4045 ***SErmo*** (40:1);
- row 4134 ***SEptimo*** (41:1);
- row 4217 ***ACcesserunt*** (42:1).

### Footnotes

Two notes, *h)* and *i)*, the letters running on from 912's *g)* (reader 13). Each is set at the page foot under col.
0 and is written as its own row after col. 1's last row and before the catchword.

- **h)** (917; call in col. 1, row 4153, a small italic *h* before ***rasis*** (*videlicet octoginta, ʰ rasis barbis*,
  41:5), taken out; 4×): `% h) lugentes.` The note's *h* is hidden in the gutter (only *)* shows). Added `+ 917 1 900`.
- **i)** (918; call in col. 1, row 4239, a small italic *i* before ***bonum*** (*siue id ⁱ bonum, siue malum*, 42:6),
  taken out): `% i) suaue siue acerbum.` The *e* of *siue* is blotted (3.5×) and looks like *o*; the vote read
  *siua*. This is vote row 4214, moved (above).

### G./L./H. marks and asterisks

None on these leaves. The vote's `*` at 4190 is a brown paper fleck, and its `*` at 4201 is the blotted *s* of
*comites*.

### Rows lost, added, removed

- **Removed (3)**: 4023, 4024 (916's running head), 4215 (918's running head).
- **Added (4)**:
  - 916 col. 1's last line *um, Saphanis nepotem, quem vr-*, lost by the vote (`+ 916 1 900`);
  - catchword *bibus* (`+ 916 1 901`);
  - note *h)* (`+ 917 1 900`);
  - catchword *mise-* (`+ 918 1 901`).
- **Moved out of order** (for `merge.py`'s `MOVED`): **4214** (note *i)*, from 918 col. 0 line 54 to after row 4261,
  as `918 1 900`). Catchword 4163 *vna* stays in place.

### Wording doubts (1738 against 1750)

1750 follows 1738 word for word here except:

- **40:10** 1738 ***qui ad nos venerint*** / 1750 *qui ad vos venerint*. The Hebrew and the KJV have "which will come
  unto us": 1738 is right; 1750 changed it (or its OCR misread it).
- **41:3** 1738 ***eum illo Godolia*** / 1750 *cum illo Godolia*: 1738 misprints, kept.
- **40:15** 1738 ***adloutus*** / 1750 *adlocutus*: 1738 misprints, kept.
- **42:2** 1738 *ex multis vt tute* / 1750 *ex multis, vt tute* (a stop only).

Spelling and stops only: 39:2 *regis,anno* / *regis anno*; 39:6 *et,eo spectante, eius filios,et omnes* / *et eo
spectante, eius filios, et omnes*; 40:4 *ire, veni* the same; 42:3 *agamus.* the same.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of 39:1–42:12 is there, each clause accounted for, and the page has **all of the KJV's 39:4–13** (which
the Septuagint lacks). Some clauses are rendered by single phrases of Castellio's:
- 39:3's six names as *Neregal, Sareser, Samgarnabo, Sarsachimus, Rabsaris, Neregal, Sareser, Rabamagus*;
- 40:1 "Jerusalem and Judah" as *Hierosolymitanos Iudæosque*;
- 40:5 "a ration and a gift" as *viaticum et munus*;
- 41:1 "one of the king's chief officers" as *regiique optimates*;
- 41:9 "because of Gedaliah" as *secundum Godoliam*;
- 41:16 "from Mizpah" as *Maspha*;
- 42:2 "May our petition come before you" as *patere … exorari te*.

Nothing was lost by my reading, and nothing is missing from the page.

### Uncertain (for Claude to check on the page)

1. **39:2 at *quum quidem*** (3975, 916 col. 0): the numeral stands beside a line that opens mid-word; I placed it
   after the wide space. This puts the KJV's 39:1 (ninth year, tenth month) in 1738's 2 and the KJV's 2 in 1738's 1.
2. **40:8 *venerunt* (4087) and 40:9 *Quibus* (4093)**: both numerals are hidden in 917's gutter; placed by sense and
   1750.
3. **41:5 at *vi-delicet*** (4152): the numeral half a line below *Samaria, vi-*. The KJV's 5 begins at *aduenerunt*
   (4151).
4. **42:9 at *sic dicit*** (4249): the KJV's start is *et sic adfatur* in the same line. 42:5–12 are placed from cut
   fragments (5–9) or by sense alone (10–12): 918 col. 1's margin is cut by the page edge.
5. **4173 *hominum cor-*** (41:9): a pale comma-like mark after *hominum*, not written (vote *hominuny*; 1750 no
   comma).
6. **4072 *videbitur*** (40:5): a slanting dot on the first *i*, written plain.

### Summary

291 rows written (290 of the range, 3 removed, 4 added), 220 changed from the vote. They cover 39:1–42:12a, with
`\c 40`, `\c 41` and `\c 42` right. One row moved for `merge.py`'s `MOVED`: 4214.

## Reader-16


I read every row on the whole page images (`1738-page-0919/0920/0921.jpg`), and looked at the foot of 0918 too. I
viewed each page at 0.4× for the layout, then each column in bands of about eight lines at 1.1–1.3×. I zoomed
doubtful letters, stops, footnote calls and letters, f/ſ and the margin numerals at 2.5–7× (normalized contrast for
the cut margins and the gutter). I used the reading sheets only for their labels and kept strictly to rows
4262–4546. **1750 (`sources/archive/1750/text.txt` lines 119050–119460) is line for line with 1738 on all three
leaves**; I used it as a check on wording. Wikisource has none of my range. The doubts file has no place on 919–921.

**The foot of 918** (reader 15): col. 1 ends 42:12 *… commouebo eius*, catchword *mise-*, note *i) suaue siue
acerbum.* under col. 0. Nothing runs over onto 919. My first row continues 42:12: *misericordiam,vt vos in terram
ve-/stram reuocet.*, and 919's margin has 13 (its *1* lost in the gutter) beside *stram reuocet. Quod si*, so 42:12
ends at *reuocet.*

### Leaves and what is on them

- **919** (p. 845, recto; running head *Cap. 42. 43.* / *IEREMIAS.* / *845*, not in the vote): col. 0: rows
  4262–4309 (42:12b *misericordiam* – 42:22 *… concupiscitis.*), 48 lines. Col. 1: a rule, *CAPVT XLIII.* (`\c 43`,
  row 4310, right) and its italic summary in four lines (*In vatem arrogantes. Hierosolymitani in Aegyptum
  confugientes. Lapides adsumti duo. Babyloniæ rex Iouæ minister. In Aegyptios victor augustus.*): **vote rows 4311
  and 4312 are its last two lines** (`Babylonia rex sen* mintfter. in Aegypti-` / `osvtflor «uguflus.`): **removed**.
  Then rows 4313–4358 (43:1 *POstquam* (drop capital P) – 43:11 *… verberatum ve-*), 46 lines. The catchword
  *niet,* is not in the vote: added `+ 919 1 900`. No footnote, no signature.
- **920** (p. 846, verso; *846* / *IEREMIAS.* / *Cap. 43. 44.*, not in the vote): col. 0: rows 4359–4367 (43:11
  *niet,* – 43:13 *… crematis.*), a rule, *CAPVT XLIIII.*: **vote row 4368 `\c 42` is written `\c 44`** (the page
  prints *XLIIII.* plainly, zoom 1.1×; 1750 misprints its heading *CAPVT XLIII.*). Its summary (*Ad Iudæos in Aegypto
  vates. Mala propter idololatriam. Viuentium Iudæorum impietas, pertinacia. Cæli regina deastricolarum numen.
  Clades Aegypti proxima.*) is not in the vote. Then rows 4369–4402 (44:1 *SErmo* (drop capital S) – 44:8 *… quo
  ad*). Col. 1: rows 4403–4452 (44:8 *commorandum* – 44:18 *… nihilque*), 50 lines. Footnotes *k)* and *l)* set on
  one line under col. 0, not in the vote: added as two rows `+ 920 1 900`, `+ 920 1 901`. The catchword *mali* is
  not in the vote (row 4453 *mali patiamur* is 921's first text line): added `+ 920 1 902`. No signature.
- **921** (p. 847, recto; *Cap. 44. 45.* / *IEREMIAS.* / *847*, not in the vote): col. 0: rows 4453–4502 (44:18
  *mali patiamur* – 44:28 *… ac qui*), 50 lines. Then footnote *m)*, set across the page foot: **vote row 4503**
  (`) ardaactdiffialia, …`, labelled 921 col. 0 line 102), **moved** after col. 1's last text row as `4503 921 1 900
  % m) …`. Col. 1: rows 4504–4519 (44:28 *ferrum* – 44:30 *… manum tradidi.*), a rule, *CAPVT XLV.* (`\c 45`, row
  4520, right; summary *Ad Baruchum Ieremiæ verba. Salus Baruchi ex ærumnis communibus.* not in the vote), rows
  4521–4539 (45:1 *SErmo* (drop capital S) – 45:5 *… vades.*), a rule, *CAPVT XLVI.* (`\c 46`, row 4540, right;
  summary *Contra Aegyptiorum copias. Chaldæi contra Aegyptios victoria. Iacobidarum consolatio, non funditus
  delendorum.* not in the vote), rows 4541–4545 (46:1 *Habitus* – 46:2 *… qui erat Charcamis*). Catchword *apud* is
  row 4546 (in place), written `% apud`. No signature.

The vote's leaf and column labels match the pages, and **no rows are joined**: every page line has its own row. I
counted each column's lines against the page: 919 col. 0 48, col. 1 46; 920 col. 0 9 + 34, col. 1 50; 921 col. 0
50, col. 1 16 + 19 + 5. The vote's skips in line numbers (heading lines) lose nothing.

**Chapter rows.** `\c 43` (4310, 919 col. 1), `\c 44` (4368, 920 col. 0, corrected from `\c 42`), `\c 45` (4520,
921 col. 1) and `\c 46` (4540, 921 col. 1) each stand where the page's *CAPVT* stands. Only 4311–4312 (ch. 43's
summary) were left as text rows, and are removed.

**Chapter 46 and the Septuagint.** The page sets *CAPVT XLVI.* straight after Baruch's chapter (45), and 46:1 opens
the oracles: *Habitus ad Ieremiam vatem sermo / Iouæ aduersus exteras gentes.* (one roman line with the margin's 1,
the second line set in, no drop capital), then the drop capital of *IN Aegyptios* with the margin's 2. So 1738
follows the Hebrew order here: the oracles against the nations stand at 46 ff., not after 25:13 as in the
Septuagint. Chapters 42–45 are likewise in the Hebrew/KJV order and numbering.

### Verse numbers

The vote's numbers were wrong in most places (ch. 42 `#5`–`#7` for 1738's 19–21; ch. 43 `#1` on the summary, `#6`
at *be,*, `#7` at *ægyptiam*; ch. 44 `#1`–`#12` placed at random, *#12 ego* for 30; ch. 46 `#1` at *Habitut*). I
placed every `#N` again from the margins. On these leaves each numeral stands beside its own line (old-style 3, 4,
5, 7, 9 hang a little lower).

- **Ch. 42** (to 22, as the KJV; 919 col. 0, margin left, in the gutter: the leading *1* of 13–19 is lost, 20–22
  show as *,o*, *,1*, *12*):
  - **13** *Quod si* (4263). **14** *sed potius* (4265; wide space after *mansuros,*). **15** *sic dicit* (4270; see
    below). **16** *fiet* (4274; wide space after *vaditis,*). **17** *Ac quicumque* (4278). **18** *Sic enim*
    (4284). **19** *Edicit* (4293). **20** *Vestræ enim* (4296). **21** *ac, quidquid* (4300; wide space after
    *orarem,*). **22** *Quamobrem* (4306).
  - **Against the KJV:** **1738's 15 begins at *sic dicit armipotens*** (the numeral beside *dicta, reliqui Iudæi,
    sic dicit ar-*, a line that opens mid-phrase; the only break is the space before *sic*). Castellio makes *audite
    vero Iouæ dicta, reliqui Iudæi* the close of the *Quod si … negatis* sentence (13–14), so the KJV's 15 "hear the
    word of the LORD" (4269 *audite*) is in 1738's 14. **1738's 21 begins at *ac, quidquid***: the KJV's 21 "And now
    I have this day declared it" is *quum ego id vobis hodie renuntiauerim* (4302), so 1738's 21 = KJV 20b–21.
- **Ch. 43** (13 verses, as the KJV; margin right of 919 col. 1 and left of 920 col. 0):
  - **1** *POstquam* (4313). **2** *Aza-rias* (4316). **3** *Sed* (4322). **4** *Ita Ioua* (4327). **5** *ad-sumserunt*
    (4330). **6** *viros* (4335). **7** *Postquam ad Taph-nim* (4343). **8** *sume* (4345). **9** *sic dicit ar-*
    (4350). **10** *et eius solium* (4354; wide space after *curabo,*). **11** *et ægyptiam* (4356). **12** *atque ita
    omni* (4361; wide space after *abiget,*). **13** *exibit* (4363; wide space after *pastor,*).
  - **Against the KJV:** from 7 the boundaries differ. 1738's **7** (*Postquam ad Taphnim peruenerunt, Ioua … sic
    adlocutus est:*) = KJV 7b ("thus came they even to Tahpanhes") + 8; KJV 7a (*et in Aegyptum iuerunt, Iouæ non
    obedientes.*) ends 1738's 6. 1738's **8** (*sume manu … eisque dicito:*) = KJV 9 + 10a "and say unto them".
    1738's **9** (*sic dicit … arcessendum curabo,*) = KJV 10a. 1738's **10** (*et eius solium … tendet,*) = KJV
    10b. 1738's **11** (*et ægyptiam terram … et eos captiuos abiget,*) = KJV 11–12a (the KJV's 12 "I will kindle a
    fire" is *incensasque* at 4359). 1738's **12** (*atque ita … pastor,*) = KJV 12b. 1738's **13** (*exibit inde
    incolumis, fractis statuis …*) = KJV 12c–13 (the KJV's 13 begins at *fractis*, 4364).
- **Ch. 44** (30 verses, as the KJV; 920 col. 0 margin left, 920 col. 1 margin right, cut by the page edge to a
  fragment *1* or a speck beside each line from 10 on; 921 col. 0 margin left in the gutter, 921 col. 1 right):
  - **1** *SErmo* (4369). **2** *sic dicit* (4373). **3** *propter* (4378). **4** *Quumque* (4383). **5** *non
    audiuerunt* (4387). **6** *Itaque* (4389). **7** *Quare* (4394). **8** *nec ex vobis* (4399; wide space after
    *Iudæa,*). **9** *Oblitine* (4406; *9* half cut). **10** *neque veriti* (4412; fragment beside the line *diem,
    neque veriti, nec meæ legi*, wide space after *diem,*). **11** *Quocirca* (4415). **12** *eorumque re-liquos*
    (4418). **13** *Anim-aduertamque* (4426). **14** *nec erunt* (4429). **15** *At viri* (4436). **16** *quam tu
    rem* (4442). **17** *Quin* (4444). **18** *quum per ceteras* (4450; fragment *1* beside *stri, quum per ceteras
    vrbes Iu-*; nothing beside 921's first lines, zoomed at normalized contrast). **19** *Quod si nos* (4457). **20**
    *Tum Ieremias* (4461). **21** *ergo quæ* (4464). **22** *quæ flagitia* (4471; see below). **23** *quam ob
    caussam* (4478). **24** *Audite* (4480). **25** *Sic dicit* (4484). **26** *Quapropter* (4491). **27** *Ego eorum*
    (4498). **28** *ac qui* (4502). **29** *Atque hoc signi* (4509). **30** *Sic dicit Ioua* (4513).
  - **Against the KJV:**
    - **8**: the KJV's 8 "In that ye provoke me" is *dum me vestris factis irritatis* (4400); 1738's 8 begins a
      clause earlier, at *nec ex vobis quidquam reliquum fiat* (KJV 7's end).
    - **10**: the KJV's 10 "They are not humbled even unto this day" is *indomiti ad hunc diem* (4411), in 1738's 9.
    - **18**: the KJV's 18 "But since we left off" is *Equidem ex quo* (4453); 1738's 18 begins at *quum per ceteras
      vrbes Iudææ* (KJV 17's "in the cities of Judah …").
    - **22**: the numeral stands beside the line *quæ flagitia fecistis, amplius pati*, which opens mid-clause after
      *et,*; the KJV's 22 "So that the LORD could no longer bear" is *vt vestrorum morum prauitatem* (4469–4470),
      two lines up. I placed 22 at *quæ* by the margin; see uncertain.
    - **23**: the KJV's 23 "Because ye have burned incense" is *quoniam suffiuistis* (4475); Castellio attaches it
      to *vt adparet* (22), and 1738's 23 begins at *quam ob caussam* (the KJV's "therefore this evil").
- **Ch. 45** (5 verses, as the KJV; margin right of 921 col. 1): **1** *SErmo* (4521). **2** *sic tibi dicit*
  (4526). **3** *conquereris* (4528). **4** *sic ei dices* (4531). **5** *Ne pete* (4536).
  - **Against the KJV:** the KJV's 5 "And seekest thou great things for thyself?" is *et tu tibi tam magna petes?*
    (4535), in 1738's 4; 1738's 5 begins at *Ne pete*.
- **Ch. 46** (to 46:2): **1** *Habitus* (4541). **2** *IN Aegyptios* (4543). As the KJV.

### Letters lost in the gutter or to the scan

The text of all six columns is whole. Only margin numerals are lost: 919 col. 0's leading *1* (13–19; *,o* and *,1*
for 20–21); 920 col. 1's numerals cut by the page edge to fragments (9–18). 921 col. 0's numerals stand whole in the
gutter.

### Misprints and odd forms kept as printed

- **4284 *tantum ego eis maiorum inueham.*** (42:17): an *i* with its dot (dot and stem apart, a brown stain on the
  stem; 3×, 7×, grey at contrast 1.6), not the tall *l* of *malorum*. 1750 *malorum*; the sense (KJV "the evil that
  I will bring") wants *malorum*. Kept; see uncertain.
- **4327 *Ita Ioua dicto audientes*** (43:4): *Ioua*, no *æ* (4×). 1750 *Iouae dicto*. Kept.
- **4406 *infa-/mnes?*** (44:8): five stems, an *m* and an *n*, before *es* (5–6×, grey at contrast 2; the pair is
  about 60 px wide where an *m* alone is about 27). 1750 *infa-/mes?*. Kept; see uncertain.
- **4523 *quum is illa*** (45:1): *is* (3.5×); the *i* of *illa* runs a little below the line, a worn *i*. 1750's
  OCR *iis*.
- ſ, not f: 4475 ***suffiuistis*** (ſuffiuiſtis, 3×; vote *furHiriftis*), 4488 *suffitionem*, 4464 *suffimenta*.
- Lower case as printed: 4330 *in iudæa terra*, 4357 *ægyptiam terram*, 4359 *ægyptiorum*, 4362 *ægyptia terra*,
  4365 *æ-/gyptiorumque*, 4376 and 4391 *iudæas vrbes*. Capital: 4410 *in Iudæa*, 4349 *Iudæis*.
- *Iudææ* (genitive) 4407 *Iudææque*, 4451, 4467, 4517, 4525; *cœtus* (œ) 4439; *Aegyptum* etc. with A and e apart.
- Commas with no space after them, kept: 4262 *misericordiam,vt*, 4317 *Osaiæ,et*, 4328 *filius,et*, 4341 *tem,et*,
  4349 *hominibus,ab-*, 4358 *ptiuitate,qua*, 4386 *rem,et*, 4389 *rent,alienis*, 4426 *detestabiles,et*, 4434
  *esse,et*, 4436 *omnes,(qui*, 4437 *diis,)*, 4483 *mias,)quicumque*, 4530 *rem,teque*.
- Words set tight, written with the space: 4317 *rias Osaiæ*, 4328 *Iohannes Careæ*, 4380 *dum alienis*, 4398 *ri
  et feminæ*, 4444 *nos non*, 4472 *vestra in*.
- 4494 *iuro, (in-*: the page sets a space after the parenthesis (*( in-*); written without it, as reader 15 did.
- Hyphens set low (like a short comma, 4–5×): 4287 *Hiero-*, 4316 *Aza-*, and the column ends *Ba-*, *cura-*,
  *ca-*, *ve-* on 919 col. 1, 4516 *Iu-*.
- 4274 *fiet*, 4278 *vrgeat*: the *t* worn to a stub (2.4×). 4406 *Oblitine*: the *i* broken (looks like *!*).
- Stray marks not written: 4304 a thin slanting tick between *obtemperatis* and *Iouæ*; 4307 a tick before *vos*;
  4361 show-through in the space after *abiget,*; 4417 a thin hairline at mid-height between *vestrum* and *malum*
  (3.5×; the words are apart, not hyphenated).
- The vote's other misreadings, restored from the page: 4304 *Iouæ* (lost by the vote), 4318 *arrogantissimi*
  (lost), 4349–4350 *hominibus,ab-/dito,* (vote *hominib-/us ,*), 4353–4354 *cura-/bo,* (vote *cura./be,*),
  4391–4392 *Hierosoly-/morum* (vote *Hierosol-/ymorum*), 4377 *tauerim*, 4418–4419 *re-/liquos*, 4435–4436
  *e-/lapsi* (vote *prxterquamVe-*, the note call), 4477 *aut ex eius lege*, 4490 *uetis*, 4497–4498 *per vi-/uentem*,
  4499 *eorum*, 4500 *labo*, 4501 *Aegypto*, 4502 *mantur*, 4534 *eruam;*.

### Paragraph indents and drop capitals

No paragraph indent in the six columns (every left edge looked at; col. 1 of 919 at 0.9× from x 800). One line is
set in: **4542** *Iouæ aduersus exteras gentes.*, the second line of 46:1's heading-like sentence (its first line
4541 *Habitus …* flush, in roman, no drop capital). Drop capitals over three lines, the next two lines set in beside
them:
- row 4313 ***POstquam*** (43:1);
- row 4369 ***SErmo*** (44:1);
- row 4521 ***SErmo*** (45:1);
- row 4543 ***IN Aegyptios*** (46:2).

### Footnotes

Three notes, *k)*, *l)*, *m)*, the letters running on from 918's *i)* (no *j)*). Each is written as its
own row after col. 1's last text row and before the catchword.

- **k)** (920; call in col. 0, row 4362, a small italic *k* at the line start before ***ægyptia*** (*omni ᵏ ægyptia
  terra amictus*, 43:12), taken out; 2.5×): `% k) Aegypto spoliata.` Set under col. 0 with *l)* on one line; added
  `+ 920 1 900`.
- **l)** (920; call in col. 1, row 4435, a small italic *l* before ***e-lapsi*** (*præterquam ˡ elapsi*, 44:14),
  taken out; the vote read it as *V*): `% l) pauci qui euaserint.` The *t* is worn and the stop blotted (2×). Added
  `+ 920 1 901` (split from *k)*'s line).
- **m)** (921; call in col. 1, row 4535, a raised italic *m* before ***magna*** (*tam ᵐ magna petes?*, 45:5), taken
  out): `% m) ardua et difficilia, videlicet requietem, in omnium inquietudine.` Vote row 4503, moved (above). In
  *videlicet* the *c* has its eye filled and looks like an *e* (4×), and in *inquietudine* the *i* after *d* is
  tall with no dot (4×); written *videlicet*, *inquietudine*; see uncertain.

### G./L./H. marks and asterisks

None on these leaves. The vote's `*` at 4311 (*sen\**) is in the removed summary.

### Rows lost, added, removed

- **Removed (2)**: 4311, 4312 (the last two lines of ch. 43's italic summary).
- **Added (4)**: catchword *niet,* (`+ 919 1 900`); notes *k)* and *l)* (`+ 920 1 900`, `+ 920 1 901`); catchword
  *mali* (`+ 920 1 902`).
- **Changed `\c`**: 4368 `\c 42` → `\c 44`.
- **Moved out of order** (for `merge.py`'s `MOVED`): **4503** (note *m)*, from 921 col. 0 line 102 to after row
  4545, as `921 1 900`). Catchword 4546 *apud* stays in place.

### Wording doubts (1738 against 1750)

1750 follows 1738 line for line and word for word here except:

- **42:17** 1738 ***maiorum*** / 1750 *malorum*. The Hebrew and KJV have "the evil": 1738 misprints (or its *l* is
  broken to an *i*); kept as read.
- **43:4** 1738 ***Ita Ioua dicto*** / 1750 *Ita Iouae dicto*: 1738 misprints, kept.
- **44:8** 1738 ***infa-mnes?*** / 1750 *infa-mes?*: 1738 misprints, kept.
- **45:1** 1738 *quum is illa* / 1750's OCR *quum iis illa*: 1738's *is* (Baruch) is the sense.

Spelling and stops only: 43:2 *arrogantissimi quique* / *quique,*; 43:4 *Iohannes* / 1750's OCR *Ioannes*; 43:6
*Godoliæ, Ahicami filio, Saphanis nepoti* / no commas; 44:12 *nirent,* / *nirent;*; 44:19 *eam, faciendis* (a thin
comma, 4×) / *eam faciendis*; 44:26 *adpellatum* / *appellatum*; 45:4 *exstruxi,* / *exstruxi*.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of 42:12b–46:2 is there, each clause accounted for. Some clauses are rendered by single phrases of
Castellio's: 42:18 and 44:12 "a curse, a horror, a reproach, a disgrace" as *exsecrabiles, detestabiles, (et)
infames*; 43:11 "death to death, captivity to captivity, sword to sword" as *qua leto, qua captiuitate, qua ferro,
verberatum veniet*; 44:1 and 44:15 Pathros as *Phari*; 44:21 "the people of the land" as *conterranei vestri*; 44:30
"who seek his life" as *capitalibus eius hostibus*; 45:5 "for a prey" as *saluam tibi vitam concedam*. Nothing was
lost by my reading, and nothing is missing from the page.

### Uncertain (for Claude to check on the page)

1. **4284 *maiorum*** (42:17, 919 col. 0 line 23): a dotted *i* by my reading, under a brown stain; 1750 and the
   sense have *malorum*.
2. **4406 *mnes?*** (44:8, 920 col. 1 line 55, *infa-/mnes?*): five stems by my reading (zoom 6×).
3. **44:22 at *quæ flagitia*** (4471): the numeral beside a line that opens mid-clause; the KJV's start is *vt
   vestrorum* (4469). Also **42:15** (*sic dicit*, 4270), **44:8** (*nec ex vobis*, 4399), **44:10** (*neque
   veriti*, 4412), **44:18** (*quum per*, 4450; 920 col. 1's margin cut to fragments) and **44:23** (*quam ob*,
   4478) are placed by the margin where the KJV's start lies elsewhere in the sentence.
4. **Note *m)*** *videlicet* (the *c* like an *e*) and *inquietudine* (the *i* like an *l*): written as the words.
5. **4327 *Ioua dicto*** (43:4): no *æ* by my reading (4×).

### Summary

287 rows written (285 of the range, 2 removed, 4 added), 210 changed from the vote. They cover 42:12b–46:2, with
`\c 43`, `\c 45` and `\c 46` right and `\c 44` corrected from `\c 42` (row 4368). One row moved for `merge.py`'s
`MOVED`: 4503.

## Reader-17


I read every row on the whole page images (`1738-page-0922/0923/0924.jpg`), and looked at the foot of 0921 too. I
viewed each page at 0.4× for the layout, then each column in bands of about eight lines at 1.3–1.5×. I zoomed doubtful
letters, stops, footnote calls and letters, f/ſ and the margin numerals at 3–10×, and looked at the cut margins and the
gutter separately at normalized contrast. I used the reading sheets only for their labels and kept strictly to rows
4547–4834. **1750 (`sources/archive/1750/text.txt` lines 119540–119905) is line for line with 1738 for most of
46:11–47:7 and 48:1–33**, and I used it as a check on wording and, where 1738's margin is lost, on verse starts.
Wikisource has none of my range. The doubts file has no place on 921–925.

**The foot of 921** (reader 16): col. 1 ends with 46:1 *Habitus ad Ieremiam vatem sermo / Iouæ aduersus exteras
gentes.* (margin 1), 46:2 *IN Aegyptios … Charcamis* (drop capital I; the margin's 2, blotted, stands beside *IN
Aegyptios*), and the catchword *apud* (row 4546). Its one footnote *m) ardua et difficilia, videlicet requiem, in
omnium inquietudine.* fills one line; **nothing runs over onto 922**. So my first row continues 1738's 46:2 (= KJV
46:2).

### Leaves and what is on them

- **922** (p. 848, verso; running head *848* / *IEREMIAS.* / *Cap. 46.*, not in the vote): col. 0: rows 4547–4594
  (46:2 *apud Euphratem* – 46:15 *Qui fit, … generosi non*). Col. 1: rows 4596–4643 (46:15 *stent* – 46:28 *… ego
  gentes o-*). **The page's right edge cuts col. 1's whole margin**: not a trace of a numeral (normalized contrast).
  Footnotes *n)–r)* in three lines across the page foot: vote rows **4645** (line 1), **4646** (line 2) and **4595**
  (line 3, labelled 922 col. 0 line 103 in the vote), split into one row per note (below). Catchword *mnes* (vote row
  4644 `timet`, cut by the page edge: *mne* and part of the *s*). No signature.
- **923** (p. 849, recto; *Cap. 47. 48.* / *IEREMIAS.* / *849*, not in the vote): col. 0: rows 4647–4650 (46:28
  *mnes, quo te* – *impunitum.*), a rule, *CAPVT XLVII.* (`\c 47`, row 4651, right) and its italic summary (*A
  septemtrionibus torrens ærumnarum. Palæstina exscindenda. Iouanus gladius.*; not in the vote). Then rows 4652–4679
  (47:1 *Habitus* – 47:7 *… quo tibi in-/dixit?*), a rule, *CAPVT XLVIII.* (`\c 48`, row 4680, right) and its summary
  (*In Moabitas vaticinium infaustum. Populi captiuitas et ærumnæ suppliciaque.*; not in the vote), then rows 4681–4685
  (48:1 *De Moabitis.* – *… fractam Misgabam:*). **Col. 0 lies in the gutter**: its margin numerals are hidden
  entirely, and the first letter of many lower lines shows only in part (below). Col. 1: rows 4687–4733 (48:2 *non
  iam* – 48:16 *… eiusque*), margin on the right, whole. Footnotes *a)–g)* in three lines across the page foot: vote
  row **4686** (line 1, labelled 923 col. 0 line 96) and two lines the vote lost (below). Catchword *malum* (row 4734,
  in place). Signature ***Hhh*** (the third letter blotted; no numeral), not in the vote: added.
- **924** (p. 850, verso; *850* / *IEREMIAS.* / *Cap. 48.*): col. 0: rows 4735–4782 (48:16 *malum multum* – 48:33 *In
  æstatem vindemiamque tuam*), margin left, whole. Col. 1: vote row **4783** `Cap. 4?.` is the running head:
  **removed**. Then rows 4784–4831 (48:33 *irruit vastator* – 48:46 *… flamma ex Se-*). **The page's right edge cuts
  col. 1's margin** except three slanting fragments at the very edge (below). Footnotes *h)–k)* in two lines across the
  foot: vote rows **4833**, **4834** and one added row. Catchword *honiis* (vote row 4832 `honii`, line 100), moved
  after the notes. No signature.

Otherwise the vote's leaf and column labels match the pages. **No joined rows; no text line lost.** I counted each
column's lines against the page: 922 col. 0 48, col. 1 48; 923 col. 0 4 + 28 + 5, col. 1 47; 924 col. 0 48, col. 1
48. The vote's skips in line numbers (923 col. 0 8 → 11, 39 → 42) are the CAPVT headings and summaries.

**Chapter rows.** `\c 47` (4651) and `\c 48` (4680) each stand where the page's *CAPVT* stands (923 col. 0): kept
unchanged. No heading or summary line was left as a text row. The vote's row 4652 (`#1 ™bjriiS acj ieremiam
vatemfermo`) and 4681 (`#1 De Moabitis.`) are text: Castellio's roman heading lines (as 46:1 *Habitus …* on 921, 47:1
is *Habitus ad Ieremiam vatem sermo / Iouæ in Palæstinos, antequam ex-/pugnasset Pharao Gazam.*; 48:1 opens with the
centred line *De Moabitis.* above the drop capital).

### Verse numbers

The vote's numbers were wrong almost throughout (in ch. 46 one behind from 3 on: `#2 parate`, `#3 Iungite`, `#4
Cur`, `#5 Quis`, … `#10 Qui fit`; ch. 47 had only `#1`; ch. 48 had `#2 Au-ditur`, `#3 quemadmodum`, `#4 Descende`, `#5
Cariathaima`, `#6 denique`, … `#12 In æstatem`, and none in col. 1 of 924). I placed every `#N` again from the
margins. Where a numeral stands beside a line, the verse begins in that line (after a stop and a wider space); on 923
col. 1 the numerals stand about half a line low.

- **Ch. 46** (28 verses, as the KJV; margin left of 922 col. 0, cut right of col. 1):
  - Col. 0 (numerals whole): **3** *parate* (4550). **4** *Iungite* (4551). **5** *Cur eos* (4554). **6** *Ne effu-giant*
    (4558). **7** *Quis iste* (4561). **8** *Aegyptius* (4564). **9** *Adscendite* (4568). **10** *Ille quidem* (4571).
    **11** *Adscende in Ga-laaditidem* (4578). **12** *Audiunt* (4582). **13** *Sermo* (4586, line start). **14**
    *Prædicate* (4590, line start). **15** *Qui fit* (4594, line start).
  - Col. 1 (**no numeral visible; placed by sense at the KJV's starts**, 1750's numerals agreeing): **16** *Fre-quentes*
    (4596). **17** *Clama-tur* (4600). **18** *Sic vi-uam* (4602). **19** *Instrumenta* (4606). **20** *Vitula* (4610).
    **21** *adeo vt etiam* (4612; wide space after *impressio,*; 1750's OCR lost this numeral). **22** *Vox eius*
    (4617). **23** *eius siluam* (4620; 1750's 23 stands beside the next line *vam succisuri, inquit Ioua, vt-*, which
    opens mid-word). **24** *Pudet* (4623). **25** *Dicit armipo-tens* (4625). **26** *eosque eorum necem* (4631). **27**
    *Tu vero* (4636). **28** *Tu ne metue* (4641).
  - In step with the KJV throughout (1738's 1 the heading line, 2 *IN Aegyptios*, both on 921).
- **Ch. 47** (7 verses; **923 col. 0's margin is hidden in the gutter: no numeral visible**, normalized contrast).
  1750 is line for line with 1738 here (*las, inundet. Adeoque clamabunt*, *liquos. Perdet enim Ioua Palæsti-*, *Venit
  rasura in Gazam: deleta est*, *Condere vagina tua, et tacitus* are the same lines), so I followed its numerals:
  - **1** *Habitus* (4652). **2** *SIc dicit* (4655). **3** *Adeoque clamabunt* (4659). **4** *qui dies venerit* (4666,
    line start; 1750's 4 beside *adeo erunt solutae manus eo die,qui*). **5** *Perdet enim* (4669). **6** *Venit rasura*
    (4671). **7** *Condere vagina* (4675).
  - **Against the KJV:** the KJV's 3 begins at *vt præ sonitu* (4661), inside 1738's 3 (Castellio's one sentence
    *Adeoque clamabunt …, vt præ sonitu …*). **1738's 5 (*Perdet enim … Cappadocum*) = KJV 4b; 1738's 6 (*Venit rasura
    … non cessabis?*) = KJV 5–6a; 1738's 7 (*Condere vagina … indixit?*) = KJV 6b–7.** See uncertain.
- **Ch. 48** (to 48:46; 1750 has 48 verses, the KJV 47):
  - 923 col. 0 (hidden): **1** *De Moabitis.* (4681), the heading line, as 1738 numbers 46:1 and 47:1's heading lines
    (the KJV's 1 begins "Against Moab thus saith").
  - 923 col. 1 (margin right, whole; numerals beside or half a line below their line): **2** *non iam* (4687). **3**
    *Au-ditur* (4691). **4** *Nempe per Luhithæ* (4695). **5** *Nempe per Horonaimæ* (4697). **6** *Fugite* (4699).
    **7** *Etenim* (4701). **8** *per-uadetque* (4705; the 8 stands between *proceribus,per-* and *uadetque*; the only
    break is at *per-*, written `proceribus,#8 per-` with the tight comma kept). **9** *Date* (4709). **10**
    *Exsecrabilis* (4712). **11** *Tranquillus* (4715). **12** *Itaque* (4721). **13** *pu-debitque* (4724). **14**
    *Audebitisne* (4727). **15** *Perit* (4729). **16** *Breui* (4732).
  - 924 col. 0 (margin left, whole): **17** *Dole-te* (4735). **18** *Descende* (4740). **19** *Ad viam* (4743). **20**
    *Pudet* (4747). **21** *sum-tumque* (4749). **22** *Dibone* (4752; the 22 beside *Mephaatha, Dibone, Nabone,*; wide
    space after *Mephaatha,*). **23** *Cariathaima* (4753; wide space after *Bethdiblathima ,*). **24** *Cario-this*
    (4754; the 24 stands beside *this, Bosra, denique*, a line that opens mid-word, so the verse begins on the line
    above at *Cario-*; see uncertain). **25** *Abscissum* (4757). **26** *Inebriate* (4759). **27** *nisi forte*
    (4763). **28** *De-serite* (4766). **29** *Audimus* (4770). **30** *Ego noui* (4773). **31** *Ita-que* (4775).
    **32** *Iazerensi* (4778). **33** *In æstatem* (4782, line start).
  - 924 col. 1 (**margin cut by the page edge**): three slanting fragments, the left edges of numerals, stand at the
    edge beside *Pauor, et* (4821), *Qui pauorem … cadet in* (4824) and *In Hesebonis … sine* (4829): placed there as
    **44**, **45**, **46**. The rest **placed by sense at the KJV's starts, one ahead**: **34** *sublatumque* (4784).
    **35** *Ex Hesebonis* (4789). **36** *auferamque* (4794, line start). **37** *ergo mihi* (4796). **38** *Nam omne*
    (4801). **39** *in o-mnibus moabiticis* (4804). **40** *Qui factum* (4808). **41** *Sic enim* (4813). **42**
    *Expugnata* (4815). **43** *peribitque* (4819). **44** *Pauor* (4821). **45** *Qui pauorem* (4824, line start).
    **46** *In Hesebonis* (4829).
  - **Against the KJV:** **1738's 3 = KJV 3–4** (*fracta Moabitis est: edunt eius paruuli querelam* is the KJV's 4);
    **1738's 4 = KJV 5a, 5 = KJV 5b**; in step again 6–32 (1738's 8 at *peruadetque* is the KJV's 8). **1738's 32
    (*Iazerensi … pertingunt.*) = KJV 32a; 1738's 33 (*In æstatem vindemiamque tuam irruit vastator,*) = KJV 32b;**
    from there 1738 runs one ahead: 34 = KJV 33 … 46 = KJV 45 (and, by 1750, 47 *Hei tibi* = KJV 46, 48 *Sed
    Moabitarum* = KJV 47, on 925). 1750's ch. 48 also ends at 48. 1750's OCR numerals for its 34–43 stand on nearly
    consecutive lines (a column of numerals collected by the OCR), so they do not show where 1750 places them; its 44–48
    agree with mine.
  - The KJV's 48:45–47 (absent from the Septuagint) begin on the page at 4829 (*In Hesebonis vmbra*), in the Hebrew's
    place.

### Letters lost in the gutter or to the scan

- **923 col. 0** lies in the gutter. The margin numerals (47:1–7, 48:1) are hidden entirely. The first letter of lines
  4658–4679 shows only in part (a sliver or the right half): *ea*, *las*, *homines*, *rum* (4668), *reliquos*, *nos*
  (4670), *quousque*, *ensis*, *Condere*, *quiesce*, *tibi*, *timumque*, *dixit*; each written from the visible part,
  the sense and 1750. The note letter *a)* of the footnote line is hidden (only *)* shows); the letter from its call
  in 4662.
- **922 col. 1 and 924 col. 1**: the page's right edge cuts the margin (above) and the last letter of a few line ends
  (922's catchword *mnes*; 924 4784 *est*, 4831 *Se-*); the text is otherwise whole.

### Misprints and odd forms kept as printed

- **4749 *periisse Moobitam*** (48:20): *Moobitam* (3.5×; an *o* clearly, like the *o* before it). 1750 *Moabitam*.
  Kept.
- **4684–4685 *Cariathai-/nam*** (48:1): the second line reads *nam* at the column's edge (6× at normalized contrast;
  the drop capital S's left edge and *nam* stand at the same line, with clear paper between the gutter's fold and the
  *n*). The name is *Cariathaima* at 48:23 (4753), so *Cariathainam* looks a misprint for *Cariathaimam*; 1750's OCR
  has *Cariathai-/niam*, which may be *mam* misread. Kept as read; see uncertain.
- **4753 *Bethdiblathima*** (48:22): so printed (1750 *Bethdiblathaima*).
- **Note *a) Nabuchodanosoris.*** (923): *d-a-n*, an italic *a* with its upright (4×), against *Nabuchodonosor* in the
  text. Kept.
- Lower case as printed: 4627 *in turbam minoanam*, 4741 *puella dibonensis*, 4756 *moabiticæ*, 4779 *o sabamensis*,
  4781 *ad iazerensem*, 4785 *moabitica*, 4805 *moabiticis* (1750 the same where its OCR shows).
- Commas with no space after them, kept: 4549 *rex,anno*, 4592 *consiste,teque* (the *t* broken, only its foot
  printed), 4657 *redundans,terram*, 4659 *las,inundet*, 4667 *Palæstinos,ad*, 4668 *Sidonem,omnes*, 4670
  *nos,reliquias*, 4691 *leberis,persequente*, 4705 *proceribus,per-*, 4712 *Exsecrabilis,qui*, 4724 *vacuent,et*,
  4794 *Moabitis,(inquit*; note *e) … in luctu,hoc est*.
- Words set tight, written with the space: 4553 *in galeis*, 4557 *terrore cir-*, 4597 *quentes labuntur*, 4598 *in
  alium*, 4607 *tibi facito*, 4630 *confidentes ei*, 4643 *nam ego*, 4720 *eo sapor*, 4728 *vos esse*, 4740 *de
  gloria*, 4744 *viam sta*, 4785 *ex agro*, 4788 *cum celeusmate*, 4828 *annum eorum*, 4831 *ex Se-* (*exSe-*).
- Spaces before stops dropped (4753 *Bethdiblathima ,*, many others).
- **4652–4653 *Habitus* / *Iouæ***: the first letters *Hab* and *Io* are set raised and larger than the rest of each
  word (a fault of setting, perhaps an attempted initial); written as plain words.
- **4761 *effert***: the second *f* of the ligature has lost its top, leaving a tick above the *e* (10×); not an accent.
- **4661 *strepitus vngularum***: the *s* of *strepitus* has a long swash tail running under the space (5×); not a
  hyphen or a mark.
- **4576 *armipotente***: the last *e* is worn and looks like *c* (4×; vote *armipotentc*).
- **4716 *pueritia***: the last *i* broken (dot and foot only, 5×).
- **4709 *pennas;***: a semicolon, the point faint (6×).
- **4721 *tatus.***: a round point on the baseline with a short hook, far shorter than *tam,* below (6×): a full stop
  (*Itaque* follows with its capital; 1750 *tatus.*).
- ſ, not f (nub on the left only, 10×): 4739 ***sit potens*** (48:17), 4762 *sit ipse*, 4809 *vt sit obtritus*; f
  (crossbar both sides): 4594 *Qui fit*, 4738 *qui fit*.
- Stray marks not written: a pale speck between *la* and *:* (4608, 6×); a faint raised speck after *olim* (4635, 6×);
  a speck above *ditur.* (4697); a small brown mark before *ritatus* (4699).
- The vote's other misreadings restored from the page (229 rows changed), e.g. 4562 *qui ritu fluminis adscen-* (vote
  *qui»ritufluminisadfcen-*), 4652–4654 the heading lines, 4687 *non iam* (vote *non lata*), 4781 *lacum* (vote
  *latum*), **4803–4804 *omnia late-/ra centonibus obducta sunt*** (the vote had *omnia la-/tera centonibus sunt*,
  losing *obducta*), 4729 *eiusque et* (vote *eiusque e*), 4732 *Breui ve-* (vote *Breui ve*).

### Paragraph indents and drop capitals

No paragraph indent on the six columns: every left edge is flush (923 col. 0's as far as the gutter shows). Lines set
centred, each the last line of a heading-like verse: **4589** *rendam Aegypto cladem:* (46:13, *Sermo, quem habuit …*;
46:14 *Prædicate* then begins flush at the margin), **4654** *pugnasset Pharao Gazam.* (47:1) and **4681** *De
Moabitis.* (48:1, a line to itself above the drop capital). Drop capitals, each over three lines with the next lines
set in beside it: row **4655** ***SIc*** (47:2) and row **4682** ***SIc*** (48:1).

### Footnotes

Each note is written as its own row after col. 1's last text row and before the catchword; each is set across the page
foot.

- **922** (letters running on from 921's *m)*):
  - **n)** `% n) rabide.` (call before ***ritu*** in *qui ⁿ ritu fluminis adscendit*, 4562, 46:7). Vote row 4645.
  - **o)** `% o) repentinus hostium aduentus Aegyptum opprimit, ita, vt nullum sit pugnandi tempus.` (call before
    ***tumultus***, *rex, ᵒ tu-/multus intercipit tempus*, 4601). Added `+ 922 1 901` (its first half was in vote row
    4645, its end in 4646). The final stop after *tempus* is faint: a round point on the baseline (6×).
  - **p)** `% p) Assyrius in Aegyptum.` (call before ***ille veniet***, 4606, 46:18). Vote row 4646.
  - **q)** `% q) scilicet milites.` (call before ***mercenarii***, 4613). Added `+ 922 1 903`.
  - **r)** `% r) Aegyptus attonita stridebis.` (call before ***Vox eius feretur anguinea***, 4617). Vote row 4595
    (the note's last line *gyptus attonita stridebis.*), **moved** after the notes as `922 1 904`.
- **923**:
  - **a)** `% a) Nabuchodanosoris.` (call before ***illius ducum***, 4662). Vote row 4686, **moved** as `923 1 900`.
  - **b)** `% b) territi homines.` (call before ***solutæ manus***, 4665). Added.
  - **c)** `% c) insulam vocat maritimum locum.` (call before ***insulæ Cappadocum***, 4670). Added.
  - **d)** `% d) luctus, in quo raduntur pili.` (call before ***rasura***, 4671). Added.
  - **e)** `% e) scil. in luctu,hoc est, quousque lugebis.` (call before ***laniabis***, 4673). Added.
  - **f)** `% f) vbi te adesse iussit.` (call before ***quo tibi indixit***, 4678). Added.
  - **g)** `% g) Moabitarum deus.` (call before ***Chamosus***, 4704). Added.
  - The vote had only the first of the three note lines (row 4686); lines 2–3 (*d)* to *g)*) were lost.
- **924**:
  - **h)** `% h) ira Iouæ, ita inebrietur et perfundatur, vt ei accidat quod ebriis, qui vomunt, caduntque in vomitum.`
    (call before ***pauiatque***, 4761, 48:26). Vote row 4833 (the note's first line) with its end from 4834.
  - **i)** `% i) exsultas eius calamitatis lætitia.` (call before ***commoueris***, 4766). Vote row 4834.
  - **k)** `% k) lasciuam.` (call before ***vitulam trimam***, 4791). Added `+ 924 1 902`.
  - Catchword *honiis* (vote row 4832) placed after them.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves. **One asterisk**: 4611 *est, \*quam inuadet* (46:20), before ***quam*** (5×),
with no note: taken out.

### Rows lost, added, removed

- **Removed (1)**: 4783 (924's running head).
- **Added (10)**: notes *o)*, *q)* (922), *b)–g)* (923), *k)* (924); signature *Hhh* (`+ 923 1 907`).
- **Moved out of order** (for `merge.py`'s `MOVED`): **4595** (note *r)*, from 922 col. 0 line 103 to after 4646),
  **4644** (catchword *mnes*, after 922's notes), **4686** (note *a)*, from 923 col. 0 line 96 to after 4733),
  **4832** (catchword *honiis*, after 924's notes).

### Wording doubts (1738 against 1750)

1750 follows 1738 word for word here except:

- **46:23** 1738 ***et innumerabiles. Pudet*** / 1750 *et innumerabiles, inquit Ioua. Pudet*. The KJV's *saith the
  LORD* stands earlier in the verse, where both have *inquit Ioua* (*siluam succisuri, inquit Ioua*); 1750's second
  *inquit Ioua* is an addition (or its OCR's misplacing).
- **47:7** 1738 ***quum tibi Ioua*** / 1750's OCR *dum tibi*.
- **48:1** 1738 ***Cariathai-/nam*** / 1750's OCR *Cariathai-/niam* (above).
- **48:20** 1738 ***periisse Moobitam*** / 1750's OCR *periit Moabitam*: *Moobitam* a misprint kept; *periit* likely
  1750's OCR of *periisse*.
- **48:22** 1738 *Bethdiblathima* / 1750 *Bethdiblathaima* (spelling).

Stops only: 47:2 *redundans,terram, et quod* / *redundans, terram et quod*; 46:12 *fortibus adlisi, vtrique* /
*fortibus adlisi vtrique*.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of 46:2–48:45 (KJV) is there, each clause accounted for, and the page has **the KJV's 48:45–47** from
4829 on (absent from the Septuagint). Some clauses are rendered by Castellio's single phrases:
- 46:21 "the day of their calamity … the time of their visitation" as *perniciosus supplicii dies*;
- 46:23 "though it cannot be searched" as *vtpote infiniti*;
- 46:25 "the multitude of No" as *turbam minoanam*;
- 48:15 "gone up out of her cities" as *eiusque et vrbes deflagrant*;
- 48:30 "his lies shall not so effect it" as *vt eius vires non paria faciant*;
- 48:37 "upon the loins sackcloth" as *omnia latera centonibus obducta sunt* (which the vote had lost).

Nothing was lost by my reading, and nothing is missing from the page.

### Uncertain (for Claude to check on the page)

1. **47:1–7 (923 col. 0, rows 4652–4675)**: no numeral visible in the gutter; numbered by 1750's lines. 5 at *Perdet
   enim* (KJV 4b), 6 at *Venit rasura* (KJV 5), 7 at *Condere vagina* (KJV 6b) differ from the KJV; the KJV's 3 begins
   at *vt præ sonitu*.
2. **46:16–28 (922 col. 1)**: the margin is cut off entirely; all placed by sense at the KJV's starts. 23 at *eius
   siluam* (4620), though 1750's 23 stands beside the following line.
3. **48:34–43 (924 col. 1)**: margin cut; placed one ahead of the KJV after 1738's visible 33 *In æstatem* (= KJV
   32b), with fragments only for 44–46.
4. **48:22 *Dibone* (4752) and 48:24 *Cario-* (4754)**: the 22 and 24 stand beside lines holding two possible breaks.
   I chose the KJV's starts; the wide spaces would also allow 22 at *Mephaatha* (line start) and 24 at *denique*
   (wide space after *Bosra,*).
5. **4685 *nam*** (*Cariathai-/nam*, 48:1): at the gutter's edge. I see no letter hidden, so *Cariathainam*, a
   misprint for *Cariathaimam*.
6. **48:1 `#1` on *De Moabitis.*** (4681): the heading line, numbered like 46:1 and 47:1; the margin is hidden.
7. **4821 *Pauor, et***: a slanting mark at the very edge after *et* (6×). I take it for the left edge of the margin's
   44, like those beside 4824 *in* and 4829 *sine*, not a stop. Not written.
8. **Note *o)*'s last stop** (*tempus.*, 922): faint.

### Summary

288 rows in the range (4547–4834): **287 kept** (229 changed from the vote), **1 removed** (4783), **10 added**:
297 rows written. Chapters and verses: 1738's 46:2–28, 47:1–7, 48:1–46 (`\c 47`, `\c 48` right).

## Reader-18


I read every row on the whole page images (`1738-page-0925/0926/0927.jpg`) and looked at the foot of 0924 too. I
viewed each page at 0.4× for the layout, then each column in bands of about eight lines at 1.4–1.6×. I zoomed doubtful
letters, stops, footnote calls and letters, f/ſ and the margin numerals at 3–10×, and looked at the gutter and the cut
page edge separately at normalized contrast. I used the reading sheets only for their labels and kept strictly to
rows 4835–5125. **1750 (`sources/archive/1750/text.txt` lines 119927–120330) is line for line with 1738 through the
whole range** (925–927 set exactly as 1738's lines), so I used it as a check on wording and, where 1738's margin or
line ends are lost, on verse starts and the last letters of 926 col. 1's lines. 1750 has no footnotes. Wikisource has
none of my range. The doubts file has no place on 924–928.

**The foot of 924** (reader 17): notes *h)–k)* in two lines and the catchword *honiis*; **nothing runs over onto
925**. My first row continues 1738's 48:46 (*… flamma ex Se-/honiis*).

### Leaves and what is on them

- **925** (p. 851, recto; running head *Cap. 49.* / *IEREMIAS.* / *851*, not in the vote): col. 0: rows 4835–4843
  (48:46 *honiis Moabitarum* – 48:48 *… Hactenus Moabitarum sup-/plicium.*), a rule, *CAPVT XLIX.* (`\c 49`, row 4844,
  right) and its italic summary in four lines (*Ammonitarum calamitosa tempora, reuocatio. Contra Idumæos vaticinia,
  in Damascenos, et regna hasoriana. Contra Elamitas. Chaldæorum arma victricia.*; not in the vote), then rows
  4845–4876 (49:1 *De Ammonitis.* – 49:7 *… periitne prudentum consilium, su-*). **Col. 0 lies in the gutter**: its
  margin is hidden entirely (only the edge of 924 shows there), and the first letter of most lines from 4852 down shows
  only in part or not at all. Col. 1: rows 4880–4926 (49:7 *peruacanea* – 49:20 *… qui mihi resistat? Er-*), margin
  on the right, whole. Footnotes *l)–q)* in four lines across the page foot: vote rows **4877–4879** (lines 1–3,
  labelled 925 col. 0 lines 100–102), the fourth line (*lo ante duxit a leone,*) lost by the vote; split into one row
  per note and moved after 4926 (below). Signature and catchword on one line, ***Hhh 2*** / ***go*** (vote row 4927
  `Hhh % g`), kept after the notes as `% Hhh 2 go`.
- **926** (p. 852, verso; *852* / *IEREMIAS.* / *Cap. 49. 50.*): col. 0: rows 4928–4978 (49:20 *go audite* – 49:34
  *… inquit Ioua:eritque*), margin left, whole. Col. 1: vote row **4979** `Cap. 49. 50.` is the running head:
  **removed**. Then rows 4980–5002 (49:34 *Hasor draconum* – 49:40 *… reuocabo, inquit Ioua.*), a rule, *CAPVT L.*
  (`\c 50`, row 5003, right) and its italic summary in three lines (*Babylonis expugnandæ vaticinium. In simulacra. Ab
  aquilone Babylonis vastatores.*; not in the vote), then rows 5004–5025 (50:1 *Sermo,quem Ioua* – 50:6 *… Oues
  perdi-*). **The page's right edge cuts col. 1's whole margin and, from 4987 down, the last one to three letters of
  most lines** (below). No footnotes. Catchword *tæ* (cut to *t* and part of the *æ*), not in the vote: **added** (`+
  926 1 900`). No signature.
- **927** (p. 853, recto; *Cap. 50.* / *IEREMIAS.* / *853*): vote rows **5026** `cap. 50.` and **5027** `jLci\DMin;j.`
  are the running head: **removed**. Col. 0: rows 5028–5076 (50:6 *tæ sunt mei* – 50:17 *… Nabuchodonosor Babylo-*);
  its margin lies at the gutter's edge: the numerals 7, 8, 9 whole, fragments of 10, 11, 12, the rest hidden. Col. 1:
  rows 5077–5124 (50:17 *niæ rex.* – 50:29 *… quæ in Io-*), margin right, whole. **Vote row 5047 held two lines**:
  col. 0's *deprædatores satientur, inquit Io-* and col. 1's *quidquid tibi ego imperaui, facito.* (the line between
  5095 and 5096): **split**, the second as `+ 927 1 900` after 5095. Footnotes *r)–u)* in two lines across the page
  foot, **not in the vote at all**: added as four rows. Signature and catchword ***Hhh 3*** / ***uam,*** (vote row 5125,
  in place after the notes).

The vote's leaf and column labels otherwise match the pages; its line numbers on 927 (col. 0 4–22 then 42–71, col. 1
23–41 then 72–101) are the OCR's order, not a misplacing: each row's column is right. I counted each column's lines
against the page: 925 col. 0 9 + 32, col. 1 47; 926 col. 0 51, col. 1 23 + 22; 927 col. 0 49, col. 1 49 (with the
split line). **No text line lost** other than the one joined into 5047.

**Chapter rows.** `\c 49` (4844, 925 col. 0) and `\c 50` (5003, 926 col. 1) each stand where the page's *CAPVT XLIX.*
and *CAPVT L.* stand: kept unchanged. Neither heading nor summary was left as a text row (the vote's line numbers skip
them: 925 col. 0 10 → 12 → 17, 926 col. 1 78 → 82).

### Verse numbers

The vote's numbers were wrong almost throughout (ch. 49 `#2 Si` at 49:9, `#3 Omitte` … `#9 a pastor`, `#10 Pudet`
for 23, `#13 incendamque` for 27, … `#19 ei itque` for 34, none on 926 col. 1; ch. 50 `#2 Eas` for 7, … `#12
Euocentur` for 29, none between 4 and 7 of col. 1). I placed every `#N` again from the margins. Where a numeral stands
beside a line, the verse begins in that line after a stop and a wider space.

- **Ch. 48 (end; 925 col. 0, margin hidden)**: **47** *Hei tibi* (4837) and **48** *Sed Moabitarum* (4840), by 1750's
  numerals beside the same lines (*Hei tibi,- Moabita, 47*; *Sed Moabita- 4$*) and the sense; a speck at the gutter's
  edge beside 4837 may be the end of the 47. **1738's ch. 48 ends at its 48 (*Sed Moabitarum captiuos … reuocabo,
  inquit Ioua. Hactenus Moabitarum supplicium.*) = the KJV's 48:47**; 1738's 47 = KJV 46 (one ahead from 1738's 33,
  as reader 17 found). 1738 has 48 verses, the KJV 47.
- **Ch. 49** (40 verses; the KJV 39):
  - 925 col. 0 (**hidden in the gutter**; placed by 1750's numerals, which stand beside the same lines, and the KJV's
    starts, which agree): **1** *De Ammonitis.* (4845; see uncertain). **2** *Ergo tempus* (4850). **3** *Eiula*
    (4857). **4** *Quid de vallibus* (4863). **5** *Ego vero* (4866). **6** *Sed postea* (4871; 1750's 6 lost by its
    OCR, the KJV's 6). **7** *Sic dicit armipotens* (4874; 1750's 7 beside this line, not beside *De Idumæis.*, as
    1738's own 23 below stands beside *Pudet*, not *De Damasco.*).
  - 925 col. 1 (margin right, whole; each numeral beside its line): **8** *Fu-gite* (4880). **9** *Si te* (4884).
    **10** *At ego* (4888). **11** *Omitte* (4892). **12** *Sic enim* (4894). **13** *Nam per me* (4898). **14**
    *Au-ditione* (4901). **15** *Nam ego te* (4905). **16** *Tua tibi* (4907). **17** *eritque ea I-dumææ* (4912).
    **18** *Cuiusmodi* (4915). **19** *Ac vt leo* (4919). **20** *Er-go* (4926).
  - 926 col. 0 (margin left, whole): **21** *Ad eorum* (4933). **22** *Atque* (4936, line start). **23** *Pudet*
    (4942, line start; *De Damasco.* above it, unnumbered). **24** *Elanguit* (4945). **25** *Mirum* (4948). **26**
    *Ergo cadent* (4951, line start). **27** *incendamque* (4954, line start). **28** *De Cedare* (4956, the numeral
    beside the heading line itself). **29** *Sic dicit Ioua* (4959). **30** *Eo-rum* (4960). **31** *Fugite* (4964).
    **32** *Agite* (4969). **33** *quorum cameli* (4973). **34** *eritque* (4978).
  - 926 col. 1 (**margin cut by the page edge: no numeral visible**; placed by 1750's numerals, which stand beside the
    same lines, and the sense): **35** *Habitus* (4983). **36** *Sic dicit armipotens* (4987). **37** *adductis-que*
    (4989). **38** *obteramque* (4994). **39** *ponam in* (4998). **40** *Sed certo* (5001).
  - **Against the KJV:** in step 1–28 (1738's 1 the heading line *De Ammonitis.*). **1738 splits the KJV's 28**: its
    28 is the heading *De Cedare hasorianisque regnis, quæ subegit Nabuchodonosor Babyloniæ rex.* (KJV 28a), its 29
    *Sic dicit Ioua: agite, adscendite ad Cedar, et orientales perdite.* (KJV 28b). **From 29 on 1738 runs one
    ahead**: 30 = KJV 29 … 40 = KJV 39 (35 *Habitus Iouæ sermo … in Elamitas* = KJV 34).
- **Ch. 50** (to 50:29, in step with the KJV throughout):
  - 926 col. 1 (**margin cut**; placed by 1750's numerals beside the same lines and the KJV's starts, which agree):
    **1** *Sermo,quem* (5004, the heading-like first verse in roman). **2** *PVblicate* (5007, drop capital). **3**
    *Nam proficiscitur* (5013). **4** *Ea tempestate* (5018). **5** *sioniam sciscitantes* (5022; 1750's 5 beside
    *quirent, sioniam*). **6** *Oues perdi-tæ* (5025).
  - 927 col. 0 (gutter edge): **7** *Eas quicumque* (5031, numeral whole). **8** *Facessi-te* (5036, whole; beside
    *maiorum ipsarum spem.*). **9** *Nam ego excitabo* (5039, whole). **10** *eritque Chaldæa* (5045; the right edge of
    the *0* beside *reuertantur*). **11** *Quoniam* (5048; a fragment beside *ua.*). **12** *fœ-dabitur* (5051; a
    fragment beside *et sonipedum*). **13** *Præ Iouæ* (5055), **14** *Instruite* (5059), **15** *Canite* (5063),
    **16** *Exstir-pate* (5067), **17** *Di-spersum* (5072): hidden, placed by 1750's numerals and the KJV's starts,
    which agree.
  - 927 col. 1 (margin right, whole): **18** *Quare* (5077). **19** *Israelitam-que* (5082). **20** *Illa tempestate*
    (5087, line start). **21** *Aduersum terram* (5092). **22** *Bellicus* (5096, line start). **23** *Mirum est,
    eli-sum* (5097). **24** *Irretiui* (5101). **25** *Aperto* (5104). **26** *Inuadite* (5108). **27** *Ferro* (5112,
    line start). **28** *Auditur* (5115). **29** *Euocentur* (5119).

### Letters lost in the gutter or to the scan

- **925 col. 0** lies in the gutter. The margin numerals are hidden entirely. The first letter of most lines from 4852
  down shows only in part or not at all: *tham*, *cum* (4853), *redigetur*, *flagrabunt*, *eos*, *Ioua.*, *Hais*,
  *coloniæ*, *gendo*, ***abit*** (4861; one letter's room before *bit*, 1750 *abit.*), *cum* (4862), *bus.*,
  *effluxit* (4864; the *e* lost, the *ff* ligature whole), *confisa*, *det?*, *tum*, *mipotens*, *nitimis*,
  *quisque*, *te,* (4871), *captiuos*, *Sic* (4874), *superest*, *periitne*. Each written from the visible part, the
  line's width, the sense and 1750 (line for line). The first note's letter *l)* is hidden too (the call in 4848 is
  *l*, and 924 ended at *k)*).
- **926 col. 1**: the page's right edge cuts the margin and the line ends. Lines 4980–4986 are whole; from 4987 down
  the last characters are lost or partial, written from 1750 (line for line here) and the sense: 4987 *Ela-*, 4988
  *vir-*, 4989 *adductis-*, 4990 *ex*, 4991 *o-*, 4992 *nec*, 4993 *dis-*, 4994 *Ela-*, **4995 *hostibus,*** (the
  comma not seen; 1750 *hostibus,*), **4996 *inueham,*** (the same), 4997 *persecu-*, 4998 *in*, 4999 *in-*, **5000
  *Ioua.*** (the stop not seen; 1750 *Ioua.*), 5001 *captiuos*, 5004 *va-*, 5007 *nuntia-*, 5008 *ni-*, **5009
  *modum:*** and **5010 *Bel:*** (the colons not seen; 1750 *modum :*, *Bel :*), 5011 *turpificatæ*, 5012 *simula-*,
  5013 *eam*, 5014 *ter-*, 5015 *ea*, 5016 *abe-*, 5017 *tum*, 5018 *eoque*, 5019 *vna*, 5020 *plorantesque*, 5021
  *re-*, **5022 *viam,*** (1750), 5023 *con-*, 5024 *num-*, 5025 *perdi-*; the catchword *tæ*.
- **927 col. 0**: the left margin at the gutter's edge (numerals above); the text is whole.

### Misprints and odd forms kept as printed

- **4846 *SIc dicit soua:*** (49:1): the first letter of *Ioua* is a **long s** (hooked top, no crossbar; 7×), not
  the capital *I* of *Israel* in the next line: *ſoua*, a misprint for *Ioua*, written *soua* (s for ſ). 1750's OCR
  also has *foua* at 48:48 and *Ioua* here; kept.
- **5114 *quorum snp-/plicii*** (50:27): the second letter of *sup-* is an **n** (arch at the top, feet below; 6×),
  a turned *u*: kept as printed.
- **Note *n) Is fuit Esai nepos***: *Esai* (the genitive of *Esaus*, as in Castellio's Genesis 36, *Eliphazus porro
  Esai*); the line-final *i* and note *o)*'s *perferendi*'s *i* are set out of line at the right end of their lines
  (raised, separate), and note *q)*'s *paul-* ends in a displaced mark (a round point below the line), presumably the
  hyphen: written *paullo*.
- Lower case as printed: 4858 *rabbathanæ coloniæ*, 4956 *hasorianisque regnis*, 5022 *sioniam*, 5116 *ex babylonia
  terra*.
- Commas with no space after them, kept: 4841 *reuocabo,inquit*, 4859 *coloniæ,amicite*, 4864 *vallis,puella
  perfida,tuis*, 4921 *stabulum,sic ego faciam,vt*, 4926 *est,qui*, 4971 *degentem,(inquit Ioua,)seorsum*, 4978
  *perniciem,inquit Ioua:eritque* (a colon tight too; written `Ioua:#34 eritque`), 4980 *domicilium,deser-*, 4999
  *solium,sublato*, 5004 *Sermo,quem*, 5030 *colles,cuban-*, 5032 *niunt,comedunt*, 5044 *sagittæ,tamquam*, 5054
  *vastitas,in-*, 5056 *incoletur,eritque*, 5067 *eam,et*, 5101 *te,captaque*; note *q) similitudinem,quam*.
- Words set tight, written with the space: 4839 *et natæ*, 4893 *tuos pupillos*, 4911 *ueris, quam*, 4915 *bus
  attonitus*, 4928 *go audite*, 4943 *nuntio fluentes*, 5008 *sublato signo*, 5037 *te ex*.
- **4969 *moliatur, Agite,*** (49:31–32): a comma with a clear tail before the capital *Agite* (3×); 1750 *moliatur.*
  Kept.
- **4922 *erunt***: the *t* heavily inked, looking like *c* (5×).
- **5065 *muri,***: a faint small comma (5×), far lighter than *manus,* above; written (1750 *muri,*).
- **5078 *Israelitarum;***: a semicolon, the lower mark a point with a short tail (10×); 1750's OCR a colon.
- Stops checked: 4892 *sit.* (a point with a short hook, against the heavy-tailed *nis,* in the same line, 3×); 4933
  *bunt.*; 4940 *feminæ.*; 5072 *fugiat.* (a small point); 5090 *inuenientur;* (6×); 4881 *gite: … vertite:* (4×).
- ſ, not f (nub on the left only): 4892 *sit*, 5111 *supersit*, 5106 *depromsit*, note *u) vltus sit* (7×).
- Stray marks not written: a pale brown mark between *accepi* and *a* (4902, 5×); a pale ring before *Elanguit*
  (4945, 6×, show-through); a slanting speck after *leone,* in note *q)*.
- The vote's other misreadings restored from the page (246 rows changed), e.g. 4835 *honiis … tractum* (vote *emis …
  tractim*), 4845–4847, **4918–4919 *in ea nullus ho-/minum commorabitur. Ac vt leo*** (vote *nullus h-/ominum. #8 Ac vt
  ie*, losing *commorabitur*), **4945 *Elanguit Damascus in fugam*** (vote *Elanguit in rugam*, losing *Damascus*),
  4995 *mitas* (vote *mites*), 5020 *cum Iudæis* (vote *iudaeis*).

### Paragraph indents and drop capitals

No paragraph indent on the six columns: every text line's left edge is flush (925 col. 0's as far as the gutter
shows). Lines set centred or indented, each a heading line: **4845** *De Ammonitis.*, **4873** *De Idumæis.*, **4941**
*De Damasco.* (each centred, a line to itself); **4957** *quæ subegit Nabuchodonosor* (indented) and **4958**
*Babyloniæ rex.* (centred), the end of 49:28's heading; **4985** *deciæ Iudææ regis, in hæc* (indented) and **4986**
*verba.* (centred), the end of 49:35; **5005** *tem in Babyloniam Chaldæo-* and **5006** *rum terram fecit.* (centred),
the end of 50:1. Drop capitals, each over three lines with the next two set in beside it: row **4846** ***SIc*** (49:1)
and row **5007** ***PVblicate*** (50:2).

### Footnotes

Each note is written as its own row after col. 1's last text row and before the catchword; each is set across the page
foot.

- **925** (letters running on from 924's *k)*):
  - **l)** `% l) Ammonitarum deus.` (call before ***Melchomus***, *occupauerit ˡ Mel-/chomus*, 4848; the letter hidden
    in the gutter). Vote row 4877 (note line 1), **moved** after 4926 as `925 1 900`.
  - **m)** `% m) quæ te a nemine inuadi posse putas.` (call before ***quis me inuadet***, 4865). Added `+ 925 1 901`
    (in vote row 4877).
  - **n)** `% n) Is fuit Esai nepos, Eliphazi filius, a quo mons Seir Theman adpellatur.` (call before ***Themane***,
    4875). Vote row 4878 (note line 2, which holds most of it), **moved** as `925 1 902`.
  - **o)** `% o) perferendi supplicii.` (call before ***potandi***, *scilicet ᵒ potandi poculi insolentes*, 4895).
    Added `+ 925 1 903`.
  - **p)** `% p) montibus et siluis.` (call before ***fastigio***, *ex Iordanis ᵖ fastigio*, 4920). Added `+ 925 1
    904`.
  - **q)** `% q) hoc dicit propter similitudinem,quam paullo ante duxit a leone,` (call before ***pastor***, *quisnam
    ᑫ pastor est*, 4926). Vote row 4879 (note line 3), **moved** as `925 1 905`; its end (line 4, *lo ante duxit a
    leone,*) was lost by the vote. The last mark is a heavy point with a tail below the line (5×), written as a comma;
    see uncertain.
- **927**:
  - **r)** `% r) gentes ad extremum vastantur.` (call before ***gentium***, *vsque adeo ʳ gentium exitus*, 5054).
    Added `+ 927 1 901`.
  - **s)** `% s) vincitur.` (call before ***dat manus***, 5064). Added.
  - **t)** `% t) homines præcipuos,` (call before ***tauros***, *omnes eius ᵗ tauros*, 5112). Added. The *s* of
    *homines* is battered (it looks like a semicolon); the final mark a heavy point with a tail (4×).
  - **u)** `% u) qui Babylonios vltus sit ob profanatum suum templum,` (call before ***eius templi***, *scilicet ᵘ eius
    templi*, 5119). Added. The last word battered (*templum*, the *p* inked over), then a comma-like mark.
  - The vote had none of these notes.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves, and no asterisk.

### Rows lost, added, removed

- **Removed (3)**: 4979 (926's running head), 5026 and 5027 (927's running head).
- **Added (9)**: notes *m)*, *o)*, *p)* (925), *r)–u)* (927); catchword *tæ* (926); the col.-1 line *quidquid tibi
  ego imperaui, facito.* split from 5047 (`+ 927 1 900`).
- **Moved out of order** (for `merge.py`'s `MOVED`): **4877, 4878, 4879** (notes *l)*, *n)*, *q)*, from 925 col. 0
  lines 100–102 to after 4926). The catchword rows 4927 and 5125 are already in place after the notes.

### Wording doubts (1738 against 1750)

1750 is line for line and word for word with 1738 through the range, except spelling and stops:

- **49:1** 1738 ***soua*** (misprint) / 1750 *Ioua*.
- **49:33** 1738 *commorante* / 1750's OCR *commorente* (likely its OCR).
- **50:15** 1738 ***vlciscimini*** / 1750's OCR *vlciscemini*.
- **50:27** 1738 ***snp-/plicii*** (turned u) / 1750 *sup-/plicii*.
- Stops only: 49:4 *perfida,tuis* / *perfida tuis*; 49:31 *moliatur, Agite* / *moliatur. Agite*; 49:30 *capian-/tur,
  tentoria* / *tur: tentoria*; 50:18 *Israelitarum;* / *:*; 50:20 *tempore, (inquit Ioua,)* / *tempore ( inquit
  Ioua)*; 50:21 *facito.* / *facito;*.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of the KJV's 48:46–47, 49:1–39 and 50:1–29 is there, each clause accounted for. Some clauses are rendered
by Castellio's single phrases or left implicit:
- 49:3 "lament, and run to and fro by the hedges" as *plangendo pererrate sepes*;
- 49:19 "who will appoint me the time?" folded into *quis mecum congrediatur?*;
- 49:32 "them that are in the utmost corners" as *in omnes vltimarum regionum ventos*;
- 50:21 "the land of Merathaim … the inhabitants of Pekod" as *terram contumacem … puniendos incolas*; **the KJV's
  "saith the LORD" in 50:21 has no *inquit Ioua* on the page** (Castellio's rendering; 1750 the same);
- 50:24 "I have laid a snare for thee" as *Irretiui te*.

Nothing was lost by my reading (the vote had lost *commorabitur* in 49:18 and *Damascus* in 49:24; restored), and
nothing else is missing from the page.

### Uncertain (for Claude to check on the page)

1. **49:1 `#1` on *De Ammonitis.*** (4845): the margin is hidden; 1750's 1 stands beside *SIc dicit*. Kept on the
   heading line (the chapter's first row, as reader 17's 48:1 *De Moabitis.*). By contrast I put **49:7 at *Sic
   dicit*** (4874), leaving *De Idumæis.* (4873) unnumbered, as 1738's visible 23 stands beside *Pudet*, not *De
   Damasco.* (4941); 28 stands beside the heading *De Cedare* itself.
2. **925 col. 0 (48:47–48, 49:1–7)** and **926 col. 1 (49:35–40, 50:1–6)**: no numeral visible; placed by 1750
   (line for line) and the KJV's starts. 927 col. 0's 13–17 the same.
3. **926 col. 1's line ends** (4987–5025): letters and stops at the cut edge taken from 1750, notably the commas of
   4995 *hostibus,* and 4996 *inueham,*, 5000 *Ioua.*, the colons of 5009 *modum:* and 5010 *Bel:*, 5022 *viam,*.
4. **4846 *soua***: long s for *I* (7×).
5. **Note-final marks**: *q) … a leone,*, *t) homines præcipuos,*, *u) … templum,*: heavy points with tails, written
   as commas; the footnote type is battered (cf. *vincitur.*, *deus.*, *putas.* with round points). Perhaps full
   stops.
6. **5078 *Israelitarum;*** (semicolon at 10×; 1750 colon) and **5065 *muri,*** (faint comma).
7. **4969 *moliatur, Agite***: a comma before the capital (1750 a full stop).

### Summary

291 rows in the range (4835–5125): **288 kept** (246 changed from the vote), **3 removed** (4979, 5026, 5027), **9
added**: 297 rows written. Chapters and verses: 1738's 48:46–48, 49:1–40, 50:1–29 (`\c 49`, `\c 50` right). 1738's
48:48 = KJV 48:47; 1738's 49:28–29 = KJV 49:28; 49:30–40 = KJV 49:29–39; ch. 50 in step.

## Reader-19


I read every row on the whole page images (`1738-page-0928/0929/0930.jpg`), and looked at the foot of 0927 too. I
viewed each page at 0.4× for the layout, then each column in bands of about eight lines at 1.3–1.4×, and zoomed
doubtful letters, stops, footnote calls and letters, f/ſ and the margin numerals at 3–8×; the gutter (929 col. 0) and
the cut right edges (928 col. 1, 930 col. 1) separately at normalized contrast. I used the reading sheets (363–383)
for their labels and for the duplicated rows at the head of chapter 51 (sheet 368), and kept strictly to rows
5126–5409. **1750 (`sources/archive/1750/text.txt` lines 120340–120712) is line for line with 1738 for 50:29–50:43
and for most of 51:1–51:24**; I used it as a check on wording and for the letters the page edge cuts off on 928 col.
1. Wikisource has none of my range. The doubts file has no place on 927–931.

**The foot of 927** (reader 18): col. 1 ends with 50:29 *… prorsus ei / parem gratiam referte, quæ in Io-*, then the
signature *Hhh 3* and the catchword *uam,* (row 5125). Its notes *r)–u)* (*r) gentes ad extremum vastantur. s)
vincitur. t) homines præcipuos. u) qui Babylonios vltus sit ob profanatum suum templum.*) end on 927: **nothing runs
over onto 928**. So my first row continues 1738's 50:29 (= KJV 50:29); the margin's 30 stands beside my second row.

### Leaves and what is on them

- **928** (p. 854, verso; running head *854* / *IEREMIAS.* / *Cap. 50. 51.*, not in the vote): col. 0: rows
  5126–5174 (50:29 *uam,quæ* – 50:44 *est. Ac veluti leo ex Iordanis fasti-*), margin left, whole. Col. 1: rows
  5175–5188 (50:44 *gio adscendit* – 50:46 *… audiendo.*), a rule, *CAPVT LI.* (`\c 51`, row 5189) and its italic
  summary (*In Babylonem spiritum perniciosum immittens Ioua. Poculum inebrians Babylon. Ex Media Babylonis excidium.
  Iudæorum Ioua vindex in Babylonem. Mandatum a Ieremia Saraiæ cubiculario Sedeciæ.*; not in the vote), then rows
  5191–5220 (51:1 *SIc dicit Ioua* – 51:9 *… si forte sanetur. Me-*). **The page's right edge cuts col. 1's whole
  margin and the last letter or two of most lines** (below). Footnotes *x)*, *y)* in two lines across the page foot:
  not in the vote, added. Catchword *dicati* (row 5221, the *i* cut by the edge), placed after the notes. No signature.
- **929** (p. 855, recto; *Cap. 51.* / *IEREMIAS.* / *855*): vote row **5222** `Lap. j i.` is the running head
  *Cap. 51.*: **removed**. Col. 0: rows 5223–5270 (51:9 *dicati sumus* – 51:23 *… per te prætores*), **its margin in
  the gutter**: only fragments of the numerals show (below). Col. 1: rows 5271–5316 (51:23 *et præsides contundo* –
  51:35 *… Crudelitatis aduersum*), margin right, whole. Footnotes *z), a)–f)* in four lines across the page foot:
  not in the vote, added. Signature and catchword on one line, *Hhh 4* … *me* (row 5317, `Hhh 4`; the catchword
  *me* was run into row 5270): written `% Hhh 4 me`.
- **930** (p. 856, verso; *856* / *IEREMIAS.* / *Cap. 51.*): col. 0: rows 5318–5359 plus seven lines the vote had run
  into col. 1's rows (51:35 *me carnemque* – 51:49 *… Per Ba-*), margin left, whole. Col. 1: rows 5360–5408 (51:49
  *bylonem cecidere* – 51:60 *… scripta verba,*), **the page's right edge cuts the margin** (two fragments only).
  Footnotes *g)–k)* in two lines across the foot: not in the vote, added. Catchword *Sara-* (row 5409). No signature.

I counted each column's lines against the page: 928 col. 0 49, col. 1 14 + 30; 929 col. 0 48, col. 1 46; 930 col. 0
49, col. 1 49.

**Chapter rows.** `\c 51` (5189) stands where the page's *CAPVT LI.* stands (928 col. 1): kept unchanged. No heading
or summary line was left as a text row; but the vote has the drop-capital block at 51:1 three times over (below).

### Joined, duplicated and lost rows (the vote's order is kept; nothing moved)

- **5190** (`#1 Sic did`, labelled 928 col. 1 line 74): the crop is the whole three-line block of the drop capital
  *S* (sheet 368), a second reading of the lines in 5191, 5193 and 5195: **removed**.
- **5192** (`et me`, line 75) and **5194** (`exrits`, line 76): second readings of the lines in 5193 (*et incolas
  Lebcamai spiritum*) and 5195 (*excitabo perniciosum, im-*), the same crops: **removed**. I kept 5191, 5193, 5195
  (lines 78–80), whose numbering runs on into 5196 (line 81).
- **5227** (929 col. 0 line 12) held col. 0's *sa, ad æthram vsque elata. Pro-* and col. 1's *cerunt, inquit Ioua.
  Ego tibi mi-*: **split**; the second written as `+ 929 1 900` between 5274 and 5275 (its place).
- **5270** (929 col. 0 line 98) held *las et eorum iuga, per te prætores* and the foot line's *Hhh 4 … me*: the junk
  dropped; the signature and catchword are row 5317.
- **930**: six rows held a line of each column (the vote kept them in col. 1's order). Each keeps its col. 1 line in
  place, and col. 0's line is added as a `+` row where it stands:
  - **5377** (`gnos ad csedem, tamquam arietes auditur'a Babylone, ingensque`) → 5377 *auditur a Babylone, ingensque*
    (col. 1) + `930 0 900` *gnos ad cædem, tamquam arietes* (after 5334).
  - **5378** → 5378 *clades ex chaldæa terra, quoniam* + `930 0 901` *cum hircis. Ergone expugnata* (after the above).
  - **5398** → 5398 *cassum populi, et nationes igni sese* + `930 0 902` *fama, itemque post eum per an-* (between
    5353 and 5354; the vote's col. 0 had *per annum* → *num fama* with this line lost).
  - **5405–5408** (col. 1's last four lines, *Igitur quum scripsisset … scripta verba,*) → kept as col. 1; col. 0's
    last four lines added as `930 0 903–906`: *ouabitque super Babylone et cælum* / *et terra, et quæcumque sunt in
    eis,* / *quum ab aquilone venerint ei de-* / *populatores, inquit Ioua. Per Ba-* (after 5359).
  - The vote's 5377/5378 keep their labels *line 21/22* (they were col. 0's line numbers); 5405–5408 keep *91–94*.
- **5391**: the vote's `t somnum dormiant ae-` had lost *briabo, vt*; the line is *briabo, vt somnum dormiant æ-*.
- **Moved out of order (for `merge.py`'s `MOVED`): none.** The catchwords 5221, 5317 and 5409 already follow col. 1's
  last text row; the notes are added before them.

### Verse numbers

The vote's numbers were wrong throughout: in ch. 50 they ran from `#13 Tibi ego` to `#17 qui arcus` (for 31–42, with
gaps), and in ch. 51 (`#2 Ego tibi`, `#3 Repen-`, `#4 ita vt`, `#5 Efferte`, … `#19
Itaque`; nothing from 51:1 to 51:24 in place). **1738's numbering agrees with the KJV's throughout my range.**

- **Ch. 50** (928 col. 0, margin left, whole; 928 col. 1, margin cut):
  - **30** *quam ob caussam* (5127; the 30 beside *superbierit,*, the verse after the wide space). **31** *Tibi ego*
    (5130). **32** *lapsusque* (5134, line start). **33** *Sic dicit* (5137, line start). **34** *Sed* (5140). **35**
    *Gladii* (5144). **36** *gladii hariolis* (5147). **37** *gladii equis* (5149). **38** *ariditas* (5152; the 38
    beside *eius facultatibus diripiendis: ari-*). **39** *Itaque degent* (5155). **40** *Vt est* (5159). **41**
    *Aduenturus* (5163). **42** *qui arcus* (5166). **43** *Horum* (5171; the 43 half a line low, between *lon.* and
    *rex*). **44** *Ac veluti* (5174; the 44 stands a line low, beside the blank under the column).
  - Col. 1 (margin cut): **45** *Ergo audite* (5181), **46** *Ad Babylonis* (5186), placed by sense at the KJV's
    starts (1750's 45, 46 agree).
- **Ch. 51**:
  - 928 col. 1 (**margin cut; placed by sense at the KJV's starts**): **1** *SIc dicit* (5191). **2** *im-mittamque*
    (5195). **3** *In eam* (5200, line start). **4** *cadantque* (5203). **5** *Non enim* (5205). **6** *Fugite*
    (5209). **7** *Poculum* (5214, line start). **8** *Re-pente* (5217). **9** *Me-dicati* (5220). 1750's numerals here
    are lost in its OCR.
  - 929 col. 0 (**gutter: fragments only**, normalized contrast): **10** *Pro-fert* (5227, the *0* of 10 beside *sa,
    ad æthram*). **11** *Acuite* (5230; the *1*). **12** *In Babylonis* (5235; the *2*). **13** *O quæ* (5240, line
    start; the *3*). **14** *Iu-rat* (5242; the *4*). **15** *is, qui* (5246; a fragment beside *tra te celeusma*).
    **16** *Qui voce* (5249; fragment). **17** *Bardus* (5253; fragment). **18** *Va-na* (5256) and **19** *Non talis*
    (5258): no fragment visible, placed by sense. **20** *Tu mihi* (5262; fragment). **21** *per te equos* (5264, the
    last *per* of *contundo, per te regna perdo, per*; fragment beside that line). **22** *per te viros* (5266;
    fragment beside *vectores*). **23** *per te pasto-res* (5268; fragment beside *lescentes*).
  - 929 col. 1 (margin right, whole): **24** *Repen-damque* (5271). **25** *Ego tibi minitor* (the split line, `+ 929 1
    900`). **26** *ita vt* (5279). **27** *Efferte* (5282). **28** *destinate* (5289). **29** *ita vt commota* (5292).
    **30** *Desiere* (5297). **31** *Occurrit* (5301; the 31 half a line low). **32** *occupatos* (5304). **33** *Sic
    enim* (5306). **34** *Consumsit* (5311). **35** *Crudelitatis* (5316).
  - 930 col. 0 (margin left, whole): **36** *Ita-quo* (5321). **37** *vt sit Babylon* (5325; the 37 beside *venam
    exsiccabo,*). **38** *Illi simul* (5328). **39** *Hos ego* (5330). **40** *deducam* (5334). **41** *Ergone* (`930
    0 901`). **42** *Scandit* (5338). **43** *Redactæ* (5340). **44** *Animaduertam* (5344). **45** *E-migrate* (5348).
    **46** *neue* (5351). **47** *Itaque tempus* (5356, line start). **48** *ouabitque* (`930 0 903`, line start).
    **49** *Per Ba-bylonem* (`930 0 906`).
  - 930 col. 1 (**margin cut**; fragments at the edge beside 5362 *O elapsi ex ar-* and 5369 *… inquit Ioua,*): **50**
    *O elapsi* (5362). **51** *Pu-det* (5365). **52** *Ergo tempus* (5369, line start). **53** *Etiam si* (5372).
    **54** *Querula* (5376). **55** *quoniam* (5378; see uncertain). **56** *Inuadunt* (5383). **57** *Ita-que* (5388).
    **58** *Sic dicit* (5394, line start). **59** *Mandatum* (5399). **60** *Igitur* (5405, line start).
  - Reader 20 has 51:61 (*Saraiam sic adloquitur*, 931) onward; 1750 has 64 verses in ch. 51, as the KJV.

### Letters lost in the gutter or to the scan

- **928 col. 1** (51:1–9): the page edge cuts the margin and the end of most lines. Written from the visible part, the
  sense and 1750 (line for line here): 5191 *Babylonem* (the last *m* in part), 5193 *spiritum*, 5195 *im-* (hyphen
  lost), 5196 *ventila-*, 5197 *eiusque*, **5198 *eam mali*** (*mal* visible; 1750 *mali*), **5199
  *circumsidentes,*** (stop lost; 1750's comma), 5200 *et*, 5201 *parcen-*, 5202 *omnem*, 5203 *cadantque*, 5204
  *vicos*, 5205 *sunt*, 5206 *Ioua*, 5207 *cri-*, 5208 *Augustum*, 5209 *ex*, 5210 *con-*, **5211 *deleamini:***
  (1750), 5212 *tem-*, **5213 *præmium,*** (stop lost; 1750's comma, though *Poculum* follows with a capital), 5214
  *in*, 5215 *inebri-*, 5216 *genti-*, 5217 *Re-*, **5218 *fracta est:*** (stop lost; 1750), 5219 *dolo-*, 5220 *Me-*,
  catchword *dicati*. Lines above the CAPVT (5175–5188) reach the edge but are whole.
- **928 note *y)***: *destituti,* at the edge (the comma's tail visible).
- **929 col. 0**: margin in the gutter (above); the text is whole.
- **930 col. 1**: the margin cut; the line ends are whole.

### Misprints and odd forms kept as printed

- **5131 *o superbc*** (50:31): the last letter is a *c*, with a ball terminal and no crossbar (8×), beside a clear
  *e* in *super-*. A worn *e* or a wrong sort; written as it stands. See uncertain.
- **5321–5322 *Ita-/quo sic dicit*** (51:36): *quo* clearly (3×), a misprint for *que*. 1750 *Itaque*. Kept.
- **Note *x) eadem capite 40.*** (928): the lion passage recurs at 49:19, not in ch. 40; *4o* is clear. Kept.
- **Note *y) … sed quia cum in Iudæa offenderunt,***: *cum* (a *c*, 4×), where the sense wants *eum*; the note ends
  in a comma (a tail, 5×). Kept.
- **Notes *e) excidii,* and *f) Sionis verba,*** (929) end in commas (tails, 4×). Kept.
- **Note *a) Eadem cap. 10.*** (929): its call stands before *Iu-rat* (51:14), though the passage like ch. 10
  (10:12–16) is 51:15–19. Kept where printed.
- **5250 *aquæ multitudinem*** (51:16): *aquæ* (the vote's *aquas*); 1750 *aquae*.
- **5231 *Ioua Me*** / **5232 *dorum*** (51:11): no hyphen printed after *Me* (the line is full). Written without.
- **5273 *Chaldææ*** (51:24), **5286 *Minææ*** (51:27), **5321 *Chaldææ*** (51:35), **5402 *Iudææ*** (51:59): double
  *æ* as printed.
- **5378 *ex chaldæa terra***, **5295 *babyloniam terram***: lower case as printed (1750 the same).
- **5338 *Sesach*** (51:41): ſ (nub on the left only, 6×).
- **Note *i) victimas et ferta.***: *ferta* (f, with the crossbar on both sides at 8×; Castellio's *hostias et ferta*
  in 1 Kings and *sacrificia atque ferta* in 1 Samuel).
- **5256 *sint fusilia***: ſ in *sint* (left nub; *fint* would not be a word); 5137 ***fit** Israelitis* (f, crossbar
  both sides, 6×).
- **5152 *diripiendis***: the second *i* has a small hook for its dot (4×); not an accent. **5365 *Hierosolyma***: a
  speck above the *o*; not an accent. **5250**: a speck above the *m* of *multitudinem*.
- **5156–5157 *agentque in ea struthiones***: so printed (1750's OCR *egentque*).
- Commas with no space after them, kept: 5126 *uam,quæ*, 5130 *tes,inquit*, 5133 *es,tempus*, 5168
  *misereantur,voce,ritu maris,sonan-*, 5170 *viri,aduersum te,puella*, 5173 *ripitur,qualis*, 5176 *faciam,vt*,
  5210 *Babylone,et*, 5283 *gentes,de-*, 5300 *habitationibus,refractis-*; colon 5322 *Ioua:ego*.
- Words set tight, written with the space: 5135 *lente nullo*, 5152 *eius facultatibus*, 5153 *aquis exsiccandis*,
  5157 *in ea*, 5170 *puella Baby-*, 5250 *aquæ multitudinem*, 5265 *te equos*, 5268 *lescentes et*, 5345 *in Belem*,
  5349 *ex ea mei*, 5354 *num fama*.
- Spaces before stops dropped (*superbc ,*, *Babylone ,et*, many others).
- Stops looked at: 5163 *morabitur.* (a small round point, 4×; *Aduenturus* follows); 5169 *equis,* (a faint comma,
  5×); 5205 ***transfossi,*** (a comma with its tail, 8×; the first *s* printed faintly; 1750 *transfossi.*); 5228
  *nostram:*; 5238 ***componite;*** (the lower mark has a tail, 3×; 1750 *componite:*); 5385 *depopulatores,* (1750
  *;*).
- The vote's other misreadings restored from the page (243 rows changed in text), e.g. 5134 *lapsusque iacebit
  superbus* (vote *lapfmqneiacebit ftiperbas*), 5193 *Lebcamai* (vote *Lebcamat*), 5246 *tra te celeusma recinant*
  (vote *teccleusmarecinant*), 5272 *damque, spectantibus vobis* (vote *spe , auribus vobis*), 5376 *inquit Ioua*
  (vote *inquit Tene*), 5390–5391 *milites ine-/briabo, vt* (vote *etmilites v-/t*).

### Paragraph indents and drop capitals

No paragraph indent on the six columns: every left edge is flush (929 col. 0's as far as the gutter shows). 5188
*more apud gentes audiendo.* is the short last line of ch. 50. One drop capital: row **5191** ***SIc*** (51:1), over
three lines (5191, 5193, 5195), the next lines set in beside it.

### Footnotes

Each note is written as its own row after col. 1's last text row and before the catchword; each set across the foot.
None was in the vote.

- **928** (running on from 927's *u)*):
  - **x)** `% x) eadem capite 40.` (call before ***Ac veluti leo***, 5174, 50:44). `+ 928 1 900`.
  - **y)** `% y) non ideo in Chaldæa exsulant, quia sint a Deo destituti, sed quia cum in Iudæa offenderunt,` (call
    before ***Non enim viduati sunt***, 5205, 51:5). `+ 928 1 901`; it fills the rest of line 1 and line 2.
- **929**:
  - **z)** `% z) opibus adfluis, vt arbores in humido loco.` (call before ***in humore copioso***, 5240, 51:13).
  - **a)** `% a) Eadem cap. 10.` (call before ***Iu-rat***, 5242, 51:14).
  - **b)** `% b) Babylon quæ elata es et excellens.` (call before ***mons perniciose***, 5275, 51:25).
  - **c)** `% c) horridos et densissimos.` (call before ***hirsutarum erucarum***, 5288, 51:27).
  - **d)** `% d) exhaustam aquam. Nam Cyrus Euphratem ab vrbe corriuasse alio et per alueum ingressus esse dicitur.`
    (call before ***stagna***, 5305, 51:32). *aquam·* has a raised point; *et* is blotted.
  - **e)** `% e) excidii,` (call before ***messis***, 5311, 51:33; the call at the line's start).
  - **f)** `% f) Sionis verba,` (call before ***Consumsit***, 5311, 51:34).
  - `+ 929 1 901–907`.
- **930**:
  - **g)** `% g) hoc est cædis, scilicet autores sunt.` (call before ***sanguinis***, 5320, 51:35).
  - **h)** `% h) Medi.` (call before ***Illi simul***, 5328, 51:38).
  - **i)** `% i) victimas et ferta.` (call before ***bolum***, 5345, 51:44).
  - **k)** `% k) quod opus magno cum labore fecerint, id igni flagrabit.` (call before ***igni succendentur***, 5396,
    51:58).
  - `+ 930 1 907–910`.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves. **One asterisk**: 5191 *SIc dicit Ioua:\* ego* (51:1), after *Ioua:* (6×),
with no note on 928: taken out. (The vote's `est. *` at 5174 is the italic note call *x*, not an asterisk.)

### Rows lost, added, removed

- **Removed (4)**: 5190, 5192, 5194 (duplicate readings of the drop-capital lines), 5222 (929's running head).
- **Added (21)**: 2 notes on 928; 929's split line (`+ 929 1 900`) and 7 notes; on 930 seven col. 0 lines run into
  col. 1's rows (`930 0 900–906`) and 4 notes.
- **Moved: none.**

### Wording doubts (1738 against 1750)

1750 follows 1738 word for word in my range except:

- **51:36** 1738 ***Ita-/quo sic dicit Ioua*** / 1750 *Itaque sic dicit Ioua*: a misprint in 1738, kept.
- **51:2** 1738 ***eam mal[i]*** (the end cut by the scan) / 1750 *eam mali tempore*: written *mali*.
- **50:39** 1738 *agentque* / 1750's OCR *egentque* (1750's OCR, likely).

Stops only: 50:42 *voce,ritu maris,sonantes* / *voceritu maris sonantes*; *ordinati, vt* / *ordinati vt*; 51:5
*transfossi, Non* / *transfossi. Non*; 51:12 *componite;* / *componite:*; 51:56 *depopulatores,* / *depopulatores;*.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of 50:29–46 and 51:1–60 (KJV) is there, each clause accounted for. Castellio's renderings worth naming:
- 50:29 "the Holy One of Israel" as *Israelitarum Augustum* (likewise 51:5);
- 50:37 "the mingled people" as *promiscuo vulgo*, "they shall become as women" as *effeminando*;
- 51:1 "Leb-kamai" kept as *Lebcamai*;
- 51:19 "the tribe of His inheritance" as *eorumque hereditatis sceptrum* (Israel not named, as in 10:16's wording);
- 51:27 "Ararat, Minni, and Ashkenaz" as *Armeniæ, Minææ, et Ascaniæ*;
- 51:41 "Sheshach" as *Sesach*;
- 51:59 "a quiet prince" as *cubicularius*.

Nothing was lost by my reading (the vote had lost 51:46 *fama, itemque post eum per an-*, 51:57 *briabo, vt*, and
run 51:48–49's four lines and 51:40–41's two into col. 1's rows: all restored), and nothing is missing from the page.

### Uncertain (for Claude to check on the page)

1. **5131 *superbc*** (50:31; 928 col. 0 line 9): a *c*-shaped letter where *superbe* is wanted. Written *superbc*
   as seen; if Claude reads a worn *e*, write *superbe*.
2. **51:1–9 (928 col. 1)**: the margin is cut entirely; all nine starts placed by sense at the KJV's. The line ends
   supplied from 1750 (above), in particular the stops after *circumsidentes*, *deleamini*, *præmium*, *fracta est*.
3. **51:55 at *quoniam*** (5378): 930 col. 1's margin is cut. I put 55 at *quoniam* (the KJV's "Because"); 1750's
   OCR has its 55 beside the next line but one (*litque ex ea ingentem eorum*), which may be its numeral set low.
4. **51:18–19 (929 col. 0)**: no fragment in the gutter; placed at *Va-na* and *Non talis*.
5. **Note *y)*'s *cum*** and its final comma; **note *x)*'s *capite 40***: as printed, against the sense.
6. **5205 *transfossi,*** before the capital *Non* (51:5): a comma on the page, 1750 a full stop.

### Summary

284 rows in the range (5126–5409): **280 kept** (243 changed from the vote in text), **4 removed** (5190, 5192, 5194,
5222), **21 added**: 301 rows written. Chapters and verses: 1738's 50:29 (cont.)–46 and 51:1–60 (`\c 51` right),
all in step with the KJV.

## Reader-20


I read every row on the whole page images (`1738-page-0931/0932.jpg`) and looked at the foot of 0930. I viewed each
page at 0.4× for the layout, then each column in bands of eight or nine lines at 1.3–1.4×. I zoomed doubtful letters,
stops, the footnote call, f/ſ and the margin numerals at 3–8×, and looked at 932's cut right margin at normalized
contrast. I used the reading sheets only for their labels and kept strictly to rows 5410–5586. **1750
(`sources/archive/1750/text.txt` lines 120709–120922) is nearly line for line with 1738 here** (from 52:1 *cim,
matre* on it breaks a word or two differently, then falls back in step at 52:21 *ti cubitos*). I used it as a check on
wording and on the verse numbers 1738's margin lacks. Wikisource has only chapters 1–3. The doubts file has no place
on 930–932.

**The foot of 930** (reader 19): col. 0 ends with 51:49 *populatores, inquit Ioua. Per Ba-*, col. 1 with *illa in
Babylonem scripta verba,* and the catchword *Sara-* (row 5409). Its footnotes *g) h) i) k)* fill two lines across the
page foot and end there (*k) quod opus magno cum labore fecerint, id igni flagrabit.*). **Nothing runs over onto
931.** So my first row, *Saraiam sic adloquitur*, continues the sentence that 930 col. 1 begins (*Igitur quum
scripsisset … verba,*).

### Leaves and what is on them

- **931** (p. 857, recto; running head *Cap. 51. 52.* / *IEREMIAS.* / *857*, not in the vote): col. 0: rows
  5410–5423 (51:61 *Saraiam* – 51:64 *… Hactenus verba Iere-/miæ.*), a rule, ***CAPVT LII.*** (`\c 52`, row 5424, the
  vote's `\c 1`), its italic summary in five lines (*Sedeciæ regis anni, regnum, mater, impietas, / calamitas,
  captiuitas, vincula ad mortem. / Hierosolymæ incendium, depopulatio. Re-/liquiarum exsilium. Ioachinus ex vincu-/lis
  productus, honore adfectus.*; the vote has the last three lines as rows 5425–5427: **removed**), then rows 5428–5455
  (52:1 *NAtus* – 52:8 *… persecuti Chaldæi*). Margin on the left, whole. Col. 1: rows 5458–5506 (52:8 *milites* –
  52:21 *… in altitudinem columna*), margin on the right, whole. Footnote ***l)*** in two lines across the page foot:
  vote rows **5456** and **5457** (labelled 931 col. 0 lines 102–103), joined into one row (5456) and moved after col.
  1. Catchword and signature on one line under col. 1: ***Hhh 5*** and ***vna,*** (row 5507, kept as one `%` row).
- **932** (p. 858, verso; running head *858* / ***LAMENTATIONES.*** / *Cap. 52. 1.*: vote row **5535** (`Cap. 5». i.`,
  labelled 932 col. 1 line 3): **removed**): the upper half is Jeremiah's: col. 0 rows 5508–5534 (52:21 *vna, ambitu*
  – 52:27 *… ex ipsorum*), margin left, whole; col. 1 rows 5536–5562 (52:27 *patria deportauit.* – 52:34 *… aluit,
  quamdiu vixit.*), margin right, **cut by the page's edge** to the first digit of each numeral. Then an ornament
  across both columns, the title ***IEREMIAE / LAMENTATIONES.***, *CAPVT I.* with its italic summary (*Hierosolymam
  lamentans vates. Vrbis et incolarum ærumnæ. Peccata tanti mali caussa.*), *G. L.*, and Lamentations 1:1–4 in two
  columns (*POSTQVAM actis in captiuitatem … Viæ Sionis*), with the catchword *lu-* at the foot. **Rows 5563–5586 (the
  vote's `\c 1`, the summary's last word *caussa.*, the prose preface *POSTQVAM … his verbis: H.*, 1:1–3 and the
  start of 1:4, and a stray *o.*) are Lamentations, not this book: all removed.** **No footnote, catchword or
  signature belongs to Jeremiah's part of 932**: the page foot is Lamentations' text and its catchword *lu-* (not in
  the vote's rows for this book).

Otherwise the vote's leaf and column labels match the pages. **No joined rows; no text line lost.** I counted each
column's lines against the page: 931 col. 0 14 + 28, col. 1 49; 932 col. 0 27, col. 1 27. The vote's skip in line
numbers on 931 col. 0 (18 → 21) is *CAPVT LII.* and the summary's first two lines.

**Chapter row.** `\c 52` (row 5424, the vote's `\c 1`) stands where the page's *CAPVT LII.* stands (931 col. 0, below
the rule after 51:64): corrected. No other chapter row in my range is Jeremiah's.

**51:64's last words.** 1738 prints the KJV's *Thus far are the words of Jeremiah* as the end of 51:64, in roman, run
on after a wide space in the same paragraph: *… ac defe-/tiscentur. Hactenus verba Iere-/miæ.* (rows 5422–5423),
with no margin number, heading or change of type. 1750 the same.

### Verse numbers

The vote's numbers were wrong throughout (in ch. 51 `#20 Deinde`, `#21 Euphratem`; in ch. 52 `#1` on the summary,
then `#2 et omnes` (13), `#3 Omnes` (14), `#4 * Reliquias` (15), `#5 capitulo` (22), `#6 Erant` (23), `#7 Anno` (30),
`#8 An-` (31), `#9 regem` (32), none in 931 col. 0). I placed every `#N` again from the margins.

- **Ch. 51** (931 col. 0, margin left, whole):
  - **61** *Saraiam* (5410, the page's first line; numeral beside it). **62** *tute* (5413, line start after the
    colon of *ita dicas:*; numeral beside it). **63** *Deinde* (5416). **64** *ita dicens* (5419, after the tight
    comma: `Euphratem,#64 ita dicens:`; numeral beside the line that opens with *Euphratem,*, the end of 63's clause).
  - **Against the KJV:** the KJV's 62 begins with *Then shalt thou say*, which is 1738's *atque ita dicas:* at the end of
    5412, inside 1738's 61. Otherwise in step (61 *And Jeremiah said to Seraiah* = *Saraiam sic adloquitur*). See
    uncertain.
- **Ch. 52** (34 verses, as the KJV):
  - 931 col. 0 (margin left, whole): **1** *NAtus* (5428, drop capital). **2** *Is Iouam* (5432). **3** *quoniam*
    (5434, line start). **4** *Itaque* (5438). **5** *Quumque* (5444; the numeral blotted, *;*-like). **6** *quarti* (5446).
    **7** *irruptum* (5448: the 7 stands beside the next line, *bem, omnesque milites*, which opens mid-word, so the
    verse begins on the line above at the sense break; the KJV's 7 *Then the city was broken up*). **8** *Sed Sede-*
    (5454).
  - 931 col. 1 (margin right, whole): **9** *comprehenderunt* (5460; the 9 beside *litibus, comprehenderunt, et*;
    1750's 9 beside the same line; see uncertain). **10** *et Reblathæ* (5464). **11** *tum ipsius* (5467, line start).
    **12** *Mensis* (5471, indented line). **13** *ædemque* (5476: the 13 stands half a line low beside *Iouæ, et regiam,
    et omnes Hie-*, which opens with *ædemque*'s genitive; so the verse begins at *ædemque* at the end of the line
    above, the KJV's *And burned the house of the LORD*; 1750's 13 stands beside its line *aedemque louae, et regiam,
    et*). **14** *Omnes autem* (5480, line start). **15** *Reliquias* (5483, after the asterisk). **16** *relictis*
    (5488). **17** *Co-lumnas* (5489). **18** *Ol-las* (5493). **19** *Pelues* (5496). **20** *columnas duas* (5500).
    **21** *Patebat* (5505).
  - 932 col. 0 (margin left, whole): **22** *capitulo* (5510, line start). **23** *Erant* (5514). **24** *Comprehendit*
    (5519, line start). **25** *ac* (5522; the 25 beside *pontificem, et tres atrienses, ac*; the KJV's 25 *He took
    also out of the city an eunuch* = *ac ex vrbe eunuchum*). **26** *Hos* (5529). **27** *qui* (5532).
  - 932 col. 1 (margin right, **cut by the page edge to the first digit**): **28** *Atque* (5536; *2* and part of the
    *8*). **29** *Anno* (5539; *2*, part of *9*). **30** *Anno* (5542; *3*, part of *0*). **31** *An-no* (5548; *3*).
    **32** *eumque* (5555; *3*). **33** *Mutatis* (5558) and **34** *et quotidiano* (5560): **1738 prints no numeral
    here**. Beside 5558 and 5560 the margin shows nothing at all, though the *3* of 31 and 32 stands whole at the same
    distance from the text (normalized contrast, 2×). Placed by sense at the KJV's starts, where 1750 prints its 33
    (beside *liis altiore. Mutatis*) and 34 (beside *vitam conuictorem habuit, et*).
  - **In step with the KJV throughout** (1738's 1–34 = KJV 52:1–34), the two missing numerals aside.

### Letters lost in the gutter or to the scan

- **931**: nothing lost; both margins whole (col. 0's numerals stand close to the gutter's shadow but whole).
- **932 col. 1**: the page's right edge cuts the margin numerals after their first digit (above). The text is whole.

### Misprints and odd forms kept as printed

- **5432 *Lebnensi*** (52:1): so printed (2.5×). 1750 *Labnensi*; KJV *Libnah*. Kept.
- **5551 *die vicesimoquarto*** (52:31): 1738 and 1750 both have the 24th day. The Hebrew and the Vulgate (*vigesima
  quinta*) have the 25th, **the Septuagint the 24th** (τετράδι καὶ εἰκάδι, `sources/parallel/lxx/Jer.tsv`). So it is
  Castellio's reading, not a misprint. Kept.
- **5533 *illic eos***: set tight (*illiceos*); written with the space.
- **5413 *tute***: the second *t*'s crossbar is worn on the left, so the word looks like *tu te* (8×). Its gap after
  *tu* is a letter space less the missing crossbar, not a word space. 1750 *tute*. Written *tute*.
- Lower case as printed: 5458 *in campo hierichuntio*, 5461 *in hemathensem regionem* (1750 the same).
- Commas with no space after them, kept: 5412 *recites,atque*, 5419 *Euphratem,ita*, 5466 *principes,trucidauit*,
  5469 *abduxit,et*.
- Hyphens printed as a round blot at mid-height, written as hyphens: 5430 *vnde-*, 5453 *ab-*, 5454 *Sede-*, 5501
  *basi-* (each at a line end, the word running on).
- Spaces before stops dropped (5410 *adloquitur :*, 5419 *dicens :*, 5429 *iniit :*, and many commas).
- **5531 *Reblatham*, 5461 *Reblatham*, 5464 *Reblathæ***: so printed (vote *Reblatlias*).
- **5526 *Sophrem imperatorem*** (52:25): Castellio takes *sopher* ("scribe") as a name; so printed (1750 the same).
- Stray marks not written: a speck above *comprehenderunt*'s *m* (5460, 4×; not an accent); a dot between
  *Nabuzardan* and *in* (5487); a speck before *capita* (5545); a dot between *vt* and *fecerat* (5433).
- The vote's other misreadings restored from the page (119 rows changed in all), e.g. 5442 ***in eamque*** (vote
  *meamque*), 5505–5506 ***duodeuigin-/ti cubitos*** (vote *duodeuiginti / cubitos*), 5510 *æreo* (vote *screo*),
  5525 *adseclis* (vote *adfe\*. lis*), 5481 *diruerunt* (vote *diruemnt*), 5451 *mu-* (vote *mu.*), 5549
  *tricesimoseptimo* (the *c* broken, 4×), and capitals *Iudæos* (5435), *Iudææ* (5466, 5550, 5554), *Iouæ* (5477,
  5491, 5503), *Ioacimus* (5433) where the vote had lower case.

### Paragraph indents and drop capitals

- **Indented**: row **5471** *Mensis autem quinti die decimo,* (52:12, 931 col. 1). No other indent on the four
  columns; every other left edge is flush.
- **Drop capital**: row **5428** ***NAtus*** (52:1), an N over three lines, the next two lines (*Sedecias*, *uit*) set
  in beside it.
- 51:64 ends the chapter on a short line (*miæ.*, 5423), then the rule.

### Footnotes

- **931**: **l)** `% l) et ideo regem bonum non daret, cuius pietate posset ab irrogando supplicio reuocari, quoniam
  eorum puniendorum occasionem quærebat, Vide Esa. 6.` The call is a raised italic ***l*** before ***abiiceret*** (*ex suo
  conspectu ˡabiiceret*, 5436, 52:3; 6×), taken out of the text. Vote rows 5456 (line 1, written with the whole note)
  and 5457 (line 2, **joined** into 5456 and removed); moved after col. 1's last row as `931 1 900`. *supplicio*'s
  last *o* is blotted round, not a stop (5×). After ***quærebat*** a small mark below the baseline, a comma by its
  place (5×; see uncertain). *Esa.* and *6.* end with round points.
- **932**: none in Jeremiah's part.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.* in Jeremiah's part (the *G. L.* above Lamentations' preface and the *H.* after it are
Lamentations', removed with its rows). **One asterisk**: 5483 *magistro equitum. \*Reliquias* (52:15), before
***Reliquias***, with no note: taken out. It stands where 1738's 52:15 lacks the KJV's *certain of the poor of the
people* (below); 2 Kings 25:11 (KJV) lacks it too.

### Rows lost, added, removed

- **Removed (29)**: 5425–5427 (the last three lines of ch. 52's summary); 5457 (note *l)*'s second line, joined into
  5456); 5535 (932's running head); **5563–5586** (Lamentations: its `\c 1`, the end of its summary, its preface and
  1:1–4a).
- **Added**: none.
- **Moved out of order** (for `merge.py`'s `MOVED`): **5456** (note *l)*, from 931 col. 0 line 102 to `931 1 900`,
  after 5506 and before the catchword row 5507).
- `\c 1` → **`\c 52`** (5424).

### Wording doubts (1738 against 1750)

1750 follows 1738 word for word here except in spelling and stops:

- **52:1** 1738 *Lebnensi* / 1750 *Labnensi*.
- Stops only: 51:61 *adloquitur:* / 1750 *adloquitur;*; 51:64 *malis, quæ* / *malis quae*; 52:4 *decias. Itaque* /
  1750 *decias, Itaque* (see uncertain); 52:6 *incolis, irruptum* / *incolis irruptum*; 52:23 *summa, efficiebatur* /
  *summa efficiebatur*.

### Omission check (against the BSB and KJV, verse by verse)

Every verse of 51:61–64 and 52:1–34 is there, each clause accounted for, including 51:64's *Thus far are the words
of Jeremiah* (*Hactenus verba Ieremiæ*). Castellio renders some clauses in his own phrase: 51:61 *and shalt see, and
shalt read all these words* as *videto, vt hæc omnia verba recites*; 52:31 *lifted up the head of Jehoiachin … and
brought him forth out of prison* as *curauit … extrahendum ex carcere Ioachinem*; 52:34 *until the day of his death,
all the days of his life* as *quamdiu vixit*.

**The page itself lacks** the KJV's 52:15 *certain of the poor of the people* (the WLC's opening וּמִדַּלּוֹת הָעָם). 1738's
15 begins *Reliquias hominum, qui in vrbe supererant* (the residue that remained in the city), with the asterisk
before it; 1750 the same. The parallel 2 Kings 25:11 (KJV) has no such clause either. Nothing was lost by my reading.

### Uncertain (for Claude to check on the page)

1. **52:33–34 (932 col. 1, rows 5558, 5560)**: 1738's margin prints no 33 or 34, though the *3* of 31 and 32 shows
   at the page's edge. Placed by sense at the KJV's starts (*Mutatis*, *et quotidiano*), where 1750 has them.
2. **51:62 at *tute*** (5413): the numeral stands beside the *tute* line; the KJV's 62 (*Then shalt thou say*) begins
   at *atque ita dicas:* at the end of the line above (5412). On this page the margin's numbers sometimes stand a line
   below the start (52:7, 52:13).
3. **52:9 at *comprehenderunt*** (5460): the 9 stands beside *litibus, comprehenderunt, et*; *et Reblatham* would
   also fit the line. I chose the KJV's start (*Then they took the king*).
4. **52:13 at *ædemque*** (5476) and **52:7 at *irruptum*** (5448): each on the line above its numeral (above).
5. **5438 *decias.*** (52:4): a round point on the baseline with a short tail, much shorter than *nono,*'s comma
   below it (6×). Taken as a full stop (*Itaque* follows with its capital); 1750's OCR has a comma.
6. **5517 *summa,*** (52:23): a faint, pale comma (5×); 1750 has none.
7. **Note *l)*, *quærebat,***: a small mark below the baseline, read as a comma (5×); a full stop would be the usual
   stop before *Vide*.
8. **5413 *tute*** (above): one word, its *t* worn.

### Summary

177 rows in the range (5410–5586): **148 kept** (119 changed from the vote, counting `\c 52` and the joined note),
**29 removed** (3 summary lines, 1 joined note line, 1 running head, 24 Lamentations rows), **0 added**: 148 rows
written. Chapters and verses: 1738's 51:61–64 and 52:1–34 (`\c 52` corrected from the vote's `\c 1`).

## Versify-01


*Claude, 2026-12-05.* 44 rows in `data/versification/Jer.draft.edits.tsv` (the file created with this block), all
`approved` under decision 30's standing rule. Every draft verse of chapters 1–13 was compared with the KJV's verse of
that number (BSB and Vulgate beside it where the sense was close), using the readers' notes `reader-01.md`–`reader-05.md`
("Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs (u/v, i/j), taken from
`data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`).

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` runs with no word changed and no anchor
missing. Chapters 1–13 then have the KJV's verse counts (19, 37, 25, 31, 31, 30, 34, 22, 26, 25, 23, 17, 27), and
every moved boundary was read in the copy beside the KJV. The problems the check still reports (chapters 15, 28, 41,
48, 49) belong to later blocks.

### Per chapter

- **1** (16 → 19): 1738's 1 (the heading *Verba Ieremiæ … mense quinto.*) is split at *cum quo verba fecit* (KJV 2,
  mid-sentence, at the relative clause, as the KJV's own 'To whom') and *Fuit autem tempore* (KJV 3). 1738's 2 is split at
  *Ego te, priusquam* (KJV 5; *IOVA mecum verba fecit in hunc modum.* is KJV 4). 1738's 13 *et vndique ad omnes … muros,*
  is KJV 15's end: split at *ab eisque tanti* (KJV 16) and merged. 1738's 14–16 = KJV 17–19.
- **2** (37): 14 split at *rugientibus in eum* (KJV 15, mid-sentence: the lions' participle clause) and 15 merged; 16
  split at *cuius rei tu* (KJV 17 'Hast thou not procured this unto thyself'); 19–20 merged (KJV 20, one sentence);
  24 split at *adsueta siluis onagra* and merged (*Adspice tuam in valle viam … vias,* is KJV 23b); 26 split at *qui
  lignum patrem* (KJV 27a, mid-sentence) and 27 merged. Margins 2:9–16 were in the gutter (reader 01: fragments and
  sense); the edits follow the KJV's sense either way.
- **3** (25): 9 split at *ne sic quidem* (KJV 10); 11–12 merged (KJV 12 'Go and proclaim … Return'); 13 split at
  *Tantum recognosce* and merged (*quippe qui … iniuriæ.* is KJV 12's end). Reader 01 saw no numeral beside *Tantum*
  and asked to look: whatever 1738 prints there, the edit gives the KJV's start (Wikisource starts its 13 there too).
- **4** (31): 11–12 merged (KJV 11); 13 split at *Ecce autem adscendit* (KJV 13); 16 split at *eam vndique* and 17
  merged (see doubt 2); 24 split at *video neminem adesse* (KJV 25); 28–29 merged (KJV 29). 1738's 25–29 rest on
  1750's numbering, the margin being cut (reader 02); the edits match the KJV in any case.
- **5** (31): 23 split at *nec ita suis* (KJV 24 'Neither say they in their heart', mid-sentence) and 24 merged.
  Not listed by the reader.
- **6** (30): 12 split at *transferenturque eorum* and merged (*Nam viri iuxta ac feminæ … capientur,* is KJV 11b).
- **7** (34): 27 split at *et sic adloqueris* (KJV 28 'But thou shalt say unto them') and 28 merged.
- **8** (22): no edit; every start matches the KJV (1738's 8:1–11 margins all lost, placed by sense at the KJV's
  starts, reader 03).
- **9** (26): 5 split at *suumque quisque proximum* and merged (*Nam omnis et frater circumuenit, et proximus
  calumniatorem agit:* is KJV 4b 'for every brother will utterly supplant'; not listed by the reader); 25 split at
  *in Aegyptios* and 26 merged (KJV 26 begins with 'Egypt'; 1738's 26 stands at *in Ammonitas*, reader 04).
- **10** (25): no edit.
- **11** (22 → 23): 21 split at *sic, inquam, dicit* (KJV 22 'Therefore thus saith the LORD of hosts'); 22 split at
  *nec ex eis supersint* (KJV 23, mid-sentence) and merged. 1738 has no 23 (reader 05).
- **12** (17): 2 split at *et a te plantati* (KJV 2 'Thou hast planted them', mid-sentence) and merged; 8 split at
  *Habeone tale patrimonium* (KJV 9 'Mine heritage is unto me as a speckled bird') and 9 merged.
- **13** (27): 8 split at *sic dicit Ioua* (KJV 9) and *efficiamque* (KJV 10), 9 merged; 11–12 merged (KJV 12); 13–27
  = KJV.

### Doubts

1. **13:10 at *efficiamque*** (reader 05 asked: *efficiamque* or *vt homines*). The margin's 9 stands beside the line
   *pam, efficiamque, vt homines isti*, so the page allows either. I put KJV 10 at *efficiamque*, the verb its *vt*
   clause depends on ('shall even be as this girdle' = *efficiamque, vt … similes sint*), so the clause keeps its
   verb; KJV 9 then ends *… fastum corrumpam,*.
2. **4:17 at *eam vndique*** (reader 02 put 1738's 17 at *tamquam*, and asked). *eam vndique* is the object of
   *circumdantes* ('against her round about'), so I moved the start to *eam*, which is also the first word of the line
   the numeral stands beside.
3. **Mid-sentence breaks**, each at the word that opens the KJV's clause: 1:2 *cum quo*, 2:15 *rugientibus*, 2:27
   *qui lignum*, 5:24 *nec ita*, 9:26 *in Aegyptios* (mid-list), 11:23 *nec ex eis*, 12:2 *et a te plantati*.
4. **Shifts the readers did not list**: 5:23–24 and 9:4–5. Both are clear in the sense, but no reader flagged them,
   so they deserve a look.
5. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 1:11–16, 2:2–4, 2:9–16, 3:10–13
   (first digits only), 3:18–24, 4:25–29, 5:2–18, 6:13–30, 7:1–9, 8:1–22, 10:2–5 and 15–18, 12:9–17, 13:1–4. The edits
   follow the KJV's sense in any case.

## Versify-02


*Claude, 2026-12-05.* 35 rows appended to `data/versification/Jer.draft.edits.tsv` after versifier 1's 44 (left
untouched), all `approved` under decision 30's standing rule. Every draft verse of chapters 14–26 was compared with the
KJV's verse of that number, using the readers' notes `reader-05.md`–`reader-10.md` ("Against the KJV"). Anchors carry
1738's printed spelling after `|` where it differs (u/v, i/j, æ), taken from `data/witnesses/read-1738/Jer1-52.tsv`
(`ocrdraft.verses_of`); the other anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` (79 edits, 79 boundaries moved) runs with no
word changed and no anchor missing. Chapters 14–26 then have the KJV's verse counts, numbered 1…n (22, 21, 21, 27, 23,
15, 18, 14, 30, 40, 10, 38, 24), and every moved boundary was read in the copy beside the KJV. The problems the check
still reports (chapters 28, 41, 48, 49) belong to later blocks.

### Per chapter

- **14** (22): no edit. 1738's margins all lost (888 col. 1 to the scan, 889 col. 0 in the gutter); the readers
  placed every start by sense at the KJV's (reader 05, 06).
- **15** (22 → 21): 16 merged (*Noli me tua lentitudine tollere …* is KJV 15b, the 16 clearly seen, reader 06); 22
  split at *teque ex malorum* (KJV 21 'And I will deliver thee out of the hand of the wicked', mid-sentence) and
  merged (*quippe cui ego conseruator et liberator adero, inquit Ioua,* is KJV 20's end 'for I am with thee to save
  thee … saith the LORD'). Not listed by the readers: 1738's 22 (= KJV 21 by count) begins half a verse early.
- **16** (21): 2 split at *vxorem ne ducito* and merged: *his verbis:* is KJV 1's 'saying' (*Item mecum Ioua locutus
  est his verbis:*). The numeral 2 stands beside the line *his verbis: vxorem*, so the read lines put 2 at the line's
  start; reader 06 placed it at *vxorem*. Not listed as a shift.
- **17** (27): 14 split at *Illi quidem sic* (KJV 15); 18 split at *atque eis ita dicito* (KJV 20 'And say unto them')
  and 19 merged; 21 split at *qui sane non obediuerunt* (KJV 23, mid-sentence, the relative clause) and 22 merged; 25
  split at *venientque ex* (KJV 26) and merged (*habitabiturque hæc vrbs in perpetuum,* is KJV 25's end); 26 merged
  (*qui victimas …* is KJV 26's end). 27 = KJV 27. As readers 06–07 found.
- **18** (23): no edit. 1738's 1–5 and 18–20 placed as 1750 and the sense (margins cut, reader 07).
- **19** (15): 2 split at *atque ita dicito* (KJV 3 'And say') and 3 merged; 5 split at *exstructis Baali* (KJV 5
  'They have built also the high places of Baal', mid-sentence, the ablative absolute) and merged (*eumque locum
  sanguine repleuerunt innocentum,* is KJV 4b); 10 split at *et eis ita dices* (KJV 11 'And shalt say unto them') and
  11 merged.
- **20** (18): no edit. Reader 07's numerals a line high or low at 20:3–5 and 20:10 placed at the KJV's starts.
- **21** (14): no edit; see doubt 1 (*dauidica familia.*).
- **22** (30): 1 split at *ita dicens* (KJV 2 'And say') and 2 merged; 16 split at *et inopum pauperumque* (KJV 16 'He
  judged the cause of the poor') and merged (*Pater tuus nonne habebat … ei bene erat,* is KJV 15b).
- **23** (40): 3 split at *colligamque mearum* (KJV 3 'And I will gather', mid-sentence) and merged (*ego in vos
  ingenii vestri prauitatem vindicabo, inquit Ioua,* is KJV 2b).
- **24** (10): no edit. 24:4 *Tum adloquens me Ioua, sic dicit:* is KJV 4 ('saying'), 24:5 *Ioua, Deus Israelitarum,
  inquit:* KJV 5 ('Thus saith the LORD, the God of Israel'): left.
- **25** (38): 4 split at *qui vos ita monerent* (KJV 5 'They said', mid-sentence, the relative clause) and 5 merged;
  26 split at *aquilonaresque reges* (KJV 26 'And all the kings of the north') and merged (*omnes Mediæ* is KJV 25's
  'all the kings of the Medes'). 25:3–4: see doubt 2.
- **26** (24): 5 split at *et meorum vatum* (KJV 5 'To hearken to the words of my servants the prophets') and merged
  (*obsequendo,* is KJV 4's 'to walk in my law'); 10 split at *principes Iudæi* (KJV 10 'When the princes of Judah
  heard') and merged (*Igitur quum congregaretur … in æde Iouæ,* is KJV 9's end 'And all the people were gathered');
  11 split at *dicebant sacerdotes* (KJV 11 'Then spake the priests') and merged (*Atque vbi hi ante portam Iouæ nouam
  constiterunt,* is KJV 10's end 'and sat down in the entry of the new gate').

### Doubts

1. **21:11–12, no edit.** 1738's 11 ends *audite, quid Ioua dicat, dauidica familia.*; the KJV puts 'O house of David'
   at the head of its 12 ('O house of David, thus saith the LORD'). In Castellio the vocative is addressed to *audite*
   and closed by a full stop, so a split would cut it from its verb and leave verse 12 opening *dauidica familia.*
   before a new sentence. 1738's boundary kept (reader 08 noted the difference; margins legible).
2. **25:3–4, no edit.** The KJV's 4 ends 'but ye have not hearkened, nor inclined your ear to hear'; Castellio sets
   that before the sending, at the end of 1738's 3 (*nec audiuistis, nec obediuistis, aut aures ad audiendum
   præbuistis,*), and 1738's 4 *quum mitteret ad vos Ioua …* begins where the KJV's 4 does ('And the LORD hath sent').
   The order cannot be followed by moving markers; kept.
3. **Subordinate clauses cut from their main clause** (each part keeps its own verb, as Isaiah's 63:8–9 and 66:3–4):
   26:9–10 (*Igitur quum congregaretur …,* | *principes Iudæi … adscenderunt*) and 26:10–11 (*Atque vbi hi … constiterunt,*
   | *dicebant sacerdotes*). Verses 9 and 10 now end on a dangling *quum*/*vbi* clause. The alternative is 1738's
   boundaries (KJV 9b in 26:10, KJV 10b in 26:11); 1738's 11 at *Atque vbi* rests on 1750 and sense (901 col. 0's
   gutter, reader 10), its 10 at *Igitur quum* on a fragment seen (reader 09).
4. **25:25–26 mid-phrase**: *omnes Mediæ | aquilonaresque reges* share *reges*, so KJV 25 ends on *omnes Mediæ*
   without its noun (as Isaiah 37:18–19's shared verb). The alternative is no edit (the Medes in 26).
5. **Speech openings moved with their introducer**: 16:2 (*his verbis:* to 1), 17:20 (*atque eis ita dicito:*), 19:3
   (*atque ita dicito:*), 19:11 (*et eis ita dices:*), 22:2 (*ita dicens:*, a participle on *eloquere*), 25:5 (*qui
   vos ita monerent:*): each follows the KJV's 'saying'/'And say' placement, as versifier 1's 7:28 and 11:22.
6. **Other mid-sentence breaks**, each at the word that opens the KJV's clause: 15:21 *teque ex malorum*, 17:23 *qui
   sane non*, 19:5 *exstructis Baali*, 22:16 *et inopum*, 23:3 *colligamque*, 26:5 *et meorum vatum*.
7. **Shifts the readers did not list**: 15:20–21 (*quippe cui … inquit Ioua,*), 16:1–2, 17:25–26's *habitabiturque*
   (reader 07 did note 25 = KJV 25b–26a), 22:1–2's *ita dicens* (reader 08 noted it in passing), 26:4–5's
   *obsequendo* (reader 09 noted it).
8. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 14:1–22, 16:4–21, 18:1–23 (in part),
   22:12–18 (a line high), 25:2–9, 25:37–38, 26:2–15. The edits follow the KJV's sense in any case.

## Versify-03


*Claude, 2026-12-05.* 33 rows appended to `data/versification/Jer.draft.edits.tsv` after versifiers 1–2's 79 (left
untouched), all `approved` under decision 30's standing rule. Every draft verse of chapters 27–39 was compared with the
KJV's verse of that number (the BSB and Vulgate beside it at 32:18–19 and 38:28–39:3), using the readers' notes
`reader-10.md`–`reader-15.md` ("Against the KJV"). Anchors carry 1738's printed spelling after `|` where it differs
(u/v, i/j, æ, a missing space), taken from `data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`); the other
anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` (112 edits, 112 boundaries moved) runs with no
word changed and no anchor missing. Chapters 27–39 then have the KJV's verse counts, numbered 1…n (22, 17, 32, 24, 40,
44, 26, 22, 19, 32, 21, 28, 18), and every moved boundary was read in the copy beside the KJV. The problems the check
still reports (chapters 41, 48, 49) belong to later blocks.

### Per chapter

- **27** (22): 15 split at *Item sacerdotes* (KJV 16 'Also I spake to the priests … saying') and 16 merged. 1738's 16
  stands at *Sic dicit Ioua: nolite*, the speech; 1750 puts its 16 at *Item sacerdo-*, the KJV's start (reader 10).
- **28** (18 → 17): 10 split at *et, cuncto spectante populo, dixit* (KJV 11 'And Hananiah spake in the presence of all
  the people, saying') and 11 merged; 12 split at *et eum Ioua post abruptum* (KJV 12 'Then the word of the LORD came
  unto Jeremiah … after that Hananiah … had broken the yoke') and merged, so *Tum Ieremias vates inde digressus est:*
  ends 11 as the KJV's 'And the prophet Jeremiah went his way'; 15–16 merged (KJV 15: *Igitur Ieremias … locutus est in
  hanc sententiam.* + *Audi sane Anania …*). 1738's 17–18 = KJV 16–17.
- **29** (32): 12 split at *meque vestigantes* (KJV 13 'And ye shall seek me'); 13–14 merged (KJV 14 'And I will be found
  of you … and I will gather you …'); 22 split at *vt ab eis præbeatur* (KJV 22 'And of them shall be taken up a curse',
  mid-sentence) and merged (*Ego eos Nabuchodonosori … ita occidat,* is KJV 21b); 23 split at *quoniam flagitium* (KJV
  23 'Because they have committed villany') and merged (the curse *adficiat te Ioua … igne torruit,* is KJV 22's end).
- **30** (24): no edit.
- **31** (40): no edit. 1738's 31:19–23 and 35–40 rest on sense, fragments and 1750 (readers 11, 12); every start
  matches the KJV's.
- **32** (44): 9 kept (doubt 1); 16–17 merged (KJV 16 '… I prayed unto the LORD, saying'); 18 split at *qui
  benignitate* (KJV 18 'Thou shewest lovingkindness'); 19 split at *ingens consilio* (KJV 19 'Great in counsel') and
  merged, so *Deus magne, potens, cuius armipotens Ioua nomen est,* ends 18, as the KJV's and the Vulgate's 'the
  Great, the Mighty God, the LORD of hosts, is his name' (see doubt 4). 1738's 12 at *eamque Barucho* is the KJV's
  start already (reader 12 asked).
- **33** (26): no edit.
- **34** (22): no edit; 34:5 and 34:16 kept (doubts 2 and 3).
- **35** (19): 12 split at *sic dicit armipotens Ioua* (KJV 13 'Thus saith the LORD of hosts, the God of Israel; Go and
  tell') and 13 merged; 12 is now *Tum Ioua Ieremiam adloquitur:* ('Then came the word of the LORD unto Jeremiah,
  saying').
- **36** (32): 12 kept (doubt 3); 15 split at *et hortantibus, vt sederet* (KJV 15 'And they said unto him, Sit down')
  and merged (*Baruchus Neriæ filius, volumen secum ferens, eos adit,* is KJV 14b 'So Baruch … took the roll … and came
  unto them'); 26 split at *et Ieremiam post combustum* (KJV 27 'Then the word of the LORD came to Jeremiah, after that
  the king had burned the roll') and 27 merged; 28 split at *atque ipsi Ioacimo Iudææ regi dicito* (KJV 29 'And thou
  shalt say to Jehoiakim') and 29 merged.
- **37** (21): 8 split at *reuersique Chaldæi* (KJV 8 'And the Chaldeans shall come again') and merged (*Exercitus
  Pharaonis … suam terram,* is KJV 7b); 16 split at *Quum Ieremias in barathrum* (KJV 16 'When Jeremiah was entered into
  the dungeon') and merged (*nam ex eis fecerant carcerem.* is KJV 15's end).
- **38** (28): 12 split at *illi, eum funibus extrahentes* (KJV 13 'So they drew up Jeremiah with cords') and 13 merged:
  1738's own boundary cut the subject *illi* and its participle from *subduxerunt*; now *quod quum fecisset Ieremias,*
  ('And Jeremiah did so') ends 12 and the main clause is whole in 13. 38:7–8: the KJV's 7 ends 'the king then sitting
  in the gate of Benjamin', which Castellio puts in 8 (*regem, qui sedebat in porta beniamitica*), inside the clause
  of *egreditur … adloquitur*: his order, no edit. 38:28/39:1: no edit (doubt 5).
- **39** (18): 1–2 kept in Castellio's order (doubt 6); 6 split at *et,eo spectante* (KJV 6 'Then the king of Babylon
  slew the sons of Zedekiah … before his eyes') and merged (*Is Babyloniæ rex Reblathæ de Sedeciæ supplicio egit,* is
  KJV 5's end 'where he gave judgment upon him'). 39:13–14: the KJV's 13 ends with the officers ('… and all the king
  of Babylon's princes;'), its 14 'Even they sent, and took Jeremiah out of the court of the prison'; Castellio's one
  clause *curauit … arcessendum ex atrio custodiæ Ieremiam,* can't be divided, and 1738's 14 *eumque Godoliæ …
  tradiderunt* (KJV 14b) is kept.

### Doubts

1. **32:9 kept at *Tum ego Iouæ mandatum esse intelligens*.** The KJV's 8 ends 'Then I knew that this was the word of
   the LORD', its 9 begins 'And I bought' (*emi*). Castellio makes the knowing a participle on *emi* (*Tum ego … intelligens,
   emi ex Hananeele …*): a split at *emi* would leave verse 8 ending on a subject and participle with no verb. 1738's
   boundary kept (reader 12: the numeral half a line low, as the column's others).
2. **34:5 kept at *ac quemadmodum*.** The KJV's 5 begins 'But thou shalt die in peace', Castellio's *sed placide
   moriturum*, the second half of *non te armis, sed placide moriturum* (one infinitive clause on *promittit*). A split
   would leave verse 4 ending *non te armis,* with no verb. 1738's boundary kept (numeral clear, reader 13).
3. **34:16 and 36:12 kept**, both a subject cut from its verb by the KJV's start:
   - 34:15–16: *Rursum vos hodie, quum … fecissetis, vocantes …, facta coram me pactione …, rursum meum profanastis
     nomen, | et suos quisque servos …*. The KJV's 16 'But ye turned and polluted my name' is *rursum meum profanastis
     nomen*, the main verb of *vos*; a split there would leave 15 as *Rursum vos hodie, quum …* with no main verb. 1738's
     16 at *et suos quisque* (numeral clear; 1750 the same, reader 13) kept. The alternative is a split at *rursum meum
     profanastis* + merge of 16 (verse 15 then ends on the *quum* clause and the ablative absolute, as versifier 2's 26:9–10).
   - 36:11–12: *Tum Michæas …, auditis ex libro omnibus Iouæ dictis, descendit in regiam in scribæ cœnaculum, | et ibi
     nactus omnes proceres …*. The KJV's 12 'Then he went down into the king's house' is *descendit*, the verb of
     *Michæas*; 1738's 12 at *et ibi nactus* (numeral clear, a wide space; 1750 the same, reader 13) kept. Alternative:
     split at *descendit in regiam* + merge of 12.
4. **32:18–19 split inside the vocatives** (*Deus magne, potens, cuius armipotens Ioua nomen est, | ingens consilio,
   natura magnus, qui …*): no verb is cut, but the string is one address to God. Reader 12 had 1738 back in step at 19;
   the edit follows the KJV and the Vulgate (*Dominus exercituum nomen tibi. | Magnus consilio*). The alternative is no
   edit (KJV 18's last clause in 19).
5. **38:28b / 39:1, no `chapter` or `opens` edit.** The KJV's 38:28b 'and he was there when Jerusalem was taken' has no
   words of its own in 1738's 38, which ends *… ad eum diem, quo capta Hierosolyma est.* Castellio's 39:1 opens *Qua
   quidem capta,* (the page prints *QVa*, the drop capital, not *Quæ*: read line 916/0/4), an ablative absolute whose main verb is in
   39:3 (*ingressi … proceres, manserunt in porta media*), with the two dates in a parenthesis between. He reads the Hebrew's
   *וְהָיָה כַּאֲשֶׁר נִלְכְּדָה יְרוּשָׁלִָם* (the WLC's 38:28b, after a *setumah*) as the opening of the next sentence ('When it was taken … the princes came in'), as the
   BSB does (its 38:28 ends 'until the day Jerusalem was captured', with no 28b). Moving *Qua quidem capta,* to the end
   of chapter 38 would cut it from its verb and leave 39:1 opening on *(irruptum est*. 1738's chapter break kept.
6. **39:1–2: the order is Castellio's.** 1738's 1 (*Qua quidem capta, (irruptum est autem in vrbem anno Sedeciæ vndecimo,
   quarti mensis die nono,*) holds the KJV's 2 (the breach); its 2 (*quum quidem … anno nono, mense decimo, Nabuchodonosor
   … obsedisset,)*) holds the KJV's 1 (the siege). The KJV's 1 comes second in Castellio's sentence, so no placing of the
   markers can give it the number 1: I kept 1738's 1 and 2 where they stand (margin legible, reader 15; 1750 the same).
   A reader looking up 39:1 finds the breach and the siege a verse later. If that is not wanted, `versify.py`'s `range`
   op (made for Castellio's Num 7:12–30, text whose order cannot follow the KJV's) could number the two as one `\v 1-2`
   (merge 2, `range Jer.39.1 2`). I did not use it, since the brief lists only split, merge, opens, chapter and absent.
7. **Speech openings moved with their introducer** (as versifiers 1–2's 7:28, 11:22, 17:20, 19:3, 22:2): 27:16 *Item
   sacerdotes … adlocutus sum ita.*, 28:11 *et, cuncto spectante populo, dixit:*, 36:29 *atque ipsi Ioacimo Iudææ regi
   dicito:*. 35:13 is the opposite case: *sic dicit armipotens Ioua …* moves to 13, leaving the narrative *Tum Ioua
   Ieremiam adloquitur:* as 12.
8. **Coordinate clauses split where they share a subject**, each with its own verb: 36:14–15 (*eos adit, | et hortantibus
   … legit*), 36:26–27 (*Sed eos abdidit Ioua, | et Ieremiam … sic adlocutus est*), 39:5–6 (*supplicio egit, | et,eo
   spectante … trucidauit*). Each matches the KJV clause by clause.
9. **Other mid-sentence breaks**, each at the word that opens the KJV's clause: 28:12 *et eum Ioua*, 29:13 *meque
   vestigantes*, 29:22 *vt ab eis* (the result clause of *ita occidat*), 29:23 *quoniam flagitium*, 32:18 *qui
   benignitate*, 37:8 *reuersique Chaldæi*, 38:13 *illi, eum funibus*.
10. **Shifts the readers did not list**: 28:11–12 (*Tum Ieremias … digressus est:*), 32:18–19 (*Deus magne …*), 39:5–6
    (*Is Babyloniæ rex … egit,*). The readers' 29:22–23 note is followed, with 29:23 at *quoniam flagitium* (KJV 22 ends
    with the curse).
11. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 27:21–22, 28:2–18, 30:9–19,
    31:19–32, 31:35–40, 32:27–39, 33:1–6, 36:17–26, 37:17–21, 38:2–5, 39:14–18. The edits follow the KJV's sense in any
    case.

## Versify-04


*Claude, 2026-12-05.* I appended 59 rows to `data/versification/Jer.draft.edits.tsv` after the 114 rows already there,
leaving those untouched (versifiers 1–3's rows, then Claude's `range` and `merge` at 39:1–2). All 59 are `approved`
under decision 30's standing rule. I compared every draft verse of chapters 40–52 with the KJV's verse of that number,
using the readers' notes `reader-15.md`–`reader-20.md` ("Against the KJV", "Uncertain"). Where the draft spells an
anchor differently from 1738 (u/v, i/j, æ), the anchor gives 1738's printed form after `|`, taken from
`data/witnesses/read-1738/Jer1-52.tsv` (`ocrdraft.verses_of`). The other anchors are spelt the same in both.

**Check:** `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` reports 173 edits and 171 boundaries moved,
then *checks passed (same words, KJV verse counts)*. No word changed, no anchor is missing, and every chapter of the
book now has the KJV's count. Chapters 40–52 now have 16, 18, 22, 13, 30, 5, 28, 7, 47, 39, 46, 64 and 34 verses. I
read every moved boundary in the copy beside the KJV.

### Per chapter

- **40** (16): 40:1 split at *atque ita adlocutus esset:* (KJV 2 'and said unto him'; see doubt 1). 40:2 split at
  *et, vt prædixerat, intulit* (KJV 3 'Now the LORD hath brought it, and done according as he hath said'). Then 2 and
  3 merged, so 2 is *atque ita adlocutus esset: Ioua Deus tuus … et prædixerat,* and 3 runs from *et, vt prædixerat*
  to *ista res accidit.* 40:13 split at *eumque certiorem fecerunt* (KJV 14 'And said unto him, Dost thou certainly
  know'). 40:14 split at *Iohannes Careæ filius eum … sic est adloutus:* (KJV 15 'Then Johanan … spake to Gedaliah …
  secretly'). Then 14 and 15 merged, so *Quibus non credente Godolia,* ('But Gedaliah … believed them not') ends 14.
- **41** (17 → 18): 4 split at *aduenerunt homines a Sichema* (KJV 5 'That there came certain from Shechem') and 5
  merged; 4 is now the time phrase alone (doubt 2). 13 is a **`range` 13-14** (doubt 3). 16 split at *venerunt in
  Geruthchamaam* (KJV 17 'And they departed, and dwelt in the habitation of Chimham') and merged, so the apposition
  *videlicet viros milites … spadones,* ends 16 as the KJV's 'even mighty men of war … eunuchs'. 17 split at
  *Chaldæorum metu* (KJV 18 'Because of the Chaldeans') and merged, so *ibique commorati sunt, vt Aegyptum peterent,*
  ends 17 ('to go to enter into Egypt'; doubt 4).
- **42** (22): 8 split at *et sic adfatur:* (KJV 9 'And said unto them, Thus saith') and 9 merged. 14 split at *audite
  vero Iouæ dicta, reliqui Iudæi,* (KJV 15 'And now therefore hear the word of the LORD, ye remnant of Judah') and 15
  merged (doubt 5). 21 split at *quum ego id vobis hodie renuntiauerim* (KJV 21 'And now I have this day declared
  it') and merged, so *ac, quidquid … vos enim facturos:* ends 20 as the KJV's 'so declare unto us, and we will do
  it'. Reader 16's 42:9 (*sic dicit*, the KJV's start being *et sic adfatur*) is resolved by the first edit.
- **43** (13): from 6 to 13 the boundaries move. 6 split at *et in Aegyptum iuerunt* (KJV 7 'So they came into the
  land of Egypt'). 7 split at *Ioua Taphnis Ieremiam sic adlocutus est:* (KJV 8) and 7 merged, so 7 is *et in Aegyptum
  iuerunt … Postquam ad Taphnim peruenerunt,* ('thus came they even to Tahpanhes'). 8 split at *eisque dicito:* (KJV
  10 'And say unto them'), and 9 and 10 merged into it (KJV 10 runs to 'spread his royal pavilion over them'). 11
  split at *incensasque* (KJV 12 'And I will kindle a fire') and 12 merged. 13 split at *fractis statuis* (KJV 13 'He
  shall break also the images') and merged, so *exibit inde incolumis,* ends 12 ('he shall go forth from thence in
  peace'; doubt 6).
- **44** (30): 8 split at *dum me vestris factis irritatis* (KJV 8 'In that ye provoke me') and merged, so *nec ex vobis
  quidquam reliquum fiat;* ends 7 ('to leave you none to remain'). 9 split at *indomiti ad hunc diem* (KJV 10 'They
  are not humbled even unto this day') and 10 merged. 18 split at *Equidem ex quo* (KJV 18 'But since we left off')
  and merged, so *quum per ceteras vrbes Iudææ … nihilque mali patiamur.* ends 17 as the KJV's 'in the cities of
  Judah … and saw no evil'. 21 split at *vt vestrorum morum prauitatem* (KJV 22 'So that the LORD could no longer
  bear'). 22 split at *quoniam suffiuistis* (KJV 23 'Because ye have burned incense'). Then 22 and 23 merged, so 23 is
  *quoniam suffiuistis … quam ob caussam vobis accidit istud mali, vt res indicat.* These settle reader 16's
  uncertain 44:8, 10, 18, 22 and 23.
- **45** (5): 4 split at *et tu tibi tam magna petes?* (KJV 5 'And seekest thou great things for thyself?') and 5
  merged.
- **46** (28): no edit. Every start matches the KJV's. 46:16–28 were placed by sense (the margin is cut off, reader
  17), and 23 is at *eius siluam* (KJV 'They shall cut down her forest').
- **47** (7): 3 split at *vt præ sonitu* (KJV 3 'At the noise of the stamping') and merged, so *Adeoque clamabunt homines,
  adeo eiulabunt incolæ,* ends 2 ('then the men shall cry … shall howl'). 5 merged (*Perdet enim Ioua Palæstinos …
  Cappadocum.* is KJV 4b). 6 split at *Heu Iouæ ensis* (KJV 6). 7 split at *Poterisne cessare* (KJV 7) and 7 merged,
  so 6 is *Heu Iouæ ensis … Condere vagina tua, et tacitus quiesce.* The margin is hidden in the gutter here (1738's
  47 is numbered by 1750's lines, reader 17), and the edits follow the KJV's sense either way.
- **48** (48 → 47): 1 keeps the heading *De Moabitis.* with *Sic dicit armipotens Ioua* (KJV 1 'Against Moab thus
  saith'). 3 split at *fracta Moabitis est* (KJV 4 'Moab is destroyed'). 5 merged (1738's 4 *Nempe per Luhithæ* and 5
  *Nempe per Horonaimæ* are together KJV 5). 33 merged (*In æstatem vindemiamque tuam irruit vastator,* is KJV 32b).
  1738's 34–48 are then the KJV's 33–47, and I checked each one against the KJV. Its 34–43 were placed one ahead by
  sense (924 col. 1's margin is cut, reader 17), and the result matches the KJV's starts.
- **49** (40 → 39): 1 keeps the heading *De Ammonitis.* with *Sic dicit soua* (KJV 1 'Concerning the Ammonites, thus
  saith'). 6 split at the unnumbered heading *De Idumæis.* and 7 merged, so 7 opens with the heading as KJV 7
  'Concerning Edom, thus saith' does. 22 split at *De Damasco.* and 23 merged in the same way (KJV 23 'Concerning
  Damascus. Hamath is confounded'). 29 merged into 1738's heading verse 28 *De Cedare hasorianisque regnis …* (KJV 28
  'Concerning Kedar … thus saith the LORD; Arise ye, go up to Kedar'). 1738's 30–40 are then the KJV's 29–39. Each
  heading now opens the verse of the oracle it names, as 1738 itself numbers 48:1 and 49:1.
- **50** (46): no edit. 50:1–17 and 45–46 were placed by 1750 and sense (the margins are cut or hidden, readers 18–19),
  and they match the KJV's starts.
- **51** (64): 61 split at *atque ita dicas:* (KJV 62 'Then shalt thou say') and 62 merged, so the speech goes with its
  introducer. 51:55 at *quoniam* (reader 19's doubt) is the KJV's 'Because', so no edit. 51:1–9 and 18–19 were placed by
  sense and are at the KJV's starts.
- **52** (34): no edit. 52:9 at *comprehenderunt* (reader 20's doubt) is the KJV's 'Then they took the king'. 52:7
  *irruptum*, 52:13 *ædemque*, 52:25 *ac ex vrbe eunuchum* and 52:33–34 (no numeral printed; placed at *Mutatis* and *et
  quotidiano*) all match the KJV's starts. **52:15**: the page and 1750 lack the KJV's 'certain of the poor of the
  people' (*Reliquias hominum, qui in vrbe supererant …* begins with 'the residue of the people'). This is a difference
  in the text, not in the numbering, so it gets no edit.

### Doubts

1. **40:1–2 at *atque ita adlocutus esset:*** (no reader listed it). The KJV's 2 'And the captain of the guard took
   Jeremiah, and said unto him' repeats the taking that its 1 already has ('when he had taken him being bound in
   chains'). Castellio's one *prehendisset* sits in 1. His 1 ends with the second verb of the *quum* clause, *atque ita
   adlocutus esset:*, and his 2 opens with the speech (*Ioua Deus tuus*, numeral seen, reader 15). I moved the
   introducer to 2, as the earlier blocks did with speech openings (7:28, 19:3, 27:16). Verse 1 then ends on
   *prehendisset,*. The alternative is to keep 1738's 2 at *Ioua Deus tuus* (the speech without its 'said unto him').
2. **41:4 is the time phrase alone** (*Secundo die post interfectum, nemine sciente, Godoliam,*), with no verb of its
   own. The KJV's 4 is the same ('And it came to pass the second day after he had slain Gedaliah, and no man knew
   it,'), and *aduenerunt* is the KJV's 5 'That there came'. The split cuts no clause from its verb (the phrase
   modifies *aduenerunt*). 1738's own 5 stood at *videlicet octoginta* (reader 15's uncertain 3), which separated
   *aduenerunt homines a Sichema …* from its apposition.
3. **41:13 numbered `13-14` (`range`)**. *Ac Iohannem et omnes eius comites militiæ duces conspicati, quicumque ab
   Ismaele a Maspha abducebantur, læti ad Iohannem reuerterunt.* is one clause. Its subject *quicumque … abducebantur*
   is the KJV's 14 ('all the people that Ishmael had carried away captive from Mizpah'), and *læti … reuerterunt*
   gives 'were glad' (KJV 13) and 'returned' (KJV 14) in one verb. No marker can divide it, so the verse is numbered
   13-14, as Claude did at 39:1-2 and earlier books did (Job 3:1, Josh 4:15). `absent` would not do: it renumbers
   nothing, and the KJV's 14 is mid-chapter.
4. **41:17–18 split mid-sentence**. *venerunt in Geruthchamaam, qui locus est apud Bethlehemam, ibique commorati sunt,
   vt Aegyptum peterent, | Chaldæorum metu, quod Godoliam … occidisset Ismael.* Verse 18 opens with the ablative of
   cause and its *quod* clause, so no verb is cut, but the sentence's verbs stay in 17. The alternative is 1738's
   division with the range moved: 17 at *videlicet viros*, 18 at *ibique*. That leaves 'dwelt … to go into Egypt' in
   the KJV's 18 and 'even mighty men of war …' in its 17. The subject *Iohannes omnesque …* (16) is separated from
   *venerunt* (17) in either case, as it was already in 1738 (15 | 16).
5. **42:14–15 and 43:7–8: subordinate clauses that end a verse** (each part keeps its own verb, as versifier 2's
   26:9–10). At 42:14, verse 14 ends on the protasis *Quod si … negatis … venturos, … esuriatis:* (begun in 13), and
   15 begins with the command *audite vero …*. This is exactly the KJV's division ('But if ye say …' | 'And now
   therefore hear'). At 43:7, verse 7 ends on *Postquam ad Taphnim peruenerunt,* and 8 begins at *Ioua Taphnis
   Ieremiam sic adlocutus est:*. The alternatives are 1738's boundaries (42:15 at *sic dicit armipotens*; 43:7 at
   *Postquam*, with KJV 7a in 6).
6. **43:13 opens with an ablative absolute** (*fractis statuis templi solis … templis igni crematis.*) on *exibit*,
   now the last words of 12. This is the same kind of break as versifier 2's 19:5 *exstructis Baali*. The KJV's 13 'He
   shall break also the images of Beth-shemesh … shall he burn with fire' is exactly that phrase. The alternative is
   no split, with 1738's 13 *exibit inde incolumis, fractis …* (KJV 12c–13).
7. **Mid-sentence breaks**, each at the word that opens the KJV's clause: 40:2 *atque ita adlocutus*, 40:3 *et, vt
   prædixerat* (the second member of *et … et*), 40:14 *eumque certiorem*, 41:5 *aduenerunt*, 41:17 *venerunt*, 41:18
   *Chaldæorum metu*, 42:9 *et sic adfatur*, 42:21 *quum ego*, 43:7 *et in Aegyptum*, 43:10 *eisque dicito*, 43:12
   *incensasque*, 44:8 *dum me*, 44:10 *indomiti*, 44:22 *vt vestrorum*, 44:23 *quoniam suffiuistis*, 47:3 *vt præ
   sonitu*. At 44:10 the predicates *indomiti … neque veriti, nec … obsequentes* belong to *illi … fecerunt* (9), as
   1738's own 10 at *neque veriti* already had them.
8. **Speech openings moved with their introducer**: 40:2 *atque ita adlocutus esset:*, 42:9 *et sic adfatur:*, 43:10
   *eisque dicito:*, 51:62 *atque ita dicas:*. Introducers that 1738 already sets with their speech are kept (40:15's
   *sic est adloutus:* by the new split at *Iohannes*).
9. **Shifts the readers did not list**: 40:1–2 (doubt 1) and 47:2–3 (reader 17 did note the KJV's 3 at *vt præ
   sonitu*).
10. **Headings** (VERSIFY.md): 48:1 *De Moabitis.* and 49:1 *De Ammonitis.* are already in verse 1. 49:7 *De Idumæis.*
    and 49:23 *De Damasco.* move from the end of the verse before. 49:28 *De Cedare …* takes 1738's 29. 46:1, 46:13 and
    47:1 are the KJV's verses as they stand.
11. **Margins lost**, so 1738's own numbers there rest on fragments, 1750 or sense: 40:8–10, 42:5–12, 44:9–18,
    46:16–28, 47:1–7, 48:1, 48:34–46, 49:1–7, 49:35–40, 50:1–17, 50:45–46, 51:1–9, 51:18–19, 51:55, 52:33–34. The edits
    follow the KJV's sense in any case.

## Maps


Phase 2's first step (decision 85; PLAN.md §4), 2026-12-05. Rows added to `data/versification/lxx.map.tsv` (42: the
book row and 41 shift rows) and `data/versification/vulgate.map.tsv` (2: the book row and one shift row). Sources:
`sources/parallel/lxx/Jer.tsv` (Brenton), `kjv`, `vulgate`, `bsb`; the OSHB map in `wlc.map.tsv` for 8:23.

### How it was checked

1. Verse counts per chapter (KJV, Vulgate, Brenton) and each Brenton chapter's verse numbers.
2. Each Brenton chapter's first and last verses, and its headings (ΤΗ ΑΙΓΥΠΤΩ, ΤΗ ΜΩΑΒ, ΤΟΙΣ ΥΙΟΙΣ ἈΜΜΩΝ …), read
   beside the KJV to find the KJV chapter it translates. Brenton's source numbers the verses of most moved chapters
   as the Hebrew does (its 26 runs 2-28, its 32 runs 15-38, its 46 runs 1-3, 14-18), so most rows move a whole
   chapter by a fixed offset; its 25:14-20 and 30 are numbered in the Septuagint's own way.
3. Every verse's length, Greek against the KJV, after the rows (ratio to the book's median, 0.85): 55 verses fall
   outside 0.6-1.6 of the median; each was read, and each is a shorter Greek text of the same verse (the
   Septuagint's shorter Jeremiah), none a misplaced verse. Every KJV verse under 75 characters (the "word of the
   LORD came" formulas, where a missing verse would shift the numbering) read beside its Greek: all in place
   except 16:1, now moved.
4. Three verses a chapter (first, middle, last of the verses aligned there) read Greek beside the KJV, for all 52
   chapters, and every moved or joined verse read in full.
5. `parallel.aligned("lxx", "Jer")`: 1,299 Brenton verses → 1,296 KJV ids; the only ids holding two Brenton verses are
   the three joins meant (10:5, 16:2, 25:13); no verse lands outside the KJV's verses; no `-` rows.
6. The Vulgate: counts equal the KJV's except 37 (20 against 21); every verse's length after the row (outside the band
   only 37:4, which holds KJV 37:4-5, and 7:8 and 29:24, both read and in place); three verses a chapter read.
7. Tests: `python -m unittest discover -s pipeline/tests -t .` — 233 run, OK (4 skipped).

### The Septuagint rows (in KJV order)

| Row | What it does |
|---|---|
| `Jer.8.23 → 9.1`, `Jer.9.1-25 → 9.2` | as the Hebrew (OSHB): Brenton's 8:23 (Τίς δώσει κεφαλῇ μου ὕδωρ) is KJV 9:1 |
| `Jer.10.9a → 10.5` | Brenton's 10:9a (Αἰρόμενα ἀρθήσονται … μὴ φοβηθῆτε αὐτά) is KJV 10:5b; joined after his 10:5. His 10:9 (silver from Tarshish) stays at 10:9 |
| `Jer.16.1 → 16.2` | Brenton's 16:1 (Καὶ σὺ μὴ λάβῃς γυναῖκα) is the first half of KJV 16:2; joined with his 16:2. KJV 16:1 (the word of the LORD came) is not in the Greek |
| `Jer.23.40a-b → 23.7` | the Septuagint has KJV 23:7-8 (the LORD liveth … out of the north) after 23:40 |
| `Jer.25.14 → 25.13` | Brenton's 25:14 (Ἃ ἐπροφήτευσεν Ἱερεμίας ἐπὶ τὰ ἔθνη, τὰ Αἰλάμ) is the end of KJV 25:13 (which Jeremiah hath prophesied against all the nations) with Elam's name; joined to 25:13 |
| `Jer.32.15-38 → 25.15` | the cup of wrath, KJV 25:15-38 (the source keeps the Hebrew verse numbers) |
| `Jer.33.1-24 → 26.1` … `Jer.51.31-35 → 45.1` | the Septuagint's 33-51 are KJV 26-45, one row a chapter (51 split into 44 and 45), each by the source's own verse numbers |
| `Jer.38.35 → 31.37`, `Jer.38.36-37 → 31.35`, with `38.1-34` and `38.38-40` | Brenton's 38:35-37 are KJV 31:37, 31:35, 31:36 (the heavens measured first, then the sun and the ordinances) |
| `Jer.26.2-28 → 46.2` | Egypt |
| `Jer.29.1-7 → 47.1` | the Philistines (ἘΠΙ ΤΟΥΣ ἈΛΛΟΦΥΛΟΥΣ) |
| `Jer.31.1-44 → 48.1` | Moab |
| `Jer.30.17-21 → 49.1` | Ammon |
| `Jer.30.1-16 → 49.7` | Edom (ΤΗ ἸΔΟΥΜΑΙΑ) |
| `Jer.30.29-33 → 49.23` | Damascus |
| `Jer.30.23-28 → 49.28` | Kedar and Hazor |
| `Jer.25.20 → 49.34`, `Jer.25.15-19 → 49.35` | Elam: Brenton's 25:15-19 are KJV 49:35-39; his 25:20 (Ἐν ἀρχῇ βασιλεύοντος Σεδεκίου … περὶ Αἰλάμ), the date the Septuagint puts last, is KJV 49:34 |
| `Jer.27.1-46 → 50.1`, `Jer.28.1-64 → 51.1` | Babylon |

Chapters 1-24 and 52 keep their numbers (apart from the rows above).

### The Vulgate row

`Jer.37.5-20 → 37.6`: the Vulgate's 37:4 runs on from Jeremiah's freedom (KJV 37:4) into Pharaoh's army (*Igitur
exercitus Pharaonis egressus est*, KJV 37:5), so its 37:5-20 are KJV 37:6-21. KJV 37:5 is left empty; the text
shows inside 37:4 (as the Vulgate rows for Acts 7:55 and Josh. 21:36 do).

### KJV verses empty beside the Greek (68)

Brenton has no verse for these; the Septuagint lacks them (or, at 2:1, 7:1, 11:7 and 16:1, keeps only a word or two,
shown in the next verse).

| Chapter | Verses |
|---|---|
| 2 | 1 (Brenton's 2:2 opens with Καὶ εἶπε) |
| 7 | 1 |
| 8 | 11-12 |
| 10 | 6-8, 10 |
| 11 | 7 (11:8 has only Καὶ οὐκ ἐποίησαν) |
| 16 | 1 |
| 17 | 1-4 |
| 25 | 14 |
| 27 | 1, 7, 13, 17, 21 |
| 29 | 16-20 |
| 30 | 10-11, 15, 22 |
| 33 | 14-26 |
| 39 | 4-13 |
| 46 | 1, 26 |
| 48 | 45-47 |
| 49 | 6 |
| 51 | 45-48 |
| 52 | 2-3, 15, 28-30 |

The Vulgate: one, 37:5 (inside 37:4).

### Doubts

- **25:14 → 25:13.** Brenton (and Rahlfs) treat τὰ Αἰλάμ as the heading of the Elam oracle; I joined the whole verse
  to KJV 25:13, whose last clause it translates, so that KJV 49:34 holds only the date verse (25:20), which renders
  all of 49:34. The other choice (25:14 with 25:20 at 49:34) would put the 25:13 clause beside Elam.
- **Half-verse boundaries left as is.** Where Brenton divides a verse pair at another point (5:16-17, 30:7-8 = his
  37:7-8, the start of 2:2), the verses stay where their numbers put them, as Isaiah's 63:19/64:1 was left.
- **Shorter Greek verses.** Many verses (e.g. 27:19-22, 29:14, 48:40-41) are much shorter in the Greek; they are the
  same verse, not misplaced, and need no row.
