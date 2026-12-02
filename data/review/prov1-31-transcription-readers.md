# Proverbs 1–31, phase 1: the readers' notes

The eight readers' notes as written (2026-12-01 to 2026-12-02), three leaves each, for `prov1-31-transcription.md`.
Row numbers are those of `data/witnesses/read-1738/Prov1-31.voted.tsv` (and of the `row` column of
`Prov1-31.corrections.tsv`); verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and `merge.py` are in
`data/review/prov1-31-readers/`; the aligners' brief and reports are `ALIGN.md`, `align-1.md` and `align-2.md` there.

## Settled by Claude after the reading (2026-12-01 to 2026-12-02)

Each place looked at on the page image (`sources/archive/crops/1738-page-0LLL.jpg`), the line cut out at 2–3× and the
doubtful mark at 4–6× with ffmpeg, beside sure stops and commas on the same column. The rule for stops, applied
throughout: a comma in this type has a heavy curved tail well below the line (*seruus, qui,* on 739); a round point
sitting on the line is a full stop, even with a thin hairline hook (*impii.*, *isto.*, *dent.* on 739).

- **Corrected** (`merge.py` `FIXES`, re-merged, both drafts rebuilt): row 259 (4:27, 720 col. 1) ***maleficio,***: a
  comma, its tail dropping below the line as *flecte,*'s in the row above, unlike the round point of *G.* beside it
  (4×; the reader had a full stop).
- **Looked at and kept as the readers read them**:
  - stops: 16 no stop after *intelligendas*; 195 *gratiam,*; 466 *copia.*, 468 *rens.*, 491 *conferenda.* (points with
    a tiny hook, much shorter than *inferos,*'s tail); 619 *deprehendetur.* (a hairline hook, beside *oculo,*'s
    heavy comma); 678 *liberant.* (faint); 838 *mortem.*, 1241 *canities.* (hooked points); 1285 no stop after
    *irritabili* (the wide space is before the footnote call); 1804 *reprimit.* and 1827 *familias.* (hairline
    hooks, against the heavy commas of *seruus, qui,* on the same column); 1914 *rex* with no stop; reader 07's
    commas at verse ends (*inexplicabilis,*, *H,*, *pronuntiata,*, *stupiditas,*: each tail drops below the line,
    beside the sure full stop of *infamis.*);
  - letters and marks: 465 *multornm* (a misprint, printed so); 573 the roman *G.* (the text's words keep no
    roman/italic difference); 695 *iusti-*: the mark over the first *i* is a flattened, damaged dot (no accent is
    possible on that consonantal *i*); 765 *mendacia*'s low *i*; 774 *seri-/nam* (a long s with no crossbar at 8×:
    a misprint for *ferinam*); 860 *entibus*: a stray tick beside the dot; 981 *participare*: a hairline beside the
    first *i*'s dot, not an accent (an accent on that syllable would make no sense); 1160 *si siueris* (both long
    s); 1505 *quoqué* (a clear acute over the *e*, printed so); 1619 *sundæ* (a long s with no crossbar);
  - footnote calls (they come out of the text either way): 925 an italic *b* by its look (15:27; the reader wrote
    *h* by the sequence); 1939's call before *Strenuam*.
  - verse starts a line from their numeral (6:4, 14:22, 20:19, 31:5) and verses whose numerals the gutter cuts
    (16:12–21, 19:11, 25:14–30, 26:10–20, 31:5–16): the aligners moved every verse to the KJV's starts in any case.
- **Paragraphs** (`data/decisions/Prov.orig.tsv`): see `prov1-31-transcription.md`.

---

# Reader 01: rows 2–262 (Proverbs 1:1 *SOLOMONIS* – 4:29 *Ipse*, catchword *vero*), leaves 718–720

Every row was read on the whole page images (`1738-page-0718/0719/0720.jpg`). Each column was cut into bands of about
nine lines at 1.45–1.5× with ffmpeg, and doubtful letters, stops, footnote calls and letters and the margin numerals
were zoomed at 3–9× (raised contrast where faint). The reading sheets were used only for a few f/ſ checks. The vote's
labels match the pages on 718 and 720; **leaf 719's vote is broken** (below). 1750 (`sources/archive/1750/text.txt`
lines 92530–92930) is a line-for-line reprint of these pages (same line breaks, same margin numbers). I used it only
as a check on wording, on the margin numbers and on the stops: every place where its stops differ from my reading was
zoomed on 1738's page.

## Leaves and what is on them

- **718** (p. 646, verso; running head *Cap. 1.*, not in the vote): title *SOLOMONIS PROVERBIA*, *CAPVT I.*, and its
  italic summary (*Qui sit verbi diuini vsus. Qui verus Dei timor. Querelæ sapientiæ a cunctis neglectæ.
  Subsannatorum excidium.*), none of them in the vote. Col. 0: rows 3–38 (1:1 *SOLOMONIS* – 1:17 *ante oculos*).
  Col. 1: rows 39–78 (1:17 *cuiusquam alati.* – 1:32 *mali.*), then the catchword *CA-* (row 79). Footnotes *n) o) p)*
  in three lines across the page foot, which the vote lacks, are added as `+ 718 1 900–902`.
- **719** (p. 647, recto; *Cap. 2. 3.*): col. 0 has *CAPVT II.* (`\c 2`, row 80) and its summary, then rows 82–124
  (2:1 *MI fili* – 2:22 *terminabuntur.*), 42 lines. Col. 1 has *CAPVT III.* (`\c 3`, row 127) and its summary, then 43
  lines (3:1 *FIli mi* – 3:21 *fili, ne recedant ab oculis tuis, tene*). Foot: footnotes *q)–u)* in two lines (the
  vote's rows 125–126), then the signature *S s 4* and the catchword *ratio-* (rows 167–168).
- **720** (p. 648, verso; *Cap. 3. 4.*): col. 0 has rows 169–197 (3:21 *rationem ac industriam* – 3:35 *auferent
  infamiam.*), a rule, *CAPVT IIII.* (`\c 4`, row 198) and its summary (not in the vote), then rows 199–212 (4:1
  *AVdite* – 4:6 *et te con-*). Col. 1 has rows 213–261 (4:6 *seruabit* – 4:29 *Ipse*), then the catchword *vero* (row
  262). Footnotes *x) y) z) a)* in two lines across the foot, not in the vote, are added as `+ 720 1 900–903`.

**Leaf 719's vote.** For col. 0 lines 12–13 and 26–28, the vote joined each col.-0 line to the col.-1 line beside it:
row 93 = *scientia est atque prudentia, isque* + *in omnibus tuis actionibus agno-*; row 94 = *probis profectum
referuat, prote-* + *sce, et is tua diriget instituta. Ne*; row 108 = col. 0 line 26 a second time + col. 1 line 26
(*castigat. O felicem hominem, qui*, which is also row 151); row 109 = *tes in peruersitate mala: qui pra-* +
*sapientiam prudentiamque inuenit*; row 110 = *uis perditisque sunt moribus et in-* + *ac obtinuit: nam melior est
eius*. I kept each row's col.-0 half in the row, **removed row 108** (both halves are rows 107 and 151), and added the
four col.-1 lines where they stand on the page, as `+ 719 1 900` (*in omnibus … agno-*), `901` (*sce, et is … Ne*),
`902` (*sapientiam prudentiamque inuenit*) and `903` (*ac obtinuit: … eius*). For that reason 719's footnotes are
numbered 904 and up (rows 125–126 keep their labels, `719 0 98/99`).

**Chapter rows.** `\c 1` (row 2), `\c 2` (80), `\c 3` (127) and `\c 4` (198) each stand where the page's *CAPVT*
stands, so all are kept.

## Verse numbers

Margins: 718 col. 0 on the left (outer edge) and col. 1 on the right (outer edge), both clear. 719 col. 0 is on the
left (gutter), and its numerals are legible beside the bleed of the facing page. 719 col. 1 is on the right, clear,
its numerals set about half a line low. 720 col. 0 (left) and col. 1 (right) are both clear. In ch. 4 on 720 the
numerals also sit about half a line low (e.g. *2* between *tiam intenti. Nam bonam* and the next line), so I read each
one against the line just above it. No numeral is cut or misprinted. The vote's numbers were wrong almost everywhere
(e.g. its `#5` before *pientum*, `#19 Ioua`, `#1 mors impiorum`), so I placed every `#N` again. 1750 has the same
numbers on the same lines throughout.

- **Ch. 1** (1738 numbers 32 verses, the KJV 33): **1** *SOLOMONIS* (3), **2** *Ad sapientiam* (5), **3** *ad
  adipiscendam* (7, after the comma and wide space), **4** *Ad conci-/liandam* (9), **5** *Audiendo* (12), **6** *ad
  sententias* (14), **7** *Iouæ me-/tus* (16; no stop before it, see below), **8** *Audi* (19), **9** *nam ea* (21),
  **10** *Fili mi* (23), **11** *si dicent* (24), **12** *eos viuos* (27), **13** *omne genus* (29), **14** *tu sortem*
  (31), **15** *fili mi* (33), **16** *quorum pedes* (35), **17** *Frustra* (37), **18** *Illi quidem* (39), **19**
  *Eiusmodi* (42), **20** *Vociferatur* (44), **21** *clamat* (46: the numeral beside *tiores turbas: clamat in
  porta-*, the line's only start), **22** *quousque* (48), **23** *Conuertite* (51), **24** *Quandoqui-/dem* (54), **25**
  *et omne* (57), **26** *Quum vene-/rit* (61), **27** *quum vos* (64), **28** *tunc in-/uocantes* (65), **29**
  *quoniam exosi* (68, the line start; the line has no other wide space), **30** *Itaque* (72), **31** *Nam imperitos*
  (74), **32** *At qui* (76).
  **Against the KJV** (for `versify`): 1738's 20 runs to *apud frequentiores turbas* (KJV 21a), and its 21 starts at
  *clamat*. 1738's 25 = KJV 25–26. 1738's 26 (*Quum venerit … vestrum*) and 27 (*quum vos inuaserit angustia atque
  necessitas*) = KJV 27. 1738's 29 = KJV 29–30, and 30–32 = KJV 31–33.
- **Ch. 2** (22 verses, as the KJV): **1** *MI fili* (82), **2** *præbens* (84), **3** *Nam si* (86), **4** *si eam*
  (88), **5** *ita Iouæ* (90), **6** *Etenim* (91), **7** *isque* (93), **8** *mores* (95), **9** *Ita* (97), **10** *Si
  tibi* (99), **11** *te solertia* (101), **12** *te contra* (103), **13** *qui, omissis* (105), **14** *qui malefacere*
  (107), **15** *qui pra-/uis* (109), **16** *Te ab aliena* (111), **17** *quæ iuuentutis* (113), **18** *cuius domus*
  (115), **19** *qui ei* (117), **20** *Vt bonorum* (119), **21** *Nam probi* (121), **22** *At impii* (122).
- **Ch. 3** (35 verses, as the KJV): **1** *FIli mi* (128), **2** *nam tibi* (130), **3** *Noli* (132), **4** *et gra-/tiam*
  (134), **5** *Confide* (137), **6** *eum* (138), **7** *Ne* (+901), **8** *erit hoc* (140), **9** *Hono-/ra* (142), **10**
  *et im-/plebuntur* (144), **11** *Iouæ disciplinam* (147), **12** *nam, quem* (149), **13** *O felicem* (151), **14**
  *nam melior* (+903), **15** *Ea est* (153), **16** *Ei ad dextram* (156), **17** *Eius viæ* (158), **18** *Ea vitalis*
  (160), **19** *Sapientia Ioua* (162), **20** *Eiusdem* (164), **21** *Mi / fili* (165), **22** *et hæc* (169), **23**
  *Ita tutus* (171), **24** *si cubabis* (172), **25** *Non tu* (174), **26** *Nam Ioua* (176), **27** *Ne alteri* (178),
  **28** *ne alteri dicito* (180; it runs on through *G. nescis enim, quid crastina pariet.*), **29** *H. Ne machinare*
  (184), **30** *Ne / contende* (185), **31** *Ne æmulare* (188), **32** *nam ab improbis* (190), **33** *Infelicitat*
  (192), **34** *Derisoribus* (194), **35** *Glo-/riam* (195: the numeral beside *et facit humilibus gratiam, Glo-*,
  whose opening words end 34).
- **Ch. 4** (1738 numbers 29 here, the KJV 27): **1** *AVdite* (199), **2** *Nam bonam* (201), **3** *Nam, quum* (204),
  **4** *concipe* (207: the numeral beside *di verbis: concipe mente dicta*; placed after the colon and wide space, as
  in 1750. KJV 4 begins at *erudiebat me*, in 1738's 3), **5** *Compara* (209), **6** *Ne eam* (212), **7** *Principio*
  (214), **8** *Eam extolle* (216), **9** *Addet* (218), **10** *Audi* (220), **11** *Nam / H. per* (223), **12**
  *quum* (225), **13** *Ita teneto* (228), **14** *Per impiorum* (230), **15** *Eam euitato* (232), **16** *Etenim* (233),
  **17** *vescuntur* (236), **18** *At iustorum* (238), **19** *Impiorum* (241), **20** *Fili / mi* (242), **21** *Ne
  recedant* (244), **22** *Nam hæc* (246), **23** *O-/mni* (248), **24** *Aufer* (250), **25** *Oculos* (253), **26**
  *Libra* (255), **27** *Nec ad dextram* (257), **28** *G. L. Dex-/tras* (259), **29** *Ipse* (261; it continues on 721,
  *vero diriget …*, reader 02). 1738's 28–29 are the Greek and Latin addition after KJV 4:27, which has no KJV verse.
- Where a verse opens with Castellio's mark (3:29 *H. Ne*, 4:28 *G. L. Dex-*), I put `#N` before the mark, as Esther's
  reader 02 did. At 4:11 the mark follows the first word (*Nam / H. per*), so the row reads `#11 Nam` and the next
  line starts with *H.* as printed.

## Letters lost in the gutter or to the paper

No text letter is lost. Worn letters, read by the sense and by 1750: row 100 *mente* (the *t* faint, so it looks like
*menie*), row 137 *toto* (the middle *t* damaged, so it looks like *to:o*), row 229 *vita* (the *t* faint), row 166
*ne* (zoomed at 8×: two stems with foot serifs and the arch worn away; an *n*, not a turned *u*).

## Misprints and odd forms kept as printed

- Row 16 **no stop after *intelligendas*** (1:6–7, *sapientum intelligendas Iouæ metus*): zoomed at 4×, there is only
  a wide space and a faint grey spacing mark, with nothing inked. 1750 has a comma there.
- Row 41 *insidentes.* (1:18 *suam ipsorum vitam insidentes*): printed so, and 1750 agrees. *insidiantes* would be
  expected by the sense, so it is perhaps a misprint; kept.
- Row 52 *quæ* (1:23 *meam, quæ vos adflabo spiritu meo*): printed so, and 1750 agrees; kept.
- Row 165 ***fluit*** (3:20 *et rore fluit æthera*): the vote read *Suit* and 1750's OCR *fuit*. The page has *fl*
  (an *l* clearly follows the long letter), so it reads *fluit*.
- Row 193 *sedes* (long s), not *Pedes* (the vote) or *fedes*.
- Row 189 *eligito:*: the colon is italic, as printed (the vote had *;*).
- Row 195 ***gratiam,*** (3:34, before 35 *Gloriam*): at 8× the stop has a clear curved tail, so I read a comma (1750
  has a comma too).
- Row 259 ***maleficio.*** (4:27, before *G. L.*): at 9× a dot with a short tail, like the stops after *G* and *L*, so I
  read a full stop (1750 the same). Please look.
- Row 4 *sententiæ,*: a comma (zoomed at 5×). 1750's OCR has a full stop.
- f and long s, each zoomed at 5–6× and decided by the crossbar (a nub on the left only = ſ): 21 *de-/sere*, 26
  *insontes* and *sine*, 31 *sortem*, 155, 179, 182 and 187 *sit*, 186 *sine*, 257 *sint*: all long s.
- Commas set without a following space, kept: 77 *aget,quietus*; 89 *pecuniam,quæres*. Row 23 *mi, si*: the page
  has *mi , si* (a space on each side of the comma), written *mi, si*.
- Tight settings written with their space: 33 *cum eis*, 83 *ac apud*, 117 *qui ei*, 122 *in ea* and *At impii*, 133
  *eas et*, +903 *ac obtinuit*, 250 *ex ea*.
- Spaces before stops dropped (e.g. 14 *rat ,*, 22 *am ,*, 61 *vester.*, 154 *pretiosior ,*).
- Line-end hyphens printed as a raised dot (e.g. 85 *pruden·*, 209 *com·*, 216 *i·*) are written as hyphens.
- Stray marks that are not text: a speck between *ue* and *tuæ* (row 138); a mark after *tibi* (row 140); a pale grey
  spacing sort between *clamat* and *in* (row 46, not a comma, though 1750 has one); a dot under *verbis* (row 243).

## Paragraph indents and drop capitals

There is no indented line on the three leaves (each column's left edge checked). Drop capitals: row 3 *SOLOMONIS* (S
over three lines; the rest of the word in capitals), row 82 *MI* (M over three lines, then a capital *I*), row 128
*FIli* (F over three lines), row 199 *AVdite* (A over three lines).

## Footnotes

Each call (a small italic letter in the text) is taken out of the row, and each note is a `%` row after the leaf's
col.-1 text and before its catchword.

- **n)** (718; call in col. 0, row 37, before **Frustra**: 1:17 *Frustra autem tenditur rete …*): `% n) vt auis visum
  rete volatu, sic tu malorum insidias præmonitus facile potes effugere.`
- **o)** (718; row 39, before **Illi quidem**, 1:18): `% o) Malum consilium consultori pessimum.`
- **p)** (718; row 73, before **suisque** [*consiliis*], 1:30): `% p) dignas suis conatibus pœnas dabunt.`
- **q)** (719; row 113, before **iuuentutis suæ ducem**, 2:17): `% q) primum maritum.` (row 125)
- **r)** (719; row 114, before **fœderis Dei sui**, 2:17): `% r) fidei coniugalis,` (row 126; the stop has a tail, so
  I read a comma)
- **s)** (719; row 118, before **vitæ vias adsequatur**, 2:19): `% s) mortem euadat,` (a comma by the tail, as at r)
- **t)** (719; row 160, before **Ea vitalis arbor**, 3:18): `% t) salutaris.` (a raised point, written as a full stop)
- **u)** (719; row 164, before **finduntur**, 3:20): `% u) terra fruges per meatus suos parit.`
- **x)** (720; row 178, before **Ne alteri suum bonum denega**, 3:27): `% x) Et benefaciendum, et cito benefaciendum
  est.`
- **y)** (720; row 236, before **vescuntur enim pane impietatis**, 4:17): `% y) viuunt impie.`
- **z)** (720; row 251, before **prauitatem oris**, 4:24): `% z) prauam orationem.`
- **a)** (720; row 259, before **maleficio**, 4:27): `% a) Gr. mala via.`

The footnote type is heavily inked. The stops at *pessimum.* (o), *coniugalis,* (r) and *euadat,* (s) are hard to
tell apart (see below). The letters run n–u, x, y, z, then a, b … again from 4:27 (there is no *w*).

## G./L./H. marks and asterisks

- 3:28 row 183 *G. nescis enim, quid crastina pariet.* and 3:29 row 184 *H. Ne machinare* (the Greek line, closed by
  *H.*).
- 4:10 row 222 *anni, G. vt / multas habeas viuendi vias.* and 4:11 row 224 *H. per sapientiæ viam*.
- 4:28 row 259 *G. L. Dex-/tras enim vias nouit Deus, sinistræ vero sunt peruersæ.* and 4:29 *Ipse …*; the closing
  *H.* falls on 721 (1750 has *… promouebit. H.*).
- All marks are italic, kept as printed. There are no asterisks on these leaves.

## Rows lost, added, removed

- **Removed (3)**: row 81 (719/0/5, `#1 mors impltrum.`), the last line of ch. 2's summary (*… Piorum vita, mors
  impiorum.*); row 108 (719/0/63), the duplicate join described above; row 168 (719/1/97, `4 ratto-`), whose content
  (*4 ratio-*) went into row 167, now `% Ss 4 ratio-`.
- **Added (14)**: on 718, footnotes n), o), p) (`+ 718 1 900–902`); on 719, the four col.-1 lines the vote had joined
  to col.-0 rows (`+ 719 1 900–903`) and footnotes s), t), u) (`+ 719 1 904–906`); on 720, footnotes x), y), z), a)
  (`+ 720 1 900–903`).
- **Changed into `%` rows**: 79 `% CA-`, 125 `% q) …`, 126 `% r) …`, 167 `% Ss 4 ratio-`, 262 `% vero`.
- Lines whose words the vote garbled, rebuilt from the page: nearly all, e.g. 3 (*iOLOMONIS*), 16, 23, 25–26, 42, 50,
  57, 59, 62, 72, 82–89 (the drop capital and the gutter numerals mixed into the text), 93–94, 109–110, 125–126, 165,
  169, 180–181, 185, 199–201, 232, 236, 251, 259.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording throughout my range (1750 is a page-for-page reprint), apart from OCR noise and
spelling. 1750's OCR *perdat* (1:32) and *vitaque* (3:2) are noise or 1750's own: 1738 prints *perdet* and *vitæque*.
1738's *insidentes* (1:18) and *quæ vos adflabo* (1:23) read oddly against the sense, but 1750 has both, so they are
kept as printed (above).

## Omission check (against the BSB/KJV)

Each verse was read against the KJV/BSB. Every clause of 1:1–33, 2:1–22, 3:1–35 and 4:1–27 is present (Castellio
condenses a little, e.g. 1:9 *capiti gratiam, colloque torquem*, but nothing is lost). 1738 adds, beyond the
Hebrew, the Greek clauses at 3:28 (*nescis enim, quid crastina pariet*, marked *G.*), 4:10 (*vt multas habeas viuendi
vias*, *G.*) and 4:28–29 (*Dextras enim vias nouit Deus …*, *G. L.*). No clause the page has is missing from my reading.

