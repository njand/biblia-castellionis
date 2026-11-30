# Job 1–42, phase 1: the readers' notes

The ten readers' notes as written (2026-11-27 to 2026-11-29), three leaves each, for `job1-42-transcription.md`. Row
numbers are those of `data/witnesses/read-1738/Job1-42.voted.tsv` (and of the `row` column of
`Job1-42.corrections.tsv`); verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and `merge.py` are in
`data/review/job1-42-readers/`; the aligners' brief and reports are `ALIGN.md` and `align-1.md` to `align-4.md` there.

## Settled by Claude after the merge (2026-11-29)

Each place looked at on the page image (`sources/archive/crops/1738-page-0LLL.jpg`), the line cut out at 3× and the
doubtful letter at 6–7× with ffmpeg.

- **Corrected** (`merge.py` `FIXES`, re-merged, both drafts rebuilt):
  - row 787 (14:2): the margin's 2 stands beside a line that opens mid-word (*mise-/riæ*); the verse begins by the
    sense at *qui ceu* (found by aligner 2);
  - row 186 (3:19): **no stop after *nis*** at 3× or 6×; reader 01 restored one from a faint trace, but nothing is
    printed there;
  - row 728 (13:3): ***argumentarî***: the final *i* carries a clear arch, unlike the round dots on the line's other
    *i*s (7×). It is written as the circumflex it looks like, as other accents on 1738's pages are; perhaps a damaged
    dot, for the later reading;
  - row 1521 (27:17): ***innocens:***, two clear dots (the reader had a full stop).
- **Looked at and kept as the readers read them**: 232 *quanstum* (4:14: *qua*, one short stem, then *ſt*; a
  misprint for *quantum*); 500 *Arcturum,* (a faint mark with a tail); 573 *ætas homi-* (the heavy dot stands at
  mid-height, not on the line: a stray); 645 *quis eum* (an ink blot over the *s*); 1095 *infectamini* (a true *f*,
  crossed both sides: a misprint for *insectamini*); 1133 *auolat* and 1153 *abliguriet* (the marks over the *a* look
  like the specks and show-through over the neighbouring words: not accents); 1561 *inuenitur* (no stop); 1647
  *deiiciebant*; 1692 *persequuntur,*; 1741 *meam.*; 1829 *ilios* (a single *l*, a misprint); 1864 *noui,*, 1881
  *lingua,*, 1971 *ficit,*; 2011 *audiret.*, 2031 *garriens.*, 2066 *docta.*, 2179 *videt.* (worn full stops with a
  small hook, at the ends of verses and chapters); 2094 *annis*; 2101 *cis*; 2273 *iuuenum* (a blot over the *u*);
  2394 *tecnm*; 2439 *hastæ* (the *a* of the æ faint). The other asks (footnote letters and words, catchwords, verse
  starts placed by sense) are left as the readers read them at 5–10×. Where a reader placed a verse start a line from
  its numeral, the aligners moved every verse to the KJV's starts in any case.
- **Paragraphs** (`data/decisions/Job.orig.tsv`): 1738 sets Job as running prose, with one indent in the book, **42:7
  *Postquam*** (leaf 646, seen: indented after the short line *pœnitet.*), now a paragraph. The hOCR's paragraphs at
  22:2 and 36:2 are the third lines beside the chapters' drop capitals (both seen), and 38:39 is where 1738's chapter
  39 began: all three taken out.
- **The title**: the page prints ***IOBVS.*** under the ornament on leaf 618 (seen).

---

# Reader 01: rows 2–249 (Job 1:1 *VIR fuit* – 4:19 *contusi, negle-*), leaves 618–620

Every row was read on the whole page images (`1738-page-0618/0619/0620.jpg`), each column cut into bands of about ten
lines at 1.3–1.5× with ffmpeg, and at 3–7× (raised contrast where faint) for doubtful letters, stops, accents, footnote
calls and letters, and the margin numerals (the gutter and outer edges cut as strips). The reading sheets were not
needed. 1750 (`sources/archive/1750/text.txt` lines 78210–78520) used only as a check on wording and on the margin
numbers the edges cut; Wikisource's Job only for the omission check.

## Leaves and what is on them

- **618** (p. 546, verso, running head *ESTERA. IOBVS. Cap. 10. 1.*, not in the vote): end of Esther and the note
  *Quod sequitur …* above the ornament (not mine); title *IOBVS*; *CAPVT I.* and its italic summary (*Sanctitas Iobi,
  filii, pecora. In istum satan. Abacta pecora Iobi, filii percussi turbine.*) at the head of col. 0's lower part.
  Col. 0 rows 4–29 (1:1 *VIR* – 1:6 *satan vna*), footnote *a)* at the column's foot (row 30); col. 1 (below the
  title, beside the summary) rows 31–60 (1:6 *cum eis adesset* – 1:14 *me vno elapso, qui*). Foot: catchword *id*, no
  signature (verso) → added `+ 618 1 900 % id`.
  **Labels checked**: the vote's `\c 1` (618/0/28) and summary row (618/0/27) are in col. 0, where *CAPVT I.* stands;
  col. 0 lines 32–57 are the 26 text lines under the summary (counted on the page), line 58 the footnote; col. 1
  lines 59–88 are its 30 text lines. All labels right.
- **619** (p. 547, recto, *Cap. 1. 2. 3. IOBVS.*): col. 0 rows 63–91 (1:14 *id tibi nuntiarem* – end of ch. 1), rule,
  *CAPVT II.* (`\c 2`, row 92) and summary (not in the vote), rows 93–106 (2:1 *QVodam* – 2:3 *integritatem,
  fru-*); col. 1 rows 109–145 (2:3 *straque mihi tu* – end of ch. 2), rule, *CAPVT III.* (`\c 3`, row 146) and
  summary (not in the vote), rows 147–153 (3:1 *DEinde* – 3:3 *nec ei splendor*). Foot: signature *Mm 2* and catchword
  *ad-* = the vote's row 154 (`M m st . ad`), written `% Mm 2 ad-`. Footnotes *b) c) d)* set across the page foot in
  two lines (the vote's rows 107–108): split by their calls' columns (below).
- **620** (p. 548, verso, *IOBVS. Cap. 3. 4.*): col. 0 rows 155–199 (3:3 *adfulgeat* – end of ch. 3; 47 lines, two
  of them lost by the vote, below); col. 1: *CAPVT IIII.* (`\c 4`, row 200) and summary, rows 202–246 (4:1 *TVm* – 4:19
  *contusi, negle-*). Foot: catchword *cti* (leaf 621 opens *cti perpetuo pereunt*) → added `+ 620 1 900 % cti`;
  footnotes *e)–l)* in three and a bit lines across the page foot (rows 247–249 and added rows).

**Chapter rows.** `\c 1` (row 2), `\c 2` (92), `\c 3` (146), `\c 4` (200) each stand where the page's *CAPVT* stands:
kept.

## Verse numbers

Margins: 618 col. 0 left (outer), clear; 618 col. 1 right (outer edge of the scan), **cut off**: only the first
stroke of 9, 11–14 shows; 619 col. 0 left (gutter), **mostly cut**: fragments of 15–20, nothing of 21–22 and of all
of ch. 2's col.-0 numbers; 619 col. 1 right, clear (4–13, 3:1–3); 620 col. 0 left (outer), clear; 620 col. 1 right
(gutter), 1–9 clear, the tens of 10–19 show only their *1*. Where cut, placed by the fragments, the sequence, the
sense and 1750, whose numbers stand at the same places wherever both are visible. The vote's numbers were often a
line or a verse off; every `#N` placed again.

- **Ch. 1** (22 verses, as KJV in count): **1** *VIR* (4), **2** *Huic* (8; *2* beside *erat.*), **3** *Pecus* (9),
  **4** *Conuenerant* (15), **5** *Quibus* (20), **6** *Accidit* (27), **7** *Tum Iouà* (31; numeral cut, 1750 the
  same line), **8** *Tum Ioua:* (34; cut), **9** *Hic satan* (39; fragment), **10** *quem tu* (41; cut; the line's only
  start, 1750 the same line), **11** *Sed age* (46), **12** *Tum Ioua satani: en* (48), **13** *Igitur* (52), **14**
  *quum ararent* (57, line start), **15** *Adhuc illo* (63; fragment), **16** *Adhuc loquebatur* (68; fragment),
  **17** *Quum adhuc* (73; *7* visible), **18** *filii filiæque* (75, after *sic ait:* and a wide space; *8* visible),
  **19** *et ecce* (77; *9* visible), **20** *Tum Iobus* (82; fragment), **21** *nudus* (85, line start; cut, 1750 the
  same line), **22** *Atque in* (88; cut, 1750 the same line). **Against the KJV**: 1738 14 = KJV 14b–15 (*quum
  ararent … irruerunt Sabæi*; KJV 14 begins at *venit ad Iobum nuntius*, in 1738's 13), and 1738 splits KJV 18 into
  17 (*Quum adhuc … sic ait:*) and 18 (*filii filiæque … epulabantur*); 15–16 = KJV 16–17. For `versify`.
- **Ch. 2** (13 verses): **1** *QVodam* (93), **2** *vndenam ades?* (98: numeral lost in the gutter; 1750 has its *2*
  beside the same line *sic interrogauit: vndenam ades?*, whose only start is *vndenam* after the colon and a wide
  space; KJV 2 begins at *Ioua satanem sic interrogauit*, the line above), **3** *Et Ioua* (101; lost, 1750 the same),
  **4** *At satan* (110), **5** *Verum* (112), **6** *Et Ioua satani* (115), **7** *Igitur* (117), **8** *vt, sumta*
  (120), **9** *Atque eius vxor* (122), **10** *At ille* (125), **11** *Ceterum* (130), **12** *Ac eum* (137), **13**
  *sede-/runt* (141).
- **Ch. 3** (1738 numbers 25 verses, KJV 26: 1738's 1 = KJV 1–2, so 1738 *n* = KJV *n*+1 throughout; Wikisource the
  same): **1** *DEinde* (147), **2** *pereat* (149), **3** *sit ille* (152, line start), **4** *Eum fœdent* (155), **5**
  *Ei nubes* (156), **6** *Noctem* (158), **7** *O sit* (161), **8** *eam ex-/secrentur* (162: the *8* stands beside
  *nec cadat in eam ouatus: \*eam ex-*, which opens mid-sentence; placed after the colon and wide space, at the
  asterisk), **9** *Ca-/ligent* (164), **10** *quæ mei* (167: the *10* beside *cernat auroræ lumina, quæ mei*; placed
  after the comma and wide space), **11** *Cur non* (170), **12** *quare* (172), **13** *Nunc* (173), **14** *qui sibi*
  (176: the *14* beside *bis regibus atque arbitris, qui*; the line's only start), **15** *aut tamquam* (178), **16**
  *Illic impii* (180), **17** *simulque* (182), **18** *Illic et infimi* (184), **19** *Cur lux* (186), **20** *qui
  mor-/tem* (187), **21** *qui lætitia* (190), **22** *hominibus* (192), **23** *Nam me-/um* (193), **24** *Etenim*
  (196), **25** *Infelix* (198).
- **Ch. 4** (to v. 19): **1** *TVm* (202), **2** *si* (203, after the colon and wide space), **3** *Tu quidem* (206),
  **4** *tu lapsos* (208), **5** *at nunc* (210), **6** *Nimirum* (212), **7** *Recordare* (215), **8** *Quan-/tum*
  (217), **9** *Dei flatu* (220; the *9* beside *metunt, Dei flatu, et iræ spiritu*, after the comma and wide space),
  **10** *Leonis* (221), **11** *perit* (224), **12** *Mihi quidem* (226), **13** *et de* (227), **14** *Accidit* (231),
  **15** *et præter* (234, line start), **16** *Stetit* (236), **17** *Scilicet* (239, line start), **18** *Ille ne*
  (241), **19** *nedum* (243). 1738's 19 runs on to *a mane ad vesperum contusi* (KJV 20a), as Wikisource.

## Letters lost in the gutter or to the paper

- **619 col. 0 (gutter)**, ch. 2 below the summary: first letters cut, restored: row 96 *iam* (only *am*; doubt
  *am* → *iam*), 97 *apud* (*a* half), 98 *sic* (*s*), 99 *Cui* (*C* half; doubt *ui* → *Cui*), 100 *stranda* (*s*),
  101 *terra* (*t*), 102 *aduertisti* (*a*), 103 *cui* (*c*), 104 *integrum* (*i*), 105 *a maleficiis* (*a*), 106 *huc*
  (*h*); footnote *b)*: its letter lost, restored from the call (*cælo b diuinus*).
- **620 col. 0, a vertical band of faint or lost letters** (a flaw in the paper or the inking, about a third of the
  way across the column), restored by sense and 1750: 155 *adfulgeat* (*f* and *t* lost), 156 *tetraque nox* (*e*,
  *o*), 157 *quæ* (*æ*), 158 *horrificet* (*c*), 159 *caligo* (*g*), 160 *anni* (*i*), 161 *veniat* (*t*), 163
  *detestantur* (*e*), 164 *conantes* (*c*), 180 *sæuire*, 183 *cunt*, 184 *fectorum* (*c*, *t* faint), 185 *summi*,
  187 *tristibus* (*i*), 190 *pecunias* (*n*), 191 *exsultarent* (*t*), +900 *principibus* (*i*). **Two stops in the
  same band, restored and to be checked**: row 186 *nis.* and row 198 *contigit.* — only a faint grey trace shows
  after each at 6× (where *veniat.*'s stop, in the same band, is visible); 1750 has *dominis. Cur* and *contigit.
  Infelix*.

## Misprints and odd forms kept as printed

- Row 31 *Tum Iouà satani*: a clear grave over the *a* (zoomed at 3×); kept, like 1738's other accents.
- Row 232 **quanstum** (4:14, *vt, quanstum est artuum*): the page prints *qua*, a short stem, then a tall long-s
  joined to the *t* (an *ſt* ligature for *t*), *um*; the OCR's *quaiftum* saw the same. Kept as a misprint for
  *quantum* (1750 *quantum*). Please look (620 col. 1, line 83).
- Row 217 *sint* (4:7 *quando probi deleti sint?*): the page has *ſint* clearly (zoomed); 1750 and Wikisource *sunt*
  (the doubt). Kept.
- Row 219 *serunt* (4:8): long s, not *f* (zoomed at 2.5×: nub on the left only); Wikisource *serunt*.
- Footnote *e)* ends *hoc est materni* with no stop and nothing after (620 foot); footnote *l)* ends *dicitur,* with a
  comma (the last line of the page foot). Both as printed.
- Row 44 *fortunes* (1:10, verb), 10–11 *millia*, 167 *auroræ*, 155 *fœdent* (œ ligature), 75 *ædi-/bus*, 65 *cælo*:
  as printed.
- Row 8 *filii et*: a speck over the *e* of *et*; not an accent.
- Commas set without a following space, kept: 54 *perent,vinumque*, 59 *Sabæi,qui* and *ceperunt,famu-*, 81
  *elapso,qui*, 93 *die,quum*, 94 *diui,et*, 143 *es,totidemque* and *noctes,nullo*, 216 *perierit,aut*, 233
  *meorum,attonitos*.
- Tight settings given their space: 23 *quot erant*, 183 *vocem præ-* (page *vocempræ-*), 25
  *maledixissent Deo*.
- Spaces before stops dropped: 36 *tani,)* (page *tani, )*), 141 *conspersi,* (page *conspersi ,*), 35 *(inquit*
  (page *( inquit*).
- Line-end hyphens printed as a raised dot (14 *orienta·*, 217 *Quan·*, 234 *trans·*): written as hyphens.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: row 4 *VIR* (V over four
lines), row 93 *QVodam* (Q over three lines), row 147 *DEinde* (D over three lines), row 202 *TVm* (T over three
lines).

**How 1738 sets the speeches**: as continuous prose in both columns, with no verse lines, no indents and no capital
at a speech's start: the speech follows a colon in lower case (*Tum Iouà satani: vnde venis?*, *exsecratus est:
pereat meus natalis dies*, *in hanc sententiam: si quid tibi*); Job's curse (ch. 3) and Eliphaz (ch. 4) run on like
the prologue. The poetry has to be laid out in phase 2 from the sense (and the BSB), not from 1738's lines.

## Footnotes

Each note's call (an italic letter in the text) taken out of the row. The notes are set across the page foot in
running lines; each is written as its own row after the text of the column its call is in.

- **a)** (618, col. 0 foot): `% a) in ea est Idumæa, vt adparet Lam. 4.` (row 30), on **Husa** (row 4, 1:1
  *in regione a Husa*).
- **b)** (619, col. 0): `% b) fulmen.` (row 107), on **diuinus ignis** (row 65, 1:16 *de cælo b diuinus ignis*).
- **c)** (619, col. 1): `% c) aliena vita suam redimere facile est.` (+619/1/900), on **pellem pro pelle** (row 110,
  2:4 *At satan, c pellem pro pelle*).
- **d)** (619, col. 1): `% d) nonne deliras, qui Deo gratias agas, quum is te mori sinat?` (+619/1/901; it ran over
  the foot's second line, the vote's row 108, removed), on **age sane Deo gratias** (row 124, 2:9 *tua: d age*).
- **e)** (620, col. 0): `% e) ventris, qui me gestauit, hoc est materni` (+620/0/902), on **mei ventris** (row 167,
  3:10 *quæ e mei ventris ostia*; the call faint).
- **f)** (620, col. 0): `% f) diruta loca, vt solent diuites.` (+620/0/903), on **ruinas** (row 177, 3:14 *sibi f
  ruinas exstruxerunt*; the call faint, in the flawed band).
- **g)** (620, col. 0): `% g) mortem.` (+620/0/904), on **sepulcrum** (row 191, 3:21 *si g sepulcrum*).
- **h)** (620, col. 1): `% h) adflictos.` (row 247), on **languentes** (row 207, 4:3 *arguisti,h languentesque
  manus*).
- **i)** (620, col. 1): `% i) non Dei, sed tui amore, et bonorum spe religiosus eras.` (row 248), on **tantum
  religionis** (row 212, 4:6 *Nimirum i tantum*).
- **k)** (620, col. 1): `% k) breui tempore.` (row 249), on **a mane ad vesperum** (row 245, 4:19 *qui k a mane*).
- **l)** (620, col. 1): `% l) indefensi: vt paullo post dicitur,` (+620/1/901), on **neglecti** (rows 246/621, 4:19
  *contusi, l negle-/cti*).

There is no *j)*: the letters run a–i, k, l across the three leaves.

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves. One asterisk with no footnote, taken out: row 162 *ouatus: \*eam ex-*
(3:8, before *eam*).

## Rows lost, added, removed

- **Removed (6)**: row 3 (618/0/27, `#1 cuiji tii`), the last line of ch. 1's summary (*cussi turbine.*); rows 61–62
  (619/0/2, 0/1), the running head *IOBVS.* and *Cap. 1. 2. 3.*; row 108 (619/0/53), the second line of the page
  foot (*gratias agas, quum is te mori sinat?*, the end of note *d)*, now in its own row); row 201 (620/1/30,
  `#1 firmUM.`), the last line of ch. 4's summary (*firmitas.*); row 222 (620/1/51), OCR noise between *Leonis* and
  *rugitus* (no line there).
- **Changed into `%` rows**: row 30 (footnote *a)*), row 107 (`fulmen. c) …` → `% b) fulmen.`), row 154 (`M m st .
  ad` → `% Mm 2 ad-`), rows 247–249 (the joined footnote lines → `% h)`, `% i)`, `% k)`).
- **Split**: rows 223 and 224 (620/1/52–53) had **joined each a col.-0 line to a col.-1 line** (`princip bus,
  quiaurumhabuerunt, rugitus, pardi vox, et iuuenum`; `qui si as argento refersere domus ; #8 leonnmdentes
  colliduntur, perit`): rows 223–224 keep col. 1's halves; col. 0's two lines, which stand between row 177 *sibi
  ruinas exstruxerunt, aut cum* and row 178 *aut tamquam*, added as `+ 620 0 900 principibus, qui aurum habuerunt,`
  and `+ 620 0 901 qui suas argento refersere domus;`.
- **Added (10)**: the two col.-0 lines above; catchwords `+ 618 1 900 % id`, `+ 620 1 900 % cti`; footnotes `+ 619 1
  900 % c)`, `+ 619 1 901 % d)`, `+ 620 0 902 % e)`, `+ 620 0 903 % f)`, `+ 620 0 904 % g)`, `+ 620 1 901 % l)`.
- Lines whose words the vote garbled, rebuilt from the page: nearly all of 618 col. 0 (4, 8–10, 15, 18–25, 30), 618
  col. 1 31–36, 41–42, 46, 54, 56, 59–60; 619 63, 65, 71, 75, 78, 80–81, 93–106, 109–110, 117, 130–131, 134, 141–143,
  147–154; **620 col. 0 throughout** (155–199: the vote ran *incubet* into the next line, lost *quæ*, *veniat*,
  *sit*, *infantes*, and garbled 162–170, 182–187); 620 col. 1 202, 207–209, 212, 214–216, 220, 223–224, 232–233,
  237–238, 245–246.

## Doubts (`Job1-42.doubts.tsv`, my 24 rows), each read on the page

618/0/45 *suæ*, 618/0/50 *totidem hostias*, 618/0/52 *fieri*, 618/1/64, 81, 84 *Iobum, Iobi, Iobum* (capital I,
zoomed), 618/1/78 *sic*, 619/0/66 *ædi-*, 619/0/69 *tractu*, 619/0/71 *mortui*, 619/0/90 *iam* (gutter), 619/0/93
*Cui* (gutter), 619/1/17 *sic*, 619/1/25 *audi-/uissent*, 619/1/49 *nec*, 620/0/6 *quæ*, 620/0/10 *veniat*, *sit*,
*illa*, 620/0/11 *nec*, 620/0/55 *infantes*, 620/1/85 *præter*: in each the page has the other witnesses' word.
**620/1/46: the page has *sint*** (the vote's word), not the others' *sunt*.

## Wording doubts (1738 against 1750 and Wikisource)

- 3:3 (row 152) *sit ille dies tenebricosus*: 1750 *sit ille tenebricosus* (lacks *dies*); Wikisource has *dies*.
- 4:7 (row 217) *deleti sint*: 1750 and Wikisource *sunt*.
- 4:14 (row 232) *quanstum* (misprint above): 1750 *quantum*.
- Otherwise 1738 and 1750 agree in wording (spelling, punctuation and OCR noise aside). Wikisource differs from the
  page at 3:16 *quiescent* (page *quiescunt*), 3:20 *indigent* (page *indagent*), 2:12 *lacerate* (page
  *lacerata*), 2:8 *sumpta* (page *sumta*). Nothing else looks misprinted against the sense.

## Omission check (against BSB/KJV)

Each verse 1:1–4:20a read against the BSB/KJV. Castellio condenses a little (1:5 "rose up early in the morning and
offered burnt offerings according to the number of them all" → *primo mane totidem hostias, quot erant ipsi,
immolabat*; 1:21 "blessed be the name of the LORD" → *Iouæ nomini grates agantur*), his rendering, not a loss. No
clause the page has is missing from my reading, and the page lacks nothing the Hebrew has.

## Uncertain readings for Claude to check on the page

1. Row 232 *quanstum* (620 col. 1, line 83): an *ſt* ligature after *quan*, read as a misprint kept.
2. Rows 186 *nis.* and 198 *contigit.* (620 col. 0): stops restored in the faint band; only traces visible.
3. 2:2 at *vndenam* (row 98): numeral lost in the gutter; placed after the colon on the line 1750 numbers; KJV
   begins at *Ioua satanem* (row 97).
4. 3:8 at *eam* (row 162), 3:10 at *quæ mei* (row 167), 3:14 at *qui* (row 176): numerals beside lines that open
   mid-sentence; placed at the line's only start.
5. Footnote calls *e)* (row 167) and *f)* (row 177) are faint; letters taken from the sequence and the notes.

## Summary

252 rows written (242 of the vote's 248 in my range, 10 added); 190 rows changed from the vote (including the `%`
rows 30, 107, 154, 247–249 and rows 223–224 split); 6 removed (3, 61, 62, 108, 201, 222); 10 added (two lost
col.-0 lines, two catchwords, six footnotes). Chapters: `\c 1`–`\c 4` kept where the page's *CAPVT* stands.

---

# Reader 02: rows 250–510 (Job 4:20 *cti perpetuo pereunt* – 9:14 *nedum, vt*), leaves 621–623

Every row was read on the whole page images (`1738-page-0621/0622/0623.jpg`), each column cut into eight bands at
1.5× with ffmpeg, and at 3–10× (raised contrast where faint) for doubtful letters, stops, the footnotes, the calls
and the gutter numerals. The reading sheets were not needed: the vote's leaf/column/line labels match the pages line
for line (621 col. 0 = 3 + heading + summary + 39 + 4 note lines; col. 1 = 21 + heading + summary + 21 + foot;
622 col. 0 = 42 + heading + summary (ch. 7) + notes; col. 1 = 46 + catchword; 623 col. 0 = 6 + heading + summary + 33
+ notes; col. 1 = 15 + heading + summary + 25 + foot). 1750 (`sources/archive/1750/text.txt` lines 78560–78990) used
only as a check on wording and on the margin numbers the gutter cut.

## Leaves and what is on them

- **621** (p. 549, recto, running head *Cap. 5. 6. IOBVS. 549*, not in the vote): col. 0 rows 250–252 (4:20 *cti
  perpetuo pereunt, scilicet ab-/eunte … morientibus.*), rule, *CAPVT V.* (`\c 5`, row 253) and its italic summary
  (*Eliphas Iobum dicit impium. Aegritudo mortalibus proficua. Iouæ opera arcana.*; not in the vote), rows 254–292
  (5:1 *VOciferare* – 5:18 *Nam idem et cruciat, et me-*); footnotes *m*, *n*, *o* at the page foot (all three calls
  in col. 0) = the vote's rows 293–296, rewritten one note per row (293–295; 296 removed, its words joined to *o*).
  Col. 1 rows 297–317 (5:18 *dicatur* – 5:27), rule, *CAPVT VI.* (`\c 6`, row 318) and summary (*Iobi excusatio de se
  ipso. Mortis cupidus Iobus, incusat amicorum fictam beneuolentiam.*; not in the vote), rows 319–338 (6:1 *TVm Iobus*
  – 6:10 *Id vero mihi etiam solatio foret,*). Foot: signature *M m 3* and catchword *gau.* (622 opens *gauderemque*)
  = row 339, written `% M m 3 gau-`.
- **622** (p. 550, verso, *IOBVS. Cap. 6. 7.*): col. 0 rows 340–381 (6:10 *gauderemque* – 6:28 *… non perci-/piat.*),
  rule, *CAPVT VII.* (`\c 7`, row 382, at col. 0's foot) and summary (*Hominis vita solum cruciatus. Eiusdem
  breuitas.*; not in the vote). Col. 1 rows 383–428 (7:1 *HAbet* – 7:18 *… tibi faciam homines obseruanti?*), foot
  catchword *cur* (623 opens *cur me*), no signature (verso). Footnotes *p*–*x* set across the page foot: *p*, *q*
  (calls in col. 0) → added `+ 622 0 900/901` after `\c 7`; *r*, *s*, *t*, *u*, *x* (calls in col. 1) → added
  `+ 622 1 900–904`; catchword → added `+ 622 1 905 % cur`.
- **623** (p. 551, recto, *Cap. 7. 8. 9. IOBVS. 551*): the running head is the vote's row 429 (`\*vp. (. a. y.`):
  removed. Col. 0 rows 430–435 (7:18 *cur me* – 7:19 *nusquam ero.*), rule, *CAPVT VIII.* (`\c 8`, row 436) and
  summary (*Baldadus amicus in Iobum. Non iniqua Iobi ærumna. Amici cohortatio pro Iobi correctione.*; not in the
  vote), rows 437–468 (8:1 *TVm Baldadus* – 8:15 *… si quis eam*); notes *y*, *z*, *a*, *b*, *c*, *d* (calls in col.
  0) → added `+ 623 0 900–905`. Col. 1 rows 469–483 (8:15 *prehendat* – 8:22), rule, *CAPVT IX.* (`\c 9`, row 484)
  and its two-line summary (*Quanta sit iouanæ iustitiæ magnitudo. Quanta mortalium iniustitia.*: the second line
  is the vote's row 485, removed), rows 486–509 (9:1 *ET Iobus respondens,* – 9:14 *conspirati superbi, nedum, vt*).
  Foot: signature *M m 4* and catchword *ego* = row 510, written `% M m 4 ego`; notes *e*, *f*, *g*, *h* (calls in
  col. 1) → added `+ 623 1 900–903`, placed before row 510.

**Chapter rows.** All five checked against the page's *CAPVT*: `\c 5` (row 253, 621/0/11, *CAPVT V.*), `\c 6` (318,
621/1/81, *CAPVT VI.*), `\c 7` (382, 622/0/99: *CAPVT VII.* stands at the foot of col. 0, below *piat.*, and ch. 7's
text opens col. 1), `\c 8` (436, 623/0/10, *CAPVT VIII.*), `\c 9` (484, 623/1/61, *CAPVT IX.*). All stand where
the vote put them; none added, moved or renumbered.

## Verse numbers

Margins: 621 col. 0 in the gutter (left), cut, most numerals showing only their right half; 621 col. 1 on the right,
clear; 622 col. 0 on the left, clear; 622 col. 1 on the right (gutter), clear; 623 col. 0 in the gutter, almost
wholly cut (only *9* of 19 and specks); 623 col. 1 on the right, clear. The vote's numbers were mostly wrong or
misplaced; every `#N` placed again. 1750 numbers the same verses at the same places throughout (where its OCR keeps
them). 1738's numbering differs from the KJV's in ch. 6 (see below, for `versify`).

