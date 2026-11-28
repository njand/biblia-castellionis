# Esther 1–10, phase 1: the readers' notes

The four readers' notes as written (2026-11-27), three or four leaves each, for `esth1-10-transcription.md`. Row numbers
are those of `data/witnesses/read-1738/Esth1-10.voted.tsv`; verse numbers are 1738's. The readers' rows, the brief,
`STATUS.md` and `merge.py` are in `data/review/esth1-10-readers/`. No aligner yet: the versification waits for Nathan's
call on the Greek additions.

## Settled by Claude at the merge (2026-11-27)

- The readers' asks (stops, accents such as *Mamuchán*, *régi*, *soliî*, *fierî*, footnote letters, verse starts placed
  by sense) are left as they read them at 6–10×; none was looked at again before Nathan's call on the additions.
- `merge.py` has no `FIXES`. Signatures, catchwords and *ESTERAE FINIS.* are kept as `%` rows.

---

# Reader 01: rows 2–283 (Esther 1:1 *ASSVERVS* – 3:12/13 *mensis duodecimi, qui est Adar,*), leaves 606–608

Every row was read on the whole page images (`1738-page-0606/0607/0608.jpg`), each column cut into eight or nine bands
at 1.3–1.4× with ffmpeg, and at 3–7× for doubtful letters, stops, marks and margin numerals; the gutter margins (607
col. 0, 608 col. 1) were cut separately with raised contrast for the numeral fragments. The reading sheets were not
needed beyond the row labels: the vote's leaf/column/line labels match the pages line for line (no line lost or
joined). 1750 (`sources/archive/1750/text.txt` lines 76600–76990) was used only as a check on wording and on the
numerals the gutter cut; Wikisource (`data/witnesses/wikisource/Esth.tsv`) and the BSB for the omission check.

## Leaves and what is on them

- **606** (p. 534, verso, running head *Cap. 1.*, not in the vote): ornament rule, the book title ***ESTERA.*** across
  both columns (**row 44, `ESTERA.`, is the title: removed**), *CAPVT I.* and its italic summary (*Dierum septem
  Asfueri conuiuium. Loci adparatus. Reginæ conuiuium. Eiusdem reginæ pertinacia in regem. Consilium contra
  reginam.*; not in the vote, nothing removed). `\c 1` (row 2), col. 0 rows 3–42 (1:1 *ASSVERVS* – 1:11 *vt reginam
  Vastim,*), drop capital *A* (three lines deep). Footnote *c)* across the page foot under col. 0, its call in col. 0
  (row 3): row 43 kept as the footnote row. Col. 1 rows 45–89 (1:11 *(quæ et ipsa* – 1:19 *tradas.*). Foot: catchword
  *Hac* under col. 1 → added `+ 606 1 900 % Hac`. No signature (verso).
- **607** (p. 535, recto, *Cap. 1. 2. ESTERA.*): col. 0 rows 90–103 (1:20 *Hac tua* – 1:21 *vir imperaret.*), rule,
  *CAPVT II.* and summary (*Noua quæritur coniux Assuero. Mardochæus, et Estera. Istius forma, et fauor, et regium
  diadema. Nuptiarum celebratio. Coniuratio per Mardochæum detecta.*; not in the vote), `\c 2` (row 104), rows
  105–134 (2:1 *POstea* – 2:8 *Hæc Es-*), drop capital *P* (three lines deep). Col. 1 rows 135–185 (2:8 *tera* – 2:16
  *tantoque omnium*). Foot: signature and catchword, row 186 → `% Ll 4 vir-` (the vote's `L 1 4 vir-`).
- **608** (p. 536, verso, *ESTERA. Cap. 2. 3.*): col. 0 rows 187–215 (2:16 *virginum* – 2:22 *relata est.*), rule,
  *CAPVT III.* and summary (*Amanis fauor apud Assuerum. Mardochæus Amanem non venerans. Aman in Iudæos
  perdendos.*; not in the vote), `\c 3` (row 216), rows 217–232 (3:1 *POstea* – 3:4 *vt viderent*), drop capital *P*.
  Col. 1 rows 233–283 (3:4 *an Mardochæus* – 3:12 *qui est Adar,*). Foot: catchword *eo-* (*eorumque*, on 609) →
  added `+ 608 1 900 % eo-`. No signature (verso). No footnote on 607 or 608.

**Chapter rows.** `\c 1` (2), `\c 2` (104) and `\c 3` (216) stand where the page's *CAPVT I./II./III.* stand: kept.
`\c 4` is not in my range.

## Greek additions

**None in my range.** Chapters 1–3:12 here are the Hebrew text only: no addition precedes 1:1 (Mordecai's dream is not
at the head of the book; Wikisource's book summary lists *Mardochaei somnium* last, so it is presumably at the end of
ch. 10), and the eunuchs' plot is told only as the Hebrew 2:21–23 (1738's 2:20–22). No *G.*, *L.* or *H.* mark and no
asterisk stands on leaves 606–608. The first addition (the king's letter, Addition B) should begin on leaf 609 after
3:13: 1750 prints *eorumque bona diriperentur, G.* and then *Est autem hoc epistolæ exemplum: REX MAGNVS
ARTAXERXES*, and 608's catchword *eo-* leads into that line (reader 02's).

## Verse numbers

The vote's numbers were wrong from 1:2 on (it put `#2 in` / `#3 quo` on rows 10–11, `#7` at *mandauit*, numbered ch. 2
as if its 2 were *Qua*, and so on); every `#N` placed again from the margin.

Margins: 606 col. 0 on the left (outer), clear (1–11); 606 col. 1 on the right, clear (12–19; the right edge of 17, 18,
19 shaved but legible). 607 col. 0 on the left, **in the gutter**: 20, 21 of ch. 1 and 2–8 of ch. 2 are cut to
fragments: a curl beside *Hac tua* (20), a dot beside *sit, siue paruus.* (21; 1750 has *21* on this line), a comma-like
sliver beside *retur:* (2), a stroke beside *ministraret:* (4), a semicolon-like sliver beside *cutus est.* (5), the
tail of a 6 beside *miniensis,* (6), a clear *7* beside *Babyloniæ rex.*, the right edge of an *8* beside *sibi
adsciuerat*; **nothing visible for 3**. 607 col. 1 on the right, clear (9–16). 608 col. 0 on the left, clear (17–22; ch.
3's 1–4). 608 col. 1 on the right, **in the gutter**: 5–9 clear, then only the first stroke of 10 (*Tum rex*), 11
(*seque ei*) and 12 (*re. Itaque*); no 13 on this column. No numeral misprinted.

- **Ch. 1**: **1** *ASSVERVS* (3), **2** *postea-/quam* (6; the *2* beside *imperio tenuit, postea-*, after the comma and a
  wide space), **3** *in quo* (10; the *3* beside *et subditis conuiuium fecit, in*, after the comma and a wide space;
  KJV 3's *In the third year* is in 1738's 2, *anno regni sui tertio*), **4** *idque* (16; after *ostentaret:*), **5** *Eo
  exacto* (18), **6** *Ibi multitia* (23), **7** *Lecti erant* (27; after *pendebant.*: KJV 6b, the beds), **8**
  *Potabatur* (30; KJV 7), **9** *quod ita præscripserat* (34, line start; the *9* beside this line, whose only start is
  *quod*: KJV 8b *for so the king had appointed*), **10** *Die septimo* (36), **11** *vt reginam* (42; after
  *vtebatur,)*), **12** *Sed regina* (50), **13** *Quare* (52), **14** *et erant* (56; after *proponere,* and a wide
  space), **15** *hos inquam* (62; after *obtinentes,)*), **16** *Tum Mamuchan* (66), **17** *Omnes enim* (72), **18**
  *Atque hoc* (77), **19** *Quamobrem* (83), **20** *Hac tua* (90, line start; fragment), **21** *Placuit* (95; fragment).
- **Ch. 2**: **1** *POstea* (105), **2** *suaserunt* (108; after *retur:* and a wide space; fragment), **3** *et huic
  negotio* (111; **placed by sense**: no numeral or fragment is visible beside *quirendas, et huic negotio in*, but it is
  the only start between the fragments for 2 and 4, after the comma and a wide space; Wikisource and KJV 3 *And let
  the king appoint officers* agree), **4** *ac quæ puella* (119; after *ministraret:* and a wide space), **5** *Erat
  Susis* (122; after *cutus est.*), **6** *qui Hierosolymis* (125; after *miniensis,* and a wide space), **7** *Is erat*
  (129), **8** *Hæc Es-/tera* (134), **9** *Qua ille* (139), **10** *Vetuerat* (148), **11** *Solebant* (152), **12**
  *Nam ita* (157), **13** *Ita demum* (161), **14** *Veniebat* (166), **15** *Igi-/tur* (172), **16** *Atque vbi* (181),
  **17** *Deinde* (190; the *17* beside *Vasti reginam fecerit. Deinde*, whose start is after the stop), **18** *Ac
  quum* (195), **19** *Neque vero* (198), **20** *Per id tem-/pus* (203), **21** *Quam rem* (209, line start), **22**
  *Quæsita* (212; the *22* beside *enuntiauit. Quæsita*, after the stop).
- **Ch. 3**: **1** *POstea* (217), **2** *Amanemque* (222, line start), **3** *Sed Mardochæus* (225; after *rasset.*),
  **4** *Itaque id illi* (231), **5** *Aman videns* (235), **6** *conatus est* (239; after *adferre,* and a wide space),
  **7** *Igitur mense* (243, line start), **8** *Est quædam* (250), **9** *Si* (256), **10** *Tum rex* (261), **11**
  *seque ei* (264; after *tradit:* and a wide space), **12** *Itaque, conuocatis* (267; after *re.*).