## Uncertain readings for Claude to check on the page

1. Row 259 *maleficio.* or *maleficio,* (720 col. 1, line 97): a dot with a short tail.
2. Row 195 *gratiam,* (720 col. 0, line 29): read as a comma (curved tail), though the verse ends there.
3. Footnote stops on 719: *r) fidei coniugalis,* and *s) mortem euadat,* (commas by their tails), *t) salutaris.* (a
   raised point); and on 718 *o) … pessimum.*
4. Row 16: no stop after *intelligendas* (1:6, before 1:7 *Iouæ*).
5. Leaf 719's split rows (93, 94, 109, 110 and the added `+ 719 1 900–903`) and the removed row 108: check that the
   merge keeps the page order.

## Summary

272 rows written: 258 of the vote's 261 rows in my range, plus 14 added. 222 rows changed from the vote. 3 removed
(81, 108, 168). 14 added (10 footnotes, 4 col.-1 lines on 719). Chapters: `\c 1`–`\c 4` kept where the page's *CAPVT*
stands.

---

# Reader 02: rows 263–541 (Proverbs 4:27 end *vero diriget tuas semitas* – 8:35 *et obtinet a*), leaves 721–723

Every row was read on the whole page images (`1738-page-0721/0722/0723.jpg`), each column cut into eight bands at
1.4× with ffmpeg, and at 3–8× (raised contrast where faint) for doubtful letters, stops, footnote calls and letters,
marks and the margin numerals. The reading sheets were not needed: the vote's row labels were checked against the
pages instead (two places where the OCR ran the two columns together are set out below). 1750
(`sources/archive/1750/text.txt` lines 92925–93300) used only as a check on wording and on margin numbers; BSB/KJV/
Vulgate for the omission check.

## Leaves and what is on them

- **721** (p. 649, recto, running head *Cap. 5. 6. PROVERBIA.*, not in the vote): col. 0 rows 263–264 (4:27 end
  *vero diriget … promouebit. H.*), rule, *CAPVT V.* (`\c 5`, row 265) and its italic summary (*Fornicatio vitanda.
  Profusio mala. Desides incusati. Coniux diligenda.*, not in the vote), rows 266–305 (5:1 *FIli mi* – 5:20 *cur in
  gremio non*). Col. 1 rows 306–313 (5:20 *tuæ hæreas?* – 5:23 end *insaniam.*), rule, *CAPVT VI.* (`\c 6`, row
  314) and its three-line summary (the vote had its last two lines as rows 315–316: removed), rows 317–350 (6:1 *FIli
  mi* – 6:17 *Homo improbus, vir nequam, ore*). Footnotes *b) c) d) e)* across the page foot in three lines (not in
  the vote → added `+ 721 1 900–903`). Foot of col. 1: signature *Ss 5* and catchword *per-* (vote rows 351 `Ss` and
  352 `5 per-`): written as one row, `351 % Ss 5 per-`; row 352 removed (merged).
- **722** (p. 650, verso, *SOLOMONIS Cap. 6. 7.*): col. 0 52 lines (6:17 *peruerso graditur* – 6:33 *plagas et
  igno-*); col. 1 6 lines (6:33 *miniam* – 6:35 end *dones, renuit.*), rule, *CAPVT VII.* (`\c 7`, row 405) and its
  summary (*Ad sapientiam exhortationes, scorti discrimina, ingenia, in ea re præsidium.*, not in the vote), rows
  406–442 (7:1 *FIli mi* – 7:18 *Ad-/es, circumfundamur amplexibus*). Footnotes *f) g) h) i) k)* across the foot in
  four lines (vote rows 444–446 and 397). Catchword *vsque* (723 opens *vsque in crastinum*), no signature: vote row
  443 (`vsque`, which the vote had as a text row) → `% vsque`.
  **The OCR ran the two columns' first lines together**: vote rows 398–400 (722/1/4–6) each held col. 0's line *and*
  col. 1's line beside it (`! g peruerso graditur , oculis adnuit, mimam inuenit , eius probro nura-` etc.). Rows
  398–400 keep col. 1's lines (*miniam inuenit …*, *quam delendo …*, *tione furens …*, as their labels say); col.
  0's three lines (*peruerso graditur …*, *loquitur pedibus …*, *peruersitate mentis …*) added as `+ 722 0 900–902`
  before row 353. Col. 1's fifth line was split by the vote into rows 403 (*tiomsrationem;*) and 402 (*et quamuis
  multa*): written whole in row 403, row 402 removed (merged). Ch. 7's second line was split into rows 407
  (*prxceptaapud reconde.*) and 408 (*Cu-*): written whole in row 407, row 408 removed (merged).
- **723** (p. 651, recto, *Cap. 7. 8. PROVERBIA.*): col. 0 rows 447–468 (7:18 *vsque in crastinum* – 7:26 end
  *defe-/rens.*), rule, *CAPVT VIII.* (`\c 8`, row 469) and its summary (*Sapientiæ elogia.*, not in the vote), rows
  470–492 (8:1 *CLamat* – 8:12 *et solertiæ co-*). Col. 1 rows 494–541 and two added lines (8:12 *gnitionem inueni*
  – 8:35 *et obtinet a*). **The OCR joined col. 1's lines 7–8** (*Melior est meus fructus auro atque* / *obrizo,
  meusque prouentus argen-*) **onto col. 0's rows 460–461**: removed from those rows and added in col. 1 as `+ 723 1
  900–901`, between rows 506 and 507. Footnotes *l) m)* in one line across the foot (not in the vote → `+ 723 1
  902–903`). Catchword *Ioua* (8:35 *obtinet a / Ioua fauorem*; 724's first vote row reads *ve fauorem*), no signature: vote row 493 (`„ si. : Ioui`, labelled
  723/0/100) → `% Ioua`, its column corrected to 1 (it stands under col. 1).

**Chapter rows.** `\c 5` (265), `\c 6` (314), `\c 7` (405), `\c 8` (469) each stand where the page's *CAPVT* stands:
kept.

## Verse numbers

Margins: 721 col. 0 in the gutter (left), 1–9 clear, 10–20 cut to their last digit (*o, 1, 2, 3, 4, 5, 5?, 7, 3,
), )*); 721 col. 1 right (outer), clear; 722 col. 0 left (outer), clear; 722 col. 1 right (gutter), 39 and 40 half
cut (*3!*, *4c*), the ch. 7 numerals clear but set about half a line low (each between its line and the next; read
with the line above, where the stop and wide space are); 723 col. 0 left (gutter), 19 and 20–26 cut to their last
digit (*9, .o, .1 … .6*); 723 col. 1 right, clear. Every `#N` placed again (the vote's numbers were often a verse
off, e.g. ch. 5 from v. 11 on and ch. 7 from v. 4). 1750 has the same numbers at the same lines throughout.

- **Ch. 5** (23): **1** *FIli* (266), **2** *vt industriam* (268, numeral beside *dentiæ*), **3** *Nam fauo* (270),
  **4** *sed eius* (272), **5** *Eius pedes* (274), **6** *Vitæ* (276), **7** *Quare* (278), **8** *Procul* (280),
  **9** *ne honorem* (282, line start), **10** *Ne tuis* (283), **11** *et tu postremo* (286, after the wide space),
  **12** *atque ita dicas* (288, line start; the vote had *cur odi*), **13** *nec magistrorum* (290), **14** *pro-/
  pemodum* (292), **15** *Bi-/be* (294), **16** *sca-/teant* (296), **17** *quos* (298), **18** *Sit tuus* (299),
  **19** *amabili cerua* (301), **20** *Cur autem* (304), **21** *quum ob oculos* (306), **22** *I-/pse* (308), **23**
  *moriturus* (311).
- **Ch. 6** (1738 numbers 40: the Greek additions after KJV 8 and 11 are numbered in, so 1738 9–12 = LXX 8a–c, 13 =
  KJV 9, 14 = 10, 15 = 11, 16 = LXX 11a, 17 = KJV 12 … 40 = KJV 35): **1** *FIli* (317), **2** *irre-/titus* (318),
  **3** *Hoc agedum* (320), **4** *i, insta* (322: the *4* stands beside *ris in alterius manum, i, insta,*; placed
  after the wide space before *i*; by the KJV/Vulgate the verse begins a line later at *ne concede*: the aligners
  may move it), **5** *elabere* (325), **6** *Adi formicam* (327), **7** *quæ* (328), **8** *condit* (330), **9** *G.
  Aut apem* (332), **10** *Cuius* (335, line start), **11** *eaque* (336), **12** *et quamuis* (338, line start),
  **13** *H. Quousque* (340), **14** *Paul-/lisper* (341), **15** *veniet tibi* (344), **16** *G. L. Sin* (346), **17**
  *H. Ho-/mo* (349), **18** *peruerso* (+722/0/900), **19** *peruersitate* (+722/0/902), **20** *Itaque* (354), **21**
  *Sex ac* (356), **22** *elatos* (358), **23** *mentem* (361), **24** *falsiloquum* (363), **25** *Retine* (365),
  **26** *Ea sem-/per* (367), **27** *Hæc te* (369), **28** *in hac* (371), **29** *vt a mala* (374), **30** *neue*
  (376), **31** *Nam meretrix* (378), **32** *Sci-/licet* (381), **33** *Aut ingredie-* (384), **34** *Sic est* (386),
  **35** *Non tractatur* (389), **36** *Deprehensus* (392), **37** *Qui cum* (394), **38** *plagas* (396, after the
  wide space), **39** *Nam obtrecta-* (399), **40** *nullius* (401).
- **Ch. 7** (1738 numbers 26 against the KJV's 27: its 19 covers KJV 19–20, so 1738 20 = KJV 21 … 26 = KJV 27):
  **1** *FIli* (406), **2** *Cu-/stodi* (407), **3** *Ea* (411), **4** *Adpella* (413), **5** *cauendo* (415), **6**
  *Quum per* (417), **7** *vidi* (419), **8** *transeuntem* (422, line start), **9** *et versus* (423), **10** *Et
  ecce* (426), **11** *Garrula* (428), **12** *nunc in foro* (430), **13** *hæc illum* (432), **14** *rem diuinam*
  (434), **15** *ideo-/que* (435), **16** *Stragulis* (438), **17** *Suffiui* (440), **18** *Ad-/es* (441), **19**
  *Nam vir* (448), **20** *Hac orationis* (451: the *o* of *20* beside *domum ad solemnem diem. Hac*; the KJV's 20
  *ferens secum fiscum* is two lines up, with no numeral; 1750 the same), **21** *vt bos* (455, line start), **22**
  *donec* (456), **23** *Quamobrem* (460), **24** *Noli* (461), **25** *Nam multos* (463), **26** *Eius domus* (466).
- **Ch. 8** (to v. 35): **1** *CLamat* (470), **2** *in tumulorum* (471), **3** *in vrbis* (474, line start), **4** *Ad
  vos* (475), **5** *Discite* (477), **6** *Audite* (478), **7** *Nam vera* (480), **8** *Inest* (482), **9**
  *suntque* (484), **10** *Accipite* (486), **11** *Nam melior* (489), **12** *Ego sapi-/entia* (491), **13** *Iouæ
  metus* (494), **14** *Meum* (497), **15** *Per me reges* (499), **16** *Per me principes* (501), **17** *Ego
  amatores* (503), **18** *Me penes* (505), **19** *Melior* (+723/1/900), **20** *Per iustitiæ* (507), **21** *vt
  rem* (509), **22** *Me Ioua* (511), **23** *Ab omni* (513), **24** *Quum profunda* (515), **25** *Prius-/quam*
  (517), **26** *Quum non-/dum* (519), **27** *Quum cælum* (521), **28** *quum æthera* (524, line start), **29**
  *quum mari* (526, line start), **30** *ei ego* (529), **31** *et mihi* (532), **32** *Qua-/re* (533), **33**
  *au-/dite* (535), **34** *Beatus* (537), **35** *Nam, qui* (540).

**Marks and verse starts.** Where a verse opens with Castellio's mark (6:9 *G. Aut*, 6:13 *H. Quousque*, 6:16 *G.
L. Sin*, 6:17 *H. Ho-*), the `#N` stands before the mark, as in the Esther readers' files.

## Castellio's marks; asterisks

*H.* row 264 (end of ch. 4, after *promouebit.*); *G.* row 332 (6:9, the bee, LXX 6:8a–c); *H.* row 340 (6:13,
back to the Hebrew); *G. L.* row 346 (6:16, LXX/Vulgate 6:11a *Sin autem impiger fueris …*); *H.* row 349 (6:17).
All italic, kept as printed (row 340 *H.Quousque* set tight: space written). No asterisks on these leaves.

## Letters lost in the gutter

No text letters lost; only the gutter numerals (above). The far left of 721's scan shows the edge of the facing page
(its numerals *13–19*, *10–19*): not text.

## Misprints and odd forms kept as printed

- Row 465 ***multornm*** (7:26, for *multorum*): the letter after *r* has its arch at the top (an *n*, a turned
  *u*), and the final *m* is broken (6×). Written as printed; the vote had *multorum*. Please look (723 col. 0).
- Row 383 *vt non eius cremen-/tur* (6:27): the vote's *vt neu* is wrong; the page and 1750 *non*.
- Row 505 *in-/ueniunt* (u as printed; the vote *veniunt*); row 421 *iu-/uenes*; row 433 *sua-/uiata*; row 497
  *per-/uersum*; row 517 *gra-/uidi*: u as printed.
- Row 511 *principio sui instituti*: long s (the bar on the left only, 7×); row 514 *constituta fui*: f (crossed both
  sides).
- Row 456 *coercetur* without diaeresis (1750's OCR *coërcetur*).
- Row 441 *aloe et* (no diaeresis seen).
- Row 266 *meæ,*: a slanting stroke over the *m* (4×), not an accent: a stray; written *meæ*.
- Commas set without a following space, kept: 338 *sit,sic*, 514 *fui,principio*.
- Tight settings given their space: 296 *ex medio*, 300 *fons felix*, 340 *H. Quousque*, 349 *cul aufugiet*, 380
  *ipsa vnum*, 390 *vt adpetitio-*.
- Line-end hyphens printed as a short raised dot or dash (*iuuentu.*, *lepida.*, *quemad.*, *æ.*, *Ad.*): written
  as hyphens.
- **Hooked full stops**: rows 466 *copia.*, 468 *rens.* (end of ch. 7) and 491 *conferenda.* have a small baseline
  point with a short hook, much smaller than the true commas beside them (*inferos,* row 467, compared at 8×); read
  as worn full stops, as in Job's settlement. 1750's OCR has *deferens,* at the chapter end. Please look at 468.
- Italic colons (two slanted points), read at 4×: 430 *habitarent:* (the vote *;*), 434 *tur:*.
- Row 372 *versare, (nam*: the comma before the parenthesis is printed (1750 lacks it); row 374 *castigatio,)*.
- Row 490 *cum hac, quæcumque expetuntur,*: no comma after *quæcumque* (the vote had one).

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: row 266 *FIli* (5:1, F over
three lines), 317 *FIli* (6:1), 406 *FIli* (7:1), 470 *CLamat* (8:1, C over three lines).

## Footnotes (calls taken out of the text rows)

- **721** (across the foot, three lines; `+ 721 1 900–903`):
  - *b) mulieris non tuæ.* — call before **aliena** (row 270, 5:3 *fluunt ᵇ aliena labra*).
  - *c) contentus esto vxore tua, ex qua liberos non spurios procrees.* — call before **Bi-/be** (row 294, 5:15).
  - *d) si paullulum dormies. et item paullulum, et item paullulum, mul-tum dormies, qua pigritia fiet, vt tibi de
    improuiso egestas obrepat.* — call before **Paul-/lisper** (row 341, 6:14). The stop after the first *dormies* is
    a full stop (lower-case *et* follows), as printed; *mul-/tum* runs over the note's line end, written *mul-tum*
    as in earlier books' notes.
  - *e) copiosa.* — call before **vt fons** (row 347, 6:16 *veniet ᵉ vt fons*).
- **722** (four lines; vote rows 444, 445, 446, 397, and `+ 722 1 900`):
  - *f) quum sit ipsa vilissima.* — call before **quum valeat** (row 380, 6:31).
  - *g) periculosius est adulterare quam furari. Nam fur tantum pecunia, at adulter honore multatur et vapulat.* —
    call before **Non tractatur** (row 389, 6:35). In *adulterare* a short stroke stands over the second *a* (8×):
    a damaged sort or stray, not read as an accent. Please look.
  - *h) septuplo punitur pro grauissima pœna.* — call before **septu-/plum** (row 392, 6:36).
  - *i) scilicet si tantum est furatus, vt quadruplum soluens impendat omnia.* — call before **omnes** (row 393,
    6:36 *soluit vel ⁱ omnes suæ domus opes*).
  - *k) impudicæ.* — call before **illius** (row 423, 7:9 *et versus ᵏ illius ædes*).
- **723** (one line; `+ 723 1 902–903`):
  - *l) terram, quæ est in quoddam quasi caput et globum formata.* — call before **humi** (row 520, 8:26 *et fora et
    ˡ humi mundanæ caput*). After *formata* a hooked point and a speck: read as a full stop.
  - *m) cælum.* — call before **glo-/bum** (row 522, 8:27 *quum ᵐ globum supra profunda circinaret*).

## Rows lost, added, removed

- **Removed (5)**: rows 315–316 (721/1/59–60), the last two lines of ch. 6's italic summary (*Inuisa Ioue quæ sint.
  Ad verbum Dei / cohortatio. Fornicatio pessima.*); row 352 (`5 per-`, merged into 351 `% Ss 5 per-`); row 402
  (*et quamuis multa*, merged into 403); row 408 (*Cu-*, merged into 407).
- **Added (12)**: `+ 721 1 900–903` (footnotes b–e); `+ 722 0 900–902` (col. 0's first three lines, which the vote
  had run into rows 398–400); `+ 722 1 900` (footnote k); `+ 723 1 900–901` (col. 1's *Melior est meus fructus …* and
  *obrizo, meusque …*, which the vote had run into rows 460–461); `+ 723 1 902–903` (footnotes l, m).
- **Changed into `%` rows**: 351 (signature and catchword), 443 (`vsque`, catchword), 444–446 and 397 (footnotes
  f–i, rebuilt from the vote's garbled lines), 493 (`Ioua`, catchword; column 0 → 1).
- Lines rebuilt from the page where the vote lost or garbled words: 266–268, 270, 275, 289, 322–327 (*i,
  insta* … *Adi formicam*), 341, 346, 349, 360–372, 380, 383, 389–390, 398–404, 406–408, 417–426, 432–434, 439,
  447–451, 460–461, 465, 470–472, 482–486, 492–494, 499–501, 507, 511, 514–515 (the vote lost *ter-/ræ.* and read
  *Q-/uum*), 520–522, 528, 530, 534–539.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording throughout my range, spelling and OCR noise aside (1750's OCR *alienae labra* 5:3,
*fons mellis* 6:16, *aufugiat* 6:17, *Appella* 7:4, *coërcetur* 7:22, are its noise or spelling; 1738 prints
*aliena*, *messis*, *aufugiet* (seen at 3×), *Adpella*, *coercetur*). Nothing in 1738 looks misprinted against the
sense except *multornm* (row 465) and the chapter-end point (row 468).

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 5:1–23, 6:1–35 (with the LXX additions after 6:8 and 6:11, marked *G.*), 7:1–27,
8:1–35 (to *obtinet a*, continued on 724). Every clause is present: 6:17's three (eyes, tongue, hands), 6:18's two,
6:19's two; 7:20 *ferens secum fiscum pecuniæ, reuersurus domum ad solemnem diem* inside 1738's verse 19; 8:26's
*fora* and *humi mundanæ caput* (with note *l*). No clause the page has is missing from my reading, and the page
lacks nothing the Hebrew has (Castellio condenses, e.g. 6:1 *si alteri fideiusseris, et alii manum præbueris*).

## Uncertain readings for Claude to check on the page

1. Row 465 *multornm* (turned *u*?), 723 col. 0 line 35.
2. Row 468 *rens.* (end of ch. 7): hooked point read as a full stop; also 466 *copia.*, 491 *conferenda.*
3. Footnote *g)* on 722: the stroke over the *a* of *adulterare*.
4. Row 322: verse 4 placed at *i, insta* by the numeral's line; the KJV/Vulgate start is *ne concede* (row 323).
5. Row 451: 1738's 20 at *Hac* (KJV 7:21); the KJV's 7:20 has no numeral in 1738.

## Summary

286 rows written (274 of the vote's 279 in my range, 12 added); 228 of the vote's rows changed (text, verse numbers, and the
footnote and catchword rows); 5 removed (two summary lines, three merged); 12 added (three text
lines of 722 col. 0, two of 723 col. 1, seven footnotes). Chapters: `\c 5`, `\c 6`, `\c 7`, `\c 8` kept where the
*CAPVT* headings stand.

---

# Reader 03: rows 542–778 (Proverbs 8:35 end *Ioua fauorem* – 13:8 *pauper non audit*), leaves 724–726

Every row was read on the whole page images (`1738-page-0724/0725/0726.jpg`), each column cut into six bands at 1.5×
with ffmpeg, and at 4–16× (grey, raised contrast where faint) for doubtful letters, stops, footnote calls and letters,
marks and the margin numerals. The vote's row labels were checked against the pages; the reading sheets were not
needed. 1750 (`sources/archive/1750/text.txt` lines 93355–93745) used only as a check on wording and margin numbers;
BSB/KJV for the omission check.

## Leaves and what is on them

- **724** (p. 652, verso, running head *SOLOMONIS Cap. 9. 10.*, not in the vote): col. 0 rows 542–545 (8:35 end
  *Ioua fauorem* – 8:36 end *mortem a-/mant.*), rule, *CAPVT IX.* (`\c 9`, row 546) and its italic summary (*A IX.
  Capite ad XXXI. argumenta confici non possunt, ea est promiscuorum sensorum confusio.*, not in the vote), rows
  547–584 (9:1 *SApientia* – 9:16 *loco, vo-*). Col. 1 rows 585–599 (9:16 *cans iter* – 9:20 end *consequare. H.*),
  rule, *CAPVT X.* (`\c 10`, row 600) and its summary (*Solomonis sententiæ.*, not in the vote), rows 601–628 (10:1
  *FIlius* – 10:14 end *contusio.*). Footnotes *n)–s)* across the foot in three lines (not in the vote → `+ 724 1
  900–905`). Catchword *Diui-* (725 opens *Diuitis*), no signature: vote row 629 (`Diuj-`) → `% Diui-`.