- **Ch. 4** (end): **20** at *scilicet* (row 250): the numeral beside the first line of 621 is cut but for a mark like
  *ɔ*, the right half of the *0* of *20*; placed after the wide space before *scilicet* (1750 prints *20* beside the
  same line). The line opens with *cti*, the rest of 620's last word *negle-* (620's catchword *cti*).
- **Ch. 5** (27 verses = KJV): **1** *VOciferare* (254), **2** *Nam stultos* (256), **3** *Equidem* (258), **4**
  *cuius nati* (261, line start), **5** *cuius messem* (263; only a fragment of the numeral), **6** *Non enim* (266;
  the numeral beside *sitibundi.* reads like *5*, its left side lost in the gutter: a cut *6*, placed by sequence; 1750
  has no number here), **7** *Tam enim* (268), **8** *Verum ego* (271), **9** *qui magna* (273, line start), **10**
  *qui pluuiam* (275, after *cit,*), **11** *qui collocat* (276: the numeral beside *qui aquam per vicos immittit, qui*;
  the verse begins at the last *qui*, as KJV 5:11 and 1750), **12** *qui astutorum* (278, line end), **13** *qui
  sapientes* (280), **14** *ita vt* (283), **15** *qui idem* (285), **16** *estque* (287), **17** *Beatus* (289),
  **18** *Nam idem* (292), **19** *Is te* (298), **20** *In fame* (300), **21** *Linguæ* (302), **22** *Perniciem*
  (304), **23** *Quin tibi* (306), **24** *sentiesque* (309, line start), **25** *Senties* (311), **26** *Peruenies*
  (313), **27** *Ecce quod* (315). Numerals 9–18 on 621 col. 0 cut by the gutter (right halves visible), placed by the
  fragments, the sequence and the wide spaces.
- **Ch. 6** (1738 numbers 28 verses, KJV 30): **1** *TVm* (319), **2** *vtinam* (320), **3** *iam enim* (323, line
  start), **4** *Nam omnipotentis* (325), **5** *Numquid rudit* (328), **6** *Numquid comeduntur* (331, line start),
  **7** *Quæ ego* (333), **8** *Vtinam* (334), **9** *et me velit* (336), **10** *Id vero* (338, line start), **11**
  *Quod est meum robur* (342), **12** *Num mihi* (344), **13** *Numquid ipse* (346), **14** *Adflicti* (347), **15**
  *Mei fratres* (350), **16** *et sub niue* (352: the *16* beside *infuscatus, et sub niue latens,qui,*; *infuscatus*
  ends 15, the verse begins at *et*, as Wikisource), **17** *Qui suum* (355), **18** *quum viam* (357), **19** *Pudet*
  (359), **20** *Iam tales* (361), **21** *Quasi* (362), **22** *meque* (365), **23** *Edocete* (367), **24** *O quam*
  (368, line end), **25** *Vosne* (371), **26** *Immo* (373), **27** *Quocirca* (374: the *27* beside *et vestrum
  subruitis amicum. Quo-*), **28** *Iterate* (376: the *28* beside *vestro in conspectu mentiar. Ite-*; the verse begins
  at *Ite-*, after the stop). For `versify`: Castellio's 16 = KJV 16b–17, so from his 17 (*Qui suum rimantur*, KJV 18)
  he runs one behind the KJV, and his 28 (*Iterate … percipiat*) = KJV 29–30.
- **Ch. 7** (1738 numbers 19 verses, KJV 21): **1** *HAbet* (383), **2** *Vt anhelat* (386, line start), **3** *sic
  ego* (388), **4** *Si decumbo* (390; the vote had it at *cogito*), **5** *Corpus* (393), **6** *Aeuum* (396), **7**
  *Memento* (397), **8** *Non me iam* (400), **9** *Vt consumta* (403), **10** *non deinceps* (405), **11** *Igitur*
  (407), **12** *Num pelagus* (410), **13** *Quod si* (412), **14** *tu me* (415), **15** *Nolo* (419), **16** *Quid est
  homo* (421), **17** *Quamdiu* (425), **18** *Peccauerim* (427), **19** *Aut cur* (431; the gutter leaves only the
  *9*). For `versify`: Castellio's 14 = KJV 14–15 and his 16 = KJV 17–18, so his 15 = KJV 16, 17 = 19, 18 = 20, 19 = 21.