**For `versify`**: 1738 numbers chapter 1 as 21 verses and chapter 2 as 22 (KJV 22, 23): 1738's 1:2–1:9 run half a
verse off the KJV (3 at *in quo*, 4 at *idque*, 7 at *Lecti*, 8 at *Potabatur*, 9 at *quod ita*), KJV 1:9 (Vashti's
feast) is a parenthesis inside 1738's 1:11, and 1738's 1:21 holds KJV 1:21–22. In ch. 2, 1738's 10 begins at
*Vetuerat enim* (KJV 10b), its 11–12 at *Solebant* / *Nam ita* (both inside KJV 12), and from 17 (*Deinde*, KJV 18) it
runs one behind the KJV to 22 = KJV 23. In ch. 3 1738's 3 begins at *Sed Mardochæus* (KJV 2b–3) and 6 at *conatus est*
(KJV 6b); 12 (*Itaque, conuocatis*) holds KJV 12 and KJV 13's first half (*qui missi sunt per cursores …*); its 13 is
on leaf 609.

## Letters lost in the gutter

None in the text: the gutters of 607 col. 0 and 608 col. 1 cut only the verse numerals (above).

## Misprints and odd forms kept as printed

- **Row 59 *Mamuchán*** (1:14): a slanted stroke stands over the *a* of the second syllable (4×), the shape of an acute;
  1738's other two *Mamuchan* (rows 66, and *Mamuchanisque* 97) have none. Written `Mamuchán` as printed (1750's OCR
  *Mamuchan*). **Please look** (leaf 606 col. 1, the line *na, et Mamuchán, septem Persarum*).
- **Row 158 *comendi*** (2:12, single *m*), **row 82 *contemtum***, **row 130 *Ha-/dasæ*** (one *s*; KJV Hadassah;
  1750 *Hadafae* the same), **row 173 *Abichailis***, **row 38 *Mau-/mani*** (KJV Mehuman; the *M* worn, but an *M*;
  1750 *Maumani*), **row 168 *Sasagazi***, **row 121 *adprobans*** (doubt: others *approbans*), **row 260 *adpendam***,
  **row 249 *adlocu-/tus***, **row 7 *Susis***, **row 114 *in Susa***.
- Names as printed: 1:10 *Maumani, Bezathæ, Harbonæ, Bagathæ, Abgathæ, Zethari, et Charchanti*; 1:14 *Charsena,
  Sethar, Admatha, Tharsis, Mares, Marsana, et Mamuchán*; 1:11ff. *Vastim / Vastis / Vasti* (all three cases); 2:3
  *Hegæi*; 2:5 *Mardochæus, Iairis filius, Semeis filii, Cis filii, Ieminiensis*; 2:6 *Iechonia*, *Nabuchodonosor*;
  2:14 *Sasagazi*; 2:16 *Tebeth*; 2:20 *Bagathan et Thares*; 3:1 *Amanem, Amadathæ filium, Agagæum*; 3:7 *Nisan*,
  *Adar*.
- Lower case kept: 86 *persica et medica lege*.
- **Wording that differs from the other witnesses, kept from the page**: row 19 (1:5) *spatio, rex idem omnes* (1750 and
  Wikisource *idem* without *rex*); row 8–9 (1:2) *anno regni sui tertio* (Wikisource lacks it; 1750 has it); row 25
  (1:6) *intenta* (the vote's *interna* was a misreading); row 204 (2:20) *Per id tempus,quo Mardochæus* (*quo*
  printed; the vote had dropped it; 1750 *quo* too); row 267 (3:12) *re. Itaque, conuocatis* (the vote had *p-/ermittere,
  conuocatis*; *Itaque* printed, 1750 too).
- Comma without a following space, kept: 39 *Bezathæ,Harbonæ*, 174 *filiæ,(qui*, 204 *pus,quo*; closing parenthesis
  followed by no space: 241 *intellexerat,)quotquot*.
- Tight settings given their space: 7 *Susis, quod*, 74 *regina fama*, 85 *regium a te*, 90 *Hac tua*, 93 *lier erit*,
  174 *qui Mardo-*, 234 *intellexerant enim* and *eum esse*, 241 *pulares intellexerat*, 249 *sic est adlocu-*.