- **725** (p. 653, recto, *Cap. 10. 11. PROVERBIA.*): col. 0 rows 630–666 (10:15 *Diuitis* – 10:32 end *scit.*),
  rule, *CAPVT XI.* (`\c 11`, row 667; **no summary**), then ch. 11's first seven lines, **all lost by the vote**
  (*FRaudulentam trutinam abomi-* … *sua perdit malitia. Nihil prosunt*): added as `+ 725 0 900–906`. Col. 1 rows
  668–714 (11:4 *opes tempore supplicii* – 11:26 *capiti fausta exo-*). Footnotes *t) u) x) y) z) a) b) c)* across
  the foot in four lines (not in the vote → `+ 725 1 900–907`). Catchword *ptant.*, set flush right under col. 1
  (726 opens *ptant. Qui bono*), no signature: vote row 715 (`ptant.`, a text row in the vote) → `% ptant.`.
- **726** (p. 654, verso, *SOLOMONIS Cap. 12. 13.*): col. 0 rows 716–725 and one added line (11:26 *ptant.* – 11:31
  end *improbus.*), rule, *CAPVT XII.* (`\c 12`, row 726; no summary), ch. 12's first three lines (lost by the vote →
  `+ 726 0 901–903`), rows 727–751 with five added lines (12:2 *Bonus* – 12:15 *audit consi-*). Col. 1 rows 752–777
  (12:15 *lium.* – 12:28 end *ad mortem.*), rule, *CAPVT XIII.* (`\c 13`, row 778; no summary), then 13:1–8's
  eighteen lines, **all lost by the vote** (the vote's rows 779 on are leaf 727): added as `+ 726 1 900–917`.
  Footnotes *d)–m)* across the foot in four lines (not in the vote → `+ 726 1 918–926`). Catchword *obiur-* (727
  opens *obiurgationem.*), no signature: not in the vote → `+ 726 1 927 % obiur-`.

**Chapter rows.** `\c 9` (546), `\c 10` (600), `\c 11` (667), `\c 12` (726), `\c 13` (778) each stand where the
page's *CAPVT* stands: kept. (The vote's `\c 13` row closes my range; ch. 13's text on 726 is mine, added.)

**The vote ran columns together on 726**: row 742 (726/0/61) held col. 0's *nobilis, qui victu caret. Habet* and
col. 1's ch. 13 line *at perfidi homines inhumanitate.*; row 757 (726/1/11) held col. 0's *conturbat, possidebit
ventum, ser-* and col. 1's *gladii cuspides: at sapientum lin-*. Each row keeps the column its label gives; the other
half is added in its place (`+ 726 1 904` and `+ 726 0 900`).

## Verse numbers

Margins: 724 col. 0 left (outer), clear; 724 col. 1 right (gutter), 9:17–20 cut to their first digit, 10:10–14 half
cut (*1c, 11, 1:, 1;, 14*); 725 col. 0 left (gutter), 10:15–32 cut to their last digit; 725 col. 1 right (outer),
clear (22 blotted); 726 col. 0 left (outer), clear (27–31 heavy, 1–15 partly worn); 726 col. 1 right (gutter), 12:16–20
cut (*1, 1', 1;, 1;, 2c*), the rest clear. Every `#N` placed again (the vote's were often wrong, e.g. its *#31* at
8:36, its ch. 10 from v. 5 and ch. 12 from v. 9). 1750 has the same numbers at the same lines where its OCR shows
them.

- **Ch. 8**: **36** *At qui* (542).
- **Ch. 9** (1738 numbers 20 against the KJV's 18: the Greek additions after KJV 12 are numbered in as 13–14 and
  those after KJV 18 as 19–20; KJV 14 and 16 have no numeral of their own): **1** *SApientia* (547), **2** *victimam* (549, after the wide space; numeral beside *mnis*),
  **3** *et dimissis* (551, after the wide space; numeral beside *mensam,*), **4** *qui imperitus* (553), **5**
  *Ve-/scimini* (554: the numeral beside *amentes adeste (inquit eis.)*, the verse after the stop and wide space, as
  the KJV's *Come, eat*), **6** *Desinite* (556), **7** *Qui scur-* (560), **8** *Ne castiga* (563), **9** *Da* (565),
  **10** *Sapientiæ* (567), **11** *Nam per me* (569), **12** *Si sapies* (571; its *G. Filius eruditus … famulo* is
  LXX 12a), **13** *Qui mendaciis* (574, LXX 12b), **14** *Reliquit* (577, LXX 12c), **15** *H. Mulier* (581, KJV
  13), **16** *vo-/cans* (584, after the wide space; the numeral beside *in sella … loco,*; KJV 14 *sedet pro foribus*
  has no numeral and stays in 15; 1750 the same), **17** *furtiua* (588; KJV 16 *Whoso is simple* is the
  parenthesis *(qui incautus est, deflectat huc!)* inside 16, so 17 = KJV 17), **18** *Ille vero* (589, KJV 18 with
  *G. Verum resili …* LXX 18a), **19** *Sic enim* (593, LXX 18b), **20** *Ab aqua* (595, LXX 18c–d).
- **Ch. 10** (32): **1** *FIlius* (601), **2** *Nihil* (603), **3** *Non sinit* (605), **4** *Egestatem* (607), **5**
  *Aestate* (609), **6** *Felicitas* (611), **7** *Iusti* (613), **8** *Cui* (614), **9** *Qui bona* (617), **10** *Qui
  nictat* (619), **11** *Vitæ* (621), **12** *Odium* (623), **13** *In labiis* (625), **14** *Sapientes* (627), **15**
  *Diuitis* (630), **16** *Iusti opus* (632), **17** *Ad vitam* (634, line start), **18** *Tegunt* (636), **19** *In
  ver-/borum* (638), **20** *Lectum* (641), **21** *Iu-/sti labra* (642), **22** *Iouæ fauor* (644), **23** *Insano*
  (646), **24** *Quod horret* (648), **25** *Prætereuntis* (650), **26** *Quod acetum* (652), **27** *Iouæ metus*
  (655, line start), **28** *Iu-/storum* (656), **29** *Et integris* (658), **30** *Iustus num-* (660), **31** *Iusti os*
  (662), **32** *Iusti labia* (664).
- **Ch. 11** (31): **1** *FRaudulentam* (+725/0/900), **2** *Vbi adest* (+902), **3** *Pro-/bos* (+904), **4** *Nihil
  prosunt* (+906), **5** *Integri* (669), **6** *Sua probos* (671), **7** *Moriente* (673), **8** *Iustus ex* (675),
  **9** *Ore simulator* (677, line start), **10** *Iustorum bono* (678), **11** *Proborum* (680), **12** *Alios*
  (682), **13** *Qui se* (683), **14** *Industriæ* (686, line start), **15** *Malo* (688), **16** *Mulier* (690), **17**
  *Bene* (692), **18** *Impius* (694), **19** *Vt iustitia* (696), **20** *Abominatur* (698), **21** *Manus* (700),
  **22** *mo-/nile* (702; the numeral blotted, *2?*), **23** *Iustorum cupiditas* (705, line start), **24** *Est, qui*
  (707), **25** *Qui munificus* (710), **26** *Qui far* (712), **27** *Qui bono* (716), **28** *Qui suis* (718), **29**
  *Qui fortunas* (720), **30** *Iusti fru-* (721), **31** *Etiam* (723).
- **Ch. 12** (28): **1** *QVi* (+726/0/901), **2** *Bonus* (727, line start), **3** *Non erit* (729), **4** *Strenua*
  (731), **5** *Iustorum* (734), **6** *Impiorum* (736), **7** *Euersi* (738), **8** *Ob su-* (739), **9** *Præstat*
  (741), **10** *Habet* (742), **11** *Qui suam* (+907), **12** *Cupit* (743), **13** *Labiorum* (745), **14** *Ex
  oris* (747), **15** *Stulto* (750), **16** *Stulti* (752), **17** *Qui verum* (754), **18** *Est, qui* (756), **19**
  *Labium* (758), **20** *Fraus* (760), **21** *Iustos* (763, line start), **22** *Abomi-* (764), **23** *Cautus* (767,
  line start), **24** *Strenua* (769, line start), **25** *In hominis* (770), **26** *Excellit* (772), **27** *Non
  torrebit* (774): **the margin prints *26* again** (clear at 7×), a misprint; written *#27* by sequence (28 follows),
  **28** *In semita* (776).
- **Ch. 13** (to v. 8): **1** *FIlius* (+726/1/900), **2** *Ex sui* (+902), **3** *Qui os* (+905), **4** *Adpetit*
  (+907), **5** *Verbum* (+909), **6** *Iusti-/tia* (+911), **7** *Sunt* (+913), **8** *Hominem* (+916).

Where a verse opens with Castellio's mark (9:15 *H. Mulier*), the `#N` stands before the mark.

## Castellio's marks; asterisks

*G.* row 557 (9:6 *G. æternumque regnabitis*, LXX), *H.* 559 (*H. et per prudentiæ viam*); *G.* 573 (9:12 *G.
Filius eruditus*, LXX 12a–c): **this G. is roman (upright), not italic** (6×; the others on the leaf are italic);
*H.* 581 (9:15 *H. Mulier*); *G.* 591 (9:18 *G. Verum resili*, LXX 18a–d); *H.* 599 (end of ch. 9). All kept as
printed. No asterisks: every `*` in the vote (628, 647, 664, 692, 711, 767) is a footnote call.

## Letters lost in the gutter

No text letters lost; only margin numerals (above). The left strip of 725's scan shows the edge of 724 (its numerals
and line ends): not text.

## Misprints and odd forms kept as printed

- **Row 774 *seri-/nam*** (12:27, for *ferinam*, game; KJV *that which he took in hunting*): the first letter has no
  crossbar to the right (compared at 10–16× with the crossed *f* of *fit* in row 769 and of *feroces* on 725; a
  small nub on the left only, as on *ſeducit* row 773): read as long s, a misprint. The vote and 1750's OCR have
  *feri-* (1750's OCR reads every ſ as f, so it decides nothing). **Please look** (726 col. 1, line 52).
- Row 908 (added) *adpetitus?* (13:4): a clear question mark (6×) where the sense wants a colon; kept.
- Row 608 *re missa manus* (10:4): printed as two words with a clear space (5×); 1750 *remissa*.
- Row 609 *Aestate*: A and e separate, not Æ (4×).
- Row 765 *mendacia*: the *i* is set low, its stem dropping a little below the line (5×); read as a dropped *i*, not
  *j*. Please look if wanted.
- Row 695 *iusti-*: a short flat stroke over the *i* (5×), like a bar where the dot should be; read as damage, not an
  accent (cf. Job 13:3). Please look.
- Row 598 *multorumque*: the *m*'s last arch broken at the top (looks like *rnı*, 4×); an *m*.
- Row 555 *meo*: the *e* worn (the vote *mco*).
- Row 596 *neue ex*: a short vertical stroke stands before *ex* (4×), a rising space or rule, not a letter: not written.
- Footnote *n)* *hæ columnæ* (not *hæc*), as printed.
- Comma without following space, kept: 583 *ignara,sedet*.
- Italic colons (slanted), written `:`: 564, 618, 635, 682, 706, 769, +902, +905 (725/0).
- **Hooked or faint full stops**: 619 *deprehendetur.* (a baseline point with a hair tail, 5×; capital *Qui* follows);
  678 *liberant.* (a very faint small point, 5×). Read as full stops.
- Line-end hyphens printed as a raised dot or dash (*ne-*, *ex-*, *iusti-* etc.): written as hyphens.
- Tight settings given their space: 548 *septem eius*, 563 *flat.*, 573/574, 704, 711 *qui irrigat* (around the
  footnote calls).
- Row 594 *vt alienam aquam* (seen at 1.5× and on the sheet); 1750's OCR *in alienam*: see the wording doubts.

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: row 547 *SApientia* (9:1, S
over three lines), 601 *FIlius* (10:1), +725/0/900 *FRaudulentam* (11:1), +726/0/901 *QVi* (12:1), +726/1/900
*FIlius* (13:1).

## Footnotes (calls taken out of the text rows)

- **724** (three lines; `+ 724 1 900–905`):
  - *n) quid sint hæ columnæ, ego nescio.* — call before **septem** (row 548, 9:1 *excisis ⁿ septem eius columnis*).
  - *o) vesanus homo seruiet sapienti.* — call before **vesano** (row 574, 9:12 *et ᵒ vesano vtetur famulo*).
  - *p) impii maledici sunt, ideoque infortunati.* — call before **impiorum** (row 612, 10:6 *at ᵖ impiorum os*).
  - *q) qui temere loquitur.* — call before **cui vero** (row 616, 10:8).
  - *r) condonat.* — call before **te-/git** (row 624, 10:12 *peccata ʳ tegit*).
  - *s) stultus temere indicat, quod scit, itaque sibi malum arcessit.* — call before **stulti** (row 628, 10:14).
- **725** (four lines; `+ 725 1 900–907`):
  - *t) eis fidit ceu vrbi munitæ.* — call before **sunt** (row 630, 10:15 *Diuitis opes ᵗ sunt*).
  - *u) prudenter agit, nec temere scelus facit.* — call before **homini** (row 647, 10:23).
  - *x) di-cunt fauore digna.* — call before **labia** (row 664, 10:32 *Iusti ˣ labia*); *di-/cunt* runs over the
    note's line end, written *di-cunt* as reader 02 wrote *mul-tum*.
  - *y) a fideiubendo abstinet.* — call before **fideiusso-/res** (row 689, 11:15).
  - *z) beneficentia est illi ipsi vtilis, qui benefacit.* — call before **Bene** (row 692, 11:17).
  - *a) conspirantes inter sese improbi.* — call before **Manus** (row 700, 11:21). (The letters restart at *a* after
    *z*.)
  - *b) beneficia con-fert.* — call before **irrigat** (row 711, 11:25 *et qui ᵇ irrigat*).
  - *c) annonam.* — call before **far** (row 712, 11:26 *Qui ᶜ far retinet*).
- **726** (four lines; `+ 726 1 918–926`):
  - *d) decoctor.* — call before **Qui fortunas** (row 720, 11:29).
  - *e) sua stultitia redigetur in seruitutem, decocto patrimonio.* — call before **ser-/uiet** (+726/0/900, 11:29
    *ventum, ᵉ seruietque*).
  - *f) ita se gerit, vt cupere videatur.* — call before **Cupit** (row 743, 12:12).
  - *g) exitium.* — call before **quod** (row 744, 12:12 *pius, ᵍ quod venantur mali*).
  - *h) arcana celat.* — call before **tegit** (row 767, 12:23 *Cautus homo ʰ tegit*).
  - *i) stulti effuti-unt omnia.* — call before **in-/sanorum** (row 767, 12:23 *quod scit: ⁱ insanorum*).
  - *k) nihil capit ignauus.* — call before **Non torrebit** (row 774, 12:27).
  - *l) scilicet vescentur, hoc est dabunt in-humanitatis suæ pœnas.* — call before **inhumanitate** (+726/1/904,
    13:2).
  - *m) non obiurgatur, sed punitur.* — call before **non audit** (+726/1/917, 13:8 *pauper ᵐ non audit*).

## Rows lost, added, removed

- **Removed**: none.
- **Added (58)**: `+ 724 1 900–905` (footnotes n–s); `+ 725 0 900–906` (11:1–4's seven lines); `+ 725 1 900–907`
  (footnotes t–c); `+ 726 0 900` (*conturbat, possidebit ventum, ser-*, which the vote had run into row 757); `+ 726 0
  901–903` (12:1's three lines); `+ 726 0 904` (*gnobilis, qui seruum habet, quam*); `+ 726 0 905–908` (*rationem
  iustus …* to *saturabitur victu: sed qui ignauos*); `+ 726 1 900–917` (13:1–8, eighteen lines; +904 is the line the
  vote had run into row 742); `+ 726 1 918–926` (footnotes d–m); `+ 726 1 927` (catchword *obiur-*).
- **Changed into `%` rows**: 629 (`Diui-`), 715 (`ptant.`), both catchwords.
- Lines rebuilt from the page where the vote lost or garbled words: 542 (*ve* → *Ioua*), 554–565, 567, 570, 574–575
  (*pellit* → *pascit*), 577–583, 588–591 (the vote lost *inui-/tatos*), 593, 596–599, 603–604, 608, 611–616, 625,
  630–647 (*vicem* → *vitam*, *pfaroiam* → *famiam*), 650–664, 668–669, 673, 677–678, 683–685 (*regit* → *tegit*),
  689, 692, 697–704, 706, 709–712, 716–724, 727–751, 752–757, 764, 767–777.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording throughout, spelling and OCR noise aside, with these to note:
- **9:19 (row 594)**: 1738 *Sic enim transibis vt alienam aquam*; 1750's OCR *in alienam aquam*. 1738's *vt* is
  clear; 1750's *in* may be its OCR. (LXX 9:18b *οὕτως γὰρ διαβήσῃ ὕδωρ ἀλλότριον*.)
- **10:4 (row 608)**: 1738 *re missa* (two words), 1750 *remissa*: spacing only.
- **12:27 (row 774)**: 1738 *serinam* (ſ, a misprint for *ferinam*); 1750's OCR *feri-* cannot tell.
- **13:4 (+726/1/908)**: 1738 *adpetitus?*, 1750's OCR *adpctitus:* (a colon). 1738's question mark is clear.
- 9:16 1738 *huc!)*, 1750's OCR *huc?)*: likely OCR.

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 8:36; 9:1–18 (with the LXX additions marked *G.* after 9:6, 9:12 and 9:18);
10:1–32; 11:1–31; 12:1–28; 13:1–8. Every clause is present: 9:16 (KJV) *Whoso is simple, let him turn in hither* is
the parenthesis in 1738's 16; 9:14 (KJV) *sedet pro foribus … in sella in edito vrbis loco* inside 1738's 15; 10:18's
two clauses (*Tegunt odium labra mendacia, et, qui profert infamiam*); 11:29's two (*possidebit ventum, seruietque
stultus cordato*); 12:9's comparison (*Præstat ignobilis … quam nobilis, qui victu caret*). No clause the page has is
missing from my reading, and the page lacks nothing the Hebrew has (Castellio condenses, e.g. 10:6 and 10:11 share
*impiorum os tegit inhumanitatem*, as the Hebrew does).

## Uncertain readings for Claude to check on the page

1. Row 774 *seri-/nam* (ſ, a misprint) or *feri-/nam* (726 col. 1, line 52): no right crossbar seen at 10–16×.
2. Row 774: margin *26* printed twice (12:26 and 12:27), written #27.
3. Row 573 *G.* roman, not italic (724 col. 0).
4. Row 695 the stroke over the *i* of *iusti-* (725 col. 1); row 765 *mendacia*'s low *i* (726 col. 1).
5. Row 619 *deprehendetur.* (hooked point) and 678 *liberant.* (faint point).
6. 9:16 placed at *vo-/cans* by the numeral and the wide space (KJV 9:15 there; 1750 the same).

## Summary

295 rows written (all 237 of the vote's rows in my range, 58 added); 201 of the vote's rows changed (text, verse
numbers, catchwords); none removed; 58 added (7 lines of 11:1–4, 9 of 726 col. 0, 18 of 13:1–8, 23 footnotes, 1
catchword). Chapters: `\c 9` – `\c 13` kept where the *CAPVT* headings stand.

---

# Reader 04: rows 779–1012 (Proverbs 13:8 end *obiurgationem.* – 17:9 *Qui peccatum*), leaves 727–729

Every row was read on the whole page images (`1738-page-0727/0728/0729.jpg`), each column cut into six or seven bands
at 1.8× with ffmpeg, and at 4–12× (grey, raised contrast where faint) for doubtful stops, marks, f/ſ, footnote calls
and letters; the margins cut as strips for the numerals. The vote's row labels were checked against the pages line for
line; the reading sheets were not needed. Leaf 727 was read in an earlier run (`reader-04.partial.*`), leaves 728–729
in this one. 1750 (`sources/archive/1750/text.txt` lines 93755–94120) used only as a check on wording and margin
numbers (it sets the same lines with the same numbers, and prints no footnotes); KJV/BSB for the omission check.

## Leaves and what is on them

- **727** (p. 655, recto, running head *Cap. 13. 14. PROVERBIA.*, not in the vote): col. 0 rows 779–815 (13:8 end
  *obiurgationem.* – 13:25 end *venter indiget.*), rule, *CAPVT XIIII.* (`\c 14`, row 816; **no summary**), then
  ch. 14's first five lines (*SApiens mulier domum suam in-* … *recedit, eum contemnit. In ore*), **all lost by the
  vote**: added as `+ 727 0 900–904`. Col. 1 rows 817–861 (14:3 *stulti baculus* – 14:24 end *stultitia est.*).
  Footnotes *n)–a)* set across the page foot in six lines (not in the vote → `+ 727 1 900–911`). Catchword *Ani-*
  flush right under col. 1 (14:25 *Animas*), no signature: vote row 862 (`An-`, a text row) → `% Ani-` (the hyphen
  printed as a raised dot).
