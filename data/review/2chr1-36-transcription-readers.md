# 2 Chronicles 1–36, phase 1: the readers' notes

The thirteen readers' notes as written (2026-11-25), three leaves each (four for reader 01, two for reader 13), for
`2chr1-36-transcription.md`. Row numbers are those of `data/witnesses/read-1738/2Chr1-36.voted.tsv` (and of the `row`
column of `2Chr1-36.corrections.tsv`); verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and
`merge.py` are in `data/review/2chr1-36-readers/`; the aligners' reports are `align-1.md` … `align-4.md` there.

## Settled by Claude at the merge (2026-11-25/26)

Each looked at on the page image (the line, or the line with one either side, cut from
`sources/archive/crops/1738-page-0LLL.jpg` and enlarged 2.5–6×).

- **Row 258 *superincũmbebat*** (4:4, leaf 493 col. 0): a tilde stands over the *u*, clear at 2.5×, the *m* printed
  after it as well; reader 01 had left it out as a stray mark. Written as printed (the only tilde in the read books
  so far). The one correction, in `merge.py` (`FIXES`); the readers' files stay as they read.
- **Readers' other asks, looked at and kept**: row 485 *fuis* (6:23; the crossbar of an *f*, a misprint for *suis*),
  666 *cis* (7:20, a *c*: misprint for *eis*), 1200 *Ieroboamumque* (the second *m* weakly inked), 1995 *in cubi-*
  (a narrow space is printed), 2493 *adoleuit* (a worn *e*, its eye visible at 3×), 3221 *quî*, 3222 *mihî* (circumflexes
  printed), 3528 *et noctem vsque* (printed so), 261 *orientem.* and 620 *conuenerant.* (the readers' stops kept).
- **Read as no accent**: row 2761 *que* (*etiam-/que*, 30:1): a dark upright blot over the *e*, not an accent's
  shape at 6×; row 3282 *Israelitarum*: a cap-shaped speck over the capital *I*, not a letter or an accent.
- **Paragraphs**: six differences between the hOCR's indents and the readers', each seen on the page; the calls are in
  `data/decisions/2Chr.orig.tsv` (6:12, 16:11, 23:12 added; 22:9, 22:12, 24:1 removed).
- **Verse starts** placed by the readers a line from the margin numeral, or by sense where the gutter took the
  numeral, were left as they placed them: the aligners moved every verse to the KJV's starts in any case.
- **Signatures and catchwords** are kept as `%` rows, as every reader wrote them.

---

# Reader 01: rows 2–310 (2 Chr 1:1 *ITA* – 4:18 *atque ea tot vasa ita fecit*), leaves 490–493

Every row was read on the whole page images (`1738-page-0490/0491/0492/0493.jpg`), each column cut into six bands at
1.6–1.75× with ffmpeg, and at 3–5× for doubtful letters, stops and the gutter edges. The vote's leaf/column/line labels
match the pages line for line (the vote lost no text line and joined none). 1750 (`sources/archive/1750/text.txt`
lines 59749–60140) used only as a check on wording, on gutter-hidden punctuation and on margin numbers.

## Leaves and what is on them

- **490** (p. 418, verso, *Cap. 1.* of 1 Chronicles): the end of 1 Chronicles (not mine), rule, title *PARALIPOMENON
  LIBER SECVNDVS.*, *CAPVT I.* and its italic summary (*Solomo ad tabernaculum Dei. … Solomonis opes.*; not in the vote,
  nothing removed). 2 Chr rows: col. 0 rows 3–5 (1:1 *ITA* – *propitium*), col. 1 rows 6–13 (*habens* – 1:3 *pro-*).
  Foot: catchword *fectus* alone (right-aligned under col. 1; no signature, verso) → added `+ 490 1 900 % fectus`.
- **491** (p. 419, recto, *Cap. 1. 2.*): col. 0 rows 14–64 (1:3 *fectus est* – 1:14 *equitum au-*); col. 1 rows 65–84
  (1:14 *tem duodecim* – 1:17), rule, *CAPVT II.* and summary (not in the vote), rows 86–110 (2:1 – 2:5 *quippe*). Foot:
  signature *Dd 2* and catchword *quum*: row 111, kept as `% Dd 2 quum`.
- **492** (p. 420, verso, *Cap. 2. 3.*): col. 0 rows 112–162 (2:5 *quum deorum* – 2:15 *hordeum,*); row 163
  (`492 1 33 Cap. #9 1.`) is the running head *Cap. 2. 3.*: **removed**. Col. 1 rows 164–180 (2:15 *oleum* – 2:18),
  rule, *CAPVT III.* and summary (not in the vote), rows 182–210 (3:1 – 3:8 *erat viginti*). Foot: catchword *cubi-*
  (hyphen printed as a low dot, as at several line ends here) under col. 1, no signature → added `+ 492 1 900 % cubi-`.
- **493** (p. 421, recto, *Cap. 3. 4.*): col. 0 rows 211–242 (3:8 *cubitorum* – 3:17), rule, ***CAPVT IIII.*** and summary
  (*Ara, lacus, lauacra et candelabra, mensæ, vtensilia, columnæ.*), rows 245–258 (4:1 – 4:4 *ita subiectis,*); col. 1
  rows 259–309 (4:4 *vt eorum* – 4:18 *ita fecit*). Foot: signature *Dd 3*, catchword *Solo-*: row 310, kept as
  `% Dd 3 Solo-`.

**Chapter rows.** `\c 1` (row 2), `\c 2` (85) and `\c 3` (181) stand where the page's *CAPVT I./II./III.* stand: kept.
**Row 243 `\c 2` corrected to `\c 4`**: the page prints *CAPVT IIII.* there (493 col. 0, after *Boas nominata.*). Row 244
(`493 0 35 #1 I xtenjilia , column*,`) is the last line of ch. 4's summary (*vtensilia, columnæ.*): **removed**.

## Verse numbers

Margins: 490 col. 0 and 492 col. 0 on the left, clear; 491 col. 1 and 493 col. 1 on the right, clear. The other four
columns have their numerals in the gutter: 491 col. 0 (left edge) shows fragments of 4–14; 490 col. 1 shows fragments of
2 and 3; **492 col. 1 and 493 col. 0 show none at all** (the text itself curves into the fold there). The vote's numbers
were wrong throughout (it numbered ch. 1 only from *vt Dauidi* as 2 and then by its own count; ch. 4 from 1 again at
*quorum*); every `#N` placed again.

- **Ch. 1** (17, as KJV): **1** *ITA* (3, margin *1*), **2** *iussit* (7; wide space after *auctus,*; a fragment of the
  numeral at the gutter beside the line), **3** *cumque* (12; wide space; fragment *3* beside the line), **4** *Nam
  diuinam* (17, fragment), **5** *sed quum* (21; fragment *5* beside *Hierosolymis tetenderat: sed*; wide space before
  *sed*), **6** *Quumque* (26; the fragment beside *oraculum.* looks like a *5*: the right half of a *6* cut by the
  gutter; placed 6 by sequence and sense), **7** *adparuit* (30), **8** *Et Solomo* (32), **9** *peto a te* (36),
  **10** *tantam sapientiam* (40), **11** *Et Deus* (44, the fragment faint), **12** *non solum* (52), **13** *Igitur*
  (58, indented), **14** *auctoque* (61, *au-*), all 4–14 from gutter fragments beside the line, the wide spaces and the
  sense; **15** *Iam vero* (68), **16** *Equorum* (72), **17** *Addicebatur* (77), clear.
- **Ch. 2** (18, as KJV): **1** *QVum* (86, margin *1*), **2** *destinauit* (89), **3** *Præterea* (93), **4** *scito*
  (99), **5** *Est autem* (109; the *5* stands between rows 109 and 110, nearer 109; line start), clear on 491 col. 1;
  **6** *Etenim* (115), **7** *Quamobrem* (119), **8** *Mitte mihi præterea* (126), **9** *Quod enim* (132), **10** *Ego
  tuis* (134), **11** *Ad hæc* (139, indented), **12** *Gratias* (144), **13** *Itaque tibi* (150), **14** *hominem
  elaborandi* (153), **15** *Quamobrem* (161), clear on 492 col. 0. **16–18 hidden in the gutter** (492 col. 1), placed
  by sense and the wide spaces: **16** *nos cæsam* (165; wide space after *domine:*; a curved fragment at the fold beside
  the line), **17** *Numerauit* (169; wide space; KJV 17 "And Solomon numbered all the strangers"), **18** *fecit ex
  eorum* (176, line start; KJV 18 "And he set threescore and ten thousand of them to be bearers"; Vulgate 18 *Fecitque
  ex eis*). Please check 18 (it could stand at *Quumque*, row 174, also a line start).
- **Ch. 3** (17, as KJV): **all numerals hidden** (492 col. 1 in the fold, 493 col. 0 in the fold). Placed by the
  sense against the KJV and Vulgate, the wide spaces, and 1750 where its OCR kept margin numbers (1750 is another
  setting, but its *2* stands on the line *in area Ornanis Iebusæi. Coepit*, its *3* on *regni: cuius diuini templi*, an
  *8* (OCR *1*) at *Faciebat idem*, and *^* marks before *clauis*): **1** *COepit* (182), **2** *Cœpit, inquam* (187,
  wide space), **3** *cuius diuini templi* (190, wide space), **4** *Vestibuli* (195, line start), **5** *Maius* (199,
  wide space), **6** *templumque pretioso lapide* (203; by sense, KJV 6 "he garnished the house with precious stones";
  no wide space), **7** *quo templum* (205; wide space after *paruaicum,*; Vulgate 7 *De quo operuit domum*), **8**
  *Faciebat idem* (208, line start), **9** *clauis* (213, wide space; 1750 marks it), **10** *Faciebat et in æde* (216,
  line start), **11** *Alarum* (219, wide space), **12** *alteræ inter se* (224; 1750 has a numeral on the same line
  *tem attingebat: alteræ inter se*, and none on the *quarum alarum* line; KJV 12 begins "And one wing of the other
  cherub", which Castellio folds into *quarum alarum vtriusque cherubi*, row 222, a line start: **please check**),
  **13** *His* (226, indented), **14** *Siparium* (229, line start), **15** *item ante templum* (231, wide space), **16**
  *item catenas* (235, wide space), **17** *Has columnas* (239, line start). 6, 7 and 12 are the least sure.
- **Ch. 4** (to v. 18): **1** *FAciebat* (245), **2** *Item lacum* (248, line start), **3** *Hunc lacum* (253, line
  start), **4** *Lacus duodecim* (257, wide space): 1–4 hidden in 493 col. 0's gutter, placed by sense (KJV 2 the sea, 3
  the oxen under it, 4 "It stood upon twelve oxen"). Clear in col. 1's margin: **5** *Lacus erat* (263), **6**
  *Faciebat et lauacra* (268, indented), **7** *Faciebat item aurea* (274, indented), **8** *Item mensas* (278,
  indented), **9** *Faciebat et sacerdotum* (281), **10** *Lacum autem* (284), **11** *Faciebat item Hiramus* (286),
  **12** *videlicet* (289, *vi-*), **13** *et mala* (293), **14** *Fecit et bases* (298), **15** *et lacum vnum* (300,
  line start), **16** *et cacabos* (301, wide space after *duodecim,*), **17** *Atque hæc* (306), **18** *atque ea tot
  vasa* (309). All agree with the KJV's divisions.

## Letters lost in the gutter

- **492 col. 1** (right edge in the fold): letters restored by the word: 166 *opu[s]*, 176 *millibu[s]*, 177 *lapi[-]*,
  178 *millibu[s]*, 179 *ceteroru[m]*, 182 *templu[m]*, 183 *Hierosolymi[s]*, 188 *men[-]*, 189 *su[i]*, 190 *[a]*
  (half), 191 *eiusmod[i]*, 192 *di[-]*, 193 *sexagint[a]*, 195 *templ[i]*, 197 *altitud[o]*, 198 *intrinsecu[s]*, 199
  *Maiu[s]*, 200 *intectu[m]*, 202 *indu[-]*, 203 *lapid[e]*, 204 *par[-]*, 208 *san[-]*, 209 *templ[i]*, 210
  *vigint[i]*. **Punctuation at these line ends is not visible**; written from 1750 (another setting, so unverified):
  173 *Dauid.*, 175 *sexcenti:* (half visible), 184 *loco,*, 185 *monstratus,*, 186 *fuerat,*, 187 *Cœpit,*, 194
  *viginti,* (1750 comma, though *Vestibuli* follows with a capital: could be a full stop), 196 *respondens,*, 201
  *incrustabat,*, 205 *trabes,*, 206 *integebat,*, 207 *insculpens.*; 200 *intectum* and the others without a stop as
  1750. **Please check these against another 1738 copy if one is ever at hand.**
- **493 col. 0** (left edge in the fold): the first letter of most lines (rows 211–258) partly or wholly lost, restored
  by the word (*cubitorum, auro, ad, aureis, tibus, Faciebat, ctuarii, puberum, crustabat, erat, singularum, quarum,
  vna, etem, cohærebant, cubitos, pedes, Siparium, cintho, cherubis, templum, quinque, quarum, num, penetrale, bus,
  punicis, Has, erigebat, ram, nistra, Item, tundum, ab, quinque, ta, Hunc, bant, rum, plici, conflaturæ, bus*).
- 490 col. 1 and 491 col. 0: no text letters lost, only the margin numerals.

## Misprints and odd forms kept as printed

- Row 120 *eloborandi* (2:7; 1750 *elaborandi*; 2:14 has *elaboran-/di*): misprint kept.
- Row 288 *Solomni* (4:11, for *Solomoni*; 1750 *Solomoni*): misprint kept.
- Row 86 *Solo* / 87 *mo*: no hyphen printed (looked at 4×; nothing at the line end). Row 170 *homi* / 171 *nes*: no
  hyphen printed (the hyphens of *Numera-* and *Israe-* on the lines either side are visible at the same place; 1750
  *homi-*). Both written without hyphen.
- Row 72 *Equo-*, 165 *ma-*, 168 *Hiero-*, 169 *Numera-*, 171 *Israe-*, 177 *lapi-*, 204 *par-*: line-end hyphens printed as a low dot (worn); written
  as hyphens.
- Lower-case proper adjectives as printed: 152 *dania matre*, 153 *patre tyrio* (1750 *Dania*, *Tyrio*), 168 *mare
  ioppicum* (1750 *Ioppicum*).
- Row 22 *Beselele*; 122 *hyacinthi* but 155–156 *hy-/acynthi*, 229–230 *hya-/cintho*: as printed. 242 *Boas* (1750
  *Boaz*). 205 *paruaicum* lower case. 308 *Sareda-/tham* (the vote's *Saieda-*). 136 *cororum*.
- *æ*/*œ* as printed: 25 *cœtu*, 187 *Cœpit* (ligature) but 182 drop capital *COepit*; 73 *Ae-/gypto*, 78 *Aegypto*
  with *A* and *e* separate.
- Commas set without a following space, kept: 280 *ponebat,et*, 287 *cacabos,fuscinas*, 290 *globos,ca-*.
- Tight settings given their space: 32 *vellet ab* (page *velletab*), 54 *rum etiam*, 97 *tre meo*, 242 *Boas
  nominata*, 267 *tria millia*, 272 *uanda forent*.
- Row 258 *superincumbebat*: a thin curved stroke stands over the *u* of *-cum-* (like a tilde; looked at 4×); it is
  not a printed accent of the usual kind and may be a stray mark or a fibre; written without it. **Please look.**
- Row 241 *sinistra*: the *ſi* and *n* are blotted (looks *ſmiſtra*); read *sinistra*.
- Row 308: a stray mid-height dot between *Sochotha* and *et*, not written.
- Stops checked at 3–5×: 261 *orientem.* (a small low dot, smaller and flatter than the full stop of *spectantibus.* two
  lines below; the sense, with lower-case *posterioribus* following, and 1750 want a comma: written as printed, a
  full stop; **please look**); 225 *cohærebant.* and 242 *nominata.* (full stops with a slight tail); 272 *forent;*
  (semicolon; 1750 colon); 12 *adessent;* (semicolon); 118 *facio* (the *f* blotted, not *ſ*).

## Paragraph indents and drop capitals

Indented lines: rows **58** (*Igitur*, 1:13), **139** (*Ad hæc Hiramus*, 2:11), **226** (*His cheruborum*, 3:13),
**268** (*Faciebat et lauacra*, 4:6), **274** (*Faciebat item aurea*, 4:7), **278** (*Item mensas*, 4:8). Drop
capitals: row 3 *ITA* (I over three lines, *TA* in capitals), 86 *QVum*, 182 *COepit*, 245 *FAciebat* (each over three
lines).

## Footnotes

None on these leaves.

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* marks. One asterisk with no footnote, taken out: row 286 *meridiem. \* Faciebat item Hiramus*
(4:11; it stands before *Faciebat*). The vote's asterisks at rows 139 and 283 are OCR noise (none on the page).

## Rows lost, added, removed

- Removed (2): row 163 (running head *Cap. 2. 3.*), row 244 (last line of ch. 4's summary).
- Added (2): `+ 490 1 900 % fectus` (catchword), `+ 492 1 900 % cubi-` (catchword).
- Corrected chapter row: 243 `\c 2` → `\c 4`.
- No text line lost or joined by the OCR. Rows rebuilt from the page because the vote was badly garbled: 7, 12, 17–22,
  42, 44, 54, 64, 89, 99–100, 115–118, 127, 129–134, 139, 142, 156, 162, 167–179, 182–210 (gutter), 211–242 (gutter),
  244–258, 280, 286–290, 301–309. The vote had *tali adsint* (129) for *tuis adsint*, *vela* (309) for *vasa*,
  *cumque*/*eumque* (12: the page has *cumque*), *Io-/vam* (4–5: the page has *uam*), *pros-* (13: *pro-*), *seclo*
  (118: *facio*), *Coepit* (187: *Cœpit*).

## Wording doubts (1738 against 1750)

- 1:9 *regem creares* (1738, clear) – 1750 *rcgem crearem* (probably OCR).
- 2:6 *qui ei templum construam?* (1738) – 1750 *conftruat?* (OCR or a variant; 1738 clear).
- 3:8 **1738 *Faciebat idem ædem sanctioris sanctuarii … quam auro probo inducebat*** – **1750 *Faciebat idem aedis
  sanctius sanctuarium … quod auro probo inducebat***: a real difference of wording between the two settings (1738
  clear; 3:10 has *in æde sanctioris sanctuarii* in both).
- 4:4 **1738 *posterioribus omnium partibus*** – **1750 *pesterioribus omnibus partibus***.
- 3:17 *Boas* (1738) – *Boaz* (1750); 2:13 *dania … tyrio* – *Dania … Tyrio*; 2:16 *ioppicum* – *Ioppicum*.
- 2:7 *eloborandi* (1738 misprint) – *elaborandi*; 4:11 *Solomni* (1738 misprint) – *Solomoni*.
- Otherwise punctuation and spelling only.

## Omission check (against KJV/BSB)

Each verse 1:1–4:18a read against the KJV. Castellio condenses 3:11–12 (the four cherub wings in one sentence) and
renders 1:16 "linen yarn" as *societas*: his rendering. Every clause of the Hebrew is present: 1:3–6 (tabernacle,
ark from Kirjath-jearim, brasen altar of Bezaleel, the thousand offerings), 2:7–10, 3:3–9 (including the nails' weight
and the upper chambers, *cubiculis auro tectis*), 4:2–18a. No clause the page has is missing from my reading.

## Uncertain readings and how settled

- Verse starts hidden in the gutter: 2:16–18, 3:1–17, 4:1–4 (sense, wide spaces, 1750's few numbers). Least sure: 2:18
  (*fecit* or *Quumque*), 3:6 (*templumque*), 3:7 (*quo templum*), 3:12 (*alteræ* or *quarum*).
- Gutter punctuation on 492 col. 1 (rows 173, 184–187, 194, 196, 201, 205–207), written after 1750.
- Row 261 *orientem.* (dot, sense wants a comma); row 258 the mark over *superincumbebat*.
- 1:6's fragmentary numeral (looks like *5*), read 6.

## Summary

309 rows of the vote's range (2–310) read; 2 removed (163, 244); 2 added (catchwords *fectus*, *cubi-*); 243 rows
changed from the vote (including `\c 2` → `\c 4` at row 243); 309 rows written.

---

# Reader 02: rows 311–604 (2 Chr 4:18b *Solomo, vt æris* – 7:6 *celebrandum: et*), leaves 494–496

Every row was read on the whole page images (`1738-page-0494/0495/0496.jpg`), each column cut into six bands at
1.55–1.6× with ffmpeg, and at 3–8× for doubtful letters, stops and the gutter edges. The vote's leaf/column/line labels
match the pages line for line (the vote lost no text line and joined none). The scan of leaf 494 shows a sliver of the
facing leaf 495 beyond its gutter: 495 col. 0's margin numerals (6–16) and the first one or two letters of each line,
which 495's own scan cuts off; used to restore those letters and numbers. 1750 (`sources/archive/1750/text.txt` lines
60150–60560) used only as a check on wording and margin numbers.

## Leaves and what is on them

- **494** (p. 422, verso, *Cap. 5. 6.*): col. 0 rows 311–326 (4:18b *Solomo, vt æris* – 4:22), rule, *CAPVT V.* and
  italic summary (*Arca in fanum. Sacerdotum adparatus. Iouæ nubes, ac splendor.*; not in the vote, nothing removed),
  rows 328–357 (5:1 – 5:8 *eam-*); col. 1 rows 358–389 (5:8 *que superne* – 5:14), rule, *CAPVT VI.* and summary (*Ad
  Iouam Solomo. Templi dedicatio.*; not in the vote), rows 391–404 (6:1 – 6:5 *vrbem tem-*). Foot: catchword *plo* alone
  under col. 1 (its last letter in the fold; no signature, verso) → added `+ 494 1 900 % plo`.
- **495** (p. 423, recto, *Cap. 6.*): col. 0 rows 405–453 (6:5 *plo construendo* – 6:16 *quemadmodum ipse ad*), then
  footnote *a)* across the foot of col. 0: row 454, kept as `% a) …`; col. 1 rows 455–504 (6:16 *tuam voluntatem* –
  6:27 *pluuiaque ter-*). Foot: signature *Dd 4* and catchword *ram*: row 505 (vote `Dd`), written `% Dd 4 ram`.
- **496** (p. 424, verso, *Cap. 6. 7.*): col. 0 rows 506–556 (6:27 *ram tuam* – 6:37 *in eorum*); col. 1 rows 557–576
  (6:37 *finibus* – 6:42), rule, *CAPVT VII.* and summary, rows 580–604 (7:1 – 7:6 *celebrandum: et*). Foot: catchword
  *per* under col. 1, no signature → added `+ 496 1 900 % per` (leaf 497 begins *per quæ ipse*).

**Chapter rows.** `\c 5` (row 327), `\c 6` (390) and `\c 7` (577) stand where the page's *CAPVT V./VI./VII.* stand:
kept. **Rows 578–579 removed**: they are ch. 7's italic summary (*…Atrii consecratio. In Solomonem Iouæ / benignitas.*),
which the vote had left in as text with `#1`; the text's first verse is row 580 (*POstquam*, `#1`, the vote's `#2`).

## Verse numbers

Margins: 494 col. 0 and 496 col. 0 on the left, clear; 495 col. 1 and 496 col. 1 on the right, clear. **494 col. 1's
numerals (right edge) are in the fold**: only cut fragments beside rows 359 (*lon-*: the bowl of a *9*), 362 (*Atque*: a
stroke), 368 (*sacer-*: a stroke), 372 (*Asaphus,*: a curve); nothing visible for 5:13–14 or 6:1–5 (the marks beyond the
rule beside rows 375, 380, 384–404 belong to leaf 495's margin, seen across the gutter). **495 col. 0's numerals (left
edge) are cut on its own scan** but legible on 494's scan across the gutter: 6 (*Sed*), 7 (*Verum*), 8 (*Dei*
line), 9, 10, 11 (stroke beside *templum construxi*), 12, 13, 14, 15, 16. The vote's numbers were wrong throughout (ch. 4
it ran 14 for 20; ch. 6 it numbered by its own count, 2–20, from *At enim* on); every `#N` placed again.

- **Ch. 4** (to v. 22, as KJV): **19** *Fecit igitur* (312; wide space; margin *19*), **20** *candelabra* (316, line
  start), **21** *earumque foculis* (319): **the margin *21* stands beside this line**, whose only start is the line start
  *earumque*; the KJV's 21 ("And the flowers, and the lamps") begins one line above at *liliis et lucernis* (318). Placed
  as the margin shows (like 2 Kgs 10:29, 17:19 at the merge); **please check** whether it should go to *liliis*. **22**
  *Quin et aditus* (323; wide space).
- **Ch. 5** (14, as KJV): **1** *IGitur* (328), **2** *Deinde* (333), **3** *Ita conuocatis* (339), **4** *quum eo* (341,
  wide space), **5** *nec non* (344), **6** *quibus sacerdotibus* (346, wide space), **7** *Intulerunt* (352), **8** *Nam
  cherubi* (356), all clear on 494 col. 0. In the fold (col. 1), placed by the fragments, the wide spaces and the sense:
  **9** *ita comparata* (359; wide space after *bant,*; fragment *9*), **10** *Atque ibi* (362; wide space; fragment; KJV
  puts "and there it is unto this day" at the end of 9), **11** *Deinde egressis* (368, line start; fragment), **12**
  *Leuitæ cantores* (372, line start; fragment), **13** *Igitur quum* (378; wide space), **14** *tanta nubes* (385; wide
  space after *concelebrando:*; 1750 has its *14* beside the same line, *concelebrando: tanta nubes æ-*; KJV 14 begins
  "So that the priests could not stand", i.e. *vt præ ea*, which would be KJV 13's cloud at the end of 1738's 14).