- Spaces before stops dropped (e.g. 10 *fecit ,*, 16 *ostentaret :*, 46 *habebat, )*, 116 *mulierum ,*, 176 *rat, )*);
  opening parenthesis written close: 45 *(quæ*, 54 *(solebat*, 240 *(quos* (printed *( quæ* etc.).
- **Row 176 *spatio, quo*** (2:15): a faint comma-shaped mark after *spatio* (7×), much paler than the type around it but
  of a comma's shape and place; written as a comma (1750 *spatio, quo*; Wikisource *spatio quo*). **Please look** (leaf
  607 col. 1, the line *rat,) spatio, quo ad regem admitte-*).
- **Stray marks, not written**: 178 a short dark raised stroke before *regis* (*Hegæus ˋregis*; a spacing sort that
  took ink, no letter); 221 a dot after *proceres* (reddish brown, a stain, not ink; the vote's `proceres-`); 155 a
  speck after the hyphen of *intro-* (the vote's `intro--`); 219 the vote's `■*-` before *dignitatis* is the drop
  capital's edge.

## Paragraph indents

None. Every line of the six columns starts at the column's edge, apart from the three chapter openings with their drop
capitals (rows 3 *A*SSVERVS, 105 *P*Ostea, 217 *P*Ostea), written with their words (`ASSVERVS`, `POstea`).

## Footnotes

- **c)** (606, across the page foot under col. 0): `% c) Hic Græcis vocatur Artaxerxes, Xerxis filius, auctore Iosepho.`
  (row 43, the vote's garbled footnote row, read again). It hangs on **ASSVERVS** (row 3, the italic *c* after
  *ASSVERVS,* taken out of the text: the vote's `r`).
  (The letter is *c*, not *a*: presumably the letters run on from the book before; not checked.)

## G./L./H. marks and asterisks

None on leaves 606–608.

## Lost, added, removed rows

- Removed: **row 44** (`ESTERA.`, the book title).
- Added: `+ 606 1 900 % Hac` (catchword), `+ 608 1 900 % eo-` (catchword).
- Changed to `%` rows: 43 (footnote c), 186 (`% Ll 4 vir-`).
- No line lost by the OCR; no joined lines.

## Doubts (`Esth1-10.doubts.tsv`, all 19 in my range read on the page)

606 0 22 *prætores* (others' reading, the vote's *practores* wrong); 606 0 34 *intenta* (others); 606 1 61 *peritos,*
(others); 606 1 75 *hanc* (others; vote *bene*); 606 1 86 *primariæ* (others); 606 1 90 *si* (others); 606 1 94 *ne*
(others; the *e* heavy); 607 0 5 *per* (others); 607 0 6 *late* (others); 607 0 9 *siue* (others); 607 0 16 *suæ*
(others); 607 0 40 ***adprobans*** (the vote; others *approbans*); 607 0 53 *Hæc* (others); 608 0 3 *carissimam*
(others; vote *rarissimam*); 608 0 5 *fecerit* (others); 608 0 12 *regiæ* (others; vote *regis*); 608 0 29 *annales*
(others); 608 0 39 *sedem* (others; vote *sedere*); 608 1 70 *inter* (others; the *r* damaged).

## Other wording doubts

Besides those above (1:5 *rex idem*, 2:15 *spatio,*): none. 1738 and 1750 agree on every word of these leaves but
1:5 *rex* (1750 lacks it) and 1:2 *postea-quam* (1750 *& posteaquam*, the *&* probably the OCR's reading of a margin
mark or an ornament; not in 1738).

## Omission check (each verse against the BSB)

Nothing lost by the reading. The page has every clause of BSB 1:1–3:13a (Castellio's order differs in 1:9–11, where
Vashti's feast is a parenthesis, and 2:9–10). The page itself lacks nothing the Hebrew has; Wikisource's 1:2 lacks
*anno regni sui tertio*, which 1738 prints.

## Uncertain readings and how settled

- Row 59 *Mamuchán* (accent: zoomed 4×; printed, I believe; please look).
- Row 176 *spatio,* (faint comma; zoomed 7×; please look).
- 2:3 placed at *et huic* with no numeral visible (gutter; see above).
- Row 130 *dasæ* single *s* (2.2×; clear); row 130 *Esteræ* (the *st* ligature worn, looks like *Esieræ* at low zoom; at
  7× the ligature's arch is there).
- Row 129 *rex.* and row 157 *mensibus.* (5×: full stops, not commas).

## Summary

283 rows written: 281 of the range 2–283 (one removed: 44), plus 2 added (`+ 606 1 900`, `+ 608 1 900`); 196 rows
changed from the vote (most for the verse numbers, the OCR's spacing and *ſ*/*æ*). No `\c` row changed.

---

# Reader 02: rows 284–582 (Esther 3:12 *eorumque bona diriperentur* – 5:8 *Estera re-*), leaves 609–611

Every row was read on the whole page images (`1738-page-0609/0610/0611.jpg`), each column cut into seven bands at
1.45–1.5× with ffmpeg, and at 3–8× (raised contrast where faint) for doubtful letters, stops, footnote letters and
calls, marks and the gutter numerals (609 col. 0's gutter cut as a strip). The reading sheets were not needed: the
vote's leaf/column/line labels match the pages line for line (line counts checked per column: 609 col. 0 = 50, col. 1
= 10 + heading + 4 summary + 33 + foot; 610 col. 0 = 51, col. 1 = 51; 611 col. 0 = 47 + heading, col. 1 = 3 summary +
47). 1750 (`sources/archive/1750/text.txt` lines 76975–77350) used only as a check on wording and margin numbers.

## Leaves and what is on them

- **609** (p. 537, recto, running head *Cap. 3. 4. ESTERA*, not in the vote): col. 0 rows 284–333 (3:12 end *eorumque
  bona diriperentur.* – 3:18 *nobis in posterum quietas omnino*); footnote *b)* set across the page foot (its call in
  col. 0) → added `+ 609 0 900`. Col. 1 rows 334–343 (3:18 *tranquillasque præstent.* – 3:19 end), rule, *CAPVT IIII.*
  (row 344) and its italic summary (rows 345–348), rows 349–381 (4:1 *HAnc* – 4:7 *quam se Aman so-*). Foot: signature
  *Ll 5* and catchword *lutu-* = the vote's row 382 (`Li > iutu.`), written `% Ll 5 lutu-`.
- **610** (p. 538, verso, *ESTERA Cap. 4.*): col. 0 rows 383–433 (4:7 *luturum esse* – 4:20 *scis, Domine, non me
  contumelia,*); col. 1 rows 434–484 (4:20 *neque superbia* – 4:31 *simulacris suis, (manibus in manus*). Foot:
  catchword *infer-* (long s; 611 opens *insertis,)*), no
  signature (verso) → added `+ 610 1 900 % infer-`.
- **611** (p. 539, recto, *Cap. 4. 5. ESTERA*): col. 0 rows 485–531 (4:31 *insertis,)* – 4:38 *libera. H.*), rule,
  *CAPVT V.* (`\c 5`, row 532) and the first line of ch. 5's summary (*Esteræ ornatus, venustas, submissio ad re-*;
  not in the vote); footnote *e)* at col. 0's foot → added `+ 611 0 900`. Col. 1: rest of the summary (rows 533–535),
  rows 536–582 (5:1 *DEinde* – 5:8 *H. quid vis, rex inquit, Estera re-*). Foot: catchword *gina?* (612 opens *gina?
  aut quid petis?*), no signature seen → added `+ 611 1 900 % gina?`.

**Chapter rows.** **`\c 4` added at row 344** (609/1/64), the vote's `capvt T,`: the page's *CAPVT IIII.* stands
there, below the rule after 3:19 (*… et Susa vrbs esset in luctu.*), at the head of col. 1's lower part; the row's
text replaced by `\c 4`. `\c 5` (row 532) stands where *CAPVT V.* stands (611 col. 0, below *libera. H.*): kept.

## Verse numbers

Margins: 609 col. 0 in the gutter (left), partly cut; 609 col. 1 and 611 col. 1 on the right (outer), clear; 610 col.
0 on the left (outer), clear; 610 col. 1 on the right (gutter), clear; 611 col. 0 on the left (gutter), legible. The
vote's numbers were mostly wrong (it ran ch. 3's 11–14 into ch. 4 as 15–44); every `#N` placed again from 1738's
margin. 1750 numbers the same verses at the same places throughout.

- **Ch. 3** (1738 numbers 19 verses; mine 13–19; the king's letter, Greek Addition B, is 13–18): **13** at *G. Est
  autem* (row 284: the numeral, only its *3* visible in the gutter, stands beside *eorumque bona diriperentur. G.*; the
  verse begins at the mark after the stop: `#13 G.` at the line's end), **14** *Quum multarum* (291, line start; *4*
  visible), **15** *Quæ res* (300, after the wide space; *5* visible), **16** *Quum igitur* (314; only a fragment of the
  numeral beside *so statu manere.*, placed by sequence and the wide space), **17** *imperamus* (322, after the wide
  space; *7* visible), **18** *vt et veteres* (331, line start; *8* visible), **19** *H. Hac perscripta* (334; *19*
  clear at the right).
- **Ch. 4** (38 verses; 1–17a Hebrew, 17b–38 Greek Addition C): **1** *HAnc* (349), **2** *H. et vsque* (356, line
  start), **3** *Interea* (359), **4** *Quod postquam* (365, line start), **5** *Quem quum* (370), **6** *Athachus*
  (376), **7** *Cui Mardochæus* (379), **8** *tum ei* (385, line start), **9** *Athachus* (390), **10** *Tum Estera*
  (392), **11** *sciunt* (394, after *dat:*), **12** *His* (401), **13** *noli putare* (404), **14** *Nam si* (406),
  **15** *Tum* (411), **16** *quod idem* (417, line start), **17** *Hoc Esteræ* (421, line start), **18** *Do-/mine rex*
  (424: the *18* stands beside *precatus est in hæc verba: Do-*; placed after the colon and wide space, where the
  prayer begins; 1750 the same line), **19** *Nam tu* (428), **20** *Omnia* (432), **21** *Etenim* (436), **22** *Sed id*
  (439, line start), **23** *Quapropter* (443), **24** *Noli* (447), **25** *Omnes* (454), **26** *Et Estera* (457),
  **27** *et omnia* (464), **28** *Domine mi* (468, line start), **29** *E-/quidem* (471), **30** *Et nunc* (478), **31**
  *Sed illi* (482), **32** *Noli* (493), **33** *Memento* (498), **34** *Suggere* (502), **35** *Habes* (509), **36**
  *Tu scis* (513), **37** *neque ego* (520: the *37* stands beside *quibus diebus quiesco: neque*; the verse begins after
  the colon and wide space), **38** *exaudi* (528).
- **Ch. 5** (to v. 8; Hebrew 5:1–3 interleaved with Greek Addition D): **1** *DEinde* (536), **2** *Ipsa pul-/chritudinis*
  (545), **3** *H. Rex vt in solio* (551), **4** *Hic rex* (560), **5** *quid est Estera?* (565, after *placidis:* and a
  wide space), **6** *Tum* (568), **7** *Cui illa* (573), **8** *Tum rex turbari* (580, line start).

**Marks and verse starts.** Where a verse opens with Castellio's mark (3:13 *G. Est*, 3:19 *H. Hac*, 4:2 *H. et*,
5:3 *H. Rex*), I put the `#N` before the mark, since the mark opens what follows (the earlier books' readers did it
both ways, e.g. `#3 G. vt` and `H. #9 Postquam`); move it if the merge wants the other order.

## The Greek additions on these leaves, with their marks

- **Addition B, the king's first letter**: begins at row 284 *G.* (*G. Est autem hoc epistolæ exemplum. REX MAGNVS
  ARTAXERXES, …*; 3:13), ends row 334 *… tranquillasque præstent.* (3:18), closed by *H.* before *Hac perscripta* (3:19
  = Hebrew 3:14–15). *REX MAGNVS ARTAXERXES,* is set in roman capitals on its own line, flush (not a heading).
- **4:1 a Greek phrase**: row 354–355 *G. insontem nationem deleri vociferans,* then *H.* (row 356) before *et vsque*.
- **Addition C, the prayers of Mordecai and Esther**: begins row 422 *G. De-/umque tot eius opera recordans,
  precatus est* (4:17, after *Hoc Esteræ mandatum Mardochæus omnino exsecutum iuit.*); Mordecai's prayer 4:18–25,
  Esther's mourning 4:26–27 and prayer 4:28–38; ends row 531 *meque hoc metu libera. H.* (the *H.* the last thing in
  ch. 4).
- **Addition D, Esther before the king** (ch. 5, Greek and Hebrew interleaved, as printed): 5:1 *DEinde die tertio,
  G. peracta supplicatione L. seruilem habitum exuit, et H. se regie vestit, et G. splendorem suum induit: L. eoque
  illustrata, …* (536–540), 5:2 *… per omnes ingressa ianuas, H. constitit in interiore atrio regiæ, in fronte regiæ,
  G. ante regem.* (549–551), 5:3 *H. Rex vt in solio sedebat in regia, contra ingressum domus, G. magnifice ornatus,
  …* (551–553), the Greek running on through 5:4–5; 5:6 *Tum H. sublatam auream virgam, quam manu gerebat, porrigit
  Esteræ. G. Et eius ceruici admouet. H. Et illa virgæ caput osculata est. G. Tum rex, loquere mihi, inquit.* (568–573),
  5:7–8 Greek, then row 582 *H. quid vis, rex inquit, Estera re-/gina?* (Hebrew 5:3); it continues on 612 (reader 03).
  The *L.* marks in 5:1 (rows 537, 540) are set in roman, *G.* and *H.* in italic; written as printed.
- All marks kept in the rows as printed. No asterisks on these leaves.

## Letters lost in the gutter

No text letters lost. 609 col. 0's numerals stand in the gutter: *13* shows only *3*, *14* *4*, *15* *5*, *16* a
fragment, *17* *7*, *18* *8*; all placed by the fragments, the sequence (1750 the same) and the wide spaces. The ch.
4 *1* beside *HAnc* (609 col. 1) is half cut by the trimmed right edge but legible.

## Misprints and odd forms kept as printed

- Row 396 *vir feminaue* (*-ue* enclitic, "or woman"): printed so, not a misprint (zoomed; 1750 the same).
- Row 366 *per eius*: the *e* is worn, its bar barely there (looks *cius* at 1.5×; at 8× a trace of the bar at the
  top right); read *eius*. Please look (609 col. 1, line 86).
- Row 581 *adsectatores*: the third letter is faint; read as long s (the nub does not clearly cross the stem as in
  *defecta* above it); 1750's OCR *adfeGatores*. Please look (611 col. 1, line 102).
- Row 572 *G· Tum*: the stop after *G* stands high (a raised point); written *G.*
- Row 299 *optatam*: the second *t* damaged (looks *opta:am*).
- Row 431 *tibi Domino* (dative, as 1750); Wikisource has *Domine*.
- Row 577 *domine* lower case, as printed. Row 438, 466, 474 *Israelitarum/Israeli-/Israelitas* without diaeresis.
- Ends of lines: many hyphens print as a short raised dot (*domina.*, *interro.*, *constan.*, *omni.*, *permix.*,
  *popu.*, *contrari.*, *administrato.*, *o.*, *duodeci.*, *Mar.*, *disce.*, …): written as hyphens.
- Commas set without a following space, kept: 386 *propositi,exem-*, 419 *legem,con-*, 431 *es,nec*, 477
  *possessionem,eisque*, 487 *abolituros,tuorum*, 494 *tradere,qui*, 566 *frater,bono*, 570 *gerebat,porrigit*.
- Tight settings given their space: 325 *et alterius* (page *etalterius*), 403 *Mardochæus hæc*, 431 *tibi Domino*
  (*tibiDomino*), 570 *G. Et* (*G.Et*).