- **728** (p. 656, verso, running head *SOLOMONIS Cap. 14. 15.*, not in the vote): col. 0 rows 863–886 (14:25
  *Animas* – 14:35 end *turpis.*), rule, *CAPVT XV.* (`\c 15`, row 887; **no summary**), then 15:1–8's eighteen lines
  (*REsponsio mollis bilem compe-* … *proborum precibus oblectatur.*), **all lost by the vote** (its line numbers jump
  from 26 to 45): added as `+ 728 0 900–917`; then rows 888–890 (15:9 *Abhorret* – 15:10 *qui viam deserit:*). Col. 1
  rows 891–938 (15:10 *reprehensionis osor* – 15:33 end *præcedit modestia.*). Under col. 1, flush right, the
  catchword ***CAPVT*** (leaf 729 opens with *CAPVT XVI.*), not in the vote → `+ 728 1 905` (`% CAPVT`), after the
  notes. Footnotes *b)–i)* across the page foot in three lines = the vote's rows 939–941 (labelled col. 1, lines
  117–119), split into one row per note (below). No signature (verso).
- **729** (p. 657, recto, running head *Cap. 16. 17. PROVERBIA. 657*, not in the vote): col. 0 opens with *CAPVT XVI.*
  (`\c 16`, row 942; **no summary**), then 16:1–2's first three lines (*HOminis est mentis composi-* … *sponsio. Suæ
  hominibus*) **lost by the vote**: added as `+ 729 0 900–902`; rows 943–985 (16:2 *actiones puræ* – 16:21 end
  *eruditionem.*). Col. 1 rows 987–1011 (16:22 *Ingenium* – 16:33 end *iudicium.*), rule, *CAPVT XVII.* (`\c 17`, row
  1012; **no summary**), then 17:1–9's nineteen lines (*MElior est cum incolumitate* … *se vertit, proficit. Qui
  peccatum*), **lost by the vote** (its row 1013 is already leaf 730): added as `+ 729 1 900–918`. Under col. 1, flush
  right, the catchword ***celat,*** (730 opens *celat, amorem quærit*); footnotes *a)–e)* across the foot in three lines
  (the vote has only the first, row 986, labelled col. 0 line 98, kept with its label; the rest `+ 729 1 919–922`); the
  signature ***Tt*** centred below the notes. Catchword and signature written as one row `+ 729 1 923` (`% Tt celat,`),
  as reader 01 wrote `% Ss 4 ratio-`.

**Chapter rows.** `\c 14` (816), `\c 15` (887), `\c 16` (942) and `\c 17` (1012) each stand where the page's *CAPVT*
stands: all kept. No chapter on these leaves has a summary.

## Verse numbers

The vote's numbers were wrong almost throughout (often counting from 1 at each column or restarting); every `#N` placed
again from the margin and the sense. 1750 has the same numbers beside the same lines.

Margins: on 727 (recto) col. 0's numerals stand left (in the gutter), col. 1's right (outer); on 728 (verso) col. 0's
left (outer), col. 1's right (gutter, partly cut: 11–15 show only the first figure and part of the second; placed by
the visible fragment, the sequence and 1750); on 729 (recto) col. 0's left in the gutter, **badly cut** (only a sliver
of each numeral shows, beside the lines of 16:1–11; 12–21 not visible at all), col. 1's right, clear (22–33; 1–9 of
ch. 17). On 729 col. 0 the verses were placed by the visible slivers, the sense (each start after a stop and a wider
space, matching the KJV's verse starts), and 1750's numerals beside the same lines.

- **Ch. 13** (from v. 9): **9** *Iustorum lux* (779, after *obiurgationem.* and the wide space; numeral beside the
  line), **10** *Superbia* (781), **11** *Opes* (783, line start), **12** *Prorogata* (784), **13** *Qui* (786, the
  numeral beside *arbor est*), **14** *Sapientis* (789), **15** *Bonum* (791), **16** *Cautus omnis* (793), **17**
  *Improbus* (795, line start), **18** *Reprehensionem* (797, line start), **19** *Ade-/ptum* (799), **20** *Qui* (802),
  **21** *Nocentes* (805), **22** *Bonus* (807, line start), **23** *Abundant* (809), **24** *Qui virgæ* (811), **25**
  *Iustus* (814, line start).
- **Ch. 14**: **1** *SApiens* (+727/0/900), **2** *Qui probe* (+902), **3** *In ore* (+904), **4** *Absque* (818),
  **5** *Fidus* (821), **6** *Quærens* (823, line start), **7** *Hominis* (825), **8** *Cautorum* (827), **9**
  *Stul-/ti* (829), **10** *Sua cuiusque* (831), **11** *Im-/piorum* (833), **12** *Nonnulla* (836, line start), **13**
  *Etiam in risu* (838), **14** *Suis moribus* (840, line start), **15** *Imperitus* (841), **16** *Sapiens* (843),
  **17** *Iracundus* (845), **18** *Habent* (847, line start), **19** *Submittentur* (848), **20** *Etiam familiari*
  (850), **21** *Contemnit* (852), **22** *Nimirum* (854): **the numeral 22 stands beside the next line** (855
  *moliuntur: bonum molientium*), which opens inside the verse; the verse begins at the line start above by the sense
  (KJV *Do they not err that devise evil?*); 1750 prints its 22 beside *Nimirum*. **23** *Omnem* (857, line start),
  **24** *Suæ sapi-/entibus* (859), **25** *Animas* (863, line start), **26** *In Iouæ* (864; the numeral beside
  *loquus fraudulentus est.*, a line opening mid-word), **27** *Iouæ metus* (866), **28** *In hominum* (868), **29**
  *Ad iram* (871, line start), **30** *Vita corporis* (873, line start), **31** *Qui te-/nui* (874; numeral beside
  *brorum*, mid-word), **32** *Sua pra-/uitate* (877; numeral beside *qui miseretur*, inside v. 31), **33** *In mente*
  (879), **34** *Gentem* (882, line start), **35** *Regis* (884, line start).
- **Ch. 15**: **1** *REsponsio* (+728/0/900), **2** *Sapientum lingua* (+902; numeral beside *citat.*), **3** *Vbique*
  (+904), **4** *Sana lingua* (+906), **5** *Stul-/tus* (+908; numeral beside *est, ea est*, inside v. 4), **6** *Domi
  iusti* (+911), **7** *Sapientum la-/bra* (+913), **8** *Ab impiorum* (+915), **9** *Abhorret* (888, line start),
  **10** *Ma-/le multabitur* (889), **11** *Orcus* (892, line start), **12** *Non amat* (894, line start), **13** *Læta*
  (895), **14** *Pru-/dentis* (897), **15** *Tota* (899), **16** *Præstat tenuitas* (902, line start), **17** *Præstant
  olusculi* (904, line start), **18** *Biliosus* (906), **19** *Pigri* (908), **20** *Sapiens filius* (910, line
  start), **21** *Stultitia* (912, line start), **22** *Absque* (913), **23** *Gaudet* (916, line start), **24**
  *Tenet* (918, line start), **25** *Su-/perborum* (919), **26** *Abominatur* (922, line start), **27** *Conturbat*
  (924), **28** *Iusti* (926, line start), **29** *Procul* (928), **30** *Lumen* (930, line start), **31** *Auris* (932,
  line start), **32** *Qui admonitionem* (934, line start), **33** *Iouæ metus* (936).
- **Ch. 16**: **1** *HOminis* (+729/0/900), **2** *Suæ hominibus* (+902), **3** *Committe* (944), **4** *Omnia fecit*
  (946), **5** *Abominatur* (948), **6** *Clementia* (951, line start), **7** *Quum* (953), **8** *Præstat cum iu-/stitia*
  (955), **9** *Mens homi-/nis* (957), **10** *Oracu-/lum* (959), **11** *Sta-/tera* (961), **12** *Impie agere* (964,
  line start), **13** *Placent* (966, line start), **14** *Regia bilis* (967), **15** *In serenitate* (969), **16**
  *Habere* (971), **17** *Proborum iter* (975), **18** *Calamitatem* (977), **19** *Præstat animum* (979), **20** *Qui
  rem callet* (981), **21** *Cui mens* (983), **22** *Ingenium* (987, line start), **23** *Cor sapiens* (988), **24**
  *Fauus* (990), **25** *Pro-/bantur* (992), **26** *Qui laborat* (995, line start), **27** *Improbus* (996), **28**
  *Ho-/mo peruersus* (998), **29** *Inhumanus* (1001, line start), **30** *Qui nictat* (1002), **31** *Honestum* (1005),
  **32** *Præstantior* (1007, line start), **33** *In gremium* (1009). (12–21 placed with no numeral visible in the
  gutter: by the sense, the KJV and 1750's numerals.)
- **Ch. 17** (to v. 9): **1** *MElior* (+729/1/900), **2** *Seruus* (+903, line start), **3** *Aurifex* (+905), **4**
  *Malus* (+907), **5** *Qui paupe-/rem* (+909), **6** *Senum* (+912), **7** *Nec stultum* (+914), **8** *Elegans*
  (+916), **9** *Qui peccatum* (+918; the verse goes on at leaf 730's *celat*).

No misprinted margin numeral on 728–729.

## Letters lost in the gutter

None: the text is whole on all three leaves; the gutter strips show the facing leaf's line ends and the numerals (not
text).

## Misprints and odd forms kept as printed

- No misprints found in the wording.
- Commas with no space after them, kept: 786 *est,quum*; 826 *euita,siquidem* (a space before the comma, none
  after); 829 *stultitiæ,fraudes*; 914 *conatus,et*; 954 *moribus,etiam* (the comma set close to *etiam*); 970
  *est,eiusque*.
- A colon with no space after it: 910 *exhilarat:insa-* (6×: two small dots, the upper fainter, set tight against
  *insa-*).
- Tight settings given their space: 820 *prouentus co-*; 803 *fit sapi-*; 855 *molientium* close to the margin's 22;
  728's and 729's many tight pairs (*cum odio*, *est amœna*, *et eam vir*, *rem callet*, *tum eius*).
- Italic (slanted) colons written `:`: 794 *agit:* (12×, two dots), +903 *metuit:* (12×), 852 *improbus:* (12×, the
  lower dot elongated but not tailed: a colon, not a semicolon).
- Row 838 ***mortem.***: a small baseline point with a short hooked tail (7–10×), smaller than the comma of
  *videntur,* above it; read as a worn full stop with a hook, as the Job settler read such points at verse ends (a
  capital *Etiam* and a wide space follow; 1750 *mortem.*). **Please look**: it could be read as a comma.
- Row 860 *entibus*: a short upright stroke stands just right of the *i*'s dot, before the *b*'s ascender (12×); read
  as a stray, not an accent. Please look if wanted.
- Row 859: a faint thin oblique hairline before *Suæ* (8×), lighter than the ink: a scratch, not written.
- Row 781 *nisi iurgia*: a wider space after *nisi*; no asterisk there (the vote's `*` is OCR noise).
- Row 871 *Ad iram*: a faint speck at mid-height after *Ad* (4×): a stray, not a stop. No comma after *tardus*
  (4×; 1750's OCR has *tardus,*).
- Row 946 *fecit Ioua*: a thin upright stroke before *Ioua* (the vote's `1`), lighter than the type: a space quad
  showing, not a call (729's calls are a–e, all placed elsewhere).
- Row 964 *est inuisum*: a thin oblique scratch across the space: not written.
- Row 981 *participare*: a hairline joins the first *i*'s dot to its stem (6×), so it can look like *í*; the dot is
  round and in place: read as a scratch, not an accent. Please look if wanted.
- Row 997 *malum*: a faint grey speck above the final *m* (6×), off the letters: not an accent.
- +729/0/900 *HOminis est mentis*: after *est* a faint dot just below the baseline with grey hairlines above it (10×,
  raised contrast): read as a space quad's trace, **no comma** (1750's OCR none; the sense runs on). **Please look**.
- Footnote *u)* *mens*: the round *s* worn, so it looks like *;* (6×); read *mens*.
- Footnote *a)* (729): *Vide vers. 9. et caput 19. vers, 21.*: after the second *vers* a comma (a head on the line
  and a tail below it, 7×), unlike the full stop after the first; kept as printed. The point after *21* has a short
  hooked tail, read as a worn full stop at the note's end. *homines*: the *i* heavily inked (looks like *l*).
- Footnote *d)* (729) *necessitas*: an ink blot over the middle letters (*nece…tas*); read *necessitas* by the visible
  letters and the length.
- Line-end hyphens printed as a raised dot or dash (*detrimen-*, *Im-*, *pro-*, *Ani-*, *ani-*, *re-*): written as
  hyphens.
- ſ/f decided by the crossbar: 927 ***sit*** (*respon-/dendum sit*; the ſi ligature, nub left only, 6×); 965
  ***solium*** (*iustitia solium aptum est*; nub left only, 6×; the vote's *folium*); +729/1/912 ***feret*** (*non feret
  impune*; crossed both sides, 6×).

## Paragraph indents and drop capitals

No indented line on the three leaves (every column's left edge checked). Drop capitals (each over three lines):
+727/0/900 ***SApiens*** (14:1), +728/0/900 ***REsponsio*** (15:1), +729/0/900 ***HOminis*** (16:1), +729/1/900
***MElior*** (17:1).

## Footnotes (calls taken out of the text rows)

**727**: six lines across the page foot (`+ 727 1 900–911`), the letters going on from 726's *m)*:

- *n) res suauis.* — call after *cruciat:*, before **vitalis** (row 785, 13:12 *cruciat: ⁿ vitalis arbor est*).
- *o) sua truculentia inuisi sunt.* — call before **truces** (row 793, 13:15 *mores sunt ᵒ truces*).
- *p) boni benefaciendi cupidi sunt, mali contra.* — call before **Ade-/ptum** (row 799, 13:19).
- *q) pauperum fructus interdum a diuitibus intercipiuntur.* — call before **sunt** (row 810, 13:23 *sed ᵠ sunt, quæ
  inique*).
- *r) stul-tus superbiloquentia efficit, vt vapulet.* — call before **In ore** (+727/0/904, 14:3); *stul-/tus* runs
  over the note's line end, written *stul-tus* as reader 03 wrote *di-cunt*.
- *s) vacuum.* — call before **mundum** (row 819, 14:4 *præsepe ˢ mundum est*).
- *t) apud insanos pruden-ter loquendum.* — call before **Hominis** (row 825, 14:7); *pruden-/ter* over the line end.
- *u) animi dolorem aut lætitiam nouit sola mens cuiusque.* — call before **Sua** (row 831, 14:10).
- *x) pro suis cuique meritis præmia reddentur.* — call before **Suis** (row 840, 14:14).
- *y) quo pacto se gerat.* — call before **gressus** (row 842, 14:15 *cautus ʸ gressus suos*).
- *z) mali pauperes, boni diuites erunt.* — call before **Submittentur** (row 848, 14:19); a faint speck between *z*
  and *)* is not a stop.
- *a) labore non verbis parantur opes.* — call before **Omnem** (row 857, 14:23).

**728**: three lines across the foot = vote rows 939–941; written one note per row, each vote row given to the first
note that begins on its line (939 *b)*, 940 *e)*, 941 *g)*), the others added in letter order (`+ 728 1 900–904`):

- *b) Iouam metuentis.* (939) — call after *potentia,*, before **eiusque** (row 865, 14:26 *potentia, ᵇ eiusque
  filiis*).
- *c) perspicuam reddit, hoc est manifeste stultus est.* (+900) — call before **euehit** (row 872, 14:29 *stultitiam
  ᶜ euehit*).
- *d) ne-gationem ex Græco adieci.* (+901) — call before **ignoratur** (row 881, 14:33 *pectoribus ᵈ ignoratur*);
  *ne-/gationem* over the line end.
- *e) peccata expiat.* (940) — call before **piaculum** (row 883, 14:34 *est ᵉ piaculum*).
- *f) paupertatis molestiam discu-tit mentis lætitia.* (+902) — call before **Tota** (row 899, 15:15 *alit. ᶠ Tota*);
  *discu-/tit* over the line end.
- *g) scilicet docto.* (941) — call after *sui*, before **responso** (row 916, 15:23 *oris sui ᵍ responso*).
- *h) integer et minime nummarius.* (+903) — call before **qui** (row 925, 15:27 *sed, ʰ qui odit dona*). The call and
  the note's letter both look like an italic *b* (6×: this face's italic *h* closes its bowl); *h* by the sequence
  b–i, the *b)* note being 14:26's.
- *i) parit.* (+904) — call before **præcedit** (row 938, 15:33 *gloriam ⁱ præcedit modestia*).

**729**: three lines across the foot; the vote has only the first (row 986, labelled col. 0 line 98, kept so), the
rest added (`+ 729 1 919–922`):

- *a) homines deliberant, sed Ioua decernit. Vide vers. 9. et caput 19. vers, 21.* (986) — call after *est*, before
  **mentis** (+729/0/900, 16:1 *HOminis est ᵃ mentis compositio*).
- *b) certo decernere.* (+919) — call before **linguæ** (+729/0/901, 16:1 *a Ioua est ᵇ linguæ responsio*).
- *c) scilicet veris et iustis, alioqui non tam reges quam tyranni dicendi sunt.* (+920) — call after *agere,*,
  before **regibus** (row 964, 16:12).
- *d) cibi necessitas.* (+921) — call before **os** (row 996, 16:26 *quem suum cogit ᵈ os*).
- *e) scilicet alterius.* (+922) — call before **peccatum** (+729/1/918, 17:9 *Qui ᵉ peccatum*).

## Castellio's marks; asterisks

No *G.*, *L.* or *H.* on the three leaves. No asterisks: every `*` or stray sign in the vote (781 *nisi\**, 829
*Stul\**, 830 *probo\**, 840 *\*Suis*, 883 *est \* piaculum*, 924 *a\**) is OCR noise or a footnote call.

## Rows lost, added, removed

- **Removed**: none.
- **Added (68)**: `+ 727 0 900–904` (14:1–3's five lines under *CAPVT XIIII.*); `+ 727 1 900–911` (footnotes n–a);
  `+ 728 0 900–917` (15:1–8's eighteen lines under *CAPVT XV.*); `+ 728 1 900–904` (footnotes c, d, f, h, i);
  `+ 728 1 905` (catchword *CAPVT*); `+ 729 0 900–902` (16:1–2's three lines under *CAPVT XVI.*); `+ 729 1 900–918`
  (17:1–9's nineteen lines under *CAPVT XVII.*); `+ 729 1 919–922` (footnotes b–e); `+ 729 1 923` (signature and
  catchword *Tt celat,*).
- **Changed into a `%` row**: 862 (`An-` → `% Ani-`, the catchword); 939–941 (728's three footnote lines → notes
  *b)*, *e)*, *g)*); 986 (729's first footnote line → note *a)*).
- Every other line rebuilt from the page where the vote garbled it (ſ read as f, æ as ae, ct, marks, numbers).

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording, spelling and OCR noise aside, except:
- **13:23 (row 810)**: 1738 *sed sunt, quæ inique percipiantur* (*quæ* clear at 1.8× and on the page); 1750's OCR
  *fel funt, qui inique*: probably the OCR (KJV *there is that is destroyed for want of judgment*).
- 14:8 (row 828): 1750's OCR *fuas ations* is OCR noise for *actiones*.
- Punctuation only: 14:29 (871) 1738 *tardus est*, 1750 *tardus, est*; 16:32 (1007) 1738 *lentus, quam*, 1750 *lentus
  quam*; 16:9 (958) 1738 *deliberat:*, 1750's OCR *deliberat;*. All read as 1738 prints them.
- The vote's own wrong words, corrected from the page (none a 1738/1750 difference): 965 *folium* → *solium*; 1009
  *vrbera* → *vrbem*; 997 *Homo* → *homo*; 894 *amateum* → *amat eum*.

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 13:9–25; 14:1–35; 15:1–33; 16:1–33; 17:1–9 (to *Qui peccatum*, the verse going
on on leaf 730). Every clause is present on the page and in my reading: 13:12 both halves; 13:22; 14:3 (its first
words on +727/0/904); 14:26 (*In Iouæ metu … perfugium*, both halves); 14:31 (*Qui tenui … qui miseretur pauperis*);
14:32; 15:1–8 (all on the added rows); 15:16–17; 15:24 (*Tenet iter vitæ sursum prudens, vt inferum declinet
orcum*); 15:27 (*Conturbat … viuet*); 16:1 (*Hominis est mentis compositio: sed a Ioua est linguæ responsio*, on the
added rows); 16:4 (*etiam impios ad pœnarum diem*); 16:10, 16:16 (both comparisons), 16:19, 16:27–30; 17:1–9 (all on
the added rows). The page lacks nothing the Hebrew has. Ch. 14 has 35 verses, 15 and 16 have 33, as the KJV.

## Uncertain readings for Claude to check on the page

1. Row 838 *mortem.* (hooked point) or *mortem,* (727 col. 1, line 68).
2. Row 860 *entibus*: the stroke beside the *i*'s dot (727 col. 1, line 90).
3. 14:22 placed at *Nimirum* (854) though the margin's 22 stands beside 855.
4. +729/0/900 *HOminis est mentis*: a faint dot below the line after *est* (read as no stop).
5. Row 981 *participare*: the hairline on the first *i* (read as no accent).
6. 15:27's call (row 925) written *h* by sequence, though it looks like *b*.
7. 729's note *a)*: *vers, 21.* (a comma after the second *vers*; the hooked point after *21* read as a full stop).
8. 729 col. 0's verses 12–21 have no visible numeral in the gutter: placed by the sense and 1750.

## Summary

302 rows written for rows 779–1012 (all 234 of the vote's rows, 68 added); 190 of the vote's rows changed (leaf 727:
69, 728: 61, 729: 60; text, verse numbers, catchword and footnote rows); none removed; 68 added (5 + 18 + 3 + 19 =
45 text lines the vote lost under the four *CAPVT* headings, 21 footnotes, the catchword *CAPVT* and the row *Tt
celat,*).

---

# Reader 05: rows 1013–1266 (Proverbs 17:9 *celat, amorem* – 21:11 *sapit incau-/tus,*), leaves 730–732

Every row was read on the whole page images (`1738-page-0730/0731/0732.jpg`), each column cut into six bands at 1.5×
with ffmpeg, and at 4–10× (grey) for doubtful letters (f/ſ), stops, footnote calls and letters, and the margin
numerals (731's gutter strip cut separately). The vote's row labels were checked against the pages line for line;
the reading sheets were not needed. 1750 (`sources/archive/1750/text.txt` lines 94150–94500), which sets the same
lines with the same numbers, used only as a check on wording and margin numbers; KJV/BSB for the omission check.

## Leaves and what is on them

- **730** (p. 658, verso, running head *SOLOMONIS Cap. 17. 18.*, not in the vote): col. 0 rows 1013–1055, 43 lines
  (17:9 *celat, amorem* – 17:28 *et animi frigidi homo*), all in the vote. Col. 1 rows 1056–1058 (17:28 end *prudens
  est.* – 17:29 end), rule, *CAPVT XVIII.* (`\c 18`, row 1059; **no summary**), then 18:1–2's four lines (*QVi cupide
  dissociari studet,* … *tia, sed iis, quæ corde suo volutat.*), **lost by the vote**: added as `+ 730 1 900–903`;
  rows 1060–1092 (18:3 *Vbi adest* – 18:18 *et vehe-*). Footnotes *f)–x)* across the foot in eight lines: the vote
  had the first three lines (1094–1096, truncated); one row per note, the rest added as `+ 730 1 904–916`. Catchword
  *men-* flush right under col. 1 (731 opens *mentes*), no signature: vote row 1093 (`men`, a text row) → `% men-`,
  placed after the notes.