- **Ch. 6** (42 verses, as KJV in count): 1–5 hidden in the fold (494 col. 1), placed by sense and spacing: **1** *TVm*
  (391), **2** *commorandi* (393; Castellio folds v. 1b into a relative clause, *ego tibi Ioua, qui tenebras inhabitare
  statuisti, commorandi domicilium … ædificaui*; the *2* cannot share the first line with the *1*, and *commorandi* is the
  start of KJV 2's object "an house of habitation"; the space before it is wide but the line has only two words; **least
  sure: could be *ego tibi* (391)**), **3** *Deinde conuersus* (395; wide space), **4** *grates ago* (398; wide space after
  *inquit:*), **5** *Dixerat enim* (401; wide space). Then from the margins: **6** *Sed nunc* (409), **7** *Verum quum*
  (412), **8** *demonstrauit* (415, wide space), **9** *Verumtamen* (419), **10** *Hoc* (422), **11** *vbi arcam* (427,
  wide space), **12** *His dictis* (430), **13** *flexis genubus* (435; the *13* beside *in media collocauerat area,
  flexis*; wide space; KJV 13 begins with the brasen scaffold, *adstans apud lauacrum*, two lines earlier, but the
  numeral's line has only *flexis* as a start), **14** *Ioua, Deus* (438), **15** *qui quidem* (442, wide space), **16**
  *Quare* (446), **17** *Nunc* (455), **18** *At enim* (458), **19** *Verumtamen* (462), **20** *vt in hoc* (467, line
  start), **21** *et Israe-* (471), **22** *Si quis* (477), **23** *facitoque* (482, wide space; KJV 23 begins "Then hear
  thou", *exaudito tu de cælis*, a line above), **24** *Quum Isra-* (486), **25** *exaudito de* (491), **26** *Quum
  clauso* (495), **27** *tuorumque seruorum* (501; wide space after *cælis,*; KJV 27 begins at *audito de cælis*, the
  line above; 1750 has *27* beside the same line), **28** *Fames* (508, indented), **29** *denique* (511, wide space; KJV 29
  "Then what prayer" = *omnes precationes*, next line but one), **30** *ignoscitoque* (519, wide space; KJV 30 begins at
  *audito de tuo cælesti domicilio*, the line above), **31** *vt, te me-* (523), **32** *Quin etiam* (526), **33** *vt
  omnes* (534), **34** *Si tui* (538), **35** *Si, quum* (546), **36** *et ea in terra* (551, wide space), **37** *suum
  peccatum* (554, line start), **38** *audito de cælis* (562, wide space), **39** *Nunc, mi Deus* (567), **40** *Age iam*
  (569), **41** *induant* (572, wide space), **42** *O Ioua Deus* (574). All of 17–42 clear in the margins, and 1750
  numbers 35–42 the same.
  **1738's 35–41 differ from the KJV's** (for `versify`): 1738 35 *Si, quum … abducendos* = KJV 36; 36 *et ea in terra …
  conuerterint* = KJV 37a; 37 *suum peccatum … ædificaui* = KJV 37b + 38; 38 *audito de cælis … ignoscito* = KJV 39; 39
  *Nunc* = KJV 40; 40 *Age iam … fortitudinis* = KJV 41a; 41 *induant* = KJV 41b; 42 = KJV 42. (1738's 34 = KJV 34, but
  its 35 begins KJV 36: KJV 35 "Then hear thou … and maintain their cause" is *exaudito de cælis … agito* at the end of
  1738's 34.) Count 42 in both.
- **Ch. 7** (to v. 6): **1** *POstquam* (580), **2** *tantusque* (583, wide space; KJV 1 ends "and the glory of the LORD
  filled the house", so 1738's 2 starts within KJV 1), **3** *Hunc ignem* (587), **4** *Tum rex* (593), **5** *im-/molauitque*
  (594, the numeral beside the *im-* line), **6** *sacerdo-/tibus* (599), all clear.

## Letters lost in the gutter

- **495 col. 0** (left edge cut on 495's scan): the first one to three letters of nearly every line (rows 405–453),
  restored by the word and checked against the sliver of 495 seen on 494's scan: *plo, nomen, minum, Israelitarum, Sed,
  suum, dem, tis, uidi, plum, Dei, Ioua, nomini, recte, Verumtamen, ex, esse, Hoc, stitit, successi, sicuti, nomini,
  templum, in, Israelitis, uæ, stans, quinque, latum, in, genubus, rum, Ioua, Deus, in, clementia, mente, dem, datam,
  bis, præstiteris, Israelitarum, patri, scilicet, non, sedeat, vitam, lege*; the footnote's *a* (only its parenthesis
  shows on 495; *a) fe* on 494's sliver). Row 413 *uidi* (after *Da-*): written with *u*, as 1738 prints a word's inner
  *u* at a line start (row 342 *uenissent*); the sliver shows a *u*-shaped letter. **Row 444 *datam***: the first letter is
  lost on 495; the sliver shows an ascender (*d*, not *r*), and 1 Kgs 8:24 (settled) has *fidem datam cōnservāverīs*; 1750's
  OCR also lost the letter (*atam*). Read *datam*.
- **494 col. 1** (right edge in the fold): 391 *tib[i]*, 400 *r[e]*, 401 *se[,]* (the comma half visible), 402
  *eduxisse[t]*, 403 *is-* and 404 *tem-* (hyphens printed as low dots at the fold), catchword *pl[o]*.

## Misprints and odd forms kept as printed

- **Row 485 *fuis factis*** (6:23, for *suis*): the first letter's crossbar runs both sides of the stem, like the *f* of
  *factis* beside it, not the left nub of *ſ* (compared with *ſuum* two lines below, 4×). Written *fuis* as printed.
  **Please look** (it may be a worn *ſ*).
- Lower-case *israelitico* (424, 450), *israelitici* (502), *is-/raeliticarum* (403–404), as printed.
- Comma without a following space, kept: 449 *te,vt*, 476 *exaudias,iisque*.
- Tight settings given their space: 320 *nec non et* (page *necnonet*), 326 *erant aureæ*, 333 *ibi reposuit*, 347 *ea
  gestantibus*, 537 *hanc a me*.
- Row 354 *locum suum*: the dot between the words (the vote's *locum. suum*) is a brown stain, not ink; not written.
- Row 540 *Iouam orauerint*: a small stray mark (like a grave) between the words, not written.
- Row 499 *adfligente*: the *fl* ligature with a damaged *f* (the vote's *adiligente*).
- *Aegypto* (366–367 *Ae-/gypto*, 403) with *A* and *e* separate, as in reader 01.
- *i* with a slanted dot in several places (558 *fuerint*, 443 *patri*, 444 *conseruaueris*): the type's worn dot, not
  an accent; written plain.
- Stops checked at 3–4×: 315 *imponerentur:* (colon); 434 *fecerat, et* (a small comma, the vote's *fecerat.*; sense and
  1750 want a comma; **please look**: it is very small); 468 *destinasti,)*, 473 *populus,)*, 476 *est,)*, 547 *peccet,)*
  (comma then parenthesis, the space before the parenthesis dropped); 574 *O Ioua Deus,* (comma printed; 1750 none).
- Vote fixes worth noting: 311 *sit* (ſ; vote *fit*), 336 *optimates*, 399 *Deo Israelitarum* (vote *Israel iterum*),
  410–411 *Daui-/dem* (vote *Dauid-/em*), 475 *habitationis*, 506 *ram* (vote *tam*), 569 *huius*, 580 *POstquam*.

## Paragraph indents and drop capitals

Indented lines: rows **430** (*His dictis*, 6:12; a blank line's space above it as well) and **508** (*Fames*, 6:28). No
others (494 both columns, 495 col. 1 and 496 col. 1 checked at the left edge). Drop capitals: row 328 *IGitur*, 391 *TVm*,
580 *POstquam* (each over three lines).

## Footnotes

- **a)** (495, under col. 0): `% a) fecerat enim suggestum instar lauacri æneum,` (row 454). It hangs on ***adstans***
  (6:12–13, row 431 *manibus, a) ad-/stans apud lauacrum æneum*); the letter taken out of row 431. The first letter of
  *fecerat* looks lower-case in the footnote's bold type (no flat top of an *F*), and the note ends with a comma, both as
  printed; **please look**.

## G./L./H. marks and asterisks

None. The vote's `-*-` at rows 330 and 393 is the foot of the drop capital (*I*, *T*), not an asterisk.

## Rows lost, added, removed

- Removed (2): rows 578–579 (ch. 7's italic summary).
- Added (2): `+ 494 1 900 % plo` (catchword), `+ 496 1 900 % per` (catchword).
- Kept as `%` rows: 454 (footnote *a)*), 505 (`% Dd 4 ram`, signature and catchword; vote `Dd`).
- No text line lost or joined by the OCR. `\c 5`, `\c 6`, `\c 7` kept where the page's *CAPVT* stand.

## Wording doubts (1738 against 1750)

- 6:15 *fidem datam* (1738, first letter from the sliver) – 1750 OCR *atam* (letter lost): see above.
- 6:42 *O Ioua Deus,* (1738) – *O Ioua Dcus* without comma (1750).
- 4:21 *liliis et lucernis* (1738) – *liliis et lucernis:* (1750); 5:1 *optimates Hierosolymam* – *optimates,* (1750).
- 6:23 *fuis* (1738, as printed) – 1750 OCR *fuis* (its OCR reads every ſ as f, so no evidence).
- Otherwise punctuation and spelling only.

## Omission check (against KJV/BSB)

Each verse 4:18b–7:6a read against the KJV. Castellio renders the "snuffers" of 4:22 as *musicis instrumentis* (from
the Hebrew *mezammeroth*), folds 6:1b into 6:2's sentence and 6:12–13 into one sentence (the brasen scaffold as
*lauacrum æneum*, with the footnote): his rendering. Every clause is present: 4:19–22 (altar, tables, candlesticks,
flowers, lamps, tongs, basons, spoons, censers, the doors), 5:1–14 (including the parenthesis of 5:11, the 120 priests,
the cloud), 6:1–42 (the scaffold's dimensions, the seven petitions, 6:41–42 from Ps. 132), 7:1–6a. No clause the page has
is missing from my reading.

## Uncertain readings and how settled

- 6:2 at *commorandi* (or *ego tibi*); 5:9–14 and 6:1–5 placed in the fold by fragments and wide spaces.
- 4:21 at *earumque* (margin) rather than *liliis* (KJV).
- Row 485 *fuis* (f or worn ſ); row 434 *fecerat,* (small comma); row 444 *datam* (sliver + 1 Kgs 8:24).
- Footnote: lower-case *fecerat*, final comma.

## Summary

292 rows of the vote's range (311–604) read; 2 removed (578–579); 2 added (catchwords *plo*, *per*); 294 rows written
(with the header, 295 lines); 229 rows changed from the vote.

---

# Reader 03: rows 605–893 (2 Chr 7:6b *per quæ ipse* – 10:2 *vitans fugerat)*), leaves 497–499

Every row was read on the whole page images (`1738-page-0497/0498/0499.jpg`), each column cut into seven bands at
1.8× with ffmpeg, and at 4–8× for doubtful letters, stops, the gutter edges and the footnotes. The vote's
leaf/column/line labels match the pages line for line, except one text line the OCR lost (498 col. 1, below).
1750 (`sources/archive/1750/text.txt` lines 60566–60990) used only as a check on wording and margin numbers. Verse
numbering continues from reader 02 (7:6 at *sacerdo-/tibus*, row 599).

## Leaves and what is on them

- **497** (p. 425, recto, *Cap. 7. 8.*): col. 0 rows 606–656 (7:6b *per quæ ipse laudes* – 7:17 *mea decreta et
  sententias*); col. 1 rows 657–682 (7:17 *conseruaueris* – 7:22 *mala.*), rule, *CAPVT VIII.* and italic summary
  (*Instaurata per Solomonem oppida. Gentes stipendiariæ Solomoni. Regina ægyptia. Classis Solomonis.*), rows 685–702
  (8:1 – 8:6 *vel in*). Foot: signature *Dd 5* and catchword *Liba-* under col. 1, not in the vote → added
  `+ 497 1 900 % Dd 5 Liba-`.
- **498** (p. 426, verso, *Cap. 8. 9.*): col. 0 rows 703–753 (8:6 *Libano* – 8:17 *posita ad*); col. 1 rows 754–760
  (8:17 *litus maris* – 8:18), rule, *CAPVT IX.* and italic summary (*Sabæ regina ad Solomonem. … Huius gestorum
  scriptores.*), rows 763–798 and one lost line (9:1 – 9:8 *in per-/petuum … prosequitur,*). Foot: catchword *regem*
  under col. 1, no signature → added `+ 498 1 901 % regem`.
- **499** (p. 427, recto, *Cap. 9. 10.*): col. 0 rows 800–848 (9:8 *regem statuerit* – 9:21 *permeantes, au-*); col. 1
  rows 849–882 (9:21 *rum, argentum* – 9:30), rule, *CAPVT X.* and italic summary (*Solomonis mors, Roboamus filius
  heres. Huius imprudentia, malum consilium, regni patris amissio.*; not in the vote, nothing removed), rows 884–892
  (10:1 – 10:2 *vitans fugerat)*). Foot: catchword *dege-* right under col. 1 (leaf 500 begins *degebat,*): the vote's
  row 893 (`dege`, as if text), written `% dege-`. Below it, across the whole foot of the page, footnotes *b)* and *c)*
  (two printed lines, both letters from col. 0's text) → added after col. 0's last row as `+ 499 0 900` and `901`. No
  signature seen (*Dd 6* would be expected; the foot holds the notes).

**Chapter rows.** `\c 8` (row 683), `\c 9` (761) and `\c 10` (883) stand where the page's *CAPVT VIII./IX./X.* stand:
kept. **Rows removed (4)**: 605 (`^ap. 7. $.`, the running head *Cap. 7. 8.*), 684 (`#1 Clatfis Soioir.cr.is.`, the
last line of ch. 8's summary, *Classis Solomonis.*), 762 (`#1 Solomonis. Huiiu gestorum scriptores.`, the last line of
ch. 9's summary), 799 (`cap.?, io.`, the running head *Cap. 9. 10.* of leaf 499). The text of ch. 8 begins at row 685
*PRæteritis* (`#1`, the vote's `#2`), of ch. 9 at 763 *REgina* (`#1`, vote `#2`).

## Verse numbers

Margins: 497 col. 0 on the left, its edge in the gutter (7, 8, 9 whole; for 10–17 only the second digit shows:
*0, 1, 2, 3, 4, 5, 6, 7*); 497 col. 1 on the right, clear (18–22, 8:1–6); 498 col. 0 on the left, clear (8:7–17);
498 col. 1 on the right, clear (8:18, 9:1–8); **499 col. 0 on the left, cut by the gutter**: only fragments
(the tail of a *9*, then the second digits *0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1*), placed by the fragments, the
sequence and the sense (498's scan shows nothing of 499 across the fold); 1750 numbers 9:9–16 the same; 499 col. 1 on
the right, clear (22–30, 10:1–2). The vote's numbers were wrong throughout (it ran on from its own ch. 7 count, and
numbered ch. 8 and 9 from 2); every `#N` placed again.

- **Ch. 7** (to v. 22, as KJV): **7** *Consecrauit* (609), **8** *Fecit autem* (615; wide space), **9** *Octauo* (620;
  wide space), **10** *De-/inde* (623; fragment *0*), **11** *Postquam* (629; fragment *1*), **12** *exaudiui* (635,
  line start): **the fragment *2* stands beside this line**, whose only start is the line start; the KJV's 12 ("And
  the LORD appeared to Solomon by night") begins on the line above at *adpa-/ruit* (633). Placed as the margin shows
  (like reader 02's 4:21); **please check** whether it should go to *adparuit*. **13** *Si clauso* (637), **14** *si
  mei* (640; wide space), **15** *Igitur* (647), **16** *iamque* (649; wide space), **17** *Quod si* (653), **18** *ego
  tui regni* (657; wide space), **19** *Sin autem* (661), **20** *ego et* (665; wide space), **21** *ita vt* (671; wide
  space), **22** *Quibus* (676).
- **Ch. 8** (18, as KJV): **1** *PRæteritis* (685), **2** *op-/pida* (687; wide space), **3** *Tum profectus* (690),
  **4** *et quæcumque* (693, line start): **the margin *4* stands beside this line**; KJV 4 ("And he built Tadmor") begins
  a line above at *Palmiram* (692), which has no numeral; placed at the margin's line, **please check**. **5** *Aedi-/ficauit*
  (694), **6** *tum Baalatham* (698, line start), **7** *Atque omnibus* (705, indented), **8** *id est, ex illorum*
  (708): the margin *8* stands beside *ex Israelitis, id est, ex illorum po-*; the line start *ex Israelitis* ends KJV 7
  ("which were not of Israel"), and the sense break within the line is after *Israelitis,* (KJV 8 "But of their
  children"); placed at *id est* (the vote had it at *ex illorum*); **please check**. **9** *Ex Israelitis autem* (712),
  **10** *Et præcipui* (716), **11** *Pharaonis* (720, indented), **12** *Deinde solida* (727, indented), **13**
  *solebatque* (730, line start), **14** *sta-/tuitque* (735; the *14* beside *nalibus et vmbracularibus: sta-*, which
  opens mid-word; wide space after the colon), **15** *neque ab eo* (744; wide space), **16** *Fuit-/que* (747), **17**
  *Perfecto* (751), **18** *Et Hira-/mus* (754).
- **Ch. 9: 1738 numbers 30 verses, KJV 31**: **1** *REgina* (763), **2** *Ei Solomo* (771), **3** *Itaque regina*
  (774), **4** *et quæ in Iouæ templo* (780; wide space; KJV 4 begins with "the meat of his table", *eius mensæ
  victum*, three lines above), **5** *ad-/eo* (782; wide space), **6** *nunc comperiam* (788, line start): the *6*
  stands beside this line, its only start; KJV 6 ("Howbeit I believed not their words") is *vt, quum hominum
  sermonibus … crederem* (785–787); 1750 has its *6* beside the same words; placed at the margin's line. **7**
  *Felices* (792), **8** *Grates* (795), **9** *Deinde regi* (801; fragment), **10** *Hiramini* (807; fragment *0*),
  **11** *quibus ex piceis* (810; wide space), **12** *Tum rex* (815), **13** *Erat autem* (819), **14** *præter ea*
  (822; wide space), **15** *Fecit præterea* (827), **16** *et trecentos* (829; wide space after the asterisk), **17**
  *Fecit et eburneum* (832, indented), **18** *cu-/ius* (833): the fragment *8* stands beside *idque auro puro
  incrustauit, cu-*; the line's start *idque* is KJV 17b, the sense break is *cu-/ius solii sex erant gradus* (KJV 18
  "And there were six steps"), at the line's end after a wide space; 1750 puts its *18* beside *cuius*. **19** *In sex
  autem* (837; wide space), **20** *At-/que* (840), **21** *quoniam regis naues* (846; wide space), **22** *Ita tantum*
  (850), **23** *vt o-/mnes* (852; wide space), **24** *vtque ei* (856; wide space), **25** *Itaque habuit* (860),
  **26** *imperauitque* (865; wide space), **27** *et tantam* (868), **28** *Proueniebant* (872), **29** *Reli-/quæ*
  (874), **30** *Regnauit autem* (880).
  **For `versify`**: KJV 9:31 ("And Solomon slept with his fathers … and Rehoboam his son reigned in his stead") is
  1738's **10:1** (*DEfuncto vita Solomoni … successit in regnum Roboamus eius filius.*), after *CAPVT X.*; so 1738's
  ch. 10 runs one ahead of the KJV from v. 2.
- **Ch. 10** (to v. 2): **1** *DEfuncto* (884; = KJV 9:31), **2** *Is quum Siche-/mam* (887; wide space; = KJV 10:1,
  and runs on into KJV 10:2 with *Ieroboamus … qui in Aegypto … degebat*, continued on leaf 500).

## Letters lost in the gutter

No text letters lost. 497 col. 0's and 499 col. 0's margin numerals are cut (above). The vote's row 887/888 had moved
*Sichemam* whole to the next line; the page has *Siche-/mam* (fixed).

## Misprints and odd forms kept as printed

- **Row 666 *cis a me data*** (7:20, for *eis*): the first letter has no crossbar or eye (compared with the *e* of
  *me* beside it at 8×); a *c*. Written *cis* as printed; 1750 *eis*. **Please look.**
- Row 760 *attulerunt.*: a thin stroke rises above the second stem of the *u* of *-runt* (like an accent joined to the
  stem); taken for a damaged sort, written plain. **Please look** (it may be an acute).
- Row 811 *gestationes*: the *a* is broken (looks *gest1tiones*); read *gestationes*. Row 796 *te suo*: the long s is
  blotted; read *suo*.
- Row 702 *Hierosolymis*: the *i* damaged (looks *H!erosolymis*); read as the word.
- Row 668 *consecraui, reiiciam*: a small mid-line dot after the comma, a stray mark, not written.
- Row 614 *fertum* (Castellio's form, 1750 the same); 616 *septemdiale*; 643 *requisiuerint*; 692 *Palmiram*; 808
  *Ophire*; 843 *libaniæ* and 847 *hiramicis* lower case; 619 *ægyptium* with *æ* lower case; 674 and 855 *caussam*,
  *caussa*: all as printed.
- *Aegypto* (678, 874, 891), *Aegypti* (867), *Aedi-* (694) with *A* and *e* separate, as in readers 01–02.
- Commas without a following space, kept: 740 *sacerdotes,prout*, 791 *vincis,quam*, 834 *gradus,aureaque*, 855
  *sapientiæ,qua*. Row 699 *larum, quas*: the comma stands midway in a normal space (written with its space).
- Tight settings given their space: 702 *vel in* (page *velin*), 823 *mercatoribus et*, 714 *habuit et*, 631 *ei tum*,
  648 *et oculos*.
- Row 890 *crearent:)*: the colon and parenthesis set with spaces (*crearent : )*), written closed up.
- **Stops**: this type's full stop often shows a short tail (e.g. *mala.* at the end of ch. 7, row 682, which can only
  be a full stop); a real comma has a long tail (*vixeris,* 654, *dies,* 622). Read as full stops by that comparison
  (6× side by side): 620 *conuenerant.* (1750 *conuenerant,*), 621 *feriæ.* (1750 *feriæ.*), 652 *habeam.* (1750
  *habeam.*), 682 *mala.*. **Please look at 620** (1738's mark is short-tailed; a comma would match 1750). Others checked:
  644 *præsentiam:* (colon), 640 *immisero;*, 856 *habebat;*, 868 *continentur;* (semicolons), 862 *millia,* (comma).
- Line-end hyphens printed as low dots or short dashes (606 *sacer-*, 633 *adpa-*, catchword *dege-*): written `-`.
- Vote fixes worth noting: 612 *adipibus* kept (as printed), 627 *beneficium*, 645 *cælis* (vote *cariis*), 650 *vt ibi
  meum* (vote *vtibimeura*), 666 *cis a me data* (vote *cisamedata*), 688 *instaura-*, 699 *cel-/larum*, 708–711
  (*ex Israelitis … tribu-/tum*), 727 *Deinde* (vote `% Deinde`), 768 *gemmarumque*, 796 *te suo* (vote *restio*), 823 *pendebantur a mercatoribus et in-* (vote lost *mercatoribus*), 884 *DEfuncto*.

## Paragraph indents and drop capitals

Indented lines: rows **705** (*Atque omnibus*, 8:7), **720** (*Pharaonis*, 8:11), **727** (*Deinde solida*, 8:12),
**832** (*Fecit et eburneum*, 9:17). No others (all six columns checked at the left edge). Drop capitals: row 685
*PRæteritis* (P over three lines), 763 *REgina* (R over three lines), 884 *DEfuncto* (D over three lines).

## Footnotes

Both printed across the full width of 499's foot, below col. 1's catchword, in two lines; both letters stand in col.
0's text, so the rows follow col. 0's last row (848):

- **b)** `% b) quædam postulanti dedit, quædam vltro. Correxi autem hunc locum ex 3. Reg. 10, 19.` It hangs on
  ***voluit*** (9:12, row 816 *quidquid illa petere voluit, b*; the letter taken out of the text row). The second
  sentence (*Correxi … 3. Reg. 10, 19.*) runs on in the same note with no letter of its own; by its reference (1 Kgs
  10:19, the throne's rounded back) it seems to belong to the throne at 9:18, where an asterisk stands (*fornix a
  tergo, \**, row 835; below). Kept in *b)*'s row as printed; **please look**. The stop after *3* is a short-tailed dot,
  read as a full stop.
- **c)** `% c) ea pars, quæ a tergo est, et fornicatur.` It hangs on ***solii*** (9:18, row 834 *ius solii c sex erant
  gradus*; letter taken out), glossing the *fornix a tergo* of the next line.

## G./L./H. marks and asterisks

No *G.*, *L.*, *H.* marks. Asterisks with no footnote of their own, taken out: row 829 *sexcentena-/ria, \* et
trecentos* (9:15–16), row 835 *a tergo, \* et vtrimque* (9:18; perhaps the place the *Correxi* sentence of note *b)*
refers to, above).

## Rows lost, added, removed

- Removed (4): 605 (running head *Cap. 7. 8.*), 684 (end of ch. 8's summary), 762 (end of ch. 9's summary), 799
  (running head *Cap. 9. 10.*).
- Added (5): `+ 497 1 900 % Dd 5 Liba-` (signature and catchword); **`+ 498 1 900 petuum stabiliendos prosequitur,`**
  (9:8; a text line the OCR lost, the last line of 498 col. 1, between rows 798 and 799); `+ 498 1 901 % regem`
  (catchword); `+ 499 0 900 % b) …` and `+ 499 0 901 % c) …` (footnotes).
- Row 893 (vote `dege`, as text) is the catchword: written `% dege-`.
- No line joined by the OCR. `\c 8`, `\c 9`, `\c 10` kept where the page's *CAPVT* stand.

## Wording doubts (1738 against 1750)

- 7:20 *ex terra, cis a me data* (1738, misprint) – *ex terra eis a me data* (1750).
- 7:9 *conuenerant. Octauo* (1738, read as a full stop) – *conuenerant, Octauo* (1750).
- 8:8 *id est, ex illorum posteris* (1738) – *id est illorum posteris* (1750, no *ex*).
- 9:20 *libaniæ domus erant* (1738) – *libaniae domus, erant* (1750); 9:21 *in pretio, quoniam* – *in pretio; quoniam*
  (1750); 9:24 *mulos quotannis* – *mulos, quotannis* (1750); 7:21 *quærantque,* – *quaerantque* (1750).
- Otherwise spelling, punctuation and OCR noise.

## Omission check (against KJV/BSB)

Each verse 7:6b–10:2a read against the KJV. Castellio's renderings, not losses: 7:7 the meat offering as *fertum*;
7:10 "into their tents" as *domum*; 9:4 "his ascent" as *quæ in Iouæ templo sacrificia faciebat* and "no more spirit
in her" as *stupore exanimata*; 9:15–16 the shekels as *sexcentenaria*, *trecentenarios*; 9:18 the footstool replaced
by the throne's back (*aureaque solii fornix a tergo*), corrected from 1 Kgs 10:19 as his note says; 9:21 Tarshish
as *Ciliciam*; 9:31 placed as 1738's 10:1. Every clause is present: 7:7–22 (the burnt offerings and fat, the eighth
day, the 23rd day, the vision with its conditions and threats), 8:1–18 (the cities, the tributaries, the 250 chief
officers, Pharaoh's daughter, the feasts, the courses, the fleet), 9:1–30 (the visit, the gifts, the algum wood, the
666 talents, the shields, the throne and lions, the vessels, the horses, the sources), 10:1–2a. No clause the page has
is missing from my reading, once the lost line *petuum stabiliendos prosequitur,* (9:8) is added.

## Uncertain readings and how settled

- 7:12 at *exaudiui* (margin) rather than *adparuit* (KJV); 8:4 at *et quæcumque* (margin) rather than *Palmiram*;
  8:8 at *id est* (sense within the numeral's line) rather than the line start *ex Israelitis*; 9:6 at *nunc* (margin).
- 499 col. 0 (9:9–21) placed by second-digit fragments, wide spaces and the sense.
- Row 666 *cis* (c, not e, at 8×); row 760 *attulerunt* (stroke over *u*); row 620 *conuenerant.* (short-tailed stop).
- Footnote *b)*: the *Correxi* sentence probably belongs to the asterisk at row 835.

## Summary

289 rows of the vote's range (605–893) read; 4 removed (605, 684, 762, 799); 5 added (signature/catchword *Dd 5
Liba-*, the lost line of 9:8, catchword *regem*, footnotes *b)* and *c)*); 290 rows written (with the header, 291
lines); 215 rows changed from the vote.

---

# Reader 04: rows 894–1185 (2 Chr 10:2 *degebat* – 13:14 *Itaque quum respicientes Iudæi vi-*), leaves 500–502

Every row was read on the whole page images (`1738-page-0500/0501/0502.jpg`), each column cut into seven bands at
1.6× with ffmpeg, and at 4–8× for doubtful letters, stops, raised marks and the margin numerals; reading sheet 083 was
used to identify the vote's splinter rows (1170, 1172, 1175). The vote's leaf/column/line labels match the pages line
for line (500 col. 0 = 51 lines, col. 1 = 19 + 26; 501 col. 0 = 51, col. 1 = 3 + 41; 502 col. 0 = 24 + 20, col. 1 =
50), apart from the splinters. 1750 (`sources/archive/1750/text.txt` lines 61030–61460) was used only as a check on
wording; its OCR has lost most of its margin numbers here. Verse numbering continues from reader 03 (10:2 at *Is quum
Siche-/mam*, row 887).

## Leaves and what is on them

- **500** (p. 428, verso, running head *Cap. 10. 11.*, not in the vote): col. 0 rows 894–944 (10:2 *degebat* – 10:15
  *Nabati filio præ-*); col. 1 rows 945–963 (10:15 *dixerat* – 10:19 *huc.*), rule, *CAPVT XI.* and italic summary
  (*In Israelitas Roboamus. Oppida per istum exstructa. Ad regem Leuitæ in vrbem Hierosolymam.*), rows 966–991 (11:1 –
  11:10 *Hebronem: quæ munita oppida*). Foot: catchword *par-* under col. 1, not in the vote → added `+ 500 1 900 %
  par-`. No signature (verso).
- **501** (p. 429, recto, *Cap. 11. 12.*): col. 0 rows 992–1042 (11:10 *partim in Iudæa* – 11:23 *fines, per*); col. 1
  rows 1043–1045 (11:23 *omnia munita oppida* – *piam dedit.*), rule, *CAPVT XII.* and four-line italic summary
  (*Sesaci Aegyptii in Iudæam expeditio. Ad Iudæos vates Semeias. Direptio templi. Roboami gestorum scriptores. Inter
  Roboamum ac Ieroboamum bella perpetua.*; not in the vote, nothing removed), rows 1047–1087 (12:1 – 12:11 *rege in
  Iouæ*). Foot: catchword *tem-* under col. 1 → added `+ 501 1 900 % tem-`. No signature seen under either column.