- Spaces before stops dropped (OCR and printed): 384 *Iudæi:*, 485 *insertis,)* (page *insertis, )*), 484 *(manibus*
  (page *( manibus*), 494 *sunt;*, 565 *Estera?*.
- Stray marks, not text: row 413 a pale inked spacing sort before *Iudæos*; row 582 a dark spacing sort before *Estera*
  and a smudged comma after *vis*; a dot under the text of 609 col. 0's foot. Row 510 *omnium cognitionem*: the speck
  under the *m* is not a comma (the vote had *omnium,*).

## Paragraph indents and drop capitals

No indented line on the three leaves (each column's left edge checked). Drop capitals: row 349 *HAnc* (H over three
lines, 4:1), row 536 *DEinde* (D over three lines, 5:1).

## Footnotes

- **b)** (609, across the page foot under both columns; call in col. 0): `% b) In Græco est decimo quarto, sed mendum
  esse ostendit tota historia.` It hangs on **decimo tertio** (row 329, 3:17, *stirpitus euertantur decimo tertio die
  mensis duodecimi*); the call, an italic letter set before *decimo*, is taken out of the row. **The call looks like an
  italic *a* (or *d*), the note's letter like *b*** (zoomed at 6×: the note's letter has a bowl and a faint ascender;
  the call a closed bowl with a stroke over it). Written *b)* as the note prints it; please look.
- **e)** (611 col. 0's foot, below ch. 5's summary line): `% e) domi maneo.` It hangs on **quiesco** (row 520, 4:36
  *neque id gesto, quibus diebus quiesco*); the call, a clear italic *e* before *quiesco*, is taken out. The note's own
  letter is faint (an *e* or *c*); written *e)* to match the call.

Leaf 606's note (reader 01) reads like *c)* or *a)*; 607–608 have none; so the letters do not run a, b, c across the
book as far as I can see.

## Rows lost, added, removed

- **Removed (7)**: rows 345–348 (609/1/65–68), ch. 4's italic summary (*Iudæorum planctus. Estera ad Mardochæum
  consolandum. Ad Iouam pro Iudæis Mardochæus. Regina Estera anxia ad Iouam pro suis popularibus.*); rows 533–535
  (611/1/54–56), the rest of ch. 5's summary (*… gem. Erga reginam regis clementia. Reginæ conuiuium. Pro Mardochæo
  crux parata.*).
- **Changed into a chapter row**: row 344 (`capvt T,`) → `\c 4`.
- **Changed into a `%` row**: row 382 (`Li > iutu.`) → `% Ll 5 lutu-` (signature and catchword).
- **Added (4)**: `+ 609 0 900 % b) …`, `+ 610 1 900 % infer-`, `+ 611 0 900 % e) domi maneo.`, `+ 611 1 900 % gina?`.
- No text line lost by the OCR. Lines whose words the vote garbled or lost, rebuilt from the page: 285–290 (the
  letter's address), 292–297 (the vote's line breaks were off by part of a line: *totius*, *con-/secutus*, *audacia*,
  *tranquil-/lam*), 336 (*regio-*, vote *om-*), 340–343 (*epulas accumbe-/rent*), 362, 366, 376–377, 397, 403, 413,
  434–435 (*cu-/piditate*: the vote lost *piditate*), 453–454 (*laudato-/rum*), 462–464 (*opple-/uit … ad-/flictauit*:
  vote *a-/fflixit*), 492–493 (*admira-/bilitatem*: vote *admir-/ationem*), 516–517 (*tum quum / prodeo in publicum,*),
  536–540, 569, 581 (*adsectatores*: vote *assectatores*).

## Doubts (`Esth1-10.doubts.tsv`, my 23 rows), each read on the page

609/0/14 *audacia* (the page; vote lost it), 609/0/15 the stray *I* is gutter noise (not *et*), 609/0/20 *Quæ*,
609/0/53 *omnino*, 609/1/58 *illum*, 609/1/62 *epulas accumbe-*, 609/1/63 *rent,*, 609/1/85 *Esteræ*, 610/0/27 *si*,
610/0/44 *eius*, 610/0/47 *nec*, 610/1/66 *tuam*, 610/1/72 *luctum*, 610/1/74 *laudato-*, 610/1/100 *offensus*,
610/1/101 *manus*, 611/0/9 *vanorum*, 611/0/21 *confirmes*, 611/0/46 *Deus*, 611/1/65 *altera*, 611/1/75 *nitens*,
611/1/85 and 92 *illa*, 611/1/99 *Hæc dum*: in each the page has the other witnesses' word.

## Wording doubts (1738 against 1750 and Wikisource)

1738 and 1750 agree in wording throughout my range (spelling and OCR noise aside). Wikisource differs from both in
places, the page confirming 1738: 4:1 *conspergi* (Ws *conspersi*), 4:4 *vestitum Mardochæo misit* (Ws adds
*mutandum*; 1738 and 1750 lack it), 4:14 *exsistet* (Ws *exstabit*), 4:20 *qui tibi Domino repugnet* (Ws *Domine*),
4:22 *neu quem* (Ws *neque quem*), 4:33 *innotescas* (Ws *innotes*), 4:36 *neque id gesto* (Ws *gero*). Nothing in
1738 looks misprinted against the sense; *Hac perscripta* (3:19, ablative with *sententia*) and *tuæ sorti* (4:24)
are as printed and right.

## Omission check (against BSB/KJV)