- **731** (p. 659, recto, *Cap. 18. 19. PROVERBIA.*): col. 0 rows 1097–1111 (18:18 *mentes dirimit.* – 18:24 end
  *quam frater.*), rule, *CAPVT XIX.* (`\c 19`, row 1112; no summary), 19:1's first line *PRæstat pauper integre se
  gerens* **lost by the vote** (`+ 731 0 900`), rows 1113–1136 (to 19:12 *Similis leonini fre-*). Col. 1 rows
  1145–1181 (19:12 *mitus* – 19:29 end *tergo.*), rule, *CAPVT XX.* (`\c 20`, row 1182; no summary), 20:1–2's three
  lines (*SCurrile vinum, tumultuosum* … *pitur, desipit. Quasi leonis*) **lost by the vote** (`+ 731 1 900–902`).
  Footnotes *y)–m)* in eight lines (the vote's rows 1137–1144, labelled col. 0 lines 89–96, garbled); one row per
  note, those the vote's lines do not carry added as `+ 731 1 903–908`. Signature *Tt 2* under col. 1's left and
  catchword *rugi-* flush right: vote row 1183 (`#1 T t 2 rugi`) → `% Tt 2 rugi-`.
- **732** (p. 660, verso, *SOLOMONIS Cap. 20. 21.*): col. 0 rows 1184–1226, 43 lines (20:2 *rugitus* – 20:22 *Ne
  statue iniuriam*). Col. 1 rows 1227–1243 (20:22 *rependere* – 20:30 end *malos.*), rule, *CAPVT XXI.* (`\c 21`, row
  1244; no summary), 21:1's first two lines (*AQuæ vnda animus regis est* / *in manu Iouæ, eum, quocum-*) **lost by
  the vote** (`+ 732 1 900–901`), rows 1245–1265 (21:1 *que libet* – 21:11 *sapit incau-*). Footnotes *n)–e)* in
  eight lines, **not in the vote** → `+ 732 1 902–917`. Catchword *tus,* flush right (733 opens *tus, et sapientis*),
  no signature: vote row 1266 (`tus,`, a text row) → `% tus,`.

**Chapter rows.** `\c 18` (1059), `\c 19` (1112), `\c 20` (1182) and `\c 21` (1244) each stand where the page's
*CAPVT* stands: kept. **The vote's `\c 21` here is right** (732 col. 1, *CAPVT XXI.*); the vote's row 1316 `\c 21`
on leaf 733 (reader 06's) must therefore be *CAPVT XXII.* or later.

## Verse numbers

Margins: 730 col. 0 left (outer), clear (10–28); 730 col. 1 right (gutter), 29 and 18:10–18 cut to their first
digit; 731 col. 0 left (gutter), 18:19–24 and 19:1–10 cut to fragments, **19:11's numeral not seen** (gutter);
731 col. 1 right (outer), clear; 732 col. 0 left (outer), clear; 732 col. 1 right (gutter), cut to the first
digit(s). Every `#N` placed again: the vote's were wrong almost everywhere (e.g. *#1* on 17:9, *#8* on 17:17, its ch.
19 from 19:13 and its *#7/#8* in 20:19). 1750 has the same numbers beside the same lines.

- **Ch. 17** (from 9; 1738 numbers 29 against the KJV's 28: the *G. L.* addition after KJV 16 is numbered 17):
  **10** *Cen-/ties* (1014, after the wide space; numeral beside the line), **11** *Nihil* (1017), **12** *Occurrat*
  (1019), **13** *Qui bonum* (1021), **14** *Laxat* (1023), **15** *Et qui sontem* (1025), **16** *Quorsum* (1028),
  **17** *G. L. Qui altam* (1031, LXX 16a), **18** *H. Semper* (1033, KJV 17), **19** *Demens* (1035, KJV 18), **20**
  *Qui peccatum* (1037), **21** *Qui peruersæ* (1039), **22** *Qui vesanum* (1042), **23** *Mens hilaris* (1044), **24**
  *Munus* (1046), **25** *In vultu* (1048), **26** *Et patri* (1050), **27** *Nec iustos* (1052), **28** *Qui verbis*
  (1054), **29** *Quamuis* (1056; numeral cut to *2*).
- **Ch. 18** (24): **1** *QVi* (+730/1/900), **2** *Non delectatur* (+901; numeral beside *quauis … Non*), **3** *Vbi*
  (1060), **4** *Profunda* (1062), **5** *Habere* (1064), **6** *Vesani* (1066), **7** *Suum* (1068), **8**
  *Calumniatoris* (1071), **9** *Etiam* (1073), **10** *Firma* (1075), **11** *Diuitis* (1077), **12** *Ante* (1080),
  **13** *Qui respondet* (1082), **14** *Homi-/nis* (1083), **15** *Mens prudens* (1086), **16** *Hominem* (1088), **17**
  *Innocens* (1090), **18** *Controuersias* (1092), **19** *Offensus* (1097), **20** *Sui cuiusque* (1100), **21** *Mors*
  (1103), **22** *Qui vxorem* (1105), **23** *Suppliciter* (1107), **24** *Necessarius* (1109).
- **Ch. 19** (29): **1** *PRæstat* (+731/0/900), **2** *Ne vita* (1114), **3** *Sua hominis* (1116), **4** *O-/pes*
  (1118), **5** *Testis* (1120), **6** *Multi* (1122), **7** *Paupe-/rem* (1124), **8** *Qui cordatus* (1128), **9**
  *Testis falsus* (1130), **10** *Nec vesanum* (1132), **11** *Intelligens* (1134; numeral not seen in the gutter, placed
  by sequence and sense; 1750 prints 11 beside this line), **12** *Similis* (1136), **13** *Patris* (1146), **14**
  *Do-/mus* (1148), **15** *Pigritia* (1151), **16** *Qui præceptio-* (1152), **17** *Iouam fenerat* (1155), **18**
  *Castiga* (1157), **19** *Tardus* (1159), **20** *Audi* (1161), **21** *Mul-/tæ* (1163), **22** *Homini* (1166),
  **23** *Iouæ metus* (1168, line start), **24** *Abdit* (1169), **25** *Scur-/ram* (1171), **26** *patrem perdit*
  (1174, line start, lower-case), **27** *No-/li* (1175), **28** *Testis ne-/quam* (1177), **29** *Scurris* (1179).
- **Ch. 20** (30): **1** *SCurrile* (+731/1/900), **2** *Quasi leonis* (+902), **3** *Homi-/ni* (1185), **4** *Piger*
  (1187), **5** *Profunda* (1190), **6** *Multi* (1192), **7** *Qui sincere* (1194), **8** *Rex* (1196), **9** *Quis se*
  (1198), **10** *Et dispar* (1200), **11** *Ex ingenio* (1202), **12** *Vtrumque* (1205), **13** *Somnum* (1207),
  **14** *Etiam* (1209), **15** *Sit aurum* (1211), **16** *Cape* (1214), **17** *Dulcis* (1216), **18** *Cogitata*
  (1218), **19** *Enuntiat* (1219: **the numeral stands beside the next line**, *arcanum, qui se loquacem præbet:*;
  the verse begins by the sense at the end of the line above, as KJV 20:19 *He that goeth about as a talebearer
  revealeth secrets*; 1750 the same), **20** *Qui suo patri* (1221), **21** *Patrimonium* (1224), **22** *Ne statue*
  (1226), **23** *Iouæ inuisa* (1228), **24** *A Ioua* (1230), **25** *Detrimentosum* (1232), **26** *Profligat*
  (1234), **27** *Iouæ perspicuus* (1236), **28** *Clementia* (1238), **29** *Iuuenum* (1240), **30** *Pla-/garum*
  (1241).
- **Ch. 21** (to 11): **1** *AQuæ* (+732/1/900), **2** *Sui cui-/que* (1245), **3** *Iustum* (1247), **4** *Supercilium*
  (1249), **5** *Strenuorum* (1251), **6** *Rem facere* (1254), **7** *Impios* (1256), **8** *Qui homo* (1258), **9**
  *Præstat* (1260), **10** *Animus* (1263), **11** *Dum multatur* (1265, line start).

Where a verse opens with Castellio's mark (17:17 *G. L.*, 17:18 *H.*), the `#N` stands before the mark.

## Castellio's marks; asterisks

*G. L.* row 1031 (17:17, LXX 16a *Qui altam facit domum suam … incidet in mala*; *G.* roman, *L.* italic, as
printed beside each other); *H.* 1033 (17:18 *H. Semper diligit*). Kept as printed. No asterisks: every `*` or stray
mark in the vote is a footnote call (the *x)* call at 1092 looks like an asterisk).

## Letters lost in the gutter

No text letters lost; only margin numerals (above). 731's left strip shows the edge of 730 (not text).

## Misprints and odd forms kept as printed

- None found in the text. Forms as printed: 1022 *facesset*, 1046 *exsiccat* (the vote *exsucat*), 1090 *caussa*
  (*causſa*), 1061 *temtus*, 1210 *emtor*, 1236 *equuleum*, 1240 *Iuuenum*, 1255 *friuola*, 1252 *dumtaxat*.
- **f/ſ decided at 5–8×**: 1025 *sontem*, 1064 *sontis*, 1030 *quum sit*, 1160 ***si siueris*** (both ſ, no right
  bar; the vote *fiueris*), 1204 *sint* — all long s; 1155 *fenerat*, 1121/1131 *feret*, 1172 *feri*, 1038 *fores* —
  true f (crossed both sides).
- Commas without a following space, kept: 1018 *max,in*, 1053 *mere,nec*, 1057 *silet,sapiens*, 1081 *hominis,et*,
  1215 *spopondit,et*, 1231 *gressus,et*, 1239 *tuentur,eiusque*, 1255 *mendaci,friuola*.
- Italic (slanted) colons, written `:`: 1045 *habitudinem:*, 1063 *verba:*, 1229 *pondera:*.
- 1124 *amici.*: a full stop set a little high (6×).
- **1241 *canities.***: a very faint point (6×), where 1750's OCR has a comma; read as a full stop. Please look.
- Drop capitals written with their word: +730/1/900 *QVi*, +731/0/900 *PRæstat*, +731/1/900 *SCurrile*, +732/1/900
  *AQuæ* (drop A, then a capital Q).
- Footnote calls set low and italic (*ſ*-like) between two words, with no comma: 1071 *sunt ˢ quasi*, 1209 *etiam ˢ
  vitupe-* (both 8×; the vote read commas).
- Note *q)* (732): a short raised stroke before *quippe* (7×), a rising space, not a letter or bracket: not written.
- Note *r)* (730) *inex-hausta,*: a faint comma-like stop with a small tail (10×) before *s)*; written as a comma.
  Please look.
- Note *m)* (731) ends *sustinet,* with a clear comma (6×), as printed.
- Note *c)* (732) *Lege autem Nereum Gr. et Lat. non Nir.*: *Nereum* as printed (3–5×).

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals as above (18:1, 19:1, 20:1,
21:1).

## Footnotes (calls taken out of the text rows)

- **730** (eight lines; rows 1094 f, 1095 i, 1096 l; `+ 730 1 904–916` the rest):
  - *f) sibi conciliat.* — before **quærit** (1013, 17:9 *amorem ᶠ quærit*).
  - *g) enuntiat.* — before **iterat** (1014).
  - *h) hoc est mortis, hoc est morte plectetur.* — before **immi-/tis** (1018).
  - *i) concitata seditio ruit vt aqua.* — before **Laxat** (1023).
  - *k) non pecunia, sed animi præstantia comparat sapientiam.* — before **Quorsum** (1028).
  - *l) Qui frater, hoc est, verus amicus est, in periculo cognoscitur.* — before **frater** (1034).
  - *m) peccatum rixam parit.* — before **Qui peccatum** (1037).
  - *n) clam.* — before **de sinu** (1047).
  - *o) vagi et instabiles.* — before **in extremo** (1050).
  - *p) si te iuste da-mnaueris.* — before **æqui-/tatem** (1053).
  - *q) remissi et non temerarii.* — before **animi frigidi** (1055).
  - *r) prudens eloquentia torret inex-hausta,* — before **Profunda** (1062).
  - *s) ita criminatur, vt inuitus et vero coactus facere videatur.* — before **quasi** (1071).
  - *t) mens corporis morbum leuat, sed non contra.* — before **Homi-/nis** (1083).
  - *u) qui primus suam caussam exponit, ius sibi vendicat, sed audiendus est aduersarius.* — before **Innocens**
    (1090).
  - *x) vehementer dissidentes.* — before **vehe-/mentes** (1092).
- **731** (eight lines; vote rows 1137–1144 carry y, z, b, d, f, g, k, l; `+ 731 1 903–908` a, c, e, h, i, m):
  - *y) quo arctior fuit coniunctio, eo vehementius est ea diremta dissidium.* — before **Offensus** (1097).
  - *z) prout quis bene aut male loquitur, ita ei bene aut male erit.* — before **Sui cuiusque** (1100).
  - *a) scilicet bonam.* — before **Qui vxorem** (1105).
  - *b) in amicitia perseuerat.* — before **hæret** (1110).
  - *c) qui temere agit, hoc est qui scientia caret.* — before **qui pedibus** (1115).
  - *d) frustra promissa reposcente.* — before **verba** (1127).
  - *e) ne committe tua indulgentia, vt pergat esse nequam, atque ita pereat. Vide cap. 23.* — before **eum necare**
    (1158).
  - *f) ad puniendum filium.* — before **ad bilem** (1159, *Tardus ᶠ ad bilem*).
  - *g) impunitum.* — before **eua-/dere** (1160).
  - *h) iterum peccabit, et tibi puniendus erit.* — before **iterandum** (1161).
  - *i) præstat paupe-rem religiosum esse, quam diuitem mendacem.* — before **Homini** (1166).
  - *k) scilicet Iouæ metuens.* — before **saturque** (1168).
  - *l) ægre, vt cap. 17.* — before **ne ad os** (1170).
  - *m) scelerate mentiri sustinet,* — after **absorbet**, before its stop (1179, *absorbet ᵐ.*).
- **732** (eight lines; all added, `+ 732 1 902–917`):
  - *n) seipsum vocat in periculum.* — before **peccat** (1185).
  - *o) qui non arat, non metet.* — before **Piger** (1187).
  - *p) nomine multi sunt pii, sed reuera pauci.* — before **Multi** (1192).
  - *q) Ioua et audit et videt, quippe horum sensuum auctor.* — before **Vtrumque** (1205).
  - *r) vigila.* — before **aperi** (1208).
  - *s) mercem.* — before **vitupe-/rat** (1209).
  - *t) sponsor adpellandus.* — before **Cape** (1214).
  - *u) inique parta no-cent.* — before **Dulcis** (1216).
  - *x) luce et vita priuabitur.* — before **hu-/ius** (1222).
  - *y) qui celeriter ditescunt, inique ditescunt.* — before **Patrimonium** (1224).
  - *z) irrita sunt sacrilegorum et sceleratorum vota.* — before **Detrimentosum** (1232).
  - *a) mali non nisi plagis emen-dantur.* — before **Pla-/garum** (1241).
  - *b) violenta est res regis animus, et vni Iouæ moderabilis.* — before **vnda** (+732/1/900, *AQuæ ᵇ vnda*).
  - *c) vitæ letalia. Lege autem Nereum Gr. et Lat. non Nir.* — before **lumi-/nis** (1250).
  - *d) metuunt pœnas,* — before **suum** (1256, *Impios ᵈ suum terret*).
  - *e) et malorum pœnis et bonorum felicitate docentur rudes.* — before **Dum multatur** (1265).

## Rows lost, added, removed

- **Removed**: none.
- **Added (45)**: `+ 730 1 900–903` (18:1–2's four lines); `+ 730 1 904–916` (footnotes g, h, k, m–x);
  `+ 731 0 900` (19:1's first line); `+ 731 1 900–902` (20:1–2's three lines); `+ 731 1 903–908` (footnotes a, c, e,
  h, i, m); `+ 732 1 900–901` (21:1's two lines); `+ 732 1 902–917` (footnotes n–e).
- **Changed into `%` rows**: 1093 (`% men-`), 1183 (`% Tt 2 rugi-`), 1266 (`% tus,`), catchwords; 1094–1096 and
  1137–1144, the vote's footnote lines, rewritten as one note each.
- No columns run together on these leaves: each vote row is the page line its label gives (col. 0: 43, 40, 43
  lines; col. 1: 37 + 4, 37 + 3, 38 + 2 lines).
- Lines rebuilt from the page where the vote garbled words: nearly all (213 of 254 rows changed), e.g. 1013 *tci.it*
  → *celat*, 1031–1037 (the vote's *Planum porrigit* → *manum*), 1050–1055, 1137–1144, 1183–1226 (the vote's line
  1204/1205 split *sin-/t.* → *sint eius ope-/ra.*), 1241 (*sen utu maiestas canities a ga-* → *senum maiestas
  canities. Pla-*), 1245–1265.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording throughout (1750 is set line for line with 1738 here), spelling and OCR noise aside:
- 17:13 (1022) 1738 *non facesset* (*a* clear), 1750's OCR *non feceffet*: likely OCR.
- 20:9 (1198) 1738 *Quis se* (clear *s*), 1750's OCR *Qui fe*: likely OCR.
- 20:29 (1241) 1738 *canities.* (faint point), 1750's OCR *canities,*.
- 17:24 (1047) 1738 *vt iuris vias* set tight (*vtiuris*), space written; 1750 the same words.

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 17:9–28 (with LXX 16a, *G. L.*, numbered 17); 18:1–24; 19:1–29; 20:1–30;
21:1–11. Every clause is present: 17:9's two clauses (*Qui peccatum celat … et qui rem iterat*, the first on 729);
18:1 as Castellio renders it (*Qui cupide dissociari studet, quauis ratione vtitur*); 18:11's *eius quidem opinione*;
19:7's third clause (*verba persequente, quæ nusquam sunt*); 19:22 both halves; 20:19's two; 21:1's *in manu Iouæ*.
Castellio's 18:8 adds *quasi seipsum ferientis* (his rendering), and 17:16/20:21 are as the Hebrew. The page lacks
nothing the Hebrew has, and no clause the page has is missing from my reading.

## Uncertain readings for Claude to check on the page

1. Row 1241 *canities.*: a very faint point (732 col. 1, line 15); 1750's OCR a comma.
2. Note *r)* (730 foot, line 6) *inex-hausta,*: faint stop, comma or worn point.
3. Row 1160 *si siueris* (731 col. 1, line 16): both ſ by the bar (vote *fiueris*).
4. 19:11 (row 1134): no numeral visible in 731's gutter; placed at *Intelligens* by sequence (1750 the same).
5. 20:19 (row 1219) placed at *Enuntiat*, a line above its numeral.
6. Note *c)* *Nereum* (732 foot, line 7).

## Summary