- **502** (p. 430, verso, *Cap. 12. 13.*): col. 0 rows 1088–1111 (12:11 *templum ingresso* – 12:16), rule, *CAPVT
  XIII.* and italic summary (*Abias Roboami heres, in Ieroboamum et Israelitas. Iudæorum victoria. Regis Abiæ vxores.
  Addon vates.*; not in the vote), rows 1113–1132 (13:1 – 13:5 *et omnes Israelitæ!*); col. 1 rows 1133–1185 less
  three splinters (13:5 *Hoc vobis* – 13:14 *Iudæi vi-*). Foot: footnote *d) inuiolabili.* set under col. 0 (its
  word is in col. 1, below), and catchword *derent,* under col. 1 (leaf 503 begins *derent, prælium*; the vote's row
  1186 is reader 05's) → added `+ 502 1 900 % d) inuiolabili.` and `+ 502 1 901 % derent,`.

**Chapter rows.** `\c 11` (row 964), `\c 12` (1046), `\c 13` (1112) stand where the page's *CAPVT XI./XII./XIII.*
stand: kept. **Row removed (1 + 3)**: 965 (`#1 HterofoJymtm.`, the last line of ch. 11's summary, *Hierosolymam.*);
1170 (`idas.`), 1172 (`nem`), 1175 (`, et`): splinters the OCR made of rows 1169, 1171 and 1174 (sheet 083 shows each
crop as the same printed line again). The text of ch. 11 begins at row 966 *AT* (`#1`, vote `#2`), ch. 12 at 1047
*SEd*, ch. 13 at 1113 *POstquam*.

## Verse numbers

Margins: 500 col. 0 on the left, clear (3–15); 500 col. 1 on the right, clear (16–19, 11:1–10); 501 col. 0 on the
left, beside the gutter but whole (11–23); 501 col. 1 on the right, clear (12:1–11); 502 col. 0 on the left, clear
(12–16, 13:1–5); 502 col. 1 on the right, clear (6–14). No numeral cut or misprinted. The vote's numbers were wrong
almost everywhere (ch. 10 and 11 off by four to six, ch. 13 from 2 on); every `#N` placed again.

- **Ch. 10** (19, as KJV, but divided otherwise): **3** *Atque hi* (896; wide space), **4** *Quibus* (902), **5**
  *Atque illis* (904, line start), **6** *Cui illi* (908), **7** *At* (912), **8** *quærens* (916): the *8* stands
  beside *consilium adhibet, quærens,*; the line start ends KJV 8 ("took counsel with the young men"), the sense break
  is *quærens* (KJV 9 "And he said unto them, What advice"), after a wide space; placed there, like reader 03's 8:8.
  **9** *Cui iuuenes* (920), **10** *suorum digitorum* (923; the line opens mid-word *spondeat:*, the start is after the
  colon and a wide space: 1738's 10 is KJV 10b "My little finger"), **11** *quod si* (926, line start), **12**
  *Igitur* (930), **13** *respondit* (934, line start), **14** *meus* (936; line opens mid-word *tus*, start after the
  colon and wide space), **15** *Ita* (940): the *15* stands beside *ego scorpiis animaduertam. Ita*; *ego scorpiis* ends
  the king's words (KJV 14), *Ita non est illis morigeratus rex* is KJV 15 after a full stop and wide space; placed at
  *Ita* (the vote had nothing here). **16** *Tum* (945), **17** *In eos* (953, line start), **18** *Itaque occupauit*
  (958): the *18* stands beside *est et necatus. Itaque occupauit*; KJV 18 begins with Adoram's sending (*a quo rege
  Roboamo missus*, row 955), which 1738 leaves in 17; placed at the margin's line, at *Itaque*. **19** *Ita defecerunt*
  (961).
  **For `versify`**: 1738 10:2 = KJV 10:1–3a, 10:3 = KJV 3b–4, 10:4 = KJV 5a, 10:5 = KJV 5b–6, 10:6–8 = KJV 7–9,
  10:9 = KJV 10a, 10:10 = KJV 10b, 10:11–12 = KJV 11–12, 10:13 = KJV 13–14a, 10:14 = KJV 14b (to *animaduertam*),
  10:15–17 = KJV 15–17, 10:18 = KJV 18b, 10:19 = 19 (KJV 18a in 1738's 17).
- **Ch. 11** (23, as KJV): **1** *AT* (966), **2** *Sed mandauit* (973, line start; covers KJV 2–3), **3** *Iouæ
  nomine* (976; the *3* beside *Iudæis tum Beniamitis, Iouæ no-*, start after a comma and wide space; = KJV 4a "Thus
  saith the LORD"), **4** *Ita illi* (981; = KJV 4b), **5** *Roboamus autem* (983), **6** *exstruxit-/que* (985; wide
  space; vote had it at *Odol-*), **7** *Bethsur* (987), **8** *Getham* (988), **9** *Adoræmam* (989), **10** *Soream*
  (990): the city lists, each numeral beside its line and each start after a comma and wide space, exactly the KJV's
  groups of three. **11** *In his* (993), **12** *Tum* (996), **13** *Atque ad eum* (1000, line start), **14** *Nam*
  (1003), **15** *sibique* (1009, line start), **16** *quos quidem* (1011), **17** *atque ita* (1017), **18** *Duxit*
  (1021), **19** *ex qua* (1025), **20** *Post eam* (1027), **21** *Amauit* (1030), **22** *et ex ea* (1036; after
  *ginta:)* and wide space), **23** *Ac quos* (1039).
- **Ch. 12** (16, as KJV, divided otherwise at the end): **1** *SEd* (1047), **2** *anno* (1050; wide space), **3**
  ***expeditionem*** (1057, line start): **the *3* stands beside *expeditionem in Hierosolymitanos,*** (set a little
  low, but level with that line as the *5* is with *Et*), a line with no start but its first word; KJV 3 ("With twelve
  hundred chariots") begins at *cum mille ducentis* (row 1051 end), six lines above. Placed as the margin shows (like
  reader 03's 7:12 and 8:4); **please check**. **4** *ca-/ptisque* (1058; the *4* beside *qui a Ioua defecerant, fecit,
  ca-*, wide space before *ca-*; = KJV 4), **5** *Et* (1060), **6** *Tum* (1066), **7** *Quod quum* (1069), **8**
  *Verumtamen* (1076), **9** *Igitur pro-/fectus* (1079), **10** *pro quibus* (1083), **11** *quos quidem* (1087, line
  start), **12** *Igitur quum* (1090), **13** *Ita rex* (1095, line start), **14** *Sed ille* (1104), **15** *Ceterum*
  (1106), **16** *Fuit autem* (1110, line start).
  **For `versify`**: 1738 12:15 = KJV 15a, 12:16 = KJV 15b ("wars between Rehoboam and Jeroboam"); **KJV 12:16**
  (Rehoboam's death and burial, Abijah reigns) is 1738's **13:1**, after *CAPVT XIII.*
- **Ch. 13** (to v. 14): **1** *POstquam* (1113; = KJV 12:16 + 13:1), **2** *Regnauit* (1119, line start; = KJV 2a),
  **3** *Quum esset* (1121; = KJV 2b–3), **4** *surrexit* (1128; after the asterisk and a wide space), **5** *audite me*
  (1131; the line opens mid-word *rationem*, the start after the colon and wide space; = KJV 4b–5: col. 1's *Hoc vobis
  sciendum est* has no numeral), **6** *Sed exstitit* (1137, line start), **7** *qui,* (1143): the *7* stands beside
  *lomonis filium conspirarunt: qui,*; KJV 7 begins at *ad quem sese adgre-/gauerunt* (row 1140), but the numeral's
  line has its own start after the colon and wide space (the vote had `#5` there); placed at *qui*. **8** *Et nunc*
  (1146, line start), **9** *Et qui-/dem* (1151), **10** *At nos* (1159), **11** *suffitumque* (1165): the *11* beside
  *tinis et vespertinis, suffitumque*, which opens mid-word; KJV 11 begins at *et Iouæ solida sacrificia* (1163), but
  the numeral's line has a start after a comma and wide space; placed at *suffitumque*. **12** *Retinemus* (1171, line
  start; = KJV 11b "for we keep the charge"), **13** *Interea* (1181, indented), **14** *Itaque* (1185, line start).

## Letters lost in the gutter

None. 501 col. 0's margin numerals stand beside the gutter but are whole.

## Misprints and odd forms kept as printed

- **Row 1099 *Hierosololymis*** (12:13): printed so, with *lo* twice (checked at 4×); 1750 *Hierosolymis*. Kept.
- **Row 1144 *iuuenes*** (13:7, *quum iuuenes adhuc et imbellis esset animi*, of Rehoboam, singular): the *e* is clear
  at 4×; a misprint for *iuuenis* (1750 *iuuenis*). Kept.
- Row 1012 *israeliticis* (11:16) and 1100–1101 *is-/raeliticis* (12:13) lower case; 967 *iudæam*, 968
  *beniaminensemque* lower case: as printed. In 1012 a brown stain covers the *t* of *israeli[t]icis*; the word is
  plain on either side. Row 1004 *pomœriis*, 1136 *fœdere*, 1118 *cœpit* with *œ*. *Aegypti/Aegypto/Aethiopum*
  (1051, 1056, 1055, 1080) with *A* and *e* separate.
- 1738's forms (not misprints): 1021 *Solomonem*, 1029 *Attaim*, 1030 *Solomitham*, 1027 *Zahamum*, 989 *Adoræmam*,
  *Lachim*, 1121 *Vrielis*, *Gabaensem*, 1129 *Semaraimo*, 1016 *ad Iouæ Deo suo patrio sacrificandum*.
- Commas without a following space, kept: 910 *obsequens,benigne*, 932 *regem,quemadmodum*, 1053 *equitum,et*, 1121
  *filiam,Gabaensem*. Row 1082 *thesauros, aureosque*: a thin space after the comma (4×), written with its space.
- Tight settings given their space: 898 *niam ab eius*, 901 *se in*, 1007 *quod eos*, 1097 *vno et*, 1104 *Sed ille*
  (vote *Sedille*), 1156 *vt quiuis*, 1163 *qui opere*, 1167 *et aureum*.
- Spaces before stops dropped (e.g. 908 *responderetur ?*, 1123 *Ieroboamum :*, 1131 *habuit :*, 1149 *multitudo :*,
  1179 *Deo :*).
- **Stray marks, not written**: small hooks under letters on leaf 500 (902 *ille*, 929 *se*, 939 *vos*, 942 *Ioua*,
  934 *eis*), like a cedilla: show-through or paper marks, not accents (no such sorts elsewhere). Row 1135 a mid-line
  dot between *in* and *Israelitas*; row 1136 a raised dot after *dedisse*, row 1137 a raised tick after *Sed* (8×:
  neither is a letter, an apostrophe or the footnote's *d*; see below). Row 982 *destiterunt.*: the second *t* is
  blotted, no asterisk (the vote's `*`).
- Row 1147 *Dauidis* and 1176 *tubas*: the final *s* is a blot at the column edge; read as the word.
- Vote fixes worth noting: 953 *In eos autem Israelitas, qui Iudææ* (vote lost *eos autem* and *Iudææ*), 976
  *Iudæis tum Beniamitis, Iouæ no-* (vote *luaxatuni … Iouxn*), 973 *Ioua Semeiæ diuino,* (vote lost *Semeiæ
  diuino*), 1009 *sibique sacerdotes sacellanos, et sa-*, 1071 *Semeia est in*, 1099 *Hierosololymis*, 1113 *POstquam
  Roboamus*, 1121 *Vrielis* (vote *Vnciis*), 1144 *iuuenes*, 1171 *Retinemus enim nos* (vote lost *Retinemus*), 1179–1180
  *neque e-/nim vobis succedet.*, 907–908 *vt homini-/bus illis responderetur?* (vote split *v-/t ii lis* and read the
  *?* as `*`).

## Paragraph indents and drop capitals

Indented line: row **1181** (*Interea Ieroboamus circumduxe-*, 13:13). No others (all six columns checked at the left
edge). Drop capitals: row 966 *AT* (A over three lines), 1047 *SEd* (S over three lines), 1113 *POstquam* (P over
three lines).

## Footnotes

- **d)** `% d) inuiolabili.` Set at the foot of 502 under col. 0 (italic *d*, then *)*). **No call letter found in
  the text**: the note glosses ***salito*** (13:5, rows 1135–1136 *regnum in Israelitas sali-/to fœdere dedisse
  sempiternum*, "a covenant of salt"), in col. 1, so the row follows col. 1's last row, as 2 Kings' reader 01 placed
  its note *d)*. The raised dot after *dedisse* (1136) may be what is left of the call, but at 8× it is a plain dot;
  not written. **Please look** (row 1136).

## G./L./H. marks and asterisks

No *G.*, *L.*, *H.* marks. One asterisk with no footnote, taken out: row 1128 *egregio-/rum millia,) \* surrexit*
(13:3–4), after Castellio's numbers *quadraginta millibus … octoginta … millia* (40,000 and 80,000, where the Hebrew,
KJV and Vulgate have 400,000 and 800,000): it seems to mark his change of the numbers. 1750 has no asterisk.

## Rows lost, added, removed

- Removed (4): 965 (end of ch. 11's summary), 1170, 1172, 1175 (OCR splinters of the lines above and below).
- Added (4): `+ 500 1 900 % par-` (catchword), `+ 501 1 900 % tem-` (catchword), `+ 502 1 900 % d) inuiolabili.`
  (footnote), `+ 502 1 901 % derent,` (catchword).
- No text line lost; no line joined by the OCR. `\c 11`, `\c 12`, `\c 13` kept where the page's *CAPVT* stand.

## Wording doubts (1738 against 1750)

- 12:13 *Hierosololymis* (1738, misprint) – *Hierosolymis* (1750).
- 13:7 *quum iuuenes adhuc* (1738, misprint) – *quum iuuenis adhuc* (1750); also 1738 *qui, quum* – 1750 *qui quum*.
- 13:3 *Abias, directis in aciem* (1738) – *Abias directus in aciem* (1750 OCR; probably OCR noise).
- 12:5 *in Sesaci manum defero* (1738) – *in Sesaci manu defero* (1750 OCR). 12:6 *Iouam iure facere* – *Iouem*
  (1750 OCR). 12:12 *Iouæ in eum ira* – *Ioue* (1750 OCR).
- 13:4 *et omnes Israelitæ!* (1738) – *et omnes Israelitæ.* (1750).
- Punctuation only: 10:7 *At ille, repudiato* – *At ille; repudiato*; 10:8 *vt a iugo, eis a suo patre imposito,
  relaxaret* – no commas (1750); 10:16 *videntes, sibi* – *videntes sibi*; 11:4 *Ita illi, Iouæ obedientes,* – no
  commas; 12:2 *quinto Sesacus* – *quinto, Sesacus*; 12:13 *vt, anno* – *vt anno*; 12:6 *confiten-/tes.* – *tes:*.
- Otherwise spelling (1750 *ae*, *apparuerant*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 10:2b–13:14a read against the KJV. Castellio's renderings, not losses: 10:16 "to your tents" as *domum*;
11:15 "the high places … the devils" as *sacellanos … satyrorum*; 11:18 "Jerimoth the son of David" as *Ieremothi
filiam, Dauidis neptem*; 11:23 "he dealt wisely" not rendered, "desired many wives" as *ex illa, quam quæsiuerat,
vxorum multitudine*; 12:15 "concerning genealogies" as *nominatim*; 13:3 the armies as 40,000 and 80,000 (marked with
the asterisk, above); 13:7 "children of Belial" as *homines nequam et improbi*; 13:11 the lamps "to burn every
evening" as *singulis matutinis accendendas*. Every clause is present: 10:2–19 (the petition, the three days, both
counsels, the answer, the revolt, Adoram stoned, the flight), 11:1–23 (the muster, Shemaiah's word, the fifteen
cities, the stores and arms, the Levites' coming, the wives and sons), 12:1–16 (Shishak's army, Shemaiah's word, the
humbling, the gold shields and brass, the reign, the sources, the wars), 13:1–14a (Abijah's reign and mother, the
armies, the speech, the ambush). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **12:3 at *expeditionem*** (margin's line, the line start) rather than *cum mille ducentis* (KJV), row 1057.
- 10:8 at *quærens*, 10:15 at *Ita*, 10:18 at *Itaque*, 11:3 at *Iouæ nomine*, 13:7 at *qui*, 13:11 at
  *suffitumque*: the start within the numeral's line, after a stop and a wide space; the KJV's start differs at 10:18,
  13:7 and 13:11 (noted above for `versify`).
- Footnote *d)*: no call letter seen; placed after col. 1 by the word it glosses (*salito*).
- Row 927 *esse:* (colon, 4×, not a semicolon). Row 1099 *Hierosololymis* and 1144 *iuuenes*: printed so (4×).

## Summary

292 rows of the vote's range (894–1185) read; 4 removed (965, 1170, 1172, 1175); 4 added (catchwords *par-*,
*tem-*, *derent,*; footnote *d)*); 292 rows written (with the header, 293 lines); 216 rows changed from the vote.

---

# Reader 05: rows 1186–1469 (2 Chr 13:14 *derent* – 17:14 *militum trecen-*), leaves 503–505

Every row was read on the whole page images (`1738-page-0503/0504/0505.jpg`), each column cut into eight bands at
1.6× with ffmpeg, and at 3–8× (with contrast raised where needed) for doubtful letters, stops, specks and the margin
numerals; 505 col. 0's gutter margin was cut separately at 1.5× with raised contrast for the numeral fragments. The
vote's leaf/column/line labels match the pages line for line (line counts checked per column: 503 col. 0 = 27 + 18,
col. 1 = 46; 504 col. 0 = 50, col. 1 = 22 + 20; 505 col. 0 = 45, col. 1 = 51). 1750 (`sources/archive/1750/text.txt`
lines 61490–61900) was used only as a check on wording. Verse numbering continues from reader 04 (13:14 at *Itaque
quum respicientes Iudæi vi-*, row 1185).

## Leaves and what is on them

- **503** (p. 431, recto, running head *Cap. 13.14.*, not in the vote): col. 0 rows 1186–1212 (13:14 *derent* – 13:22
  *Addonis vatis.*), rule, *CAPVT XIIII.* and italic summary (*Asa Abiæ heres, pius, contra idola. Zara Aethiops contra
  Iudæos. Iudæorum victoria.*; not in the vote, nothing removed), rows 1214–1231 (14:1 – 14:6 *quietem dante.*); col. 1
  rows 1232–1277 (14:7 *Hanc ob rem* – 14:15 *petiuerunt.*), rule, *CAPVT XV.* and its two-line italic summary (*Ad Asam
  vates Azarias. Asæ religio pura. Mater impia. Sacella non sublata.*; not in the vote) at the column's foot. Foot:
  catchword *Tum* under col. 1, not in the vote → added `+ 503 1 900 % Tum` (after `\c 15`, as 2 Kings' reader 09 placed
  *Per* after `\c 20`). No signature seen.
- **504** (p. 432, verso, *Cap. 15.16.*): col. 0 rows 1279–1328 (15:1 *TVm* – 15:13 *siue ma-*), footnote *e)* at its
  foot; col. 1 rows 1329–1350 (15:13 *gnus* – 15:19 *tum.*), rule, *CAPVT XVI.* and five-line italic summary (*Basæ in
  Iudæam expeditio, Thesauri Hierosolymæ ad Benadadum. Vates Hananis ad Asam Iudææ regem. Regum liber Iudæorum, ac
  Israelitarum. Asæ mors et sepultura cum odoribus, et vnguentis.*; not in the vote), rows 1352–1371 (16:1 – 16:4 *et
  o-*). Foot: footnote `e) nefarios deos.` under col. 0 → added `+ 504 0 900 % e) nefarios deos.`; catchword *mnia*
  under col. 1 (leaf 505 begins *mnia Nephthalensium*) → added `+ 504 1 900 % mnia`. No signature (verso).
- **505** (p. 433, recto, *Cap. 16.17.*): col. 0 rows 1373–1417 (16:4 *mnia* – 16:14 *magna vi odorum.*), rule, *CAPVT
  XVII.* and four-line italic summary (*Asæ Iosaphatus heres. Huius pietas, felicitas a Ioua. Palæstini Iosaphati
  stipendiarii, et Arabes. Regis opes, tribuni militum.*; not in the vote); col. 1 rows 1419–1469 (17:1 *EI* – 17:14
  *militum trecen-*). Foot: signature *Ee* under col. 1's middle and catchword *ta* → added `+ 505 1 900 % Ee ta`.