Each Hebrew verse read against the KJV/BSB: 3:14–15 (= 1738 3:19), 4:1–17, 5:1–3 (= 1738 5:1–3, 5:6, 5:8). Castellio
condenses a little (4:4 "to take away his sackcloth" is *quem, deposito centone, indueret*; 4:6 "the street of the
city" *quamdam vrbis aream*), his rendering, not a loss. The Greek additions (3:13–18, 4:17b–38, 5:1–2 and 4–7) have
no Hebrew; read clause by clause beside Wikisource's text of them and 1750: no clause missing. No clause the page
has is missing from my reading.

## Uncertain readings for Claude to check on the page

1. 609 col. 0 footnote: call before *decimo* (row 329) looks italic *a*/*d*, the note prints *b)*.
2. 611 col. 0 footnote: note's letter faint (*e)* or *c)*); the call is a clear *e*.
3. Row 366 *eius* (worn *e*, reads *cius* at low zoom).
4. Row 581 *adsectatores* vs *adfectatores* (third letter faint).
5. Mark-and-number order at 3:13, 3:19, 4:2, 5:3 (`#N G.` / `#N H.` as written here).

## Summary

296 rows written (292 of the vote's 299 in my range, 4 added); 231 rows changed from the vote (including row 344 →
`\c 4` and row 382 → `% Ll 5 lutu-`); 7 removed (summaries: 345–348, 533–535); 4 added (two footnotes, two
catchwords). Chapters: `\c 4` added at row 344; `\c 5` (row 532) kept.

---

# Reader 03: rows 583–876 (Esther 5:8 *gina? aut quid petis?* – 8:19 *et inculpatam regni soci-*), leaves 612–614

Every row was read on the whole page images (`1738-page-0612/0613/0614.jpg`), each column cut into nine bands at 1.4×
with ffmpeg, and at 2.5–8× for doubtful letters, stops, accents, the footnotes and the margin numerals; the gutter of
614 col. 1 was cut separately with raised contrast for the numeral fragments. The vote's leaf/column/line labels match
the pages line for line (no text line lost or joined; the reading sheets 041–063 were needed only for the row labels).
1750 (`sources/archive/1750/text.txt` lines 77380–77790, set line for line like 1738 on these pages) was used only as a
check on wording and on the numerals the gutter cut; Wikisource (`data/witnesses/wikisource/Esth.tsv`) and the BSB/KJV
for the omission check.

## Leaves and what is on them

- **612** (p. 540, verso, running head *ESTERA. Cap. 5. 6.*, not in the vote): col. 0 rows 583–632 (5:8 *gina?* –
  5:18 *et crucem fecit.*), the column ending short after *fecit.* (end of ch. 5). Col. 1: *CAPVT VI.* and its italic
  summary (*In commentariis Mardochæi studium, ac fides in regem. Ad Amanem Assuerus. Ornans Mardochæum Aman,
  mærens.*; not in the vote, nothing removed), `\c 6` (row 633), rows 634–680 (6:1 *EA nocte* – 6:11 *in vrbis foro
  in-*), drop capital *E* (three lines deep). Foot: catchword *tulit,* under col. 1 → added `+ 612 1 900 % tulit,`. No
  signature (verso), no footnote.
- **613** (p. 541, recto, *Cap. 6. 7. 8. ESTERA.*): col. 0 rows 681–697 (6:11 *tulit,* – 6:14 *quod Estera
  faciebat.*), rule, *CAPVT VII.* and summary (*Aman ab Estera accusatur apud regem. Aman crucifixus.*: the first line
  not in the vote, **the second line is row 699 (`#1 Avian crucifixut.`): removed**), `\c 7` (row 698), rows 700–728
  (7:1 *IGitur* – 7:8 *et Amanem ad le-*), drop capital *I*. Col. 1 rows 729–744 (7:8 *ctum* – 7:11 *regis ira sedata
  est.*), rule, *CAPVT VIII.* and summary (*Estera muneribus aucta a rege. Decretum Amanis abrogatum. Regius annulus.
  Exemplum epistolæ regiæ pro Iudæorum salute. Festus dies epistolæ salutaris. Mardochæi fauor apud regem. Iudæorum
  gaudium.*; not in the vote), `\c 8` (row 745), rows 746–772 (8:1 *EO die* – 8:6 *videre sustinebo? meæ ne*), drop
  capital *E*. Foot: catchword *stir-* under col. 1 → added `+ 613 1 900 % stir-`. No signature seen, no footnote.
- **614** (p. 542, verso, *ESTERA. Cap. 8.*): col. 0 rows 773–822 (8:6 *stirpis exitium* – 8:14 *sed etiam rerum
  abundanti-*); the foot under col. 0 holds footnote *f)* (row 823). Col. 1: **rows 824–825 (`t a l tRfl.`, `cap. 8.`)
  are the running head: removed**; rows 826–875 (8:14 *am ferre non valentes* – 8:19 *et inculpatam regni soci-*); foot:
  catchword *am* (row 876, the vote's text row `am` → `% am`; 615 opens *am Esteram*) and footnote *g)* under col. 1
  (added `+ 614 1 900`). No signature (verso).

**Chapter rows.** `\c 6` (633), `\c 7` (698) and `\c 8` (745) stand where the page's *CAPVT VI./VII./VIII.* stand:
kept unchanged.

## Greek additions on these leaves, with their marks

- **End of Addition D (ch. 5)**: reader 02's interleaving runs on into 612: 5:8 *H. quid vis, rex inquit, Estera
  re-/gina? aut quid petis? Id enim vel vsque ad regni dimidium impetrabis.* (Hebrew 5:3), then **5:9 *Cui Estera:
  G. hodiernus mihi dies, inquit, insignis est, quod, H. si tibi rex ita placet, venies tu vna cum Amane …*** (rows
  585–587: a Greek phrase *G. … quod,* inside Hebrew 5:4, closed by *H.* before *si tibi*). From *H. si tibi* (587)
  the rest of ch. 5 and all of chs. 6–7 and 8:1–12 are the Hebrew text, with no mark.
- **Addition E, the king's second letter**: begins **8:13 row 811 *G. Est autem eius epistolæ exemplum infra
  scriptum: REX MAGNVS AR-/TAXERXES centum viginti septem satrapis, …*** (*G.Est* set tight; *REX MAGNVS ARTAXERXES*
  in roman capitals within the running line, broken *AR-/TAXERXES*, not on a line of its own as at 3:13). Inside it:
  **8:17 *L.*** at the end of row 853 (*… cum æquiore diiudicantes remedio. L.* / *Neque vero existimare debetis, …*),
  and **8:18 *G.*** at the start of row 861 (*Atque vt manifestius, quod dicimus, intelligatis, / G. quum Aman
  Amadathæ filius, vere Macedo …*). The letter runs on past 614 (8:19 *dum conseruatorem …* continues on 615:
  reader 04); its end and closing *H.* are not on my leaves (1750 has *H. Igitur veredarii* at 8:28).
- *G.*, *L.*, *H.* all italic capitals; kept in the rows as printed. No asterisk on these leaves.
- Mark and number order: where the verse opens with a mark (8:13 *G. Est*, 8:17 *L.* at the line's end) I wrote `#N`
  before the mark, as reader 02 did (`#13 G. Est`, `#17 L.`).

## Verse numbers

The vote's numbers were wrong throughout (it numbered ch. 5 from 5, ch. 6 from *17 A*, ch. 7 from the summary line,
8:6 on as *1*, *8*, *9*, *o* …, and 8:13 on as 6–10); every `#N` placed again from the margin.

Margins: 612 col. 0 on the left (outer), clear (5:9–18); 612 col. 1 on the right (gutter), clear but the right edge of
*10* and *11* shaved; 613 col. 0 on the left (gutter), clear (6:12–14, 7:1–8); 613 col. 1 on the right (outer),
clear (7:9–11; 8:1–6); 614 col. 0 on the left (outer), clear (8:7–14); **614 col. 1 on the right, in the gutter,
trimmed**: **15** (*Sæpe autem*) and **16** (*Hoc adeo*) not visible at all; **17**, **18**, **19** only as the first
stroke of a *1* beside *remedio. L.*, *Atque vt mani-* and *dum con-*. No numeral misprinted.

- **Ch. 5** (from v. 9): **9** *Cui Estera* (585; after *bis.* and a wide space), **10** *Tum rex* (589, line end), **11**
  *Atque ibi* (593), **12** *Cui Estera, peto* (598), **13** *Igitur Aman* (604), **14** *et domum* (610; after
  *lauit:* and a wide space), **15** *Quinetiam* (616), **16** *Et tamen* (621), **17** *Tum Zaresa* (624), **18** *Hoc
  consilium* (630). 1738's ch. 5 thus has 18 verses (Addition D's 1–8 + Hebrew 5:4–14 as 9–18).
- **Ch. 6**: **1** *EA nocte* (634), **2** *repertum* (637; the *2* beside *apud regem legendis, repertum*, after the
  comma and a wide space), **3** *Tum rex* (643), **4** *Quumque* (645), **5** *Venerat* (649), **6** *Itaque* (652),
  **7** *Tum rex eum* (654), **8** *Hic Aman* (658), **9** *tum ille* (668; after *bus:* and a wide space), **10** *Et
  rex* (672, line end), **11** *Tum Aman* (678), **12** *Deinde* (683), **13** *Cui eius* (688), **14** *Adhuc* (694).
  14 verses, as the KJV, but cut differently: 1738's 2 = KJV 2 (*repertum*), its 4 *Quumque … negassent …, quæsiuit
  rex, ecquis esset in atrio* = KJV 3b–4a, 5 *Venerat* = KJV 4b, 6 *Itaque responderunt* = KJV 5a, 7 *Tum rex eum
  iussit* = KJV 5b–6a, 8 *Hic Aman cogitans* = KJV 6b–8; from 9 it agrees.
- **Ch. 7**: **1** *IGitur* (700), **2** *quod rogabis* (704; the *2* beside *adlocutus: quod rogabis*, after the colon
  and a wide space), **3** *Cui illa* (707), **4** *Quod si* (712), **5** *Tum rex* (716), **6** *Hic, Amane* (720),
  **7** *At Aman* (723, line end), **8** *Interea* (727), **9** *Tum Harbona* (733), **10** *Tum rex iussit* (740),
  **11** *Ita sublatus* (742). 11 verses against the KJV's 10: 1738's 1–2 = KJV 1–2 split at the speech, 5 = KJV 5–6a
  (*… hostis Aman.*), 6 *Hic, Amane … perturbato* = KJV 6b–7a, 7 *At Aman* = KJV 7b, 9 = KJV 9a, 10 *Tum rex iussit*
  = KJV 9b, 11 = KJV 10.
- **Ch. 8** (to v. 19): **1** *EO die* (746), **2** *de-/tractum* (751; the *2* beside *necessitudo,) de-*), **3**
  *Præterea* (755), **4** *Et rex* (759), **5** *si tibi* (762, line end), **6** *Nam quomodo* (770), **7** *Tum rex*
  (774), **8** *Vos scribite* (779), **9** *Quod enim* (782), **10** *Itaque vocatis* (784; the *10* beside *id erat
  irreuocabile. Itaque vo-*, the start after the stop and a wide space: KJV 9), **11** *et scriptum est suis* (792;
  after *tinentur,* and a wide space), **12** *quibus in litteris* (800; after *dimissæ,* and a wide space: KJV 11),
  **13** *G. Est autem* (811; KJV 12 ends with *Adar*), **14** *Multi* (818), **15** *Sæpe autem* (833; **placed by
  sense**: nothing visible in the trimmed gutter; the only start after *euasuros.* and a wide space; 1750 has *15* on
  this line), **16** *Hoc adeo* (841; **placed by sense**, the same; 1750 *16* on this line), **17** *L. Neque* (853,
  the mark at the line's end; fragment), **18** *Atque vt* (859; fragment), **19** *dum con-/seruatorem* (872;
  fragment). From 8:7 1738's numbers run one ahead of the KJV's (its 7–9 = KJV 7–8, the *8* at *Vos scribite* inside
  KJV 8), its 10–12 = KJV 9–11 (+ 12 *eodem die … Adar*); 8:13–19 here are the Greek letter.

## Letters lost in the gutter

None in the text. 614 col. 1's gutter cuts only the numerals (above). The catchword *tulit,* and *am* are whole.

## Misprints and odd forms kept as printed

- **Row 715 *régi*** (7:4 *ab aduersario régi detrimentum*): a clear acute over the *e* (4×); written `régi` as
  printed (1750's OCR *rcgi*; Wikisource *regi*).
- **Row 869 *soliî*** (8:18 *secundam regalis soliî personam*): a circumflex over the final *i* (5×); written `soliî`.
  **Please look** (614 col. 1, line *colendus secundam regalis solii*).
- **Row 772 *meæ ne*** (8:6 *videre sustinebo? meæ ne / stirpis exitium adspicere potero?*): the enclitic set apart
  with a full space (3×; the line is justified wide); kept as printed (1750 *meae ne* the same).
- **Row 686 *vxorique suæ*** (6:12; the vote's *uxori fuse*, Wikisource *uxori suae*): *-que* printed (2.5×; 1750
  *vxorique* too).
- **Row 616 *adseclas*** (5:11; vote and Wikisource *asseclas*): *ad-* printed (3×; 1750 *adfeclas*).
- Lower case kept: 595 *quod est*, 596 *nam*, 656 *quid homini*, 661 *cui rex*, 671 *sic fit*, 673 *cape*, 730
  *etiamne*, 735 *quin hoc*, 762 *si*, 772 *meæ*, 776 *en ego* (speech opening without a capital, as everywhere).
- Ligatures *œ* written: 692 *cœpisset*, 727 *cœnatio-*, 832 *pœ-/nas*. *Aethiopiam* (791, 816) with *Ae*, not *Æ*.
- Names as printed: *Zaresa/Zaresam/Zaresæ*, *Bagathæ et Tharis*, *Harbona*, *Siuan*, *Agagæi*, *Amadathæ*,
  *Assuerus/Assueri*, *ARTAXERXES*.
- Tight settings given their space: 587 *H. si* (*H.ſi*), 592 *rex et Aman*, 600 *et si*, 639 *Bagathæ et Tha-*
  (*hæ etTha-*; the *t* of *Bagathæ* faint), 811 *G. Est* (*G.Est*), 862 *a Persarum* (*aPersarum*), 845 *quæ ante* (the
  call between).
- Parentheses written close (printed *( inquit*, *Amani, )* etc.): 673 *(inquit Amani,)*, 719 *(inquit Estera,)*,
  749/751 *(nam … necessitudo,)*, 834/836 *(quibus … commissæ,)*. Spaces before stops dropped throughout (the vote's
  *Estera :*, *parauerat .*, *gaudens ,* …).
- Ends of lines: several hyphens print as a raised dot (*omni·* 725, *Harbo·* 733, *ad·* 734, *Mardo·* 736, *æ·* 738,
  *quin·* 739, *re·* 743, *Este·* 746, *Ama·* 766, *calami·* 770, *AR·* 813, *dignita·* 834, …): written as hyphens.
- **Stray marks, not written**: 583 a dot before *vel*; 624 an apostrophe-like mark before *Tum Zare-* (a spacing
  sort; 1750's OCR shows it too, `"Tum`); 776 a pale speck over the second *a* of *Amanis* (not ink-dark, 8×); **783 a
  short slanted stroke at the top left of the *a* of *annulo*** (8×: like a grave, but pale and short; read as a
  stray spacing sort, written `annulo`; **please look**, 614 col. 0, line *batur, et regis annulo signabatur,*).
- **Row 592 *conuiuium***: the first *i* after *conuiu* almost gone, leaving a gap (*conuiu ium*); 9 letters, read
  *conuiuium* (4×). Row 602 *conuiuium* worn the same way.

## Paragraph indents

None. Every line of the six columns starts at the column's edge, apart from the three chapter openings with their drop
capitals (rows 634 *E*A nocte, 700 *I*Gitur, 746 *E*O die), written with their words (`EA`, `IGitur`, `EO`).

## Footnotes

- **f)** (614, at the foot under col. 0; its call in **col. 1**, row 845): `% f) aperta, et præsentia.` (row 823, the
  vote's `ere .` read again). It hangs on **ante pedes posita** (8:16 *quæ f ante pedes posita*); the italic *f* set
  between *quæ* and *ante* is taken out of row 845.
- **g)** (614, at the foot under col. 1): `% g) apud Iosephum est Amalechita,` (added `+ 614 1 900`, placed after the
  last text row 875 and before the catchword row 876, as the brief asks; on the page the catchword *am* stands above
  the footnote line). It hangs on **Macedo** (8:18 *vere g Macedo*; the italic *g* after *vere* taken out of row 862;
  the vote's `vere^`). **The note ends in a comma-like stop** (5×: a dot with a short tail down-left, unlike the round
  stop after *præsentia.*); written `,` as I read it; **please look** (614 foot, right half).
- Each note sits under the column in page order (f) under col. 0 though its call is in col. 1), as reader 01 and the
  2 Kings readers did. The letters run *f*, *g* here after reader 02's *b* (609) and *e* (611).

## G./L./H. marks and asterisks

*G.* rows 585, 811, 861; *H.* row 587; *L.* row 853. No asterisk.

## Lost, added, removed rows

- Removed (3): **699** (`#1 Avian crucifixut.`, the second line of ch. 7's summary *Aman crucifixus.*); **824–825**
  (`t a l tRfl.`, `cap. 8.`, 614's running head *ESTERA. Cap. 8.*, read under col. 1).
- Added (3): `+ 612 1 900 % tulit,` (catchword), `+ 613 1 900 % stir-` (catchword), `+ 614 1 900 % g) apud Iosephum
  est Amalechita,` (footnote).
- Changed to `%` rows: 823 (footnote f), 876 (`% am`, catchword).
- No text line lost; the vote's lines each hold what the page's line holds (words the OCR dropped restored in place:
  650 *ageret*, 710 *concedatur*, 715 *adferri*, 822 *cere,*, 813–814 *AR-/TAXERXES*).

## Doubts (`Esth1-10.doubts.tsv`, all 24 in my range read on the page)

612 0 12 *Esteræ* (others; vote *Estera*); 612 0 18 *petieris* and *fiet* (others); 612 0 20 *grata* (others); 612 0
35 *tum* and *esset* (others); 612 0 41 *etiam* (others); 612 0 44 *regiæ* (others); 612 0 47 *curet* (others); 612 1
80, 612 1 95, 613 0 5, 613 0 27, 614 0 6 *sic* (others; vote *sie*); 613 0 9 *suæ* (others); 613 0 31 *illa*
(others); 613 0 32 *si* and *tibi* (others; *et si tibi placet*); 613 1 92 *hanc* (others; vote *bene*); 614 0 17
*mensis* (others); 614 0 37 *interficere* (others); 614 0 51 *nec* (others); 614 1 73 *quæ* (others; vote *quas*); 614 1
98 ***adpellaretur*** (the vote; others *appellaretur*: *ad-* printed).

## Wording doubts (1738 against 1750 and Wikisource)

- **8:10 *decimo tertio die mensis tertii, qui est Siuan*** (rows 785–787): 1738 (and 1750, Wikisource) read the
  **13th** of Sivan; the Hebrew (KJV/BSB) and the Vulgate (*vigesima et tertia die*) have the **23rd**. The page is
  clear; kept. A question for the edition (a note?), not for the reading.
- 7:4 *equidem tacita ferrem* (713): 1750's OCR *tacito*; 1738 clearly *tacita* (Esther speaking). Probably 1750's OCR.
- 1750's OCR otherwise agrees word for word (its *curauit* 8:7, *Et tomen* 5:16, *poteras* 8:6, *benificos* 8:14 are
  OCR noise; not checked on 1750's page). Punctuation differs slightly (1750 *ac etiamsi*, *cape (inquit Amani )*,
  *eousque vt*); 1738 as read.
- Wikisource against 1738: 6:4 *Quumue* (1738 *Quumque*), 6:8 *His Aman* (1738 *Hic*), 6:8 *equus in quo* (1738 *et
  equus, in quo*), 6:12 *uxori suae* (1738 *vxorique suæ*), 8:6 *Stirpis exitium* (1738 *meæ ne stirpis*), 5:11
  *asseclas* (1738 *adseclas*). 1738 as printed in each.

## Omission check (each verse against the BSB)

Nothing lost by the reading. The page has every clause of BSB 5:3b–5:14, 6:1–14, 7:1–10 and 8:1–12 (the order inside
7:5–7 and 8:9 is Castellio's). The page itself lacks nothing the Hebrew has; it differs only in the day of 8:9 (above).
The Greek of 5:9 (*hodiernus mihi dies … insignis est*) and 8:13–19 (Addition E) has no Hebrew counterpart.

## Uncertain readings for Claude to check on the page

1. Row 869 *soliî* (circumflex; 614 col. 1).
2. Row 783 *annulo*: the pale stroke over the *a* read as a stray mark, not an accent (614 col. 0).
3. Footnote g) ends *Amalechita,* (comma, not full stop?) (614 foot).
4. 8:15 and 8:16 placed by sense (the gutter shows nothing); 8:17–19 by a stroke each.
5. Mark-and-number order `#13 G. Est`, `#17 L.` (the *L.* at the end of row 853).

## Summary

294 rows written: 291 of the range 583–876 (three removed: 699, 824, 825) plus 3 added (`+ 612 1 900`, `+ 613 1 900`,
`+ 614 1 900`); 219 rows changed from the vote (most for the verse numbers, the OCR's *ſ*/*æ* and spacing, and the
words it lost). No `\c` row changed.