299 rows written (all 254 of the vote's rows in my range, 45 added); 213 of the vote's rows changed (text, verse
numbers, footnotes, catchwords); none removed; 45 added (10 text lines the vote lost under the *CAPVT* headings of
18, 19, 20, 21; 35 footnotes). Chapters `\c 18` – `\c 21` kept where the *CAPVT* headings stand (no summaries).

---

# Reader 06: rows 1267–1522 (Proverbs 21:11 end *tus, et sapientis* – 24:30 KJV, 1738's 24:34 *quum dementis vineam præteri-*), leaves 733–735

Every row was read on the whole page images (`1738-page-0733/0734/0735.jpg`), each column cut into eight bands at
1.8–2× with ffmpeg, and at 5–14× (grey, raised contrast where faint) for doubtful stops, marks, f/ſ, footnote calls
and letters, signatures and margin numerals. The vote's row labels were checked against the pages line for line
(each column's lines counted on the page against the vote's rows); the reading sheets were not needed. Leaves 733–734
were saved as `reader-06.partial.*` along the way. 1750 (`sources/archive/1750/text.txt` lines 94525–94900) used only
as a check on wording and margin numbers (it sets the same lines with the same numbers, and prints no footnotes);
KJV/BSB for the omission check.

## Leaves and what is on them

- **733** (p. 661, recto): col. 0 rows 1267–1309 (21:11 end *tus, et sapientis* – 21:31 end *victoria.*), 43 lines.
  The vote's rows 1297–1298 (labelled col. 0, lines 64–65) each **ran col. 1's line into col. 0's**: col. 0 keeps
  *grum cupiditas occidit, quoniam* / *nolunt eius manus operari. Sem-*; col. 1's two lines *piger, leo foris est, in
  mediis vicis* / *interficiar. Gurges profundus est* split off as `+ 733 1 911–912` (after row 1334 *Dicit*). Col. 1:
  *CAPVT XXII.* (the vote's `\c 21`, row 1316 → **`\c 22`**; no summary), then 22:1–5's **eleven lines lost by the
  vote** (*LOnge præferenda est fama di-* … *qui suam vitam curat, ea declinabit.*): added as `+ 733 1 900–910`; rows
  1317–1346 (22:6 *Instituendus* – 22:20 *vt in Ioua fidu-*). Foot: signature *Tt 3* (row 1347, `% Tt 3`) and
  catchword *ciam* (row 1348, `% ciam`), kept as the vote's two rows. Footnotes *f)–r)* across the page foot in six
  lines (the vote's rows 1310–1315, labelled col. 0 lines 91–96): written one note per row, each vote row given to the
  first note beginning on its line, the others added (`+ 733 1 913–918`).
- **734** (p. 662, verso, running head *SOLOMONIS Cap. 22. 23.*): col. 0 rows 1349–1371 (22:20 *ciam habeas* – 22:29
  end *ris hominibus.*), rule, *CAPVT XXIII.* (the vote's row 1372 `capvt xxur` → **`\c 23`**; no summary), rows
  1373–1387 (23:1 *QVum* – 23:7 *inuitabit ille qui-*), then four lines: *dem, sed animo a te alieno. Quam* and
  *comederis bucceam, euomes, tua-*, **run by the vote into col. 1's rows 1429–1430**, split off as `+ 734 0 900–901`;
  *que elegantia verba perdes. Au-* and *diente vesano, ne loquere: nam* **lost by the vote**: `+ 734 0 902–903`. The
  vote's row 1387 also carried col. 1's *oculorum rubor?* (moved to row 1428, where it stands). Col. 1 rows 1388–1430
  (23:9 end *orationis tuæ* – 23:31 *G. Nolite vino inebriari,*), then two lines **lost by the vote**: *sed cum bonis
  viris H. et se probe* / *gerentibus, G. consuetudinem ha-* (`+ 734 1 900–901`). Footnotes *s)–f)* in five lines
  across the foot, none in the vote (`+ 734 1 902–913`). Catchword ***bete*** flush right under col. 1 (735 opens
  *bete ac versamini*), not in the vote: `+ 734 1 914`. No signature (verso).
- **735** (p. 663, recto, running head *Cap. 23. 24. PROVERBIA.*): col. 0 rows 1431–1442 (23:31 end *bete* – 23:36
  end *iterum requiram.*), rule, *CAPVT XXIIII.* (`\c 24`, row 1443, right; no summary), then 24:1's first two lines
  *MAlos homines ne æmulare,* / *neue eorum comes esse con-* **lost by the vote** (`+ 735 0 900–901`; its row 1444
  `#1 -*" A cupisce` is the third line, *cupisce. Nam et corde per-*); rows 1444–1473 (to 24:15 *Ne insi-*). Col. 1
  rows 1476–1504 (24:15 *diare* – 24:26 end *res corrige. H.*), the line ***Hæc quoqué sunt sapientum.*** (row 1505,
  indented, set as a small heading, but text: KJV 24:23a), rows 1506–1521 (1738's 24:27 *HAbere* – 24:34 *quum
  dementis vineam præteri-*). Foot: signature ***Tt 3*** (sic: 733 is also signed *Tt 3*; seen at 3×, a misprint for
  *Tt 4*, kept as printed) and catchword *rem,* = the vote's row 1522, `% Tt 3 rem,`. Footnotes *g)–k)* across the foot
  in three lines (the vote's rows 1474–1475 = the first two, labelled col. 0 lines 96–97; one note per row, *h)* and
  *k)* added `+ 735 1 900–901`).

**Chapter rows.** `\c 21` (1316) renumbered **`\c 22`** (733 col. 1 prints *CAPVT XXII.*; 733 col. 0 is still ch. 21,
which began on leaf 732); `\c 23` set at row 1372 (734 col. 0, *CAPVT XXIII.*, the vote's `capvt xxur` row); `\c 24`
(1443) right. No chapter on these leaves has a summary.

## Verse numbers

The vote's numbers were wrong almost throughout; every `#N` placed again from the margin and the sense. 1750 has the
same numbers beside the same lines.

Margins: 733 (recto) col. 0 left in the gutter, the tens of 20–23 and 30–31 cut (the units show); col. 1 right,
clear. 734 (verso) col. 0 left (outer), clear; col. 1 right in the gutter, only the first figure of 10–31 shows
(placed by the sequence, the sense and 1750). 735 (recto) col. 0 left in the gutter, the tens cut (23:32–36 show
2–6; 24:1–15 partly cut: *8* shows only its right half); col. 1 right, clear (16–34).

- **Ch. 21** (from v. 12): **12** *Moderatus* (1268), **13** *Qui aurem* (1270), **14** *Donum* (1273, line start),
  **15** *Aequum* (1275), **16** *Homo* (1277), **17** *Egens* (1279), **18** *Iustorum* (1281), **19** *Satius*
  (1283), **20** *Elegantes* (1285), **21** *Qui liberalitatem* (1288), **22** *For-/tium* (1290), **23** *Qui* (1292),
  **24** *Superbus* (1295, line start), **25** *Sua pi-/grum* (1296), **26** *Sem-/per* (1298), **27** *Impiorum*
  (1300), **28** *Testis mendax* (1302), **29** *Frontem* (1304, line start), **30** *Non est* (1305), **31** *Paratur*
  (1307). = KJV 12–31.
- **Ch. 22**: **1** *LOnge* (+733/1/900), **2** *Diues et* (+902), **3** *Cautus* (+904), **4** *Præmium* (+906),
  **5** *Spinæ* (+908), **6** *Instituendus* (1317, line start), **7** *Diues pauperi-/bus* (1319), **8** *Qui serit*
  (1321), **9** *Bonus o-/culus* (1323), **10** *G. L. Vi-/ctoriam* (1325; Castellio's Greek addition, LXX 22:8a/9a,
  closed by *H.* in 1328), **11** *Eiice* (1328, after *H.*; = KJV 10), **12** *Qui et mentis* (1330), **13** *Ioua
  suis* (1332), **14** *Dicit* (1334), **15** *Gurges* (+733/1/912), **16** *Adnexa* (1336), **17** *Qui tenuem*
  (1338), **18** *Præbe* (1341, line start), **19** *Sunt enim* (1343), **20** *quæ quidem* (1345), **21** *Nimirum*
  (1349), **22** *demonstrando* (1351: the numeral 22 stands beside *rate atque scite*, a line opening mid-word; the
  verse begins at *demonstrando* by the sense, KJV 21 *That I might make thee know*; 1750 the same line), **23**
  *Tenuem* (1354), **24** *Nam* (1356), **25** *Noli amicitiam* (1359, line start), **26** *Ne eius* (1361), **27**
  *Noli eorum* (1363; **the margin prints 72**, clear at 1.8×, a misprint for 27; written 27 by the sequence), **28**
  *Ne submoue* (1367, line start), **29** *Vides* (1368). 1738's 11–26 = KJV 10–25, 27 = KJV 26–27, 28–29 = KJV.
- **Ch. 23**: **1** *QVum* (1373), **2** *Et admoue* (1375), **3** *Ne concupisce* (1377), **4** *Ne labo-/ra* (1378),
  **5** *Scilicet* (1380), **6** *Ne vescere* (1383), **7** *Nam, (vt sunt* (1385), **8** *Quam* (+734/0/900), **9**
  *Au-/diente* (+902), **10** *Antiquum* (1389, line start), **11** *Nam* (1391, line start), **12** *Adhibe* (1393),
  **13** *Puerum* (1395, line start), **14** *Tu ferula* (1397), **15** *Fili mi* (1399, line start), **16** *mei-/que*
  (1400), **17** *Improbis* (1402), **18** *Etenim* (1404), **19** *Audi tu* (1405), **20** *Ne sis* (1407), **21**
  *Nam potatores* (1409), **22** *Audi patrem* (1411), **23** *Veritatem* (1413), **24** *Lætitia* (1415), **25**
  *gaudeat* (1417), **26** *Præbe* (1419), **27** *Nam pro-/fundus* (1421), **28** *Ea sane* (1423), **29** *Cui heu?*
  (1425), **30** *vini sectatori-/bus* (1428), **31** *G. Nolite* (1430; Castellio's Greek addition, LXX 23:31a, closed
  by *H.* in 1431), **32** *Vinum ne adspice* (1431, after *H.*; = KJV 31), **33** *Eius exitus* (1434), **34** *Et
  oculi* (1436), **35** *Erisque* (1438, line start), **36** *Verberatus* (1440). 1738's 32–36 = KJV 31–35.
- **Ch. 24**: **1** *MAlos* (+735/0/900), **2** *Nam et corde* (1444), **3** *Sapientia* (1446), **4** *Et scientia*
  (1448), **5** *Vir sapiens* (1451, line start), **6** *Nam industria* (1452; **the margin prints 5** again, a clear
  *5* beside *viribus pollet*, a misprint for 6; written 6 by the sequence and the KJV), **7** *Ad-/eo* (1454), **8**
  *Qui maleficia* (1456), **9** *Stulti* (1458, line start), **10** *Si* (1459), **11** *Libera* (1461), **12** *Quod
  si* (1463), **13** *Come-/de* (1468), **14** *Sic* (1470), **15** *Ne insi-/diare* (1473), **16** *Nam licet* (1477),
  **17** *Inimici* (1480), **18** *Ne id* (1482, line start), **19** *Noli ob* (1483), **20** *Nam non* (1485), **21**
  *Time* (1487), **22** *Nam in-/speratum* (1489), **23** *G. Præcepta* (1492, line start; the Greek addition LXX
  24:22a–e runs to *res corrige. H.* in 1504), **24** *Gladius* (1496), **25** *Nam si* (1498), **26** *Mea dicta*
  (1502), **27** *HAbere* (1506, beside the drop capital; the line *Hæc quoque sunt sapientum.* above it stands
  unnumbered, though by the sense (KJV 24:23a) it begins the verse: **please look** whether `#27` should stand before
  *Hæc*), **28** *Qui no-/centem* (1507), **29** *Qui vero* (1510), **30** *Labra* (1512), **31** *Compone* (1514, line
  start), **32** *Ne sis* (1516), **33** *Ne cogita* (1518, line start), **34** *Quum* (1520, line start; the verse
  goes on at leaf 736's *rem,*). 1738's 1–22 = KJV 1–22, 27–34 = KJV 23–30.

## Letters lost in the gutter

None: the text is whole on all three leaves; the gutter strips show only the margin numerals.

## Misprints and odd forms kept as printed

- Margin numerals **72** for 27 (22:27, 734) and **5** for 6 (24:6, 735), written by the sequence (above).
- Signature ***Tt 3*** on 735 as on 733 (a misprint for *Tt 4*), kept.
- Row 1505 ***quoqué***: a short rising stroke stands over the final *e* (7×), detached from the bowl, like an acute;
  written *é* as printed. **Please look** (it could be a damaged *e*).
- Commas with no space after them, kept: 1333 *tuetur,idemque*; 1355 *tenuis,neue*; 1360 *iracundo,aut*; 1422
  *meretrix,angusta-*; 1432 *rubeat,quia*; 1451 *potentia,peritus* (6×); 1469 *de,mi fili*.
- Tight settings given their space: 1504 *corrige.H.* (written *corrige. H.*); 1455 *vtin*; 1490 *abeis*; 1385
  *Nam,(vt*; 1386 *sordes,)*; many pairs on 734 (*præscribo tibi*, *Ne submoue*, *ris hominibus*, *animo a*).
- 1385–1386 *Nam, (vt sunt eius animi sordes,) te*: the parenthesis with a comma before it and inside it, as printed.
- 1332 *ocu* / 1333 *lis*: **no hyphen** at the line end (733 col. 1, 6×), kept.
- 1285 *irritabili* **no stop** before *Elegantes* (a grey smudge only, 8× raised contrast; 1750 *irritabili.*).
  **Please look.**
- 1270 *malum.*: a small, faint point (10×), read as a full stop (a capital *Qui* and wide space follow).
- 1358 *spoliabit*: the *i*'s dot fused to the stem (looks like *l*); read *spoliabit*.
- 1441 *sentio, experrectus*: a thin space after the comma (5×).
- Line-end hyphens printed as a raised dot or dash: written as hyphens.
- ſ/f decided by the crossbar: 1321 ***serit*** (ſ, nub left only, 7×; the vote's *ferit*); 1355 ***sit*** (*quoniam
  sit tenuis*: the ſi ligature, no bar right of the stem, 14×; the vote's *fit*); 1374 *sit*, 1378 *sit* (ſi); note
  *f)* on 733 ***fit*** (*fit, vt illos puniat Deus*: the fi ligature, crossed both sides, 14×).

## Paragraph indents and drop capitals

No indented text line on the three leaves (every column's left edge checked), except row 1505 *Hæc quoque sunt
sapientum.*, set indented on its own line between 24:26 and the drop capital of 24:27 (a sub-heading in the text).
Drop capitals (each over three lines): +733/1/900 ***LOnge*** (22:1), 1373 ***QVum*** (23:1), +735/0/900 ***MAlos***
(24:1), 1506 ***HAbere*** (1738's 24:27).

## Footnotes (calls taken out of the text rows)

**733** (six lines across the foot; the vote's rows 1310–1315 = lines 1–6; `+ 733 1 913–918`):

- *f) dum iniuriam non persequitur, fit, vt illos puniat Deus. Vide cap. 25, 22. et contra cap. 24, 17.* (1310) —
  call before **Moderatus** (1268, 21:12).
- *g) boni euadent, mali punientur.* (1311) — call before **Iustorum** (1281, 21:18).
- *h) sapiens diuitias parit, stultus decoquit.* (+913) — call before **Elegantes** (1285, 21:20).
- *i) vires superat sapientia.* (1312) — call before **For-/tium** (1290, 21:22).
- *k) qui testatur quæ audiuit aut vidit.* (+914) — call before **auditor** (1303, 21:28).
- *l) non interficietur.* (1313) — call before **semper** (1303, 21:28 *auditor homo ˡ semper loquetur*).
- *m) caussa.* (+915) — call before **verbere** (1323, 22:8).
- *n) homo liberalis et misericors.* (+916) — call before **Bonus** (1323, 22:9).
- *o) eos qui dicunt quod sciunt, hoc est veraces.* (1314) — call before **scientiam** (1333, 22:12).
- *p) domi se præ pigritia tenet, perinde ac si in vrbe grassentur leones.* (+917) — call before **Dicit** (1334,
  22:13).
- *q) scilicet mulierum.* (1315) — call before **alienarum** (1335, 22:14).
- *r) sibi.* (+918) — call before **diuiti** (1340, 22:16).

**734** (five lines across the foot, none in the vote; `+ 734 1 902–913`):

- *s) iniuriam repellere nequeat.* — call before **sit** (1355, 22:22 *quoniam ˢ sit tenuis*).
- *t) te creditor pigneretur.* — call before **tibi** (1366, 22:27 *ne, si soluendo non sis, ᵗ tibi lectus*).
- *u) adpetitum co-hibe.* — call before **admoue** (1375, 23:2); *co-/hibe* over the note's line end.
- *x) diuitias comparandi.* — call before **prudentia** (1379, 23:4 *ista ˣ prudentia*).
- *y) tibi apud sordidum insuaues erunt epulæ, nec proderit sermonis elegantia, quæ solet in conuiuiis adhiberi.* —
  call before **Quam** (+734/0/900, 23:8).
- *z) Deum.* — call before **vindicem** (1391, 23:11).
- *a) fiet melior, suppliciumque vitabit.* — call before **non** (1396, 23:13 *verberabis, ᵃ non morietur*).
- *b) lætitia exsiliam.* — call before **mei-/que** (1400, 23:16).
- *c) exspecta præ-mium, non frustraberis.* — call before **tandem** (1404, 23:18); *præ-/mium* over the line end.
- *d) pigritia, piger.* — call before **sopor** (1411, 23:21).
- *e) adfice gaudio patrem, cet.* — call before **gaudeat** (1417, 23:25).
- *f) Hoc in Hebræo parum apte positum, interposui Græco.* — call before **et se probe** (+734/1/900, 23:31 *viris
  H. ᶠ et se probe*).

**735** (three lines; the vote's rows 1474–1475 = lines 1–2; `+ 735 1 900–901`):

- *g) Ebrius sensu caret, et pocula subinde repetit.* (1474) — call before **Verberatus** (1440, 23:36). The *t* of
  *caret* worn (looks like *z*).
- *h) ex omnibus periculis emer-gunt boni.* (+900) — call before **licet** (1477, 24:16 *Nam ʰ licet septies*).
- *i) Iouæ et regis.* (1475) — call after *omnibus*, before **vtriusque** (1491, 24:22).
- *k) scilicet aliorum, Hoc est, alii eum deoscula-buntur præ amore.* (+901) — call before **Labra** (1512, 1738's
  24:30). The worn footnote type: *Hoc* (the *o* small and broken, 5×), *eum* (a closed *e*, 5×), the capital *H*
  after a comma and the comma after *est* as printed.

## Castellio's marks; asterisks

- 22:10 (1325) ***G. L.*** *Victoriam … accipientium.* ***H.*** (1328): the Greek and Latin addition (LXX).
- 23:31 (1430) ***G.*** *Nolite vino inebriari, sed cum bonis viris* ***H.*** *et se probe gerentibus,* ***G.***
  *consuetudinem habete ac versamini.* ***H.*** (1431).
- 24:16 (1478) *septies* ***G. L.*** *in die* ***H.*** *cadat iustus*.
- 24:23 (1492) ***G.*** *Præcepta seruans filius* … 24:26 (1504) *res corrige.* ***H.***
- **Asterisk**: row 1477 *eius cubile.* **\*** *Nam licet septies* (24:16): an asterisk before *Nam*, no note with it
  on the page: taken out.
- Every other `*` or stray sign in the vote (1285, 1303, 1391 *Nam\**) is OCR noise or a footnote call.

## Rows lost, added, removed

- **Removed**: none.
- **Added (42)**: `+ 733 1 900–910` (22:1–5's eleven lines under *CAPVT XXII.*); `+ 733 1 911–912` (col. 1's two lines
  the vote ran into rows 1297–1298); `+ 733 1 913–918` (footnotes h, k, m, n, p, r); `+ 734 0 900–901` (two lines the
  vote ran into rows 1429–1430); `+ 734 0 902–903` (two lines lost at col. 0's foot); `+ 734 1 900–901` (two lines lost
  at col. 1's foot); `+ 734 1 902–913` (footnotes s–f); `+ 734 1 914` (catchword *bete*); `+ 735 0 900–901` (24:1's
  first two lines); `+ 735 1 900–901` (footnotes h, k).
- **Changed into `%` rows**: 1310–1315 (733's notes), 1347–1348 (*Tt 3*, *ciam*), 1474–1475 (735's notes), 1522
  (*Tt 3 rem,*).
- **Moved within rows**: 1387's *oculorum rubor?* to 1428; 1429–1430's col.-0 halves to +734/0/900–901.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording, spelling and OCR noise aside, except:
- **24:24 (1497)**: 1738 *carnea: ei quisquis traditur* (*ei* clear at 1.8×); 1750's OCR *et quisquis*: probably the
  OCR.
- Punctuation only: 21:12 1750 *iustus, impios*; 23:7 1750 *Nam ( vt sunt eius animi sordes)* (no commas), 1738
  *Nam, (vt sunt eius animi sordes,)*; 24:12 1738 *neges, istud*, 1750 *neges istud*; 21:19 1738 *irritabili* (no
  stop), 1750 *irritabili.*. All read as 1738 prints them.