- **Ch. 8** (22 verses = KJV; 623 col. 0's numerals cut, placed by sequence, sense, wide spaces and 1750): **1** *TVm*
  (437), **2** *quousque* (438), **3** *Scilicet* (440), **4** *Si tui liberi* (442), **5** *Si tu Deo* (444), **6**
  *si quidem* (446), **7** *adeo vt* (449), **8** *Sciscitare* (451), **9** *(nam nos* (453), **10** *nimirum* (456),
  **11** *nequaquam* (458), **12** *Et adhuc* (461, line start), **13** *Talis* (463), **14** *cuius fiducia* (465),
  **15** *cui domui* (467), **16** *Nouella* (469), **17** *et implexas* (472, line start), **18** *Quod si* (473), **19**
  *hoc ipsum* (475), **20** *Deus quidem* (477), **21** *quin tibi* (479), **22** *quin inimici* (481).
- **Ch. 9** (to v. 14; = KJV): **1** *ET Iobus* (486), **2** *profecto* (487, line start), **3** *cum quo* (489), **4**
  *Est mente* (492), **5** *Qui montes* (494, line start), **6** *terram* (495), **7** *Eo iubente* (497), **8** *Solus*
  (498), **9** *Fecit* (500), **10** *Magna* (502), **11** *qui etiamsi* (503, line end), **12** *Si rapiat* (506, line
  start), **13** *Dei* (507), **14** *nedum* (509: the *14* beside *conspirati superbi, nedum, vt*; placed at *nedum*,
  where the sense and Wikisource put it; the vote had *vt*).

## Letters lost in the gutter

No text letters lost. Row 250's line opens *cti* (the catchword's syllable, not a loss). The numerals of 621 col. 0
and 623 col. 0 are cut by the gutter as above.

## Misprints and odd forms kept as printed

- **Footnote o** (621): *qum naturale est stricturis* — printed *qum* (q, u, m, no room for an *a*; zoomed at 10×
  with contrast), a misprint for *quam*. Please look (621 page foot, 4th note line, first word).
- Row 439 **vehementis** (8:2 *et vehementis spiritus oratione vtere*): printed so (zoomed 5×); 1750 and Wikisource
  *vehementius*. A misprint or a variant: see wording doubts.
- Row 360 **venirent** (6:19): printed so (dotless *i* worn, zoomed 5×); 1750 *venerint*, Wikisource *venerint*.
- Row 431 **sim** (7:18 *vt ipse mihi sim oneri?*): printed *sim* (zoomed); 1750 OCR *fum*, Wikisource *sum*.
- Row 330 *adposita* (1750 *appofita*), row 301 *adferet* (Wikisource *asseret*), row 447 *caussa*, row 371 *caussa*
  (long s + s), row 403 *consumta*, row 392 *nocte sera* (long s, no bar: zoomed), row 452 *æuum* (Wikisource *aevi*),
  row 501 *austri* (Wikisource *australis*), row 396–397 *cele-/rius* (Wikisource *celeratus*), row 498 *phœbus* lower
  case, row 473 *Quod* (not *Qvod* as the vote and 1750 OCR), row 499 *cælum* (æ faint).
- Row 265 *facultates*: both *t*s worn to their stems (looks *faculrates*; zoomed 6×); the vote's *facilitates* was
  wrong.
- Faint or broken letters read whole: 299 *vt* (the *t* faint), 300 *attingat* (*at* faint), 303 *time-*, 310
  *culum … cura-*, 311 *Senties*, 331 *insipida* (*i* faint), 337 *conficere* (*f* faint; the vote lost *manu*), 351
  *transiens*, 352 *infuscatus* (*in* faint), 359 *Pudet* (*P* faint), 502 *incomprehensi-* (*en* faint), 505
  *animaduertam* (*t* faint), footnote *a* *benefacias* (*f* faint), footnote *h* *argumentis* (the *n* and *t*
  battered), footnote *o* *improborum* (the second *o* smudged).
- Ends of lines: hyphens often print as a dot or a raised point (*ex.*, *excellen.*, *omni.*, *fa.*, *time.*,
  *aufer.*, *ea.*, *defici.*, catchword *gau.*): written as hyphens.
- Commas set without a following space, kept: 259 *stultum,cuius*, 352 *latens,qui,*, 361 *qui,visa*, 368
  *mihi,quid*, 378 *mea,an*, 379 *iniquitas,aut*, 384 *homo,suntque*, 505 *transeat,non*.
- Tight settings given their space: 313 *bis numerosiores* (page *bisnumerosiores*), 395 *vlceratam atque*, 497 *non
  oritur* (*nonoritur*), footnote *o* *re terrestri* (*reterrestri*).
- Spaces before stops dropped: e.g. 263 *sunt;*, 390 *decumbo;*, 456 *bra,)* (page *bra, )*), 453 *(nam* (page
  *( nam*).
- Stray marks, not text: footnote *s* a vertical rule after *vitam ,* (*vitam ,| alioqui*); a dot after *Arcturum*
  (row 500) read as a comma with a faint tail (1750 *Arcturum,*): please look (623 col. 1, line 78). The vote's
  `respondens*,` (row 486): no asterisk on the page.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: row 254 *VOciferare* (V over
three lines, 5:1), 319 *TVm* (6:1), 383 *HAbet* (7:1), 437 *TVm* (8:1), 486 *ET* (9:1).

**How 1738 sets Job here**: as running prose in two justified columns, the margin numerals beside the lines; no
verse lines, no indents for the speeches; each speech begins with the chapter (drop capital) or within a line after
*inquit*/*in hæc verba:* (6:1–2, 8:1–2, 9:1–2), the speech's first word in lower case (*vtinam*, *quousque*,
*profecto*). Poetry layout for phase 2 has to come from the sense (or the BSB), not from 1738.

## Footnotes

621 (page foot, all calls in col. 0):
- **m)** `scilicet Dei.` — call before **seueritas** (row 257–258, 5:2 *occiditque m se-/ueritas*).
- **n)** `vidi florentes stultos: qui paullo post exsecrandum in modum deleti sunt.` — call before **vidi** (row 259,
  5:3).
- **o)** `quod pœnas dant improbi, id non ab vlla re terrestri proficiscitur, sed a Deo, qui efficit, vt tam proprium
  sit improborum ærumnosos esse, qum naturale est stricturis in sublime ferri.` — call before **Non** (row 266, 5:6
  *Non enim ex humo*).

622 (set across the page foot):
- **p)** `iterum disputate, ne iniquum videatur, si vobis non fiat redarguendi mei potestas.` — before **Iterate**
  (row 376–377, 6:28).
- **q)** `non sentiam me nequiter verba facere.` — before **meum** (row 379, 6:28 *aut q me-/um palatum*).
- **r)** `singulæ transiguntur.` — after **laboriosæ**, before *numerantur* (row 389, 7:3).
- **s)** `saltem hanc vitam, alioqui breuissimam, adeo vexare noli.` — before **Memento** (row 397, 7:7); the note's
  letter and the call are long-s italics (*ʃ*), written *s*.
- **t)** `scilicet nunc.` — before **cernentium** (row 401, 7:8).
- **u)** `non æternam vitam abs te peto, tantum postulo, vt hoc tam inane æuum saltem integrum mihi relinquas.` —
  before **Nolo** (row 419, 7:15).
- **x)** `non possum tibi satisfacere, qui hominum peccata obseruas.` — before **quid** (row 427, 7:18 *Peccauerim, x
  quid*).

623 (across the page foot):
- **y)** `fontem.` — after **me**, before *tibi* (row 430, 7:18 *cur me y tibi contrarium*).
- **z)** `meo peccato mihi noceam.` — before **mihi** (row 431, 7:18 *ipse z mihi sim oneri*).
- **a)** `nisi mihi in hac vita benefacias, et condones, non erit post mortem locus.` — before **qui** (row 433, 7:19
  *aboles, a qui, quum iam humi*).
- **b)** `tuum qui iustus es.` — before **tuæ** (row 448, 8:6 *permotus b tuæ innocentiæ*).
- **c)** `nuper nati` — no stop printed after *nati* (zoomed 5×); the note's letter faint (*c* by the call). Call before
  **hesterni** (row 453, 8:9 *quidem c he-/sterni*).
- **d)** `vt iuncus non nisi in vligine crescit et aret, sic impius nec nisi rebus prosperis viget, et cito perit.` —
  before **nequaquam** (row 458, 8:11).
- **e)** `vt arbor etiam inter saxa emergit, et excisa renascitur, sic vir pius et aduersis viget rebus, et adflictis
  recreatur, fitque præstantior.` — before **Nouella** (row 469, 8:16).
- **f)** `iuuat.` — before **manu** (row 479, 8:20 *malos f manu*).
- **g)** `si fueris integer.` — before **tibi** (row 480, 8:21; the call stands at the start of the line).
- **h)** `obruetur argumentis homo, ad quorum millesimam partem non poterit respondere.` — before **non** (row 490, 9:3
  *contendere, h non re-*; the call an italic *h*, zoomed).

The letters run m–o on 621, p–x on 622 (no *w*), y–z then a–h on 623.

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves. Asterisks with no footnote, taken out: row 254 after **quis** (5:1 *si quis *
te exaudiat*), row 321 after **impatientia** (6:2 *tia * cum mea miseria*), row 371 after **caussa** (6:25 *arguendi
caussa * orationem*).

## Rows lost, added, removed

- **Removed (3)**: row 296 (621/0/109, the last line of footnote *o*, joined into row 295's note); row 429 (623/0/1,
  the running head *Cap. 7. 8. 9. IOBVS. 551*); row 485 (623/1/63, the second line of ch. 9's summary, *Quanta
  mortalium iniustitia.*).
- **Changed into `%` rows**: 293–295 (footnotes *m*, *n*, *o*, one per row; the vote had four printed lines), 339
  (`% M m 3 gau-`), 510 (`% M m 4 ego`).
- **Added (18)**: `+ 622 0 900–901` (*p*, *q*), `+ 622 1 900–904` (*r*, *s*, *t*, *u*, *x*), `+ 622 1 905 % cur`,
  `+ 623 0 900–905` (*y*, *z*, *a*, *b*, *c*, *d*), `+ 623 1 900–903` (*e*, *f*, *g*, *h*).
- No text line lost by the OCR, none joined. Lines whose words the vote garbled or misplaced, rebuilt from the page:
  250, 254, 257–259, 265, 299, 303, 306, 310–311, 331, 337, 340–341, 346, 350–352, 357–359, 361, 366, 371, 373–376,
  389, 391–392, 394–395, 397, 401, 409–412, 419, 426–427, 430–435, 437, 440, 442–444, 447–448, 450–453, 456–458,
  464–466, 469–483, 485–509 (ch. 9's lines: the vote ran line 80's *Magna et. (inc-* into line 81; the page's line 80
  is *tralia. Magna et incomprehensi-*, line 81 *bilia, mira facit, et innumera: qui*).

## Doubts (`Job1-42.doubts.tsv`, my 39 rows), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 621/0/8–9 | ab / eunte | abeunte / qua | *ab-/eunte, qua* |
| 621/0/25 | facilitates | facultates | *facultates* (t's worn) |
| 621/1/62 | v | vt | *vt* (t faint) |
| 621/1/63 | sam | fame | *fame* |
| 621/1/65 | Lingua ver | Linguae verbera | *Linguæ ver-/bera* |
| 621/1/66, 622/1/69 | nee | nec | *nec* |
| 621/1/69 | secJus | foedus | *fœdus* |
| 621/1/79, 622/1/51, 622/1/66 | sie | fic | *sic* |
| 621/1/92 | menta | meum | *meum* |
| 621/1/96 | adposita | appofita | *adposita* (kept as printed) |
| 622/0/7 | ebur | robur | *robur* |
| 622/0/11 | ei | et | *et* |
| 622/0/12 | ilibus | quibus | *quibus* |
| 622/0/23 | Indet | Pudet | *Pudet* |
| 622/0/24 | venirent | venerint | ***venirent*** (as printed; see doubts below) |
| 622/1/76 | mens | meus | *meus* |
| 622/1/82 | viuet | viuere | *viuere* |
| 622/1/84 | es | est | *est* |
| 622/1/90 | qui | quid | *quid* |
| 623/0/7 | bunii | humi | *humi* |
| 623/0/20 | luo | suo | *suo* |
| 623/0/28 | enini | enim | *enim* |
| 623/0/32 | iit | sit | *sit* |
| 623/0/35 | d | adloquentur | *adloquentur* (the *d* the vote kept is the call, taken out) |
| 623/0/43 | conlidentia | confidentia | *confidentia* |
| 623/1/47 | ei | eius | *eius* |
| 623/1/52 | ho | hoc | *hoc* |
| 623/1/53 | at | est | *voluptas est, at-* |
| 623/1/54 | que | atque | *que* (the line starts *que*, after *at-*) |
| 623/1/56 | qui | quin | *quin* |
| 623/1/57 | labia | labra | *labra* |
| 623/1/58 | tu | tui | *tui* |
| 623/1/75 | r | oritur | *non oritur* |
| 623/1/77 | Ita | alta | *alta* |

## Wording doubts (1738 against 1750, more than spelling)

- **8:2 *vehementis*** (row 439): 1738 *et vehementis spiritus oratione vtere?*; 1750 *et vehementius spiritus oratione
  vtere?* (Wikisource the same). 1738's reads as a misprint for *vehementius* (the adverb). Kept as printed.
- **6:19 *venirent*** (row 360): 1738 *qui venirent ad torrentem*; 1750 *qui venerint ad torrentem* (Wikisource the
  same). Kept as printed.
- **7:18 *sim*** (row 431): 1738 *vt ipse mihi sim oneri?*; 1750 *vt ipse mihi sum oneri?* (OCR *fum*; Wikisource
  *sum*). Kept as printed.
- Punctuation only: 9:14 1738 *nedum, vt*, 1750 *nedum vt*; 6:10 1738 *tantum abest, vt*, 1750 no comma; 5:3 1738
  *stultum,cuius*.

## Omission check (each verse against the BSB/KJV)

Every verse of 4:20–9:14 checked against the KJV/BSB: no clause of the page lost in my reading; the page itself
lacks nothing the Hebrew has, though Castellio joins verses (6:16–17, 6:29–30, 7:14–15, 7:17–18 of the KJV, numbered
as one each; see *Verse numbers*). Wikisource's Job (1738 transcript) agrees with my reading verse by verse but for
its spelling and the readings noted above.

## Uncertain readings, settled by zoom (please look)

1. Footnote *o* (621 foot) *qum*: read as printed, a misprint for *quam*.
2. Row 500 *Arcturum,*: a faint low mark after the word, read as a comma.
3. Row 266's margin numeral: reads *5*, taken for a gutter-cut *6* (by sequence).
4. Footnote *c*: *nuper nati* without a stop, the letter *c)* faint.

## Summary

276 rows written (258 of the vote's 261 rows in my range, 3 removed, 18 added); 213 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, the footnote calls and asterisks taken out, footnote and
catchword rows rewritten).

---

# Reader 03: rows 511–775 (Job 9:14 *ego cum eo disceptem* – 13:26 *vt aduersum me*), leaves 624–626

Every row read on the whole page images (`1738-page-0624/0625/0626.jpg`), each column cut into eight bands at 1.5×
with ffmpeg, and at 3–5× for doubtful letters, stops, the margin numerals, the calls and the footnotes. The reading
sheets were not needed: the vote's leaf/column/line labels match the pages line for line. 1750
(`sources/archive/1750/text.txt` lines 79000–79430) and Wikisource's Job used only as checks on wording and verse
places.

## Leaves and what is on them

- **624** (p. 552, verso, running head *552 IOBVS. Cap. 9. 10.*, not in the vote): col. 0 rows 511–555 (9:14 *ego
  cum eo disceptem* – 9:34 *neque me perterrendo per-*); footnotes *i*–*p* (all calls in col. 0) set across the page
  foot. Col. 1 rows 557–559 (9:34 *turbet* – 9:35 *apud me.*), rule, *CAPVT X.* (`\c 10`, row 560) and summary
  (*Iobum vitæ iam tædet, lamentatur nimiam esse Iouæ seueritatem. Ad pœnitentiam spatium orat. Mors qualis.*; not in
  the vote), rows 561–596 (10:1 *TAedet* – 10:16 *quem tu pardi more*); footnote *q* (call in col. 1); catchword
  *gli-* (row 597, written `% gli-`; no signature, verso). The vote's footnote rows: 556 (labelled 624/0/97, the
  last footnote line) rewritten as note *i*; 598–602 (624/1/92–96, the other footnote lines) removed, their words in
  the notes; *k*–*p* added `+ 624 0 900–905`, *q* added `+ 624 1 900` (before the catchword).
- **625** (p. 553, recto, *Cap. 10. 11. 12. IOBVS. 553*): col. 0 rows 603–619 (10:16 *gliscens venaris* – 10:22),
  rule, *CAPVT XI.* (`\c 11`, row 620) and its three-line summary (*Incusans Iobum Sophar. Deum esse
  incomprehensibilem, itemque clementem erga redeuntes ad sanitatem.*): its 2nd and 3rd lines are the vote's rows
  621–622, removed; rows 623–644 (11:1 *TVm Sophar* – 11:10 *si congregabit:*); notes *r*, *s*, *t*, *u* (calls in
  col. 0) added `+ 625 0 900–903`. Col. 1 rows 645–667 (11:10 *quis eum impediet?* – 11:19 *animi.*), rule, *CAPVT
  XII.* (`\c 12`, row 668) and summary (*Iobi patientia quanta. Iouæ quanta omnipotentia. Principum status
  inconstantes, quia sunt a Deo.*; not in the vote), rows 669–684 (12:1 *HIc Iobus* – 12:7 *ac tibi rem expo-*);
  notes *x*, *y*, *z* added `+ 625 1 900–902`; foot: signature *M m 5* and catchword *nant:* = row 685, written
  `% M m 5 nant:`.
- **626** (p. 554, verso, *554 IOBVS. Cap. 12. 13.*): col. 0 rows 686–721 (12:7 *nant:* – 12:25), rule, *CAPVT
  XIII.* (`\c 13`, row 722) and summary (*Iobus in amicos tres. Scelera sua non tegentium salus. Simulatorum iudicium
  miserrimum.*; not in the vote), rows 723–727 (13:1 *HAec equidem* – 13:3 *Sed ego cum omnipotente,*); notes *a*,
  *b*, *c* (calls in col. 0) added `+ 626 0 900–902`. Col. 1 rows 728–774 (13:3 *sed cum Deo* – 13:26 *vt aduersum
  me*); notes *d*–*g* added `+ 626 1 900–903`; catchword `% h tam` (row 775; no signature, verso).

**Chapter rows.** `\c 10` (560, 624/1/51), `\c 11` (620, 625/0/21), `\c 12` (668, 625/1/70), `\c 13` (722,
626/0/40): all four stand where the page's *CAPVT* stands; none added, moved or renumbered. **Chapter 14 does not
begin on these leaves**: ch. 13 runs on past 626 (catchword *tam*, 13:26 *tam amara*), so the `\c 14` (row 784's
mislabelled `\c 10`) falls to reader 04.

## Verse numbers

Margins: 624 col. 0 on the left, clear; 624 col. 1 on the right (gutter), clear; 625 col. 0 on the left (gutter),
clear; 625 col. 1 on the right, clear (12:1–3 numerals set a little low, between lines); 626 both clear. Every `#N`
placed again from the margin; the vote's numbers were wrong from row 512 on (it ran 5–19 in ch. 9, and mis-set ch.
11–13). 1750 and Wikisource put every verse start where I put it.

- **Ch. 9** (15–35; 35 verses = KJV, but divided otherwise at 24/25): **15** *Qui siue* (512), **16** *sin iudici*
  (514), **17** *Quod si* (517), **18** *non sineret* (520, line start), **19** *Si viribus* (521), **20** *Si
  innocens* (523), **21** *Integer* (526), **22** *In summa* (528), **23** *Si verberando* (529), **24** *Terra*
  (532), **25** *Quod si non ita est* (534: the *25* beside *nas ipse protegit. Quod si non*; the wide space before
  *Quod*; Wikisource 9:25 begins the same; for `versify`, Castellio's 25 begins at KJV 24c *if not, where…*),
  **26** *præterit* (537), **27** *Si statuo* (539), **28** *reformido* (541), **29** *Ero ego* (543), **30**
  *Etiamsi* (545), **31** *tamen* (547), **32** *Nec enim* (549), **33** *non intercedit* (552: **the margin prints
  *25***, zoomed 2.5×; a misprint for 33, placed by sequence; 1750 prints 33), **34** *Auferat* (554), **35**
  *loquar* (557).
- **Ch. 10** (22 = KJV): **1** *TAedet* (561), **2** *noli* (564, after the wide space), **3** *Hoccine* (567),
  **4** *Tune* (570), **5** *Estne* (572), **6** *vt in meum* (574), **7** *Quum scias* (576), **8** *Tuæ me* (578),
  **9** *Recordare* (580), **10** *Tu me* (583), **11** *cute* (585, line start), **12** *Vita* (586), **13** *Atque*
  (588), **14** *An, si* (590), **15** *Si sum* (593), **16** *quem tu* (596), **17** *instaurans* (604), **18** *Cur
  me* (607), **19** *essem* (609), **20** *Quum sit* (611), **21** *Prius quam* (614), **22** *nempe* (617).
- **Ch. 11** (1738 numbers 19, KJV 20): **1** *TVm* (623), **2** *nihilne* (625), **3** *Tibi* (627), **4** *et tuam*
  (629), **5** *O vtinam* (632), **6** *Nam merito* (634; KJV 6 begins at *ac tibi patefaciat*), **7** *Tunc* (636),
  **8** *Quæ quum* (639), **9** *Quum sit* (642), **10** *si euertet* (643), **11** *Nouit* (645), **12** *Quum homo*
  (648), **13** *Quod si tu* (650), **14** *si vitiositatem* (651), **15** *ita quidem* (654), **16** *ita tu* (656),
  **17** *Ac surget* (659), **18** *et spe* (661: the *18* beside *bis, et spe tutus ages, et, quum*; the wide space
  after *bis,*; the vote had *quum*; 1750 and Wikisource the same as mine), **19** *et cubabis* (662). No 20 in the
  margin (zoomed): for `versify`, Castellio's 19 = KJV 19–20.
- **Ch. 12** (25 = KJV): **1** *HIc* (669), **2** *Et mihi cor* (671), **3** *Nam talia* (673), **4** *Is ero*
  (674), **5** *Fax* (677), **6** *Fortunata* (679), **7** *Sed interroga* (682), **8** *aut colloquere* (686: the *8*
  beside *nant: aut colloquere*; *nant:* ends 7), **9** *Quis nescit* (688), **10** *Cuius* (690), **11** *Nimirum*
  (692), **12** *In veteribus* (694), **13** *Penes illum* (696), **14** *Si quid* (698: the *14* beside *est consilium
  atque prudentia. Si*), **15** *Si cohibet* (701), **16** *Penes eum* (703), **17** *Consultos* (705), **18** *Regum*
  (706, at *Re-*), **19** *Abigit* (709), **20** *Eripit* (710), **21** *Adspergit* (712), **22** *Abstrusa* (714),
  **23** *Gentes* (716), **24** *Mentem* (717), **25** *et,palpantes* (720: the *25* beside *solitudines, et,palpantes*;
  KJV 24 ends *wilderness*).
- **Ch. 13** (to v. 26): **1** *HAec* (723), **2** *vt intelligitis* (725), **3** *Sed ego* (727), **4** *Nam vos*
  (729), **5** *atque vtinam* (731), **6** *Audite vero* (733), **7** *Vosne de Deo* (735), **8** *Vosne eius* (736),
  **9** *An bene* (738), **10** *Castigabit* (741), **11** *Nimirum* (743), **12** *eritque* (745), **13** *Præstate*
  (747), **14** *Cur* (749), **15** *Me licet* (751), **16** *ipse quoque* (754), **17** *Audite mea* (757), **18**
  *Dummodo* (758), **19** *Sed, si* (760), **20** *Tantum duo* (762), **21** *Manum* (764), **22** *deinde* (766),
  **23** *Quot sunt* (768), **24** *Cur* (770), **25** *An in mobile* (772), **26** *vt aduersum* (774). So far = KJV.

## Letters lost in the gutter

None. Row 511's first letter (*e* of *ego*) is faint at the column edge but readable (623's catchword *ego*).

## Misprints and odd forms kept as printed

- Margin numeral **25 for 33** at 9:33 (row 552): see verse numbers.
- Row 529 **æque** (vote *atque*; 1750 OCR *acque*, = *æque*).
- Row 603 **venaris** (vote *veneris*), 609 **visus** (vote *vistis*), 629 **confutabit** (vote *censurabit*), 647
  **videt** (vote *ridet*; the *v* blotted), 708 **balteo** (vote *baltheo*), 732 **sapientiæ** (vote *sapientia*),
  731 **medici** (vote *media*), 757 *Audite **mea** dicta* (the vote lost *mea*).
- Row 645 **quis eum**: the *s* is an ink blot between *qui* and *eum* (zoomed 5×), read as *s* (1750 and Wikisource
  *quis*); the vote had *qui»euin*.
- Row 664 **erunt**: *u* and *n* run together (four stems, looks *erumt*); read *erunt*.
- Row 772–773 **foli-/um** (the *f* crossed through, unlike the long *s* of *perseque-* below it; 1750 OCR *foli-*;
  Wikisource *solium*), and **in mobile** printed as two words (Wikisource the same).
- Row 695 *longi æui* (two words, as printed and as Wikisource); 683 *quæso,belluas,aut* (1750 *beluas*).
- Row 669 **næ** (vote *nae*); drop capitals with the rest in capitals: *TAedet*, *TVm*, *HIc*, *HAec*.
- Spelling as printed: 566, 759 *caussam*; 712 *contemtu*; 710 *adsiduis*; 766 *adpella* (1750
  *appella*); 612 *breuis;*; 613 *paullisper*; 581 *quæso*; 611 *sepulcrum*.
- Commas without a following space, kept: 541 *tristitia,colligere*, 548 *adeo,vt*, 674 *ero,qui*, 683
  *quæso,belluas,aut*, 719 *facitque,vt*, 720 *et,palpantes*.
- Tight settings given their space: 535 *ita est*, 643 *mari latior*.
- Ends of lines: hyphens printed as a dot or raised point (*tace.*, *ta.*, *amit.*, *Præsta.*): written as hyphens.
- Stops checked by zoom: 609 *oculo;* and 654 *nequitia;* (semicolons; 1750 has colons at 609), 636 *remittere,*
  (comma), 641 *profundior:*, 739 *examinauerit?* (the vote had *;*), 612 *breuis;* (stained, a semicolon).
- Stray marks, not text: 625 col. 0 has hook-like marks under many letters (*contrą*, *mę*, *Tibį*): a printing
  defect, not commas (627 *Tibi tace-* has no stop). Row 573 *ætas homi-*: a heavy dot set tight between *ætas* and
  *homi-* (zoomed 5×), read as a stray (the sense wants none; 1750 *aetas homi-*): **please look** (624 col. 1, line
  67). Row 728 *argumentari*: the final *i* carries an arch like a circumflex (*argumentarî*?), read as a damaged dot:
  **please look** (626 col. 1, line 49). Note *p* *adeo*: a dot over the *o* (speck or an accent *adeò*?), written
  *adeo*: **please look**.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: 561 *TAedet* (10:1), 623
*TVm* (11:1), 669 *HIc* (12:1), 723 *HAec* (13:1).

**How 1738 sets Job here**: as on reader 02's leaves, running prose in two justified columns, margin numerals beside
the lines; no verse lines, no indents for the speeches. Speeches open with the chapter (drop capital, the speaker
named in the first line: *TVm Sophar Naamathita orationem excepit in hanc sententiam: nihilne…*; *HIc Iobus, næ vos
viri estis, inquit*), the speech's first word lower case after the colon (*nihilne*, *noli*). Poetry for phase 2 must
come from the sense or the BSB.

## Footnotes

624 (across the page foot; calls *i*–*p* in col. 0, *q* in col. 1):
- **i)** `sin nocens essem, vt supplicandum esset.` — call before **sin** (row 514, 9:15).
- **k)** `sibi respondere, ne eius iniustitiam coarguerem.` — after **sineret**, before *respirare* (row 520, 9:18).
- **l)** `meam caussam deteriorem reddam, et illius eloquentia victus meipsum damnare cogar, quamuis innocentem.` —
  before **meum** (row 524, 9:20).
- **m)** `quid agit? cur impios non punit?` — before **vbinam** (row 535, 9:25).
- **n)** `mihi abs te imminentes.` — after **reformido**, before *me-os* (row 541, 9:28).
- **o)** `si quidem cum Ioua disputem, damnabor, licet innocens.` — before **nocens** (row 543, *Ero ego o no-cens*,
  9:29). *Ioua* so printed (the *I* battered).
- **p)** `me adeo fœdum disputando reddes, vt vel meis vestimentis fœteam.` — before **in** (row 547, *tamen p in
  foueam*, 9:31); *disputan-/do* across the line (the *d* faint).
- **q)** `dum me ita vexat.` — before **sic** (row 558, *nam q sic quidem non sum apud me*, 9:35).

625 (across the foot; *r*–*u* calls in col. 0, *x*–*z* in col. 1):
- **r)** `Dei testes vocat suos amicos, a quibus tamquam testibus arguebatur.` — after **instaurans**, before *tuos*
  (row 604, 10:17).
- **s)** `modo cum hoc, modo cum illo decertandum:` — before **per** (row 606, *mihi s per vices*, 10:17); letter and
  call a long-s italic, written *s*.
- **t)** `quæ pro splendore caliginem habet.` — before **cuius** (row 618, 10:22; the vote's `*`).
- **u)** `grauius meruisti supplicium.` — before **merito** (row 634, 11:6).
- **x)** `natura sit excors.` — before **nascatur** (row 649, 11:12).
- **y)** `soli sapitis.` — before **vobiscum** (row 670, 12:1 *et y vobiscum morietur sapientia*).
- **z)** `vt facem non curat, qui non ambulat, quod ea ambulanti, non quiescenti vsui est; ita vos, qui valetis,
  facile meum malum contemnitis. Sed si hic essetis, aliter sentiretis.` — before **Fax** (row 677, 12:5; the vote's
  `*`).

626 (across the foot; *a*–*c* calls in col. 0, *d*–*g* in col. 1):
- **a)** `vestrum est, qui senes estis, de meo sermone iudicare, sicut palati est de cibi sapore. Vide idem cap. 34.
  3.` — before **Nimirum** (row 692, 12:11). The stops in *cap. 34. 3.* are faint, as printed.
- **b)** `Deum.` — before **illum** (row 696, 12:13 *Penes b illum*).
- **c)** `imperium.` — before **magisterium** (row 707, 12:18).
- **d)** `ipsum iniuste defenderitis, vt facitis.` — before **furtim** (row 742, 13:10).
- **e)** `cito peribitis, et funditus.` — before **eritque** (row 745, 13:12).
- **f)** `quum admittet non simulatores, sed mei similes bonos.` — before **quum** (row 755, 13:16).
- **g)** `Deum adloquitur.` — before **Tantum** (row 762, 13:20; the call at the line start).
- The catchword `% h tam` carries the call **h** of 627's first word *tam* (13:26), whose note is on 627 (reader 04).

The letters run i–q on 624 (no *j*), r–z on 625 (no *w*), a–g on 626.

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* on these leaves. No asterisk without a note: the vote's `*` at rows 520, 618, 677 are the calls
*k*, *t*, *z*.

## Rows lost, added, removed

- **Removed (7)**: 598–602 (624/1/92–96: footnote lines, their words now in the notes *i*–*q*); 621–622 (625/0/23–24:
  the 2nd and 3rd lines of ch. 11's summary).
- **Changed into `%` rows**: 556 (note *i*), 597 (`% gli-`), 685 (`% M m 5 nant:`), 775 (`% h tam`).
- **Added (21)**: `+ 624 0 900–905` (*k*–*p*), `+ 624 1 900` (*q*), `+ 625 0 900–903` (*r*–*u*), `+ 625 1 900–902`
  (*x*–*z*), `+ 626 0 900–902` (*a*–*c*), `+ 626 1 900–903` (*d*–*g*).
- No text line lost by the OCR, none joined.

## Doubts (`Job1-42.doubts.tsv`, my 23 rows), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 624/0/4 | fine | fiue | *siue* |
| 624/0/5 | famen / rependerem | tamen / responderem | *tamen re-/sponderem* |
| 624/0/46 | silam | suam | *suam* |
| 624/1/55 | vita | vitae | *vitæ* |
| 624/1/58 | sie | sic | *sic* |
| 624/1/69 | inquires | inquiras | *inquiras* |
| 624/1/71, 625/0/30 | nee | nec | *nec* |
| 624/1/78 | rira | ritu | *ritu* |
| 624/1/84 | C / hi | si / tu | *si … tu* |
| 625/0/4 | veneris | venaris | *venaris* |
| 625/0/10 | vistis | visus | *visus* |
| 625/0/26 | sene | hanc | *hanc* |
| 625/1/49 | ridet | videt | *videt* |
| 625/1/80 | alii | aliis | *aliis* |
| 626/0/33 | edunt | educit | *educit* |
| 626/0/37 | deuia | deuias | *deuias* |
| 626/1/50 | sais | falsi | *falsi* |
| 626/1/52 | media | medici | *medici* |
| 626/1/74 | co | eo | *eo* |
| 626/1/87 | adpella | appella | ***adpella*** (as printed) |

## Wording doubts (1738 against 1750, more than spelling)

- **10:1 *permittam*** (row 562): 1738 *permittam mihi querimoniam*; 1750 OCR *permittat* (Wikisource *permittam*).
  Kept as printed; probably a 1750 misprint or OCR slip.
- **11:10 *quis*** (row 645): read *quis* through a blot (see above); 1750 *quis*.
- **13:25 *folium*** (row 772): 1738 *foli-um* (as 1750); Wikisource *solium* (its slip). Kept as printed.
- Punctuation only: 9:26 1738 *fruitur: præterit*, 1750 *fruitur. Praeterit*; 10:19 1738 *oculo;*, 1750 *oculo:*;
  9:28 1738 *tristitia,colligere*, 1750 no comma.

## Omission check (each verse against the BSB/KJV)

Every verse of 9:14–13:26 checked against the KJV: no clause of the page lost in my reading, and the page lacks
nothing the Hebrew has. Castellio divides otherwise at 9:24/25 (his 25 begins at *Quod si non ita est*) and 11:6 (his
6 begins at *Nam*), and joins KJV 11:19–20 as his 19 (see *Verse numbers*). Wikisource agrees verse by verse with my
reading but for spelling and *solium*.

## Uncertain readings, settled by zoom (please look)

1. Row 573 (624/1/67): a heavy dot between *ætas* and *homi-*, read as a stray mark, not a stop.
2. Row 728 (626/1/49): *argumentari* with an arch over the final *i*, read as a damaged dot.
3. Note *p* (624 foot): *adeo* with a dot over the *o*, read as a speck.
4. Row 645 (625/1/47): *quis eum*, the *s* a blot.
5. Row 552's margin numeral *25* (= 33).

## Summary

279 rows written (258 of the vote's 265 rows in my range, 7 removed, 21 added); 228 of the kept rows changed from the
vote (verse numbers placed again, the OCR's letters, the footnote calls taken out, footnote and catchword rows
rewritten).

---

# Reader 04: rows 776–1042 (Job 13:26 *tam acerba* – 18:19 *non / nepo-*), leaves 627–629

## Leaf 627 (rows 776–865): Job 13:26 – 15:13 *talem depro-*

Leaf 627 read on the whole page image (`1738-page-0627.jpg`), each column cut into six bands at 1.4× with ffmpeg,
the column foot and footnotes at 1.0–1.6×. The vote's leaf/column/line labels match the page line for line. 1750
(`sources/archive/1750/text.txt` lines 79470–79560) and Wikisource's Job used only as checks on wording and verse
places. Leaves 628–629 follow below.

### Leaf and what is on it

- **627** (p. 555, recto, running head *Cap. 14. 15. IOBVS. 555*, not in the vote). Col. 0: rows 776–783 (13:26
  *tam acerba* – 13:28 *tinea corrodit.*), rule, *CAPVT XIIII.* (`\c 14`, row 784) and its three-line summary
  (*Quanta vitæ nostræ miseria. Vaticinatio de rediuiuis. Piorum spes ardens, mortis æternæ damna.*; not in the
  vote), rows 785–817 (14:1 *HOmo* – 14:15 *quum quidem*); footnotes *h*, *i*, *k*, *l* (calls in col. 0). Col. 1:
  rows 820–836 (14:15 *tu operis* – 14:22), rule, *CAPVT XV.* (`\c 15`, row 837) and summary (*Eliphas in Iobum,
  sapientiam et probitatem sibi tribuentem. Impiorum excidium.*; not in the vote), rows 838–862 (15:1 *AD hæc* –
  15:13 *talem depro-*); footnotes *m*, *n* (calls in col. 1); catchword *mas* (row 863, `% mas`; 628 begins
  *mas orationem?*). No signature seen at the foot. The notes are set across the page foot in four lines.

**Chapter rows.** Row 784 (627/0/12) was `\c 10`: the page prints *CAPVT XIIII.* there, so it is now **`\c 14`**
(not moved: it stands where the *CAPVT* stands). `\c 15` (837, 627/1/66) stands where *CAPVT XV.* stands. No row
added.

### Verse numbers

Margins: col. 0 on the left, col. 1 on the right; all numerals clear (col. 0's *11*, *12*, *13*, *14*, *15* with a
battered first digit, read by sequence). The vote's numbers were wrong throughout (it ran 22–23 for ch. 13, and
shifted ch. 14 from v. 7 on). 1750 sets its numerals at the same lines.

- **Ch. 13** (end): **27** *ac, pedibus* (777: the *27* beside *tis meæ vitia in crimen voces, ac,*; the wide space
  before *ac*; Wikisource 13:27 begins *Ac pedibus*), **28** *quum alioqui* (781). Ch. 13 = 28 verses = KJV.
- **Ch. 14** (22 = KJV): **1** *HOmo* (785), **2** *qui ceu* (787, after the wide space), **3** *et tamen* (789),
  **4** *Qui purum* (791), **5** *Si* (792, line end), **6** *Omitte* (796), **7** *Arbori* (798), **8** *Si in
  terra* (801), **9** *humoris* (802: the *9* beside *humi mortuus est caudex: humo-*; KJV 8 ends *die in the
  ground*), **10** *At homo* (804), **11** *Effluit* (806), **12** *Itidem* (807), **13** *Vtinam* (810), **14** *Si
  futurum* (814), **15** *quum quidem* (817: the *15* beside *mei mutatio veniat, quum quidem*; KJV 14 ends *till my
  change come*), **16** *At nunc* (822), **17** *sed, meo delicto* (824: the *17* beside *peccatum, sed, meo delicto
  in*; the wide space before *sed*; Wikisource 14:17 begins *Sed*), **18** *Quumque* (826), **19** *quum lapides*
  (828), **20** *eum perpetuo* (831: the *20* beside *eum perpetuo ita domans, vt exo-*; placed at the line start, as
  KJV 20 *Thou prevailest for ever against him* and Wikisource 14:20 *Eum perpetuo*; there is also a wide space
  before *vt exo-*, so **please look**: if Castellio's 20 begins at *vt*, move it), **21** *nec augendine* (833),
  **22** *Tantum* (835).
- **Ch. 15** (to v. 13): **1** *AD* (838), **2** *estne* (839), **3** *argumentando* (841, at *ar-*), **4** *Tu
  quidem* (844), **5** *Nam tuo* (846), **6** *Ipsum* (848), **7** *Hominum* (850), **8** *An diuini* (852), **9**
  *Quid* (853), **10** *Et canus* (856), **11** *An tibi* (858, line start), **12** *Adeone* (859), **13** *vt
  spiritum* (861). So far = KJV.

### Letters lost in the gutter

None.

### Misprints and odd forms kept as printed

- Row 779 **obserues**: the *u* and *e* battered (looks *obser:es*); read *obserues* (1750, Wikisource the same).
- Row 798 *sua die*; 825 **fasce** (Wikisource *fasciculo*, its own reading; 1750 *fasce*); 829 **adluentibus**
  (1750 the same; Wikisource *adfluentibus*); 853 **adlicuisti** (1750 *allicuisti*); 825 *adfingens*; 803 *adflatu*.
- Row 841 **euro** lower case (1750 *Euro*).
- Row 802 *caudex:*; 849 *mnabit, non ego:* (*da-/mnabit*, divided so).
- Note *h* **criminere?** (the deponent's *-re* form), as printed.
- Commas without a following space, kept: 816 *exspectabo,dum*, 829 *qua,adluentibus*.
- Drop capitals: 785 *HOmo* (the rest lower case after the capital *O*), 838 *AD hæc*.
- Spaces before commas and colons (*ctis ,*, *carpitur ,*) dropped per the brief.
- Row 858 *parui*: the first *p* damaged (looks *ɒarui*); read *parui*.

### Paragraph indents and drop capitals

No indented line on the leaf (both columns' left edges checked). Drop capitals: 785 *HOmo* (14:1), 838 *AD* (15:1).

**How 1738 sets Job here**: running prose in two justified columns, as on readers 02–03's leaves; no verse lines, no
indents. 15:1 opens with the speaker in the first line (*AD hæc Eliphas Themanita sic subiecit: estne…*), the
speech's first word lower case after the colon. 14:1 is Job's speech continued (no speaker named).

### Footnotes

627 (across the page foot; calls *h*, *i*, *k*, *l* in col. 0, *m*, *n* in col. 1):
- **h)** `omnia mea commissa criminere? quasi ea ex librario recites.` — call before **tam** (row 776, 13:26; 626's
  catchword *h tam*).
- **i)** `hunc tanti esse putas, vt cum eo litigare digneris.` — before **in** (row 789, 14:3 *et tamen i in hunc*).
- **k)** `iustum æui cursum perficiat, donec suo tempore lætus obeat.` — before **defungatur** (row 796, 14:6).
- **l)** `vt aqua, sic homines pereunt.` — before **Effluit** (row 806, 14:11).
- **m)** `non meo merito.` — before **non** (row 823, 14:16 *m non obseruans*; the vote's `;;;`).
- **n)** `nostra, qui te diuinitus solamur.` — before **diuina** (row 858, 15:11; the vote's `»`).

The vote's footnote rows 818–819 (627/0/95, 98) rewritten as *h* and *i*; *k*, *l* added `+ 627 0 900–901`; rows
864–865 (627/1/96–97) rewritten as *m* and *n*, placed before the catchword row 863. No *j*.

### G./L./H. marks and asterisks

No *G.*, *L.* or *H.*. **One asterisk** with no footnote: row 827, *montes, \* et rupes* (14:18), before **et
rupes**; taken out (1750 has an asterisk near here too, before *pides* at 14:19).

### Rows lost, added, removed

- **Removed**: none.
- **Changed into `%` rows**: 818 (*h*), 819 (*i*), 864 (*m*), 865 (*n*), 863 (`% mas`, catchword).
- **Changed `\c`**: 784 `\c 10` → `\c 14`.
- **Added (2)**: `+ 627 0 900–901` (*k*, *l*).
- No text line lost by the OCR, none joined.

### Doubts (`Job1-42.doubts.tsv`, the 6 rows on 627), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 627/0/8 | deliniens | definiens | *definiens* |
| 627/0/27 | cura | eum | *eum* |
| 627/0/40 | nee | nec | *nec* (both) |
| 627/1/49 | opens | operis | *operis* |
| 627/1/61 | socie | facie | *facie* |
| 627/1/69 | sie | sic | *sic* |

### Wording doubts (1738 against 1750, more than spelling)

None: 1750 agrees word for word (*fasce*, *adluentibus*); only *adlicuisti*/*allicuisti*, *euro*/*Euro*.
Wikisource differs at 14:17 (*fasciculo*) and 14:19 (*adfluentibus*): its slips.

### Omission check (each verse against the KJV)

13:26–15:13 checked clause by clause: nothing of the page lost in my reading, and the page lacks nothing the Hebrew
has.

### Uncertain readings (please look)

1. Row 831: #20 placed at the line start *eum perpetuo* (see verse numbers), not at the wide space before *vt*.
2. Row 824: #17 before *sed,* (not after it, where the vote put it).
3. Row 863 `% mas` taken as the catchword (it ends *depro-/mas*; 628's first line repeats *mas orationem?*).

### Summary for 627

92 rows written (all 90 of the vote's rows in range, none removed, 2 added); nearly every text row changed from the
vote (verse numbers placed again, the OCR's letters, the calls and the asterisk taken out, footnote and catchword
rows rewritten, `\c 10` → `\c 14`).

## Leaf 628 (rows 866–959): Job 15:14 *mas orationem?* – 16:18 *terra ne tege / meum*

Page 556; running head *IOBVS* / *Cap. 15.16.* (not in the vote). Column 0: 15:14–35 (*Facinore*); column 1:
15:35 end (*prægnantes … concinnant.*), rule, *CAPVT XVI.* and its italic summary (*Increpatores acerbi. Iobi
indignatio, calamitas, innocentia.*; not in the vote, not text), drop capital *A* (`AT Iobus`), 16:1–18
*terra ne tege*, catchword *meum*. **`\c 16` (row 918) checked against *CAPVT XVI*: right.** The footnotes
(o–a) run in one block **across the full page width** under both columns (five printed lines); split one note per
row, *o p q* after column 0 (they hang on column 0 words), *r–a* after column 1, the catchword after them.

### Verse numbers (margins: left of column 0, right of column 1; all legible, none cut or misprinted)

- 15: 14 *Quid* (866), 15 *Ille* (868), 16 *Nedum* (871, line start), 17 *Explicabo* (873), 18 *quæ quidem* (874),
  19 *videlicet* (877, line start), 20 *impius* (879), 21 *Eius aures* (881), 22 *Non credit* (883), 23
  *Errabundus* (885), 24 *Eum* (888, line start), 25 *Quoniamque* (890), 26 *ille ei* (893), 27 *Et quamuis*
  (895), 28 *deletasque* (897, line start), 29 *non tamen* (899), 30 *Non declinabit* (901), 31 *Instabilis*
  (904), 32 *Immatura* (905), 33 *Immaturam* (907), 34 *Nam* (909), 35 *Facinore* (911).
- 16: 1 *AT Iobus* (919), 2 *Ecquis* (922, line start), 3 *Ego quoque* (924, line start), 4 *communicarem* (926),
  5 *et oratione* (928), 6 *Siue* (929), 7 *Iam* (931), 8 *meque* (933), 9 *Ille rapida* (936), 10 *Hi* (939), 11
  *Addixit* (942), 12 *me, quum* (943, the numeral beside the line; *me,* after the colon), 13 *et mihi* (946), 14
  *Me cladibus* (949), 15 *Ego sacco* (951), 16 *Vultum* (953), 17 *Quum* (955), 18 *terra ne tege* (957).
- The vote's numbers were wrong throughout (15:8–27 for 15:14–35; 16:2–9 one behind from *Ego*); all placed again.
  1738's 16:1 takes in KJV 16:1–2 (*istiusmodi … omnes*), so from 16:2 its numbers run one behind the KJV's (16:2 =
  KJV 3, 16:3 = KJV 4a, 16:4 = KJV 4b …); Wikisource numbers the same way. For versify.

### Footnotes (one row each; the letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| 912 | o) maioribus. | *illis* (877) |
| 913 | p) formidat. | *speculatur* (885; printed *ma p speculatur*) |
| 914 | q) Dei. | *illius* (903) |
| 915 | r) facile quum velemus, ægrotis consilia damus. | *Ego* (924, letter before it) |
| + 900 | s) vos grauiter adloquerer. | *in vos* (927) |
| + 901 | t) liberos et pecora. | *copias* (933) |
| + 902 | u) meum malum testetur. | *loquatur* (936; letter after *vultu*) |
| + 903 | x) amici mei in me sunt minites. | *Hi* (939) |
| + 904 | y) meum agentes quam possunt crudelissime, et suam iram exsaturantes. | *sese* (941) |
| + 905 | z) caput. | *cornu* (952) |
| 959 | a) pateant, si qnas feci cædes, aut iniurias, nec me Deus audiat, si feci, hoc est, ego sum innocens. | *terra* (957) |

Words broken across the footnote block's lines are joined (*consi-/lia*, *ma-/lum*, *pos-/sunt*). Row 915 moved
from the vote's column 0 line 101 to column 1 line 101 (its note hangs on column 1). *velemus* (r), *minites* (x;
the first *i* faint, zoomed: *minites*, not *minaces*), *qnas* (a; inverted *u*) kept as printed: misprints.

### Misprints and odd forms kept as printed

*tibi ad manum* (886; Wikisource *sibi*: page clearly *tibi*), *numaria* (910; Wikisource *numeraria*), *testimonio*
(934; Wikisource *testimonium*), *ditescet* (899). Commas with no space after: *habitet,quæ* (898), *Immaturam,vt*
(907), *tis,extrudit* (908), *crimen,et* (916), *rugauit,quod* (934), *aduersatur,meus* (938), *insui,meumque* (952).

### Indents, drop capital, marks, asterisks

No paragraph indents on 628 (both columns flush; lines 920–921 indented only by the drop capital *A*, row 919
`AT Iobus`). No G./L./H. marks, no asterisks (the vote's `*` and `'` were footnote letters).

### Rows: lost, added, removed

- Vote's OCR lost *meumque* (952): restored. Row 912–915, 959 rewritten as footnotes, 958 as the catchword `% meum`.
- Added (6): `+ 628 1 900–905` (notes *s–z*). Removed: none. Running head, *CAPVT XVI* and summary were not in the vote.

### Doubts (`Job1-42.doubts.tsv`, the 18 rows on 628), each read on the page

nec (869), quæ (874), eos (878), terrorum (882), eius (894), opes and nec (900; the vote lost *opes*), facultates
(901), eiusque fur- (906), si (925), meus and siue (930), fœde (940), sese (941), fel (948), super (950), nocte
(955): the others are right in every case.

### Wording doubts

1750's OCR has nothing usable for these lines (grep found none); none seen against the sense beyond the misprints
above.

### Omission check

15:14–16:18 checked against Wikisource's 1738 transcript and the KJV: nothing of the page lost; the page lacks
nothing the Hebrew has. (Wikisource itself lacks a 15:32 row; the page has it, *Immatura … virent*.)

### Uncertain (please look)

1. *minites* in note x (row + 903): faint letter.
2. 16:12 placed at *me,* within row 943 (sense: KJV 16:12 *I was at ease*).

### Summary for 628

94 rows of the vote (866–959), all kept, none removed; 6 added (notes); every text row changed (verse numbers, OCR
letters, note letters out).

## Leaf 629 (rows 960–1042): Job 16:18 *meum cruorem* – 18:19 *non / nepo-*

Page 557; running head *Cap. 16. 17. 18.* / *IOBVS.* / *557* (not in the vote). The vote labels the page's first line
as line 5 (there are no lines 1–4): its labels are kept. Column 0: 16:18 *meum cruorem* – 16:22, rule, *CAPVT XVII.*
and its italic summary (*Humanæ vitæ miseria. Iobus ad frugem hortatur maleficos. Mortem cogitat idem.*; not in the
vote, not text), drop capital D (`DEficit`), 17:1–13 *sterno,*. Column 1: 17:14 *interitum* – 17:16, rule, *CAPVT
XVIII.* and summary (*In Iobum Baldadus. Non audiens amicos Iobus. Improbitatis pœna.*; not text), drop capital T
(`TVm`), 18:1–19 *non*, catchword *nepo.* (row 1042, `% nepo.`; the word runs on as *nepo-/tem*; the hyphen prints
as a low dot, so written as printed). No signature seen. The footnotes (b–m) run across the full page width in six
lines; split one per row, b–g after column 0, h–m after column 1 (by where their calls stand).

**Chapter rows**: `\c 17` (971) stands where *CAPVT XVII.* stands; `\c 18` (1007) where *CAPVT XVIII.* stands.
Both right; none added or moved.

### Verse numbers (margins left of column 0, right of column 1; all legible, none cut or misprinted)

- **16** (end): 19 *Iam vero* (961; the *19* beside *querimoniæ. Iam vero*), 20 *disceptatores* (963, after
  *habeam:*), 21 *Ita fit* (965), 22 *quandoquidem* (968, line start). 16 ends at 22, the KJV's count. **Please
  look**: the 628 notes say 1738's 16:1 takes in KJV 16:1–2 and runs one behind from 16:2, but 16:18 *terra ne tege*
  and 16:19–22 here match KJV 18–22 by sense, so 1738 must catch up (split a KJV verse) somewhere between 16:2 and
  16:18. For versify; not rechecked on 628 for lack of time.
- **17** (16 = KJV): 1 *DEficit* (972), 2 *Quid quod* (974), 3 *Depone* (976), 4 *Nam* (978), 5 *Qui* (981), 6
  *Ille* (983), 7 *adeo* (985, after *tentum,*), 8 *Animad-* (987), 9 *tenebuntque* (990), 10 *Cete-* (992), 11
  *Aetas* (995), 12 *animi* (996, after *conatibus:*), 13 *Si spero* (999), 14 *interitum* (1001, line start), 15
  *Vbi* (1002), 16 *In orci* (1004).
- **18** (to v. 19): 1 *TVm* (1008), 2 *quem tandem* (1009), 3 *Cur* (1011), 4 *Qui teipsum* (1013), 5 *Atqui*
  (1016), 6 *Caligat* (1018), 7 *Arctantur* (1020), 8 *In-fert* (1021), 9 *Capit* (1023), 10 *Ei pe-dica* (1024), 11
  *Eum* (1026), 12 *Fa-melicas* (1027), 13 *Consumit* (1029), 14 *Auellitur* (1031), 15 *Habitat* (1034), 16 *eius
  et inferne* (1036, after *conspergat:*), 17 *Eius memoria* (1038), 18 *Pel-litur* (1039), 19 *Non filium* (1041).
  So far = KJV.
- The vote's numbers were wrong from 16:19 on (9–11 for 16:19–22) and missing at 18:10 and 18:19; all placed again.

### Letters lost in the gutter

None.

### Misprints and odd forms kept as printed

- Row 980 *subtraxisti ideoque*: no comma. Rows 991 *et,qui* and 1001 *patrem,putredinem*: comma with no space.
- *vmbræ* (987), *adsentatorie* (981), *adquirent* (992), *adpello* (1002), *caussa* (1014), *exstingui-tur*,
  *exstinguitur* as printed.
- Row 995 *Aetas*: plain A + e, not Æ (zoomed).
- Row 990 *tenebuntque* lower case (the vote's *Tenebuntque* was wrong).
- Row 1021 *consilium*: the ſ's top broken (looks *contilium*); read *consilium*. Row 1024 *Ei*: E battered.
- Note **b) laeriment.**: so printed (for *lacriment*?): kept, a misprint.
- Note **l) formidolosissima**: the letters after *formidolo-* battered (look *ſiaſuma*); read *formidolosissima*.
  **Please look.**
- Note g *fa iunt*: the c barely inked; read *faciunt*. Note h *res*: the r faint.

### Paragraph indents and drop capitals

No indented line (both columns flush). Drop capitals: 972 *DEficit* (17:1), 1008 *TVm* (18:1). As on 627–628,
running prose in justified columns; 18:1 names the speaker in its first line (*TVm respondens Baldadus Suhita:*),
17:1 is Job's speech continued.

### Footnotes (letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| + 629 0 900 | b) laeriment. | *stillent* (965) |
| + 629 0 901 | c) venit mihi dies fatalis, qua tum a Deo, tum a vobis oppressus moriar. | *numerati* (968) |
| + 629 0 902 | d) quorum petulantia mihi versatur in oculis. | *quorum* (975) |
| + 629 0 903 | e) adsentari nolo. | *Qui* (981) |
| + 629 0 904 | f) ironia. | *Animad-uertentes* (987) |
| + 629 0 905 | g) faciunt vt noctu vigilem tamquam interdiu, et lucem citius habeam, hoc est, oculos habeam apertos et insomnes propter res aduersas. | *ex nocte diem faciunt* (997; letter after *citudines*) |
| + 629 1 900 | h) mihi cum morte res est. | *interitum* (1001) |
| + 629 1 901 | i) peribit post obitum. | *In orci* (1004) |
| + 629 1 902 | k) acerbissimum leti genus, videlicet fames. | *primaria* (1031) |
| + 629 1 903 | l) ad mortem, quæ est formidolosissima. | *ad formidinum* (1033) |
| + 629 1 904 | m) alienus. | *non suus* (1034) |

Words broken across the note block's lines joined. The vote had none of these notes.

### G./L./H. marks, asterisks, stray marks

No G./L./H. One **asterisk** with no note: row 976, before **Depone** (17:3): out. A **stray inked quad** (a
broken bar, not a letter) before **inferne** (1036; the vote's `[`): out. The vote's other `*`, `<<`, `^`, `/`
marks were footnote letters.

### Rows: lost, added, removed

- OCR lost *eos* (981 *ges eos.*), *putredinem* (1001), *viriles gressus,* (1020): restored.
- Row 1042 (vote *nep-*, line 91) is the catchword: written `% nepo.`; the last text line is 1041.
- Added (11): `+ 629 0 900–905` (b–g), `+ 629 1 900–904` (h–m). Removed: none.

### Doubts (`Job1-42.doubts.tsv`, the 7 rows on 629), each read on the page

*numerati* (968), *tu* (979), *adpello* (1002), *Cur* (1011), *belluis* (1012: neither the vote's *beli* nor the
others' *beluís*), *nec* (1039), *filium* (1041): the others right except at *belluis*.

### Wording doubts

None seen against the sense beyond note b's *laeriment*. 1750 not consulted for this leaf (quota).

### Omission check

16:18–18:19 checked against the KJV: nothing of the page lost; the page lacks nothing the Hebrew has.

### Uncertain (please look)

1. Note l *formidolosissima* (battered letters).
2. Catchword `% nepo.`: a dot or a damaged hyphen.
3. The 16 numbering against the KJV between 16:2 and 16:18 (above).

### Summary for 629

83 rows of the vote (960–1042), all kept, none removed; 11 added (notes); every text row changed (verse numbers,
OCR letters, call letters and marks out), 1042 rewritten as the catchword.

## Summary for the whole range (rows 776–1042, leaves 627–629, Job 13:26 – 18:19)

286 rows written: all 267 of the vote's rows in range kept (none removed), 19 added (footnotes: 2 on 627, 6 on 628,
11 on 629). One `\c` corrected (784 `\c 10` → `\c 14`); `\c 15`, `\c 16`, `\c 17`, `\c 18` checked and right.
Nearly every text row changed from the vote.

---

# Reader 05: rows 1043–1292 (Job 18:19 *nepotem* – 22:14 *Perinde ac si per / ca-*), leaves 630–632

Read on the whole page images (`1738-page-0630.jpg` … `0632.jpg`), each column cut into six bands at 1.15–1.2× with
ffmpeg, doubtful letters and stops at 2.5–6×, the footnote blocks at 1.0–1.4×. The vote's leaf/column/line labels
match the page line for line. Wikisource's Job (a 1738 transcript) compared verse by verse after the reading (a
word diff of my verses against it, below); 1750 (`sources/archive/1750/text.txt`, lines ~79870–80140) grepped
for the wording doubts.

## Leaves and what is on them

- **630** (p. 558; running head *558 IOBVS. Cap. 19. 20.*, not in the vote). Col 0: rows 1043–1049 (18:19
  *nepotem* – 18:21), rule, *CAPVT XIX.* (`\c 19`, row 1050) and its summary (*Iobi calamitates, probitas, spes,
  resurrectio sperata.*; not in the vote), rows 1051–1080 (19:1 *AD hæc* – 19:15). Col 1: rows 1082–1114 (19:16 –
  19:29), rule, *CAPVT XX.* (`\c 20`, 1115) and summary (*Sophar docet florentes esse malos, ad tempus esse
  gaudia, finem tandem impiorum esse infelicem.*; not in the vote), rows 1116–1119 (20:1 – 20:3 *igno-*),
  catchword *minio-* (1120). Notes n–z across the page foot (eight lines).
- **631** (p. 559; head *Cap. 20. 21. IOBVS. 559*). Col 0: rows 1121–1166 (20:3 *miniosam* – 20:23
  *Effugerit*). Col 1: rows 1170–1183 (20:23 *arma ferrea* – 20:29), rule, *CAPVT XXI.* (`\c 21`, 1184) and
  summary (*Iobus de malorum hominum prosperitate. Iouæ iustitia. Purgat se Iobus non sua puniri scelera.*: the
  vote had it as rows 1185–1186, **removed**), rows 1187–1213 (21:1 – 21:14 *tuas*), catchword *qui-* (1214).
  Notes a–l across the page foot (five lines).
- **632** (p. 560; head *560 IOBVS. Cap. 21. 22.*). Col 0: rows 1215–1255 (21:14 *quidem* – 21:32 *glebæ,*).
  Col 1: rows 1256–1261 (21:33–34), rule, *CAPVT XXII.* (`\c 22`, 1262) and summary (*Eliphas in Iobum. Huius
  meritas pœnas esse. Hortatur amicus Iobum ad meliorem frugem.*; not in the vote), rows 1263–1291 (22:1 – 22:14
  *Perinde ac si per*), catchword *ca-* (1292). Notes m–x across the page foot (nine lines).

No signatures seen. **Chapter rows**: `\c 19` (1050), `\c 20` (1115), `\c 21` (1184), `\c 22` (1262) each stand
where the page's *CAPVT* stands; all right, none added, moved or renumbered.

## Verse numbers

Margins: col 0 on the left (on 631 the gutter cuts some first digits; read by sequence), col 1 on the right;
otherwise all legible; none misprinted. The vote's numbers were wrong nearly throughout (behind, ahead or
missing); all placed again.

- **18** (end): 20 *Eius fatali* (1045, the *20* beside *one. Eius…*), 21 *Atque* (1047). 18 = 21 verses = KJV.
- **19** (29 = KJV): 1 *AD* 1051, 2 *quousque* 1052, 3 *Iam* 1054, 4 *Quod* 1056, 5 *si merito* 1057 (line end),
  6 *tamen* 1059, 7 *Si* 1062, 8 *Mihi* 1064, 9 *me spoliauit* 1066, 10 *Me vndique* 1067, 11 *et, in me* 1070
  (line start), 12 *Me simul* 1071, 13 *Meos* 1074, 14 *Mihi* 1076, 15 *Meæ* 1078, 16 *Meus* 1082, 17 *Meum* 1084,
  18 *Stulti* 1086, 19 *Me* 1087, 20 *Meæ* 1090, 21 *Mi-seremini* 1092, 22 *Cur* 1095, 23 *Quod* 1097, 24 *ferreo*
  1098, 25 *Equidem* 1100, 26 *et postea* 1102 (line end), 27 *quem* 1105, 28 *Itaque* 1109, 29 *Me-tuite* 1111.
- **20** (29, the KJV's count but not its division): 1 *TVm* 1116, 2 *ergo* 1118, 3 *et quia* 1119, 4 *Nonne*
  1123, 5 *impiorum* 1125, 6 *Qui* 1127, 7 *tan-dem* 1129 (line end), 8 *Somnii* 1132, 9 *Qui* 1134, 10 *Eius* 1137,
  11 *Membra* 1139, 12 *Quod* 1141, 13 *eius cibus* 1145, 14 *Quas* 1147, 15 *Fel* 1149, 16 *Non* 1150, 17 *Reddet*
  1152, 18 *qui* 1154, 19 *Itaque* 1157, 20 *Nihil* 1159, 21 *Si rebus* 1161, 22 *Dum* 1163, 23 *Effugerit* 1166,
  24 *Depromta* 1171, 25 *Omnes* 1173, 26 *Et cælum* 1177, 27 *Facessit* 1178, 28 *Hæc* 1180, 29 *hæc est* 1182.
  **For versify**: 1738's 20:12 takes in KJV 12–13 (*cui indulget … cohibet:* is KJV 13), so 1738 13–27 = KJV
  14–28, and 1738 splits KJV 29 into 28 (*Hæc sors … a Deo:*) and 29 (*hæc est hereditas ei dicta diuinitus.*).
  Wikisource numbers the same way.
- **21** (34 = KJV): 1 *AD* 1187, 2 *facite* 1188, 3 *Ferte* 1190, 4 *An* 1192, 5 *Adspicite* 1195, 6 *qui* 1196,
  7 *Cur* 1198, 8 *Eorum* 1200, 9 *domus* 1202, 10 *eorum bo-ues* 1204, 11 *Emittunt* 1207, 12 *Tym-panis* 1208,
  13 *Transigunt* 1211, 14 *dicuntque* 1213 (the *14* beside *dicuntque Deo: abi hinc: tuas*; placed at the line
  start by sense, KJV 14 *Therefore they say unto God*; Wikisource puts 14 at *Abi hinc*, keeping *dicuntque Deo:*
  in 13: **please look**), 15 *Quis* 1216, 16 *Si non* 1218, 17 *Si quan-do* 1220, 18 *est* 1223 (the *18* beside
  *dolores … impertiente: est*; KJV 18 *They are as stubble*), 19 *At* 1225, 20 *remuneretur* 1227, 21 *Nam* 1230,
  22 *Num-quid* 1232, 23 *Hic* 1234, 24 *mammis* 1236, 25 *Ille* 1238, 26 *pariter-que* 1239, 27 *Neque* 1241,
  28 *Quæretis* 1243, 29 *Nimirum* 1246, 30 *Pro-rogari* 1248, 31 *Quis* 1250, 32 *Quum* 1253, 33 *quumque* 1256,
  34 *Quomodo* 1258.
- **22** (to v. 14): 1 *TVm* 1263, 2 *quasi vero* 1265, 3 *quasi vel* 1268, 4 *aut quasi* 1270, 5 *Enim-uero* 1272,
  6 *Tu tuos* 1274, 7 *Non aquam* 1277, 8 *quum* 1278 (line end), 9 *Tu viduas* 1281, 10 *Propterea* 1283,
  11 *Alioqui* 1285, 12 *Nonne* 1287, 13 *Adspice* 1289 (the *13* beside that line), 14 *Perinde* 1291. **For
  versify**: 1738's 12 is KJV 12a (*Is not God in the height of heaven?*), its 13 KJV 12b–13a (*behold the height
  of the stars … How doth God know?*), its 14 KJV 13b–14 (*can he judge through the dark cloud?* …); Wikisource
  the same. Presumably back in step at 15 (next reader).

## Letters lost in the gutter

None in the text. On 631 col 0 the margin numerals' first digits are partly in the gutter: read by sequence.

## Misprints and odd forms kept as printed

- **1215 *vobis*** (21:14 *tuas quidem nosse vias vobis non libet*): page clearly *vobis*; 1750 and Wikisource
  *nobis*, KJV *we desire not*. A misprint, kept.
- **1171 *Depromta*** (1750 the same; the vote and Wikisource *Deprompta*).
- 1095 **infectamini** (19:22; sense *insectamini*, as 1110 *insectatos*): the letter after *in* looks like f with
  a crossbar (zoomed 3×); 1750's OCR *infectamini*. Written *infectamini*. **Please look** (f or ſ).
- 1205 *fecundi* (f with crossbar; 1750 and Wikisource *fecundi*). 1100 *insculpta saxo* (Wikisource
  *insculptae*; 1750 *inscul-pta*). 1087 *adsurgenti*; 1175 *adflatus*, 1176 *adfliguntur*; 1128 *adscendat*;
  1289 *Adspice*; 1275 *pignoratus* (Wikisource *pigneratus*; 1750 *pignoratus*); 1133 *nusquam* (Wikisource
  *numquam*); 1196 *qui* (Wikisource *Cui*); 1244 *sint* (Wikisource *sunt*); 1256 *quumque* (Wikisource
  *Quoniamque*).
- Commas without a following space, kept: 1069 *arborem,priuauit*, 1073 *peditione,meum*, 1095
  *infectamini,vt*, 1146 *vertitur,vt*, 1189 *audiatis,inquit*, 1196 *manu,obstupescite*.
- Line-end hyphen printed as a low dot: 1220 *quan-*; written *-*.
- Notes: d *partus* (the r battered, looks *paitus*); n (632) ends *dolere* with no stop; o *diiudicet* (one i
  battered) and *quum sit* (battered); r *delectent*; s's letter is an italic long s (`ſ)`), written *s)*; y
  *nequidquam* (set tight, perhaps a thin space: **please look**); z *caussam*.
- Faint grave-like marks over the *a* of 1133 *auolat* (the *l* beside it broken, with a speck above) and 1153
  *abliguriet*: taken as specks, written plain. **Please look.**
- Spaces before commas, colons and question marks dropped per the brief.

## Paragraph indents and drop capitals

No indented line on 630–632 (each column's left edge checked). Drop capitals: 1051 *AD hæc* (19:1), 1116 *TVm*
(20:1), 1187 *AD hæc* (21:1), 1263 *TVm* (22:1), each three lines deep.

**How 1738 sets Job here**: running prose in two justified columns, no verse lines, no indents, as on readers
02–04's leaves. Each speech opens with the speaker in the chapter's first line (*AD hæc respondens Iobus,
quousque…*; *TVm Sophar Naamathita respondit in hanc sententiam: ergo…*; *TVm Eliphas Themanita respondit hunc in
modum: quasi vero…*), the speech's first word lower case after the colon or comma; 21:2 *facite, vt orationem
meam audiatis,inquit*.

## Footnotes (letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| 1081 | n) qui eo moriente viuunt, qui quidem sunt posterorum maiores. | *maiores* (1046) |
| + 630 0 900 | o) conditio. | *sedes* (1048) |
| + 630 0 901 | p) contemtoris Dei. | *ignorantis* (1048) |
| + 630 0 902 | q) me grauius punire quam dignus sim. | *mihi* (1060) |
| + 630 1 900 | r) eis, qui mihi per ætatem possent esse filii. | *meique* (1085) |
| + 630 1 901 | s) non potestis satiari me comedendo, hoc est adfligendo. | *carne* (1096) |
| + 630 1 902 | t) Christi resurrectio, quam hominum resurrectio sequitur. | *in terram* (1102) |
| + 630 1 903 | u) meum corpus. | *hoc* (1103) |
| + 630 1 904 | x) quamuis nunc conficiar. | *cuius* (1108) |
| + 630 1 905 | y) Hoc de resurrectione mysterium, postquam omnibus exspectanda sunt præmia, quæ vos nequidquam quæritis in hac vita. | *rei* (1111) |
| + 630 1 906 | z) loquar, vt tu me postea turpiter refellas, et meam caussam meis verbis agam. | *ignominiosam* (1119) |
| 1167 | a) habet. | *cernit* (1137) |
| 1168 | b) mercenarii sunt ob victum. | *suisque* (1138) |
| 1169 | c) in quibus morietur. | *quæ* (1140) |
| + 631 0 900 | d) cibus male partus. | *scelus* (1142) |
| + 631 0 901 | e) alieno labore parta, quæ sibi iniuste vendicauerit. | *laborem* (1152) |
| + 631 0 902 | f) cibum capit. | *in (explendo)* (1163) |
| + 631 0 903 | g) Deus. | *ille* (1164) |
| + 631 1 900 | h) omnes ei calamitates imminent et reseruantur. | *Omnes* (1173) |
| + 631 1 901 | i) rapidus et sua sponte sine flatu flagrans. | *non (adflatus)* (1175) |
| + 631 1 902 | k) pro eo quod me consolari debetis. | *quod* (1189) |
| + 631 1 903 | l) Deum nihil curant. | *dicuntque* (1213) |
| + 632 0 900 | m) non languet, sed cito perit. | *est* (1223) |
| + 632 0 901 | n) non magis potest dolere suorum vicem mortuus, quam gaudere. Nam in quem non cadit delectari, in eumdem non cadit dolere | *quæ* (1230) |
| + 632 0 902 | o) non potest de iis, quæ fiunt in terris, admoneri quum sit in sublimi et ideo infima parum diiudicet: hinc fit, vt impune peccent improbi. | *Numquid* (1232) |
| + 632 0 903 | p) quid attinet eorum posteros dare pœnas, quas ipsi fontes non sentiant? | *Quis* (1250) |
| + 632 0 904 | q) in mortuorum aceruum congerantur, sicut frumenta in metam. | *metæ* (1254) |
| + 632 0 905 | r) sepulcro, hoc est, morte delectent, quæ eis cum omnibus communis est. | *sint* (1255) |
| + 632 1 900 | s) non quia religiosus es, sed quia religiosus non es, ideo te castigat. | *quasi* (1270) |
| + 632 1 901 | t) potentes. | *neruosi* (1279) |
| + 632 1 902 | u) scilicet per te, hoc est, fauisti potentibus. | *obtinuerunt* (1279) |
| + 632 1 903 | x) non esses in malis. | *tenebras* (1285) |

The notes run across the full page width; split one per row, each after the column its call stands in, the
column's catchword last. Words broken across the note block's lines joined (*re-surrectione*, *re-fellas*,
*ci-bum*, *com-munis*).

## G./L./H. marks, asterisks, stray marks

No *G.*, *L.* or *H.* **Asterisks** with no note, taken out: 1192 before **An** (21:4), 1218 before **Si non
habent** (21:16). Stray marks, not letters, out: a brown stroke after *priuauit.* (1067; the vote's `>`), a tick
after *eum* (1136), a tick before *hæc* (1187), a raised quad after *horrore* (1198), a dot before *viuunt*
(1199). The vote's other `*`, `»`, `/`, `^`, `'` marks were footnote letters.

## Rows lost, added, removed

- **Removed (2)**: 1185–1186, the italic summary of chapter 21 (not text).
- **Rewritten as `%` rows**: 1081 (n), 1167–1169 (a, b, c); catchwords 1120 `% minio-`, 1214 `% qui-`, 1292
  `% ca-`.
- **Added (28)**: footnotes `+ 630 0 900–902` (o–q), `+ 630 1 900–906` (r–z), `+ 631 0 900–903` (d–g),
  `+ 631 1 900–903` (h–l), `+ 632 0 900–905` (m–r), `+ 632 1 900–903` (s–x).
- No text line lost by the OCR, none joined.

## Doubts (`Job1-42.doubts.tsv`, the 21 rows on 630–632), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 630/0/4 | nee | nec | *nec* |
| 630/0/5 | vllus | vilus | *vllus* (vote) |
| 630/0/8 | hac | haec | *hæc* |
| 630/0/20 | i | fi | *si* |
| 630/0/21 | mens | meus | *meus* |
| 630/0/25 | fila | fua | *sua* |
| 630/0/28 | Mini | Mihi | *Mihi* |
| 630/1/48 | liliis | filiis | *filiis* |
| 631/0/12 | f | fi | *si* |
| 631/0/20 | nee | nec | *nec* |
| 631/0/21 | lotus | locus | *locus* |
| 631/0/27 | nee | néc | *nec* (no accent) |
| 631/0/49 | fuse | fuae | *suæ* |
| 631/1/75 | Hae | Haec | *Hæc* |
| 632/0/3 | vobis | nobis | ***vobis*** (vote; misprint kept) |
| 632/0/26 | Me | Ille | *Ille* |
| 632/0/32 | sint | funt | *sint* (vote) |
| 632/0/42 | merse | metae | *metæ* |
| 632/1/44 | otanes | omnes | *o-* / *mnes* |
| 632/1/77 | nee | nec | *nec* |
| 632/1/79 | Dens | Deus | *Deus* |

## Wording doubts (1738 against 1750 / Wikisource, more than spelling)

- **20:10** (1138–1139) *suisque manibus vires recreant*: 1738 has no *suas*; 1750 *suisque manibus suas vires
  recreant*, Wikisource the same. The page lacks the word (line 1138 ends *manibus*, 1139 begins *vires*). The
  sense is whole without it (KJV *his hands shall restore their goods*).
- **21:14** *vobis* (1738) against *nobis* (1750, Wikisource): see misprints.
- 19:22 *infectamini* (see above). Wikisource's differences at 19:24 *insculptae*, 20:8 *numquam*, 21:6 *Cui*,
  21:28 *sunt*, 21:33 *Quoniamque*, 22:6 *pigneratus* are its own: the page reads as I have it.

## Omission check

Every verse 18:19–22:14 compared word for word against Wikisource's 1738 transcript (script diff) and read against
the KJV: nothing of the page lost in my reading. The page lacks nothing the Hebrew has (20:10's missing *suas* is
a pronoun, not a clause).

## Uncertain (please look)

1. 21:14 placed at *dicuntque* (1213), not at *abi hinc* (Wikisource).
2. 1095 *infectamini*: f or long s.
3. 1133 *auolat*, 1153 *abliguriet*: faint marks over the *a* taken as specks.
4. Note y *nequidquam* (tight; maybe *ne quidquam*).
5. Versification: 20:12–29 (1738 merges KJV 12–13, splits KJV 29) and 22:12–14 (shifted by half a verse); both
   as Wikisource numbers them.

## Summary

276 rows written: 248 of the vote's 250 rows in range (1185–1186, the chapter 21 summary, removed) plus 28 added
footnote rows. Nearly every text row changed from the vote (verse numbers placed again, the OCR's letters, the
call letters, asterisks and stray marks taken out); 4 vote rows rewritten as footnotes and 3 as catchwords.
`\c 19`, `\c 20`, `\c 21`, `\c 22` checked against the page: all right.

---

# Reader 06: rows 1293–1548 (Job 22:14 *caliginem* – 28:7 *quam viam neque*), leaves 633–635

Read on the whole page images (`1738-page-0633.jpg` … `0635.jpg`), each column cut into six bands at 1.1–1.2× with
ffmpeg, doubtful letters, stops and margins at 2–4×, the footnote blocks at 1.4×. The vote's leaf/column/line labels
match the page line for line (except the two lines it lost on 633, below). Afterwards a word diff of my verses
against Wikisource's Job (a 1738 transcript) and 1750 (`sources/archive/1750/text.txt`, lines ~80190–80560)
grepped for each difference.

## Leaves and what is on them

- **633** (p. 561; running head *Cap. 22. 23. 24. IOBVS. 561*, not in the vote). Col 0: rows 1293–1328 (22:14
  *caliginem* – 22:30), rule, *CAPVT XXIII.* (`\c 23`, 1329) and summary (*Iobi timor de iudicis mente, atque
  sententia: se purgat idem, non dare se pœnas dignas.*; not in the vote), then **two lines the OCR lost**: 23:1–2
  *ET Iobus, etiamnum tristis est / oratio mea, inquit, ingra-* (added `+ 633 0 900–901`). Col 1: rows 1330–1364
  (23:2 *uescit* – 23:17), rule, *CAPVT XXIIII.* (`\c 24`, 1365) and summary (*Iobi peccatum in Iouæ prouidentiam,
  quod gaudeant mali. Diuini iudicii altitudo ex breui malorum lætitia, pœnisque perpetuis.*; not in the vote), rows
  1366–1368 (24:1 *CVr* – *non viderent*), signature and catchword *Nn … eius* (1369). Notes a–m across the page
  foot (eight lines).
- **634** (p. 562; head *562 IOBVS. Cap. 24. 25. 26.*: the vote's row 1414 `cap. 14. »5. eo.`, **removed**). Col 0:
  rows 1370–1413 (24:1 *eius dies?* – 24:20 *superstite eorum*). Col 1: rows 1415–1428 (24:20 *memoria* – 24:25),
  rule, *CAPVT XXV.* (`\c 25`, 1429) and summary (*Baldadus in Iobum. Neminem esse coram Deo probum.*; not in the
  vote), rows 1430–1442 (25:1–6), rule, *CAPVT XXVI.* (the vote's row 1443 `XXVI.`, **removed**; `\c 26`, 1444)
  and summary (*Irrisus a Iobo Baldadus. Iouanæ prouidentiæ contemplatio.*; not in the vote), rows 1445–1452 (26:1
  – 26:5 *contermi-*), catchword *ni* (1453). Notes n–z across the page foot (seven lines; the vote had five, rows
  1454–1458).
- **635** (p. 563; head *Cap. 26. 27. 28. IOBVS. 563*, not in the vote). Col 0: rows 1459–1478 (26:5 *ni sub aquis*
  – 26:14), rule, *CAPVT XXVII.* (`\c 27`, 1479) and summary (*Iobi de se defensio, quod sit innocens. Accusatus a
  Iobo Ioua. Sceleratorum ærumnæ. Locupletum calamitas, vanaque spes.*; not in the vote), rows 1480–1501 (27:1 –
  27:10 *aut sese*). Col 1: rows 1503–1532 (27:10 *omnipotente* – 27:23), rule, *CAPVT XXVIII.* (`\c 28`, 1533) and
  summary (*Iobus de arcana Iouæ sapientia.*; not in the vote), rows 1534–1547 (28:1 – 28:7 *quam viam neque*),
  signature and catchword *Nn 2 … noue-* (1548). Notes a–h across the page foot (four lines; the vote had the first,
  row 1502).

Signatures: *Nn* (633), *Nn 2* (635), each kept in the catchword row. **Chapter rows**: `\c 23` (1329), `\c 24`
(1365), `\c 25` (1429), `\c 26` (1444), `\c 27` (1479), `\c 28` (1533) each stand where the page's *CAPVT* stands;
all right, none added, moved or renumbered.

## Verse numbers

Margins: col 0 on the left, col 1 on the right. On 633 and 635 col 0's numerals are in the gutter (633: fragments of
15–20 only, 21–30 invisible; 635: 26:6–14 invisible, 27:1–10 mostly legible); on 634 col 1's numerals are in the
gutter (fragments). Those placed by the sense, the sequence, 1750's margins and Wikisource. None misprinted except as
noted. The vote's numbers were wrong nearly throughout; all placed again.

- **22** (from 15): 15 *Obseruasti-ne* 1295, 16 *Qui* 1297, 17 *qui* (Deo dicebant) 1299, 18 *qui eorum* 1301, 19
  *Hoc* 1303, 20 *quippe* 1305, 21 *Compone* 1308, 22 *Accipe* 1310, 23 *Si te* 1312, 24 *et humi* 1315 (line start),
  25 *et auri* 1317 (line start), 26 *Tunc* 1318, 27 *isque* 1320, 28 *quamque* 1322, 29 *Deprimuntur* 1324, 30
  *Regionem* 1326. **Back in step with the KJV at 15**, as reader 05 expected (the half-verse shift of 12–14 ends
  there): 22 = 30 verses = KJV.
- **23** (17 = KJV): 1 *ET* (+900), 2 *ingra-uescit* (+901: **no numerals 2 or 3 printed** on the page; 2 placed at
  *ingra-* by the sense, Wikisource and 1750, whose margin sets *2* beside *Oratio mea, inquit, ingra-*), 3 *Vtinam*
  1331, 4 *agerem* 1333 (line start; the *4* beside *agerem … et os*, KJV 4 *I would order my cause*), 5 *co-gnoscerem*
  1334 (line end), 6 *Vtrum* 1337, 7 *Ibi* 1339, 8 *Sed* 1342, 9 *ad sinistram* 1344, 10 *Quum* 1346, 11 *In* 1348, 12
  *nec ab* 1350, 13 *Sed* 1353, 14 *Perficiet* 1356, 15 *Itaque* 1358, 16 *me-umque* 1360, 17 *Nec* 1362.
- **24** (25 = KJV): 1 *CVr* 1366, 2 *Submouentur* 1370, 3 *pupillo-rum* 1371 (line end; the numeral printed like an
  old-style 3 battered into a 9: written 3 by sequence), 4 *euertuntur* 1373, 5 *ecce* 1375, 6 *Ruri* 1379, 7 *ita
  vt* 1381, 8 *et montanis* 1383, 9 *Diripiunt* 1385, 10 *Nudos* 1387, 11 *Qui intra* 1389, 12 *Per vrbem* 1391, 13
  *Quum* 1394, 14 *Luce* 1397, 15 *Tum* 1399, 16 *Perfodiunt* 1402, 17 *nesciunt* 1404, 18 *Celeres* 1407, 19 *Vt*
  1409, 20 *eos* 1411, 21 *qui feminas* 1416, 22 *trahuntque* 1418, 23 *Oppri-munt* 1420, 24 *Vbi* 1422, 25 *Quod*
  1426.
- **25** (6 = KJV): 1 *AD* 1430, 2 *quum* 1431, 3 *quum eius* 1434, 4 *scilicet* 1436, 5 *Quum* 1438, 6 *nedum* 1440.
- **26** (14 = KJV): 1 *CVi* 1445, 2 *imbecillum* 1446 (the *2* beside *uas? inquit: imbecillum*), 3 *Cuinam* 1448, 4
  *Cui* 1450, 5 *Quem* 1452, 6 *apud* 1459, 7 *Qui septemtrionem* 1461, 8 *Qui aquam* 1463, 9 *Qui* 1465, 10
  *Terminum* 1467, 11 *quo* 1469, 12 *Cuius* 1471, 13 *Qui suo* 1473, 14 *Atque* 1475. **For versify**: 1738's 1
  takes in KJV 2a (*quemnam tu adiuuas? inquit* = *How hast thou helped him that is without power?*), its 2 is
  KJV 2b (*imbecillum credo defendis*…); same count, back in step at 3. Wikisource numbers the same way.
- **27** (23 = KJV): 1 *TVm* 1480, 2 *per Deum* 1481, 3 *quamdiu* 1485, 4 *nihil* 1487, 5 *Ab-sit* 1488, 6
  *Innocen-tiam* 1491, 7 *Sit* 1494, 8 *Quid* 1497, 9 *Num* 1499, 10 *aut sese* 1501, 11 *Docebo* 1504, 12 *Nam* 1506,
  13 *Hæc* 1509, 14 *quod si* 1512, 15 *Eo-rum* 1514, 16 *Si tantum* 1516, 17 *quod* 1519, 18 *Con-struit* 1521, 19
  *Iacet* 1524, 20 *Eum* 1525, 21 *Au-fert* 1527, 22 *Eum Deus* 1529, 23 *Ille* 1531. 1738's 1 (*TVm sententiam
  persequens Iobus,*) is KJV 1, its 2 opens at *per Deum* (KJV 2 *As God liveth*): in step.
- **28** (to 7): 1 *ESt* 1534, 2 *Ferrum* 1536, 3 *Tene-bris* 1537 (the *3* between *Tene-* and *bris*), 4
  *Deriuan-tur* 1540, 5 *Tellus* 1543, 6 *Sapphiri* 1545, 7 *quam viam* 1547 (the *7* beside the column's last
  line). In step with the KJV.

## Letters lost in the gutter

- **635 col 0**, the fold cuts each line's first letters from 27:2 on, all supplied by the sense and 1750 and written
  whole: 1483 *[r]e*, 1484 *[m]ihi*, 1485 *[q]uamdiu*, 1486 *[na]so*, 1487 *[n]ihil*, 1488 *[li]ngua*, 1489 *[si]t*
  (a trace of *t*), 1490 *[ci]tius*, 1491 *[in]tegritatem*, 1492 *[ti]am*, 1493 *[ne]c*, 1494 *[m]ens*, 1495
  *[m]icorum* (*ini-micorum*), 1496 *[ru]m*, 1497 *Quid* (Q half), 1498 *[la]tori*, 1499 *[ei] Deus* (the whole
  word in the fold; 1750 and Wikisource *quum ei Deus*), 1500 *[e]ius*, 1501 *[ei] contigerint* (likewise). Above
  27:2 partly cut but legible: 1459 *ni*, 1471 *[l]umnæ*, 1472 *[c]uius*, 1474 *[s]ua*, 1475 *guem*, 1476 *rum*,
  1477 *[a]udita*, 1478 *[t]onitru*. Note a's letter and note g's *[t]ineæ* likewise.
- Margin numerals only on 633 col 0 and 634 col 1 (above).

## Misprints and odd forms kept as printed

- **1307 *consumse-rit*** (22:20; 1750 *consumserit*, Wikisource *consumpserit*).
- **1342 *nus-quam*** (23:8; 1750 the same; Wikisource *numquam*).
- **1387 *pignorantur*** (24:9; 1750 the same; Wikisource *pignerantur*); cf. 22:6 *pignoratus* (reader 05).
- **1401 *oculus adspiciat*** (24:15; page clear, zoomed; 1750 and Wikisource *oculis*). Kept; it construes (*ne quis
  se oculus adspiciat*, KJV *No eye shall see me*).
- **1413 *superstite*** (Wikisource *superstitie*). **1316 *fluuiatilia*** (1750 the same; Wikisource *fluuialia*).
- **1447–1448 *lacer-ti*** (26:2 *inualidi lacerti*; 1750 the same; Wikisource *laceras*).
- **1448 *insipien*** at the line's end with **no hyphen** (*insipien / ti*); written as printed.
- **1470 *labefiant*** (26:11; zoomed 3×; 1750 and Wikisource *labefiunt*).
- **1534 *inueni-re*** and **1535 *confletur*** (28:1; 1750 *inuenire … contletur*; Wikisource *inueniret … conflatur*).
- 1461 *septemtrionem*; 1521 *Con-struit* (Wikisource *construunt*; 1750 *Construit*); 1532 *exsibilat*; 1516 *Si
  tantum argenti* (1750 *Si argenti*; the page has *tantum*); 1517 *congesserit* (the doubt's *congesseris*: page
  *t*).
- Commas without a following space, kept: 1346 *abdet,non*, 1351 *deflexi,nec*, 1353 *Sed,ipse* (the note letter *k*
  stands in the space), 1367 *tempora,ita,vt*, 1377 *prædæ,qui-*, 1384 *vuidi,penuria*, 1390 *exprimunt,et*, 1396
  *scant,nec*, 1401 *adspiciat,et*, 1483 *priuauit,per*, 1500 *Deus,quum*, 1520 *iustus,argen-*.
- 1384 *perfugii cau-tes*: no comma (only the note letter q). 1319 *omnipotente*: the *o* a heavier lower-case sort,
  not a capital.
- 1521 *innocens.*: a full stop with a faint speck above (taken as a speck, not a colon).
- Notes: 633 h *inontem* (misprint for *insontem*, clear at 3×); d *tertiam* (the *a* battered); 634 p *alie-/nas*;
  t *surgit* (the *r* faint); 635 a's letter in the fold.
- Spaces before commas, colons, question marks and inside parentheses dropped (*(mihi crede,)*).

## Paragraph indents and drop capitals

No indented line on 633–635 (each column's left edge checked). Drop capitals, each two or three lines deep: 23:1 *ET
Iobus* (+900), 24:1 *CVr* (1366), 25:1 *AD hæc* (1430), 26:1 *CVi Iobus* (1445), 27:1 *TVm* (1480), 28:1 *ESt*
(1534).

**How 1738 sets Job here**: running prose in two justified columns, no verse lines, no indents, as on the earlier
leaves. Each speech opens in the chapter's first line with the speaker and *inquit* or *respondit*, the speech's
first word lower case after a comma or colon (*ET Iobus, etiamnum tristis est oratio mea, inquit, ingrauescit*; *AD
hæc Baldadus Suitha respondit huiusmodi verbis: quum*; *CVi Iobus, quemnam tu adiuuas? inquit: imbecillum*; *TVm
sententiam persequens Iobus, per Deum immortalem, inquit,*). Chapters 24 and 28 open with no speaker (Job
continuing).

## Footnotes (letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| + 633 0 902 | a) ante diluuium. | *mortales* (1297) |
| + 633 0 903 | b) obseruastine quid eis. | *quid* (1300) |
| + 633 0 904 | c) et tamen negas te intell. | *et (me præterit)* (1302) |
| + 633 0 905 | d) Per tertiam personam transtuli, vt postulat sententia, et Græcus habet ac Latinus interpres, quum tamen in Hebræo sit prima. | *fue-rint* (1305) |
| + 633 0 906 | e) tantum auri et Ophiris (id erat aurum præstantissimum) habebis, vt id humi ponas aceruatim. | *humi* (1315) |
| + 633 0 907 | f) tuæ actiones erunt prosperæ. | *tuasque* (1323) |
| + 633 0 908 | g) alicuius innocentia. | *eaque* (1327) |
| + 633 1 900 | h) ostenderem me esse inontem. | *probus* (1340) |
| + 633 1 901 | i) innocentissimus ero. | *aureus* (1348) |
| + 633 1 902 | k) quamuis sim innocens, nihil apud eum efficiam, qui sit immutabilis. | *ipse* (1353) |
| + 633 1 903 | l) qualis fere est eius consuetudo. | *qualia* (1357) |
| + 633 1 904 | m) inter disputandum cum Deo manerem in hac miseria. | *Nec (enim)* (1362) |
| + 634 0 900 | n) impii ferique homines. | *onagri* (1376) |
| + 634 0 901 | o) suos alendos. | *pueros* (1379) |
| + 634 0 902 | p) hoc est, impie, hoc est, alienas. | *im-pii* (1380) |
| + 634 0 903 | q) iaceant in antris. | *cau-tes* (1384) |
| + 634 0 904 | r) messores factoresque suos male vestiunt et pascunt. | *Nudos* (1387) |
| + 634 0 905 | s) et tamen Deum negatis absurde quidquam facere. | *et (Deus)* (1393) |
| + 634 0 906 | t) interdiu dormit, sub noctem, quum adhuc lux est, surgit ad latrocinandum. | *Luce* (1397) |
| + 634 0 907 | u) qui mala facit, odit lucem. | *nesciunt* (1404) |
| 1454 | x) eis insidias struentes. | *ocu-lis* (1421) |
| 1455 | y) cælestia pacate regit. | *præstat* (1433) |
| 1456 | z) inepte facis, qui Deo patrocinere, quasi tuo egeat patrocinio, quum sit potentissimus. | *quemnam* (1445) |
| 1502 | a) cæli, quod est eius solium. | *solii* (1466) |
| + 635 0 900 | b) valentissimum. | *virtutum* (1477) |
| + 635 0 901 | c) diuinitus indutum. | *diuinum* (1486) |
| + 635 0 902 | d) me sontem esse confitear. | *mihi* (1490) |
| + 635 1 900 | e) oracula. | *di-uinitus* (1504) |
| + 635 1 901 | f) ad breue tempus. | *tinearum* (1522) |
| + 635 1 902 | g) scilicet tineæ aut aliarum rerum, quæ sub die sunt. | *cu-stos* (1523) |
| + 635 1 903 | h) sub terra abditas. | *caliginis* (1539) |

The notes run across the full page width; split one per row, each after the column its call stands in, the column's
catchword last. Words broken across the note block's lines joined (*alie-nas*, *pa-scunt*, *po-tentissimus*).
On 634 the vote's OCR'd note lines 1454–1456 are rewritten as x, y, z (col 1's notes) and the rest of the
block (1457–1458) removed; n–u added in col 0.

## G./L./H. marks, asterisks, stray marks

No *G.*, *L.* or *H.* **Asterisks** with no note, taken out: before **CVr** (24:1, 1366), before **Celeres** (24:18,
1407), before **ESt** (28:1, 1534). The vote's other `*`, `^`, `/`, `»`, `'`, `"` marks were footnote letters or
OCR noise.

## Rows lost, added, removed

- **Removed (4)**: 1414 (634's running head), 1443 (*XXVI.* of the CAPVT heading), 1457–1458 (OCR'd footnote lines,
  their notes rewritten in 1454–1456 and the added rows).
- **Rewritten as `%` rows**: notes 1454–1456 (x, y, z), 1502 (a); catchwords 1369 `% Nn eius`, 1453 `% ni`, 1548 `%
  Nn 2 noue-`.
- **Added (29)**: two text lines the OCR lost, 23:1–2 `+ 633 0 900–901` (*ET Iobus, etiamnum tristis est* / *oratio
  mea, inquit, ingra-*); footnotes `+ 633 0 902–908` (a–g), `+ 633 1 900–904` (h–m), `+ 634 0 900–907` (n–u), `+ 635
  0 900–902` (b–d), `+ 635 1 900–903` (e–h).
- No line joined.

## Doubts (`Job1-42.doubts.tsv`, the 31 rows on 633–635), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 633/0/23 | re | te | *te* |
| 633/0/37 | libeat | liberat | *libe-* / *rat* |
| 633/1/47 | ilium | illum | *illum* |
| 633/1/58 | Huc | siue | *siue* |
| 633/1/70 | tetram | retrahi | *retrahi* |
| 633/1/72 | saciar | faciat | *faciat* |
| 633/1/78 | Nee | Nec | *Nec* |
| 633/1/79 | nee | nec | *nec* |
| 634/1/66 | iit | sit | *sit* |
| 635/0/5 | em | quem | *quem* |
| 635/0/7 | tendit | extendit | *extendit* |
| 635/0/8 | per | super | *super* |
| 635/0/11 | elii | solii | *solii* |
| 635/0/18 | ii | Qui | *Qui* |
| 635/0/19 | ne | sua | *sua* |
| 635/0/33 | libi | mihi | *[m]ihi* |
| 635/0/35 | ise | naso | *[na]so* |
| 635/0/37 | Ab | Absit | *Ab-* (line end; *sit* next line) |
| 635/0/38 | his | ius | *ius* |
| 635/0/41 | nee | nec | *nec* |
| 635/0/42 | c | nec | *[ne]c* |
| 635/0/43 | ens | mens | *[m]ens* |
| 635/0/44 | meem | meorum | *meo-* (line end; *rum* next line) |
| 635/0/49 | is | eius | *[e]ius* |
| 635/1/65 | congesseris | congesserit | *congesserit* |
| 635/1/72 | dines | diues | *diues* |
| 635/1/78 | nee | nec | *nec* |
| 635/1/85 | bum | humo | *humo* |
| 635/1/88 | caligini | caliginis | *caliginis* |
| 635/1/90 | e | et | *et* |
| 635/1/93 | quas | quasi | *quasi* |

## Wording doubts (1738 against 1750 / Wikisource, more than spelling)

- **26:11 *labefiant*** (1738) against *labefiunt* (1750, Wikisource): the page clearly *a*.
- **24:15 *oculus*** (1738, the vote) against *oculis* (1750, Wikisource).
- **27:16 *Si tantum argenti congesserit*** (1738, Wikisource) against *Si argenti congesserit* (1750).
- 26:2 *lacerti* (1738, 1750) against Wikisource *laceras*; 27:18 *Construit* (1738, 1750) against Wikisource
  *construunt*; 28:1 *inuenire … confletur* (1738, 1750) against Wikisource *inueniret … conflatur*; 22:17 *et quid
  fecerit* (1738) against Wikisource *quid fecerit* (no *et*). Wikisource's readings are its own; the page reads as I
  have it.

## Omission check

Every verse 22:14–28:7 compared word for word against Wikisource's 1738 transcript (script diff; the differences are
the forms listed above) and read against the KJV/BSB: nothing of the page lost in my reading except the two lines
the OCR lost at 23:1–2, restored. The page lacks nothing the Hebrew has.

## Uncertain (please look)

1. 23:2 and 23:3 have **no margin numerals** on 633; 2 placed at *ingra-uescit* (+901), 3 at *Vtinam* (1331), as
   1750's margin and Wikisource.
2. 23:4 placed at the line start *agerem* (1333; the *4* beside *agerem apud eum caussam, et os*).
3. 24:3's numeral (looks like a battered old-style 3 or a 9); written 3.
4. 635 col 0's letters supplied in the fold (above), especially the whole words *ei* at 1499 and 1501.
5. 1521 *innocens.* (full stop, with a faint speck above, or a colon?).
6. Versification: 26:1–2 (1738's 2 begins at *imbecillum*, KJV 2 at *quemnam tu adiuuas*), as Wikisource numbers it.
   Otherwise in step with the KJV throughout (22:15–30, 23–25, 27, 28:1–7).

## Summary

281 rows written: 252 of the vote's 256 rows in range (1414, 1443, 1457, 1458 removed) plus 29 added rows (2 text
lines, 27 footnotes). 213 of the 252 vote rows changed (verse numbers placed again, the OCR's letters, the call
letters, asterisks and stray marks taken out); 39 unchanged; 4 vote rows rewritten as footnotes and 3 as catchwords.
`\c 23`–`\c 28` checked against the page: all right.

---

# Reader 07: rows 1549–1817 (Job 28:7 *nouerant* – 32:1 *vide-*), leaves 636–638

Read on the whole page images (`1738-page-0636.jpg` … `0638.jpg`), each column cut into seven bands at 1.25–1.4×
with ffmpeg, doubtful letters, stops, margins and the fold at 2–5×, the footnote blocks at 1.4×. The vote's line
labels follow the page except where its OCR ran two columns together (below). Afterwards a word diff of my
verses against Wikisource's Job (a 1738 transcript), and 1750 (`sources/archive/1750/text.txt`, lines ~80570–80900)
read for each difference.

## Leaves and what is on them

- **636** (p. 564; head *564 IOBVS. Cap. 28. 29.*, not in the vote). Col 0: rows 1549–1591 (28:7 *nouerant* –
  28:28) with one line the OCR lost (`+ 636 0 900`), rule, *CAPVT XXIX.* (`\c 29`, 1592) and summary (*Iobus de
  transacta prosperitate. Gratitudo eiusdem in Deum.*; not in the vote). Col 1: rows 1593–1640 (29:1 – 29:23 *Me*),
  catchword *tam-* (1641; no signature). Notes i–p across the page foot (three lines; the vote's row 1642).
- **637** (p. 565; head *Cap. 29. 30. 31. IOBVS. 565*, not in the vote). Col 0: rows 1643–1651 (29:23 *tamquam* –
  29:25), rule, *CAPVT XXX.* (`\c 30`, 1652) and summary (*Iobi querelæ contra hominum acerbitatem, et
  insolentiam, contra Iouæ iram. Mortem cunctos excipere tandem.*; not in the vote), rows 1653–1682 (30:1 – 30:13
  *adoriuntur,*). Col 1: rows 1689–1726 (30:13 *subter* – 30:31), rule, *CAPVT XXXI.* (**the vote's `\c 30` at row
  1727, renumbered `\c 31`**) and summary (*Iobus de propria puritate. Desiderium eiusdem de scriptore suæ
  caussæ.*; not in the vote), rows 1728–1730 (31:1–2 *Nam quæ me sors et*), signature and catchword *Nn 3 … con-*
  (1731). Notes q–e across the page foot (six lines; the vote's rows 1683–1688).
- **638** (p. 566; the head cut off in the scan). Col 0: rows 1732–1773 (31:2 *conditio* – 31:24 *Non in auro
  spem*), with five lines the OCR ran into col 1. Col 1: rows 1774–1810 (31:24 *mihi collocaui* – 31:40 and
  *Hactenus Iobi sermo.*), rule, *CAPVT XXXII.* (`\c 32`, 1811) and summary (*In alios amicos Elius, quod inepti
  sint. Iouanum spiritum prudentem facere, non ætatem.*; the vote's rows 1812–1813 *louanttm … aetatem.*,
  **removed**), rows 1814–1816 (32:1 *HIc* – *vide-*), catchword *retur:* (1817; set flush right under the last
  line; leaf 639 begins *retur: indignatus*). Notes f–p across the page foot (four lines; not in the vote).

Signature: *Nn 3* (637), kept in the catchword row. **Chapter rows**: `\c 29` (1592), `\c 30` (1652), `\c 32` (1811)
stand where the page's *CAPVT* stands; **`\c 31` is the vote's row 1727 (`\c 30`) renumbered**, where the page prints
*CAPVT XXXI.* (637 col 1). None moved; no row added for it.

## Verse numbers

Margins: col 0 on the left, col 1 on the right. Legible on 636 col 0, 637 col 1 and 638 (both columns); on 636
col 1 in the gutter (fragments, sequence clear); on 637 col 0 in the fold (fragments of 29:24–25 and 30:4–13 only).
None misprinted. The vote's numbers were wrong nearly throughout; all placed again. Each numeral stands beside the
line holding the verse's start; the start placed at the stop and wider space in that line.

- **28** (from 8): 8 *neque trucium* 1550, 9 *Cautibus* 1552, 10 *exscindunt* 1554, 11 *Ex lacrima* 1556, 12 *Sed
  sapientia* 1557, 13 *Nescit* 1559, 14 *Eam negat* 1561, 15 *Ea non* 1563, 16 *Non auro* 1565, 17 *Non eam aurum*
  1567, 18 *Ramot* 1569, 19 *Non eam to-pazius* 1571, 20 *Vnde* 1574, 21 *Ea vero* 1576, 22 *Pluto* 1578, 23 *qua*
  1579, 24 *vtpote* 1581, 25 *is qui* 1583, 26 *qui et* 1585, 27 *Is eam* 1587, 28 *hominique* 1589. 28 verses =
  KJV, in step.
- **29**: 1 *HAec* 1593, 2 *o si* 1594, 3 *quum caput* 1597, 4 *qualis* 1600, 5 *quum adhuc* 1602, 6 *Quum quidem*
  1604, 7 *Quum in curiam* 1607, 8 *videntes* 1609, 9 *Principes* 1611, 10 *Latebat* 1613, 11 *quippe* 1614, 12
  *Nam* 1617, 13 *Mihi gratias* 1619, 14 *Indutus* 1621, 15 *Eram* 1623, 16 *Ego* 1625, 17 *et iniquo-rum* 1627, 18
  *Itaque* 1630, 19 *Mea radix* 1633, 20 *Mihi et honos* 1635, 21 *Me audientes* 1637, 22 *nec* 1639, 23 *Me* 1640,
  24 *Si quando* 1645, 25 *Si cum* 1647. 25 verses = KJV, in step.
- **30**: 1 *AT* 1653, 2 *nihil* 1657, 3 *Qui* 1659, 4 *carpentes* 1661, 5 *Pellebantur* 1663, 6 *itaque* 1665, 7
  *inter* 1667, 8 *At nunc* 1670, 9 *Me abominantes* 1672, 10 *Quoniam* 1674, 11 *adolescentes* 1675, 12 *Impediunt*
  1679, 13 *Me ceu* 1681, 14 *Versi* 1689, 15 *Itaque* 1693, 16 *No-ctu* 1694, 17 *Tanta* 1697, 18 *vt mea* 1698, 19
  *Ad te* 1701, 20 *Me sublatum* 1705, 21 *Sed fu-turum* 1706, 22 *Et certe* 1709, 23 *carebuntque* 1710, 24
  *Equidem* 1712, 25 *pauperum* 1713, 26 *Sed quum* 1714, 27 *in-testina* 1716, 28 *Ater* 1719, 29 *Germanus* 1721,
  30 *Mihi præ* 1722, 31 *mea cithara* 1724. 31 verses as the KJV, **but numbered differently from 7 to 25**
  (Wikisource and 1750 number as 1738): 1738's 7 (*inter virgulta … mortalium infimi*) = KJV 7–8; 1738 8–17 = KJV
  9–18a (one behind: 8 *At nunc* = KJV 9, 13 *Me ceu* = KJV 14, 17 *Tanta me vis* = KJV 18a); 1738 18 (*vt mea vestis
  … puluis*) = KJV 18b–19; 19 (*Ad te si queror … aduersaris*) = KJV 20–21; 20 = KJV 22; 21 = KJV 23; 22 *Et certe* +
  23 *carebuntque* = KJV 24; 24 *Equidem* + 25 *pauperum* = KJV 25; in step from 26. **For versify.**
- **31**: 1 *PActionem* 1728, 2 *Nam* 1730, 3 *Nimirum per-nicies* 1733, 4 *Nimirum vi-det* 1735, 5 *Si me* 1737, 6
  *ponderet* 1739, 7 *Si gressu* 1741, 8 *quod* 1744, 9 *Si mentem* 1746, 10 *molat* 1748, 11 *Est enim* 1750, 12
  *est,inquam* 1751, 13 *Si serui* 1754, 14 *ecquid* 1756, 15 *Quum idem* 1758, 16 *Si te-nuibus* 1760, 17
  *me-umque* 1761, 18 *ac non mecum* (`+ 638 0 902`), 19 *si vidi* 1762, 20 *si non* 1764, 21 *si attuli* 1766, 22
  *excidat* 1768, 23 *Nam mihi* 1771, 24 *Non in auro* 1773, 25 *Non sum lætatus* 1775, 26 *Si* 1777, 27 *non sum*
  1779, 28 *Nam* 1781, 29 *Non sum* 1784, 30 *neque commisi* 1786, 31 *quamuis* 1788, 32 *Foris* 1790, 33 *Non
  celaui* 1792, 34 *quod turbæ* 1795, 35 *Vtinam* 1798, 36 *næ ego* 1802, 37 *illi* 1803, 38 *Si de me* 1805, 39 *si
  vires* 1807, 40 *pro tritico* 1808. 40 verses = KJV, in step.
- **32**: 1 *HIc* 1814 (the *1* beside the first line).

## Letters lost in the gutter

- **637 col 0**, the fold cuts each line's first letter from 30:1 on; supplied by the sense and 1750 and written
  whole: 1656 *[m]eis*, 1657 *[n]ihil*, 1658 *[d]igens*, 1659 *[t]is*, 1660 *[l]oca*, 1661 *[t]iaque*, 1662
  *[p]ud*, 1663 *[r]adicibus*, 1664 *[e] medio* (the whole word *e* in the fold; 1750 and Wikisource *e medio*), 1665
  *[c]lamitabatur*, 1666 *[t]ium*, 1667 *[l]orum*, 1668 *[v]irgulta*, 1669 *[c]ontrahentes*, 1670 *[i]nglorii*,
  1671 *[n]unc*, 1672 *[M]e*, 1674 *[ti]nent*, 1676 *[a]biecto*, 1677 *[te]s*, 1678 *[fa]ciunt*, 1679 *[t]ur*, 1680
  *[la]tis*, 1682 *[p]er*. 1673 *nec* and 1675 *neruo* only grazed. The column's margin numerals likewise.
- On 636 col 1 only the margin numerals are in the gutter; text whole elsewhere.

## Misprints and odd forms kept as printed

- **1610 *abdebant*** (29:8; 1750 and Wikisource *addebant*): the page clear, and note n (*auctoritate et
  grauitate mea territi*) fits *abdebant*; KJV *hid themselves*.
- **1647 *deiiciebant*** (29:24; clear at 3×; 1750 *dejiciebant*).
- **1671 *fabula sum,*** (30:8 ends with a comma; 1750 and Wikisource a full stop).
- **1723 *nigrat et*** with no comma (1750, Wikisource *nigrat, et*).
- **1692 *persequuntur,***: the stop after it looks like a comma (has a tail), though *Itaque* follows with a capital;
  1750 a full stop. Written as a comma; see Uncertain.
- 1669 *insani* (1750 the same; Wikisource *infami*); 1656 *meis pecuariis* (Wikisource lacks *meis*; 1750 has it);
  1787–1788 *illius / vt vitæ imprecarer* (1750 the same; Wikisource no *vt*); 1694 *inuasere* (1750 the same;
  Wikisource *inuaserunt*); 1745–1746 *eradi-centur* (1750 the same; Wikisource *eradicarentur*); 1775 *lætatus*
  (Wikisource *lactatus*); 1802 *eum* (Wikisource *cum*); 1580 *sit adeunda* (Wikisource *fit*); 1621 *mentes* (1750
  the same; Wikisource *gentes*); 1567 *murrha*; 1549–1550 *ad-spexerat*; 1553 *adferunt*; 1554 *exscindunt*; 1627
  *caussas*; 1631 *exspiraturum*; 1675 *adflixit*.
- Lower case kept: 1565 *ophireo*, 1569 *gabis*, 1572 *æthiopicus*, 1603 *omnipotens*, 1716 *caligo. in-testina*.
  1709 *creet, Et* (comma, then capital).
- Commas without a following space, kept: 1566 *pretioso,non*, 1595 *essem,quo*, 1664 *medio,et*, 1675
  *neruo,me*, 1692 *peruadens,persequuntur*, 1751 *est,inquam*, 1759 *ventre,idem*, 1803 *rem,eo*.
- Words set tight, space written: 1583 *cælo est*, 1771 *fuit a*, 1773 *nihil possem*, 1775 *duciam statui*, 1785
  *nec exsultaui*.
- Damaged sorts written as meant: 1593 *HAec* (the *e* battered like *c*); 1586 *fulgentibus* (broken *i*); 1659
  *egestate* (first *e* battered like *c*); 1674 *Quoniam* (broken *i*); 1698 *circumcingit* (its first *c* a raised
  sort); 1690 *præstantiam* (*æ* battered); note c *quam* printed *q am* (the *u* uninked).
- 1712 *quorum e-*: the hyphen very faint (a speck); 1713 a printed spacing bar before *dura*, left out.
- Stops: 1552 *leones.*, 1563 *se esse.*, 1741 *meam.* (each faint, written); 1561 *inuenitur* with **no stop**
  before *Eam* (only a speck well to the right; 1750 *inuenitur.*); 1589 *gauit,*, 1609 *parabam,*, 1615 *me,*
  (faint commas); 1637 *gescebat* with no stop; 1782 *est;* (semicolon, zoomed); 1705 *et,*.
- Notes: p's full stop set low under *dominis*; 636 i *puto* faint.
- Spaces before commas, colons, semicolons and question marks dropped.

## Paragraph indents and drop capitals

No indented line on 636–638 (each column's left edge checked; 637 col 0's edge in the fold, but every line there
loses about one letter alike). Drop capitals, two or three lines deep: 29:1 *HAec* (1593), 30:1 *AT* (1653), 31:1
*PActionem* (1728), 32:1 *HIc* (1814).

**How 1738 sets Job here**: running prose in two justified columns, no verse lines, no indents, as on the earlier
leaves. Chapter 29 opens with the narrator (*HAec fatus Iobus, sententiis vti perrexit in hunc modum: o si eo
statu essem*, the speech's first word lower case after the colon); 30 and 31 open straight into Job's speech (*AT
nunc*, *PActionem*); 31 closes with the narrator's *Hactenus Iobi sermo.* on its own line (1810, flush left after
verse 40); 32 opens in narrative (*HIc quum tres illi viri*).

## Footnotes (letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| + 636 0 901 | i) puto gemmas. | *Ramot* (1569) |
| + 636 0 902 | k) cum ea conferenda. | *gabis* (1569) |
| + 636 0 903 | l) eam sibi tantum auditione notam esse. | *se* (1578) |
| 1642 | m) butyro et oleo circumfluebam. | *mea* (1605) |
| + 636 1 900 | n) auctoritate et grauitate mea territi. | *abdebant* (1610) |
| + 636 1 901 | o) quibus fiebat iniuria. | *et* (Nam et, 1617) |
| + 636 1 902 | p) alienas. | *nihil* (1626) |
| 1683 | q) scilicet me ludere sed seria agere, nec mihi ideo minorem tribuebant auctoritatem. | *non* (credebant, 1646) |
| 1684 | r) hoc est, me contumeliosissime tractant. | **call not found** (in the fold? perhaps by *Me abominantes* 1672) |
| 1685 | s) scilicet arcus sui. | **call not found** (in the fold? most likely by *neruo* 1675) |
| 1686 | t) verecundia. | *freno* (1676) |
| + 637 1 900 | u) morbi. | *vis* (1697) |
| + 637 1 901 | x) vndique. | *tamquam* (1697) |
| + 637 1 902 | y) adficiatur et putrescat. | *tentetur* (1699) |
| + 637 1 903 | z) Deo. | *illo* (1699) |
| + 637 1 904 | a) non queror. | *sin* (1702) |
| + 637 1 905 | b) cernis et adfligi sustines. | *contem-plaris* (1702) |
| + 637 1 906 | c) effecisti, vt non magis obniti aut proficere valeam, quam si in aere penderem, vbi nullum solidum esset solum. | *Me* (sublatum, 1705) |
| + 637 1 907 | d) non æstu solis atratus, sed luctu. | *Ater* (1719) |
| + 637 1 908 | e) vociferor vt. | *Germanus* (1721) |
| + 638 0 905 | f) cupidus fui. | *oculos* (1742) |
| + 638 0 906 | g) feci, vt plorarent. | *viduarum* (1761) |
| + 638 1 902 | h) admirabundus et tacitus solem adorarem. | *ore* (1780) |
| + 638 1 903 | i) eam perdere ac deuorare ardent. | *illius* (1789) |
| + 638 1 904 | k) quasi mihi male conscius essem. | *quod* (1795) |
| + 638 1 905 | l) vobis disputationem scribentibus. | *codi-cem* (1800) |
| + 638 1 906 | m) omnem meam vitam. | *meorum* (+ 638 1 900) |
| + 638 1 907 | n) præclare, non timide. | *principaliter* (1804) |
| + 638 1 908 | o) male parta est. | *de me* (1805) |
| + 638 1 909 | p) non emta a me occupaui inuitis dominis. | *vires* (1807) |

The notes run across the full page width; split one per row, each after the column its call stands in, the
column's catchword last. Words broken across the note block's lines joined (*auctori-tatem*, *vere-cundia*,
*qui-bus*, *adora-rem*; *præclare, / non timide*). The vote's OCR'd note rows rewritten: 1642 as m, 1683–1686 as
q–t; 1687–1688 (the rest of 637's block) removed, their notes added in col 1.

## G./L./H. marks, asterisks, stray marks

No *G.*, *L.* or *H.* **Asterisks** with no note, taken out: before **Ex lacrima** (28:11, 1556), before **qualis**
(29:4, 1600), before **mea quidem** (31:35, 1799). The vote's other `*`, `^`, `'`, `«`, `»`, `/` marks were footnote
letters or OCR noise. A spacing bar before *dura* (1713) left out.

## Rows lost, added, removed, rewritten

- **The OCR ran columns together** on 636 and 638, putting one column's line into the other's row:
  - 636: col 0's line *tantur fluuios, et abdita proferunt* had gone into col 1's row 1601, and *Sed sapientia vnde
    in-* into row 1602; 1557 (*amlucem*) rewritten *in lucem. Sed sapientia vnde in-*; the lost line added as
    `+ 636 0 900`; 1601–1602 rewritten as col 1's own lines.
  - 638: col 0's lines 30 and 32–35 (*nuibus, quæ cuperent, negaui, aut* / *umque cibum … ita vt* / *non comederent
    … ac* / *non mecum adoleuit misericordia,* / *eamque ex vtero meæ matris eduxi;*) had gone into col 1's rows
    1803–1807, and col 1's lines 31 and 36 (*meorum passuum numerum ex-*, *comedi, aut eius dominorum ani-*) into col
    0's rows 1761–1762. Each row kept for the column and line it is labelled with (1761 *viduarum …*, 1762 *si vidi
    …*; 1803–1807 col 1's lines); the others added: `+ 638 0 900` (line 30), `+ 638 0 901–904` (lines 32–35), `+ 638
    1 900` (*meorum*), `+ 638 1 901` (*comedi, aut*).
- **Removed (4)**: 1687–1688 (OCR'd footnote lines, their notes added in col 1), 1812–1813 (chapter 32's summary).
- **Rewritten as `%` rows**: notes 1642 (m), 1683–1686 (q–t); catchwords 1641 `% tam-`, 1731 `% Nn 3 con-`, 1817
  `% retur:` (the vote had it as text; it is the catchword, flush right, and leaf 639 begins *retur:*).
- **`\c` corrected**: 1727 `\c 30` → `\c 31`.
- **Added (33)**: text lines `+ 636 0 900`, `+ 638 0 900–904`, `+ 638 1 900–901` (8); footnotes `+ 636 0 901–903`
  (i–l), `+ 636 1 900–902` (n–p), `+ 637 1 900–908` (u–e), `+ 638 0 905–906` (f, g), `+ 638 1 902–909` (h–p) (25).

## Doubts (`Job1-42.doubts.tsv`, the 28 rows on 636–638), each read on the page

| Place | Vote | Others | Page |
|---|---|---|---|
| 636/0/27 | netas | negat | *negat* |
| 636/0/28 | fit | se | *se* |
| 636/0/28 | fea | Ea | *Ea* |
| 636/0/32 | tam | eam | *eam* |
| 636/0/35 | geminas | gemmas | *gemmas* |
| 636/1/9 | illitis | illius | *illius* |
| 636/1/64 | elei | olei | *olei* |
| 636/1/69 | ea | a | *a* |
| 636/1/97 | nee | nec | *nec* |
| 637/0/30 | terras | terræ | *terræ* |
| 637/0/37 | ec | nec | *nec* (n grazed by the fold) |
| 637/0/46 | er | per | *[p]er* |
| 637/1/48 | ter | terrores | *ter-* / *rores* |
| 637/1/50 | que | salutemque | *salutem-* / *que* |
| 637/1/53 | tae | me | *me* |
| 637/1/55 | line | sine | *sine* |
| 637/1/58 | tum | lutum | *lutum* |
| 637/1/59 | im | sim | *sim* |
| 637/1/63 | tu | tuæ | *tuæ* |
| 637/1/78 | nee | nec | *nec* |
| 637/1/79 | eam | cœtu | *cœtu* |
| 637/1/83 | iustum | luctum | *luctum* |
| 637/1/91 | the | me | *me* |
| 638/0/5 | mees | meos | *meos* |
| 638/0/13 | eis | meis | *meis* |
| 638/0/19 | st | Est | *Est* |
| 638/0/21 | internum | interitum | *interitum* |
| 638/1/58 | uæ | næ | *næ* |

## Wording doubts (1738 against 1750 / Wikisource, more than spelling)

- **29:8 *abdebant*** (1738) against *addebant* (1750, Wikisource): page clear, and note n fits *abdebant*.
- **30:8 *fabula sum,*** and **30:30 *nigrat et*** (punctuation only; 1750 *sum.*, *nigrat, et*).
- 30:7 *insani* (1738, 1750) against Wikisource *infami*; 30:1 *meis pecuariis* (1738, 1750) against Wikisource
  *pecuariis*; 31:30 *illius vt vitæ* (1738, 1750) against Wikisource *illius vitae*; 31:36 *eum* against
  Wikisource *cum*; 29:13 *mentes* (1738, 1750) against Wikisource *gentes*; 28:23 *sit* against Wikisource *fit*;
  30:15 *inuasere* (1738, 1750) against Wikisource *inuaserunt*; 31:8 *eradicentur* (1738, 1750) against Wikisource
  *eradicarentur*; 31:25 *lætatus* against Wikisource *lactatus*. Wikisource's readings are its own; the page reads
  as I have it.

## Omission check

Every verse 28:7–32:1 compared word for word against Wikisource's 1738 transcript (script diff; the differences
are only the forms listed above) and read against the KJV/BSB: nothing of the page lost in my reading once the six
displaced or lost col 0 lines (636: 1; 638: 5) and two col 1 lines (638) were restored. The page lacks nothing the
Hebrew has.

## Uncertain (please look)

1. 637 notes r and s: their calls not visible; probably in the fold (s by *neruo* 1675, r perhaps by *Me
   abominantes* 1672 or elsewhere in 30:9–10). Notes written in col 0 in letter order.
2. 1692 *persequuntur,*: comma or full stop (capital *Itaque* follows)?
3. 1561 *inuenitur* (no stop?) and 1741 *meam.* (faint stop).
4. 637 col 0 letters supplied in the fold (above), especially the whole word *e* at 1664 and *[ti]nent* 1674.
5. 1647 *deiiciebant* (double i, as printed?).
6. 1712 *quorum e-* (faint hyphen).
7. Versification: 30:7–25 (above) differs from the KJV in numbering (same count of 31); 28, 29, 31 in step.
8. 1817 *retur:* taken as the catchword, not a text line (flush right; 639's first line repeats it).

## Summary

298 rows written: 265 of the vote's 269 rows in range (1687, 1688, 1812, 1813 removed) plus 33 added rows (8 text
lines, 25 footnotes). 235 of the 265 vote rows changed (verse numbers placed again, the OCR's letters, the call
letters, asterisks and stray marks taken out, the run-together lines separated); 30 unchanged; 5 vote rows rewritten
as footnotes and 3 as catchwords. `\c 29`, `\c 30`, `\c 32` checked against the page: right; the vote's second `\c 30`
(1727) renumbered `\c 31`.

---

# Reader 08: leaves 639–641 (rows 1818–2080; Job 32:1 *retur:* – 36:6 *vel*)

Leaf 639 first (read in the first sitting), then 640–641. Same method on 640–641: each column in bands at 1.4×, doubtful stops and letters at 3–4×, the note blocks at 1.5×.

Read on `1738-page-0639.jpg` (p. 567; head *Cap. 32. 33. IOBVS. 567*, not in the vote), each column in five or six
bands at 1.4×, doubtful words and stops at 4×, the note block at 1.6×. The vote's column and line labels follow the
page (no lines run across columns on this leaf).

## Leaf 639 and what is on it

- Col 0: rows 1818–1864 (32:1 *retur:* – 32:20 *Lo-*). Notes q–s across the page foot (three and a half lines; the
  vote's rows 1866–1869).
- Col 1: rows 1870–1875 (32:20 *quar* – 32:22), rule, *CAPVT XXXIII.* (`\c 33`, 1876, right) and summary (*Iobi
  peccata per Elium detecta. Non disceptandum cum Ioua, neque ipsius opera curiosius indaganda.*; not in the vote),
  rows 1877–1911 (33:1 *CEterum* – 33:18 *ne per tela*), signature *Nn 4* and catchword *trans-* (1912).

## Verse numbers

Margins legible throughout (col 0 left, col 1 right); none misprinted. The vote's numbers wrong nearly throughout;
all placed again.

- **32** (from 2): 2 *indignatus* 1818, 3 *tum* 1823, 4 *Susti-nuerat* 1825, 5 *Sed quum* 1828, 6 *Ego* 1832, 7
  *Cogita-bam* 1835, 8 *Verum* 1838, 9 *Non sapiunt* 1840, 10 *Quapropter* 1842, 11 *Equidem* 1844, 12 *Sed dum*
  1847, 13 *ne forte* 1849, 14 *Nec ipse* 1852, 15 *Territi* 1854, 16 *Et quia* 1856, 17 *contradicam* 1859, 18 *Nam*
  1861, 19 *Me-um* 1862, 20 *Lo-quar* 1864, 21 *Neque vero* 1871, 22 *alioqui* 1874. 22 verses = KJV, in step.
- **33** (to 17): 1 *CEterum* 1877, 2 *En ego* 1879, 3 *Mea mens* 1881, 4 *Me omnipotentis* 1883, 5 *Si potes* 1885,
  6 *Ecce* 1887, 7 *neque te* 1889, 8 *Dixisti* 1891, 9 *licet* 1893, 10 *et te* 1895, 11 *Iniuste* 1898, 12 *Nam*
  1900, 13 *Siquidem* 1903, 14 *Per nocturni* 1904, 15 *tum eis* 1906, 16 *vt homini* 1908, 17 *Eius animam* 1910.
  **Numbered differently from the KJV from 9: 1738 is one verse behind from 13 to 30, in step only at 33 (table at the end)**: 1738's 9 (*licet a peccato … eum
  occasiones inuenisse contra te*) = KJV 9–10a; 10 (*et te pro hoste habere … vias omnes*) = KJV 10b–11; 11
  (*Iniuste tu quidem istud, vt tibi contradicam*) = KJV 12a; 12 (*Nam si maior est homine Deus; cur cum eo
  contendis … reddat?*) = KJV 12b–13; 13 *Siquidem semel locutus* = KJV 14. **For versify.** (Wikisource divides the same way.)

## Misprints and odd forms kept as printed

- **1829 *ilios*** (32:5; doubt, others *illos*): at 4× the second letter tall, the third short and dotted like an
  *i*; kept as printed, a misprint for *illos*.
- 1820 *ramia* lower case (*ex cognatione ramia*).
- Commas with no space after: 1827 *bum,quod*, 1870 *quar,vt*.
- Set tight, space written: 1819 *ex cognatione*; 1880 *loquitur in meo palato*, 1884 *Dei
  spiritus* (a blot on *spiritus*).
- **1881 *lingua,*** and **1864 *noui,***: each stop has a tail at 4× (comma), though a capital follows (*Mea*,
  *Loquar*); written as commas.
- 1889 *te* printed with a battered *e* (looks *tc*); 1825 *damnarent* with a broken *r*: written as meant.
- 1884 *adflatusque* (the vote *afflatusque*); 1905–1906 *ster-tunt* (the vote *stet-erunt*).
- Spaces before commas, colons, semicolons, question marks dropped.

## Paragraph indents and drop capitals

No indented line on 639 (both left edges checked). Drop capital: 33:1 *CEterum* (1877, three lines deep; 1877–1879
set in beside it). Job here as before: running prose, two justified columns, no verse lines. Chapter 33 opens
straight into Elihu's speech.

## Footnotes (letters taken out of the text)

| Row | Note | Hangs on |
|---|---|---|
| 1866 | q) vos. | *sapiunt* (call before *magi-stri*, 1840) |
| 1867 | r) neque vero est quod dicatis, vos ideo ei non contradicere, quod satis iam a Deo prematur malis, ne sit insuper oratione vestra vexandus. Immo ideo non refellitis, quia estis indocti. | *ne* (forte, 1849) |
| + 639 1 900 | s) homo sum vt et tu, ne tibi cum Deo impar certamen esse conqueraris. | *Me* (omnipotentis, 1883) |

Notes run across the page; split one per row, after the column of their call. r's lines joined (*Immo ideo / non
refellitis*).

## G./L./H. marks, asterisks

No *G.*, *L.*, *H.* **Asterisk** with no note, taken out: after **Nam** (33:12, 1900). The vote's `/`, `'`, `«`, `*`
elsewhere were note calls or noise.

## Rows removed, added, rewritten

- **Removed (3)**: 1865 (`Nn`, the signature, which stands under col 1: put into 1912's `%` row as *Nn 4 trans-*),
  1868–1869 (the rest of the OCR'd note block; r completed in 1867, s added in col 1).
- **Rewritten as `%` rows**: 1866 (q), 1867 (r), 1912 `% Nn 4 trans-` (the vote *4 tra-*).
- **Added (1)**: `+ 639 1 900` (note s).
- **`\c 33`** (1876) checked: stands where the page prints *CAPVT XXXIII.*
- Vote line errors fixed: 1856–1857 *exspectabam- / 6tabam* → *vt exspe-* / *ctabam,*; 1819–1820 *ex / i ramia* →
  *ex cognatione / ramia*.

## Doubts (`Job1-42.doubts.tsv`, the 8 rows on 639)

| Place | Vote | Others | Page |
|---|---|---|---|
| 639/0/15 | ilios | illos | *ilios* (misprint, kept) |
| 639/0/17 | sie | sic | *sic* |
| 639/0/39 | nee | nec | *nec* |
| 639/0/42 | sie | sic | *sic* |
| 639/1/53 | nee | nec | *nec* |
| 639/1/61 | lobe | Iobe | *Iobe* |
| 639/1/76 | ure | me | *me* |
| 639/1/94 | vtramque | vitamque | *vitamque* |

## Omission check

Each verse read against the KJV/BSB: nothing lost; every clause of 32:1b–22 and 33:1–18a present. Afterwards (second sitting) the whole range was compared word for word with Wikisource by
script: its verse division agrees with every margin number placed on 639, including 33:9–13; the differences are
spelling, *ilios* (1829) and two Wikisource slips checked again on the page: 32:14 *in me* (page, 4×; Wikisource *in
medio*), 33:6 *sicuti* (Wikisource *sicut*).

## Uncertain (please look)

1. 1829 *ilios* (misprint or a damaged *l*?).
2. 1881 *lingua,* and 1864 *noui,*: comma or full stop before a capital?
3. Note s's call before *Me* (33:4) though its sense (*homo sum vt et tu*) suits 33:6 *ex luto fictus*: the call
   as printed.
4. 33:9–12 versification (above).

## Summary for leaf 639

93 rows written: 92 of the vote's 95 rows in range (1865, 1868, 1869 removed) plus 1 added (note s). Nearly all
changed from the vote (verse numbers placed again, the OCR's letters, note calls and the asterisk taken out); 3 rows
rewritten as notes and 1 as the signature/catchword.


## Leaf 640 col 0 (p. 568; head *568 IOBVS. Cap. 33. 34.*, not in the vote)

Rows 1913–1952: 33:17 end *transeat* – 34:3 *Nam auris est,*; rule, *CAPVT XXXIIII.* and summary (*Elius
argumentatur iniquum non esse iudicem Iouam. Amicus in Iobum, quod merito vexetur. Regna mutari, Ioua nutu. Eodem
volente malum esse magistratum.*; not in the vote) before 1949. `\c 34` (1948) checked. Drop capital *TVm* (1949–1951
beside it). No indent. Notes t–b (col 0's calls) added as `+ 640 0 900–906`; c–g follow col 1.

- **33 numbering** (margin 18–33 on this column): 18 *Quum vehementi* 1913, 19 *animo et* 1915, 20 *et carne* 1918,
  21 *adeo vt* 1920, 22 *si quis* 1921, 23 *Deus eius* 1924, 24 *Fit eius* 1927, 25 *Exoratus* 1929, 26 *Et ille*
  1932, 27 *se improbe* 1934, 28 *Hoc prorsus* 1938, 29 *eius animam* 1940 (numeral beside *us,*; wide space after),
  30 *Attende* 1942, 31 *si sup-petit* 1943, 32 *lo-quere* 1944, 33 *sin minus* 1946 (numeral beside *esse cupio:*,
  wide space before *sin*). So 1738's 17–30 = KJV 18–31, 1738's 31 = KJV 32a (*si suppetit oratio, responde mihi*),
  32 = KJV 32b (*loquere: nam … esse cupio*), 33 = KJV 33. 1738 has 33 verses in ch. 33, as the KJV.
- **34** 1 *TVm* 1949, 2 *audite* 1950, 3 *Nam auris* 1952 (margin 1, 2 beside the drop-capital lines, 3 beside 1952).
- Printed æ kept where 1738 has it (the vote had *ae*): 1929 *scentiæ*, 1934 *æquum*, 1937 *vitæ*, 1939 *sæpe*.
- No space after comma: 1935 *fecisse,illum*, 1937 *tum,vindicauerit*. Set tight, space written: 1922 *vnus ex*.
- 1913: the vote's *nseat. Cum* is *transeat. Quum* on the page. 1928 *reuersum* (blot on *e*). 1940 *De-/us,*.
- 1945 *insontem* has no stop (the vote *insontem.*). 1942 *audi*, 1944 *mihi*: the dot sits right of the stem, no
  accent (4×).
- Calls taken out: t *si quis* (1921), u *suum* (1923), x *sese* (1926), y *eius* (1930), z *hominique* (1931), a
  *homines* (1932), b *par* (1935).
- Removed vote noise in 1949–1952 (`1`, `% I`, `-*-`, `I`: the drop-capital and margin read as text).
- Doubts on this column: 640/0/7 *adpetitu* (page *adpetitu*), 640/0/24 *ilium* → *illum*, 640/0/30 *sarpe* →
  *sæpe*, 640/0/33 *lobe* → *Iobe*.


## Leaf 640 col 1

Rows 1953–1998: 34:3 *orationem probare* – 34:24 *Non enim hoc*, catchword *iam* (1998, rewritten `% iam`; 641
opens *iam homini*). No signature on 640. No indent. Notes c–g (col 1's calls) added as `+ 640 1 907–911`.

- **34 numbering** (margin, right): 4 *Agamus* 1954, 5 *Dicit Iobus* 1956, 6 *se telis* 1958 (wide space before),
  7 *Quis homo* 1960, 8 *et maleficis* 1962, 9 *et tamen* 1964, 10 *Quare* 1966, 11 *quin homi-nes* 1968, 12 *Certe*
  1971, 13 *Qui homini* 1973, 14 *Idem si* 1975, 15 *exspirarent* 1977, 16 *Quod si* 1979, 17 *Fierine* 1981, 18
  *Tune* 1983, 19 *Qui reges* 1984, 20 *nec* 1987 (wide space before; lower case), 21 *Repente* 1990, 22 *Habet*
  1993, 23 *Nullæ* 1995, 24 *Non enim* 1997. 1–18 = KJV. **From 19 out of step**: 1738's 19 (*Qui reges nebulones …
  principalium personarum rationem*) = KJV 18–19a; 20 (*nec locupletem … manuum opus*) = KJV 19b; 21–24 = KJV 20–23.
  Wikisource's numbering (a 1738 transcript) agrees with the margin here.
- 1969 *remuneratur* and 1970–1971 *ad-/ficit* (indicative after *quin*, where the sense wants *remuneretur*,
  *adficiat*): as printed, and 1750 has the same (*remuneratur … ad-/ficit.*); Wikisource *remuneretur … afficiat*.
- 1971 *ficit,* before *Certe*: a comma (tail at 3×). 1966 *Quare,viri* (no space after the comma; the vote
  *Quare.vlri*). 1980 *nii:* (colon, lower dot faint). 1966 *tendat.* full stop.
- Calls taken out: c *bonum* (1956, call at line start), d *dicit* (1964), e *Qui* (1973), f *Repente* (1990), g
  *nulla* (1992). **Asterisk** with no note, taken out: before *Fierine* (34:17, 1981).
- Printed æ: 1955 *æquo*, 1959 *sæuiter*, 1962 *præbens*, 1982 *quæ*, 1995–1996 *Nullæ / tenebræ*.
- The vote's garbles fixed: 1959 *fruiter* → *sæuiter*; 1969–1971 *v / diunumertcuiusque … af-/ficiat,* → *vt /
  dignum est cuiusque … ad-/ficit,*; 1972–1973 *omn / #9 potens e Q^ii* → *omni-/potens. Qui*; 1981 *Fkrinepoteft*
  → *Fierine potest*; 1984 *fontemdamnabis.''* → *sontem damnabis?*; 1991–1992 *nodtecommoti … tollunt utque* →
  *nocte commoti … tollunturque*.
- Doubt 640/1/88 *adpellat* (page *adpellat*).


## Leaf 641 col 0 (p. 569; head *Cap. 34. 35. 36. IOBVS. 569*, not in the vote)

Rows 1999–2040: 34:24 *iam homini* – 35:5 *Suspice et intuere*; rule, *CAPVT XXXV.* (`\c 35`, 2032, checked) and
summary (*Improbitas non Deo, sed improbo damnosa: itidem pietas.*). **Removed 2033** (`#1 itidem picta*.`, the
summary's last line). **Added `+ 641 0 900`** *DEinde disserere pergens Elius,* (35:1, the drop-capital line, lost by
the vote). Drop capital *DEinde* (900, 2034–2035 beside it). No indent. Notes h–n (col 0's calls) added as `+ 641 0
901–906`. The vote's 2011 joined a col-1 line to this one (*… audiret, /> noctu cantare dat , qninosetbe-il*): split,
the col-1 part added in col 1.

- **Margin numbers cut in the gutter** (a strip of the facing page overlaps): only the units digit shows for 25–39,
  placed by sequence and sense, and they agree with Wikisource's numbering.
- **34** (from 25): 25 *Frangit* 2000, 26 *Igitur* 2002, 27 *eo illos* 2004, 28 *neque se* 2007, 29 *adferendo*
  2009, 30 *Eo quidem* 2012, 31 *Eo faciem* 2013, 32 *Qui facit* 2015, 33 *Nam Dei* 2017, 34 *Si quid* 2018, 35 *An
  id* 2021, 36 *Cordatus* 2023 (numeral beside *quod si quid scis*; wide space before *Cordatus*), 37 *Iobus* 2025,
  38 *Volo* 2027, 39 *Alioquin* 2029. **1738 has 39 verses in ch. 34, the KJV 37**: 25–26 = KJV 24–25; 27 (*eo
  illos … declinauerint;*) = KJV 26–27a; 28 (*neque se prudenter … gesserint,*) = KJV 27b; 29 = KJV 28; 30 (*Eo
  quidem … damnabit?*) = KJV 29a; 31 (*Eo faciem … adspiciet?*) = KJV 29b; 32–39 = KJV 30–37.
- **35** 1 *DEinde* 900, 2 *hoccine* 2034, 3 *negans* 2037 (wide space after *Deum,*), 4 *Ad quæ* 2038, 5 *Suspice*
  2040: = KJV.
- 2018 *perimam,* before *Si quid*: a clear comma (3×). 2011 *audiret.* and 2031 *garriens.*: a small dot with a
  short hook, much smaller than the commas beside it; written as full stops (please look). 2017 *dicere:* colon.
- Calls taken out: h *vertente* (2003), i *ad* (2016), k *An* (2021, before the word), l *exerceri* (2028), m
  *homines* (2029), n *plaudens* (2030).
- Printed: 2019 *submone* (doubt 641/0/44: others *summone*; page *submone*), 2034 *hoccine* (Wikisource *Hocine*),
  *æquum*, 2038 *quæ*, 2036 *caussam*. 2024 *colloquere-* (the vote *colloque-*). Set tight, space written: 2034
  *æquum esse*; note h *cito et*, note i *vt ita*. Note i *multet* as printed (no *c*).
- Vote garbles fixed: 2025–2030 margin digits and calls read as text (*7 tur*, *8ter*, *m homines*, *n plau-*),
  *ree* → *me*, *Vololobumeo-* → *Volo Iobum eo-*; 2034–2040 *aequumesfe, arbitra- :*, *3 Deum*, *COnducereinnocentiam?*,
  *5vna*.


## Leaf 641 col 1

Rows 2041–2080: 35:5 *cælum* – 36:6 *vel*; rule, *CAPVT XXXVI.* (`\c 36`, 2067, checked) and summary (*Elius
Iouanam aperit iustitiam. Cur castiget, ac percutiat Ioua. Simulatorum iudicium nil nisi desperatio.*); signature
*Nn 5* and catchword *ius* (2080, `% Nn 5 ius`). Drop capital *TVm* (2068; 2069–2070 beside it). No indent.

- **35** 6 *Siue* 2042, 7 *aut quid* 2045, 8 *Tuæ* 2046, 9 *Quum* 2048, 10 *vbi est* 2052, 11 *qui nos* (+907), 12
  *Igitur* 2055, 13 *vtpote* 2056, 14 *Enimuero* 2059, 15 *Nunc* 2062, 16 *Iobus* 2064: = KJV (16 verses).
- **36** 1 *TVm* 2068, 2 *sustine* 2069, 3 *Longe* 2072, 4 *Nam profecto* 2074 (numeral between the lines, at the
  sense break), 5 *Quum* 2076, 6 *non est* 2078: = KJV.
- **Added `+ 641 1 907`** *noctu cantare dat, qui nos et be-*: the vote had put it at the end of col 0's 2011.
- **2072** was the vote's join of col 0's lost 35:1 line with this column's *Longe petam …*: kept as the col-1 line
  (*Longe petam meam sententiam, et*); the 35:1 line is `+ 641 0 900`.
- **2078 *tàm***: a grave accent on *tam*, clear at 4×; kept. **2069 *me***: a grave-like mark floats high after
  *me* (*me` paullisper*), over the space, not on a letter: taken as a stray, not written (please look).
- 2062 *Nunc,quum*: comma with no space (a hairline joins them). 2066 *docta.* (small hooked dot, as 2031).
- Calls taken out: o *non dicunt* (2051), p *noctu* (+907), q *nec* (2063), r *dicat* (2071).
- Printed æ: 2041 *cælum*, *æther*, 2046 *Tuæ*. 2053 *stiis* (the vote *stlis*), 2059 *vt dicis, visu-* (the vote
  *ut, visu*: the vote lost *dicis*), 2079 *vt vel* (the vote *vt, vel*, and lost *impios conseruet, vel*).
- Doubt 641/1/100 *excellent* → page *excellens,*.

## Whole range: 1738's verse numbering against the KJV (33:1 – 36:6)

Margin numbers placed for every verse; Wikisource's Job (a 1738 transcript) divides every verse of 33:17–36:6 as
placed here (word-for-word check by script), so its numbering can serve versify for these chapters. Ch. 32, 35 and
36:1–6 are in step with the KJV.

| 1738 | KJV | Text (1738) |
|---|---|---|
| 33:1–8 | 33:1–8 | in step |
| 33:9 | 33:9–10a | *licet a peccato … contra te* |
| 33:10 | 33:10b–11 | *et te pro hoste habere … vias omnes* |
| 33:11 | 33:12a | *Iniuste tu quidem istud, vt tibi contradicam* |
| 33:12 | 33:12b–13 | *Nam si maior est homine Deus … reddat?* |
| 33:13–30 | 33:14–31 | one behind (1738 n = KJV n+1) |
| 33:31 | 33:32a | *si suppetit oratio, responde mihi* |
| 33:32 | 33:32b | *loquere: nam equidem te insontem esse cupio* |
| 33:33 | 33:33 | in step again (33 verses each) |
| 34:1–18 | 34:1–18 | in step |
| 34:19 | 34:18–19a | *Qui reges nebulones … principalium personarum rationem,* |
| 34:20 | 34:19b | *nec locupletem … manuum opus.* |
| 34:21–26 | 34:20–25 | one ahead (1738 n = KJV n+1) |
| 34:27 | 34:26–27a | *eo illos vt impios … declinauerint;* |
| 34:28 | 34:27b | *neque se prudenter … gesserint,* |
| 34:29 | 34:28 | *adferendo … audiret.* |
| 34:30 | 34:29a | *Eo quidem quietum reddente, quis damnabit?* |
| 34:31 | 34:29b | *Eo faciem … quis eum adspiciet?* |
| 34:32–39 | 34:30–37 | two ahead; 1738 has 39 verses, the KJV 37 |
| 35:1–16 | 35:1–16 | in step |
| 36:1–6 | 36:1–6 | in step (36:6 runs on to leaf 642) |

## Doubts on 640–641 (`Job1-42.doubts.tsv`, 7 rows)

| Place | Vote | Others | Page |
|---|---|---|---|
| 640/0/7 | adpetitu | appetitu | *adpetitu* |
| 640/0/24 | ilium | illum | *illum* |
| 640/0/30 | sarpe | faepe | *sæpe* |
| 640/0/33 | lobe | Iobe | *Iobe* |
| 640/1/88 | adpellat | appellat | *adpellat* |
| 641/0/44 | submone | fummone | *submone* |
| 641/1/100 | excellent | excellens | *excellens,* |

## Wording doubts (640–641)

- 34:11 *remuneratur … adficit* (indicative after *quin*): 1738 and 1750 agree; Wikisource *remuneretur …
  afficiat*. Kept as printed.
- Otherwise 1738 and Wikisource differ only in spelling (*ad-* / *a-* forms, *caussam*, *paullisper*, *hoccine*,
  *quum*) or by Wikisource's slips (33:20 *exstant*, 33:23 *mutam*, 35:1 *differere*, 35:6 *delinqueas … peccas*, 35:8
  lacks *et*, 34:23 *Nulla*); the page was read at each.

## Omission check (640–641)

Each verse of 33:17–36:6 compared word for word with Wikisource (script, spelling folded) and read against the KJV:
nothing lost; the page has every clause. The vote had lost 35:1 (*DEinde disserere pergens Elius,*, joined to 2072),
35:10b–11a (*noctu cantare dat, qui nos et be-*, joined to 2011), *dicis* in 35:14 (2059) and *impios conseruet, vel*
in 36:6 (2079): all restored from the page.

## Also corrected in the final tsv

- Row 1876 (leaf 639): the partial file had `c 33` without its backslash; written `\c 33`.

## Uncertain (please look)

1. 1829 *ilios* (639; misprint or a damaged *l*?).
2. Stops before a capital: 1864 *noui,*, 1881 *lingua,* (639); 1971 *ficit,* (640); 2018 *perimam,* (641, clear
   comma). And the small hooked dots written as full stops: 2011 *audiret.*, 2031 *garriens.*, 2066 *docta.*.
3. Note s's call before *Me* (33:4, 639).
4. 2069 the grave-like mark after *me* (*sustine me` paullisper*), not written; 2078 *tàm* kept with its accent.
5. Note i *multet* (641; no *c*: *mulctet* meant?), as printed.
6. 641's margin numbers 25–39 (ch. 34) show only the units digit in the gutter; placed by sequence, sense and
   Wikisource's agreement.

## Summary (whole range, leaves 639–641)

284 rows written: 259 of the vote's 263 rows in range (removed: 1865, 1868, 1869 on 639; 2033 on 641, the ch. 35
summary's tail) plus 25 added (on 639: note s; on 640: notes t–b and c–g; on 641: the 35:1 line, the 35:10–11 line and
notes h–n, o–r). 210 of the 259 kept rows changed from the vote (140 of 167 on 640–641): verse numbers placed again,
letters, æ, note calls and asterisks, joined lines; 1998 rewritten as the catchword `% iam`, 2080 as `% Nn 5 ius`,
1912 as `% Nn 4 trans-`. On 640–641: 191 rows (167 of the vote's 168, plus 24 added). Verses covered: 32:1b – 36:6
(part). `\c 33`, `\c 34`, `\c 35`, `\c 36` each checked against the page's *CAPVT*. Job set as running prose in two
justified columns throughout, no verse lines and no indents; chapters 33–36 open with a three-line drop capital.

---

# Reader 09: leaves 642–644 (rows 2081–2345; Job 36:6 *ius* – 39:36 *At Iobus Iouæ re-*)

Read on `1738-page-0642.jpg` / `-0643.jpg` / `-0644.jpg`, each column in bands at 1.4×, doubtful letters and stops at
3–6×, the note block at 2×.

## Leaf 642 col 0 (p. 570; head *570 IOBVS. Cap. 36. 37.*, not in the vote)

Rows 2081–2121: 36:6 end *ius inopibus* – 36:26 *eo aquæ guttas eliciente, funditur* (47 printed lines), notes s–z
at the page foot (all six calls are in this column). No indent; left edge flush throughout. Running prose.

- **The vote's lines 27–47 of this column are joined to col 1's lines.** The OCR read the lower half of the page
  across both columns: rows 2107–2119 (labelled col 0) and 2143–2150 (labelled col 1) each hold a col-0 line and the
  col-1 line beside it. Each row is kept for the line of the column it is labelled with; the other half is added as a
  `+` row. So col 0 keeps 2107–2119 (its lines 28, 30, 31, 33, 34, 36, 37, 39–42, 44, 46) and gets **8 added rows**
  `+ 642 0 900–907` (its lines 27, 29, 32, 35, 38, 43, 45, 47: the col-0 halves of 2143–2150). The col-1 halves of
  2107–2119 are added in col 1.
- **36 numbering** (margin left, all legible): 7 *Adeo* 2081, 8 *Quod si* 2085, 9 *declarat* 2086, 10 *eisque*
  2088, 11 *Si obediunt* 2091, 12 *sin minus* 2093, 13 *Et simula-tores* 2095, 14 *Vita* 2098, 15 *quum* 2099, 16
  *Te quoque* 2102, 17 *Sed si* 2106, 18 *Nam ita* 2107, 19 *Nihili* 2108, 20 *Noli* 2110, 21 *Caue* 2111, 22
  *Deus quidem* 2112, 23 *Memen-to* 2115, 24 *quem omnes* 2117, 25 *Deus quidem* 2118, 26 *Nam* 2119. 1–21 = KJV.
  **1738's 22** (*Deus quidem doctor incomparabilis … eum inique fecisse dicat*) = KJV 22–23; **1738's 23–26 = KJV
  24–27** (one behind; continued in col 1).
- Calls taken out: s *iuuenta* (2099, after the word), t *aures* (2102, before), u *mensam* (2105, before), x
  *iniusto* (2106, before), y *Noli* (2110, after), z *doctor* (2113, before).
- Notes (rows): 2120 → `% s)`; added `+ 642 0 908–911` t, u, x, y; 2121 → `% z)`. The notes run across the page;
  split one per row. Note y ends *Vide cap. 34.*
- **Misprints and odd forms kept as printed**: 2101 **cis** (doubt 642/0/24: others *eis*): at 6× a *c* with no
  crossbar, beside a clear *e* in *et*; kept (a misprint or a battered *e*; please look). 2100–2101 **co-/rum**
  (for *eorum*): the *c* likewise open; 1750 also *co-/rum*, Wikisource *corum*. 2091 *obsequun-/tur*
  (the vote *obsequen-*; 1750 *obfequun-*). 2094 **annis** (*pereunt annis*): four even minims at 6×, no *r*
  shoulder; 1750 and Wikisource *armis* (the KJV *perish by the sword*): kept *annis*, likely a misprint (please
  look). 2108 **adserat** (*nec multæ magnitudo adserat*): the long s has its nub on the left only (ſ, not f) at
  5×; 1750's OCR *adferat*, Wikisource *asserat*; the sense (*asserere*, set free) wants *adserat* (please look).
  2096 *caussa* (round s + long s). 2103 *eripiet* (the second *e* faint, looks *eripict*): written as meant.
- No space after the comma: 2119 *gamus,et*. Set tight, space written: 2083 *cum regibus*, 2114/904 *ab eo*.
- 2086 *fuerint:* (colon, a stray speck before it). 2089 *vellit, et, vt* (comma after *et*). 2101 *miseria;*
  (semicolon). 2109 *tuæ aut* (no comma). 2111 *homines,* (comma, 4×, before *Caue*).
- **2106 *Sed si iniusto***: the page has *Sed*; 1750 (*Si iniusto*) and Wikisource lack it. Kept.
- Vote garbles fixed: 2083 *eoscjmregibusin*, 2085–2086 *catcni; vlv.tzi … fucfihM d:darat*, 2088 *linteorum*,
  2096–2097 *tore» … vincti.' 11 ) 1 1 nj rorent cum.*, 2098–2106 (*Vita defi ut in / iuuenta / … mire* «lia … guftoeripict
  … till en» i-cviculum …*), and 2107–2119 rebuilt from the page.
- Doubts on this column: 642/0/4 *concedar* → page *concedat.*; 642/0/24 *cis* → page *cis* (above).


## Leaf 642 col 1

Rows 2122–2151: 36:26 *ex eius vapore pluuia* – 37:15 *Nostine, quando in-*; rule, *CAPVT XXXVII.* (`\c 37`, 2134,
checked) and summary (*Elius admirabilem demonstrat sapientiam, iudiciumque Dei ex operibus eiusdem.*; not in the
vote); catchword *cum-* (2151, rewritten `% cum-`; 643 opens *cumbat eis Deus*). No signature on 642. Drop capital
*AD* (37:1, three lines deep; the next two lines beside it). No indent. No note calls in this column.

- **Added `+ 642 1 912`** *#1 AD hoc quoque expauescit mi-* (37:1, the drop-capital line, lost by the vote).
- **Added `+ 642 1 913–925`** (13 lines): the col-1 halves of the vote's joined rows 2107–2119 (above). Rows
  2143–2150 (labelled col 1) are kept for their col-1 lines (*sua voce. Intonat*, *perspicere possimus*, *homines, vt
  intelligaet*, *gunt. Ab austro*, *creta. Eius*, *terræ, siue*, *ficii gratia*, *miracula. Nostine*); their col-0
  halves are `+ 642 0 900–907`.
- **Removed 2152, 2153** (labelled col 1, lines 77–78): the OCR of the note block's second and third lines (notes
  t–y), which belong to col 0's calls; the notes are written out as `+ 642 0 908–911`.
- **36** (margin right): 27 *adeo vt* 2122, 28 *Iam vero* 2124, 29 *Quæ sunt* 2125, 30 *Per eas* 2128, 31 *Lucem*
  2130, 32 *accedit* 2132. **1738 has 32 verses in ch. 36, the KJV 33**: 1738's 22 = KJV 22–23, so 1738's 23–32 =
  KJV 24–33.
- **37** (margin right): 1 *AD hoc* 912, 2 *Audite* 2136, 3 *quem sub* 2138, 4 *Post lucem* 2140, 5 *Intonat* 2143,
  6 *Iubet* 2144, 7 *vt intelligaet* 2145 (numeral beside the line; wide space before *vt*), 8 *subeuntque* 916, 9
  *Ab austro* 2146, 10 *Ad Dei* 918, 11 *Eius quoque* 2147, 12 *eæque* 921 (line start), 13 *siue in nationem*
  2148, 14 *Hoc* 2149, 15 *Nostine* 2150. **1738's 6** (*Iubet enim niui … concludit omnes homines,*) = KJV 6–7a;
  **7** (*vt intelligaet mortales omnes eius opera.*) = KJV 7b; 8–15 = KJV (same count).
- **Asterisk** with no note, taken out: before *in quas* (36:29, 2126).
- **2145 *intelligaet***: clear at 4× (*intelligaet*, for *intelligant*); kept as printed, a misprint (1750
  *intelligant*).
- Printed æ: 2123 *æther*, 2125 *Quæ*, 2139 *cælo*, 2140 *terræ*, 915 *suæ potentiæ*, 917 *feræ*, 921 *eæque*, 2148
  *terræ*. 919 *exsistit*. 2146 *tempestas,* (a blot over the *a*). 2131 *curatque, vt* (comma).
- Set tight, space written: 2122 *ex eius*, 2128 *eas autem*.
- Doubts on this column: 642/1/40 *cut/cur* (others *cui*) → page *cui*; 642/1/53 *nas* (others *intonat*) → page
  *intonat,*; 642/1/53 *nee* → *nec*.


## Leaf 643 col 0 (p. 571; head *Cap. 37. 38. IOBVS. 571*, not in the vote)

Rows 2154–2203: 37:15 *cumbat eis Deus* – 38:9 *Quum quidem id*; rule, *CAPVT XXXVIII.* (`\c 38`, 2180, checked) and
summary (*Ad Iobum Ioua. Dei iustitia patens ex operibus eiusdem.*; not in the vote) before 2181. Drop capital *TVm*
(38:1, three lines deep; 2182–2183 beside it). No indent. Notes a–i (this column's calls) at the page foot.

- **Margin numbers cut in the gutter** (a strip of the facing page overlaps the left margin): for 37:16–24 only the
  units digit shows (6, 7, 8, 9, 0, 1, 2, 3, 4); placed by sequence and sense. Ch. 38's 1–9 are whole.
- **37** (from 16): 16 *Nostine* 2155, 17 *Aut quo* 2157, 18 *An æthera* 2159, 19 *Præmonstra* 2161, 20
  *Scilicet* 2164, 21 *Quum ne* 2166, 22 *quem præteriens* 2168 (numeral beside *mines, quæ est in æthere, quem*;
  wide space before *quem*), 23 *Omni-potens* 2173 (numeral beside *Dei terribilis est maiestas. Omni-*; placed at
  *Omnipotens*, after the stop and the wider space; 1750's margin puts 23 at the same place), 24 *Quare* 2177.
  **1738's 21** (*Quum ne fulgentem … quæ est in æthere,*) = KJV 21a; **22** (*quem præteriens … auro. Dei terribilis
  est maiestas.*) = KJV 21b–22; 23–24 = KJV. 1738 has 24 verses in ch. 37, as the KJV. (Wikisource puts *Dei
  terribilis est majestas* in 22 likewise.)
- **38**: 1 *TVm* 2181, 2 *quis iste* 2182, 3 *Accingere* 2184, 4 *Vbi eras* 2186, 5 *Quis ei* 2188, 6 *In quam rem*
  2190, 7 *ouantibus* 2193, 8 *Quis foribus* 2195, 9 *Quum quidem* 2197: = KJV.
- **Removed 2169** (*quem*, line 30) and **2171** (*ve-*, line 31): the ends of 2168 and 2170, split off by the vote;
  joined back (2168 *… in æthere, quem*, 2170 *… expurgauit, ve-*).
- Calls taken out: a *illo* (2158, after), b *propter* (2163, after), c *Scilicet* (2164, before), d *Quum* (2166,
  after), e *auro* (2172, before), f *Dei* (2173, before), g *vt* (2176, after), h *pru-dentiam* (2183, before),
  i *vniuersoque* (2194, after).
- Notes: 2198 → a, 2199 → c (its OCR is c's end), 2201 → e (OCR *f'treno*), 2200 → f, 2202 → g (OCR *nem redde*),
  2203 → h; added `+ 643 0 900` b, `901` d, `902` i. Rows written in the notes' letter order (2201 before 2200).
  **Removed 2204** (labelled col 0, line 121: the OCR of the block's last line, notes l and m, whose calls are in
  col 1; written out there). Note h reads *negat prudentiam re.* as printed.
- Printed: 2172 **septemtrionibus** (the vote *septentrionibus*; *m* clear at 3×), 2165 *fabitur*, 2167 *adspicere*,
  2196 *conclusit,quum* (no space after the comma), 2185 *et mihi, quæ* (comma), 2179 *videt.* (a dot with a
  faint hook, written as a full stop, end of Elihu's speech). Printed æ: 2154 *suæ*, 2156 *perfectæ*, 2157
  *scientiæ*, 2159 *æthera*, 2161 *Præmonstra*, 2168 *quæ … æthere*, 2170 *præteriens*, 2175 *æquitate*, 2176
  *stitiæ præstantia*, 2185 *quæ*, 2191 *insertæ*, 2195 *lætum*.
- Vote garbles fixed: 2157 *hur* → *Aut*, 2158 *illo «*, 2163 *propter* Annus* → *propter tenebras sumus*, 2164
  *'Scilicet … d loquar* → *si loquar*, 2173 *3/Dei tcrribilk*, 2176 *etiu-/iiitix … vt i*, 2181–2183 (drop
  capital and margin read as text: *I r|~\Vm*, *4 j*, *-*- taui … b pru-*), 2184 *g … fines*, 2188–2190
  (*Quiftei diinenftc. / nesadhibait, finoiti? … Inquamrein*), 2193 *7 ouantibus*, 2195 *8 laetum*, 2196–2197
  (*egress- / um erupisset*) → *egressum eru- / pisset*.
- Doubts on this column: 643/0/16 *Annus* (others *fumus*) → page *sumus*; 643/0/17 *d* → page *si*; 643/0/101
  *fines* (others *fane*) → page *sane,*.


## Leaf 643 col 1

Rows 2205–2251: 38:9 *ego nubis amictu texi* – 38:32 *Num*; catchword *Luci-* (2251, rewritten `% Luci-`). No
signature on 643. No indent. Notes k–m (this column's calls) added as `+ 643 1 903–905`.

- **38** (margin right, legible): 10 *ac meo* 2206, 11 *hucusque* 2208, 12 *An* 2210, 13 *vt alas* 2212, 14 *Qui
  impii* 2214, 15 *et sua luce* 2216, 16 *An in maris* 2218, 17 *Num tibi* 2220, 18 *Num ipsam* 2222, 19 *Qua-nam*
  2224, 20 *Vt eas* 2226, 21 *Sciebas-ne* 2229, 22 *Numquid* 2231, 23 *quam ego* 2233, 24 *Vbi-nam* 2235, 25 *Quis
  nimbis* 2237, 26 *pluendo* 2239, 27 *Inculta* 2241, 28 *Habetne* 2243 (line start, after *germinando?*), 29
  *Cuius* 2244, 30 *Aqua* 2246, 31 *An tu* 2248, 32 *Num* 2250. 1–32 = KJV.
- Calls taken out: k *in aduersorum* (2234, before), l *la-pidea* (2246, before), m *Ver-giliarum* (2248, before).
  **A call-like stroke before *patrem*** (2243, *Habetne ʹpatrem*), the same slanted shape as the *l* call before
  *lapidea*, with no note of its own: taken out (note l, *indurata gelu*, fits *Aqua lapidea*; please look).
- **Asterisk** with no note, taken out: before *et ab ea* (38:13, 2213). The vote's `*` after *rubricae* (2215) is
  not on the page. A faint speck before *fran-* (2217) and below the space after *repagulis* (2207): not written.
- **Removed 2252, 2253** (labelled col 1, lines 91–92): the OCR of notes d–e and g (col 0's calls), written there.
- Notes: k) *ad fontes vlciscendos.* (*vlci-/scendos*, a blot on the *o*), l) *indurata gelu.*, m) *veris
  amœnitatem,quæ fit per Vergilias.* (no space after the comma).
- Printed: 2219 *penitissimo* (Wikisource *penetralissimo*), 2221 *leti* (Wikisource *lethi*), *tætræ*, 2215
  *tamquam*, 2212 *adsignasti*, 2227 *comprehendas, et,* (comma after *et*), 2223 *perspexisti?* (question mark, 4×),
  2208–2209 *hucusque non vlterius* (Wikisource *Hucusque, et non*; 1750 as 1738). Printed æ: 2211 *ætate …
  præcepisti*, 2212 *auroræ*, 2215 *rubricæ*, 2220 *patefactæ*, 2221 *portæ … tætræ*, 2223 *ræ*, 2231 *ætatem*,
  2235 *pugnæque*, 2242 *terræ*, 2245 *cælestem*.
- Vote garbles fixed: 2207 *fcrtptum decretOj repaguiis.etfori-*, 2211 *xtatetua matiiuno*, 2221 *Jcti portae*,
  2222–2223 *ipfamadeotcr- / pae amplitudineui perspexisti .**, 2229 *iriposfit*, 2230 *vttumjnafcereris*, 2236
  *quadiuiditurlux*, 2238 *nimhisaditum, qnisimonanti fiil-*, 2241 *vaitaquefatiaudo*, 2244 *reus … e*, 2245 (the
  vote lost *aut cælestem*), 2250 *aperirepotes ? #19 Nn* → *aperire potes? #32 Num*.
- Doubts on this column (all read on the page): 643/1/53 *tamquam* (page *tamquam*), 643/1/58 *Nun* → *Num*,
  643/1/62 *torum* → *totum*, 643/1/69 *dm* → *diu*, 643/1/78 *fini* → *sint*, 643/1/80 *terras* → *terræ*,
  643/1/81 *qui* → *quis*, 643/1/82 *reus* → *roris*, *e* → *ex*.


## Leaf 644 col 0 (p. 572; head *572 IOBVS. Cap. 38. 39.*, not in the vote)

Rows 2254–2297: 38:32 *Luciferum* – 39:12 *aut ad tua*; rule, *CAPVT XXXIX.* (`\c 39`, 2269, checked) and summary
(*Ex pullis coruorum confidentiam in Deum agnoscimus. Eiusdem sanctitas ex mirandis actionibus, atque creaturis.*).
Drop capital *N* (*NVm*, 39:1, three lines deep). No indent. Calls n (before *aquæ*, 2259) and o (before *falsas*,
2291) taken out; notes added `+ 644 0 900–901`.

- **Removed 2270, 2271** (lines 18–19): the OCR of the chapter summary.
- **38** (margin left): 33 *Num cæli* 2256, 34 *Possisne* 2258, 35 *Num te* 2260, 36 *Quis in* 2262, 37 *Quis ætheris*
  2264, 38 *quum densata* 2267. = KJV (38 verses).
- **39** (margin left): 1 *NVm* 2272, 2 *quum cubant* 2274 (numeral beside *petitum explebis: quum cu-*), 3 *Quis suam*
  2276, 4 *An tempus* 2279, 5 *Numerasti* 2281, 6 *Quum* 2284, 7 *Gliscunt* 2286, 8 *Quis onagrum* 2288, 9 *Cui ego*
  2290, 10 *Ridet* 2292, 11 *Explorati* 2294, 12 *Num tibi* 2296. **1738's ch. 39 begins at KJV 38:39**: 39:1–3 = KJV
  38:39–41, 39:4–12 = KJV 39:1–9 (1738 n = KJV n−3).
- 2284: the vote joined col 1's *que ducum odoratur* (from 2331's line) to this row; taken off here (2331 carries the
  whole col-1 line).
- 2254 *deprome-* and 2285 *dolori-*: the hyphen is a worn dot at mid-height; written as a hyphen (word break).
- 2273 *iuuenum*: a blot over the letter between *n* and *m* (room for one letter; the vote *iuuenium*); 1750 and
  Wikisource *iuuenum*. 2273–2274 *ad-/petitum* (1750 *ap-/petitum*).
- 2282 *grauiditatis menses*: a faint low speck after *grauiditatis*, not a stop; not written.
- 2257 *potes in / terris* (Wikisource lacks *in*; the page has it). Doubt 644/0/7 *Num* (Wikisource *Nam*) → page
  *Num*. Doubts 644/0/3 *exit* → page *cæli*; 644/0/6 *nube/tolle/annæ* → page *nubes … tollas, aquæ*.
- Printed æ: 2256 *cæli*, 2259 *aquæ*, 2261 *præsto*, 2264 *præcordiis*, 2265 *ætheris*, 2266 *cæli*, 2268 *glebæ*,
  2272 *leænæ prædam*, 2294 *præ-*. 2291–2292 *adsi-/gnaui*. 2289 *asinum* (no comma).
- Notes: n) *pluat?* (on *aquæ*), o) *steriles. Nam salsa terra est tæterrima.* (on *falsas*).


## Leaf 644 col 1

Rows 2298–2345: 39:12 *præsepia manebit* – 39:36 *At Iobus Iouæ re-*; catchword *spon-* (2345, rewritten `% spon-`; its
hyphen a worn dot). No signature. No indent, no drop capital. Calls p (before *V-trum*, 2304), q (before *ceu*, 2319),
r (before *terror*, 2320), s (before *pharetra*, 2325), t (before *nec*, 2328) taken out; notes added
`+ 644 1 902–906` (the vote has no rows for this page's note block).

- **39** (margin right, all legible): 13 *Num tu vnicornem* 2298, 14 *Tune ei* 2300, 15 *An credes* 2303, 16 *Vtrum*
  2304, 17 *At ille* 2307, 18 *non cogitans* 2309, 19 *tam durus* 2311, 20 *Nam priuauit* 2314, 21 *Si quando* 2315,
  22 *Tune equo* 2317, 23 *Tune eum* 2319, 24 *Cauat* 2321, 25 *Pauenda* 2323, 26 *Stridente* 2325, 27 *feruens* 2326,
  28 *Ad tubæ* 2329, 29 *Tuane* 2331, 30 *An arbitratu* 2333, 31 *et in alto* 2334 (numeral beside *lime petit
  aquila, et in alto nidu-*; wide space before *et*), 32 *Inde* 2336, 33 *lambendumque* 2338, 34 *Tum Iobum* 2340,
  35 *Qui contra* 2343, 36 *At Iobus* 2344. 1738 39:13–33 = KJV 39:10–30 (n−3); **39:34–35 (*Tum Iobum adloquens
  Ioua … ei contradicet?*) = KJV 40:1–2; 39:36 (*At Iobus Iouæ re-/spondens*, runs on to 645) = KJV 40:3.**
- 2331: the vote's *Tuane pru-* lacked the line's start *que ducum odoratur.*, which it had joined to 2284 (col 0);
  the whole line written here.
- 2322 *ad-*: hyphen a worn dot, as on col 0.
- Doubts (all read on the page): 644/1/27 *commutes* → page *committes?*; 644/1/32 *cleoni* → *ciconiæ?*; 644/1/37
  *li* → *si*; 644/1/38 *iit/funs* → *sit suus*; 644/1/53 *habel* → *habet*; 644/1/63 *nullis* → *pullis*.
- Printed: 2314 *eum* (Wikisource *cum*), 2339 *præbet;* (semicolon at 3×), 2341 *Ioua:* (colon), 2311 *iri:*,
  2316–2317 *de-/ludit et equitem.* (no comma), 2320 *locustam, commouebis,* (commas), 2343 *Deum argumentatur* (set
  tight, space written), 2340 *adloquens*, 2322 *exsultat*. Printed æ: 2298 *præsepia*, 2305 *alæ*, 2306 *pennæ
  plumæque*, 2307 *ciconiæ*, 2328 *tubæ*, 2329 *tubæ*, 2335 *prærupti*, 2339 *præbet*, 2344 *Iouæ*.
- Notes: p) *vt struthiocamelus formosior, sic ciconia sapientior est.* (on *Vtrum*; *sic ciconia* set tight, space
  written), q) *tamquam pauidum.* (on *ceu*), r) *ad formidabilia fumet generose naribus nihil formidans.* (on
  *terror*), s) *sagittis.* (on *pharetra*), t) *non metuit tubæ sonitum ceu rem terribilem.* (on *nec id habet*).
  The block runs across the page; n and o are written after col 0, p–t after col 1.
- No speech marks; 39:34 *Tum Iobum adloquens Ioua: an, qui …, inquit, eum coarguet?*: God's second speech opens
  mid-chapter in 1738, with no break or indent.

## 1738's verse numbering against the KJV (36:7 – 39:36)

| 1738 | KJV | Text (1738) |
|---|---|---|
| 36:1–21 | 36:1–21 | in step |
| 36:22 | 36:22–23 | *Deus quidem doctor incomparabilis … eum inique fecisse dicat.* |
| 36:23–32 | 36:24–33 | one behind (1738 n = KJV n+1); 1738 has 32 verses, the KJV 33 |
| 37:1–5 | 37:1–5 | in step |
| 37:6 | 37:6–7a | *Iubet enim niui … concludit omnes homines,* |
| 37:7 | 37:7b | *vt intelligaet mortales omnes eius opera.* |
| 37:8–20 | 37:8–20 | in step |
| 37:21 | 37:21a | *Quum ne fulgentem quidem lucem … in æthere,* |
| 37:22 | 37:21b–22 | *quem præteriens ventus … auro. Dei terribilis est maiestas.* |
| 37:23–24 | 37:23–24 | in step (24 verses each) |
| 38:1–38 | 38:1–38 | in step |
| 39:1–3 | 38:39–41 | 1738's ch. 39 begins at the lioness (*NVm tu leænæ*) |
| 39:4–33 | 39:1–30 | 1738 n = KJV n−3 |
| 39:34–35 | 40:1–2 | *Tum Iobum adloquens Ioua … ei contradicet?* |
| 39:36 | 40:3 | *At Iobus Iouæ re-/spondens* (continues on 645; Wikisource, which follows 1738, runs ch. 39 to 38 verses = KJV 40:5) |

## Wording doubts (642–644)

- 36:12 *pereunt annis* (2094): page *annis* (four minims); 1750 and Wikisource *armis*. Kept; likely a misprint.
- 36:17 *Sed si iniusto* (2106): the page has *Sed*; 1750 *Si iniusto*, Wikisource *Si injusto*. Kept.
- 36:18 *adserat* (2108): long s, not f (5×); 1750's OCR *adferat*, Wikisource *asserat*.
- 36:15 *cis* (2101) and *co-/rum* (2100–2101): as printed (1750 *eis*, *co-/rum*; Wikisource *eis*, *corum*).
- 37:7 *intelligaet* (2145): misprint, kept (1750 *intelligant*).
- 38:33 *potes in terris* (2257): the page has *in*; Wikisource lacks it.
- 39:1 *ad-/petitum* (2273–2274): 1750 *ap-/petitum*, Wikisource *appetitum* (spelling).
- 39:20 *priuauit eum* (2314): page *eum*; Wikisource *cum* (its slip).
- Otherwise 1738 and Wikisource differ in spelling or by Wikisource's slips (38:1 *Jobus*, 38:11 *Hucusque, et non*,
  38:16 *penetralissimo*, 38:17 *lethi*, 38:35 *Nam*, 39:8 *silvestrum*, 36:18 *mucltae*); the page was read at each.

## Omission check (642–644)

Each verse of 36:6–39:36 (KJV to 40:3a) read against the KJV and Wikisource: nothing lost; the page has every clause.
The vote had lost 37:1's first line (*AD hoc quoque expauescit mi-*), joined the lower halves of 642's columns (21
col-0 lines inside 21 col-1 rows; all restored as separate lines), lost *aut cælestem* in 38:29 (2245), split
2168/2170, and on 644 moved *que ducum odoratur* from col 1 into col 0's row 2284.

## Uncertain (please look)

1. 2094 *annis* (36:12; *armis* meant?).
2. 2108 *adserat* (36:18; long s or f?).
3. 2101 *cis* and 2100 *co-* (36:15): open *c* or battered *e*?
4. 2243 the slanted call-like stroke before *patrem* (38:28), taken out.
5. 2173 verse 37:23 placed at *Omnipotens* though the numeral stands beside the line beginning *Dei terribilis*.
6. 2179 *videt.* (hooked dot, written as a full stop).
7. 2273 *iuuenum* (39:1): a blot over the letter between *n* and *m*.

## Summary (leaves 642–644, rows 2081–2345)

295 rows written: 256 of the vote's 265 rows in range (removed: 2152, 2153 on 642; 2169, 2171, 2204, 2252, 2253 on
643; 2270, 2271 on 644) plus 39 added (on 642: 8 col-0 lines and 13 col-1 lines from the joined rows, 37:1's first
line, notes t, u, x, y; on 643: notes b, d, i, k, l, m; on 644: notes n–t). Leaf 644: 97 rows (90 of the vote's 92,
7 added). Nearly every kept row changed from the vote (verse numbers placed again, letters, æ, note calls and
asterisks, joined halves taken apart); 2151, 2251, 2345 rewritten as catchwords `% cum-`, `% Luci-`, `% spon-`; 2120,
2121, 2198–2203 as notes. `\c 37` (2134), `\c 38` (2180) and `\c 39` (2269) each checked against the page's *CAPVT*.
Verses covered: 36:6 (end) – 39:36 (part) in 1738's numbering (KJV 36:6 – 40:3). Job set as running prose in two
justified columns, no verse lines and no indents; chapters 37, 38 and 39 open with a three-line drop capital.

---

# Reader 10: leaves 645–647 (rows 2346–2573; Job 39:36 *spondens* – 42:17 in 1738's numbering, the end of Job)

Read on `1738-page-0645.jpg` and `-0646.jpg`, each column in bands at 1.4–2×, doubtful letters, stops and margin
digits at 3–5×, the note blocks at 2–3×; the sheets (`Job1-42.voted-173` to `-176`) checked for which line each
row's crop shows. Leaf 647 (p. 575) is the Psalms. Leaf 645 was read first (saved as a partial), 646–647 after.

## Leaf 645 col 0 (p. 573; head *Cap. 40. 41.* … *IOBVS.* … *573*, not in the vote)

Rows 2346–2387 plus added rows: 39:36 *spondens, tam vilis ego* – 40:20 *An tu ba-*; rule, *CAPVT XL.* (`\c 40`,
2349, checked) and summary (*Humanæ infirmitatis et Iouanæ omnipotentiæ collatio per Dei opera.*; not in the vote).
Drop capital *E* (*ET Ioua*, 40:1, three lines deep; 2351–2352 beside it). No indent; left edge flush. Notes u, x, y
(this column's calls) at the page foot.

- **The vote joined col 0's first two lines to col 1's** (rows 2388–2389, labelled col 1 lines 2–3: *are , tam vilis
  ego , inquit , laenam hamo trahes …* and *l\*r quid tibi respondeam? nieamma- guamfunecomprimes?*). Those rows are
  kept for col 1's lines; col 0's lines 1–2 are added as `+ 645 0 900` (*spondens, tam vilis ego, inquit,*) and `901`
  (*quid tibi respondeam? #37 meam ma-*).
- **Added `+ 645 0 902`** *re laqueis perforata. #20 An tu ba-*: col 0's last line, lost by the vote.
- **39 (end; margin left)**: 37 *meam ma-num* 901 (numeral beside *quid tibi respondeam? meam ma-*; wide space before
  *meam*), 38 *semel* 2346 (numeral beside *num meo ori admoueo; semel*; wide space before *semel*). Wikisource places
  37 and 38 the same. **1738's 39:36** (*At Iobus Iouæ respondens, tam vilis ego, inquit, quid tibi respondeam?*) =
  KJV 40:3–4a; **37** (*meam manum meo ori admoueo;*) = KJV 40:4b; **38** (*semel locutus … iterabo.*) = KJV 40:5.
  1738's ch. 39 has 38 verses.
- **40** (margin left; a strip of the facing page overlaps the gutter, so from 10 on only the units digit or less
  shows): 1 *ET Ioua* 2350, 2 *accingere* 2351 (numeral beside *loquens:*; wide space before *accingere*), 3 *Tune*
  2354, 4 *Quod si* 2356, 5 *ornare* 2358, 6 *Sparge* 2360, 7 *adspiciens elatos omnes* 2362, 8 *Eos* 2364, 9 *Ita*
  2366, 10 *Ecce* 2367 (*0* only), 11 *is, inquam* 2369, 12 *Stringit* 2371, 13 *Eius* 2373, 14 *denique* 2375, 15
  *Nam* 2378 (a fragment only), 16 *Sub* 2380, 17 *vmbra* 2382, 18 *adeoque* 2384, 19 *tantum* 2387 (fragment only;
  line start after *confidat,*), 20 *An tu* 902 (fragment only; after the stop and the wider space). 15, 19 and 20
  placed by sequence and sense. **1738's 40:1–19 = KJV 40:6–24 (1738 n = KJV n+5); 1738's 40:20 *An tu balænam* =
  KJV 41:1** (ch. 40 runs on into the KJV's 41; continued in col 1).
- Calls taken out: u *Eos* (2364, before; an italic u), x *opificii* (2375, after *est*, before *opificii*; the italic
  x, slanted, not an asterisk), y *cernat* (2387, after *capi*, before *cernat*).
- **Asterisk** with no note, taken out: before *ramosis* (40:12, 2372; a six-pointed star at 3×).
- Notes (rows `+ 645 0 903–905`): u) *interfice et e rerum natura tolle, sicut ego.* (*natura tolle* set tight, space
  written); x) *Dei opus excellentissimum, et soli Deo superabile.* (two lines on the page); y) *sinat.* The block
  runs across the page's foot; z is col 1's.
- Printed: 2374 **tubi** (the vote *rubi*; *t* clear at 3×; Wikisource to check), 2356 *Quod si* (two words), 2353
  *quæ … quæram*, 2360 *iræ tuæ sæ-/uitiam*, 2373 *summæ caudæ*, 2374 *ænei*, 2368 *fœno*, 2347 *contradicam,nec* (no
  space after the comma), 2385 *vt, se* (comma after *vt*), 2361–2362 *adspiciens*, 2376 *adgredi*. 2380 *restribus.*:
  the stop is faint and small (a dot with a slight tail), written as a full stop before *Sub* (please look).
  2387 *tantum*: the word smudged (*tãntum*-like), read *tantum*.
- Vote garbles fixed: 2346 *gnuin*, 2350–2352 (drop capital and margin read as text: *1\* >T*, *2 wi*, *■\*-^*),
  2353 *quartam , declarat-*, 2354 *o rato … nubi*, 2357 *vtDeus*, 2358 *#2 ornare* (renumbered), 2360–2361 (*#3*,
  *#4 uiriam*), 2362 *^deprime*, 2364 *«*, 2367 *tibielephas*, 2368 *#5*, 2369 *is,inqnam*, 2371 *Stringitcau-*, 2374
  *rubi funtaenei*, 2375 *hrei, deniqueiseft\**, 2378 *!;Namei*, 2382 *7palude*, 2383 *#6*, 2384 *felicibus*, 2385
  *felordanera*, 2387 *capi> cernat n-*.
- Doubt 645/0/19 *nnhi* (others *mihi*) → page *mihi*.

## Leaf 645 col 1

Rows 2388–2432 plus added rows: 40:20 *lænam hamo trahes* – 41:14 *Cor-*; rule, *CAPVT XLI.* (`\c 41`, 2406, checked)
and summary (*Ex balænæ natura manifesta Iouæ maiestas.*; not in the vote). Drop capital *N* (*NEmo*, 41:1, three lines
deep; 2408–2409 beside it). No indent. Catchword *poris* (no hyphen; 646 opens *poris toros habet*). No signature.
Note z (this column's call) at the page foot.

- Rows 2388–2389 (the vote's joined rows, above) rewritten as col 1's lines 1–2 only: *lænam hamo trahes, aut eius
  lin-* and *guam fune comprimes? #21 Scilicet*. Their labels (lines 2–3) kept.
- **Added `+ 645 1 906`** *uis difficultas perrumpatur. #14 Cor-* (col 1's last text line, lost by the vote),
  **`907`** `% poris` (catchword, not in the vote), **`908`** note z.
- **40** (margin right, all legible): 21 *Scilicet eius rostro* 2389, 22 *Sci-licet multis* 2391, 23 *Pa-ciscetur*
  2393, 24 *ludes* 2396 (line start), 25 *eam socii* 2397, 26 *Scilicet eius pelle* 2399, 27 *Consere* 2401, 28
  *adeoque spes* 2403. **1738's 40:20–28 = KJV 41:1–9**; 1738's ch. 40 has 28 verses (KJV 40:6–41:9).
- **41** (margin right, all legible): 1 *NEmo* 2407, 2 *Quis me* 2409, 3 *Non silebo* 2412, 4 *Quis eius sum-mum* 2414,
  5 *Faciei* 2416, 6 *Superbe* 2418, 7 *quæ inter* 2420, 8 *adeo* 2422, 9 *Eius sternutatio* 2424, 10 *Ex faucibus*
  2426, 11 *Ex naribus* 2428, 12 *Flatus* 2430, 13 *Collo* 2432, 14 *Cor-poris* 906. **1738's 41:n = KJV 41:n+9**
  (41:1 *Nemo tam ferox* = KJV 41:10; 41:14 *Corporis* = KJV 41:23). Wikisource numbers ch. 41 the same.
- Call taken out: z *memineris* (2402, before).
- **Asterisk** with no note, taken out: before *adeoque* (40:28, 2403).
- Note (row `+ 645 1 908`): z) *et memento tibi ab ea pereundum.*
- **2394 *tecnm*** (for *tecum*): at 3× the letter after *c* has its arch on top (a turned *u*, read *n*); written as
  printed, a misprint (Wikisource *tecum*). Please look.
- Printed: 2398 **concident** (doubt 645/1/63: the vote *confident*; page *concident*, Wikisource to compare), 2393
  **aut** (doubt 645/1/58: the vote *am*), 2419 **arcta** (ct ligature; doubt *arcla*), 2422 **aliæ** (doubt *alia*; a
  speck before the word, not written), 2409 **resistere quis possit** (Wikisource *resistat*; the page clearly
  *resistere*), 2423 *pactim* (the vote lost it; *indissolu-*: the second *s* faint), 2403 *prœlium*, 2408 *abest,vt* and
  2431 *nibus,manante* (no space after the comma), 2404 *tua fallax* (set tight with a speck between; space written),
  2409 *possit.* (a faint full stop before *Quis*). Printed æ: 2388 *lænam*, 2395 *æternum*, 2411 *cælo*, 2420 *quæ*,
  2421 *commissæ … auræ*, 2422 *aliæ*, 2423 *cohærent*, 2426 *auroræ*, 2432 *quæ-*.
- Vote garbles fixed: 2388–2389 (the joined halves), 2392 *mult is ilia*, 2393 *am*, 2394 *vttueam*, 2402 *ca manum, \**,
  2403 *praelium , #13 \**, 2404 *t ua'fallax ei it*, 2408 *excitet 5 tantum abeft*, 2409 *pos/it. Qiiisrae*, 2410
  *officiisanteuertit, vteigratiamre-*, 2415 *mumveftitumpatefaciat*, 2417 *aperiat .?*, 2422 *.alia» aliis com.*,
  2423 (lost *pactim*), 2426 *faucibusprod-*, 2429 *ferucmis*, 2431 *fiam me.*, 2432 *vtabeaqux*.
- Doubts on this column: 645/1/58 *am* → page *aut*; 645/1/63 *confident* → page *concident*; 645/1/85 *arcla* →
  page *arcta*; 645/1/88 *alia* → page *aliæ*.

## Leaf 646 col 0 (p. 574; head *574 IOBVS. Cap. 41. 42.*, the vote's row 2466, removed with col 1)

Rows 2433–2465 plus added rows: 41:14 *poris toros habet* – 42:7 *Eli-*; rule, *CAPVT XLII.* (`\c 42`, 2455, checked)
and summary (*Iobus ad sanitatem rediens. Amici tres a Deo increpati. Iobus orans pro necessariis. Fortunatus
iterum a Ioua Iobus.*; not in the vote). Drop capital *H* (*HIc*, 42:1, three lines deep; 900–902 beside it).
**Indent**: 2462 *Postquam* (42:7), the only one. Notes a, b, c at the page foot (all this column's).

- **The vote read across both columns** from col 0 line 12 to the end: rows 2444–2453 and 2456–2463 (col 0 labels)
  carry col 0's line plus col 1's line beside it; rows 2485–2494 (col 1 labels) carry col 0's line plus col 1's.
  Each row is kept for the line its sheet crop shows: 2444–2463 (col 0 crops) for col 0's lines, 2485–2494 (col 1
  crops) for col 1's. So col 0's lines 23–25, 27, 30, 31, 33 and 36 had no row of their own: **added `+ 646 0
  900–907`** (*HIc Iouæ respondens Iobus:*, *scio,te omnia posse, inquit,*, *et esse tuos conatus inelucta-*,
  *imperitus est: itaque, quæ ego ex-*, *cula. Audi, quæso …*, *cam, et mihi, quæ ex te sciscita-*, *auditione
  acceperam, sed nunc his-*, *pœnitet.*). The vote's *#1 a* in 2456 (drop capital and margin read as text) dropped.
- **41 (margin left, all legible)**: 15 *Cor et saxo* 2434, 16 *Ea se* 2435, 17 *Eius congressum* 2437, 18 *Ferrum*
  2440 (line start), 19 *Non eam* 2441, 20 *Pro stipulis* 2443, 21 *Sub ea* 2445, 22 *Feruefacit* 2447, 23 *post se*
  2449 (numeral beside *mortario, post se*), 24 *Ei nihil* 2451, 25 *Altissima* 2452; all but 18 within the line,
  after the stop and the wider space. **1738's 41:14–25 = KJV 41:23–34** (n+9); 1738's ch. 41 has 25 verses
  (Wikisource the same).
- **42 (margin left)**: 1 *HIc* 900, 2 *scio* 901 (line start), 3 *Qui* 2456, 4 *Audi* 904, 5 *De te* 2459, 6 *Itaque*
  2460, 7 *Postquam* 2462 (indented line). 1738's ch. 42 numbers as the KJV's (continued in col 1).
- Calls taken out: a *diui* (2436, after *formidant*, before *diui*), b *vertuntur* (2442, after *ei*, before
  *vertuntur*), c *prouidentiam* (2456, after *Qui*, before *prouidentiam*).
- Notes: 2464 `% a) homines primarii.`, **added `+ 646 0 908`** `% b) non plus nocent, quam stipula,` (ends with a
  comma, as printed), 2465 `% c) te prudenter orbem regere negat.` The three run on in two lines across the page's
  foot (a, b and *c) te prudenter orbem* on the first, *regere negat.* on the second); each written as its own row.
  The vote's 2464 held all three, 2465 the second line.
- Printed: **2439 *hastæ***: the æ is faint (its *a* half nearly gone, the *e* clear at 5×); written *hastæ* (1750
  *hastae*, Wikisource *haste*; please look). 2434 **saxo** (Wikisource *saxum*; 1750 *saxo*), 2448 **ollæ** (Wikisource
  *olla*; 1750 *ollae*), 2442 *sagittæ*, 2444 *catapultæ*, 2453 *quæque*, 2439 *loricæ*, 900 *Iouæ*, 903–905 *quæ*,
  *quæso*, 907 *pœnitet*. No space after the comma: 901 *scio,te*, 2457 *posui,non*. 2436 *commouente formidant*: set
  close, a hair space seen, written as two words. 2449 *mortario,* has a speck after the comma (not written); 2452
  *impauida.* a full stop with a speck after it. 2463 *adfatus* (Wikisource *affatus*).
- **2465 *regere***: the note's type is battered; the second letter is a clogged blob with a pin-hole eye (an *e*
  filled with ink, not an open *o*): read *regere* (please look; *rogere* would make no sense).
- Vote garbles fixed: 2436 *eommouenteformidant'' dii.i , ria-*, 2439 *missilia;', non missilia, non t<*, 2440
  *Ferriimpropalca, chal>bem*, 2441 *putrilignodudt. N>*, 2442 *gauenntfaeittr, ei\* vertuntur m*, 2443
  *tipl,'arn wndarum hi*, 2444–2453 and 2456–2463 (col 1's halves taken off; *ftipulishabentur catapult\**,
  *fun; acvileati uiurici 1 uir*, *tcopuloi*, *gur^i ci, vtcmmaiipro*, *cidurn vtftigium*, *dputes csfc*, *ea retina
  est*, *Qyif*, *quam quibus captu , nura*, *pulchritudine, exponito*, *<$ee ocni i»*, *displieeo, mequehumiin*, *m
  Foftquam*, *lobum adfatu»*), 2464–2465 (the notes).
- No doubts on this leaf (doubts.tsv has none for 646 or 647).


## Leaf 646 col 1

Rows 2467–2495 plus added rows: 42:7 *pham Themanitam sic adloquitur* – 42:17 *est.*, **the end of Job**. No indent,
no drop capital, no footnote. Below the last line: catchword *PSAL.* (2495, kept as `%`), and under the notes an
ornament of nine asterisks (three, then three pairs) closing the book: no *FINIS* and no other line, so nothing
more written.

- **Removed 2466** (*Vwip.4i.4Z.*: the running head *Cap. 41. 42.*).
- **Rows 2485–2494** (col 1 crops; the vote read across from col 0) rewritten as col 1's lines only. **Removed 2491**
  (*"- quibus Iobi hliabus pulchritudine*): its crop is the same printed line as 2490's (*quibus Iobi filiabus
  pulchritudine*), a duplicate; 2490 kept for it.
- **Added `+ 646 1 909–918`** (col 1 lines 12–21, *tis, sicut meus Iobus. Igitur iue-* … *cognati et cognatæ, et
  antea noti, et*): the vote had joined lines 12–18 and 20–21 to col 0's rows 2444–2453 and lost line 19 (*omnia,quæ
  habuerat,conduplicauit*) entirely. **Added `919`** *et mille asinas. Habuit et septem*, **`920`** *Iemiam
  nominauit, alteram Cas-*, **`921`** *pater hereditatem tribuit inter i-*, **`922–925`** *Iobus postea annos centum
  quadra-*, *ginta, viditque …*, *senex Iobus et plena ætate mortuus*, *est.* (these col 1 lines were joined to col 0's
  rows 2456, 2457, 2459–2463).
- **42 (margin right, all legible)**: 8 *Quamobrem* 2471 (line start), 9 *Igitur* 909, 10 *Et Ioua* 912, 11 *Atque*
  917 (line start), 12 *Ioua autem* 2483, 13 *Habuit* 919, 14 *quarum vnam* 2488, 15 *Iis* 2492, 16 *Vixit* 2493, 17
  *atque ita* 2494. **1738's ch. 42 has 17 verses, numbered as the KJV's** (Wikisource the same). The vote's
  *#2 #3 #4 #6* in these rows were wrong and are replaced.
- **Asterisk** with no note, taken out: before *Habuit* (42:13, 919; the note block holds only a, b, c).
- **916 *conduplicauit*** has no stop before *Atque* (11), at 4×: as printed. No space after the comma: 2475
  *bit,et*, 916 *omnia,quæ habuerat,conduplicauit*.
- **920 *Iemiam*** (Job's first daughter): the page clearly *Iemiam* at 5× (the final *m* battered); 1750 *Ieminam*,
  Wikisource *Jeminam* (Hebrew *Yemimah*). Kept as printed; a wording doubt (a 1738 misprint for *Ieminam*?).
- Printed: 2489 *Querenappucam*, 2486 *balantum* (Wikisource *balantium*; 1750 *balantum*), 2481–2482
  *ques-/sitas*, 2480 *inuexerat* (Wikisource *innexerat*), 909–910 *iue-/runt* (Wikisource *ierunt*), 912 *exsecuti*,
  2470 and 909 *sicut meus Iobus*, æ: 912 *Iouæ*, 916 *quæ*, 918 *cognatæ*, 2480 *quæ*, 2492 *nullæ*, 924 *ætate*.
- **2495 catchword *PSAL.***: the mark after *L* is a low stop with a faint dot above it (perhaps *PSAL;*); written
  *PSAL.* as the Psalm headings print it (please look).
- Vote garbles fixed: 2467 *sie*, 2468 *irafcur*, 2469 *raids, quoniamde me non redte*, 2470 *toctiti ellis, sicut
  metu*, 2471 *::i fiimifc feptemtauros, »*, 2472 *ariefes … lobum*, 2473 *, ac facrifkiura pro vobil*, 2474
  *etlobns mens provobisora-*, 2475 *bit.et … cius*, 2476 *vtveura meretor*, 2477 *nia,quiuon ieetede … li-*, 2478
  *cum co in ems*, 2479 *vicean*, 2480 *iSis, quxei*, 2481 *linguiasqucs-*, 2482 *. r.n^ulasque*, 2483 *#2 Ioua aiiicm
  lobum*, 2484 *f.rriiutiorcm*, 2485–2494 (col 0's halves taken off; *11a vt habueritquatu-*, *oidccimbataulum milia*,
  *ruinfex milia*, *lilies et tics filias, quarum vna*, *fiam , tertian] Qyercnappucaui*, *pares null\* … Ii*,
  *pfarum … #4 Vixit aute*, *res ad quartum genus, atque it*), 2495 *PSA*.

## Leaf 647 (p. 575): the Psalms, removed

Leaf 647 is wholly the Psalms (*PSALMORVM / LIBER I.*, Psalms 1–3 and the heading and summary of Psalm 4). **Removed
rows 2496–2573** (78 rows: *PSALMORVM* … *ctftti.*), none of them Job. Job ends on 646 col 1 with 42:17 *est.*
(row `+ 646 1 925`), followed only by the catchword *PSAL.* and the asterisk ornament; there is no *FINIS*.

## 1738's verse numbering against the KJV (where they differ)

| 1738 | KJV | Text (1738) |
|---|---|---|
| 39:36 | 40:3–4a | *At Iobus Iouæ respondens, tam vilis ego, inquit, quid tibi respondeam?* |
| 39:37 | 40:4b | *meam manum meo ori admoueo;* |
| 39:38 | 40:5 | *semel locutus … iterabo.* (1738's ch. 39 ends: 38 verses) |
| 40:1–19 | 40:6–24 | 1738 n = KJV n+5 (*ET Ioua Iobum ex turbine* = KJV 40:6) |
| 40:20–28 | 41:1–9 | *An tu balænam hamo trahes* … *vel ad eius conspectum consternere.* (ch. 40 has 28 verses) |
| 41:1–25 | 41:10–34 | KJV = 1738 n+9 (*NEmo tam ferox* = KJV 41:10; *Altissima quæque despicit* = KJV 41:34); ch. 41 has 25 verses |
| 42:1–17 | 42:1–17 | the same (no difference) |

Wikisource numbers the same as 1738 throughout this range. The `\c` rows: `\c 40` (2349), `\c 41` (2406) and `\c 42`
(2455) each stand where the page's *CAPVT XL.*, *XLI.*, *XLII.* do; none added, moved or renumbered.

## Speeches and layout

Running prose in two justified columns throughout; no verse lines, no speech marks. God's speeches (40:1, 41:1)
and Job's last answer (42:1, *HIc Iouæ respondens Iobus:*) open their chapters with three-line drop capitals. The
one indent is 42:7 *Postquam huiusmodi verbis* (2462), where the narrative resumes after Job's answer: a paragraph.

## Omission check

Each verse read against the KJV, Wikisource and 1750: the page has every clause of 39:36–42:17 (KJV 40:3–42:17).
What the vote had lost (all restored as `+` rows): on 645, col 0's first two lines and last line, col 1's last text
line and catchword, and *pactim* (41:8); on 646, col 0's lines 23–25, 27, 30, 31, 33, 36 and col 1's lines 12–21,
32, 34, 38, 40, 41, 43, 44 (the vote read across the columns), with note b.

## Wording doubts

- 646 col 1, 920 (42:14): **1738 *Iemiam***; 1750 *Ieminam*, Wikisource *Jeminam*. Kept as printed.
- 645 col 0, 2374 (40:13): 1738 *tubi* (the vote *rubi*). 645 col 1, 2409 (41:1): 1738 *resistere quis possit*
  (Wikisource *resistat*). 645 col 1, 2394 (40:23): *tecnm*, a turned letter for *tecum*.
- Wikisource against the page, where the page is clear (not doubts about 1738): 41:15 *saxo* (Ws *saxum*), 41:22
  *ollæ* (Ws *olla*), 42:11 *inuexerat* (Ws *innexerat*), 42:12 *balantum* (Ws *balantium*), 42:9 *iuerunt* (Ws
  *ierunt*).

## Uncertain (please look)

1. 2394 *tecnm* (40:23): turned *u*, or a battered *u*?
2. 2380 *restribus.* (40:16): faint stop, written as a full stop.
3. 2387 / `+ 645 0 902`: verses 40:19 and 40:20 placed by sequence and sense (the gutter cuts both numerals).
4. 2439 *hastæ* (41:17): the æ faint (Wikisource *haste*, 1750 *hastae*).
5. 2465 note c *regere*: battered type, the *e* clogged (could be taken for *rogere*).
6. 2495 catchword *PSAL.*: perhaps *PSAL;*.

## Summary (rows 2346–2573)

183 rows written: 148 of the vote's 228 rows in range plus 35 added; 80 removed.

- Leaf 645: 96 rows (all 87 voted rows, 9 added: col 0 lines 1, 2 and the last, notes u, x, y; col 1's last line,
  catchword *poris*, note z).
- Leaf 646: 87 rows (61 of its 63 voted rows, 26 added: col 0's eight lost lines 900–907 and note b 908; col 1's 17
  lost lines 909–925). Removed 2466 (running head) and 2491 (a duplicate of 2490's line).
- Leaf 647: removed rows 2496–2573 (78 rows), all the Psalms (*PSALMORVM*, Psalms 1–3, Psalm 4's heading).

Nearly every kept row changed from the vote (verse numbers placed again, letters, æ/œ, calls and asterisks taken out,
the cross-column joins taken apart). Verses: 1738 39:36 (end) – 42:17 = KJV 40:3 – 42:17. **Job ends on 646 col 1**
(p. 574) with 42:17 *senex Iobus et plena ætate mortuus / est.*, then the catchword *PSAL.* and an asterisk ornament;
no *FINIS*.

---