---

# Reader 04: rows 877–1195 (Esther 8:19 *am Esteram* – 10 end, the colophon *… hierosolymitanum.*), leaves 615–618

Every row was read on the whole page images (`1738-page-0615/0616/0617/0618.jpg`), each column cut into seven bands
at 1.5–1.6× with ffmpeg, and at 3–10× (raised contrast where worn) for doubtful letters, stops, marks, the gutter
numerals, the signatures and the footnote. The vote's leaf/column/line labels match the pages line for line (615 col.
0 = lines 4–54, col. 1 = 55–67 + rule, heading, 4-line summary + 73–103; 616 col. 0 = 2–53, col. 1 = (head) 55–105;
617 col. 0 = heading, 6-line summary, 13–54 + the footnote, col. 1 = 55–103 + foot; 618 col. 0 = 3–13, col. 1 =
15–25). 1750 (`sources/archive/1750/text.txt` lines 77860–78205) and Wikisource used only as checks on wording and
margin numbers.

## Leaves and what is on them

- **615** (p. 543, recto, running head *Cap. 8. 9. ESTERA*, not in the vote): col. 0 rows 877–927 (8:19 end *am
  Esteram, cum vniuersa eorum* – 8:29 *Tum Mardochæus a rege digres-*); col. 1 rows 928–940 (8:29 *sus est* – 8:30
  *iudaizabant.*), rule, *CAPVT IX.* (`\c 9`, row 941) and its italic summary (*Iudæi generis dignitas, et auctoritas in
  hostes. …*; not in the vote), rows 942–972 (9:1 *IGitur* – 9:9 *de-*). Foot: catchword *cem* (616 opens *cem Amanis*),
  no signature seen → added `+ 615 1 900 % cem`. No footnote.
- **616** (p. 544, verso, *ESTERA. Cap. 9.*): col. 0 rows 973–1024 (9:9 *cem Amanis* – 9:20 *Iudæi essent ab hostibus
  quietem*); col. 1 rows 1026–1076 (9:20 *consecuti* – 9:29 *idque litteris mandatum est.*). Row 1025 (616/1/54, `t d i
  t-t\ t\. cap. 9.`) is the running head: removed. Foot: catchword *CA-* (617 opens *CAPVT X.*), no signature (verso)
  → added `+ 616 1 900 % CA-`.