- The vote's own wrong words, corrected from the page: 1482 *videos* → *videns*; 1355 *fit* → *sit*; 1321 *ferit* →
  *serit*; 1407 *vim* → *vini*.

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 21:11–31; 22:1–29; 23:1–35; 24:1–30. Every clause is present on the page and in
my reading: 22:1–5 (all on the added rows), 22:13 (*Dicit piger … interficiar*, its second line on +733/1/911–912),
22:14, 22:20–21; 23:8–9 (on the added rows +734/0/900–903), 23:29–30, 23:31 (the KJV's *Look not thou upon the wine*,
1738's 32); 24:1 (its first line on the added rows), 24:12, 24:23 (*Hæc quoque sunt sapientum*, as its own line).
1738 adds the Greek passages 22:10, 23:31 and 24:23–26 (marked *G.*). The page lacks nothing the Hebrew has: KJV
22:26–27 are both in 1738's 27 (*qui manum præbent … ne, si soluendo non sis, tibi lectus tuus subtrahatur*).

## Uncertain readings for Claude to check on the page

1. Row 1505 *quoqué*: the stroke over the *e* (735 col. 1, line 78).
2. 24:27: `#27` at *HAbere* (beside its numeral) or before the line *Hæc quoque sunt sapientum.* (KJV 24:23a).
3. Row 1285 *irritabili* with no stop (733 col. 0, line 22).
4. 735 col. 0: the margin's second *5* (beside *viribus pollet*, 24:6), read as a misprint for 6.
5. Signature *Tt 3* on 735 (as on 733).
6. Row 1332–1333 *ocu*/*lis* with no hyphen.
7. Note *k)* on 735: *Hoc est, alii eum* in worn type.

## Summary

298 rows written for rows 1267–1522 (all 256 of the vote's rows, 42 added); 214 of the vote's rows changed (leaf 733:
72, 734: 72, 735: 70; text, verse numbers, chapter rows, catchword/signature and footnote rows); none removed; 42
added (11 + 2 lines under *CAPVT XXII.* and from col. 0, 4 + 2 lines on 734, 2 lines of 24:1, 20 footnotes, the
catchword *bete*).

---

# Reader 07: rows 1523–1773 (Proverbs 24:35 *rem, animaduerti* – 28:19 *Qui suam colit hu-/mum,*), leaves 736–738

Every row was read on the whole page images (`1738-page-0736/0737/0738.jpg`), each column cut into six bands at
1.4–1.5× with ffmpeg, and at 3–9× (grey) for doubtful letters (f/ſ), stops, footnote calls and letters, and the
margin numerals. The vote's row labels were checked against the pages line for line; the reading sheets were not
needed. 1750 (`sources/archive/1750/text.txt` lines 94880–95200), set line for line with 1738 here and with the same
numbers, used only as a check on wording and on the margin numerals the gutter cuts; KJV/BSB for the omission check.

## Leaves and what is on them

- **736** (p. 664, verso, running head *SOLOMONIS Cap. 24. 25.*, not in the vote): col. 0 rows 1523–1532 (24:35
  *rem, animaduerti* – 24:37 end *more hominis scutati.*), rule, *CAPVT XXV.* (`\c 25`, row 1533: **right**; no
  summary), then **25:1's three lines** (*Hæ quoque sunt Solomonis senten-* / *tiæ, quas Hezechiæ Iudææ regis* /
  *homines composuerunt.*) **lost by the vote**: added as `+ 736 0 900–902`; then 25:2 with the drop capital
  (*DEo*), rows 1534–1560 (to 25:13 *aurem au-*). Col. 1 rows 1562–1601 (25:13 *dientem* – 25:30 end *sui
  incontinens.*), 40 lines. Footnotes *l)–u)* across the foot in five lines: the vote had only the last note's line
  (row 1561, labelled 736/0/93, garbled) → `% u) …`; the others added as `+ 736 1 900–908`. Row 1561 is placed
  after the other notes (out of the vote's order). **Catchword *CAPVT*** flush right under col. 1 (737 opens with
  *CAPVT XXVI.*), no signature: the vote's row 1602 (`\c 26`, 736/1/85) is this catchword, not a chapter start →
  `% CAPVT`.
- **737** (p. 665, recto, *Cap. 26. 27. PROVERBIA.*): col. 0 opens with *CAPVT XXVI.* (`\c 26`, row 1603: **right**;
  no summary), drop capital *VT*, rows 1604–1647 (26:1 – 26:20 end *certamen accendit.*), 44 lines. Col. 1 rows
  1648–1663 (26:21 – 26:27 end *xationem.*), rule, *CAPVT XXVII.* (`\c 27`, row 1664: **right**; no summary),
  **27:1–2's four lines** (*NE glorieris in diem crastinum:* … *tuum os: alter, non tua labia.*) **lost by the
  vote**: added as `+ 737 1 900–903`; rows 1665–1686 (27:3 – 27:13 *Cautus animaduer-*). Footnotes *x)–g)* in six
  lines, **not in the vote** → `+ 737 1 904–913`. Catchword *sum* flush right under col. 1 (738 opens *sum malum*),
  no signature: vote row 1687 (`sum.`, a text row) → `% sum` (no stop on the page).
- **738** (p. 666, verso, *SOLOMONIS Cap. 27. 28.*): col. 0 rows 1688–1723 (27:13 *sum malum euadit* – 27:29 end
  *rum victui.*), 36 lines, rule, *CAPVT XXVIII.* (`\c 28`, row 1724: **right**; no summary), **28:1–2's four
  lines** (*FVgiunt impii, persequente* … *propter regionis peccatum fre-*) **lost by the vote**: added as
  `+ 738 0 900–903`. Col. 1 rows 1725–1766 (28:2 *quentes* – 28:19 *Qui suam colit hu-*), 42 lines. Footnotes
  *h)–x)* in eight lines: the vote had lines 2–7 (rows 1768–1773, garbled); one row per note, the vote's rows given to
  the notes that begin on their lines (k, m, n, p, s, u), the rest added as `+ 738 1 900–907` (h, i, l, o, q, r, t,
  x). Catchword *mum,* flush right under col. 1 (739 opens *mum, victu*): vote row 1767 (`mum,`, a text row) →
  `% mum,`, placed after the notes (out of the vote's order).

**Chapter rows.** `\c 25` (1533), `\c 26` (1603), `\c 27` (1664) and `\c 28` (1724) each stand where the page's
*CAPVT* stands: kept. **Of the two `\c 26` rows, 1603 (737) is right; 1602 (736/1/85) is the catchword *CAPVT***
at 736's foot, rewritten as `% CAPVT`. No chapter in my range has a summary.

**Proverbs 25:1** (the heading of the new collection): 1738 sets it **as a short paragraph of its own** under
*CAPVT XXV.*, in roman type like the text, **before** the chapter's drop capital: its first line flush left with
the margin's *1*, its second and third lines **indented** (a hanging indent, as a heading), and the drop capital
*D* opens 25:2 (*DEo rem celare*). No italic, no rule. 1750 sets it the same way (its OCR: *Hae quoque funt
Solomonis fen-/tentiae, quas Hezechiae Iudaeae/regis homines compofuerunt.*, then the drop capital).

## Verse numbers

Margins: 736 col. 0 left (outer), clear; 736 col. 1 right (gutter), cut to fragments; 737 col. 0 left (gutter),
1–9 clear, **10–20 cut to their last digit** (*o, 1, 2 … 9, o*); 737 col. 1 right (outer), clear; 738 col. 0 left
(outer), clear; 738 col. 1 right (gutter), clear enough. Every `#N` placed again: the vote's were wrong almost
everywhere (24:35–37 as *#22–#24*; 25 numbered 1–9 only; 26 from 8 on; 27 from 6 on; 28 *#1* on 28:2). Where a
numeral was cut, placed by the visible fragment, the sequence and the sense; 1750 prints the same numbers beside
the same lines.

- **Ch. 24** (end; 1738 numbers 37 against the KJV's 34): **35** *animaduerti* (1523, within the line *rem,
  animaduerti*: the numeral beside it; KJV 31), **36** *id quod* (1526, KJV 32), **37** *Paullisper* (1528, KJV
  33–34).
- **Ch. 25** (30 against the KJV's 28: the two *G. L.* additions numbered in): **1** *Hæ quoque* (+736/0/900),
  **2** *DEo* (1534), **3** *Quam sublime* (1536), **4** *Tolle ex argento* (1539), **5** *Tolle ex conspe-/ctu*
  (1540), **6** *Ne te apud* (1542), **7** *Nam satius* (1544), **8** *Ne cito* (1547), **9** *Ita de caussa* (1550,
  line start), **10** *ne te dedecoret* (1552; KJV 10), **11** *G. L. Gratia et a-/micitia* (1554, LXX 10a),
  **12** *H, Aurea* (1556, KJV 11), **13** *In-/auris* (1558, KJV 12), **14** *Quale niuis* (1562), **15** *Nubes*
  (1565), **16** *Lentitudine* (1567), **17** *Mel nactus* (1569), **18** *Rarius* (1571), **19** *Malle-/us*
  (1573), **20** *Dens* (1576), **21** *Quod est detrahere* (1578, KJV 20), **22** *Si esurit* (1581, KJV 21),
  **23** *Nam carbonibus* (1583, KJV 22), **24** *G. L. Vt tinea* (1585, LXX 20a), **25** *Vt aquilo* (1588, KJV 23),
  **26** *Præstat* (1590), **27** *Quod est aqua* (1592), **28** *Turbatus* (1595), **29** *Neque multum* (1597),
  **30** *Vrbs* (1599, KJV 28). 14–30 (col. 1, the gutter) placed by sense and 1750, the fragments agreeing.
- **Ch. 26** (27 against the KJV's 28: KJV 18–19 one verse): **1** *VT* (1604), **2** *Vt mobilitate* (1606), **3**
  *Equo* (1608), **4** *Ne responde* (1610), **5** *Responde* (1612), **6** *Truncat* (1614), **7** *Vt claudum*
  (1616), **8** *Quale fundæ* (1619), **9** *Qua-/lis spina* (1620), **10** *Magister* (1623, numeral cut to *o*),
  **11** *Vt canis* (1625), **12** *Si videas* (1627), **13** *Dicit piger* (1630), **14** *Vt foris* (1631), **15**
  *Ab-/dit* (1632), **16** *Se-/pties* (1634), **17** *Pre-/hendit* (1636), **18** *Qualis est, qui insani-/am*
  (1639, KJV 18–19), **19** *Vbi desunt* (1643), **20** *Prunam* (1646, numeral cut to *o*), **21** *Calumniatoris*
  (1648), **22** *Argenti* (1650), **23** *Ex labris* (1652), **24** *Quamuis* (1654), **25** *Cuius odium* (1657),
  **26** *Qui foueam* (1659), **27** *Lingua mendax* (1661, KJV 28). 10–20 placed by the last digits the gutter leaves.
- **Ch. 27** (29 against the KJV's 27: KJV 10 split, and the *G. L.* addition after KJV 21): **1** *NE* (+737/1/900),
  **2** *Laudet* (+902), **3** *Grauis* (1665), **4** *Crudelis* (1667), **5** *Melior* (1668), **6** *Amici* (1670),
  **7** *Satur* (1672), **8** *Qualis auicula* (1674), **9** *Vt vnguentum* (1676), **10** *Tu-/um aut tui patris*
  (1678, KJV 10a), **11** *Potior* (1681, KJV 10b), **12** *Sapias* (1683), **13** *Cautus* (1686), **14** *Cape*
  (1689), **15** *Qui alteri* (1692), **16** *Stillicidium* (1695), **17** *Eam qui* (1697), **18** *Vt ferrum*
  (1699), **19** *Qui ficum* (1701), **20** *Vt aqua* (1703), **21** *Vt orcus* (1705), **22** *Ar-/gentum* (1706, KJV
  21), **23** *G. L. Impro-/bi* (1708, LXX 21a), **24** *H. Stultum* (1710, KJV 22), **25** *Agnosce* (1713), **26**
  *Non enim* (1714), **27** *Exsistunt* (1716), **28** *Agni* (1718), **29** *Sufficiet* (1720, KJV 27).
- **Ch. 28** (to 19): **1** *FVgiunt* (+738/0/900), **2** *Quemadmodum* (+902: **the numeral stands beside the next
  line**, *propter regionis*, below the drop capital; the verse begins by the sense on the line above), **3** *Vir
  pauper* (1727), **4** *Legis* (1730), **5** *Homines mali* (1732), **6** *Præ-/stantior* (1734), **7** *Qui legem*
  (1737), **8** *Qui suas* (1739), **9** *Qui aurem* (1742), **10** *Qui probos* (1744), **11** *Diues* (1747), **12**
  *Exsultare* (1749), **13** *Qui sua peccata* (1751), **14** *Beatus* (1754), **15** *Fremens* (1757), **16**
  *Expers* (1759), **17** *Homo vitæ* (1761), **18** *Qui se præbet* (1764), **19** *Qui suam colit* (1766).

Where a verse opens with Castellio's mark, the `#N` stands before the mark.

## Castellio's marks; asterisks

*G. L.* 1554 (25:11 *Gratia et amicitia defendunt …*, LXX 25:10a), 1585 (25:24 *Vt tinea pannum …*, LXX 25:20a),
1708 (27:23 *Improbi mens sceleribus …*, LXX 27:21a); *H.* 1556 (25:12, printed ***H,*** with a comma-shaped stop:
see below), 1710 (27:24 *H. Stultum*). All italic, kept as printed. **No asterisks**: the star-like marks at 1606
(*decet. ˣ Vt mobilitate*) and 1762 (*oppressor ˣ vel*) are the italic *x* calls of notes x).

## Letters lost in the gutter

No text letters lost; only margin numerals (above).

## Misprints and odd forms kept as printed

- **1619 *sundæ*** (26:8 *Quale sundæ lapidem*, for *fundæ*): the first letter has the nub on the left only, no bar
  to the right of the stem, unlike the *f* of *fatuitatem* in the lines above (8×). A misprint, kept.
- **1693 *surrrexit*** (27:15, three *r*, clear at 3×).
- **Note q) (736) *frangiturr*** (for *frangitur*): a second *r* after *-itur* (4×, 9×). Please look.
- **Note s) (736) *pnniat*** (for *puniat*), clear.
- **Note y) (737) *iuberet tire.*** (for *ire*): *iuberet* ends the line, *tire.* begins the next. Kept.
- **Note o) (738) *consnmuntur*** (for *consumuntur*), clear at 4×.
- 1683 *mi filii,* (27:12; 1750's OCR *mi fili*): two dotted *i* after *fil*, clear at 5×. Kept.
- 1741 ***benefico*** (28:8 *congerit benefico in pauperes*; 1750's OCR *beneficio*): clear at 5×, no *i* before
  *co*; the sense (*for one kind to the poor*) is good. Kept.
- Forms as printed: 1528 *Paullisper*, 1544 *adscende*, 1550 *caussa*, *disceptato*, 1557 *cælaturis*, 1567
  *Lentitudine*, 1619 *adligare*, 1640 *simulans*, 1676 *suffitus*, 1680 *desere*, 1691 *caussa*, 1713 *adplica*,
  1716 *Exsistunt*, 1717 *adparent*, 1740 *fenore*, 1750 *perhonestum*.
- **f/ſ decided at 5–8×**: 1619 *sundæ* (ſ, above); 1651 *infesta* (f), 1740 *fenore* (f), 1676 *suffitus* (ſ + ff).
- Commas without a following space, kept: 1524 *vrticas,eiusque*, 1583 *sitit,præbe*, 1605 *uia,sic*, 1619
  *adligare,tale*, 1717 *gramina,adparent* and *stirpes,montanæ-*; note l) (738) *intelliges,qualis*.
- 1641 *necem;* a semicolon (5×).
- Drop capitals written with their word: 1534 *DEo*, 1604 *VT*, +737/1/900 *NE*, +738/0/900 *FVgiunt*.
- 1746 *interea*: a faint grey triangle over the final *a* (5×), lighter than the type, like a speck: not written as
  an accent. Please look.
- Note u) (738) is printed with an opening bracket, ***(u)*** (or *[u)*), unlike the others: written `% (u) Deum
  metuit.`

## Stops to check (comma-shaped marks where 1750 has a full stop)

- 1538 *inexplicabilis,* (25:3 end, at the column edge).
- 1556 ***H,*** (25:12): the mark after the italic *H* has a tail below the line (8×), unlike the round point after
  *infamis.* beside it.
- 1558 *pronuntiata,* (25:12 end): tail below the line (8×).
- 1712 *stupiditas,* (27:24 end): tail below the line (8×).
Written as commas, as they look; 1750's OCR has full stops at all four. Please look.

## Paragraph indents and drop capitals

One indent in my range: **25:1's second and third lines** (+736/0/901–902), a hanging indent under the flush first
line (the heading of the new collection, above). Otherwise no indented line (each column's left edge checked). Drop
capitals at 25:2, 26:1, 27:1, 28:1 (above).

## Footnotes (calls taken out of the text rows)

- **736** (five lines; vote row 1561 = u; `+ 736 1 900–908` the rest):
  - *l) Deus vt magister rem celat, quo discipulos exerceat. Rex tamquam discipulus rem scrutatur.* — before
    **rem** (1534, *DEo ˡ rem celare*).
  - *m) turpiter victus.* — before **turpatus** (1549).
  - *n) tuum aliquod peccatum, dum consilium petis ab amico.* — before **arcanum** (1551).
  - *o) tuum arcanum patefaciendo. Quomodo enim celabis alie-num, quum tuum non celes?* — before **dedecoret**
    (1552).
  - *p) promittit neque præstat.* — before **se iactat** (1566).
  - *q) placatur eiusque frangiturr vel ossea durities.* — before **demulcetur** (1568).
  - *r) vt aceto nitrum redditur asperius, sic mæstus animus carmine exacerbatur.* — before **aceto** (1580).
  - *s) in caussa eris, vt Ioua illum vrat ac pnniat. Vide cap. 21, 12. et 24,17.* — before **carbonibus** (1584).
  - *t) proditoris et calumniatoris.* — before **clandestinam** (1589).
  - *u) improbus ob vnum viri boni delictum totam eius vitam damnat.* — before **Turbatus** (1595).
- **737** (six lines; all added, `+ 737 1 904–913`):
  - *x) quam facile volant aues, tam facile vitantur, quæ quis inique imprecatur.* — before **Vt mobilitate**
    (1606; star-like).
  - *y) perinde agit, ac si suo nuntio pedes crudeliter truncaret, deinde eum iuberet tire.* — before **Truncat**
    (1614). *suo* is blotted (*s*, a blot, *o*).
  - *z) absurdum est.* — before **Quale fundæ** (1619).
  - *a) nec spinam ebrius, nec sententiam stultus tractare potest.* — before **Qua-/lis spina** (1620).
  - *b) sapiens per seipsum, non per stultos, curat negotia.* — before **Magister** (1623).
  - *c) ad cibum capiendum.* — before **ad os** (1634, *ægre ᶜ ad os*).
  - *d) foeda res.* — before **Argenti scoria** (1650).
  - *e) multa.* — before **septem** (1656).
  - *f) domi manendum.* — before **Qualis auicula** (1674).
  - *g) ne sint tibi ade-undi longinqui fratres, habeto propinquos amicos.* — before **et tui fratris** (1680).
- **738** (eight lines; vote rows 1768–1773 = k, m, n, p, s, u; `+ 738 1 900–907` h, i, l, o, q, r, t, x):
  - *h) hoc adsentatoris est.* — before **Qui alteri** (1692). **The letter looks like *b*** both at the call and at
    the note (8×), as reader 04 found at 15:27; written *h* by sequence (737 ends at *g*, 738 goes on *i, k*).
  - *i) mulier se clamore patefacit, sicut vnguentum odore, si in manu sit.* — before **clamaturum** (1698).
  - *k) arctissima amicitiæ coniunctio.* — before **Vt ferrum** (1699).
  - *l) vt in aqua cernis, quale sit tuum corpus, sic in consideranda tua mente intelliges,qualis homo sis.* —
    before **Vt aqua** (1703).
  - *m) osten-dit.* — before **hominem** (1704).
  - *n) exploratur.* — before **cote** (1707).
  - *o) ceteræ diuitiæ consnmuntur æuo, sed pecora et herbæ prole perpetuantur.* — before **Non enim** (1714).
  - *p) regnum.* — before **co-/rona** (1715).
  - *q) non diu durant.* — before **fre-/quentes** (+738/0/903, *peccatum ᑫ fre-*).
  - *r) his potietur aliquis be-neficus.* — before **is eas** (1740).
  - *s) beatos et fortunatos esse.* — before **Exsultare** (1749).
  - *t) pauci sunt et latent boni. Vide finem capitis.* — before **requiruntur** (1751).
  - *(u) Deum metuit.* — before **pauet** (1755).
  - *x) nemo eum a periculo reuocabit; est omnibus inuisus.* — before **vel ad bara-/thrum** (1762; star-like).

## Rows lost, added, removed

- **Removed**: none.
- **Added (38)**: `+ 736 0 900–902` (25:1's three lines); `+ 736 1 900–908` (footnotes l–t); `+ 737 1 900–903`
  (27:1–2's four lines); `+ 737 1 904–913` (footnotes x–g); `+ 738 0 900–903` (28:1–2's four lines);
  `+ 738 1 900–907` (footnotes h, i, l, o, q, r, t, x).
- **Changed into `%` rows**: 1602 (`\c 26` → `% CAPVT`, the catchword), 1687 (`% sum`), 1767 (`% mum,`); 1561 and
  1768–1773, the vote's footnote lines, rewritten as one note each.
- **Out of the vote's order** (for `merge.py`'s `MOVED`): 1561 (736's note u, after col. 1's text and the added
  notes) and 1767 (catchword, after 1768–1773).
- No columns run together on these leaves: each vote row is the page line its label gives (col. 0: 10 + 3 + 27, 44,
  36 + 4 lines; col. 1: 40, 16 + 4 + 22, 42 lines). The lines the vote lost are all under the *CAPVT* headings
  (25:1, 27:1–2, 28:1–2).
- Lines rebuilt from the page where the vote garbled words: most (199 of 251 rows changed), e.g. 1534–1536 (*T^vEo'rem
  celare* → *DEo rem celare*, the vote's *§ \*-\** dropped), 1539–1540 (*e-/t fiftori vas* → *et exi-/bit fictori
  vas*), 1549–1550 (*"uurpaUisabaltero.* → *turpatus ab altero.*, *discrptatocumak* → *disceptato cum al-*), 1604–1606,
  1623, 1689, 1698–1701, 1706–1709, 1715–1717, 1762.

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording throughout, spelling and OCR noise aside:
- 27:12 (1683) 1738 *mi filii*, 1750's OCR *mi fili*: perhaps a 1738 misprint (*fili* the vocative); kept as printed.
- 28:8 (1741) 1738 *benefico*, 1750's OCR *beneficio*: 1738 clear, and the better sense.
- 25:5 (1540) 1738 *et exi-/bit fictori vas* (1750 *et exi-/bitfictori vas*): the same.
- 26:8 (1619) 1738 *sundæ*, 1750 *fundæ*: a 1738 misprint (above).

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 24:31–34 (1738's 35–37); 25:1–28 (with the two *G. L.* additions, numbered 11
and 24); 26:1–28; 27:1–27 (with *G. L.* 23); 28:1–19. Every clause is present: 25:1 (the heading, which the vote
lost), 25:7's *huc adscende … deiici cernas*, 25:20's three images, 25:21–22, 26:10 as Castellio renders it
(*Magister obit omnia: qui vero stultum conducit, infidum conducit*), 26:18–19 in one verse, 27:1–2 (lost by the
vote, restored), 27:10's two halves (1738's 10 and 11), 27:16 (*ventum recondit aut clamaturum in dextra sua
vnguentum*), 28:1–2 (restored), 28:17. The page lacks nothing the Hebrew has, and no clause the page has is missing
from my reading.

## Uncertain readings for Claude to check on the page

1. Rows 1538 *inexplicabilis,*, 1556 *H,*, 1558 *pronuntiata,*, 1712 *stupiditas,*: comma-shaped stops (tail below
   the line) at verse ends, where 1750's OCR has full stops (736 col. 0 lines 22, 40, 42; 738 col. 0 line 28).
2. Note q) (736 foot, line 2) *frangiturr*.
3. Row 1619 *sundæ* (737 col. 0 line 24): ſ by the bar.
4. Row 1746 *interea*: a faint mark over the final *a* (not written).
5. 738's first note and its call (row 1692): *h* by sequence, looks like *b*.
6. 28:2 placed at *Quemadmodum* (+738/0/902), a line above its numeral.
7. Row 1683 *mi filii,*.

## Summary

289 rows written (all 251 of the vote's rows in my range, 38 added); 199 of the vote's rows changed (text, verse
numbers, footnotes, catchwords); none removed; 38 added (11 text lines the vote lost under the *CAPVT* headings of
25, 27, 28; 27 footnotes). Chapters `\c 25`, `\c 26` (1603), `\c 27`, `\c 28` kept where the *CAPVT* headings stand;
the other `\c 26` (1602) is 736's catchword *CAPVT*, rewritten `% CAPVT`. 25:1 is set as its own paragraph before
the drop capital, with a hanging indent.

---

# Reader 08: rows 1774–1985 (Proverbs 28:19 end *mum, victu satiabitur* – 31:31 *in curiis sua laudent opera.*), leaves 739–741

Every row was read on the whole page images (`1738-page-0739/0740/0741.jpg`), each column cut into bands of about
eight lines at 2× with ffmpeg, and at 5–6× (grey, raised contrast where faint) for doubtful stops, f/ſ, footnote calls
and letters, the catchwords and the margin numerals (the gutter strips cut separately at 3–4×). The vote's row labels
were checked against the pages line for line (each column's lines counted on the page against the vote's rows); the
reading sheets were not needed. Leaves 739–740 were saved as `reader-08.partial.*` along the way. 1750
(`sources/archive/1750/text.txt` lines 95200–95545) used only as a check on wording and margin numbers (it sets the
same lines with the same numbers and prints no footnotes); KJV/BSB for the omission check.

## Leaves and what is on them

- **739** (p. 667, recto): col. 0 rows 1774–1797 (28:19 end *mum, victu satiabitur* – 28:28 end *multi sunt iusti.*),
  24 lines; rule, *CAPVT XXIX.* (`\c 29`, row 1798, right; no summary), then **29:1–9's nineteen lines lost by the
  vote** (*PErtinax et duræ ceruicis homo* … *homine stulto litigans, stomachan-*), added `+ 739 0 900–918`. Col. 1
  rows 1799–1840 (29:9 end *do, ridendo, nihil requietis habet.* – 29:27 end *morati sunt inuisi.*): the vote's `#1`
  on row 1799 is wrong (it is 29:9's end) and is taken off. Rule, *CAPVT XXX.* (`\c 30`, row 1841, right; no
  summary), then **the line *Dicta Aguris Iacæ filii, oraculum.*** (30:1, margin *1*), lost by the vote: `+ 739 1
  900`. Footnotes *y)–g)* across the page foot, none in the vote: `+ 739 1 901–909`. Catchword ***Ait*** (740 opens
  *AIt*), not in the vote: `+ 739 1 910`. No signature.
- **740** (p. 668, verso, running head *SOLOMONIS Cap. 30. 31.*): col. 0 rows 1842–1885 (30:2 *AIt* – 30:17
  *effodient fluuiales corui,*), 44 lines, all in the vote. Col. 1 rows 1886–1918 (30:17 end *et aquilini pulli* –
  30:31 end *qui iras, litem.*), rule, *CAPVT XXXI.* (`\c 31`, row 1919, right; no summary), then **31:1's two lines
  lost by the vote**: *Dicta Lamuelis regis, quo oraculo* / *eum sua mater erudiuit.* (`+ 740 1 900–901`), rows
  1920–1924 (31:2 *QVid* – 31:3 *tuum vitæ institutum in regum*). Footnotes *h)–r)* in five lines across the foot,
  none in the vote: `+ 740 1 902–911`. Catchword ***perni-*** flush right under col. 1 (741 opens *perniciem.*) = the
  vote's row 1925 (labelled col. 1 line 97, as text): made `% perni-` and put after the footnotes. No signature
  (verso).
- **741** (p. 669, recto, running head *Cap. 31. PROVERBIA.*): col. 0 rows 1926–1953 (31:3 end *perniciem.* – 31:16
  *suaque bra-*), 28 lines; col. 1 rows 1958–1985 (31:16 end *chia confirmat.* – 31:30 *in curiis sua laudent
  opera.*), 28 lines: **Proverbs ends here**. Footnotes *s)–b)* across the page foot in four lines (the vote's rows
  1954–1957, labelled col. 0 lines 59–62 = the four lines; one note per row, each vote row given to the first note
  beginning on its line (*s*, *x*, *y*, *a*), the others added `+ 741 1 900–903` (*t*, *u*, *z*, *b*)). Then the
  ornament (not text) and the catchword ***ECCLE-*** flush right, not in the vote: `+ 741 1 904`, `% ECCLE-`. No
  signature seen. Nothing after it is ours.

**Chapter rows.** `\c 29` (1798, 739 col. 0), `\c 30` (1841, 739 col. 1) and `\c 31` (1919, 740 col. 1) all stand
where the page prints *CAPVT XXIX.*, *CAPVT XXX.* and *CAPVT XXXI.*; none has an italic summary.

## How 1738 sets chapters 30 and 31

- **30:1** *Dicta Aguris Iacæ filii, oraculum.*: one line of text under *CAPVT XXX.* at the foot of 739 col. 1, in
  the text's roman, numbered *1* in the margin, set like a heading line before the chapter's drop capital; 30:2
  opens leaf 740 with the drop capital ***AIt*** (over three lines), margin *2*.
- **31:1** *Dicta Lamuelis regis, quo oraculo / eum sua mater erudiuit.*: two lines under *CAPVT XXXI.*, the first
  flush, the second indented (a hanging indent, as 25:1 on 736), margin *1*; then the drop capital ***QVid*** (over
  three lines), margin *2*.
- **31:10–31** (the acrostic; 1738's 31:9–30): **no heading, no indent, no letters**; running prose like the rest.
  Only footnote *u)* (*Hæc vsque ad finem scripta sunt Hebraice ordine litterarum.*), called before ***Strenuam***
  (1939), marks it. *Strenuam* begins its line (row 1939) after *patrocinare.* ends the line above, but the line is
  not indented (left edge checked at 2× against rows 1937–1940).
- Agur's numerical sayings (30:15–31) likewise run on as prose, no indents.

## Verse numbers

The vote's numbers were wrong almost throughout (it numbered from 13 in ch. 28 and again from 1 at wrong places);
every `#N` placed again from the margin and the sense. 1750 has the same numbers beside the same lines.

Margins: 739 (recto) col. 0 left (in the gutter), col. 1 right: all read (the tens partly cut in col. 0 but legible).
740 (verso) col. 0 left (outer), clear; col. 1 right (gutter): clear but for *18*, of which only the *1* and part of
the *8* show (placed by the sequence and 1750). 741 (recto) col. 0 left (gutter): the tens cut throughout (only the
units show; for 31:5, 31:6, 31:15, 31:16 the fragments look like *5* (the left halves of 5/6 cut); placed by the
sequence, the sense and 1750); col. 1 right, clear (17–30).

- **Ch. 28** (from v. 20): **20** *Fidelis* (1776, line start), **21** *Rationem* (1778), **22** *Festinat* (1780),
  **23** *Qui hominem* (1782), **24** *Qui patrem* (1785), **25** *Qui animo* (1788), **26** *Qui animi* (1790),
  **27** *Qui paupe-/ri* (1792), **28** *Quum* (1795). = KJV 20–28.
- **Ch. 29**: **1** *PErtinax* (+739/0/900, drop capital), **2** *Pollentibus* (+902), **3** *Homo sapientiæ* (+904),
  **4** *Rex* (+907), **5** *Homo, qui* (+909), **6** *Peccatum* (+911), **7** *Curat* (+913), **8** *Nugatores*
  (+915), **9** *Vir sapiens* (+917), **10** *Integrum* (1800, line start), **11** *Totum* (1802), **12**
  *Dominatoris* (1804), **13** *Pauper* (1806), **14** *Regis* (1808), **15** *Virga* (1811, line start), **16** *Quo
  plures* (1813), **17** *Corrige* (1816, line start), **18** *Vbi* (1818), **19** *Verbis* (1820), **20** *Vides*
  (1822), **21** *Delicate* (1825), **22** *Iracundus* (1827), **23** *Hominem* (1829), **24** *Qui cum* (1831),
  **25** *Ho-/mines* (1833), **26** *Dominantis* (1836), **27** *Et iustis* (1838). = KJV 1–27.
- **Ch. 30**: **1** *Dicta Aguris* (+739/1/900), **2** *AIt* (1842), **3** *neque sapientiam* (1845; the numeral
  stands beside *tiæ expers,*, the verse begins mid-line by the sense, KJV 3 *I neither learned wisdom*), **4**
  *Quis in cælum* (1847), **5** *Omnis* (1853), **6** *Noli* (1854), **7** *Duo* (1856), **8** *Vanitatem* (1858),
  **9** *ne aut* (1862), **10** *Noli seruum* (1865), **11** *Sunt, qui patres* (1867), **12** *Sunt, qui sibi*
  (1869), **13** *Sunt, qui admodum* (1871), **14** *Sunt, quorum* (1873), **15** *Sanguisuga* (1877), **16** *Tria*
  (1878), **17** *Oculum* (1883), **18** *Tria* (1886), **19** *Talis* (1891), **20** *Ob tria* (1894), **21**
  *regnantem* (1896; margin *21* beside *nere potest: regnantem seruum,*), **22** *Quatuor* (1899), **23** *formicæ*
  (1901), **24** *Cuniculi* (1903), **25** *Locu-/stæ* (1905), **26** *A-/ranea* (1907), **27** *Tria qua-/tuorue*
  (1909), **28** *leo* (1911), **29** *gallus* (1913), **30** *Si quid* (1914), **31** *Qui lac* (1916). 1738's 1–2 =
  KJV 1–2 (1 = KJV 1a, 2 = KJV 1b–2), 3–14 = KJV 3–14, 15 = KJV 15a, 16 = KJV 15b–16, 17 = 17, **18 = KJV 18–19**,
  19–20 = KJV 20–21, **21 = KJV 22–23**, 22–31 = KJV 24–33.
- **Ch. 31**: **1** *Dicta Lamuelis* (+740/1/900), **2** *QVid* (1920, drop capital), **3** *Noli tuas* (1922), **4**
  *Non est* (1926), **5** *ne potus* (1928; the numeral stands beside *principis temetum potare, ne*; the verse
  begins at the line's last word by the sense, KJV 5 *Lest they drink*), **6** *Detur* (1931), **7** *Aperi os tuum
  muto* (1935), **8** *Aperi os tuum, iuste* (1937, line start), **9** *Strenuam* (1939, line start), **10** *Ei
  confidit* (1941), **11** *Ipsa* (1943, line start), **12** *Lanam* (1944), **13** *Similis* (1946), **14**
  *Surgitque* (1948), **15** *Cogitat* (1950), **16** *Sua* (1952), **17** *Sentit* (1958), **18** *Admouet* (1960),
  **19** *Manus* (1962), **20** *Non metuit* (1963), **21** *Stragulam* (1966, line start), **22** *Conspicuus* (1968,
  line start), **23** *Lintea* (1970, line start), **24** *Præ-/clare* (1971), **25** *Os suum* (1973), **26**
  *Familiæ* (1975), **27** *Adsurgunt* (1977), **28** *Multæ* (1979), **29** *Fallax* (1981), **30** *Huic* (1983).
  1738's 1–5 = KJV 1–5, **6 = KJV 6–7** (*Detur … non recordetur*), 7–30 = KJV 8–31. So the acrostic (KJV 31:10–31)
  is 1738's 31:9–30.

No Greek additions (*G.* … *H.*) on these leaves.

## Letters lost in the gutter

None in the text: the gutter strips cut only the margin numerals (above).

## Misprints and odd forms kept as printed

- 1914 ***rex*** with **no stop** before *Si quid* (30:29–30; a wide space, no point at 5× with raised contrast;
  1750 *rex.*). **Please look.**
- 1803 ***inposterum*** as one word (1750 the same).
- 1861 ***meo stato victu*** (*stato*, as printed; 1750 *meo ſtato*).
- 1863 *nec Iouam* (capital I), 1842 ***Ithieli,Ithieli*** (comma, no space).
- Commas with no space after them, kept: 1775 *imitatur,egestate*; 1842 *Ithieli,Ithieli*; 1897 *saturum,inuisam*;
  1917 *premit,exprimit*; 1918 *sum,sanguinem*.
- Tight settings given their space: 1842 *etVchali*; 1888 *et ignota mihi* (tight); 1872 and others.
- 1873 ***supercilio.***: the point stands raised, at mid-height (6×); a full stop (capital *Sunt* and a wide space
  follow).
- 1878 *as·habet*: a stray mid-height dot between the words (not a stop; 2×), left out.
- 1787 *negat, is*: a stray dot at mid-height before *is* (not a stop), left out.
- 1804 *reprimit.* and 1827 *familias.*: small, tailed points; compared with *reddit,* (1810) at 6× they sit on the
  line without a comma's drop: read as full stops (capitals follow). **Please look** at 1827.
- ſ/f decided by the crossbar: 1959 ***sit*** and 1965 ***sit*** (ſi ligature, no bar right of the stem, 6×); 1961
  ***fusumque*** (f crossed both sides, then ſ); 1978 ***ferant*** (f, crossed both sides, 6×).
- Line-end hyphens printed as a raised dot or dash: written as hyphens.

## Paragraph indents and drop capitals

No indented text line on the three leaves (every column's left edge checked), except the hanging second line of
31:1 (+740/1/901 *eum sua mater erudiuit.*). Drop capitals (each over three lines): +739/0/900 ***PErtinax*** (29:1),
1842 ***AIt*** (30:2), 1920 ***QVid*** (31:2).

## Footnotes (calls taken out of the text rows)

**739** (across the foot, none in the vote; `+ 739 1 901–909`):

- *y) quo iure, qua iniuria.* — call before **ditescere** (1777, 28:20).
- *z) rem nihili.* — call before **frustum** (1779, 28:21).
- *a) qui rationem habet personarum.* — call before **homo** (1780, 28:21 *peccat homo*).
- *b) ho-mo est perditus.* — call before **hominis** (1787, 28:24); *ho-/mo* over the note's line end.
- *c) non respicit egentes.* — call before **oculos** (1793, 28:27).
- *d) rari sunt boni.* — call before **la-/tent** (1795, 28:28).
- *e) supplicium.* — call before **i-/ram** (+739/0/916, 29:8).
- *f) superbiet quasi sit liber.* — call before **erit** (1826, 29:21 *ad extremum erit filius familias*).
- *g) principibus placere student, sed Deo placere conuenit, a quo, non a principibus, iudicabimur.* — call before
  **Dominantis** (1836, 29:26).

**740** (five lines across the foot, none in the vote; `+ 740 1 902–911`):

- *h) scilicet Agur.* — call before **vir** (1842, 30:2 *AIt ʰ vir*).
- *i) similes sunt hirudini, quæ duo habet ora, quæ sanguine satiari nequeunt.* — call before **Sanguisuga** (1877,
  30:15).
- *k) in crucem tolletur.* — call before **effodient** (1885, 30:17).
- *l) si rem habuit cum puella.* — call before **viri** (1891, 30:18).
- *m) ne-gat se stupratam: vt si quis, postquam comedit, os sibi abstergeat, et se comedis-se neget.* — call before
  **comedit** (1892, 30:19); *ne-/gat* and *comedis-/se* over the note's line ends.
- *n) diuitem.* — call before **cibo** (1897, 30:21 *fatuum ⁿ cibo saturum*).
- *o) net.* — call before **carpit** (1908, 30:26 *manibus ᵒ carpit*).
- *p) Heb. Gallus lumborum, hoc est non castratus: nam capo non incedit magnifice.* — call before **non** (1913,
  30:29 *gallus ᵖ non elumbis*).
- *q) nemini dicito.* — call before **os** (1916, 30:30 *cisti, ᵠ os manu compesce*); *dicito* worn (looks
  *diciıo*).
- *r) mulieres quæ sunt regi-bus perniciosæ.* — call before **regum** (1924, 31:3); *regi-/bus* over the line end.

**741** (four lines; the vote's rows 1954–1957 = lines 1–4; `+ 741 1 900–903`):

- *s) inopum caussam age, qui pro se loqui nesciunt.* (1954) — call before **Aperi** (1935, 31:7 *tur. ˢ Aperi*).
- *t) iniuria adficiuntur.* (+900) — call before **pertunduntur** (1936, 31:7).
- *u) Hæc vsque ad finem scripta sunt Hebraice ordine litterarum.* (+901) — call before **Strenuam** (1939, 31:9 =
  KJV 10; the letter worn, like *n*, 6×).
- *x) abundat opibus domesticis.* (1955) — call before **nec** (1942, 31:10 *maritus, ˣ nec cibariorum*).
- *y) textis ab ea vestibus amatus.* (1956) — call before **Conspicuus** (1968, 31:22).
- *z) non metuit ne in posterum vesti-tu egeat.* (+902) — call before **futurum** (1972, 31:24); *vesti-/tu* over the
  line end.
- *a) impigra est.* (1957) — call before **nec** (1976, 31:26 *considerat, ᵃ nec pigritiæ*).
- *b) laudetur vt meretur.* (+903) — call before **Huic** (1983, 31:30).

## Castellio's marks; asterisks

No *G.*, *L.* or *H.* on these leaves, and no asterisk; every `*` in the vote (1793, 1877, 1885, 1972 …) is OCR noise
for a footnote call.

## Rows lost, added, removed

- **Removed**: none.
- **Added (47)**: `+ 739 0 900–918` (29:1–9's nineteen lines); `+ 739 1 900` (30:1 *Dicta Aguris*); `+ 739 1 901–909`
  (footnotes y–g); `+ 739 1 910` (catchword *Ait*); `+ 740 1 900–901` (31:1 *Dicta Lamuelis*); `+ 740 1 902–911`
  (footnotes h–r); `+ 741 1 900–903` (footnotes t, u, z, b); `+ 741 1 904` (catchword *ECCLE-*).
- **Changed into `%` rows**: 1925 (*perni-*, catchword, moved after 740's notes), 1954–1957 (741's notes).

## Wording doubts (1738 against 1750)

1738 and 1750 agree in wording (spelling and OCR noise aside); differences only in 1750's OCR or punctuation:
- 31:5 (1929): 1738 *ne potus obliuiscatur* (*potus* clear); 1750's OCR *ne potius*: probably the OCR (*potus* fits
  the sense, KJV *lest they drink*).
- 30:10 (1866–1867): 1738 *ne, illo te detestante, in crimen incurras*; 1750 *ne illo te deteftante incrimen*
  (no commas).
- 30:29 (1914): 1738 *rex* no stop, 1750 *rex.*.
- The vote's own wrong words, corrected from the page: 1776 *Fidelis homo est eftopulentise* → *multæ est
  opulentiæ* (the vote lost *multæ*); 1897 *cibo faturum* → *saturum*; 1862 *ingiatus* → *ingratus*; 1878 *tilias* →
  *filias*; 1900 *lapicn ia* → *sapientia*; 1908 *inanibusocarpit* → *manibus carpit*; 1942 *mar-/itus nee* →
  *mari-/tus, nec*; 1964 *a nine , qui ppe* → *a niue, quippe*; 1965 *fit omniscius* → *sit omnis eius*.

## Omission check (against BSB/KJV)

Each verse read against the KJV/BSB: 28:19–28; 29:1–27; 30:1–33; 31:1–31. Every clause is present on the page and in
my reading: 29:1–9 (all on the added rows), 30:1 and 31:1 (on the added rows), 30:15–16 (*Sanguisuga … cedo, cedo.
Tria quatuorue …*), 30:18–19 (both in 1738's 18), 30:22–23 (both in 1738's 21), 31:6–7 (both in 1738's 6). The page
lacks nothing the Hebrew has. 30:31's *rex* (KJV *a king, against whom there is no rising up*: *et inuictus rex*) and
30:33's three clauses (*Qui lac … butyrum: qui nasum, sanguinem: qui iras, litem.*) are whole.

## Uncertain readings for Claude to check on the page

1. Row 1914 *rex* with no stop before *Si quid* (740 col. 1, line 76).
2. Row 1827 *familias.* and 1804 *reprimit.*: tailed points read as full stops (739 col. 1).
3. 741 col. 0's numerals 5, 6, 15, 16 (the gutter cuts them; placed by sequence, sense and 1750): 31:5 at *ne* (the
   line's last word) rather than the line start.
4. 31:1's second line (+740/1/901): a hanging indent, as 25:1's.
5. Note *u)*'s call before *Strenuam* (a worn letter like *n*).

## Summary

259 rows written for rows 1774–1985 (all 212 of the vote's rows, 47 added); 175 of the vote's rows changed (text,
verse numbers, catchword and footnote rows); none removed; 47 added (19 lines of 29:1–9, 30:1's line, 31:1's two
lines, 23 footnotes, two catchwords *Ait* and *ECCLE-*). Chapters `\c 29`, `\c 30`, `\c 31` right as voted.

---