**Chapter rows.** `\c 14` (row 1213), `\c 15` (1278), `\c 16` (1351), `\c 17` (1418) stand where the page's *CAPVT
XIIII./XV./XVI./XVII.* stand: all kept. `\c 15` is at the foot of 503 col. 1 (heading and summary only; the text of
ch. 15 begins at the top of 504 col. 0, row 1279 *TVm*). **Row removed (1)**: 1372 (`\,ay. iu.1/, JL. A £> E I\`), the
OCR's reading of 505's running head *Cap. 16.17. LIBER II.*

## Verse numbers

Margins: 503 col. 0 on the left, clear (15–22, 14:1–6); 503 col. 1 on the right, clear (7–15); 504 col. 0 on the left,
clear (15:1–13); 504 col. 1 on the right, clear (14–19, 16:1–4); **505 col. 0 on the left, in the gutter**: the
numerals for 16:5–14 are lost except slivers (see below); 505 col. 1 on the right, clear (17:1–14). No numeral
misprinted. The vote's numbers were wrong in ch. 13 (off by five), ch. 15 (mostly lost or read as text: `3 deferet`,
`4 fine lege`, `8 Hac`, `ll ptem`), ch. 16 (5–14 lost; stray `#4`, `#5`) and ch. 17 (off from 2 on); every `#N` placed
again.

- **Ch. 13** (to v. 22, as KJV, divided otherwise): **15** *quo Iudæorum* (1190, line start; = KJV 15b: KJV 15a "Then
  the men of Judah gave a shout" is *classicumque cecinere Iudæi* at the end of 1738's 14), **16** *fugati-/que*
  (1192): the *16* stands beside *raelitæ ab Abia et Iudæis, fugati-*, a line opening mid-word; its start is after the
  comma and a wide space (KJV 16 "And the children of Israel fled"); 1738's 16 runs on through *quinquaginta millibus
  electorum militum* (KJV 17). **17** *Ita tum* (1197): the *17* beside *millibus electorum militum. Ita*, start after the
  full stop and wide space; = KJV 18. **18** *Ieroboamumque* (1200; = KJV 19), **19** *nec* (1203; = KJV 20), **20**
  *Abias autem* (1206; the *20* beside *subactus interiit. Abias autem*; = KJV 21a), **21** *genuitque* (1208; = KJV
  21b), **22** *De* (1209; the *22* beside *et viginti, et filias sexdecim. De*; = KJV 22).
  **For `versify`**: 1738 13:14 = KJV 14 + 15a, 13:15 = KJV 15b, 13:16 = KJV 16–17, 13:17–19 = KJV 18–20, 13:20 = KJV
  21a, 13:21 = KJV 21b, 13:22 = KJV 22.
- **Ch. 14** (15, as KJV): **1** *POstquam* (1214), **2** *Hic Asa* (1219; wide space), **3** *pere-/grinas* (1220),
  **4** *Iu-/dæos* (1222; the line opens mid-word *tuas*, start after the colon), **5** *sacella* (1225; line opens
  *obire iussit:*, start after the colon and wide space), **6** *Construxit* (1228, line start), **7** *Hanc ob rem*
  (1232, line start), **8** *Habuit* (1241), **9** *Contra hos* (1247, indented), **10** *Qui quum* (1250; = KJV 9b
  "and came unto Mareshah" + 10), **11** *Iouam Deum* (1253; the *11* beside *apud Maresam, Iouam Deum*, wide space),
  **12** *Igitur* (1262), **13** *quos* (1264), **14** *omnesque* (1269), **15** *pecorumque* (1273). Every start after a
  stop and wide space on the numeral's line. **For `versify`**: 1738 14:9 = KJV 9a, 14:10 = KJV 9b–10; the rest = KJV.
- **Ch. 15** (19, as KJV, divided otherwise): **1** *TVm* (1279; = KJV 1–2a "And he went out to meet Asa, and said
  unto him"), **2** *audite me* (1282; the *2* beside *adlocutus: audite me*, after the colon and wide space), **3**
  *Equidem* (1287), **4** *sed* (1289; the *4* beside *sine lege fuerunt Israelitæ: sed*, after the colon and wide
  space; = KJV 4 "But when they"), **5** *Ac per* (1293), **6** *quod o-/mnes* (1295; the *6* beside *citroque
  commeabant: quod o-*; = KJV 5b "but great vexations" + 6), **7** *Vos igitur* (1300), **8** *Hac Obedi* (1303,
  indented), **9** *et omnes* (1311, line start), **10** *Igitur Hie-/rosolymam* (1317), **11** *immolarunt* (1320),
  **12** *Tum fœdus* (1323), **13** *ac quisquis* (1326), **14** *et* (1329; the *14* beside *gnus, siue vir, siue
  femina: et*; = KJV 14 + 15a "And all Judah rejoiced at the oath"), **15** *Nam toto* (1333; = KJV 15b), **16** *Quin
  etiam* (1337), **17** *Ac nisi* (1342), **18** *sui-/que* (1345), **19** *nec bellum* (1348).
  **For `versify`**: 1738 15:1 = KJV 1–2a, 15:2 = KJV 2b, 15:5 = KJV 5a, 15:6 = KJV 5b–6, 15:14 = KJV 14–15a, 15:15 =
  KJV 15b; the rest = KJV.
- **Ch. 16** (14, as KJV, divided otherwise at the end): **1** *ANno* (1352), **2** *Tum Asa* (1357), **3** *quum sit*
  (1362, line start), **4** *Tum Benada-/dus* (1367). On 505 col. 0 the margin is in the gutter; placed by the slivers,
  the sequence and the sense (each start after a stop and a wide space, or a line start): **5** *Qua re* (1374; a
  sliver of the *5*'s tail beside *laria.*), **6** *Tum Asa rex* (1376; sliver of the *6* beside *um omisit.*), **7**
  *Interea* (1381, line start; a sliver beside it), **8** *Annon* (1386; nothing visible), **9** *Nam* (1391; nothing
  visible), **10** *Hac* (1397; the right stroke of the *0* beside *cum bellis futura res est. Hac*), **11** *Ceterum*
  (1402, indented; sliver), **12** *Aegrotauit* (1405, line start; sliver), **13** *Concessit* (1409; sliver beside
  *dicos.*), **14** *positusque* (1413; a sliver beside *uidis exciderat: positusque in*, none beside the line above,
  *quadragesimo: et humatus est in*). The vote's `#4` at *vt eis fortitudinem* (1393) and `#5` at *præ iracundia*
  (1399) dropped: no start there. 1750 numbers the same places (5 *Qua re*, 6, 7 *Interea*, 8 *Annon*, 9 *Nam*, 10
  *Hac*, 11 *Ceterum*, 12, 13 *Concessit*, 14 beside *uidis exciderat: positusque*).
  **For `versify`**: 1738 16:13 = KJV 13 + 14a ("And they buried him … in the city of David", *et humatus est … exciderat*),
  16:14 = KJV 14b ("and laid him in the bed").
- **Ch. 17** (to v. 14, rejoining the KJV at 10): **1** *EI* (1419; = KJV 1a), **2** *qui victis* (1420; the *2* beside
  *tus eius filius, qui victis a*, after the comma and a wide space; = KJV 1b "and strengthened himself against Israel"
  + 2), **3** *Vsus est* (1425; = KJV 3–4), **4** *Itaque re-/gnum* (1431; = KJV 5a), **5** *multasque* (1434; = KJV 5b
  "and he had riches and honour" + 6), **6** *Anno autem* (1438; = KJV 7), **7** *et cum eis Leuitas* (1442; = KJV 8a),
  **8** *et cum eis Leuitis* (1446; = KJV 8b "and with them Elishama and Jehoram, priests" + 9a), **9** *qui omnia*
  (1450; = KJV 9b "and went about"), **10** *Itaque tantus* (1452), **11** *Nec solum* (1455), **12** *Ita quum* (1460),
  **13** *magnasque* (1463), **14** *Iu-/dæorum* (1467).
  **For `versify`**: 1738 17:1–9 as above; 17:10–14 = KJV.

## Letters lost in the gutter

None in the text. 505 col. 0's margin numerals (16:5–14) are lost in the gutter but for slivers (above); its text
lines are whole.

## Misprints and odd forms kept as printed

- **Row 1200 *Ieroboamumque*** (13:19): the *m* after *-mu-* is weakly inked; at 8× the stems read as *-amuunque*
  (four clear stems after *am*, the first arch of the *m* not printed). Written *Ieroboamumque*, as the vote and 1750
  have it; **please look** (leaf 503 col. 0, line 15).
- Row 1186 *prœlium* with *œ* (1750 *praelium*). Row 1233 *mœni-*, 1323/1363/1365 *fœdus* with *œ*.
- 1738's forms: 1202 *Iesanam*, 1252 *Sephatha*, 1250/1253 *Maresam*, 1265 *Gerara*, 1269 *Geraris*, 1313
  *Manassensi-/busque*, 1314 *Simeoniis*, 1371 *Abelmaimum*, 1373 *Nephthalensium*, 1380 *Masphamque*, 1381 *Hananis*,
  1387 *Libyum-/que*, 1440 *Benhailem*, 1441 *Nathanaelem* (no diaeresis; 1750 *Nathanaëlem*), 1444 *Semiramo-/thum*,
  1446 *Tobadoniam*, 1447 *Elisamam*, 1449 *Iouanæ*, 1359 *depromtum*, 1436 *sumsit*, 1208 *quatu-/ordecim*. Lower case
  1424 *ephraimiticis*, as printed. *Aethiops/Aethiopes/Aethiopum/Aegrotauit* (1248, 1262, 1387, 1405) with *A* and *e*
  separate.
- Commas without a following space, kept: 1258 *noster,qui*, 1260 *committe,Ioua*, 1276 *abigentes,Hierosolymam*, 1316
  *cientibus,quum*.
- Tight settings given their space: 1193 *et in*, 1249 *trecentis qua-*, 1272 *in quibus*, 1274 *tuguriis potiti* and
  *ouium et*, 1229 *in Iudæa*, 1305 *omneque nefas* (around the call letter), 1346 *et sua*.
- Spaces before stops dropped (e.g. 1186 *derent ,*, 1355 *muniebat :*, 1383 *adloquitur :*, 1389 *numerus ?*, 1407
  *morbo :*, 1411 *quadragesimo :*, 1457 *tributum :*, 1462 *phatus :*).
- **Stray marks, not written**: 1283 a hook under the *a* of *Beniamitæ* (like reader 04's hooks on leaf 500); 1297 a
  tick before *quum*; 1325 a dot over the *D* of *Deo*; 1375 a faint brown mark at hyphen height between *opus* and
  *su-* (a raised space, not a hyphen); 1384 a dot after *regi,*; 1406 a hairline after *regni* and 1410 a hairline
  across the *n* of *regni* (thin oblique strokes, not accents: both 4×); 1415 a speck after *ferto,*; 1439 a low
  stroke between *tertio* and *misit*; 1458 a dot over the *a* of *pendebant* (4×: a speck, not an accent); 1462 a
  speck over *Iudæa*.
- Row 1246 *bellicosi.*: a full stop with a faint hairline below (4×), not a comma; the next line is indented.
- Vote fixes worth noting: 1191 *cti* (vote `6ti`), 1258 *Deus noster,qui, te tuoque ni-* (vote lost *noster*), 1206
  *subactus interiit* (vote `fubacuis inceriit`), 1279–1282 the drop-capital lines (vote `1 r"T\Vm`, `-*-`, `a
  adlocutus`), 1292 *quæsiuissent* (vote `qusefiui«fart`), 1305 *omneque nefas* (vote `omneque < nefas`, the call), 1310
  *uæ vestibulo* (vote `use veftibulo`), 1311 *Iudæos* (vote `lud.tos`), 1337 *Maacham* (vote *Maacha*), 1339
  *fecerat:* (colon lost), 1346 *que patris et sua* (vote `patrisetfuadicata`), 1376 *um omisit* (vote `umomifit`),
  1408 *morbo* (vote `imorbo`), 1413–1414 (vote's `I` from the gutter slivers), 1433 *vectigal* (vote `ve<ftigal`).

## Paragraph indents and drop capitals

Indented lines: rows **1247** (*Contra hos expeditionem fecit*, 14:9), **1303** (*Hac Obedi vatis*, 15:8), **1402**
(*Ceterum de rebus Asæ*, 16:11). No others (all six columns checked at the left edge; 505 col. 1 re-cut from x = 730
since the page is skewed). Drop capitals: row 1214 *POstquam* (P over three lines), 1279 *TVm* (T over three lines),
1352 *ANno* (A over three lines), 1419 *EI* (E over three lines; the *I* is the second letter, as the vote has it).

## Footnotes

- **e)** `% e) nefarios deos.` at the foot of 504 col. 0 (italic *e*, then *)*). Its call, a small raised italic *e*,
  stands in row **1305** between *omneque* and ***nefas*** (15:8, *omneque nefas ex omnibus Iudææ … finibus … sustulit*,
  "the abominable idols"): taken out of the text row. In the note, the *e* of *nefarios* is thin (at 4× it reads
  almost *ncfarios*, the bar of the *e* not printed) and the *s* of *deos* is blotted; read *nefarios deos.* **Please
  look** if the letter matters.

## G./L./H. marks and asterisks

None. (13:17 *quinquaginta millibus* has no asterisk, though it reduces the number as 13:3 did; see the omission
check.)

## Rows lost, added, removed

- Removed (1): 1372 (505's running head).
- Added (4): `+ 503 1 900 % Tum` (catchword), `+ 504 0 900 % e) nefarios deos.` (footnote), `+ 504 1 900 % mnia`
  (catchword), `+ 505 1 900 % Ee ta` (signature and catchword).
- No text line lost; no line joined by the OCR. `\c 14`–`\c 17` kept where the page's *CAPVT* stand.

## Wording doubts (1738 against 1750)

- **15:11 *boues sexcentos*** (1738 and 1750 alike): 600 oxen, where the Hebrew, KJV/BSB ("seven hundred oxen") and
  Vulgate (*boves septingentos*) have 700. Both printings agree; not a reading error of mine. Kept; for the edited
  text's notes.
- 13:14 *et a fronte instare* (1738) – *et fronte insta-/re* (1750 OCR; probably OCR loss of *a*).
- 14:11 *Ioua, Deus noster,qui, te tuoque nixi nomine* (1738) – *Ioua Deus noster, qui te tuoque nixi nomine* (1750).
- 16:7 *quoniam tu Syriæ regi, non Iouæ Deo tuo, innixus es* (1738) – *quoniam tu, Syriae regi, …* (1750).
- Punctuation only: 13:14 *Iudæi:* – *Iudaei;*; 14:2 *Iouæ, Deo suo,* – *Iouae Deo suo*; 14:3 *perfregit;* –
  *perfregit:*; 14:4 *Iudæos Iouæ, patrio ipsorum Deo,* – no commas; 14:14 *perculsis, vicerunt* – no comma; 15:2
  *Beniamitæ. Ioua* – *Beniamitae, Ioua*; 15:9 *peregrinos ex* – *peregrinos, ex*, *viderent, ei Iouam, eius Deum,
  adesse* – no commas; 15:12 *vt Iouæ, maiorum suorum Deo,* – no commas; 16:2 *aurumque, ex* – no comma; 16:4 *dus, Asæ
  regi obtemperans,* – *dus Asae regi obtemperans,*; 16:5 *audita, Baasa* – no comma; 16:11 *ad exitum scriptum* – *ad
  exitum, scriptum*; 16:14 *feretro, aromatis* – no comma; 17:5 *animos, vt* – no comma.
- Otherwise spelling (1750 *ae* for *æ*, *v* for *u* at some line starts, *Nathanaëlem*, *Israëlitae*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 13:14b–17:14a read against the KJV. Castellio's renderings, not losses: 13:17 "five hundred thousand chosen
men" as *quinquaginta millibus electorum militum* (50,000; his reduction, as at 13:3, here without an asterisk); 14:1
"they buried him" as *sepultus est*; 14:3 "the high places" as *sacella*, "groves" as *lucos*; 14:13 "that they could
not recover themselves" as *ad internecionem cæsis*; 14:15 "the tents of cattle" as *pecorum … tuguriis*; 15:1 "the
Spirit of God came upon Azariah" as *diuini spiritus instinctu*; 15:8 "the abominable idols" as *nefas* (footnote
*nefarios deos*); 15:11 700 oxen as *sexcentos* (above); 15:16 "an idol in a grove" as *in luco Pana*; 16:4 "store
cities" as *oppida cellaria*; 16:12 "until his disease was exceeding great" as *vehementi morbo*; 17:1 "strengthened
himself against Israel" as *victis a se Israelitis*; 17:5 "presents" as *vectigal*; 17:6 "his heart was lifted up in
the ways of the LORD" as *tantos sibi in Iouæ præscripto sumsit animos*; 17:13 "much business" as *magnas facultates*.
Every clause is present: 13:14–22 (the cry, the shout, the rout, the slain, Judah's victory, the captured towns,
Jeroboam's end, Abijah's wives and children, Iddo), 14:1–15 (Asa's reign, the reforms, the fenced cities, the army,
Zerah, the prayer, the pursuit to Gerar, the spoil), 15:1–19 (Azariah's speech, the gathering, the sacrifices, the
covenant, the oath, Maachah, the high places, the dedicated things, no war), 16:1–14 (Baasha and Ramah, the league
with Ben-hadad, Geba and Mizpah, Hanani, the prison, the sources, the disease, the burial with spices), 17:1–14a
(Jehoshaphat's garrisons, his piety, the teachers, the Philistines' and Arabians' tribute, the castles, the muster).
No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **Row 1200 *Ieroboamumque***: one stroke short at 8× (above); written as the word.
- **Footnote e) *nefarios***: the *e* nearly a *c*; written *nefarios*.
- **16:5–14** placed by the gutter slivers and the sense (no numeral whole); 16:14 at *positusque* (sliver beside that
  line; 1750 agrees), not at the KJV's *et humatus*.
- 13:16 at *fugati-/que*, 13:17 at *Ita*, 13:20 at *Abias autem*, 15:2 at *audite*, 15:4 at *sed*, 15:6 at *quod*,
  17:2 at *qui victis*: the start within the numeral's line, after a stop and a wide space; the KJV's start differs at
  13:15–17, 15:2, 15:6, 15:15, 17:2 and 17:5–9 (noted above for `versify`).
- Row 1246 *bellicosi.* (stop, not comma); row 1222 *perfregit;* (semicolon, 4×); row 1426 *Ioua;* and 1434
  *penderet;* (semicolons).

## Summary

284 rows of the vote's range (1186–1469) read; 1 removed (1372); 4 added (catchwords *Tum*, *mnia*, *Ee ta*; footnote
*e)*); 287 rows written (with the header, 288 lines); 207 rows changed from the vote.

---

# Reader 06: rows 1470–1759 (2 Chr 17:14 *ta millia* – 20:17 *et Ioua vobis*), leaves 506–508

Every row was read on the whole page images (`1738-page-0506/0507/0508.jpg`), each column cut into nine bands at
1.5–1.6× with ffmpeg, and at 3–8× (contrast raised where needed) for doubtful letters, stops, specks and the margin
numerals; the gutter margins (506 col. 1, 507 col. 0, 508 col. 1) were cut separately with raised contrast. The vote's
leaf/column/line labels match the pages line for line (506 col. 0 = 15 + 30, col. 1 = 51; 507 col. 0 = 51, col. 1 =
15 + 31; 508 col. 0 = 20 + 22 (two summary lines removed), col. 1 = 50). 1750 (`sources/archive/1750/text.txt` lines
61900–62330) was used only as a check on wording and on the numbers the gutter took. Verse numbering continues from
reader 05 (17:14 at *Iu-/dæorum*, row 1467).

## Leaves and what is on them

- **506** (p. 434, verso, running head *Cap. 17.18.*, not in the vote): col. 0 rows 1470–1484 (17:14 *ta millia* –
  17:19 *munitis.*), rule, *CAPVT XVIII.* and three-line italic summary (*Iosaphatus Achabi adfinis. Vatis Michææ
  candor. Israelitæ pseudouates. Michææ vincula. Achabi mors.*; not in the vote, nothing removed), rows 1486–1515 (18:1
  – 18:6 *quod mihi faustum*); col. 1 rows 1516–1566 (18:6 *nihil* – 18:18 *sedentem Iouam,*). Foot: catchword
  *omni* under col. 1 → added `+ 506 1 900 % omni`. No signature (verso).
- **507** (p. 435, recto, *Cap. 18.19. LIBER II.*): col. 0 rows 1567–1617 (18:18 *omni cælesti* – 18:32 *ei suc-*);
  col. 1 rows 1618–1632 (18:32 *currit* – 18:37 *incolumis.*), rule, *CAPVT XIX.* and two-line italic summary (*Iehus
  vates contra Iosaphatum. Huius pietas.*; not in the vote), rows 1634–1664 (19:1 *EI* – 19:8 *ius et caussas*). Foot:
  signature *Ee 2* under col. 1's middle and catchword *pro-* → added `+ 507 1 900 % Ee 2 pro-`.
- **508** (p. 436, verso, *Cap. 19.20.*): col. 0 rows 1665–1684 (19:8 *procurarent* – 19:12 *bonis aderit.*), rule,
  *CAPVT XX.* and six-line italic summary (*In Iosaphatum Ammonitæ, Moabitæ et Idumæus. Ad Iouam Iosaphatus supplex.
  Iahazielis vaticinium de victoria pro Iudæis. Cantores in acie sacri. Hostes Iudæorum interfecti. Iosaphati classis
  naufraga.*: the vote kept its last two lines as rows 1686–1687, **removed**), rows 1688–1709 (20:1 *POstea* – 20:7
  *Nonne*), footnote *a)* at its foot → added `+ 508 0 900 % a) in religionis caussis.`; col. 1 rows 1710–1759 (20:7
  *tu, Deus noster* – 20:17 *et Ioua vobis*). Foot: catchword *ade-* → added `+ 508 1 900 % ade-`. No signature.

**Chapter rows.** `\c 18` (row 1485), `\c 19` (1633), `\c 20` (1685) stand where the page's *CAPVT XVIII./XIX./XX.*
stand: all kept.

## Verse numbers

Margins: 506 col. 0 on the left, clear (17:15–19, 18:1–6); **506 col. 1 on the right, in the fold**: numerals lost but
for slivers of a *1* beside five lines (below); **507 col. 0 on the left, in the gutter**: numerals cut to slivers on
507's own image, but legible on the strip of 507's margin that shows at the right edge of the 506 image (19, 20, 21,
22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32); 507 col. 1 on the right, clear (33–37, 19:1–8); 508 col. 0 on the left,
clear (19:9–12, 20:1–7); **508 col. 1 on the right, at the fold**: 8 and 9 whole, then only the *1* of 10–17. The
vote's numbers were wrong from 17:15 on (off by five in ch. 17; in ch. 18 the OCR read *4 Tum* and then restarted at
2; in ch. 20 the summary was numbered `#1`, and every number after was one too high); every `#N` placed again.

- **Ch. 17** (to v. 19, as KJV): **15** *Secundum eum* (1470; the *15* beside *ta millia. Secundum*, after the stop
  and wide space), **16** *Se-/cundum* (1472), **17** *Ex Beniamitis* (1476, line start), **18** *Secundum hunc* (1479),
  **19** *At-/que* (1481).
- **Ch. 18: 1738 numbers 37 verses, KJV 34 (and its 37 is KJV 19:1).** **1** *IGitur* (1486), **2** *et ad eum*
  (1489, line start), **3** *Cui Io-/saphatus* (1496; = KJV 3–4), **4** *Tum Israelitarum* (1502, indented; the *4*
  stands low, between this line and the next, which has no start; = KJV 5), **5** *Sed Iosa-/phatus* (1508; = KJV 6),
  **6** *Est adhuc* (1511; = KJV 7). On 506 col. 1 the numerals are in the fold; placed by the slivers, the sequence,
  the sense and 1750 (whose margins carry 7–18 at the same places): **7** *Tum rex* (1520, indented; = KJV 8), **8**
  *Sedebat* (1523; = KJV 9), **9** *Et Sedecias* (1529, line start; = KJV 10a), **10** *promittit Ioua* (1531; after the
  colon and a wide space, *bat:     promittit*; 1750's *10* stands beside its line *bat: promittit Ioua*; = KJV 10b
  "Thus saith the LORD"), **11** *Idemque* (1533), **12** *Ceterum* (1537), **13** *Sed Mi-/chæas* (1542), **14**
  *Deinde* (1546; sliver of a *1* beside *vbi ad*), **15** *Michæa, bellumne* (1548; sliver of a *1* beside *bellumne*;
  start after *interrogat:* and a wide space; 1750 has its *15* beside *rex eum sic interrogat: Michaea*; = KJV 14b
  "Micaiah, shall we go" + 15), **16** *Tum ille* (1555; sliver), **17** *Hic rex* (1560; sliver), **18** *Et Michæ-/as*
  (1564; sliver). 507 col. 0 (from the strip on the 506 image): **19** *ecquis* (1569), **20** *Atque aliis* (1571; =
  KJV 19b "And one spake saying after this manner" + 20), **21** *Ibo* (1575), **22** *Quamobrem* (1579; the *22* beside
  *atque ita facito. Quamobrem*), **23** *Hic Sede-/cias* (1582), **24** *Tum scies* (1587), **25** *At rex* (1589),
  **26** *Et regis mandato* (1593), **27** *Si quidem* (1596), **28** *Igitur profecti* (1600), **29** *monuit-/que*
  (1602; the *29* beside *motha Galaaditarum,   monuit-*), **30** *Impe-/rauerat* (1608), **31** *Igitur Iosaphatum*
  (1613; = KJV 31a), **32** *Sed quum exclamas-/set* (1616; = KJV 31b "but Jehoshaphat cried out"). 507 col. 1, clear:
  **33** *Vi-/dentes* (1618; = KJV 32), **34** *Sed sim-/pliciter* (1621; = KJV 33a), **35** *Tum ille* (1624; = KJV
  33b "therefore he said to his chariot man"), **36** *Atque eo die* (1627; = KJV 34), **37** *Io-/saphatus autem*
  (1630; the *37*'s 7 is damaged, read by sequence; = **KJV 19:1** "And Jehoshaphat … returned to his house in peace").
  **For `versify`**: 1738 18:1–2 = KJV 1–2, 18:3 = KJV 3–4, 18:4–8 = KJV 5–9, 18:9 = KJV 10a, 18:10 = KJV 10b, 18:11–14
  = KJV 11–14a (18:14 = KJV 14a "And when he was come to the king, the king said unto him"), 18:15 = KJV 14b–15,
  18:16–19 = KJV 16–19a, 18:20 = KJV 19b–20, 18:21–31 = KJV 21–31a, 18:32 = KJV 31b, 18:33 = KJV 32, 18:34 = KJV 33a,
  18:35 = KJV 33b, 18:36 = KJV 34, 18:37 = KJV 19:1.
- **Ch. 19: 1738 numbers 12 verses, KJV 11.** **1** *EI obuiam* (1634; = KJV 2a "And Jehu … went out to meet him, and
  said"), **2** *tene impio* (1636; the *2* beside *xit:    tene impio*, after the colon and wide space; = KJV 2b),
  **3** *sed exstiterunt* (1639, line start), **4** *Igitur Iosaphatus* (1643, indented), **5** *Et præsides* (1648),
  **6** *vi-/dete* (1650), **7** *Quamobrem* (1654), **8** *Quin etiam* (1659), **9** *sic vos* (1666; the *9* beside
  *hunc modum:    sic vos*), **10** *Omnibus in caussis* (1668), **11** *Præfuturus* (1677; = KJV 11a), **12** *et
  Zabadias* (1679; the *12* beside *re Iouana:    et Zabadias*; = KJV 11b "and Zebadiah … for all the king's matters"
  to the end). **For `versify`**: 1738 19:1 = KJV 2a, 19:2 = KJV 2b, 19:3–10 = KJV 3–10, 19:11 = KJV 11a, 19:12 = KJV
  11b.
- **Ch. 20** (to v. 17, as KJV): **1** *POstea* (1688), **2** *Quod vbi* (1690), **3** *ter-/ritus* (1695: **placed by
  sense; the margin *3* stands one line higher**, beside 1694 *easque iam ad Hasassonthamar,*, a line that opens a
  word but no clause: *ingentes … copias ad eum venire, easque iam … esse: territus*; KJV 2 ends "which is En-gedi", KJV
  3 "And Jehoshaphat feared" = *territus*. 1750 also sets its *3* beside *easque*. **Please confirm**), **4** *Quumque*
  (1698; the *4* stands a little low, between this line and the next), **5** *Iosaphatus stans* (1701), **6** *Ioua,
  Deus* (1705, indented), **7** *Nonne* (1709), **8** *qui, ea occupata* (1714, line start), **9** *eo consilio* (1715;
  the *9* beside *construxerunt,   eo*), **10** *Ecce nunc* (1722; *1* of the numeral visible), **11** *hi, inquam*
  (1727; *1* visible; after the parenthesis and a wide space), **12** *O Deus noster* (1731, line start; *1* visible),
  **13** *Hic vniuersis* (1738, indented; *1* visible), **14** *Iaha-/ziel* (1740; *1* visible), **15** *attendite*
  (1745; *1* visible; after the colon and a wide space), **16** *Cras* (1751, line start; *1* visible), **17** *Hic
  vestrum* (1754; *1* visible). 10–17 placed by the slivers, the sequence and the sense (each start after a stop and
  a wide space, or a line start).

## Letters lost in the gutter

507 col. 0: the gutter takes the first letter (or two) of rows 1582–1617; restored by the word and the sense (none in
doubt): 1582 *(t)ibique*, 1583 *(c)ias*, 1584 *(c)hææ*, 1585 *(n)am*, 1586 *(I)ouæ*, 1587 *(T)um* (half), 1588
*(t)e*, 1589 *(d)es*, 1590 *(p)rehendite*, 1591 *(q)ue*, 1592 *(b)anum*, 1593 *(d)ucite*, 1594 *(c)erem*, 1595
*(p)ane*, 1596 *(e)go*, 1597 *(s)aluus*, 1598 *(t)um*, 1599 *(A)tque*, 1600 *(I)gitur*, 1601 *(r)ex*, 1602 *(m)otha*,
1603 *(q)ue*, 1604 *(v)t*, 1605 *(t)aret*, 1606 *(t)um*, 1607 *(Is)raelitarum*, 1608 *(q)ue*, 1609 *(ra)uerat*, 1610
*(p)ibus*, 1611 *(n)e*, 1612 *(n)isi*, 1613 *(Ig)itur*, 1614 *(d)rigarii*, 1615 *(Is)raelitarum*, 1616
*(ve)rterunt*, 1617 *(se)t*. The margin numerals of 506 col. 1, 507 col. 0 and 508 col. 1 (above).

## Misprints and odd forms kept as printed

- Row 1507 ***adoriatur nam***: no stop in the wide space after *adoriatur* (8×, contrast raised: nothing); the
  sense wants one (1750 *adoriatur; nam*). Kept without; the *u* of *adoriatur* is broken.
- Row 1591 ***prætorem vr-/banum*** with lower-case *v* (4×; the vote and 1750 *Vr-*).
- Row 1587 ***Tum scies,(inquit Michæas,) quum***: *scies,(inquit* set with no space after the comma, kept; *,)quum*
  set tight, the space written.
- 1738's forms: 1473 *Zechris*, 1474 *dedititius*, 1517/1522 *Iemlæ*, 1529/1583 *Chanaanæ*, 1549 *Ramothis*, 1584
  *Michææ* (dative), 1592 *Ioam*, 1609 *Imperauerat* (vote `metat`), 1645 *Bersaba*, 1679 *Ismae-/lis* (*a* and *e*
  separate), 1694 ***Hasassonthamar*** (printed *Haſasſonthamar*), 1695 *Engadi*, 1740 *Iahaziel*, 1741 *Banaiæ*, 1742
  *Iehielis*, *Mathaniæ*, 1752 *Sisum*, 1754 *Ieruelis*, 1642 *adplicuisti*, 1534 *adgredere*, 1561 *adloquitur*, 1577
  *adspirabo*, 1653 *adfutu-/rus*. Lower case: 1569 *ecquis*, 1662 *israeliticarum*, 1680 *iudaicæ*, 1746
  *hierosolymitani* (but 1757 *Hierosolymi-/tani*). Capital after a colon: 1574 *Et Io-/ua*, 1575 *Ibo* (vote *ibo*).
  *œ*: 1604, 1608 *prœlium*, 1638 and 1675 *pœnas*, 1702 *cœtu*, 1744 *cœ-/tu*, 1755 *prœliari*. *Aegypto* (1725) with
  *A* and *e* separate.
- Row 1506 *necne*: a little extra space between *nec* and *ne* (half a word space); written as one word. The *?*
  after it is weakly printed (its top curve faint).
- Tight settings given their space: 1499 *atque tuis*, 1515 *propterea odi*, 1516 *sed semper*, 1618 *auertit ab eo*,
  1662 *ex israeliticarum*, 1683 *et Ioua*, 1719 *cuius nomen in hoc templo*, 1747 *et tu*.
- Spaces before stops dropped (e.g. 1471 *dux ,*, 1497 *respondit :*, 1506 *necne ?*, 1636 *xit :*, 1650 *præcepit :*,
  1704 *est :*).
- **Stray marks, not written**: 1482 a raised dot between *quidem* and *regi*; 1663 a brown smudge after *primariis,*
  (4×: a stain at hyphen height, not a stroke); 1707 a hairline over the *a* of *imperas* and a speck after its *s*
  (8×); 1712 a faint mark over the *a* of *amici*, and its last *i*'s dot looks pointed (6×: the letter is heavily
  inked; read as a plain *i*); 1755 a dot between *prœliari* and *non*.
- Row 1481 ***militum.***: after *militum* a very faint, nearly blind full stop at the baseline (8×, contrast raised: a
  pale dot where the stop belongs); written as a full stop, since the sentence ends there (*At-/que hi* follows after a
  wide space). 1750 has a comma. **Please look** (leaf 506 col. 0, line 15).
- Vote fixes worth noting: 1475 *erant militum ducenta* (vote `cr.int militumduccnta`), 1486–1488 the drop-capital
  lines (vote `"TGitur`, `I riamconkcutusIofj|)hatus`, `-*• finitatcm`), 1489 *et ad eum post* (vote `CUUl port`),
  1529–1530 (vote `HtSedeciasChanaanxrilius`, `fibiferrcacornuafecisfct`), 1549 *Ramothis* (vote `Remotius`), 1564–1565
  (vote `ergoaccipite louxfentetitiam`), 1583–1617 (the gutter debris), 1609 *rauerat* (vote `metat`), 1634 *EI* (vote
  `1^1`), 1655 *caute* (vote `came`), 1670 *deferentur* (vote `cieferentur`), 1672–1673 *de disciplina … de iure* (vote
  `dedifeiplina`, `deiurecontrouerfia`), 1677 *autem* (vote `aurent`), 1688–1690 the drop-capital lines, 1694
  *Hasassonthamar* (vote `Hafasfonthamar`), 1718 *fame* (vote `tame`), 1726 *siuisti* (vote `fnufti`), 1728 *hanc*
  (vote `bene`), 1740 *impuberibus, feminis* (vote `ubus, semini?`).

## Paragraph indents and drop capitals

Indented lines: rows **1502** (*Tum Israelitarum rex*, 18:4), **1520** (*Tum rex Israelitarum vocato*, 18:7), **1643**
(*Igitur Iosaphatus*, 19:4), **1705** (*Ioua, Deus maiorum*, 20:6), **1738** (*Hic vniuersis Iudæis*, 20:13). No
others (each column's left edge checked; 507 col. 0's left edge is in the gutter, but its cut lines all lose the same
width, *Igitur* at 1600 and 1613 only its *I* / *Ig*, so none is indented). Drop capitals: row 1486 *IGitur* (I over
three lines), 1634 *EI* (E over three lines; the *I* is the second letter), 1688 *POstea* (P over three lines).

## Footnotes

- **a)** `% a) in religionis caussis.` at the foot of 508 col. 0 (italic *a*, then *)*). Its call, a small raised
  italic *a*, stands in row **1678** after ***pontifex*** (19:11 *Amarias pontifex in omni re Iouana*, "in all matters
  of the LORD"): taken out of the text row. The letters restart at *a* here (reader 05's last was *e*).

## G./L./H. marks and asterisks

- Asterisk with no footnote, taken out: row 1689 *Idumæorum pars \* Iosaphato* (20:1; the Hebrew's "and with them
  some of the Ammonites/Meunites", rendered by conjecture *Idumæorum pars*). The vote's `*` at row 1705 (*\* Ioua*)
  is not on the page (4×; the line is only indented).
- No *G.*, *L.*, *H.* marks.

## Rows lost, added, removed

- Removed (2): 1686 (`#1 ludiforum interfcfii, lofnphati Classis`) and 1687 (`naitfraga.`), the last two lines of ch.
  20's italic summary (*Iudæorum interfecti. Iosaphati classis / naufraga.*).
- Added (4): `+ 506 1 900 % omni` (catchword), `+ 507 1 900 % Ee 2 pro-` (signature and catchword), `+ 508 0 900 % a)
  in religionis caussis.` (footnote), `+ 508 1 900 % ade-` (catchword).
- No text line lost; no line joined by the OCR. `\c 18`–`\c 20` kept where the page's *CAPVT* stand.

## Wording doubts (1738 against 1750)

- **18:34 *Sed sim-/pliciter iaculatus quidam*** (1738, clear on the page) – *Sed similiter iaculatus quidam* (1750 OCR
  `fimiliter`). 1738's *simpliciter* answers the Hebrew "at a venture" (KJV "drew a bow at a venture"); 1750's
  *similiter* looks like a later misprint, or its OCR's. Kept as 1738.
- 18:16 *palantes* (1738) – *balantes* (1750 OCR; likely OCR noise for *palantes*).
- 18:5 *adoriatur nam* (1738, no stop) – *adoriatur; nam* (1750).
- 17:19 *militum. At-/que* (1738, faint stop) – *militum, Atque* (1750).
- 20:1 1750's OCR shows no asterisk after *pars* (it may have lost it).
- Punctuation only: 18:6 *vnus homo, (inquit … Iosaphato,)* – no commas; 18:14 *an non?* – *annon ?*; 18:19 *vt,
  Ramotha* – *vt Ramotha*; 18:21 *succedet. I,* – *succedet, I,*; 19:6 *vi-/dete, quid agatis.* –
  *videte quid agatis,*; 19:7 *Iouam formidantes* – *Iouam, formidantes*; *Ioua, Deus noster, ab* – no commas; *muneribus
  alienus* – *muneribus, alienus*; 19:8 *habitantes Iouæ* – *habitantes, Iouae*; 19:9 *sic vos, Iouam reuerentes,* –
  *sic vos Iouam reuerentes,*; 19:4 *ad Iouam, maiorum ipsorum Deum,* – no commas; 20:2 *eorum, qui* – no comma;
  20:7 *Abrahami, amici tui, posteris* – *Abrahami amici tui posteris,*; 20:8 *qui, ea occupata,* – *qui ea occupata,*;
  20:9 *te, (cuius … est,)* – *te (cuius … est)*; 20:10 *siuisti, (nam* – *siuisti (nam*; 20:12 *incerti, quid agamus* –
  *incerti quid agamus*.
- Otherwise spelling (1750 *ae* for *æ*, *v* for *u* at some line starts, *applicuisti*, *Israëlitae*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 17:15–20:17 read against the KJV. Castellio's renderings, not losses: 17:16 "who willingly offered himself
unto the LORD" as *Iouæ dedititius*; 17:18 "ready prepared for the war" as *militum*; 18:2 "for the people that he had
with him" as *eius comitibus*; 18:9 "a void place" as *area*; 18:14 "and they shall be delivered into your hand" as
*dabitur vobis de eis victoria*; 18:23 "smote Micaiah upon the cheek" as *colaphum impingit*; 18:25 "the governor of the
city" as *prætorem vrbanum*; 18:26 "bread of affliction and … water of affliction" as *pane et aqua duriter pasci*;
18:29 "put thou on thy robes" as *ipsius regis Achabi vestitum indueret*; 18:30 "with small or great" as *ne quem
omnino … nisi*; 18:31 "they compassed about him to fight" as *in eum arma verterunt*; 19:2 "therefore is wrath upon thee
from before the LORD" as *Ergo istius rei Iouæ pœnas dares*; 19:3 "prepared thine heart to seek God" as *animum tuum ad
Dei studium adplicuisti*; 19:10 "between law and commandment, statutes and judgments" as *de lege, de disciplina, de
ritibus, de iure*, "and so wrath come upon you" as *ne et vos et vestri consanguinei pœnas luant*; 20:1 "with them other
beside the Ammonites" as *Idumæorum pars* (asterisk); 20:2 "from beyond the sea on this side Syria" as *eorum, qui trans
lacum incolerent, Syrorum*; 20:9 "the sword, judgment, or pestilence" as *vltore gladio, … peste*; 20:11 "which thou
hast given us to inherit" as *in quam tu nos immisisti*; 20:16 "the cliff of Ziz … the end of the brook, before the
wilderness of Jeruel" as *per cliuum Sisum … ad fluuii ripam e regione saltus Ieruelis*. Every clause is present:
17:15–19 (Jehohanan, Amasiah, Eliada, Jehozabad, the garrisons), 18:1–34 (the alliance, the feast, the 400 prophets,
Micaiah sent for, Zedekiah's horns, the messenger, Micaiah's vision and the lying spirit, the blow, the prison, the
disguise, the chariot captains, the arrow, Ahab's death), 19:1–11 (the return, Jehu's rebuke, the reform, the judges,
the court at Jerusalem, Amariah and Zebadiah), 20:1–17a (the invasion, the fast, the prayer, Jahaziel's oracle). No
clause the page has is missing from my reading.

## Uncertain readings and how settled

- **20:3 at *ter-/ritus*** (row 1695), though the margin *3* is one line higher beside *easque* (row 1694): want
  Claude's call (keep by sense, or follow the numeral to *easque*).
- **Row 1481 *militum.***: a nearly blind full stop (above).
- **18:7–18** (506 col. 1): numerals in the fold; placed by slivers (14–18), sense, the wide spaces at 10 *promittit*
  and 15 *Michæa*, and 1750's margins. 18:10 at *promittit* and 18:15 at *Michæa* are where 1738 departs from the KJV.
- **18:19–32** (507 col. 0): numerals read on the facing strip of the 506 image, each beside the expected line.
- **18:37 = KJV 19:1** and **19:12 = KJV 19:11b**: 1738's numerals are clear (37 damaged, by sequence; 12 clear).
- 20:10–17 placed by the *1* slivers and the sense.

## Summary

290 rows of the vote's range (1470–1759) read; 2 removed (1686, 1687: summary lines); 4 added (catchwords *omni*,
*Ee 2 pro-*, *ade-*; footnote *a)*); 292 rows written (with the header, 293 lines); 226 rows changed from the vote.

---

# Reader 07: rows 1760–2049 (2 Chr 20:18 *aderit. Tum Iosaphatus* – 23:11 *regem / creant*), leaves 509–511

Every row was read on the whole page images (`1738-page-0509/0510/0511.jpg`), each column cut into seven-line strips
at 1.65× with ffmpeg, and at 5–12× (contrast raised where needed) for doubtful letters, stops and margin numerals.
The vote's leaf/column/line labels match the pages line for line, except for the first line of leaf 509, which the
vote lost (below). 1750 (`sources/archive/1750/text.txt` lines 62345–62860) was used only as a check on wording and
on the numbers the gutter took. Verse numbering continues from reader 06 (20:17 *Hic vestrum*, row 1754).

## Leaves and what is on them

- **509** (p. 437, recto, running head *Cap. 20. 21. LIBER II.*, not in the vote): col. 0: **the first line, *aderit.
  Tum Iosaphatus submi-*, is missing from the vote** (its rows run from line 3) → added `+ 509 0 900` as the column's
  first row; then rows 1760–1809 (20:18 *-sit ad terram* – 20:27 *ab ipsorum*). Col. 1 rows 1810–1846 (20:27
  *hostibus dedisset* – 20:37 *nequiuisse.*), rule, *CAPVT XXI.* and six-line italic summary (*Iosaphati mors. Ioramus
  heres in regno. Huius in fratres crudelitas. Impietas. Idumæorum a Iudæis defectio. Eliæ vatis ad Ioramum litteræ
  minaces. Iorami tormina, mors, neglectus rogus, nomen inuisum.*; not in the vote, nothing removed), rows 1848–1853
  (21:1 *POstquam* – 21:2 *Azariam,*). Foot: signature *Ee 3* and catchword *Iehie-* → added `+ 509 1 900 % Ee 3 Iehie-`.
- **510** (p. 438, verso, *Cap. 21. 22.*): col. 0 rows 1854–1904 (21:2 *Iehielem* – 21:13 *non modo*); col. 1 rows
  1905–1935 (21:13 *Iudæos et Hierosolymitanos* – 21:22 *pultus est.*), rule, *CAPVT XXII.* and four-line italic
  summary (*Ochozias Iorami heres Hierosolymæ. Huius impietas. Ochoziæ mater. Athalia sæua in regiam stirpem. Ioas
  subreptus ex cæde.*: the vote kept its last two lines as rows 1937–1938, **removed**), rows 1939–1952 (22:1 *PRo eo*
  – 22:3 *Achabicorum ex-*). Foot: catchword *em-* → added `+ 510 1 900 % em-`. No signature (verso).
- **511** (p. 439, recto): col. 0 rows 1953–1997 (22:3 *emplo offendit* – 22:12 *di subduxit.*), rule, *CAPVT XXIII.*
  and three-line italic summary (*Ioas Iudææ rex. Sæua mors Athaliæ extra fanum. Idolorum destructio. Pax. Athalia
  trucidata.*; not in the vote) at the column's foot; col. 1 rows 1999–2048 (23:1 *POstquam* – 23:11 *regem*). Foot:
  the vote's row 2049 (`Ee 4 creem`) is the signature and catchword: kept as `% Ee 4 creant`.

**Chapter rows.** `\c 21` (row 1847), `\c 22` (1936) and `\c 23` (1998) stand where the page's *CAPVT XXI./XXII./XXIII.*
stand: all kept (*CAPVT XXIII.* is at the foot of 511 col. 0, the chapter's text heads col. 1).

## Verse numbers

Margins: **509 col. 0 on the left, in the gutter**: the numerals cut to their last figure (8, 9, o, 1, 2, 3, 4, 5, 6,
7 = 18–27), each beside the expected line; 509 col. 1 on the right, clear (28–37, 21:1–2); 510 col. 0 on the left,
clear (21:3–13); **510 col. 1 on the right, at the fold**: 14–17 clear, 18–22 partly cut (*1*, *1ç*, *2c*, *21*,
*2:*), 22:1–3 clear; **511 col. 0 on the left, in the gutter**: 4–9 whole, then only the last figure of 10, 11, 12
(*o*, *1*, *2*); 511 col. 1 on the right, clear (23:1–11). The vote's numbers were wrong from 20:18 on (one too low in
ch. 20, from v. 7 in ch. 21, and ch. 22 numbered from its summary); every `#N` placed again.

- **Ch. 20** (to v. 37, as KJV): **18** *Tum Iosaphatus* (added row, after *aderit.* and a wide space), **19** *Et
  Leuitæ* (1763), **20** *Mane vbi* (1766), **21** *Deinde* (1774), **22** *Atque* (1779), **23** *Nam adorti* (1784),
  **24** *Et Iu-/dæi* (1788), **25** *Tum Iosaphatus* (1793), **26** *consumtisque* (1799: after *diripiunt:* and a
  wide space; = KJV 25b "and they were three days in gathering" + 26), **27** *Deinde* (1806, line start), **28**
  *peruenerunt-/que* (1810), **29** *Ita* (1813), **30** *otiumque* (1817, line start), **31** *Regnauit* (1819), **32**
  *Asæ* (1824), **33** *Tantum* (1826), **34** *Reli-/qua* (1829), **35** *Postea* (1834, indented), **36** *in qua*
  (1837, line start), **37** *Sed Eliezer* (1841, line start). For `versify`: 1738 20:25 = KJV 25a, 20:26 = KJV
  25b–26; the rest as KJV.
- **Ch. 21: 1738 numbers 22 verses, KJV 20.** **1** *POstquam* (1848), **2** *qui fratres* (1852), **3** *quibus
  pater* (1857), **4** *Sed Ioramus* (1861), **5** *Annum* (1865), **6** *Regum* (1869, line start), **7** *neque
  tamen* (1872), **8** *Huius Iorami* (1879, indented), **9** *Quumque* (1882), **10** *tamen durat* (1887; = KJV 10a),
  **11** *Atque eo quidem* (1889; = KJV 10b "The same time also did Libnah revolt" + 11 "Moreover he made high
  places"), **12** *Itaque venerunt* (1898, indented), **13** *sed israelitico-/rum* (1903), **14** *scito* (1909),
  **15** *et tu* (1912, line start), **16** *Igitur* (1915, indented), **17** *qui, facta* (1918, line start), **18**
  *Post hæc* (1923, line start; = KJV 18–19a), **19** *neque ei fecere* (1928; = KJV 19b "And his people made no
  burning"), **20** *Regnum iniit* (1930; = KJV 20a), **21** *discessit* (1932; = KJV 20b "and departed without being
  desired"), **22** *et in vrbe Dauidis* (1933; = KJV 20c "Howbeit they buried him"). For `versify`: 1738 21:1–9 = KJV
  1–9, 21:10 = KJV 10a, 21:11 = KJV 10b–11, 21:12–17 = KJV 12–17, 21:18 = KJV 18–19a, 21:19 = KJV 19b, 21:20 = KJV
  20a, 21:21 = KJV 20b, 21:22 = KJV 20c.
- **Ch. 22: 12 verses, as KJV, divided otherwise.** **1** *PRo eo* (1939), **2** *Igitur Iudææ* (1944), **3** *Hic
  quoque* (1950, line start; = KJV 3–4), **4** *Nam eorum* (1955; = KJV 5), **5** *Vbi quum* (1960; = KJV 6a), **6**
  *descendit* (1965; = KJV 6b "And Azariah … went down to see Jehoram"), **7** *Quæ quidem* (1967; = KJV 7a), **8**
  *Quum enim* (1970; = KJV 7b "for when he was come, he went out with Jehoram against Jehu"), **9** *Iehus, dum*
  (1974; = KJV 8–9a, *conquisiuit Ochoziam* "And he sought Ahaziah" ends it), **10** *qui Samariæ* (1979, line start;
  only *o* of the numeral; = KJV 9b), **11** *Quum autem* (1984; only *1*; = KJV 9c "So the house of Ahaziah had no
  power" + 10), **12** *Sed Iosaba* (1990; only *2*; = KJV 11). KJV 22:12 ("And he was with them hid in the house of
  God six years") is 1738's 23:1a. For `versify`: 1738 22:1–2 = KJV 1–2, 22:3 = KJV 3–4, 22:4 = KJV 5, 22:5 = KJV 6a,
  22:6 = KJV 6b, 22:7 = KJV 7a, 22:8 = KJV 7b, 22:9 = KJV 8–9a, 22:10 = KJV 9b, 22:11 = KJV 9c–10, 22:12 = KJV 11.
- **Ch. 23** (to v. 11): **1** *POstquam* (1999; = KJV 22:12 + 23:1), **2** *qui ex com-/posito* (2006), **3** *Et
  quum* (2011; = KJV 3a), **4** *ecce regis* (2013, after the colon and a wide space; = KJV 3b "Behold, the king's
  son shall reign"), **5** *Hoc ergo* (2016; = KJV 4–5a), **6** *reliquum omne vulgus* (2021; = KJV 5b–6), **7**
  *Leuitæ autem* (2028), **8** *Hæc omnia* (2033, line start), **9** *Tum* (2039), **10** *armatisque* (2043, line
  start), **11** *produ-/cunt* (2046). For `versify`: 1738 23:1 = KJV 22:12–23:1, 23:3 = KJV 3a, 23:4 = KJV 3b, 23:5 =
  KJV 4–5a, 23:6 = KJV 5b–6, 23:7–11 = KJV 7–11.

## Letters lost in the gutter

No text letters lost. The margin numerals of 509 col. 0, 510 col. 1 and 511 col. 0 (above).

## Misprints and odd forms kept as printed

- Row 1926 ***biennnii*** (three *n*; 5×, clear): a misprint for *biennii* (1750 *biennii*). Kept.
- Row 1892 ***Jouam*** with a *J* (descender clear at 7×), not *I*.
- Commas set without a following space, kept: 1849 *Iosaphatus,et*, 1956 *secutus,profectus*.
- Commas where the sense has a sentence end (each zoomed 7–8×, a tail visible): 1766 *erexerunt,* (1750 the same),
  1779 *est,* (1750 *est.*), 1826 *obtemperaret,* (1750 *obtemperaret.*), 1829 *adplicauerat,* (1750 *applicauerat.*).
  The next word in each has a capital after a wide space (*Mane*, *Atque*, *Tantum*, *Reliqua*).
- Row 2011 *nerunt.*: a small round stop, no tail (10×, contrast raised): full stop (1750 full stop).
- Row 2042 *pontifex;*: semicolon (the lower mark has a tail at 8×; vote and 1750 colon).
- Row 2038 *erat:*: colon (9×; vote semicolon).
- Row 2041 *Dauidis,*: a faint comma after a space (vote `.`).
- Lower case as printed: 1768 *thecuanam*, 1770 *audite*, 1778 *celebrate*, 1900 *sic dicit*, 1903 *israelitico-/rum*,
  1906 *achabicæ*, 1989 *iudaicæ*, 2009 *israeliticarum*, 2013 *ecce*. 1952 *Achabicorum* with a capital.
- 1738's forms: 1763 *Cahathinis*, 1782 *Seirios*, 1784 *Seiris*, 1787 *Seiriis*, 1799 *consumtisque*, 1823 *Azuba*,
  1824 *Silechis*, *Asæ*, 1840 *Asiongaber*, 1841 *Dodauæ*, *Maresa-/nus*, 1856 and 1902 *Iudææ*, 1857 *regis*, 1876
  *ei eiusque*, 1890 *Lebna*, 1922 *Io-/achazo*, 1930 *iniit*, 1971 *Namsis*, 1986 *vendicaret*, 1990 *Iosaba*, 1994
  *subripuit* (1750 *surripuit*), 2002 *sumto*, 2006 *Elisaphatum Zechris*, 2005 *Maaseiam*, 2007 *obiuerunt*, 2039
  *exauctorauerat*; *adplicauerat* (1829, 1984), *adspectu* (1791), *adficiat* (1911), *adfecit* (1924), *adsumunt*
  (2036), *adstante* (1768). *œ*: 1874 and 2012 *fœdus*, 1867 *cœpit*, 1964 *prœlio*, 1975 *pœnas*, 2011 *cœtus*; but
  1837 *coeunda* with plain *oe*. *Aethiopibus* (1917) with *A* and *e* separate. 1834 *coiit* (the second *i*
  damaged).
- Tight settings given their space: 1784 *Nam adorti*, 1785 *tis incolas*, 1794 *et eius*, 1795 *et ibi*, 1801 *erat
  prædæ*, *die quarto*, 1802 *uenerunt in*, 1820 *phatus in*, 1838 *inter eos*, 1839 *dum in*, 1908 *te meliores*,
  1920 *tas facultates*, *etiam eius*, 1922 *natu minimo*, 1940 *Hierosolymitanis Ochozias*, 2008 *gregatis ex*.
  **Row 1995 *in cubi-*** (*in cubiculi conclaui*) is set *incubi-* with no space (6×); written as two words, as
  the brief asks.
- Spaces before stops dropped (e.g. 1770 *adhortante :*, 1857 *regis :*, 1887 *deuicisset :*, 1899 *verba :*).
- Vote fixes worth noting: 1763 *Cahathinis* (vote `Cahaf hinis`), 1782 *Seirios* (vote `Scinos`), 1787 *Seiriis*
  (vote `Scinis`), 1817–1819 *Io-/saphatus* (vote lost *saphatus*), 1824 *mo-/res*, 1826 *Tantum* (vote `Tentu`),
  1835–1836 *Israelita-/rum rege* (the vote lost *Israelitarum*), 1848–1849 the drop-capital lines, 1854–1857 the
  line starts the vote cut, 1922 *eius* (vote `cius`), 1937–1940 (the vote lost *Hierosolymitanis*), 1999–2005 the
  drop-capital and gutter-end lines (vote `septi / me`, `centu / noues`, `Azenam`), 2049 *creant* (vote `creem`).

## Paragraph indents and drop capitals

Indented lines: rows **1834** (*Postea coiit Iosaphatus*, 20:35), **1879** (*Huius Iorami temporibus*, 21:8), **1898**
(*Itaque venerunt*, 21:12), **1915** (*Igitur excitauit Ioua*, 21:16). No others (each column's left edge checked;
509 col. 0's edge is clear of the gutter). Drop capitals: row 1848 *POstquam* (P over three lines), 1939 *PRo* (P
over three lines), 1999 *POstquam* (P over three lines).

## Footnotes

None on these leaves.

## G./L./H. marks and asterisks

- Asterisks with no footnote, taken out: row 1857 *regis: \* quibus* (21:3); row 1967 *Ochozi-/as \* Iorami filius*
  (22:6, where the Hebrew has "Azariah"; Castellio writes *Ochozias*). The vote's `*` at 1963 (*Syri.\**) is a
  damaged *æ* (*Syriæ*, 7×), not an asterisk.
- No *G.*, *L.*, *H.* marks.

## Rows lost, added, removed

- Added (3): `+ 509 0 900 aderit. #18 Tum Iosaphatus submi-` (509 col. 0's first line, lost by the OCR; it carries the
  end of 20:17 and the start of 20:18; reader 06's catchword *ade-* leads into it), `+ 509 1 900 % Ee 3 Iehie-`
  (signature and catchword), `+ 510 1 900 % em-` (catchword).
- Removed (2): 1937 (`#1 ftua in regiam stirpem. Ioas /uOreptin`) and 1938 (`ex caede.`), the last two lines of ch.
  22's italic summary.
- Row 2049 (`Ee 4 creem`) kept as the `%` row `Ee 4 creant`.
- No line joined by the OCR.

## Wording doubts (1738 against 1750)

- 22:12 ***subripuit*** (1738, clear) – *surripuit* (1750 OCR `furripuit`). Spelling of the same word; kept as 1738.
- 21:18 ***biennnii*** (1738 misprint) – *biennii* (1750).
- 22:9 *nactus peremisset* (1738) – 1750 OCR `natus` (noise).
- 20:22 *est,* / 21:32 *obtemperaret,* / 21:33 *adplicauerat,* – 1750 full stops (above).
- 23:9 *pontifex;* – 1750 *pontifex:*. 23:7 *ita vt, qui* – 1750 *ita vt qui*.
- 1750 shows no asterisks at 21:3 and 22:6 (its OCR may have lost them).
- Punctuation only: 20:20 *Iouam, Israelitarum Deum, ingenti* – no commas; *audite me, Iudæi* – no comma; 20:26
  *diebus, (tanta erat prædæ copia,)* – *diebus(tanta erat prædæ copia)*; 21:7 *exemplo, (nam … matrimonio,)* – no
  commas; 21:8 *Idumæi, rebellione* – no comma; 22:3 *(quippe … consultrice,)* – no comma; 22:12 *filium, (cuius …
  erat,)* – *filium (cuius … erat)*; 23:2 *et, congregatis* – *et congregatis*. Otherwise spelling (1750 *ae*, *v* for
  *u*, *applicauerat*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 20:18–23:11a read against the KJV. Castellio's renderings, not losses: 20:21 "praise the beauty of
holiness" as *laudes cum sacra maiestate … dicerent*; 20:22 "the LORD set ambushments" as *conuertit insidias Ioua*;
20:26 "the valley of Berachah" as *vallem gratiarum actionis*; 20:36 "to go to Tarshish" as *ad eundum in Ciliciam*;
21:7 "a light to him and to his sons" as *successionem … sempiternam*; 21:11 "caused … to commit fornication, and
compelled Judah thereto" as *ad impudicum deorum cultum adduxerat, Iudæosque labefactauerat*; 21:19 "made no
burning for him" as *neque ei fecere sui rogum*; 22:6 "Azariah" as *Ochozias* with an asterisk; 23:4 "porters of the
doors" as *liminum ianitores*; 23:9 "spears, and bucklers, and shields" as *hastas clipeosque et pharetras*; 23:11
"the testimony" as *oraculum*. Every clause is present: 20:18–37 (the worship, the march to Tekoa, the singers, the
ambush, the spoil, Berachah, the return, the peace, Jehoshaphat's reign and summary, the ships and Eliezer's
prophecy), 21:1–20 (Jehoram's brothers and their gifts, the murders, his age and reign, Edom and Libnah, the high
places, Elijah's letter, the Philistines and Arabians, Jehoahaz spared, the disease, the burial), 22:1–12 (Ahaziah's
accession at 42, his counsellors, the war at Ramoth, the visit to Jezreel, Jehu's slaughter, Ahaziah's death and
burial, Athaliah, Jehoshabeath), 23:1–11a (the five captains, the covenant, the three thirds, the Levites' guard, the
weapons of David, the coronation). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **The commas at sentence ends** (1766, 1779, 1826, 1829): each has a tail at 7–8×; kept as commas. Worth a look
  (leaf 509 col. 0 lines 9 and 22; col. 1 lines 69 and 72).
- **Row 2042 *pontifex;*** (semicolon, the vote and 1750 a colon) and **row 2011 *nerunt.*** (a tailless dot): leaf 511
  col. 1 lines 62 and 93.
- **Row 1995 *in cubi-*** set as one word on the page; written with the space.
- Ch. 21 numerals 18–22 (510 col. 1) partly in the fold, read by their visible figures and the sequence.

## Summary

290 rows of the vote's range (1760–2049) read; 2 removed (1937, 1938: summary lines); 3 added (509 col. 0's lost first
line; catchwords *Ee 3 Iehie-*, *em-*); 291 rows written (with the header, 292 lines); 224 rows changed from the vote.

---

# Reader 08: rows 2050–2345 (2 Chr 23:11 *creant et vngunt* – 25:27 *Amasias, fa-*), leaves 512–514

Every row was read on the whole page images (`1738-page-0512/0513/0514.jpg`), each column cut into ten-line bands at
1.4× with ffmpeg, the gutter strip of 513 col. 0 at 1.5× with contrast raised, and the doubtful letters and stops at
3×. The vote's leaf/column/line labels match the pages line for line (no line lost or joined). 1750
(`sources/archive/1750/text.txt` lines 62880–63300, which keeps 1738's line breaks on 513 col. 0 and close to them
elsewhere) was used only as a check on wording and on the numbers the gutter took. Verse numbering continues from
reader 07 (23:11 *produ-/cunt*, row 2046).

## Leaves and what is on them

- **512** (p. 440, verso, running head *PARALIPOMENON Cap. 23. 24.*, not in the vote): col. 0 rows 2050–2097 (23:11
  *creant* – 23:21 *trucidata.*), rule, **CAPVT XXIIII.** and the first line of its italic summary at the column's
  foot; col. 1: the summary's last five lines, then rows 2104–2149 (24:1 *AGebat* – 24:11 *ita quo-*). Foot: catchword
  *tidie* → added `+ 512 1 900 % tidie`. No signature (verso).
- **513** (p. 441, recto, *Cap. 24. 25. LIBER II.*): col. 0 rows 2150–2200 (24:11 *tidie facientes* – 24:22
  *Animaduertet*); col. 1 rows 2201–2227 (24:22 *Ioua et vlciscetur* – 24:27 *libri regum.*), rule, *CAPVT XXV.* (row
  2228 `\c 25`) and six-line italic summary (*Iudææ rex Amasias, eius pietas non sincera, facta cædes in patris
  percussores. Census populorum. Victoria in Idumæos. Amasiæ idololatria. Vatis in istum minæ. Amasias in Ioam. Huius
  victoria. Amasiæ nex a coniuratis.*; not in the vote, nothing removed), rows 2229–2243 (25:1 *EI* – 25:5 *Hic
  Amasias,*). Foot: signature *Ee 5* and catchword *con-* → added `+ 513 1 900 % Ee 5 con-`.
- **514** (p. 442, verso, *Cap. 25.*): col. 0 rows 2244–2294 (25:5 *conuocatos* – 25:16 *Hæc dicen-*); col. 1 rows
  2296–2345 (25:16 *tem interpellans* – 25:27 *Amasias, fa-*). Foot: catchword *cta* (the *ct* ligature written out)
  → added `+ 514 1 900 % cta`. No signature.

**Chapter rows.** The vote had **no `\c 24`**: the page's *CAPVT XXIIII.* stands at the foot of 512 col. 0 after
*trucidata.* (23:21), its summary running on into col. 1 (*Instauratio fani per Ioam. Honorarium in arcam nouam.
Pecuniarum vis magna pro fano. Ioiadæ pontificis mors. Ioæ impietas noua. Zachariæ lapidatio in fano. Syrorum
victoria in Iudæos. Vrbs capta. Ioæ infelix mors.*), and ch. 24's text heads col. 1 under it. Added
`+ 512 0 51 \c 24` (line 51 = the heading's place, between the last text line 50 and the summary's first line 52),
and **removed the six summary rows 2098–2103** (`2\1nurAtio finiper Itsm. …` to `capta. lot infelix mors.`). The vote's
`\c 25` (row 2228, 513 col. 1 line 81) stands where *CAPVT XXV.* stands: kept.

## Verse numbers

Margins: 512 col. 0 on the left, clear (23:12–21); 512 col. 1 on the right, clear (24:1–11; *10* printed as *1c*, the
0 damaged); **513 col. 0 on the left, in the gutter: every numeral lost** (24:12–22); only specks of the last figure
stand beside rows 2161 (14), 2186 (20), 2193 (21) and 2199 (22); 513 col. 1 on the right, clear (23–27; 25:1–5); 514
col. 0 on the left, clear (25:6–15); **514 col. 1 on the right, at the fold**: 16–20 cut to their first figure (*1*,
*1*, *1;*, *1(*, *2c*), 21–27 whole. The vote's numbers for ch. 24 ran on from ch. 23 (16–28) and were off in ch. 25;
every `#N` placed again.

- **Ch. 23** (12–21, as KJV, divided otherwise at 20): **12** *Hic Athalia* (2052, indented), **13** *et regem
  conspicata* (2055, after the colon and a wide space), **14** *At Ioiada* (2063), **15** *Illi, in-/iectis* (2069),
  **16** *Tum Ioiada* (2073, indented), **17** *Dein-/de vniuersi* (2075), **18** *De-/inde Ioiada* (2079), **19**
  *Postea collocatis* (2086), **20** *regem de templo* (2091: the numeral stands beside *que incolis, regem*, with a
  wide space after *incolis,*; = KJV 20b "and brought down the king"), **21** *et omnes lætantur* (2095, line start).
  For `versify`: 1738 23:19 = KJV 19–20a, 23:20 = KJV 20b; the rest as KJV.
- **Ch. 24** (27 verses, as KJV): **1** *AGebat* (2104), **2** *Is Ioas* (2108), **3** *Ioiada ei* (2110, line start),
  **4** *Postea* (2112), **5** *congregauit* (2114, line start), **6** *Sed quum* (2120), **7** *Nam impiæ* (2128, line
  start), **8** *Itaque ius-/sit* (2131), **9** *Deinde per* (2134, line start), **10** *Itaque omnes* (2138), **11**
  *Adfere-/batur* (2141). Gutter (placed by the sense, the wide spaces, the specks and 1750's numbers on the same
  lines): **12** *Eam rex* (2151), **13** *Ita la-/borantes* (2157), **14** *et, absoluto* (2161; speck; 1750 *14*
  here), **15** *Qui deinde* (2169; 1750 *15*), **16** *et in vrbe Dauidis* (2171; **see doubts**: 1750 sets its *16*
  beside the *quoniam fuerat* line, 2173), **17** *Post mortem* (2176, line start; 1750 *17*), **18** *obsecuto illis
  rege* (2178, after *colerent:* and a wide space; 1750's numeral lost; **see doubts**), **19** *Quum enim* (2183; 1750
  *19*), **20** *Quumque* (2186; speck; 1750 *20*), **21** *Illi eum* (2193; speck), **22** *Atque ille quidem* (2199;
  speck beside *interfecerit.*, none beside the *rege sane immemore* line; = KJV 22b "And when he died, he said").
  Col. 1: **23** *Igitur* (2201), **24** *Et quamquam* (2207), **25** *Atque, illis* (2213), **26** *Fuerunt* (2221,
  line start), **27** *Ac de eius* (2224). For `versify`: 1738 24:17 = KJV 17a, 24:18 = KJV 17b ("Then the king
  hearkened unto them") + 18, 24:21 = KJV 21–22a, 24:22 = KJV 22b; the rest as KJV.
- **Ch. 25** (to v. 27): **1** *EI* (2229), **2** *Et Iouæ* (2234, line start), **3** *Regnum ad-/eptus* (2235), **4**
  *sed eorum* (2238, line start), **5** *Hic Amasias* (2243), **6** *Præterea* (2251), **7** *Sed adgressus* (2254, line
  start), **8** *Sed proficiscere* (2258), **9** *At Amasias* (2262), **10** *Ita diuisit* (2267), **11** *Atque illi*
  (2270; = KJV 10b "wherefore their anger was greatly kindled"), **12** *Amasias autem* (2272; = KJV 11–12), **13**
  *Milites* (2279), **14** *At Amasias* (2287, indented), **15** *Quo facto* (2291, line start), **16** *Hæc dicen-/tem*
  (2294; **see doubts**: the numeral *1[6]* stands in col. 1's margin beside *num tu regi* (2297), two lines on; 1750
  also beside *num tu*), **17** *At Amasias Iudææ* (2303, indented), **18** *Cui* (2307: the numeral *1;* stands beside
  the next line, *Ioas ita significauit*; 1750 beside *Cui*), **19** *Tu cogitatione* (2313: numeral *1(* beside the
  next line, *a te Idumæorum*; 1750 beside *Tu*), **20** *Sed non obtempe-/rauit* (2317), **21** *Itaque profectus*
  (2321, indented), **22** *Ibi victis* (2324), **23** *Amasiam* (2326), **24** *ablatoque* (2333), **25** *Vi-/xit*
  (2337), **26** *De reliquis* (2341), **27** *Ex quo* (2344). For `versify`: 1738 25:10 = KJV 10a, 25:11 = KJV 10b,
  25:12 = KJV 11–12; the rest as KJV.

## Letters lost in the gutter

No text letters lost. The margin numerals of 513 col. 0 (all) and 514 col. 1 (16–20), above.

## Misprints and odd forms kept as printed

- Commas set without a following space, kept: 2052 *Athalia,audito*, 2193 *eum,fa-*, 2221 *autem,qui* and
  *coniurarunt,hi,*, 2240 *sis,vbi* (the comma stands after a space and tight to *vbi*; the space before dropped).
- 2138 *situm; Itaque* with a capital after the semicolon (clear).
- 2077 *et*: the *t* is broken (reads *e.*, 3×); the vote's `c.` is that damaged *et*.
- 2114 *sacerdotes*: the *a* damaged (looks like *z*, 3×). 2123 *postulasset*: an ink blot over the first *s*. 2143
  *fuerat*: the *e* damaged. 2227 *exstat*: a blot over the *e*. 2216 a stray raised speck after *coniurarunt*
  (not a stop).
- 2298 *es?*: a small question mark set after a space.
- 1738's forms: 2107 *bersabensi* (lower case), 2108 *Sebia*, 2121 *perassent* (set *peraſſent* with a short *s* then
  long *ſ*), 2135 *adferretur*, 2139 *adferebant*, 2141 *Adferebatur*, 2147 *exhausta*, 2156 *ærarios*, 2165–2166
  *mortaria et capedines*, 2198 *adfectus*, 2215 *adfectum*, 2222 *Zabadus Semaathæ*, 2223 *Iozabadus Semarithæ*, 2227
  *exstat*, 2233 ***Ioadana*** (vote and 1750 *Ioadane*), 2246 *quicumque*, 2247 *Beniamitæ*, 2256 *adest*, 2263
  *adloquitur*, 2274 and 2288 *Seiriorum*, 2297 *adposi-/tus*, 2316 *adsciscas*, 2324 and 2329 *Bethsamem*, 2335
  *Obede-/domum*, 2083 *tribuerat*, 2088 *vlla*. *œ*: 2183 and 2213 *pœnas*, 2330 *mœni-/bus*.
- Tight settings given their space: 2050 *et vngunt*, *Ioiada et*, 2054 *eos in*, 2088 *vlla re*, 2216 *coniurarunt
  in*, 2289 *quos attulerat*.
- Spaces before stops dropped (e.g. 2053 *strepitu ,*, 2061 *præfantes :*, 2145 *pecuniæ :*, 2165 *fecit :*, 2255
  *monuit :*, 2265 *dedi ?*, *diuinus :*, 2333 *cubitos :*).
- Vote fixes worth noting: 2135 *vt adferretur Io-* (vote lost *adferretur*: `vt Iova-`), 2136 *uæ honorarium* (vote
  `e honorarium`), 2220 *in regum sepulcreto* (vote lost *regum*), 2298 *desine, ne occidaris* (vote `desine, ne.`),
  2309 *duus misit ad* (vote lost *misit*), 2310–2311 *in matrimoni-/um poscerent* (vote lost *matrimoni-um*), 2233
  *Ioadana* (vote *Ioadane*), 2274/2288 *Seiriorum* (vote `Scinorum` at 2288), 2326 *Amasiam Iudææ* (vote `Íu`),
  2193 *Illi eum* (vote `Mi eum`), 2149–2150 *quo-/tidie* (vote `«idie`).

## Paragraph indents and drop capitals

Indented lines: rows **2052** (*Hic Athalia*, 23:12), **2073** (*Tum Ioiada*, 23:16), **2287** (*At Amasias*, 25:14),
**2303** (*At Amasias Iudææ rex*, 25:17), **2321** (*Itaque profectus*, 25:21). No others (each column's left edge
checked; 513 col. 0's edge is clear of the gutter; 514 col. 1's at 1.4×). Drop capitals: row 2104 *AGebat* (A over
three lines), 2229 *EI* (E over three lines).

## Footnotes

None on these leaves.

## G./L./H. marks and asterisks

None.

## Rows lost, added, removed

- Added (4): `+ 512 0 51 \c 24` (*CAPVT XXIIII.*), `+ 512 1 900 % tidie` (catchword), `+ 513 1 900 % Ee 5 con-`
  (signature and catchword), `+ 514 1 900 % cta` (catchword).
- Removed (7): 2098–2103 (ch. 24's italic summary), 2295 (`cap. lj.`, 514 col. 1 line 3: the running head *Cap. 25.*).
- No line lost or joined by the OCR.

## Wording doubts (1738 against 1750)

- 25:1 ***Ioadana*** (1738, clear) – *Ioadane* (1750, and the vote). The mother's name; kept as 1738.
- 24:26 *Zabadus* (1738) – 1750 OCR `Zabathus` (likely OCR noise).
- Punctuation only: 23:14 *ac, si quis* – *ac si quis*; 24:5 *vt, in oppida* – *vt in oppida*; 24:6 *ciuitate in
  oraculi* – *ciuitate, in oraculi*; 24:9 *situm; Itaque* – *situm, Itaque*; 24:11 *is, qui* and *qui, exhausta* and
  *atque, ita* – no commas; 24:18 *Iouæ, patrii illorum Dei, templum* – no commas; 24:21 *Illi eum,facta* – *Illi eum
  facta*; 24:26 *autem,qui coniurarunt,hi* – no commas; 25:8 *Deus, (… potestas,)* – *Deus ( … potestas)*; 25:11
  *Atque illi,* – *Atque illi*; 25:16 *inquit,* – *inquit;*, *qui,* – *qui*; 25:23 *Ephraimitarum ad* – *Ephraimitarum,
  ad*. Otherwise spelling (1750 *ae*, *v* for *u*, *appositus*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 23:11b–25:27a read against the KJV. Castellio's renderings, not losses: 23:13 "at his pillar at the
entering in" as *pro suggestu in aditu*; 23:18 "the offices of the house" as *templi … procurationes*, "burnt
offerings" as *solida … sacrificia*, "as it was ordained by David" as *procurante Dauide*; 24:6 "the tabernacle of
witness" as *oraculi tabernaculum*, "the collection" as *honorarium*; 24:14 "spoons" as *mortaria et capedines*;
24:18 "groves and idols" as *lucis statuisque*; 24:25 "the sons of Jehoiada" as *filii Ioiadæ* (singular); 24:27 "the
greatness of the burdens laid upon him, and the repairing of the house" as *exacto per eum honorario, fundatoque
fano*, "the story of the book of the kings" as *historia libri regum*; 25:5 "able to handle spear and shield" as
*hastatorum et scutatorum*; 25:8 "God hath power to help, and to cast down" as a parenthesis; 25:11 "children of
Seir" as *Seiriorum*; 25:12 "the top of the rock" as *rupis fastigium*; 25:18 "Give thy daughter to my son to wife"
as indirect speech (*qui illius filiam … poscerent*). Every clause is present: 23:12–21 (Athaliah's cry of treason,
her death at the horse gate, the covenant, Baal's house broken and Mattan slain, the Levites' offices, the porters,
the king brought down and enthroned, the city quiet), 24:1–27 (Joash's age, wives, the repair, the chest, the
collection, the workmen, the vessels, Jehoiada's death at 130 and burial, the princes, the idols, the prophets,
Zechariah's stoning and words, the Syrians, the conspiracy, Zabad and Jehozabad, the sources), 25:1–27a (Amaziah's
reign, the murderers' sons spared, the muster, the hired Israelites sent home, their raid, the valley of salt, the
idols of Seir, the prophet, the challenge and the thistle, Beth-shemesh, the wall broken, the plunder and hostages,
the fifteen years, the sources, the conspiracy's start). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **24:16** (513 col. 0, numeral in the gutter): placed at *et in vrbe Dauidis* (2171) by the sense (KJV 16 "And
  they buried him in the city of David"). 1750, whose lines here are 1738's, sets its *16* beside the *quoniam
  fuerat de Israelitis* line (2173), so 1738's lost numeral may have stood there too and 1738 may begin v. 16 at
  *quoniam*. Worth Claude's look (no fragment visible at either line).
- **24:18** (same gutter; 1750's numeral lost by its OCR): placed at *obsecuto illis rege* (2178, after a colon and a
  wide space), since Castellio's ablative absolute belongs to the clause *relictum est …*; by the KJV alone it would
  be *relictum est* (2179).
- **25:16**: placed at *Hæc dicen-/tem* (2294, end of 514 col. 0) by the sense; the numeral stands in col. 1's margin
  beside *num tu regi* (2297), and 1750 also has it beside *num tu*. If Claude prefers the margin, move `#16` to
  *num* (2297). 25:18 and 25:19 show the same habit (numeral one line below the line where the verse begins), which
  is why I placed by the sense.
- 23:20 at *regem de templo* (2091) by the numeral's line and the wide space, though KJV 20 begins at *aduocatis
  centurionibus* (2089).
- Stops zoomed at 3×: 2165 *fecit:* and 2265 *diuinus:* (colons), 2298 *es?*.

## Summary

296 rows of the vote's range (2050–2345) read; 7 removed (2098–2103: ch. 24's summary; 2295: running head); 4 added
(`\c 24`; catchwords *tidie*, *Ee 5 con-*, *cta*); 293 rows written (with the header, 294 lines); 223 rows changed
from the vote.

---

# Reader 09: rows 2346–2631 (2 Chr 25:27 *cta est in eum* – 29:8 *vexandos*), leaves 515–517

Every row was read on the whole page images (`1738-page-0515/0516/0517.jpg`): each column cut into six bands at 1.3×
with ffmpeg, the gutter strip of 515 col. 0 at 1.2×, and the doubtful letters and stops at 2–7×. The vote's
leaf/column/line labels match the pages line for line (no line lost or joined). 1750 (`sources/archive/1750/text.txt`
lines 63330–63745) was used only as a check on wording and on the verse placement at 28:20. Verse numbering continues
from reader 08 (25:27 *Ex quo*, row 2344).

## Leaves and what is on them

- **515** (p. 443, recto; running head cut off the crop, not in the vote): col. 0 rows 2346–2352 (25:27 *cta est* –
  *Dauidis. H.*), rule, **CAPVT XXVI.** (row 2353 `\c 26`, kept) and four-line italic summary (*Ozias Amasiæ heres.
  Eiusdem pietas, victoriæ multæ, structuræ, opulentia, potentia, defectio a Ioua, lepra. Esaias de isto scripsit.*;
  not in the vote), rows 2354–2389 (26:1 *TVm* – 26:10 *quum in ceteris montibus,*); footnote b) at the column's foot
  (row 2390). Col. 1 rows 2391–2440 (26:10 *tum in Carmelo* – 26:21 *Ita fuit Ozias rex leprosus*). Foot: catchword
  *vsque* (row 2441, in the vote as a text line; made `% vsque`). No signature.
- **516** (p. 444, verso, *PARALIPOMENON Cap. 27.28.*, not in the vote): col. 0 rows 2442–2448 (26:21 *vsque ad
  mortem* – 26:22 *vates.*), rule, *CAPVT XXVII.* (row 2449 `\c 27`, kept) and two-line summary (*Oziæ Iothamus heres.
  Huius pietas, structuræ, bella, accepta stipendia.*), rows 2450–2481 (27:1 *OZia* – 27:8 *annos sexdecim.*), rule,
  **CAPVT XXVIII.** (row 2482 `\c 28`, kept: it stands at the foot of col. 0) and its six-line summary (*Oziæ
  successor. Achazus filius. Huius impietas exsecranda, captiuitas in Damasco. Iudæorum memoranda clades. Odedus vates
  pro captiuis Iudæis. Horum absolutio. Achazi idololatria fœdissima.*; not in the vote, nothing removed). Col. 1 rows
  2483–2533 (28:1 *IOthamo* – 28:13 *et ca-*). Foot: catchword *pti-* → added `+ 516 1 900 % pti-`. No signature.
- **517** (p. 445, recto, *Cap. 28. 29. LIBER II.*, not in the vote): col. 0 rows 2534–2584 (28:13 *ptiuos* – 28:23
  *dicens, deos*); col. 1 rows 2585–2600 (28:23 *regum Syriæ* – 28:27 *Israelitarum.*), rule, *CAPVT XXIX.* (row 2601
  `\c 29`, kept) and two-line summary (*Ezechiæ religio pura. Templi lustratio: sacrificia.*), rows 2602–2631 (29:1
  *AChazo* – 29:8 *vexandos*). Foot: catchword *exsi-* → added `+ 517 1 900 % exsi-`. No signature.

**Chapter rows.** All four of the vote's `\c` rows (26 at 2353, 27 at 2449, 28 at 2482, 29 at 2601) stand where the
page's *CAPVT* stands; kept unchanged.

## Verse numbers

Margins: **515 col. 0 on the left, in the gutter: every numeral cut** to a sliver of its right edge (beside *locum*,
*tana.*, *patrem*, *vsus*, *læstinis*, *tum pensitarunt*, *nerit.*, *easque*; nothing beside *tuit.*); 515 col. 1 on
the right, clear (11–20); 516 col. 0 left, clear (22; 27:1–8); 516 col. 1 right, at the fold but whole (28:1–13); **517
col. 0 left, in the gutter**: 14–23 cut to their last figure (*4 5 6 7 8 9*, *lo*, *·1*, *2*, *3*); 517 col. 1 right,
clear (24–27; 29:1–8). The vote's numbers ran on wrongly throughout; every `#N` placed again.

- **Ch. 26** (22 verses; KJV 23 = 1738 27:1): **1** *TVm* (2354), **2** *Is, postquam* (2357; sliver), **3** *Regnum
  iniit* (2360; no sliver visible: placed by sequence and sense, KJV 3), **4** *Iouæ paruit* (2364; sliver), **5**
  *deditque* (2365; sliver; KJV 5 "he sought God in the days of Zechariah"), **6** *et in Palæsti-/nos* (2370; sliver,
  after a wide space), **7** *atque a Deo* (2374; sliver, wide space), **8** *qui Ammonitæ* (2377: the sliver stands
  beside the next line, *tum pensitarunt*, which opens mid-word, so the verse begins on the line above; KJV 8 "the
  Ammonites gave gifts"), **9** *Construxit turres* (2381), **10** *Construxit et* (2384), **11** *Habuit* (2392),
  **12** *Familiarum* (2398), **13** *qui-/bus* (2400), **14** *Huic* (2404), **15** *Fecit et* (2407), **16** *Sed
  vires* (2414, indented), **17** *Quem* (2418), **18** *non est tuum* (2422), **19** *Hic indignatus* (2428), **20**
  *Quumque* (2434, line start), **21** *Ita fuit* (2440: **no numeral printed**, the margin beside *bum. Ita fuit* is
  clean at 2×; placed by sequence and sense, KJV 21), **22** *De reliquis* (2446).
- **Ch. 27** (8 verses): **1** *OZia vita defuncto* (2450: = KJV 26:23 + 27:1), **2** *Iouæ pa-/ruit* (2457), **3**
  *portam* (2461), **4** *oppida* (2464), **5** *Bellum* (2466), **6** *At-/que ita* (2472), **7** *De reliquis* (2475),
  **8** *Anno* (2478). KJV 27:9 = 1738 28:1a. For `versify`: 1738 27:1 = KJV 26:23 + 27:1; 27:2–8 as KJV.
- **Ch. 28** (27 verses): **1** *IOthamo* (2483: = KJV 27:9 + 28:1a), **2** *nec* (2488; KJV 1b), **3** *sed regum*
  (2490; KJV 2 + 3a), **4** *et filios suos* (2494, line start beside the numeral; KJV 3b), **5** *inque sacellis*
  (2497; KJV 4), **6** *Itaque Io-/ua* (2499; KJV 5a), **7** *Neque non* (2504, line start; KJV 5b–6), **8** *Interfecit
  et* (2510; KJV 7), **9** *abduxeruntque* (2514; KJV 8), **10** *Erat autem* (2521, indented; KJV 9a), **11** *quum
  Ioua* (2524; KJV 9b), **12** *Et nunc* (2528; KJV 10), **13** *Quamobrem* (2533; KJV 11), **14** *Deinde* (2536;
  KJV 12), **15** *non introducetis* (2542, line start; KJV 13), **16** *Tum milites* (2547; KJV 14), **17** *et
  homines* (2550: the *7* stands beside the next line, *dicti surrexerunt*; placed by the sense, KJV 15 "the men which
  were expressed by name rose up"), **18** *Eo tempore* (2559; KJV 16–17), **19** *et Palæstini* (2564, line start; KJV
  18), **20** *ibique consederant* (2569, line start after a colon; **see uncertain**), **21** *Et quamuis* (2575, the
  last words of the numeral's line; KJV 21), **22** *Atque is quidem* (2579; KJV 22), **23** *Et Da-/mascenorum* (2582;
  KJV 23a), **24** *Atque illi* (2587; KJV 23b), **25** *Congessit* (2589; KJV 24), **26** *et pas-/sim* (2593; KJV
  25), **27** *De reliquis* (2597; KJV 26). KJV 28:27 = 1738 29:1.
- **Ch. 29** (to v. 8): **1** *AChazo* (2602: = KJV 28:27), **2** *succes-/sit* (2605; KJV 29:1a), **3** *regnauit*
  (2608; KJV 1b), **4** *Paruit autem* (2610; KJV 2–3), **5** *addu-/ctosque* (2614; KJV 4–5), **6** *Nam* (2620),
  **7** *etiamque* (2625, line start), **8** *Itaque adeo* (2629); 6–8 as KJV.

For `versify` (ch. 28, 1738 → KJV): 1 = 27:9 + 28:1a; 2 = 1b; 3 = 2 + 3a; 4 = 3b; 5 = 4; 6 = 5a; 7 = 5b + 6; 8–9 =
7–8; 10 = 9a; 11 = 9b; 12–18 = 10–16 (18 also 17); 19 = 18 (20's start as below); 20 = (18b) 19 + 20; 21–23 = 21–23a;
24 = 23b; 25–27 = 24–26.

## Letters lost in the gutter

No text letters lost. The margin numerals of 515 col. 0 (2–10) and 517 col. 0 (14–23), above.

## Misprints and odd forms kept as printed

- Commas set without a following space, kept: 2355 *Oziam,annos*, 2525 *Deus,Iu-*, 2526 *iratus,eos*, 2563
  *vicerant,captiuosque*, 2566 *ana,ceperant* and *Bethsamem,Aialonem*, 2568 *Gamzonem,cum*.
- Parentheses printed with spaces inside, written closed up: 2452 *( quod*, 2603 *( ne-*, 2605 *est , )*, 2580 *( de
  Achazo rege dico , )*.
- 2376 *gurbaalenses* with a lower-case *g* (1750 *Gurbaalenses*); 2463 *in ophelio muro* lower case.
- 2549 *omise-/runt* (single *s*, as printed); 2546 *parum irarum* (clear; see doubts).
- 2493 ***adoleuit***: the *e* prints as an open *c* (no crossbar visible even at 7×); read as a worn *e* and written
  *adoleuit* (1750 *adoleuit*). **See uncertain.**
- 2577 *cerumque*: the *m* broken (looks like *ın*, 3×). 2627 *neque*: a stroke through the *n* (damage).
- Specks, not stops: 2545 a low speck between *et* and *crimen* (3×; vote `et.`); 2463 a raised dot between *multum*
  and *ædifica-*; 2558 a mark over *consanguin'eos*; 2401 an ink spot before *suberant*.
- 1738's forms: 2355 *sexdecim*, 2363 *Iechelia*, 2376 *gurbaalenses*, 2395 *Iehieli* (clear; vote `IeKieli`), 2395
  *Maaseiæ*, 2421 *adstantes*, 2457 *Ierusa*, 2470 *cororum*, 2493 *Hennomi*, 2506 *Phaca Romeliæ*, 2511 *Zechris*,
  2512 *Azricamum* (1750 OCR *Azricanum*), 2538–2539 *Mesillemo-/thi*, *Sellumi*, *Amasa Ha-/dalis*, 2551 *sumtisque*,
  2556 *defetiscentes*, 2557 *Hierichuntem*, 2566 *Bethsamem*, *Aialonem*, 2567 *Gaderotha*, *Sochonem*, *Thamnam*,
  2568 *Gamzonem*, 2574 *Teglathphalnasar*, 2609 *vndetriginta*, 2609–2610 *Ab-/ia*, 2617 *adlocutus*. *œ*: 2372
  *mœnia*, 2549 *cœtu*. 2380 *Aegyptum* (A and e separate).
- Tight settings given their space: 2391 *in Carmelo*, 2419 *et cum eo*, 2431 *eius fron-*, 2442 *vsque ad*, 2505 *ab
  eo*, 2563 *ti vicerant*, 2566 *ceperant Bethsamem*, 2580 *is quidem*, 2586 *ab eis*, 2588 *tum ei*, 2620 *et ex*.
- Spaces before stops dropped (e.g. 2347 *iuratio :*, 2349 *persecuti ,*, 2442 *mortem :*, 2541 *dixerunt :*, 2526
  *dediderit :*, 2532 *committere ?*).
- Vote fixes worth noting: 2445 *et incolarum* (vote lost *incolarum*), 2488 *sexdecim: nec* (vote `ne`), 2487 *anno
  æ-/tatis* (vote lost *æ-*), 2563 and 2566 (vote ran words together), 2584 *fuerat* (vote `uetat`), 2447 *ab* (vote
  `ah`).

## Paragraph indents and drop capitals

Indented lines: rows **2414** (*Sed vires nactus*, 26:16) and **2521** (*Erat autem ibi*, 28:10). No others (each
column's left edge checked; 517 col. 0's edge is clear of the gutter). Drop capitals (each over three lines): 2354
*TVm*, 2450 *OZia*, 2483 *IOthamo*, 2602 *AChazo*.

## Footnotes

- **b)** `% b) Heb. Iudææ.` at the foot of 515 col. 0 (row 2390, in the vote as `*) Hcb Iudæ*.`; italic *b*, then
  *)*; *Heb.* with a small low stop). Its call, a small raised italic *b*, stands in row **2351** after *L. G.* and
  before ***Dauidis*** (25:28 KJV, *in vrbe L. G. b Dauidis. H.*): it hangs on *Dauidis* (the Hebrew has "the city of
  Judah"). Taken out of the text row.

## G./L./H. marks and asterisks

- 2351 *in vrbe L. G.* and 2352 *Dauidis. H.* (italic capitals), kept as printed: Castellio marks *Dauidis* as the
  Latin/Greek reading against the Hebrew (footnote b).
- **Asterisk** after *auxilium.* (2561, 28:18 = KJV 16), no footnote on the page: taken out.

## Rows lost, added, removed

- Added (2): `+ 516 1 900 % pti-`, `+ 517 1 900 % exsi-` (catchwords).
- Changed to `%` rows: 2390 (footnote b), 2441 (catchword *vsque*).
- Removed: none (the running heads and the italic summaries are not in the vote's range).
- No line lost or joined by the OCR.

## Wording doubts (1738 against 1750)

- 28:15 (1738; KJV 13) *aut parum **irarum** sit in Israelitas* (1738, clear) – 1750 OCR *iratum*. 1738 makes sense
  (*parum irarum*, "too little wrath"); kept.
- 28:1 *Azricamum* (1738) – 1750 OCR *Azricanum* (likely OCR noise).
- 27:2 *erant populi mores* – 1750 OCR *erat* (likely noise).
- Punctuation only: 26:5 *ac, donec … fuit, Deo* – no commas; 26:19 *ac, dum* – *ac dum*, *succenset,* – *succenset:*;
  27:1 *regum, (quod leprosus esset,)* – *regum (quod leprosus esset)*; 27:7 *factis scriptum* – *factis, scriptum*;
  28:3–4 *erat,)* – *erat)*; 28:6 *Ioua, eius Deus,* and *qui, eo victo,* – no commas; 28:8 *Zechris,* – no comma;
  28:9 *consanguineis du-* – *consanguineis, du-*; 28:11 *Ioua, maiorum vestrorum Deus,Iudæis iratus,eos* – no
  commas; 28:12 *Iouam, Deum vestrum,* – no commas; 28:13–14 *mihi, et* – *mihi et*; *in eos, qui … veniebant,
  incitati* – no commas; 28:16 *omiserunt;* – *omiserunt,*; *Tum milites armati captiuos* – *armati, captiuos*;
  28:22 *dico,)* – *dico)*; 28:23 *dicens, deos* – *dicens deos*; 28:27 *factis amplissime* – *factis, amplissime*;
  29:1 *sepulto, (ne-* and *est,)* – no commas; 29:5 *Leuitas sic* – *Leuitas, sic*; 29:6 *Iouam, Deum nostrum,* – no
  commas. Otherwise spelling (1750 *ae*, *v* for *u*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 25:27b–29:8 read against the KJV. Castellio's renderings, not losses: 25:28 "the city of Judah" as *vrbe
… Dauidis* (marked *L. G.*/*H.*, footnote b); 26:7 "Gurbaal, and the Mehunims" as *Arabas gurbaalenses* (the Mehunim
not named; the Hebrew has them, the page lacks them); 26:9 "the turning of the wall" as *versuram*; 26:10 "in Carmel"
as *in Carmelo, quippe agriculturæ studiosus* ("for he loved husbandry"); 26:11 "by bands, according to the number of
their account" as *numero descriptum*; 26:15 "engines, invented by cunning men" as *tormenta artificiose*; 26:21 "a
several house" as *semotam domum*, "judging the people of the land" as *incolarum rationes procurante*; 27:3 "the wall
of Ophel" as *in ophelio muro*; 27:4 "forests" as *nemoribus*; 27:5 "measures" as *cororum*; 27:6 "prepared his ways"
as *mores suos … probabat*; 28:2 "molten images for Baalim" as *Baalibus simulacra*; 28:3 "burnt incense … burnt his
children in the fire" as *adoleuit, et filios suos … igni cremauit*; 28:7 "governor of the house" as *familiæ
magistrum*, "next to the king" as *secundum a rege*; 28:9 "a rage that reacheth up unto heaven" as *vt ea ad cælum
vsque pertingat*; 28:15 "anointed them" as *vnxerunt*, "the feeble" as *defetiscentes*; 28:18 "with the villages
thereof" once as *cum eorum coloniis* for all the towns; 28:19 "made Judah naked" as *ad nequitiam abducendis*; 28:20
"Tilgath-pilneser" as *Teglathphalnasar*; 28:21 "out of the house of the princes" as *procerum … facultatum*; 28:24
"cut in pieces the vessels" as *mutilatis*; 29:3 "repaired them" as *refecit*; 29:5 "the filthiness" as *profana*;
29:6 "turned away their faces … turned their backs" as one clause; 29:7 "burnt offerings" as *solidum sacrificium*;
29:8 "to trouble, to astonishment, and to hissing" as *vexandos exsibilandosque*. Every clause is present: 25:27b–28,
26:1–23 (Uzziah's age, Eloth, Zechariah, the Philistine, Arab and Ammonite wars, the towers and wells, the army and its
officers, 2600 and 307,500, the weapons and engines, his pride, the incense, Azariah and the eighty priests, the
leprosy, the separate house, Isaiah, the burial), 27:1–9, 28:1–27 (including the 200,000 captives, Oded's speech, the
four Ephraimite chiefs, the return to Jericho, the Edomites and Philistines with the six towns, the Assyrian, the
gods of Damascus, the altars in every corner), 29:1–8a. No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **28:20** (517 col. 0, numeral *lo* in the gutter beside *ibique consederant, perdomante Iu-*): placed at *ibique*
  (line start after a colon); 1750 sets its *20* beside the line where its *ibi-* begins. By the KJV alone, 20
  (= KJV 19 "For the LORD brought Judah low") would begin at *perdomante* (no wide space before it). Worth Claude's look.
- **2493 *adoleuit***: the fourth letter prints as an open *c* at 7× (no crossbar seen); written *adoleuit* as a worn
  *e*. If Claude reads a type *c*, it is the misprint *adolcuit*, to be kept.
- **26:21** has no numeral on the page (515 col. 1, beside *bum. Ita fuit*); placed by sequence and sense.
- **26:3** no gutter sliver beside *tuit. Regnum iniit*; placed by sequence and sense.
- **28:17** placed at *et homines* (2550) though the numeral stands one line below (*dicti surrexerunt*).
- Stops zoomed at 3×: the footnote's *Heb.*, 2545 speck after *et* (not a stop).

## Summary

286 rows of the vote's range (2346–2631) read; 0 removed; 2 added (catchwords *pti-*, *exsi-*); 288 rows written (with
the header, 289 lines); 210 rows changed from the vote (two of them made `%` rows: 2390 footnote b), 2441 catchword).

---

# Reader 10: rows 2632–2932 (2 Chr 29:8 *exsibilandosque* – 31:9 *ex Sa-*), leaves 518–520

Every row was read on the whole page images (`1738-page-0518/0519/0520.jpg`): each column cut into six bands at
1.4–1.5× with ffmpeg (519 col. 1 and both columns of 520 recut wider, since those pages sit further right), the
margins and the fold at 1.6–2.5×, and the doubtful letters and marks at 3–6×. The vote's leaf/column/line labels
match the pages line for line (no line lost or joined). 1750 (`sources/archive/1750/text.txt` lines 63760–64180) was
used only as a check on wording and on the verse numbers lost in 1738's gutter and fold. Verse numbering continues
from reader 09 (29:8 *Itaque adeo iratus*, row 2629).

## Leaves and what is on them

- **518** (p. 446, verso, *PARALIPOMENON Cap. 29.*; running head not in the vote): col. 0 rows 2632–2682 (29:8
  *exsibilandosque* – 29:20 *adscendit,*); col. 1 rows 2683–2733 (29:21 *adductisque* – 29:32 *sua sponte ad-*).
  Foot: catchword *duce-*, no signature → added `+ 518 1 900 % duce-`.
- **519** (p. 447, recto, *Cap. 30.*): col. 0 rows 2734–2756 (29:32 *ducebant* – 29:36 *ditum.*), rule, **CAPVT
  XXX.** (row 2757 `\c 30`, kept) and the two-line italic summary *Sub Ezechia piissimo pascha. Iudæorum felicitas.*
  (its second line is row 2758 `#1 felicitM.` → **removed**), rows 2759–2781 (30:1 *DEinde* – 30:5 *proceribus ac-*);
  col. 1 rows 2782–2832 (30:5 *ceptis* – 30:16 *ita vt sacerdo-*). Foot: catchword *tes*, no signature → added
  `+ 519 1 900 % tes`.
- **520** (p. 448, verso, *PARALIPOMENON Cap. 30.31.*): col. 0 rows 2833–2883 (30:16 *tes acceptum* – 30:27
  *est-*); col. 1 rows 2884–2886 (end of ch. 30), rule, **CAPVT XXXI.** (row 2887 `\c 31`, kept) and the two-line
  summary *Idolorum corruptio. Sacerdotii institutiones per Ezechiam.* (rows 2888 `#1 Sactrdotii wjittuti` and 2889
  `net per Ezechiam.` → **removed**), rows 2890–2932 (31:1 *PEractis* – 31:9 *ex Sa-*). Foot: catchword *doci*, no
  signature → added `+ 520 1 900 % doci`.

**Chapter rows.** `\c 30` (2757) and `\c 31` (2887) stand where the page's *CAPVT XXX.* and *CAPVT XXXI.* stand: kept.

## Verse numbers

Margins: 518 col. 0 on the left, clear (9–20); 518 col. 1 on the right, at the fold, partly cut (*2* for 21–24, *25*
to *32* legible; 31 is *3* and a blot); **519 col. 0 on the left, in the gutter, every numeral lost** (29:33–36 read
instead on the sliver of leaf 519 that shows at the right edge of the 518 image: *33* by *cium*, *34* by *et
balantum*, *35* by *dotes. Erat*, a trace of *36* by *mas. Ita*; 30:2–5 nothing at all); 519 col. 1 right, clear
(6–16); 520 col. 0 left, clear (17–27); **520 col. 1 right, in the fold**: only slivers (by *Hierosoly-*, *Israe-*,
*Tum au-*, *qui tertio*, *vi-*, and the *9* by *sacerdo-*); 31:2 and 31:3 not seen in 1738 (1750 has *2* by
*Con-/stituit*, *3* by *Conferebat*). The vote's numbers ran wrong from the first row (it had 6–10 for 1738's 9–15
etc.); every `#N` placed again.

- **Ch. 29** (from v. 9; 36 verses, as KJV, but divided otherwise in places): **9** *Ergo et pa-/tres* (2633), **10**
  *Quapropter* (2637), **11** *Nunc* (2641), **12** *Tum surrexere* (2645), **13** *ex Elisapha-/nensibus* (2650),
  **14** *ex Ieduthunensibus* (2654: the margin *14* stands beside this line, not beside 2653 *ex Hemanensibus*,
  where KJV 14 begins; both are line starts; placed by the numeral), **15** *qui, congregatis* (2655), **16** *et
  introgressi* (2659), **17** *Ac primo* (2665), **18** *Atque ita lu-/strato* (2668: KJV 17b "so they sanctified the
  house in eight days"; KJV 18 begins at *ad Ezechiam regem introgressi*, mid-sentence in 2671; numeral beside 2668
  and a wide space before *Atque*), **19** *aram victimariam* (2673: KJV 18b; KJV 19 begins *omniaque vasa*), **20**
  *Tum rex* (2680), **21** *adductisque* (2683, line start; numeral cut to *2*), **22** *Itaque sacerdo-/tes* (2688),
  **23** *Deinde* (2692), **24** *et eorum sanguine* (2696: numeral beside this line, wide space after *tes,*; KJV 24
  begins at *mactant sacerdotes* in 2695), **25** *Tum Leuitas* (2701), **26** *Igitur adstantibus* (2707), **27**
  *eodemque momento* (2711, line start: KJV 27 begins at *iussit Ezechias* in 2709), **28** *et vniuersus* (2715),
  **29** *quo peracto* (2719), **30** *Deinde* (2721), **31** *Quumque illi læti* (2725: = KJV 30b "And they sang
  praises with gladness"; numeral *3* + blot, by sequence), **32** *Itaque adduxit* (2731: = KJV 31b; KJV 32 "the
  number of the burnt offerings" = 1738 32's *quarum … numerus*), **33** *Consecratorum* (2739), **34** *Ceterum*
  (2741), **35** *Erat etiam* (2749), **36** *Ita, constituta* (2752: = KJV 35b "So the service … was set in order" +
  36). 1750 has the same placements where its numerals survive (24, 25, 28, 29, 30, 31, 32, 33, 34, 36).
- **Ch. 30** (27 verses, as KJV): **1** *DEinde* (2759, drop capital), **2** *Statuit autem rex* (2765), **3** *Non
  enim* (2768), **4** *Itaque visum est* (2772), **5** *Igitur profecti* (2780). **2–5 placed by sense and by 1750**
  (no trace in 1738's gutter): 1750 prints *3* beside *cundo mense agere. Non enim*, a mark beside *congregato.
  Itaque*, a numeral (OCR *3*, surely *5*) beside *præscripto factum non fuerat. Igi-* and *6* beside *…huiusmodi:
  redite*. So 1738 4 = KJV 4–5 (*statuere, vt per omnes … edice-retur* is KJV 5, not numbered; the vote had a number
  there), 5 = KJV 6a, 6 = KJV 6b. **Please confirm 2–5 if a better copy is at hand.** **6** *redite* (2785), **7**
  *neue patres* (2789), **8** *Quamobrem* (2794), **9** *Nam* (2800), **10** *Sed quum* (2807), **11** *Quamquam*
  (2811), **12** *neque non Iu-/dæorum* (2815), **13** *Itaque Hieroso-/lymam* (2819), **14** *protinus* (2822), **15**
  *pa-/scha* (2825), **16** *et suo munere* (2830), **17** *Erant autem* (2834), **18** *Itaque multo* (2839), **19**
  *bonum illum Iouam* (2845: = KJV 18c "The good LORD pardon every one"; KJV 19 begins "That prepareth his heart" =
  *qui mentes suas*), **20** *Iis Ezechiæ* (2851), **21** *Ita egerunt* (2853), **22** *Atque Ezechias* (2858), **23**
  *Deinde statuit* (2864), **24** *Nam Ezechias* (2868, line start), **25** *Ita lætatus* (2872), **26** *fuitque*
  (2878), **27** *Deinde sacerdotes* (2881).
- **Ch. 31** (to v. 9, as KJV): **1** *PEractis* (2890, drop capital), **2** *Con-/stituit* (2898), **3**
  *Conferebat* (2907, line start), **4** *Itemque* (2912), **5** *Qua re* (2915), **6** *Tum au-/tem* (2919), **7** *qui
  tertio* (2925), **8** *Eos aceruos* (2927), **9** *Interrogantique* (2930, line start). 2 and 3 by 1750 and sense
  (no sliver seen in 1738); 4–9 by the slivers in the fold, the sequence and the sense.

## Letters lost in the gutter

No text letters lost. Margin numerals lost or cut as listed above (519 col. 0 entirely; 518 col. 1 and 520 col. 1 at
the fold).

## Misprints, odd forms and marks kept as printed

- No space after the comma (kept): 2643 *ministretis,et*, 2680 *Ezechias,vbi*, 2720 *aderant,honorem*, 2725
  *laudassent,et*, 2874 *Leuitarum,quam*.
- Lower-case where a capital might be expected (kept, both clear at 3×): 2766 *hiero-/solymitana*, 2920 *iudai-/corum*
  (1750 the same).
- 2828 *præ pudore* printed as two words (vote *praepudore*); 2641 *mei nati* (tight but spaced).
- 2910–2911 *sol-/lemnium* (1750 *solemnium*); 2861 *solemne*: both as printed.
- 29:13 *Samris* (2651, clear at 3×; KJV Shimri; vote *Semus*).
- **2761 *que* (30:1 *etiam-/que*)**: a dark short stroke stands right over the *e* (6×), like a grave or acute
  accent. 1738 has almost no such accents in the books read so far, and 1750 has plain *que*; written *que* without
  it. **Please look** (519 col. 0, third line after the summary): if Claude reads a printed accent, *què*.
- 2838 *consecrando-*: a hairline mark over the *a/n* (6×), a speck or damaged sort; written plain.
- 2854 *Hierosolymis*: the final *s* has a tail like a short dash before *aderant*; not a stop (1750 none); written
  plain.
- Specks, not punctuation: 2745 before *eorum*; 2746 a stroke after *est,*; 2908 between *sacrificia,* and *tum*.

## Paragraph indents and drop capitals

Indented lines: 2645 (29:12 *Tum surrexere*), 2680 (29:20 *Tum rex Ezechias*), 2731 (29:32 *Itaque adduxit*), 2780
(30:5 *Igitur profecti*). Drop capitals: **D** of *DEinde* (2759; lines 2759–2761 set in beside it), **P** of
*PEractis* (2890; lines 2890–2892 beside it). Not indented: 2725 *Quumque*, 2794 *Quamobrem*, 2868 *Nam Ezechias*,
2907 *Conferebat*, 2930 *Interrogantique* (all flush).

## Footnotes, G./L./H. marks and asterisks

- No footnotes on 518–520; no *G.*, *L.*, *H.* marks.
- **Asterisk** 2678 *incestauerat, * parasse* (29:19): printed, with no footnote on the page; taken out.
- 2825 the vote's `*` before *pa-/scha* is a brown stain on the paper above the comma after *proiectis* (3×), not an
  asterisk; nothing printed.

## Lost, added, removed rows

- Removed: 2758 (second line of ch. 30's summary, *felicitas.*), 2888–2889 (ch. 31's summary).
- Added: catchwords `+ 518 1 900 % duce-`, `+ 519 1 900 % tes`, `+ 520 1 900 % doci`.
- No line lost or joined by the OCR. The vote's line 2665 lacked *exportarunt* (*Cedronem exportarunt. Ac primo*):
  restored from the page.

## Wording doubts (1738 against 1750)

None in more than punctuation and spelling; 1738's words agree with 1750 throughout. Punctuation differences: 29:15
*qui, congregatis … consanguineis, lustrati, … templum, (vt … postulabant,)* – 1750 no commas, *(… postulabant)*;
29:18 *decimo sexto absoluto* – 1750 *sexto, absoluto*; *renuntiant, sese* – *renuntiant sese*; 29:22 *itemque,
mactatis* – no comma; 29:26 *Leuitis, Dauidis* – no comma; 29:29 *omnes, qui* – no comma; 29:31 *victimas in* –
*victimas, in*; 29:36 *Ita, constituta* – *Ita constituta*; 30:9 *iis, apud*, *Ioua, Deus* – no commas; 30:19
*Iouæ, inquam* – *Iouae inquam*; 30:22 *Iouanarum* – *iouanarum*, *Iouæ, maiorum suorum Deo, gratias* – no commas;
30:24 *magna sacerdotum* – *magna, sacerdotum*; 30:27 *surrexerunt,* – *surrexerunt.*, *est-/que* – *est-/qué*; 31:3
*sacrificia, tum* – *sacrificia; tum*. Otherwise 1750's *ae*, *v* for *u*, and OCR noise.

## Omission check (against KJV/BSB)

Every verse 29:8b–31:9a read against the KJV. All clauses present except:

- **29:22 the lambs**: the Hebrew has three slaughterings (bulls, rams, lambs, each with the blood sprinkled); the page
  has the bulls and the rams only (*… effundunt: itemque, mactatis arietibus, eorum sanguine aram conspergunt.
  Deinde*). 1750 identical. The page lacks it; not a loss in my reading.
- **30:24 the princes' gift**: KJV "the princes gave … a thousand bullocks and ten thousand sheep"; the page has *et
  primarii totidem* ("and the leading men as many", i.e. 1000 and 7000). Castellio's rendering (1750 the same);
  noted for the edited text.

Castellio's renderings, not losses: 29:11 "to stand before him, to serve him … burn incense" as
*adparentes ministretis, et ministrantes suffitum faciatis*; 29:18 "shewbread table" as *mensam ordinariam*; 29:21
"seven … for a sin offering" as *septenis … piacularibus*; 29:28 "the singers sang, and the trumpeters sounded" as
*personante carmine, tubis clangentibus*; 29:29 "bowed themselves, and worshipped" as *honorem Deo submisse
præbuerunt*; 29:31 "consecrated yourselves" as *manus suas Iouæ sacrarent*; 30:5 "Beer-sheba even to Dan" as *a
Bersaba ad Danem*; 30:7 "gave them up to desolation" as *mirifice multati*; 30:8 "yield yourselves" as *date manus*;
30:10 "laughed them to scorn, and mocked them" as *irrisione ludebantur*; 30:20 "healed the people" as *remedium
adhibuit*; 30:22 "that taught the good knowledge of the LORD" as *Iouanarum rerum bene peritis*, "did eat …
offering peace offerings, and making confession" as *pollucerent, sacrificia pro salute facientes, et … gratias
agentes*; 31:2 "the gates of the tents of the LORD" as *in portis castrorum Iouæ*; 31:8 "blessed the LORD, and his
people" as *Iouæ eiusque Israelitis gratias egerunt*. No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **2761 *que*** with the stroke over the *e* (above): written plain; please look.
- **30:2–5** placed with no numeral seen in 1738 (gutter), by sense and 1750's margin (above).
- **31:2–3** placed by 1750 and sense; 31:4–9 by fold slivers.
- **29:14** placed at *ex Ieduthunensibus* by the numeral, one line after KJV's start.
- Zoomed at 3–6×: *Samris*, *mei nati*, *item-* (a hyphen, set low like a stop), *hiero-*, *iudai-*, the stain at
  2825, the marks at 2745, 2838, 2854.

## Summary

301 rows of the vote's range (2632–2932) read; 3 removed (2758, 2888, 2889: summary lines); 3 added (catchwords
*duce-*, *tes*, *doci*); 301 rows written (with the header, 302 lines); 219 rows changed from the vote (mostly the
verse numbers, ſ/f and OCR letters).

---

# Reader 11: rows 2933–3227 (2 Chr 31:10 *doci familia* – 33:19 *vitia di-*), leaves 521–523

Every row was read on the whole page images (`1738-page-0521/0522/0523.jpg`): each column cut into five bands at
1.35–1.5× with ffmpeg (522 col. 0 recut further right, since that page sits right of the others), the gutter strips
of 521 col. 0 and 523 col. 0 and the fold of 522 col. 1 at 1.3–1.6×, and doubtful letters and marks at 3–6×. 1750
(`sources/archive/1750/text.txt` lines 64209–64680) was used only as a check on wording and on the margin numbers lost
in 1738's gutter and fold. Verse numbering continues from reader 10 (31:9 *Interrogantique*, row 2930). The vote's
leaf/column/line labels match the pages line for line, except row 2941 (below).

## Leaves and what is on them

- **521** (p. 449, recto; running head not in the vote): col. 0 rows 2933–2983 (31:10 *doci familia* – 31:19
  *Leui-*), footnote *a)* at its foot → added `+ 521 0 900`; col. 1 rows 2984–2990 + 2941 (end of ch. 31, *citer.*),
  rule, **CAPVT XXXII.** (row 2991 `\c 32`, kept) and the five-line italic summary (*In Iudæam Senacheribus. …
  eiusdem opes, mors.*; not in the vote, nothing removed), rows 2992–3026 (32:1 *POst* – 32:9 *qui tum*). Foot:
  signature *F f* and catchword *apud* = row 3027 (`% F f apud`, kept).
- **522** (p. 450, verso, *PARALIPOMENON Cap. 32.*): col. 0 rows 3028–3077 (32:9 *apud Lachim* – 32:19 *deos,*),
  footnote *b)* at its foot → added `+ 522 0 900`; col. 1 rows 3078–3127 (32:19 *hominum manu factos* – 32:31 *quod
  in ea regione*). Foot: catchword *acci*, no signature → added `+ 522 1 900 % acci`.
- **523** (p. 451, recto, *Cap. 33.* / *LIBER II.*): running head = row 3128 (`•ap. 33«`) → **removed**; col. 0 rows
  3129–3141 (32:31 *acciderat* – 32:33 *Manasses.*), rule, **CAPVT XXXIII.** (row 3142 `\c 33`, kept) and the
  six-line italic summary (*Manasses Ezechiæ successor. … Iosias filius heres.*; its last four lines are rows
  3143–3146 → **removed**), rows 3147–3175 (33:1 *QVi* – 33:8 *dein-*); col. 1 rows 3176–3226 (33:8 *ceps* – 33:19
  *vitia di-*). Foot: signature *F f 2*, catchword *gnus* = row 3227 (`% F f 2 gnus`, kept).

**Chapter rows.** `\c 32` (2991) and `\c 33` (3142) stand where the page's *CAPVT XXXII.* (521 col. 1) and *CAPVT
XXXIII.* (523 col. 0) stand: kept.

**Row 2941 moved.** The vote put *citer.* (leaf 521 line 59) in col. 0 between lines 8 and 9; it is the last line of
ch. 31 in col. 1 (*egit feli-/citer.*, above the rule). Written in page order after 2990, labelled `521 1 59`.

## Verse numbers

Margins: **521 col. 0 on the left, in the gutter**: only the right-hand slivers of the numerals survive (beside lines
1, 7, 11, 13, 19, 24, 29, 37, 40, 45; the first reads *1(*); 521 col. 1 on the right, clear (20, 21; 1–9); 522 col. 0
on the left, clear (10–19); **522 col. 1 on the right, in the fold: every numeral lost** (no sliver on 523's image
either); **523 col. 0 on the left, in the gutter**: slivers only (beside lines 4 and 8 of the column, and in ch. 33
beside *que et*, *offendit*, *aras in*, *altaria*, *struxit*, *mittendis*, *facturumque*); 523 col. 1 on the right,
clear (9–19). The vote's numbers were wrong from the first row; every `#N` placed again.

- **Ch. 31** (from v. 10; 21 verses, as KJV): **10** *postquam* (2933: the sliver *1(* stands beside 521's first line
  *doci familia, postquam*; the line opens mid-word, so the start is at *postquam* after the comma and wide space.
  KJV 10 begins "And Azariah … answered" = *respondit Azarias* in row 2931 on leaf 520, where reader 10 saw no
  numeral. **Please confirm**), **11** *Tum Ezechias* (2939), **12** *curatore* (2944: sliver beside the line *liter
  illata sunt, curatore Cho-*, which opens mid-word; KJV 12 begins "And brought in the offerings" = *in quæ
  composita* two lines higher, 2942; placed by the sliver and the wide space before *curatore*), **13** *quibus
  Chonen-/iæ* (2946), **14** *Cores* (2952), **15** *Huic* (2957, line start), **16** *id est* (2962: line opens
  mid-word *uis*; wide space before *id est*; 1750 has *16* beside the same line), **17** *et Leuitis* (2970: line
  opens *tis,*; wide space; KJV 17 begins with the priests, *videlicet sacerdotibus*, the line above), **18** *tum
  præterea* (2973), **19** *nec non* (2978, line start), **20** *Atque id fecit* (2984), **21** *et omnem rem* (2987).
  10–19 placed by the gutter slivers, the sense and 1750 (which has 16–21 on the same lines).
- **Ch. 32** (33 verses, as KJV; Castellio's text here is much condensed, but numbered verse by verse): **1** *POst*
  (2992, drop capital), **2** *Tum Ezechias* (2996), **3** *decreuit* (2998), **4** *Itaque* (3001), **5** *Deinde*
  (3007), **6** *eosque* (3013: KJV 6 begins "And he set captains" = *belli duces copiis præficit*; the numeral stands
  beside *piis præficit, eosque ad se in*, wide space before *eosque*), **7** *este fortes* (3016), **8** *Adest*
  (3020), **9** *Postea* (3025), **10** *qua tandem* (3033: numeral beside *Senacheribus Assyriæ rex: qua*; KJV 10
  "Thus saith Sennacherib" = *ita dicit* at the end of 3032; placed at the break in the numeral's line, after the
  colon and wide space; **please confirm**), **11** *An vobis* (3036), **12** *Annon* (3040), **13** *Num potuere*
  (3047: KJV 13 begins "Know ye not" = *An nescitis* in 3044), **14** *Quis est* (3049), **15** *Quocirca* (3054), **16**
  *Hæc et plura* (3061), **17** *Scriptis* (3064), **18** *Itaque illi* (3071), **19** *non aliter* (3075), **20** *Sed
  quum* (3078), **21** *misit Ioua* (3081), **22** *Ita* (3088), **23** *multi* (3093, line start), **24** *Per id
  tempus* (3097), **25** *Verum* (3100), **26** *Atque ob eam* (3104), **27** *Abundauit* (3109), **28** *tum cellas*
  (3113), **29** *Oppida* (3116), **30** *Item Ezechias* (3120), **31** *nisi quod* (3125), **32** *De reliquis*
  (3132), **33** *Ezechia ad maiorum* (3136, line start). **20–31 lost in the fold**: 20–26 placed by 1750's margin
  (*20* by *Sed quum*, *21* by *misit*, *22* by *Ita*, *23* by *multi*, *24* by *Per*, *25* by *Verum*, *26* by *Atque
  ob eam*) and the sense; 27–31 by the sense against KJV 27–31 (27 also a paragraph indent), 1750's numerals there
  being lost in its OCR. 32 and 33 by slivers in 523's gutter and the sense.
- **Ch. 33** (to v. 19 on these leaves): **1** *QVi* (3147, drop capital), **2** *Is gentium* (3150), **3** *sacella*
  (3153), **4** *aras in Iouæ templo* (3157, line start), **5** *altaria* (3160, line start), **6** *filios* (3162),
  **7** *et* (3167, the last word of the line, after a wide space: *et / fictitium simulacrum*), **8** *facturumque*
  (3175, line start), **9** *Igitur* (3182), **10** *quumque* (3186), **11** *immisit* (3188), **12** *In ea angustia*
  (3191), **13** *Domine omnipotens* (3196), **14** *qui cælum* (3199, line start; the vote had it at *cum*; 1750 has
  its *14* beside its own line *Qui caelum terramque fecisti; cum*, and the Vulgate's *Oratio Manassæ* v. 2 begins
  *qui fecisti cælum*), **15** *cuius gloriæ* (3205, line start), **16** *quippe* (3209), **17** *tu quidem Do-/mine*
  (3213), **18** *Atqui* (3218), **19** *qui quoniam* (3223). 2–8 placed by gutter slivers, the sense and 1750 (*4*
  *aras*, *5* *altaria*, *7* on *mittendis … irritauit: et*); 9–19 clear. **1738 numbers the Prayer of Manasses
  (inserted after KJV 33:13a, *eum supplicauit in hunc modum: L.*) as verses 13–19 and on to leaf 524**, so from 13
  the margin no longer runs with KJV 33 (KJV 33:13b "and he was intreated of him" must come after the prayer, on 524):
  for whoever versifies the chapter.

## Letters lost in the gutter

- **521 col. 0** (left edge cut on 521's scan; 520's scan shows no sliver of it): the first letter (sometimes two) of
  most lines, restored by the word and 1750 (none in doubt): 2933 *(d)oci* (reader 10's catchword *doci*), 2934
  *(t)emplum*, 2935 *(r)arium*, 2936 *(a)d*, 2937 *(e)sse*, 2938 *(r)eliquæ*, 2939 *(l)argitum*, 2940 *(s)it*, 2942
  *(p)oni*, 2943 *(u)m*, 2944 *(l)iter*, 2945 *(n)enia*, 2946 *(s)ecundum*, 2947 *(i)æ*, 2948 *(h)iel*, 2949
  *(I)eremothus*, 2950 *(m)achias*, 2951 *(E)zechia*, 2952 *(t)em*, 2953 *(f)ilius*, 2954 *(n)eribus*, 2955 *(t)ur*,
  2956 *(r)ium*, 2957 *(H)uic*, 2958 *(m)in*, 2959 *(S)echenias*, 2960 *(t)um*, 2961 *(p)er*, 2962 *(u)is*, 2963
  *(m)aribus*, 2964 *(e)xcedentes*, 2966 *(t)idianum*, 2967 *(t)rantibus*; from 2968 on the lines are whole.
- **523 col. 0** (same): 3129 *(a)cciderat*, 3130 *(e)um*, 3131 *(r)et*, 3132 *(m)o*, 3133 *(p)ietate*, 3134
  *(E)saiæ*, 3135 *(r)egum*, 3136 *(E)zechia*, 3137 *(n)es*, 3138 *(D)auididarum*, 3139 *(f)unere*, 3140
  *(r)osolymitanis*, 3141 *(r)egnum*, 3150 *(q)ue*, 3151 *(f)lagitia*, 3152 *(c)aussa*, 3153 *(o)ffendit*, 3154
  *(z)echia*, 3155 *(B)aalibus*, 3156 *(c)æli*, 3157 *(a)ras*, 3158 *(q)uum*, 3159 *(H)ierosolymis*, 3160 *(a)ltaria*,
  3161 *(i)n*, 3162 *(st)ruxit*, 3163 *(v)alle*, 3164 *(l)atione*, 3165 *(e)st*, 3166 *(st)ituit*, 3167 *(m)ittendis*,
  3168 *(fi)ctitium*, 3169 *(p)osuit*, 3170 *(e)iusque*, 3171 *(s)ese*, 3172 *(q)uam*, 3173 *(b)ubus*, 3174 *(s)e*,
  3175 *(fa)cturumque*.
- **522 col. 1** (right edge in the fold): last letters and line-end hyphens restored: 3078 *quu(m)*, 3079 *e(t)*,
  3081 *ange(-)*, 3083 *prin(-)*, 3084 *accept(a)*, 3087 *exie(-)*, 3088 *It(a)*, 3089 *Hieroso(-)*, 3090 *aliis(,)*,
  3091 *reg(e)*, 3092 *abactis(;)* (below), 3097 *ægrotaui(t)*, 3098 *pro(-)*, 3099 *obti(-)*, 3100 *e(i)*, 3101
  *tribueret(,)*, 3102 *cuiu(s)*, 3103 *Iudæ(a)*, 3104 *ea(m)*, 3105 *ips(e)*, 3106 *ei(s)*, 3107 *vi(-)*, 3109
  *diui(-)*, 3110 *com(-)*, 3111 *gemmarum(,)*, 3112 *ele(-)*, 3113 *a(d)*, 3114 *prouen(-)*, 3115 *ge(-)*, 3116
  *Oppid(a)*, 3117 *maio(-)*, 3118 *com(-)*, 3119 *diuinitu(s)*, 3120 *su(-)*, 3121 *scatebra(s)*, 3122
  *occidenta(-)*, 3123 *deriuauit(,)*, 3124 *feli(-)*, 3125 *princi(-)*, 3126 *eu(m)*, 3127 *region(e)*.

## Misprints, odd forms and marks kept as printed

- **Accents**: 3221 *quippe quî* and 3222 *sed mihî*: a clear circumflex over the final *i* of each (6×; the *i* of
  *quippe* and the first *i* of *mihi* have plain dots). Kept as printed. No other accent seen on 521–523.
- **Castellio's mark** 3195 *in hunc modum: L.* (italic *L.*, before the Prayer of Manasses, which has no Hebrew):
  kept.
- No space after the comma (kept): 3029 *erat,misit*, 3050 *diis,quas*, 3110 *gloria,sibique*, 3122
  *obstruxit,eamque*, 3130 *tentaret,et*, 3138 *sepulto,et*.
- Set tight, space written: 3100 *vt ei* (the *t* raised, a damaged sort), 3102 *vt etiam*, 3103 *pœnas luit tum*,
  3106 *et Hierosolymitani*, 3123 *vrbis Dauidis*, 3125 *quod in*, 3139 *et Hie-*, 3178 *curassent ex-*, 3206 *et
  minarum*; 3034 *re freti* is printed as two words (vote *refreti*).
- Lower-case kept: 3031 *hierosolymitanos* (clear), 3072 *iudaice*, 3126 *babyloniorum*, 3225 *domine* (1750 the same).
- 3047 *Dii* (capital) and 3058 *dii* both as printed.
- 3225 *numerum meis tot peccatis et vitiis, / domine, meis tot peccatis et vitiis / superaui*: the phrase stands twice
  (1750 identical); kept (see wording doubts).
- 3058 *rumque*: a speck over the *u* (4×), not an accent; plain.
- 3214 *bonitate*: a reddish-brown slash after it (vote `/`) is a stain or pen mark, not printed; omitted.
- 3218: a faint grey dash between *salutem.* and *Atqui* is a speck; omitted.
- 3209 *promissionis*: an ink blot over *is*; 3186 *quumque*: the second *u* blotted; 3216 *si* blotted; read by the
  word.
- 31:13 *Nahathus* (2948; vote *Nabathus*), 2959 *Sechenias* (vote *jiechenias*), 2958 *Minia-/min*, 32:5
  *Mellonem*, 33:6 *Hennomi*: as printed.

## Paragraph indents and drop capitals

Indented lines: 3097 (32:24 *Per id tempus*), 3109 (32:27 *Abundauit*), 3196 (33:13 *Domine omnipotens*, the prayer).
Drop capitals: **P** of *POst* (2992; 2992–2994 set in beside it), **Q** of *QVi* (3147; 3147–3149 beside it). Not
indented: 3001 *Itaque*, 3007 *Deinde*, 3024 *Hac*, 3182 *Igitur*. In the gutter columns (521 col. 0, 523 col. 0) the
left edge is cut, but every line loses the same width of letters, so none there is indented (2957 *Huic*, 3136
*Ezechia* lose their first letter like the rest).

## Footnotes, G./L./H. marks and asterisks

- **a)** `% a) quod Leuitis superfuerat, qui decumis vescebantur.` at the foot of 521 col. 0 (it runs on under col.
  1). Its call, a small italic *a*, stands in 2935 after *ad id,* before *quod* (*ea tam multa ad id, a quod / ad
  satietatem comesum sit*): it glosses *quod … superesse*. Taken out of the text row.
- **b)** `% b) quum solari vmbra retrocessit.` at the foot of 522 col. 0, though its call is in col. 1: 3127 *super b
  ostento* (32:31, the sign of the shadow). Placed after col. 0's last row, where it is printed. Taken out of the text
  row.
- *L.* at 3195 (above). No *G.* or *H.* marks; no asterisks.

## Lost, added, removed rows

- Removed: 3128 (running head *Cap. 33.*), 3143–3146 (ch. 33's summary, last four lines).
- Added: `+ 521 0 900` footnote a, `+ 522 0 900` footnote b, `+ 522 1 900 % acci` (catchword).
- Moved: 2941 *citer.* to 521 col. 1 after 2990.
- No text line lost or joined by the OCR.

## Wording doubts (1738 against 1750)

- 32:10 (3033) 1738 *rex: qua / tandem re freti*; 1750 *rex: qua re / tandem re freti* (an extra *re*). 1738 clear.
- 31:10 (2935–2936) 1738 *ad id, quod / ad satietatem*; 1750 OCR *ad id, quo / ad satietatem* (probably the OCR).
- 33:19 (3224–3226) the doubled *meis tot peccatis et vitiis* in both; it looks like a printer's repetition (the
  Vulgate has "super numerum harenae maris ... multiplicatae sunt iniquitates meae"), but 1750 copies it. Kept.
- Otherwise punctuation only: 32:22 *abactis;* (1738 cut by the fold, 1750 *abactis;*), 32:9 *Lachim vna* (1750 OCR
  *Lachim. vna*); 1750's *ae*, *v* for *u*, OCR noise.

## Omission check (against KJV/BSB)

Every verse 31:10–33:13a read against the KJV, and the prayer (33 vv. 13–19 in 1738's numbering) against the
Vulgate's *Oratio Manassæ* 1–10. All clauses present. Castellio's renderings, not losses: 31:10 "the LORD hath blessed
his people; and that which is left is this great store" as *tantam Iouam suis … abundantiam largitum esse*; 31:16
"his daily portion for their service in their charges" as *ad quotidianum munus obeundum … prout eorum procurationes
et classes postulabant*; 32:3 "to stop the waters of the fountains" as *fontanas aquas … obturare*; 32:4 "the brook"
as *fluuius*; 32:5 "Millo" as *Mellonem*, "darts" as *missilium*; 32:11 "persuade you to give over yourselves to die"
as *mortem … conciliet*; 32:21 "returned with shame of face" as *Qua ille accepta ignominia, patriam repetiit*; 32:22
"guided them on every side" as *illis vndique abactis*; 32:26 "humbled himself for the pride of his heart" as *ob
eam animi superbiam subactus est*; 32:31 "the wonder" as *ostento* (footnote b); 33:11 "among the thorns" not
rendered (*captum … compedibus catenisque vinctum*). The page's text runs to 33:13a; the rest of KJV 33:13 follows
the prayer on leaf 524 (not my range).

## Uncertain readings and how settled

- **31:10** at *postquam* (2933) by the sliver *1(* beside 521's first line; KJV would start it at *respondit* (2931).
- **31:12** at *curatore* (2944) by the sliver beside that line.
- **32:10** at *qua tandem* (3033) by the numeral's line; KJV starts it at *ita dicit* (3032).
- **32:20–31** in the fold: by 1750 (20–26) and sense (27–31).
- **33:8** at *facturumque* (3175): a sliver in the gutter beside that line, and the sense.
- **33:14** at *qui cælum* (3199), not *cum*.
- **3092 *abactis;***: the fold cuts the stop; a trace at the cut only. Written with 1750's semicolon (next word *multi*
  lower-case). **Please look.**
- **3221 *quî*, 3222 *mihî***: circumflexes, clear at 6×; please confirm they are wanted as printed.
- Zoomed at 3–6×: *rumque*, *vt ei*, *quî/mihî*, *tui*, *si*, *abactis*, the footnote a, the gutter slivers.

## Summary

295 rows of the vote's range (2933–3227) read; 5 removed (3128 running head; 3143–3146 summary lines); 3 added
(footnotes a and b, catchword *acci*); 1 moved (2941); 293 rows written (with the header, 294 lines); 236 rows
changed from the vote (verse numbers, ſ/f, gutter letters, OCR letters).

---

# Reader 12: rows 3228–3528 (2 Chr 33:19 *-gnus non sum* (Prayer of Manasses) – 35:14 *et noctem vsque*), leaves 524–526

Every row was read on the whole page images (`1738-page-0524/0525/0526.jpg`): each column cut into five bands at
1.5× with ffmpeg, the fold strips of 524 col. 1 and 526 col. 1 at 1.2–2.5×, the left edge of 525 (which shows 524's
fold again), and doubtful letters and marks at 3–8×. 1750 (`sources/archive/1750/text.txt` lines 64680–65100) was
used only as a check on wording and on margin numbers lost in 1738's fold. Verse numbering continues from reader 11
(33:19 *qui quoniam*, row 3223, in 1738's numbering of the inserted prayer). The vote's leaf/column/line labels match
the pages line for line.

## Leaves and what is on them

- **524** (p. 452, verso; running head *PARALIPOMENON Cap. 33.34.* = rows 3279–3280 → **removed**): col. 0 rows
  3228–3278 (33:19 *gnus non sum* – 33:31 *Israelita-*: the end of the Prayer of Manasses and the narrative after it);
  col. 1 rows 3281–3305 (33:31 *rum Dei nomine* – 33:35 *suffecerunt.*), rule, **CAPVT XXXIIII.** (row 3306 `\c 34`,
  kept) and the two-line italic summary (*Iosiæ pietas. Libri legis inuentio. Mulier Holda vates, eius vaticinium.*;
  not in the vote, nothing removed), rows 3307–3327 (34:1 *IOsias* – 34:6 *In*). Foot: catchword *Manas* (cut by the
  fold; the next leaf begins *Manassensium*), no signature → added `+ 524 1 900 % Manas`.
- **525** (p. 453, recto, *Cap. 34. LIBER II.*; running head not in the vote): col. 0 rows 3328–3378 (34:6
  *Manassensium* – 34:15 *Saphan*); col. 1 rows 3379–3429 (34:15 *librum ad regem* – 34:28 *sepultu-*). Foot:
  signature *F f 3*, catchword *ram* = row 3430 (vote `F f 3 tam` → `% F f 3 ram`).
- **526** (p. 454, verso, *PARALIPOMENON Cap. 34. 35.*; the running head's col. 1 half = row 3477 → **removed**):
  col. 0 rows 3431–3462 (34:28 *ram bona* – 34:33 *fecerint.*), rule, **CAPVT XXXV.** (row 3463 `\c 35`, kept), the
  three-line italic summary (*Sacrorum institutor Iosias. Pascha. Eius nex in prælio per Aegyptios. Ieremiæ nænia de
  Iosia.*; not in the vote), rows 3464–3476 (35:1 *EGit* – 35:4 *Deo suo*); col. 1 rows 3478–3528 (35:4 *et eius
  Israelitis* – 35:14 *et noctem vsque*). The catchword *occu-* below is row 3529 (reader 13's range).

**Chapter rows.** `\c 34` (3306) and `\c 35` (3463) stand where the page's *CAPVT XXXIIII.* (524 col. 1) and *CAPVT
XXXV.* (526 col. 0) stand: kept.

## The end of the Prayer of Manasses and the numbering after it

- The prayer (begun by reader 11 after *eum supplicauit in hunc modum: L.*, numbered from 13) runs on leaf 524 col. 0
  to row 3253: **v. 25** *Ego te per omnem vitam meam laudabo: … gloria præditum sempiterna. Amen. H.* It ends with
  *Amen.* followed by Castellio's italic mark ***H.*** (clear, italic capital, kept in the text row), then a wide space
  and the narrative on the same line. **No footnote** and no asterisk at its end (none on the page).
- 1738 numbers the prayer 33:13–25 (13 verses; it matches the Vulgate's *Oratio Manassæ* 1–15: 20 = Or. 10b *quia
  excitavi iracundiam*, 21 = 11, 22 = 12, 23 = 13, 24 = 14, 25 = 15).
- **The narrative after it is numbered on from the prayer's verses**: *26* stands beside *piterna. Amen. H. Itaque
  paca-* (row 3253), so **26 = *Itaque pacatus est ei Ioua*** (KJV 33:13b), then 27 *Deinde Dauidis* (KJV 14), 28, 29
  *aramque* (KJV 16), 30 *Quamquam* (KJV 17), 31 *De reliquis* (KJV 18), and in col. 1 (in the fold) 32–35. **Chapter
  33 thus has 35 verses in 1738** (KJV 25): 1738 26–35 = KJV 13b–25, with 33 = KJV 20–21 and 34 = KJV 22–23 and 35 =
  KJV 24–25 (by 1750's numerals; see below). For whoever versifies the chapter.

## Verse numbers

Margins: **524 col. 0 on the left, clear** (20–31); **524 col. 1 on the right, in the fold: every numeral lost** (the
fold strip, and 525's left edge, which shows 524's fold again, have no sliver); **525 col. 0 on the left, in the
gutter: clear slivers or whole numerals** (7, 8, 9, 10, 11, 12, 13, 14, 15); **525 col. 1 on the right, clear**
(16–28); **526 col. 0 on the left, clear** (29–33; 35:1–4); **526 col. 1 on the right, in the fold**: slivers beside
rows 3482 (*5*), 3486 (*6*), 3489 (*7*, a tip only), 3496 (*8*), 3502 (*9*), 3512 (*11*) and 3525 (*14*); 10, 12, 13
not seen.

- **Ch. 33** (from v. 20; 35 verses): **20** *ad-/eo* (3231: the numeral stands beside *eo iram tuam incendi*, a line
  that opens mid-word, so the verse begins on the line above at the break after *potestas;*), **21** *Quamobrem*
  (3236), **22** *Peccaui* (3238), **23** *Te supplex* (3240), **24** *sed qui Deus es* (3245), **25** *Ego* (3249),
  **26** *Itaque pacatus* (3253), **27** *Deinde* (3258, line start), **28** *eumque murum fecit altissimum* (3262, line
  start; **see uncertain readings**), **29** *aramque* (3269), **30** *Quamquam* (3273), **31** *De reliquis* (3276,
  line start), **32** *Tum de eius precatione* (3284, indented), **33** *Manasse vita defuncto* (3291, line start),
  **34** *Iouam exemplo* (3295), **35** *Itaque sui eum* (3301). **32–35 lost in the fold**: placed by 1750's margin,
  which has *32* beside *ria, Tum*, *33* beside *Manasse*, *34* beside *rosolymis annos duos. Iouam ex-*, *35* beside
  *quit, Itaque* (1750 copies 1738's numbering line for line elsewhere on this leaf: its *28* also stands beside
  *eumque murum fecit altissimum.*), and the sense.
- **Ch. 34** (33 verses, as KJV, though not verse for verse): **1** *IOsias* (3307, drop capital), **2** *Is Iouæ
  paruit* (3310, line start), **3** *Atque anno regni* (3313, line start), **4** *dirutisque* (3319), **5** *ossaque*
  (3325, line start), **6** *In / Manassensium* (3327, the last word of the line). 2–6 lost in the fold; placed by the
  sense against KJV 2–6 (the vote had #2 at *dirutisque*). **7** *aras et lu-/cos* (3331: the numeral stands beside
  *cos euertit*, which opens mid-word; the break on the line above is after *locis,*), **8** *An-/no* (3335, the last
  word of the numeral's line, which opens mid-word *lacris*), **9** *Atque hi* (3342), **10** *Hierosolymam reuerte-
  /runt* (3350; **see uncertain readings**), **11** *ad comparanda* (3357), **12** *Faciebant* (3361, line start; vote
  `-Faciebant`), **13** *Præ-/erant* (3367), **14** *In depromenda* (3372, indented; vote `4`), **15** *Saphan librum*
  (3378; vote `5brum`), **16** *argentum* (3381), **17** *Tum præterea* (3384), **18** *Rex audita* (3388), **19** *vt
  Iouam* (3392), **20** *magnam enim* (3396), **21** *Tum Helcias* (3401, indented), **22** *Quibus illa* (3406),
  **23** *Sic dicit Ioua Deus* (3407: the numeral stands beside *rum: dicite homini*, which opens mid-word, so the
  verse begins at the break on the line above, after *tulit.*), **24** *sic dicit Ioua: ego sum* (3409: the numeral's
  line *misit: sic dicit Ioua: ego sum*; placed at *sic dicit* by the sense (KJV 24 "Thus saith the LORD, Behold"),
  not at *ego* after the wide space), **25** *quo-/niam* (3413), **26** *Regi autem* (3418), **27** *sic dicit* (3420),
  **28** *teque* (3428), **29** *Hæc res* (3435, indented), **30** *cumque* (3438), **31** *et in pulpito* (3445),
  **32** *Adstabant* (3451), **33** *Idem* (3455). Against KJV: 1738 15 = KJV 16, 16 = KJV 17, 17 = KJV 18, 18 = KJV
  19–20, 19–20 = KJV 21 (split at *magnam enim*), from 21 in step again.
- **Ch. 35** (to v. 14 in my range): **1** *EGit* (3464, drop capital), **2** *et suas sa-/cerdotibus* (3467: the
  numeral stands beside *cerdotibus*, mid-word; the break on the line above after *est;*), **3** *et Leuitis* (3470),
  **4** *iamque* (3476), **5** *adessent* (3482, line start; sliver), **6** *lustratique* (3486; sliver; **see uncertain
  readings**), **7** *Excepit* (3489), **8** *Eius quoque* (3496), **9** *Chonen-/ias* (3502), **10** *Ita instructo*
  (3508; not seen, by sense: KJV 10 "So the service was prepared"), **11** *immolatum* (3512, line start; sliver),
  **12** *detractis* (3515; not seen, by sense: KJV 12 "they removed the burnt offerings"), **13** *Et pa-/schæ*
  (3520; not seen, by sense: KJV 13 "they roasted the passover"), **14** *Deinde* (3525; sliver).

## Letters lost in the fold

- **524 col. 1, ch. 34** (right edge in the fold; the lines above the CAPVT are whole): restored by the word and 1750:
  3307 *su(æ)*, 3308 *Hiero(-)*, 3309 *triginta(.)*, 3310 *condi(-)*, 3311 *a(d)*, 3312 *deflexit(.)*, 3313 *pue(r)*,
  3314 *su(i)*, 3315 *duo(-)*, 3316 *Hieroso(-)*, 3317 *simu(-)*, 3318 *pur(-)*, 3319 *s(e)*, 3320 *simulacr(a)*, 3321
  *confla(-)*, 3322 *atqu(e)*, 3323 *sepulcra(,)*, 3324 *sparsit(:)* (1750 *sparfit :*), 3326 *a(c)*, 3327 *I(n)*; the
  catchword *Manas…* is cut too.
- **526 col. 1**: the line ends are whole (only the margin numerals are in the fold).
- No gutter loss on 525 col. 0 or 526 col. 0.

## Misprints, odd forms and marks kept as printed

- **Accents**: none seen on 524–526. 3282 *regum Israelitarum*: a small cap-shaped mark stands over the capital *I*
  (5×); a circumflex on a capital *I* makes no sense here, and it looks like a damaged sort or speck: written plain
  *Israelitarum*. **Please look.**
- 3272 *Iudæis-/que, vt Iouam*: the *t* of *vt* barely inked (at 8× only the top of its stem and its foot show; the vote
  read *v.*); written *vt*.
- No space after the comma (kept): 3257 *Manasses,Iouam*, 3261 *itur,circumque*, 3422 *pertinet,quæ*, 3428
  *scias,tuis*, 3488 *traditum,instru-*.
- Set tight, space written: 3261 *piscium itur*, 3263 *per omnia*, 3242 *ne me*, 3309 *solymis annum*, 3318 *sculptis
  aut*, 3330 *ad Nephthalenses*, 3374 *nactus Helcias*, 3435 *Hæc res*, 3420 *sic referetis*, 3473 *in æde*.
- Lower-case kept: 3437 *senatores iudæos et hierosolymita-/nos* (clear); 3484 *leuiticæ*.
- 3378 *tradidit.*: a small full stop (5×), not a comma.
- 3270 *salute et*: a curl under the *t* is part of the letter, no stop.
- 3402 *Thoco-*: the apparent mark before *T* is the descender of *g* (*regii*) above and a broken crossbar; plain.
- 3416 *fluit*: the *lu* blotted; read by the word.
- 3518 *libarentur*: an ink spot under the *u*; plain.
- Names as printed: 33:27 *Ophel*, *Hozais*; 34:8 *Asaliæ*, *Maaseiam*, *Ioham Ioachazi*; 34:12 *Iahathus*, *Mosollamus*,
  *Cahathitis*; 34:20 *Ahicamo*, *Abdoni Michæ*, *Asaiæ*; 34:22 *Sellumi Thocoathi filii, Hasræ*; 35:8 *Iehiel*; 35:9
  *Chonenias*, *Nathanael*, *Hasabias*, *Ieiel*, *Iozabadus*.

## Paragraph indents and drop capitals

Indented lines: 3284 (33:32 *Tum de eius precatione*), 3372 (34:14 *In depromenda*), 3401 (34:21 *Tum Helcias*), 3435
(34:29 *Hæc res*). Drop capitals: **I** of *IOsias* (3307; 3307–3309 set in beside it), **E** of *EGit* (3464;
3464–3466 beside it; the vote's `TT^Git`, `■^`, `•^-^` were the initial's pieces). Not indented: 3258 *Deinde*, 3276
*De reliquis*, 3361 *Faciebant*, 3499 *Helcias*.

## Footnotes, G./L./H. marks and asterisks

- ***H.*** at 3253, closing the Prayer of Manasses (*sempiterna. Amen. H.*): kept. It answers the *L.* at its start
  (reader 11, row 3195).
- No footnotes, no *G.* or *L.* marks, no asterisks on 524–526.

## Lost, added, removed rows

- Removed: 3279–3280 (running head of 524), 3477 (running head of 526, col. 1 half, `rflNflLirUMtlNUN`).
- Added: `+ 524 1 900 % Manas` (catchword).
- No text line lost, joined or moved. Rows 3246–3247 were mis-split by the OCR (`inquam, eorum, quo-` / `s, ex fere in
  me …`); the page has *inquam, eorum, quos peccasse pœ-* / *nitet, exsere in me tuam bonitatem*: corrected in place.

## Wording doubts (1738 against 1750)

- **35:14 (3528)** 1738 *sacrificia et adipes et noctem vsque* (clear *et*); 1750 *et adipes ad noctem vsque*. 1738
  looks misprinted (*ad noctem*, "until night"); kept as printed.
- 34:21 (3401) 1738 *Tum Helcias*; 1750 OCR *"Dum Helcias* (probably the OCR).
- 33:28 (3272) 1738 *vt* with the *t* faint (above); 1750 *vt*.
- Otherwise punctuation and spelling only: 34:27 *Ioua, Deus* (1750 no comma), 35:3 *doctoribus, Iouæ* (1750 no comma),
  34:15 *tradidit.* (both); 1750's *ae*, *v* for *u*, OCR noise.

## Omission check (against KJV/BSB, and the Vulgate for the prayer)

The prayer (1738 33:20–25) against the Vulgate's *Oratio Manassæ* 10b–15: all clauses present. 33:13b–35:14 against
the KJV: all clauses present. Castellio's renderings, not losses: 33:14 "and compassed about Ophel, and raised it up a
very great height" as *circumque Ophel: eumque murum fecit altissimum*; 33:16 "peace offerings and thank offerings" as
*pro salute et grati animi sacrificia*; 33:19 "among the sayings of the seers" as *in libro Hozais*; 34:6 "with their
mattocks round about" as *desertis circumquaque locis*; 34:12 "all that could skill of instruments of musick" as
*musicorum organorum erant periti*; 34:22 "to that effect" as *rem exponunt*; 34:31 "stood in his place" as *in pulpito
stans*; 35:8 "rulers of the house of God" as *æditimi*; 35:12 "And so did they with the oxen" as *Atque ita in bubus
factum est*.

## Uncertain readings and how settled

- **33:28** at *eumque* (3262): the numeral *28* stands beside *eumque murum fecit altissimum.* (clear; 1750 the same),
  but if 1738 runs KJV + 13 here (29 = KJV 16, 30 = 17), 28 should be KJV 15 *deos peregrinos* (3264, two lines lower),
  and KJV 14b "put captains" = *Item militiæ* (3263). Written where the numeral stands. **Please confirm.**
- **34:10** at *Hierosolymam reuerterunt* (3350): the numeral stands beside *rant, Hierosolymam reuerte-* (opening
  mid-word; no break on the line above); placed after *rant,* and the wide space. KJV 10 begins "And they put it in
  the hand" = *eamque tradiderunt* (3351). **Please confirm.**
- **35:6** at *lustratique* (3486): the sliver stands beside *immolarent, lustratique, co-*; placed at the break after
  the comma and wide space. KJV 6 begins "So kill the passover" = *et pascha immolarent* (3485).
- **34:24** at *sic dicit Ioua: ego sum* (3409), by the sense rather than at *ego* after the wide space.
- **33:32–35 and 34:2–6** lost in the fold: 32–35 by 1750, 2–6 by the sense. **35:10, 12, 13** not seen: by the sense.
- 3282 the mark over *Israelitarum*'s *I* (above).
- 3324 *sparsit:* and 3323 *sepulcra,*: the stops are in the fold; written with 1750's.
- Zoomed at 3–8×: *vt* (3272), *salute et*, *tradidit.*, *Thoco-*, *Israelitarum*, the fold strips of 524 and 526.

## Summary

301 rows of the vote's range (3228–3528) read; 3 removed (3279–3280, 3477: running heads); 1 added (catchword
*Manas*); 299 rows written (with the header, 300 lines); 245 rows changed from the vote (verse numbers, ſ/f, OCR
letters, the drop capitals, the catchword *ram*).

---

# Reader 13: rows 3529–3705 (2 Chr 35:14 *occupatis* – 36:23 *secundo Ioua, eius Deo.*), leaves 527–528

Every row was read on the whole page images (`1738-page-0527/0528.jpg`): each column cut into bands at 1.45–1.5×,
the gutter strip of 527 col. 0 and the fold strip of 528 col. 1 at 1.0–1.2×, the left edge of 527 col. 1 again (the
first bands cut its line starts), and doubtful marks at 3–6×. 1750 (`sources/archive/1750/text.txt` lines
65130–65395) was used only as a check on wording and on margin numbers lost in 1738's gutter and fold. Verse
numbering continues from reader 12 (35:14 *Deinde*, row 3525). The vote's leaf/column/line labels match the pages
line for line.

## Leaves and what is on them

- **527** (p. 455, recto; running head *Cap. 35. 36. LIBER II.*, not in the vote): col. 0 rows 3529–3579 (35:14
  *occupatis* – 35:24 *in patrio sepulcreto*); col. 1 rows 3580–3593 (35:24 *conditur* – 35:26 *Iudææ.*), rule,
  **CAPVT XXXVI.** (row 3594 `\c 36`, kept), the nine-line italic summary (*Ioachazi regnum breuissimum. Populi mulcta
  per Pharaonem. Eliacimus, et idem Ioacimus rex. … Cyri decretum de fano reficiendo.*): its first line is not in the
  vote, lines 2–9 are rows **3595–3603 → removed** (the vote had put `#1` on 3595), then rows 3604–3628 (36:1 *IN* –
  36:8 *flagitiis,*). Foot: signature *F f 4*, catchword *et* (528 begins *et quibus*) → added `+ 527 1 900 % F f 4 et`.
- **528** (p. 456, verso; running head *PARALIPOMENON Cap. 36.*; its col. 1 half is row **3667** `uap. ge#` →
  **removed**): col. 0 rows 3629–3666 (36:8 *et quibus* – 36:17 *concitus in*), then the footnote *c) octauum
  decimum.* → added `+ 528 0 900`; col. 1 rows 3668–3705 (36:17 *suos Ioua* – 36:23 *secundo Ioua, eius Deo.*).

**The end of the book (528).** Col. 1 ends with *secundo Ioua, eius Deo.* (row 3705) about two-thirds down the page;
col. 0 ends three lines lower with *concitus in* and the footnote. Below both columns: **no rule, no *FINIS***, a large
woodcut tailpiece across the page (a winged cherub's head between two crossed trumpets, acanthus scrolls either
side, a pendant below), and at the foot right the catchword ***ESDRAE*** (leaf 529 begins *ESDRAE LIBER I.*) → added
`+ 528 1 900 % ESDRAE`. No signature on 528. Nothing on the page after *Deo.* is 2 Chronicles' text.

**Chapter rows.** `\c 36` (3594) stands where the page's *CAPVT XXXVI.* stands (527 col. 1): kept.

## Verse numbers

Margins: **527 col. 0 on the left, in the gutter**: slivers only, beside rows 3531 (*1*, of 15), 3555 (a hairline,
20), 3567 (a tip, 22), 3572 (*3*, of 23), 3575 (*4*, of 24); 16–19 and 21 not seen. **527 col. 1 on the right,
clear** (25, 26; 36:1–8). **528 col. 0 on the left, clear** (9–17). **528 col. 1 on the right, in the fold: every
numeral lost** (the fold strip shows none); 18–23 placed by 1750 and the sense.

- **Ch. 35** (from v. 15; **1738 numbers 26 verses, KJV 27**): **15** *Cantores* (3531; sliver *1* beside *pararunt.
  Cantores*, after the full stop and wide space), **16** *Ita instructo* (3539; not seen, by sense: KJV 16 "So all
  the service"; wide space after *rabant.*), **17** *egerunt tum* (3543, line start; not seen, by sense: KJV 17),
  **18** *quale pascha* (3545, line start; not seen, by sense: KJV 18 "And there was no passover like"), **19** *At-/que
  hoc* (3551; not seen, by sense: KJV 19 "In the eighteenth year"; wide space before *At-*), **20** *Posteaquam* (3555,
  indented; hairline sliver), **21** *misit ad eum* (3560; not seen, by sense: KJV 21 "But he sent ambassadors"),
  **22** *Sed Iosias* (3567, line start; sliver; 1750 *22* beside *perdat, Sed Iosias*), **23** *Ibi iaculatis* (3572;
  sliver *3*), **24** *Ita trans-/latus* (3575; sliver *4*), **25** *Condidit* (3582, line start; clear), **26** *De
  reliquis* (3588; clear). 1738 26 = KJV 26–27 (*De reliquis … tum de eius gestis, a primis ad vltima* in one verse;
  1750 the same: *25 Condidit*, *26 … De reliquis*). For whoever versifies the chapter.
- **Ch. 36** (23 verses, as KJV, though not verse for verse at 2 and 4): **1** *IN* (3604, drop capital), **2** *qui
  quum* (3607: the numeral stands beside *tis agens vicesimum tertium: qui*, which opens mid-word, but the line above
  (*Ioachazus eius filius annum æta-*) has no break, so the verse begins at the colon and wide space within the
  numeral's own line. KJV 2 begins with the age "Jehoahaz was twenty and three years old", which 1738 keeps in v. 1),
  **3** *et multata* (3610, after the wide space), **4** *captumque Ioachazum* (3615, after the wide space; KJV 4b
  "And Necho took Jehoahaz"; 1738 3 thus = KJV 3–4a), **5** *Is Ioacimus* (3617, indented), **6** *Aduersus* (3621),
  **7** *et partem* (3624), **8** *De reliquis* (3627), **9** *Ei successit* (3632, indented), **10** *Is quum* (3634),
  **11** *Sedecias* (3643), **12** *et contra Iouæ* (3646), **13** *sed contra* (3649), **14** *Omnes* (3654), **15**
  *Quumque* (3660, indented), **16** *illi* (3663), **17** *donec tandem* (3666), **18** *omnibusque in* (3673; see
  uncertain readings), **19** *Fanum* (3678), **20** *Si qui* (3682, line start), **21** *vt id* (3685), **22** *Anno
  autem* (3692, indented), **23** *sic dicit Cyrus* (3698). 18–23 in the fold: 18, 19, 20, 21 by 1750's margin (*18*
  beside *parcens, omnibusque in*, *19* beside *Fanum igni*, *20* beside *… corrupta sunt. Si*, *21* beside *viguit
  regnum Persicum: vt id*) and the wide spaces 1738 sets at each; 22 and 23 by the sense (KJV 22 "Now in the first
  year of Cyrus", 23 "Thus saith Cyrus") and the indent / wide space.

The vote's numbers were mostly wrong (`#1` in the summary, `#2`–`#8` and `#3`–`#8` misplaced, `9`, `5`, `7` read
into the text as letters); every one placed again.

## Letters lost in the gutter or fold

None. 527 col. 0's line starts and 528 col. 1's line ends are whole; only margin numerals are lost (above).

## Misprints, odd forms and marks kept as printed

- **Accents**: none seen on 527–528.
- **36:9** *octauum* with footnote *c) octauum decimum.* (Ioachin's age; see footnotes).
- *Iudææ* (genitive, with two æ) at 3562, 3593, 3612, 3631, 3642; *Iudæa* (ablative) at 3702; *Iudæi* 3550.
- No space after the comma (kept): 3660 *Ioua,eorum*, 3668 *irremediabili,immisit*, 3680 *combusta,omnia-*.
- Set tight, space written: 3543 *egerunt tum*, 3546 *erat a*, 3549 *et sacerdotes*, 3563 *iam non*, 3612 *Iudææ et*,
  3623 *vinctumque*, 3642 *Iudææ et* (the *e* of *et* battered, looks *ct*).
- 3616 *Aegyptum.*: the *u* and *m* spaced apart (*Aegyptu m.*): one word, written *Aegyptum.*
- 3649 *monebatur*: an ink blot over *ba*; read by the word (1750 *monebatur*).
- 3637 *et dies*: the *e* blotted; read by the word.
- 3635 *voluntatem*: a small speck between *o* and *l* (the vote's `vo'luntatem`); not a mark, written plain.
- 3536 *eorum su-*: the final *m* of *eorum* has a curled foot that looks like *;* at 1×; at 6× there is no separate
  dot, and no stop fits the sense (1750 *eorum fu-*): written plain *eorum*.
- 3639 *Babylonem cum*: a straight vertical bar from ascender to descender stands before *cum* (the vote read it as
  *(*). At 5× it is straight, not curved, and there is no closing parenthesis anywhere in the verse: an inked spacer
  (a risen quad), not a parenthesis. Written plain. **Please look.**
- 3666 *bant; donec*: a small dot before *donec* in the wide space (the vote's `•`), at baseline height; a speck or
  risen space. Written plain.
- 3621 *dit, Aduersus*: a comma after *offen-/dit* (low, comma-shaped; 1750 *dit.*). Kept as printed.
- 3578 *inuehitur:* a colon (the vote's `:.`).
- 3531 *pararunt.* a full stop (vote `pararunt,`).
- Names as printed: 35:15 *Asapho*, *Hemanis*, *Ieduthunis*; 35:20 *Charcamim*, *Necho*; 35:22 *Mageddonem*; 36:2
  *Ioachazus*; 36:4 *Eliacimum*, *Ioacimum*, *Ioachazum*; 36:9 *Ioachin*; 36:10 *Sedeciam*.

## Paragraph indents and drop capitals

Indented lines: 3555 (35:20 *Posteaquam*), 3617 (36:5 *Is Ioacimus*), 3632 (36:9 *Ei successit*), 3660 (36:15
*Quumque*), 3692 (36:22 *Anno autem*). Drop capital: **I** of *IN* (3604; *N* in capitals, so written *IN*; 3604–3606
set in beside it; the vote lost *Ioachazus* in 3606). Not indented: 3567 *Sed Iosias*, 3582 *Condidit*, 3643
*Sedecias*, 3682 *Si qui*.

## Footnotes, G./L./H. marks and asterisks

- **Footnote c)** at the foot of 528 col. 0: *c) octauum decimum.* (italic *c)*). It hangs on ***octauum*** (row 3634,
  36:9 Ioachin's age): the letter *c* stands at the end of the line above, after *agens* (row 3633), and was taken out
  of that row. (The Hebrew of 2 Chr 36:9 has "eight", 2 Kgs 24:8 "eighteen"; the note gives the latter.) Added as
  `+ 528 0 900 % c) octauum decimum.`
- **Asterisk** with no footnote, taken out: row 3629 *præditus,\** (36:8, after the comma at the line's end).
- The vote's `*` at the start of 3536 (*\* portam*) is not on the page (gutter noise): nothing removed there.
- No *G.*, *L.* or *H.* marks on 527–528.

## Lost, added, removed rows

- Removed (10): 3595–3603 (ch. 36's italic summary, lines 2–9), 3667 (running head of 528, col. 1 half).
- Added (3): `+ 527 1 900 % F f 4 et` (signature and catchword), `+ 528 0 900 % c) octauum decimum.` (footnote), `+ 528
  1 900 % ESDRAE` (catchword below the tailpiece).
- No text line lost, joined or moved. **Words the vote lost, restored from the page**: 3606 *Ioachazus*; 3680
  *combusta* (vote `splendida aedificia omniaqu-` / `e elegantia`: the page has *splendida ædificia combusta,omnia-* /
  *que elegantia*; 1750 *combufta, omniaque* too).

## Wording doubts (1738 against 1750)

None beyond spelling, punctuation and OCR noise. Checked: 35:15 *et Asaphi*, 35:21 *a Deo properare iussus*, 35:22
*venit in certamen in campum* (1750 *certamen, in*), 36:6 *dit,* (1750 *dit.*), 36:9 *octauum* (both; 1738's note
*octauum decimum*), 36:10 *et dies decem*, 36:12 *Iouæ Dei sui*, 36:19 *combusta*, 36:23 *secundo Ioua, eius Deo*
(1750 OCR *fecundo Ipua eius / co.*, noise). Nothing looks misprinted against the sense.

## Omission check (against KJV/BSB)

35:14b–36:23 read verse by verse against the KJV: all clauses present. Castellio's renderings, not losses: 35:21
"this day" not rendered (*iam non ego te*); **35:22 "but disguised himself" is not on the page**: 1738 has *Sed Iosias
ab illo inuadendo non destitit: verum cum illo dimicandi auidus*, which renders the clause as eagerness to fight (cf.
the Septuagint's "strengthened himself"), not a lost line; 36:5 "did that which was evil" as *Iouam Deum suum
offendit*; 36:8 "that which was found in him" as *quibus fuerit moribus præditus*; 36:10 "when the year was expired"
as *ineunte vere*; 36:15 "rising up betimes, and sending" as *sedulo missitaret*; 36:22 "stirred up the spirit of
Cyrus" as *instinctu Iouæ*; 36:23 "The LORD his God be with him, and let him go up" as *proficiscatur sane, secundo
Ioua, eius Deo*.

## Uncertain readings and how settled

- **36:18** at *omnibusque in eius potestatem traditis* (3673): margin lost in the fold. KJV 17 ends "he gave them
  all into his hand", 18 begins "And all the vessels" (= *omnia fani … vasa*, 3674). Placed at *omnibusque* by
  1750's margin (*18* beside *parcens, omnibusque in*, where *omnia fani* is on its next line) and 1738's wide space
  after *parcens,*. **Please confirm.**
- **35:16–19, 21** and **36:22–23**: no numeral seen; by the sense and the wide spaces (above).
- **36:2** at *qui* within the numeral's line (above).
- 3639 the bar before *cum* (inked spacer, written plain); 3536 *eorum* (no stop); 3666 the dot before *donec*.
- Zoomed at 3–6×: *eorum su-* (3536), the bar before *cum* (3639), *bant; donec* (3666), the gutter strip of 527 col.
  0, the fold strip of 528 col. 1.

## Summary

177 rows of the vote's range (3529–3705) read; 10 removed (3595–3603 summary, 3667 running head); 3 added
(signature/catchword *F f 4 et*, footnote *c)*, catchword *ESDRAE*); 170 rows written (with the header, 171 lines);
128 rows changed from the vote (verse numbers, ſ/f, æ, OCR letters, the drop capital, the asterisk and note letter
taken out, *Ioachazus* and *combusta* restored).

---