- **617** (p. 545, recto, *Cap. 10. ESTERA.*): col. 0: *CAPVT X.* (`\c 10`, row 1077) and its italic summary (six lines,
  *Loca Assuero tributaria. … Dracones duo.*; rows 1078 `#1 /^Ere` and 1080 `I eri` are OCR noise from the summary and
  the drop capital: removed), rows 1079–1121 (10:1 *CEterum* – 10:8 *aqua ab-*); footnote ***** set across the page
  foot (its call in col. 0) = rows 1122–1123, made one row 1122 (1123 removed). Col. 1 rows 1124–1172 (10:8 *undans* –
  10:17 *ceteris gentibus, quibus duabus*). Foot: signature *M m* and catchword *sor-* = the vote's row 1173 (`M in
  for`), written `% Mm sor-`.
- **618** (p. 546, verso, *ESTERA. IOBVS. Cap. 10. 1.*): col. 0 rows 1174–1182 (10:17 *sortibus* – 10:18 *populo
  agentur in perpetuum.*), row 1183 *ESTERAE FINIS.* (centred roman capitals, *AE* as two letters), row 1184 (*Quod
  sequitur, ab auctore scriptum non*, small type); col. 1 rows 1185–1195 (*est, sed ab his … constaret.* small type;
  then *Anno quarto regni Ptolemæi … hierosolymitanum.*). Below: ornament, *IOBVS*, Job's ch. 1 (not mine; the footnote
  *a) in ea est Idumæa …* at the foot is Job's).

**Chapter rows.** `\c 9` (row 941, 615/1/68) stands where *CAPVT IX.* stands (below the rule after 8:30
*iudaizabant.*): kept. `\c 10` (row 1077, 617/0/6) stands where *CAPVT X.* stands (head of 617 col. 0): kept.

## Verse numbers

Margins: 615 col. 0 on the left (gutter), legible; 615 col. 1 on the right (outer), clear; 616 col. 0 on the left
(outer), clear; **616 col. 1 on the right (gutter), cut off by the scan: only the top of a *2* shows beside rows 1060,
1063, 1071, 1073**; 617 col. 0 on the left (outer), the page edge trimmed: *1–5* clear, *6* and *7* fragments, *8*
lost; 617 col. 1 on the right, clear; 618 col. 0 on the left, *18* clear. The vote's numbers were wrong almost
throughout (ch. 8 numbered 11–19 for 1738's 20–28; ch. 9 off after v. 4; ch. 10 off by one or two); every `#N` placed
again from the margin. 1750 numbers the same verses at the same places wherever its OCR shows a numeral.

- **Ch. 8** (1738 numbers 30 verses; Addition E is 8:13–27, reader 03's start): **20** *Hoc e-/nim* (879, after the
  stop and wide space), **21** *Nos vero* (883), **22** *Itaque* (890), **23** *Sed, huius* (897), **24** *Hunc enim*
  (904), **25** *Et vos* (907), **26** *Ac quæcumque* (913), **27** *Atque horum* (920), **28** *H. Igitur* (924, line
  start), **29** *Tum Mardochæus* (927, line start), **30** *Ac per omnes* (933, after *honore.*; the *30* clear at the
  right). The vote's `#17` on row 919 (*ucribus*) removed.
- **Ch. 9** (1738 numbers 29 verses; KJV 32: Castellio's 1 runs into KJV 9:2a, his 2 = KJV 9:2b–3, so from v. 3 he is
  one behind the KJV to v. 22, then merges further): **1** *IGitur* (942), **2** *Neque solum* (952), **3** *Nam
  præpotens* (959), **4** *Itaque Iudæi* (963), **5** *Oc-/ciderunt* (966, the *5* beside *… arbitrium. Oc-*), **6**
  *præ-/terea Pharsandatham* (968), **7** *Phoratam* (970: the *7* beside *Asphatam, Phoratam, Adaliam,*; placed after
  *Asphatam,* where a wide space stands, = KJV 9:8 *Poratha*), **8** *Pharmastam* (971: the *8* beside *Aridatham,
  Pharmastam, Ari-*; after the wide space, = KJV 9:9 *Parmashta*), **9** *de-/cem Amanis* (972: the *9* stands on 616
  beside *cem Amanis Amadathæ filii, Iu-*, a line opening mid-word, so the verse begins on the line above at *de-*, the
  last word of 615; Wikisource puts its 9:9 at *Iudæorum aduersarii*), **10** *Eo die* (976), **11** *Susis* (979,
  after *adlocutus:*), **12** *Cui Estera* (985), **13** *Tum rex* (989), **14** *congregatique* (992, after *filii,*
  and a wide space), **15** *Reliqui* (996), **16** *Id quum* (1002), **17** *At susenses* (1007), **18** *Propterea*
  (1012), **19** *Scripsit autem has res* (1016), **20** *quibus eis sanciebat* (1020, after *remo-/tos,* and a wide
  space), then the gutter numbers, cut: **21** *vt eos dies* (1028), **22** *Itaque confirmauere* (1031), **23** *tum vt
  rex* (1040), **24** *His, inquam* (1046), **25** *Itaque dies illi* (1054) placed by the sense, the wide spaces and
  1750 (which prints *21* at *vt eos*, *22* at *Itaque*, *23* at *tum vt rex*, *24* at *His, inquam*; Wikisource the
  same, and its 9:25 at *Itaque dies illi*); **26** *Scripsit autem Estera* (1060), **27** *misitque* (1063), **28** *et
  quemadmodum ipsi* (1071), **29** *Atque horum* (1073): each beside the visible top of a *2*, placed by sequence (and
  Wikisource's 9:26–29 at the same words).
- **Ch. 10** (18 verses; Hebrew 10:1–3 then the Greek): **1** *CEterum* (1079), **2** *Ac de eius* (1082), **3** *vbi
  exponitur* (1087: the *3* beside *et Persidis,*; after the wide space), **4** *Anno secundo* (1093, after *consulens.*
  and the asterisk), **5** *Erat autem* (1100), **6** *exstitit tumultuosus* (1105: the numeral cut to a fragment
  beside *lius somnium:*; placed after the colon and wide space, as 1750), **7** *Tum exstitit* (1113, fragment), **8**
  *Sed quum* (1118: numeral lost at the trimmed edge; placed by sequence, the wide space and 1750's *8* there), **9**
  *Tum experrectus* (1126), **10** *Quum autem* (1131), **11** *Rex habita* (1138), **12** *Aman autem* (1145), **13**
  *Dixit autem* (1150), **14** *Fons ille* (1154), **15** *Duo dracones* (1159), **16** *Gentes sunt* (1160), **17**
  *Fecit enim* (1169, line start; the vote had `#14` mid-line), **18** *Itaque dies hi* (1178). The colophon (*Anno
  quarto regni Ptolemæi …*) has **no number**: a stray slanted tick stands between the columns before *Anno* (618 col.
  1's margin is on the right, where nothing stands); left unnumbered.

**Mark and number order** as readers 02 and 03: `#28 H. Igitur`.

## The Greek additions on these leaves, with their marks

- **Addition E (the king's second letter)**, begun by reader 03 at 8:13 *G. Est autem eius epistolæ exemplum*, runs on
  through 8:20–27 on 615 col. 0 and **ends at row 923 *parati, suos vlcisci aduersarios.*** (8:27), closed by ***H.***
  at the start of row 924 (*H. Igitur veredarii*, 8:28 = Hebrew 8:14). 8:29–30 (Hebrew 8:15–17) and all of ch. 9
  (Hebrew 9:1–32) carry no mark.
- **Ch. 10: Additions A and F, with no G./H. marks at all.** Hebrew 10:1–3 = 1738 10:1–3 (*CEterum … totius stirpis
  suæ saluti consulens.*). Then an **asterisk** after *consulens.* (row 1093), whose footnote (617 foot) says what
  follows is partly the beginning, partly the end of the book in Greek, lacking in Hebrew, and added here because it
  hardly fitted the beginning. From *Anno secundo* (10:4, row 1093) the Greek runs to the end: **Mordecai's dream**
  10:4–9 (Addition A 11:2–12, *Anno secundo regni Artaxerxis magni … conatus est vsque ad noctem.*), **the eunuchs'
  plot** 10:10–12 (A 12:1–6, *Quum autem in aula … vlcisci conatus est.*), **the interpretation** 10:13–18 (Addition F
  10:4–13, *Dixit autem Mardochæus: diuinitus facta sunt hæc. … agentur in perpetuum.*), row 1182.
- Then ***ESTERAE FINIS.*** (row 1183), Castellio's note in small type ***Quod sequitur, ab auctore scriptum non est,
  sed ab his, qui libros in Ptolomæi Bibliothecam inferebant, vt quando, et a quibus illati essent, constaret.***
  (rows 1184–1187, 618 col. 0 last line and col. 1 lines 15–17), and **the colophon** (F 11:1) ***Anno quarto regni
  Ptolemæi et Cleopatræ, intulit Dositheus … Lysimachum Ptolemæi filium, hierosolymitanum.*** (rows 1188–1195, roman
  type, first line indented). Neither has a verse number or a mark.
- *H.* (row 924) italic; no *G.*, *L.* on these leaves; kept as printed.

## Footnote and asterisk

- **\*** (617, across the page foot under both columns; call in col. 0): `% * Quod sequitur, id in Græca lingua partim
  principium est totius libri, partim finis. In Hebræa non exstat, quod quia parum principio quadrare videbatur, huc
  adiecimus.` (three printed lines; the vote had the first two as rows 1122–1123 and lost *huc adiecimus.*; written as
  the one row 1122, row 1123 removed). It hangs on the start of **Anno secundo** (row 1093, 10:4): the asterisk stands
  after *consulens.* (10:3 end) and before *Anno*; taken out of the row. It is the only note sign on these leaves (no
  lettered footnotes).

## Letters lost in the gutter

No text letters lost. Numerals lost or cut: 616 col. 1 (9:21–29: only the tops of the *2*s of 26–29 show), 617 col.
0 (*6*, *7* fragments, *8* lost). All placed as above.

## Misprints and odd forms kept as printed

- Row 962 ***fierî*** with a circumflex on the final *i* (zoomed at 5×: a clear circumflex, not the dot). Kept.
- Row 1045 ***a sortis nomine*** (long s, no bar: *sortis*, "from the name of the lot", right for Pur); Wikisource and
  1750's OCR read *fortis*.
- Row 1005 *requietem* (1750 the same; Wikisource *requiem*). Row 1055 *sollemnes* (double *l*; Ws *solemnes*). Row
  1140 *sumsit*. Row 1095 *Nisanis* (1750 the same; Ws *Nisan*). Rows 1100, 1144 *adsectator* (long s, no bar, as
  reader 02's *adsectatores*; Ws *assectator*). Row 1114 *adfli-/ctatio*. Row 1051 *ad-/gregati*. Row 1068 *phuræos*
  lower case. Rows 931, 986, 993, 1007 *susensi*, *susensibus*, *susenses* lower case (long s). Row 970 *Phoratam*
  (zoomed; 1750's OCR and Ws *Phoratim*), 971 *Pharmastam*, 972 *Aridaim*. Row 1185 *Ptolomæi* (with *o*), 1188, 1194
  *Ptolemæi*, 1191 *Ptolemæus*: as printed. Row 1186 *Bibliothecam* (capital B; the *c* heavily inked, looked *ee* at
  3×; at 10× with raised contrast an open *c*). Row 1183 *ESTERAE* with *AE* as two letters.
- Ends of lines: hyphens printed as raised dots (*man·*, *duo·*, *vo·*, *ciuita·*, *Iu·*, *age·*, *edi·*, *opprimen·*,
  *vr·*, *pro·*, *per·*, *remo·*, *As·*, *At·*, *Mar·*, *ho·*, *Oc·*, *præ·*, *di·*, …): written as hyphens.
- Commas set without a following space, kept: 932 *te,orta* and *luce,et*, 1043 *conuerti,eumque*, 1061
  *filia,et*, 1070 *Iudæo,et* and *regina,san-*, 1083 *potentia,ac*, 1100 *regia,adsectator*, 1146 *Bugæus,qui*.
- Tight settings given their space: 881 *tos nos*, 896 *potenti Deo* (*potentiDeo*), 903 *decimo tertio*, 919 *omne
  tempus*, 932 *orta Iudæis*, 966 *ad suum*, 1027 *set eis*, 1064 *omnes Iudæos*, 1070 *Estera regina*, 1075 *ratio
  Esteræ*, 1086 *tum est*, 1175 *coram Deo* (*coramDeo*), 1174 *ad tempus*.
- Spaces before stops dropped (OCR and printed): 881 *oppressisset,*, 900 *(a qui-* (page *( a qui-*), 1190
  *ferebat)* (page *ferebat )*), 1189 *(qui* (page *( qui*), and the many *word ,* of the OCR.
- Stray marks, not text: row 881 a thin comma-like sort after *tos* and a dash-like sort after *nos* (much fainter
  than the comma after *oppressisset*; read as spacing sorts; please look, 615 col. 0 line 8); 883 a mark between *Nos*
  and *vero*; 1039 a mark before *excidium*; 1095 a raised point and tick after *Nisanis,*; 1107 a smudge after
  *terris*; 1152 a rule under *E* of *Etenim*; 1168 a mark before *acciderunt*; 1188 a slanted tick before *Anno*
  (between the columns); 1188 *Ptolemæi* a second dot above the *i* (stray, not an accent as far as 8× shows).

## Paragraph indents and drop capitals

Indented: **row 1188** *Anno quarto regni Ptolemæi et* (the colophon). Rows 1185–1187 (the small-type note's col. 1
lines) are set a little in from col. 1's left edge (about 45 px at full size, the same as *Anno*), row 1184 (its first
line, col. 0) flush; row 1183 *ESTERAE FINIS.* centred. No other indented line on the four leaves (each column's left
edge checked). Drop capitals: row 942 *IGitur* (I over three lines, 9:1), row 1079 *CEterum* (C over three lines,
10:1).

## Rows lost, added, removed

- **Removed (5)**: 1025 (616's running head), 1078 and 1080 (OCR noise of ch. 10's summary and drop capital), 1123
  (the footnote's second line, joined into row 1122), 1171 (`duabu`, a fragment of 617/1/103's end, which row 1172
  now holds whole: *ceteris gentibus, quibus duabus*).
- **Changed into `%` rows**: 1122 (footnote, whole), 1173 (`% Mm sor-`), **1183 (`% ESTERAE FINIS.`: kept as a `%`
  row rather than removed, so the line is on record but not text; drop it if the book's end-title is treated like its
  title, which reader 01 removed)**.
- **Added (2)**: `+ 615 1 900 % cem`, `+ 616 1 900 % CA-`.
- No text line lost by the OCR, but many rebuilt: 881, 885, 890, 896, 899, 902–903, 912, 918–924, 927–933, 936
  (*at-/que decretum*: the vote lost *decretum*), 942, 948–949, 962, 966, 968–972, 978–979, 985, 992–994, 997,
  999–1000, 1007, 1013, 1026, 1032, 1038, 1043, 1045–1051, 1055, 1060–1061, 1064, 1066–1067, 1070, 1075, 1079,
  1081–1083 (*potentia,ac*: the vote lost *ac*), 1085–1087, 1093, 1095, 1100 (*aula regia,adsectator*: the vote lost
  *regia*), 1101, 1103, 1105, 1107, 1109–1110 (*ma-/gnumque*: the vote lost *gnumque*), 1114, 1119–1120, 1126
  (*experrectus Mar-*: lost by the vote), 1130–1131, 1133, 1146, 1151, 1154–1155, 1157–1158, 1162–1163, 1168–1169,
  1172, 1174–1177, 1184–1195.

## Doubts (`Esth1-10.doubts.tsv`, my 15 rows), each read on the page

615/0/29 *eodem* (vote *codeta*), 615/0/39 *sit*, 615/0/48 *palam*, 615/0/50 *parati*, 615/1/73 *mensis*, 616/0/26
*suæ*, 616/0/32 and 616/0/50 *mensis*, 616/1/74 *illi*, 617/0/26 *suæ*, 617/0/28 *somnium*, 617/0/42 *ma-* (*ma-/
gnumque*), 617/1/64 *aulæ* (*spadonibus aulæ custodibus*), 617/1/82 *facta*, 617/1/86 *factus*: in each the page has
the other witnesses' word.

## Wording doubts (1738 against 1750 and Wikisource)

1738 and 1750 agree in wording through my range (spelling and OCR noise aside), with two exceptions:
- **10:10** 1738 *idque regi indicauit* (row 1137–1138, clear); 1750 *regi idque indicauit*; Wikisource *regi idque
  indicavit* (follows 1750 here).
- **9:7** 1738 *Phoratam* (zoomed, clear *-tam*); 1750's OCR *Phoratim*, Wikisource *Phoratim*.
- (1750 also has *hisce de re rebus* at 10:11, its own dittography; 1738 *hisce de rebus*.)

Wikisource differs from both 1738 and 1750 (the page confirming 1738): 9:14 and 9:17 *susenses* (Ws *Susae*), 9:16
*requietem* (Ws *requiem*), 9:22 *confirmauere* (Ws *confirmaverunt*), 9:23 *sortis* (Ws *fortis*), 9:24 *adgregati*,
10:4 *Nisanis* (Ws *Nisan*), 10:7 *sua mala metuens, ad pereundum* (Ws *… metuens et ad pereundum*; 1738 and 1750 lack
*et*), 9:7–8 names (*Phoratam, Adaliam, Aridatham, Pharmastam, Arisaim, Aridaim*; Ws *Phoratim … Parmastam … Aridain*).
**1750 lacks *ESTERAE FINIS.*, the note *Quod sequitur …* and the colophon**: it goes from *agentur in perpetuum.*
straight to Job; Wikisource lacks them too (its 10:18 ends at *in perpetuum*). Nothing in 1738 looks misprinted against
the sense.

## Omission check (against BSB/KJV)

Hebrew 8:14–17 (= 1738 8:28–30), 9:1–32 (= 9:1–29), 10:1–3 (= 10:1–3) read clause by clause against the KJV/BSB:
nothing the Hebrew has is missing from the page; Castellio condenses (9:2–3 into his 2; 9:20–22, 9:24–26, 9:29–32
recast, his rendering). 8:16 *light and gladness, joy and honour* = *orta Iudæis luce, et lætitia gestiente, et
honore*. The ten sons (9:7–10) all named. The Greek of 8:20–27 and 10:4–18 and the colophon read beside 1750 and
Wikisource: no clause missing. No clause the page has is missing from my reading.

## Uncertain readings for Claude to check on the page

1. Row 881 (615 col. 0, line 8) *tos nos*: a thin comma-like mark after *tos*; read as a spacing sort.
2. Row 962 *fierî*: the circumflex (615 col. 1, line 93) is clear; kept as an accent.
3. 616 col. 1 gutter numerals 21–25 wholly cut, 26–29 only fragments: placed by sense, 1750 and Wikisource.
4. Row 972 `#9` before *de-* (the *9* stands on 616 beside *cem Amanis*): placed by the brief's rule; Wikisource's
   9:9 begins at *Iudæorum*.
5. Row 1183 *ESTERAE FINIS.* kept as a `%` row; rows 1184–1187 (Castellio's small-type note *Quod sequitur …*) kept as
   text and the colophon (1188–1195) unnumbered: where they go is Nathan's question.
6. Signature on 617: *M m* only, no numeral seen (609 has *Ll 5*, so *Mm 5* would be expected); written `% Mm sor-`.

## Summary

316 rows written (314 of the vote's 319 in my range, 2 added); 231 rows changed from the vote (including the `%`
rows 1122, 1173, 1183); 5 removed (1025, 1078, 1080, 1123, 1171); 2 added (catchwords *cem*, *CA-*). Chapters: `\c 9`
(941) and `\c 10` (1077) kept where the page's *CAPVT* stands. Ch. 8 to v. 30, ch. 9 29 verses, ch. 10 18 verses
plus the unnumbered colophon. `merge.py` (check only) reports no problems.
