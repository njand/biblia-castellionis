# Ezra 1–10, phase 1: the readers' notes

The four readers' notes as written (2026-11-26), two or three leaves each, for `ezra1-10-transcription.md`. Row numbers
are those of `data/witnesses/read-1738/Ezra1-10.voted.tsv` (and of the `row` column of `Ezra1-10.corrections.tsv`);
verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and `merge.py` are in `data/review/ezra1-10-readers/`;
the aligner's report is `align-1.md` there.

## Settled by Claude at the merge (2026-11-26/27)

Each looked at on the reading sheet (`sources/archive/crops/sheets/lines/Ezra1-10.voted-NNN.jpg`) or the page image
(`sources/archive/crops/1738-page-0LLL.jpg`, cut and enlarged).

- **Readers' asks, looked at and kept**: row 11 *rex;* (1:2, a semicolon: the lower mark has a tail), row 520 *et*
  (6:16: the *t*'s top broken, its foot printed; the vote's *er*), row 923 *Deo,gloriam* (10:11, a comma set tight).
  The other asks (rows 46, 235, 319, 532, 536, 642, 777, 800, 807, 879, 999) are left as the readers read them at
  8–10×; none was looked at again.
- **Paragraphs**: the hOCR's indents and the readers' agree but at two places, both seen on the page: row 484
  (*ne opus intermittatur.*, 6:9 in 1738's numbering; leaf 534 col. 0 line 8) is flush, not indented (the hOCR's
  paragraph taken out); row 508 (*Tum Thathanais*, 6:13) is indented (added). Rows in `data/decisions/Ezra.orig.tsv`.
- **Row 777 *omnia ad-* / *numerum*** (8:34 in 1738's numbering): the page prints a hyphen after the whole word *ad*;
  `orig --read-lines` joins at a printed hyphen, so the printed text reads *adnumerum*. A question for Nathan
  (`ezra1-10-transcription.md`).
- **Verse starts** placed by the readers a line from the margin numeral, or by sense where the gutter took the
  numeral, were left as they placed them: the aligner moved every verse to the KJV's starts in any case.
- **Signatures and catchwords** are kept as `%` rows, as every reader wrote them.

---

# Reader 01: rows 2–284 (Ezra 1:1 *ANNO* – 4:5 *atque in eos consultores*), leaves 529–531

Every row was read on the whole page images (`1738-page-0529/0530/0531.jpg`), each column cut into nine bands at 1.5×
with ffmpeg, the top strip of 530 and 531 cut separately, and 3–12× (contrast raised where needed) at doubtful
letters, stops and the margin numerals. The reading sheets were not needed: the vote's leaf/column/line labels match
the pages line for line (line counts checked per column: 529 col. 0 = 43 text lines, col. 1 = 9 + 34; 530 col. 0 = 48,
col. 1 = 43; 531 col. 0 = 51, col. 1 = 23 + 22). 1750 (`sources/archive/1750/text.txt` lines 65395–65905) was used
only as a check on wording and on the list numerals.

## Leaves and what is on them

- **529** (p. 457, recto, running head *Cap. 1.*): title *ESDRAE LIBER I.* across the page, *CAPVT I.* and its italic
  summary (*Cyri diuinus instinctus de instaurando Hierosolymæ fano, edictum. Restituta vasa.*) at the head of col. 0.
  Col. 0 rows 3–46 (1:1 *ANNO* – 1:9 *argen-*); col. 1 rows 48–56 (1:9 *teæ mille* – 1:11), rule, *CAPVT II.* and summary
  (*Redeuntium Hierosolymam duces. Collata pro fano dona.*), rows 59–91 (2:1 *ATque* – 2:19 *A Gibbare no-*). Foot:
  signature *Ff 5* under col. 1 and catchword *nagin-* (530 begins *naginta*): the vote's row 92 (`F f 5 uegii`) made
  `% Ff 5 nagin-`. **Rows removed**: 5 (`3LV:`, the OCR of the heading area above `\c 1`), 47 (`ESDRAE LIBER J.`, the
  title), 58 (`#1 profano dona.`, the last line of ch. 2's summary).
- **530** (p. 458, verso, *Cap. 2. 3.*): col. 0 rows 93–140 (2:19 *naginta* – 2:55 *ex A-*); col. 1 rows 141–183 (2:55
  *mi* – 2:70), rule, *CAPVT III.* and summary (*Ara noua, et sacrificia. Templi instauratio. Præfecti ad opus
  intenti.*; not in the vote). Foot: footnote *d)* set across the page foot (its call is in col. 1) → added
  `+ 530 1 900`; catchword *Iam-* under col. 1 (531 begins *IAmque*) → added `+ 530 1 901 % Iam-` after `\c 3`, as 2
  Chronicles' reader 05 placed catchwords after a chapter row. No signature (verso).
- **531** (p. 459, recto, *Cap. 3. 4.*): col. 0 rows 185–235 (3:1 *IAmque* – 3:10 *Quumque iaceren-*); col. 1 rows
  236–258 (3:10 *tur* – 3:13), rule, **CAPVT IIII.** and its three-line italic summary (*Aduersarii contra fani
  instauratores. Impedita fabricatio. Ad Artaxerxem aduersarii. Persuasus male rex contra pios.*), rows 263–284 (4:1
  *POstquam* – 4:5 *atque in eos consultores*). Foot: catchword *subor-* under col. 1 → added `+ 531 1 900 % subor-`.
  No signature seen.

**Chapter rows.** `\c 1` (row 2), `\c 2` (57), `\c 3` (184) stand where the page's *CAPVT* stand: kept. **`\c 4` added
on this leaf**: chapter 4's *CAPVT IIII.* is in 531 col. 1 after 3:13 *reddentibus.*; the vote had read the heading as
text (row 259 `capvt mi.`) and the summary as rows 260–262. Row 259 made `\c 4`; rows **260, 261, 262 removed** (the
summary). The vote's `#11 POstquam` (row 263) is 4:1. So reader 02's range (leaf 532) begins inside 4:5.

## Verse numbers

Margins: 529 col. 0 on the left, clear (1–9); 529 col. 1 on the right, clear (10–11; 2:1–19); 530 col. 0 on the left,
the tens digit sometimes cut by the crop edge but readable on the page (2:20–55); 530 col. 1 on the right, clear
(56–70); 531 col. 0 on the left, in the gutter (3:1–10: *2* a sliver, *10* only its *o*; the rest readable); 531 col. 1
on the right, clear (3:11–13; 4:1–5). No numeral misprinted. The vote's numbers were wrong from 1:2 on (1:5 and 1:7 read
as text `5 Tum`, `7 Tum`; ch. 2 off by up to six; ch. 3 shifted one or two; ch. 4 `#11`–`#14`); every `#N` placed again.

- **Ch. 1** (11, as KJV): **1** *ANNO* (3), **2** *sic* (10; the *2* beside *idque scriptum hoc modo: sic*, start after
  the colon and a wide space; KJV 2 "Thus saith Cyrus"), **3** *Si* (15), **4** *Atque* (21), **5** *Tum iudæarum* (28,
  indented), **6** *eisque* (34; *tanum:* then a wide space), **7** *Tum Cyrus* (39, indented), **8** *depromsit* (42;
  the *8* beside *sui templo posuerat, depromsit per*, a line opening mid-phrase; placed by sense, KJV 8 "Even those did
  Cyrus … bring forth"), **9** *phialæ* (46; the *9* beside *est: phialæ aureæ*, after the colon and a wide space), **10**
  *scyphi aurei* (49, line start), **11** *Omnium* (51).
  **For `versify`**: 1738 1:8 ends *quorum quidem numerus hic est:* (= KJV 9a "And this is the number of them"); 1:9 = KJV
  9b; the rest = KJV.
- **Ch. 2** (70, as KJV, divided otherwise in the lists). **1** *ATque* (59), **2** *qui quidem* (65), **3** *A Pharoso*
  (70), **4** *A Sephatia* (72, line start), **5** *Ab Ara* (73), **6** *A Phahatmoabo* (74), **7** *Ab Elamo* (76), **8**
  *A Zathu* (78), **9** *A Zachæo* (79), **10** *A Bani* (80), **11** *A Bebai* (81), **12** *Ab Azgado* (82), **13** *Ab*
  (83), **14** *Ab Beguai* (85, line start), **15** *Ab Adine* (86), **16** *Ab Atere* (87), **17** *A Besai* (88).
  **No numeral beside *A Iora* (89)**: the *18* and *19* stand half a line low, the *18* between the lines *tum
  duodecim. Ab Hasumo du-* and *centi viginti tres. A Gibbare no-*, the *19* between that line and the catchword. Placed
  **18** *Ab Hasumo* (90) and **19** *A Gibbare* (91): leaf 530 goes on with *20* beside *naginta quinque. A Bethlehemo*,
  so 1738's 17 holds Bezai and Jorah (KJV 17–18) and its numbers run one behind the KJV's. (1750 numbers *19* at *Ab
  Hasumo*, the KJV's.) Then, one numeral per line on 530 col. 0, each placed at the item that begins on its line:
  **20** *A Bethlehemo* (93), **21** *Netophaenses* (94), **22** *Anathotenses* (95), **23** *Ab Azmauetho* (96), **24**
  *A Cariathiarimo* (98, line start), **25** *Ab Harama* (100; *Machmantini* (101) has no numeral: in 25), **26**
  *Bethelenses* (102; the *26* beside *tum viginti duo. Bethelenses et*), **27** *A Nebone* (103; the *A* at the line's
  end), **28** *A Magbi* (105), **29** *Ab Elamo altero* (106), **30** *Ab Harimo* (107), **31** *A Lodadide* (108),
  **32** *A Ierechone* (110), **33** *A Senaa* (111), **34** *Sacerdotes* (112), **35** *Ab Emmere* (114), **36** *A
  Phashure* (116), **37** *Ab Harimo* (117), **38** *Leuitæ* (118), **39** *Cantores* (120), **40** *A ianitoribus*
  (122), **41** *Dedititii* (125), **42** *Ceroe* (127), **43** *Lebana* (128), **44** *Hagabo* (129), **45** *Giddele*
  (130), **46** *Rasine* (131), **47** *Vza* (132), **48** *Munimo* (133), **49** *Hacupha* (134), **50** *Mahira* (135),
  **51** *Sisara* (136), **52** *Tum Solomoniis* (137), **53** *Sopheretho* (138, line start), **54** *Iala* (138; the
  *54* beside *cone, Giddele, Saphatia, Hattile,*, a line opening mid-word, so the verse begins on the line above after
  the wide space before *Iala*), **55** *Phochereto* (140, line start). Col. 1: **56** *quorum* (141), **57** *A
  Thelmela* (144), **58** *non potuere* (146, line start), **59** *Dalaiæ* (148), **60** *Ex sacerdotum* (150), **61**
  *qui,* (152, line start), **62** *hi inquam* (154), **63** *vetiti* (157, line start; the vote had it at *vesci*),
  **64** *Totius* (159), **65** *præter* (162), **66** *Eorum* (165), **67** *cameli* (168, line start), **68** *Ex
  familiarum* (170), **69** *qui ad fanum* (173; the *69* beside *fuere, qui ad fanum in integrum*: placed after the
  comma, since *fuere* is the main verb of 68's sentence; please look if the line start is preferred), **70**
  *Consederunt* (179).
  **For `versify`** (1738 → KJV): 2:1–16 = KJV; 2:17 = KJV 17–18; 2:18–24 = KJV 19–25; 2:25 = KJV 26–27; 2:26–55 = KJV
  28–57, with the list lines dividing the names otherwise at 2:47–51 (1738 47 ends *Asna*, KJV 50 begins Asnah; 48 ends
  *Bacbuco*, 49 ends *Baslutho*, 50 ends *Barcomo*) and 2:52–53 (1738 52 = *Tum Solomoniis prognati, Sotai*, 53 =
  *Sopheretho, Pharuda*: both KJV 55); 2:56 = KJV 58; 2:57–58 = KJV 59 (58 at *non potuere*, "but they could not
  shew"); 2:59 = KJV 60; 2:60–61 = KJV 61 (61 at *qui, ducta*, "which took a wife"); 2:62–70 = KJV.
- **Ch. 3** (13, as KJV): **1** *IAmque* (185), **2** *et Iesua* (189, line start; numeral a sliver in the gutter), **3**
  *instructaque* (195; after *est:* and a wide space), **4** *et vm-/braculorum* (200; after *vespertina,* and a wide
  space; KJV 4 "They kept also the feast of tabernacles"), **5** *Deinde* (205), **6** *A primo die* (209), **7** *Itaque*
  (212), **8** *Anno* (219, indented), **9** *fueruntque* (229), **10** *Quumque* (235), **11** *Atque his* (241), **12**
  *Sed multi* (248), **13** *rursumque* (253; after *voce:* and a wide space, KJV 13 "So that the people could not
  discern" begins two lines lower at *ita vt*: for `versify`, 1738 3:13 = KJV 12b "and many shouted aloud for joy" + 13).
- **Ch. 4** (to 5): **1** *POstquam* (263), **2** *Zorobabelem* (266; after *instaurari:* and a wide space), **3**
  *Quibus* (274, indented), **4** *Ita factum* (282, line start), **5** *atque in eos* (284; after *rent,* and a wide
  space).

## Letters lost in the gutter

None in the text. On 531 col. 0 the margin numerals *2* and *10* are mostly lost in the gutter (placed by the slivers,
the sequence and the sense).

## Misprints and odd forms kept as printed

- 1738's forms: 1:8 *Sasbasari*, 1:11 *Sasbasar*, 1:9 *phialæ*, 1:6 *supellectile* (ct ligature), *strenis*, 1:2
  *cælestis*; 2:2 *Zorobabele, Iesua, Nehemia, Saraia, Reeleia, Mardochæo, Belsane, Mesphare, Beguai, Rehumo, Baana*;
  2:6 *Phahatmoabo ex Iesuaioabi* (one word each), 2:16 *Ab Atere ex Ezechia*, 2:14 *Ab Beguai*, 2:25 *A Cariathiarimo
  Cephirani et Berothenses*, 2:25 *Machmantini* (1750 *Machamantini*), **2:26 *Hajenses* with a j** (the stem drops
  below the line, 8×; 1750 *Hajenies*), 2:27 *Nebone*, 2:31 *A Lodadide et Onone*, 2:33 *Senaa*, 2:36 *Phashure*, 2:38
  *Odauiæ*, 2:40 *ianitoribus* lower case, *Hatita*, 2:42 *Ceroe* (no diaeresis, 1750 *Ceroë*), 2:44 *Samlai* (1750
  OCR *Samali*), 2:47 *Vza*, 2:52 *Sotai* (vote *Serai*), 2:55 *Phochereto* (1750 *Phocheretho*), *Sebaimenses, ex
  Ami*, 2:57 *Thelmela* (1750 *Thelelma*), 2:63 *Atersatha*, *exsisteret*, 3:1 *Iosedeci*, 3:7 *mare iopicum* lower case,
  3:5 *sollemnitatum* (1750 *solemnitatum*), 3:6 *cœperunt* with *œ*, 3:9 *Henadabo*, 4:2 *Esarhaddonis*, 4:3
  *israeliticarum* lower case; 1:5 *iudæarum et beniamiticarum* lower case; *hierosolymitanum* lower case throughout.
- Commas without a following space, kept: 1:8 *rauit,quorum* (row 45), 2:2 *Zorobabele,Iesua,* and *Nehemia,Saraia,*
  (row 66; a space after *Iesua,*), 2:69 *millia,argenti* (177), 3:1 *oppidis,conuenit* (187), 3:6 *sacrificia,nondum*
  (211).
- Tight settings given their space: row 4 *vt accideret*, 13 *Ioua Deus cælestis*, 100 *Harama et Gaba*, 124 *a
  Sobai*, 217 *erat a Cyro*, 220 *eorum ad fanum*, 245 *laudatione iaciendis*.
- Spaces before stops dropped (e.g. 16 *est ,*, 25 *bestiis ,*, 37 *strenis ,*, 138 *Pharuda ,*, 139 *Giddele ,*, 141
  *mi :*); in the footnote *( adhibito* and *erat )* written *(adhibito*, *erat)*.
- **Stray marks, not written**: row 66 hooks under the last *e* of *Zorobabele* and the first *e* of *Nehemia* (like the
  hooks other readers saw on these leaves); row 206 a small stroke over the *e* of the second *et* (*nouiluniorum, et*;
  6×: a speck or a stray grave, not 1738's practice on *et*); row 236 an inked vertical (a raised space) between
  *fundamenta* and *cel-*; row 284 two dots under the space before *consultores*; the footnote's *essent* has a hook
  under the *t*.
- **Row 48 *mille***: the second *l* has a flag at its top right like a long s, but no nub on the left at x-height
  (12×, compared with the *ſ* of *scyphi* below): a damaged *l*, written *mille*.

## Paragraph indents and drop capitals

Indented lines: rows **28** (*Tum iudæarum*, 1:5), **39** (*Tum Cyrus*, 1:7), **219** (*Anno autem secundo*, 3:8),
**274** (*Quibus Zorobabel*, 4:3). No others (all six columns checked at the left edge; 530 col. 0's flush lines without
a numeral look indented at small scale but are not). Drop capitals: row 3 *ANNO* (A over four lines, the rest in
capitals), 59 *ATque* (A over three lines), 185 *IAmque* (I over three lines), 263 *POstquam* (P over three lines).

## Footnotes

- **d)** at the foot of leaf 530, set across both columns: `% d) qui ex Dei oraculo (adhibito Aharonis monili, in quo
  CLARITAS ET INTEGRITAS scriptum erat) sciscitaretur, an illi ex sacerdotum genere essent` (*CLARITAS ET INTEGRITAS*
  in capitals; **no full stop after *essent*** at 5×, only a hook under the *t*; *Aharonis* with a broken *h*). Its call,
  a small italic *d*, stands in row **158** between ***pontifex*** and *cla-/ritatis* (2:63, "till there stood up a
  priest with Urim and with Thummim"): taken out of the text row. Placed as `+ 530 1 900` after row 183 (col. 1's last
  text row), before `\c 3`.

## G./L./H. marks and asterisks

None.

## Rows lost, added, removed

- Removed (6): 5 (heading-area OCR), 47 (book title), 58 (ch. 2 summary), 260–262 (ch. 4 summary).
- Changed into chapter or catchword rows: 259 `capvt mi.` → `\c 4`; 92 `F f 5 uegii` → `% Ff 5 nagin-`.
- Added (3): `+ 530 1 900` footnote *d)*, `+ 530 1 901 % Iam-` (catchword), `+ 531 1 900 % subor-` (catchword).
- No text line lost; no line joined by the OCR (the vote's row 101–102 split *Machmantini ce-/ntum* corrected to
  *cen-/tum*, as printed).

## Wording doubts (1738 against 1750)

- **3:3 *terrore a ceterarum regionum nationibus*** (1738) – *ceterorum* (1750). 1738 printed *ceterarum* (the *c*
  partly blotted, the ending clear).
- **3:5 *sollemnitatum*** (1738, *sol-/lemnitatum*) – *solemnitatum* (1750). Spelling.
- **2:57 *Thelmela*** (1738) – *Thelelma* (1750). 2:55 *Phochereto* – *Phocheretho*. 2:25 *Machmantini* –
  *Machamantini*.
- **4:5** (crossing into reader 02's range): 1738 row 284 *atque in eos consultores* / row 285 *subornarent, qui
  consilium dissoluerent*; 1750 *qui eorum consilium dissoluerent*. Reader 02 should check whether 1738 lacks *eorum*.
- Punctuation only: 1:2 *rex;* – *rex:*; 1:4 *conterranei argento* – *conterranei, argento*; 1:4 *hierosolymitanum:* –
  *…num.*; 1:6 *finitimi argentea* – *finitimi, argentea*; *strenis, præter omnia, quæ* – no commas; 1:9 *triginta;* –
  *triginta:*; 1:11 *summa est, quinque* – no comma; 2:2 *Hominum, inquam,* – no commas; 2:59 *ostendere, an* – no comma;
  2:61 *qui, ducta* – *qui ducta*; 2:69 *fuere, qui* – *fuere qui*; 3:1 *oppidis,conuenit* – *oppidis; conuenit*; 3:4
  *postulabat,* – *postulabat;*; 3:5 *omnium, qui* – no comma; 3:6 *sacrificia,nondum* – no comma; 3:7 *potionemque,* –
  *potionemque;*; 3:9 *faciebant;* – *faciebant:*; *Leuitæ, Quumque* – *Leuitae. Quumque*; 3:12 *templum, spectantibus
  ipsis, fundaretur* – no commas; 4:3 *Iesua reliquique* – *Iesua, reliquique*.
- Otherwise spelling (1750 *ae* for *æ*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 1:1–4:5a read against the KJV. Castellio's renderings, not losses: 1:1 "stirred up the spirit of Cyrus" as
*instinctu Iouæ*; 1:4 "the freewill offering" as *voluntaria munera*; 1:6 "precious things" as *strenis*; 1:9
"chargers" as *phialæ*, "knives" as *cultri*; 2:31 Lod, Hadid and Ono as *A Lodadide et Onone* (two names); 2:55/57
"Pochereth of Zebaim, Ami" as *Phochereto, Sebaimenses, ex Ami*; 2:63 "Urim and Thummim" as *pontifex claritatis et
integritatis* (footnote *d)*); 2:63 "the Tirshatha" as *Atersatha*; 3:4 "the feast of tabernacles" as *vmbraculorum
festum*; 3:10 "after the ordinance of David" as *auctore Dauide*; 4:1 "the children of the captivity" as *captiuis*.
Every name and numeral of ch. 2 is present and matches the KJV (counted: eleven leaders; the 33 families and towns of
2:3–35 with their numbers; four priestly houses; Levites, singers, the six porters' houses; the 35 Nethinim; the ten
names of Solomon's servants; 392; Tel-melah's five names; 652; the three priestly houses; 42,360; 7,337 and 200; 736,
245, 435, 6,720; 61,000 drams, 5,000 pounds, 100 garments). Every clause of 1:1–11, 2:1–70, 3:1–13 and 4:1–5a is present.
No clause the page has is missing from my reading.

## Uncertain readings and how settled (please look)

- **Row 11 *rex;* and row 46 *triginta;***: the lower point of each is taller than a dot and runs a little below the line
  (8×), unlike the round points of *est :* (row 46) and *modo:* (row 10); read as semicolons. 1750 has colons at both.
  Leaf 529 col. 0, lines 40 and 75.
- **Row 235 *Leuitæ,***: the point after *Leuitæ* has a faint tail below the line (6×), so a comma, though *Quumque*
  follows with a capital (1750 *Leuitae.*). Leaf 531 col. 0, line 54.
- **Rows 90–91, 2:18–19**: numerals set half a line low (above); placed at *Ab Hasumo* and *A Gibbare*.
- **2:69 at *qui ad fanum*** (row 173) rather than the line start *fuere*.
- Row 48 *mille* (damaged *l*, above); rows 89 *duodecim.* and 91 *tres.* (full stops with small tails, 6×; the vote had
  *tres,*).

## Summary

283 rows of the vote's range (2–284) read; 6 removed (5, 47, 58, 260, 261, 262); 3 added (footnote *d)*, catchwords
*Iam-* and *subor-*); 280 rows written (with the header, 281 lines); 211 rows changed from the vote (including `\c 4`
and the signature row).

---

# Reader 02: rows 285–576 (Ezra 4:5 *subornarent* – 7:7 *studium atque exsecutionem, ve-*), leaves 532–534

Every row was read on the whole page images (`1738-page-0532/0533/0534.jpg`), each column cut into seven bands at 1.3×
with ffmpeg, and at 3–8× for doubtful letters, stops, specks and the margin numerals; 532 col. 1's gutter margin was
cut separately with raised contrast for the numeral fragments. The reading sheets (021–041) were checked against the
row labels: the vote's leaf/column/line labels match the pages line for line (532 col. 0 = 52 lines, col. 1 = 33 + 11
after *CAPVT V.*; 533 col. 0 = 51, col. 1 = 14 + 30 after *CAPVT VI.*; 534 col. 0 = 51, col. 1 = 18 + 26 after
*CAPVT VII.*). 1750 (`sources/archive/1750/text.txt` lines 65880–66360) was used only as a check on wording and margin
numbers. Verse numbering continues from reader 01 (4:5 *Atque in eos consultores* on leaf 531).

## Leaves and what is on them

- **532** (p. 460, verso, running head *LIBER I. Cap. 4. 5.*, not in the vote): col. 0 rows 285–336 (4:5 *subornarent*
  – 4:15 *Syria nihil iuris habeas.*); col. 1 rows 337–369 (4:16 *Tum rex Rehumo* – 4:24 *Darii Persarum regis.*),
  rule, *CAPVT V.* and its italic summary (*Zorobabelis, ac Iesuæ studium in templi instauratione. Prætores ad regem
  Darium rursum de instauratoribus probis. Ad eumdem prætorum consilium.*; not in the vote, nothing removed), `\c 5`
  (row 370), rows 371–381 (5:1 *VAticinantibus* – 5:3 *Eo tempore venerunt ad nos*). Foot: catchword *Tha-* under
  col. 1 → added `+ 532 1 900 % Tha-`. No signature (verso). **No *CAPVT IIII.* on this leaf**: chapter 4 begins on
  leaf 531 (reader 01's), so no `\c 4` row is mine.
- **533** (p. 461, recto, *Cap. 5. 6. ESDRAE*): col. 0 rows 382–432 (5:3 *Thathanais* – 5:14 *basari, (quem
  prætorem fecerat,)*); col. 1 rows 433–446 (5:14 *traditis* – 5:17 *sententiam.*), rule, *CAPVT VI.* and summary
  (*Cyri decretum inuentum pro fani constructione. Darii mandatum de reficiendo fano. Pascha reducum Hierosolymæ
  celebratum.*), `\c 6` (row 447), rows 450–479 (6:1 *TVnc* – 6:8 *vt ita cum istis Iudææ senatoribus*). Foot:
  catchword *ad* → added `+ 533 1 900 % ad`. No signature seen (the foot of both columns looked at).
- **534** (p. 462, verso, *LIBER I. Cap. 6. 7.*): col. 0 rows 480–530 (6:8 *ad istius* – 6:18 *ex libri*); col. 1 rows
  531–548 (6:18 *Mosis præscripto* – 6:22 *iuuandos.*), rule, *CAPVT VII.* and summary (*Esdræ sacerdotis Babylone
  profectio, pietas mira. Artaxerxis ad Esdram litteræ benignæ.*), `\c 7` (row 549), rows 551–576 (7:1 *POst* – 7:7
  *studium atque exsecutionem, ve-*). Foot: catchword *rum* → added `+ 534 1 900 % rum`. No signature (verso).

**Chapter rows.** `\c 5` (370), `\c 6` (447), `\c 7` (549) stand where the page's *CAPVT V./VI./VII.* stand: kept.
**Rows removed (3)**: 448 (`#1 fimo. Pa/cba reducum Hicrofolyvut ce-`) and 449 (`leb return.`), the OCR's reading of
the last two lines of chapter 6's italic summary (*fano. Pascha reducum Hierosolymæ ce-/lebratum.*); 550 (`#1
btnigng.`), the last word of chapter 7's summary (*benignæ.*). Their `#1`s moved to 450 *TVnc* and 551 *POst*.

## Verse numbers

Margins: 532 col. 0 on the left, clear; **532 col. 1 on the right, in the gutter**: 4:16–4:24's second digits cut to
a sliver (16 `1(`, 17 `1'`, 18 `1:`, 19 `1!`, 20 `2(`, 21 `2!`, 22 `2:`, 23 `2:`, 24 `2,`), placed by the first
digit, the sliver, the sequence and the sense (1750 numbers every one at the same place); after *CAPVT V.* (1–3) clear.
533 col. 0 on the left and col. 1 on the right, clear; 534 col. 0 on the left, clear; 534 col. 1 on the right, partly
in the gutter (19 `1,`, 20 `2(`, 21 `2!`, 22 `2:`; 7:1–7 clear). No numeral misprinted. The vote's numbers were off by
nine in ch. 4 (it counted on from reader 01's range), lost or stray in chs. 5–7 (`#7 2 Deus`, `#8 3 Tum`, `#1 fimo`,
`#1 btnigng.`, `#5 tam, pro-`); every `#N` placed again.

- **Ch. 4** (from 6; 24, as KJV, divided otherwise): **6** *Atque in* (288; the *6* beside *Darii Persarum regis.
  Atque in*, after the stop and wide space), **7** *ac tem-/poribus* (291): the *7* stands beside *poribus Artaxerxis*,
  a line opening mid-word; the start is on the line above after *criminationem,* and a wide space (KJV 7 "And in the
  days of Artaxerxes"). **8** *Item Re-/humus* (296), **9** *Exemplar* (301, line start), **10** *Elamitæ* (307, line
  start; = KJV 9 end "and the Elamites" + 10), **11** *Artaxerxi* (311), **12** *Scito rex* (313), **13** *Nunc scito*
  (318; the *13* stands between rows 318 and 319, the start at 318's head), **14** *Quamobrem nos* (323), **15**
  *Inuenies* (328): the *15* stands beside *mentariis, et cognosces*, a line opening mid-word; the start is on the line
  above after *cias.* and a wide space (= KJV 15b "so shalt thou find"). **No numeral beside *Igitur hoc tibi, rex,
  indicamus*** (row 333, KJV 16): 1738's 15 runs on to *habeas*. **16** *Tum rex* (337, indented; = KJV 17), **17**
  *quam ad nos* (343, line start; = KJV 18–19), **18** *regesque* (349; = KJV 20a), **19** *quibus o-/mni* (350; = KJV
  20b), **20** *Quamobrem edictum* (353; = KJV 21), **21** *Cauete* (356), **22** *Hoc epistolæ* (359; = KJV 23a), **23**
  *illi celeriter* (363; = KJV 23b), **24** *Ita intermissum* (366; = KJV 24).
  **For `versify`**: 1738 4:9 = KJV 9 (to *Deani*) + 11a (*Exemplar epistolæ* is KJV 11's "This is the copy of the
  letter", moved up by Castellio), 4:10 = KJV 9 end + 10, 4:11 = KJV 11b, 4:14 = KJV 14–15a, 4:15 = KJV 15b–16,
  4:16 = KJV 17, 4:17 = KJV 18–19, 4:18–19 = KJV 20, 4:20–21 = KJV 21–22, 4:22–23 = KJV 23, 4:24 = KJV 24.
- **Ch. 5** (17, as KJV): **1** *VAticinantibus* (371), **2** *excitati* (376; after *erant,* and a wide space), **3**
  *Eo tempore* (381), **4** *Ad quæ nos* (386), **5** *vt respiciente* (389, line start), **6** *Est autem* (392),
  **7** *Dario regi* (398): the *7* beside *tiam: Dario regi salutem plu-*, the start after the colon and a wide space
  (KJV 7 "They sent a letter unto him, wherein was written thus" is *miserunt scriptum in hanc sententiam* at the end
  of 1738's 6), **8** *Scito rex* (399), **9** *Nos* (404), **10** *eosque* (408, line start), **11** *Illi* (411),
  **12** *Sed* (417), **13** *Verum* (423), **14** *fanique* (426; after *proposuit,* and a wide space), **15** *vt ea
  in* (433), **16** *Tum* (436), **17** *Quamobrem si* (440). **For `versify`**: 1738 5:6 = KJV 6–7a, 5:7 = KJV 7b;
  the rest = KJV.
- **Ch. 6** (22, as KJV, divided otherwise at 15–17): **1** *TVnc* (450), **2** *Inuentusque* (453), **3** *Anno*
  (456), **4** *trinis* (462), **5** *Vasa quo-/que* (465), **6** *Quamobrem tu* (472, line start), **7** *istudque*
  (475), **8** *Impero autem* (478), **9** *Ac quæ* (484), **10** *vt ha-/beant* (490; after the colon and wide space),
  **11** *At-/que hoc* (493), **12** *Deus autem* (500, indented), **13** *Tum Thathanais* (508, indented), **14**
  *Igitur* (511; set *sunt.Igitur* with no space, see below), **15** *Et eo* (516; = KJV 15–16), **16** *ad quam* (522;
  = KJV 17a), **17** *capros* (525, line start; = KJV 17b "and for a sin offering … twelve he goats"), **18**
  *sacerdotibus* (528), **19** *E-/gerunt* (531), **20** *lustratisque* (534, line start), **21** *et epulati* (538),
  **22** *egerunt-/que* (543). **For `versify`**: 1738 6:15 = KJV 15–16, 6:16 = KJV 17a, 6:17 = KJV 17b; the rest = KJV.
- **Ch. 7** (to v. 7, behind the KJV by three): **1** *POst* (551; = KJV 1–5 and 6's "This Ezra"), **2** *vir mosaica*
  (559, line start; the *2* beside *vir mosaica lege a Ioua, Israelita-*; = KJV 6a "went up from Babylon; and he was a
  ready scribe"), **3** *impetratis a* (561; after *discessit,* and a wide space; = KJV 6b "and the king granted him all
  his request"), **4** *Cumque eo* (563; = KJV 7), **5** *Peruenit* (568; = KJV 8–9a), **6** *tam pro-/penso* (572;
  after the colon and wide space; = KJV 9b "according to the good hand of his God"), **7** *Adplicuerat* (574, line
  start; = KJV 10). **For `versify`**: 1738 7:1 = KJV 1–5, 7:2 = KJV 6a, 7:3 = KJV 6b, 7:4 = KJV 7, 7:5 = KJV 8–9a,
  7:6 = KJV 9b, 7:7 = KJV 10 (reader 03 continues from 7:8 = KJV 11).

## Letters lost in the gutter

None in the text; only the margin numerals of 532 col. 1 and 534 col. 1 (above).

## Misprints and odd forms kept as printed

- **Row 508 *prætora*** (6:13, *Tum Thathanais Syriæ prætora / et Stharbozanais*): printed so, a misprint for
  *prætor* (1750 *praetor*). Kept (decision 58).
- **Row 520 *et*** (6:16, *sacerdotes et Leuitæ*): the *t*'s ascender is not printed, so at 1.3× it reads *er* (the
  vote has *er*); at 8× the letter has the *t*'s foot curving right and a flat top bar, not the *r*'s ball arm. Read
  *et*. **Please look** (leaf 534 col. 0, line 44).
- **Row 432 *prætorem***: the *o* is a blot of ink; read *prætorem* (1750 *praetorem*).
- Names as printed: 292–293 *Bisla-/mus* (the *i* and *s* heavily inked; 1750 OCR *islamus*), 293 *Mithridates*,
  *Tabeel*, 298/303 *Samsais*, 338 *Samsai*, 362 *Samsaim*, 304–306 *Dinæi, Apharsathacæi, Tharphelæi, Apharsæi,
  Arcauæi, Babylonii, Susanechæi, Deani*, 307 *Elamitæ*, 308 *Asenaphar*, 289 *Assueri*, 382/394 *Thathanais*, 472
  *Thathanai*, 382–383/394–395/509 *Stharbozanais*, 473 *Stharbozanai*, 395/474 *Apharsechæi*, 432 *Sasbasari*, 437
  *Sasbasar* (both as printed), 453–454 *Ecbata-/nis*, 517–518 *A-/daris*, 553–558 the genealogy *Saraiam, Azariam,
  Helciam, Sellumum, Sadocum, Achitobum, Amariam, Azariam, Maraiothum, Zaraiam, Ozim, Boccim, Abisuam, Phineem et
  Eleazarum* (1750 *Elazarum*), 553 *Aharonem*, 377 *Iesua Iosedeci*.
- Other forms: 391 *caussa*, 415 *sæculis*, 316 *mœnia-/que*, 378 *cœpere*, 464/483 *sumtus*, 544 *azymalia
  septemdialia*, 574 *Adplicuerat* (1750 *Applicuerat*), 566 *dedititiorumque*, 476/479 *Iudææ* (with 1750), 435
  *iret,vtque*. Lower case as printed: 296 *syriaco*, 367/378/428/437/444/458/488/503 *hierosolymitan-*, 400 *iudæam*,
  511 *iudæi*, 429/430 *babylonicum/babylonico*, 527 *israeliti-/carum*, 559 *mosaica*. Capital *Iudæos* at 290, 313,
  364, 375.
- Commas without a following space, kept: 303 *magister,Samsais*, 306 *Babylonii,Susanechæi*, 314 *profectos,venisse*,
  323 *nos,qui*, 334 *rex,indicamus*, 352 *tributa,vectigalia*, 382 *prætor,et*, 435 *iret,vtque*, 473
  *Stharbozanai,vestrique* (the page sets the space before the comma), 497 *suspendatur,eius-*, 546 *set,eisque*.
- **Row 511 *sunt.Igitur***: the full stop has no space after it; since 6:14 begins there, the row is written
  *exsecuti sunt. #14 Igitur* (a space was needed for the verse mark). Noted for Claude.
- **Row 454 *nis(quod***: the asterisk (taken out, below) stands between *Ecbatanis* and the parenthesis, with no space;
  written *nis(quod* as printed. Row 432 *basari, (quem*: the page sets *basari,( quem*; written *basari, (quem*.
- Tight settings given their space: 454 *in Media* (*inMedia*), 534 *et Leuitis* (*etLeuitis*), 546 *regis Assyriæ*,
  547 *ad eos*, 553 *per Sa-*.
- Spaces before stops dropped (e.g. 287 *regis ,*, 291 *criminationem ,*, 316 *probam ,*, 345 *esset :*, 432 *fecerat
  ,)*, 455 *uincia ,)*, 473 *Stharbozanai ,*, 543 *studio :*).
- **Stray marks, not written**: 302 a speck between *eum* and *miserunt* (not a colon, 2×); 306 a speck after
  *Susanechæi,* (5×); 409 a speck before the comma of *sumus,* (4×); 336 a tick between *Syria* and *nihil*.
- **Marks that might be accents, not written; please look**: row **319** *eiusque´muri* (4:13; leaf 532 col. 0, line
  38): a clean acute-like stroke rising from the top right of the last *e* of *eiusque* into the word space (3×); an
  accent on an enclitic *-que* is not 1738's usage, so taken as a displaced sort and not written. Rows **532** and
  **536** *pascha* (6:19, 6:20; leaf 534 col. 1, lines 56 and 60): a faint small mark over the final *a* of both (5×),
  much lighter than the letters; not written.

## Paragraph indents and drop capitals

Indented lines: rows **337** (*Tum rex Rehumo rationum*, 4:16), **500** (*Deus autem, qui suum nomen*, 6:12), **508**
(*Tum Thathanais Syriæ prætora*, 6:13). No others (all six columns checked at the left edge). Drop capitals: row 371
*VAticinantibus* (V over three lines), 450 *TVnc* (T over three lines), 551 *POst* (P over three lines).

## Footnotes

None on leaves 532–534.

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* marks. **Asterisks with no footnote, taken out (2)**: row **454** after *Ecbatanis* (6:2,
*Ecbata-/nis*(quod castrum est in Media prouincia,)*), and row **560** at the end of the line after *eruditus,* (7:2,
*tradita acute eruditus, **). Neither has a note at its column's foot or elsewhere on the page.

## Rows lost, added, removed

- Removed (3): 448, 449 (ch. 6's summary), 550 (ch. 7's summary).
- Added (3): `+ 532 1 900 % Tha-`, `+ 533 1 900 % ad`, `+ 534 1 900 % rum` (catchwords).
- No text line lost; no line joined by the OCR. Words the vote lost and the page has: 285 *eorum*, 364 *solymam*,
  417 *fuerat* (vote *uerat*), 534 *Leuitis*; the vote's 453–454 split *Ecbatanis / quod* wrongly (page *Ecbata- /
  nis*(quod*); 556 *riam* (vote *nem*); 567 *anno re-* (vote *anno A-*); 572 *tam pro-* (vote *tam, pro-*); 387
  *indican-* (vote *iudican-*).

## Wording doubts (1738 against 1750)

- **5:3 *venerunt ad nos*** (1738, row 381, clear at 3×) – *venerunt ad eos* (1750). KJV/BSB "came to them" (the
  letter's *we* begins only at 5:4). 1738's *nos* may be a misprint or Castellio's; kept as printed. For the edited
  text's notes.
- 7:1 *Eleazarum* (1738) – *Elazarum* (1750).
- 7:7 *Adplicuerat* (1738) – *Applicuerat* (1750).
- 6:13 *prætora* (1738, misprint) – *praetor* (1750).
- 5:14 *Sasbasari, (quem prætorem fecerat,) traditis* (1738) – *Sasbasari(quem praetorem fecerat)traditis* (1750).
- Punctuation only: 4:10 *Elamitæ et* – *Elamitae,et*; 4:11 *Artaxerxi regi homines* – *regi, homines*; 4:16 *rex,
  indicamus, hac* – *indicamus hac*; 4:22 *damnum: quod* – *damnum, quod*; 5:3 *Thathanais Syriæ* – *Thathanais,
  Syriae*; 5:10 *nos, cæli* – *nos caeli*; 5:13 *regni* – *regni,*; 6:1 *erant, vestiga-* – *erant; vesti-*; 6:7
  *Impero autem vt* – *Impero autem, Vt*; 6:9 *subministrentur:* – *;*; 6:10 *habeant, vnde* – no comma; 6:13 *socii
  Darii regis* – *socii, Darii, regis*; 6:17 *quadringentos,* – *;*; 6:21 *omnes, qui* – no comma; 7:2 *a Ioua,
  Israelitarum Deo, tradita* – no commas.
- Otherwise spelling (1750 *ae* for *æ*, *v* for *u* at some line starts, *Israëlitae*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 4:5b–7:10a read against the KJV. Castellio's renderings, not losses: "and at such a time" (KJV 4:10, 11,
17) not rendered; 4:7 "written in the Syrian tongue, and interpreted in the Syrian tongue" as *litteris et sermone
syriaco*; 4:11's "This is the copy of the letter" moved up to 4:9 (*Exemplar epistolæ, quam tum ad eum miserunt*);
4:14 "we have maintenance from the king's palace" as *aulæ sale conditi*; 4:17 "Peace" as *cum salutatione*; 5:4
"Then said we unto them … What are the names" as *Ad quæ nos ita respondimus, nomina indicantes*; 6:2 "the palace" as
*castrum*; **6:3 "and let the foundations thereof be strongly laid"** has no Latin of its own (the decree goes from
*vbi sacrificia fierent* to *ea amplitudine*; 1750 the same): the page's text, not a reading loss; 6:11 "made a
dunghill" as *complanetur*; 6:14 "the commandment of the God of Israel" as *Dei iussu*; 6:16 "the children of Israel,
the priests" as *Israelitæ sacerdotes*; 7:1–5's genealogy as *per … genus referens*. Every other clause is present:
4:5–24 (the counsellors, Ahasuerus, the letter of Bishlam, Rehum's letter, its senders, the charge, the king's search
and answer, the decree, the cessation), 5:1–17 (the prophets, the rebuilding, Tatnai's question, the letter, Cyrus's
decree, the vessels, Sheshbazzar, the request for a search), 6:1–22 (the roll at Achmetha, the measures, the
vessels, Darius's decree, the provisions, the penalty, the curse, the finishing, the dedication, the offerings, the
courses, the passover, the feast), 7:1–10 (Ezra's descent, his learning, the journey, the companions, the dates, the
good hand of God, his purpose). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **Row 520 *et*** (ascender not printed): read *et* at 8× (above); the vote's *er* not taken.
- **Row 319 *eiusque*** and **rows 532/536 *pascha***: marks not written (above); please look.
- **Row 292 *Bisla-***: the *i* and *s* are blotted together; read *Bisla-* at 3× (KJV Bishlam).
- **4:16–24 and 6:19–22** placed by the gutter slivers, the sequence and the sense; 1750 places every one the same.
- **4:7 at *ac tem-*** and **4:15 at *Inuenies***: the numeral's line opens mid-word, so the start is on the line above
  at the sense break (2 Kings' rule). **5:7 at *Dario*** and **6:10 at *vt habeant***: within the numeral's line,
  after a colon and a wide space.
- **7:2 at *vir mosaica***: the *2* stands beside that line, whose only start is its head.
- Stops checked at 4×: 353 *uerentur.*, 359 *mento.*, 381 *bus.*, 471 *reponerentur.* (full stops, each with this
  font's slight tail); 515 *regis,* (a comma).

## Summary

292 rows of the vote's range (285–576) read; 3 removed (448, 449, 550); 3 added (catchwords *Tha-*, *ad*, *rum*); 292
rows written (with the header, 293 lines); 221 rows changed from the vote. No `\c 4` on my leaves (chapter 4 begins on
leaf 531).

---

# Reader 03: rows 577–874 (Ezra 7:10 *rum etiam ad Israelitas* – 9:14 *qui euadat?*), leaves 535–537

Every row was read on the whole page images (`1738-page-0535/0536/0537.jpg`), each column cut into eight bands at
1.3× with ffmpeg, and at 3–8× for doubtful letters, stops, marks and margin numerals; 536 col. 1's gutter margin was
cut separately with raised contrast for the numeral fragments. The vote's leaf/column/line labels match the pages line
for line (535 col. 0 = 51 lines, col. 1 = 18 + 27 after *CAPVT VIII.*; 536 col. 0 = 51, col. 1 = 51; 537 col. 0 =
13 + 33 after *CAPVT IX.*, col. 1 = 50). 1750 (`sources/archive/1750/text.txt` lines 66355–66780) was used only as a
check on wording and margin numbers. Verse numbering continues from reader 02 (7:7 *Adplicuerat* = KJV 7:10).

## Leaves and what is on them

- **535** (p. 463, recto, running head *Cap. 7. 8. ESDRAE*, not in the vote): col. 0 rows 577–627 (7:10 end *rum
  etiam ad Israelitas* – 7:20 *Deo placuerit, id ad eius templum*); col. 1 rows 628–645 (7:20 *diligenter
  exhibeatur* – 7:24 *vel vinculis.*), rule, *CAPVT VIII.* and its italic summary (*Esdras pius ad Iouam. Reduces cum
  Esdra Hierosolymam. Supellex tradita sacerdotibus. Hostiæ mactandæ.*), `\c 8` (row 646), rows 649–675 (8:1
  *GRatias* – 8:10 *Ex*). Foot: catchword *Sapha-* under col. 1 → added `+ 535 1 900 % Sapha-`. No signature seen.
- **536** (p. 464, verso, *LIBER I. Cap. 8.*): col. 0 rows 676–726 (8:10 *Saphatia* – 8:25 *Puduerat enim*); col. 1
  rows 727–777 (8:25 *me, milites* – 8:36 *et adpensa sunt omnia ad-*). Foot: catchword *nume-* → added `+ 536 1 900
  % nume-`. No signature (verso).
- **537** (p. 465, recto, *Cap. 8. 9. LIBER I.*): col. 0 rows 778–790 (8:36 *numerum* – 8:38 *num iuuerunt.*),
  rule, *CAPVT IX.* and summary (*Iudæorum cum extraneis mulieribus connubia. De vetitis nuptiis Esdræ lacrimæ.*; not
  in the vote, nothing removed), `\c 9` (row 791), rows 792–823 (9:1 *HIs* – 9:6 *cælum per-*), footnote a) (row 824);
  col. 1 rows 825–874 (9:6 *tingit.* – 9:14 *qui euadat?*). Foot: signature *Gg* and catchword *O Io-* under col. 1
  → added `+ 537 1 900 % Gg`, `+ 537 1 901 % O Io-`.

**Chapter rows.** `\c 8` (646) and `\c 9` (791) stand where the page's *CAPVT VIII.* and *CAPVT IX.* stand: kept.
**Rows removed (2)**: 647 (`#1 Hierosolymam. Supellex tradita facer-`) and 648 (`doiibus. Hcfii* wattand*.`), the
OCR's reading of the last two lines of chapter 8's italic summary; the `#1` moved to 649 *GRatias*.

## Verse numbers

Margins: 535 col. 0 on the left, in the gutter (8–9 clear, then 10–20 with the first digit lost: `o`, `.1`, `2`,
`3` … `9`, `0`), placed by the sequence and the sense; 535 col. 1 on the right, clear. 536 col. 0 on the left, clear;
**536 col. 1 on the right, in the gutter**: 26–29 show only the first digit `2`, 30–33 a `3` or a sliver, and **34, 35,
36 are not visible at all** (placed by the sense, the wide spaces and 1750, which numbers 34 at *contendimus. Eo
post-*, 35 at *fuimus: quarto*, 36 at *Leuitæ; et appensa*). 537 col. 0 on the left, in the gutter (37, 38 seen as
`3`; ch. 9's 2–6 as single digits, clear); 537 col. 1 on the right, clear. No numeral misprinted. The vote's numbers
were off throughout (it counted on by KJV-like steps: `#7 cuius`, `#17 statuito`, `#13 7 His`, `#2 tingit.` …);
every `#N` placed again.

- **Ch. 7** (from 8; 1738 has 24, KJV 28; 1738's ch. 8 begins at KJV 7:27): **8** *Dederat* (579, indented; = KJV 11a),
  **9** *cuius epi-/stolæ* (583; the *9* beside *traditorum erudito: cuius epi-*, the start after the colon and wide
  space; = KJV 11 "this is the copy of the letter"), **10** *Artaxer-/xes rex regum* (584; after *exemplar.*; = KJV 12),
  **11** *A me decretum* (587; = KJV 13), **12** *quan-/doquidem* (591; after *proficiscatur:* and a wide space; = KJV
  14), **13** *nec solum* (596; = KJV 15–16), **14** *Emes* (605; = KJV 17), **15** *Reliquo* (609; = KJV 18), **16**
  *Vasa* (612; = KJV 19), **17** *Cetera* (615; = KJV 20), **18** *Ego vero* (617; = KJV 21a), **19** *vt quidquid*
  (619; the *19* beside *pero in Syria degentibus, vt*, after the comma and a wide space; = KJV 21b–22), **20**
  *Denique* (626; = KJV 23), **21** *Hoc quoque* (630, line start; = KJV 24), **22** *Tu vero Esdra* (635; = KJV 25a),
  **23** *eos-/que omnes* (637; the *23* beside *statuito iudices et præsides, eos-*, after the comma and a wide space;
  the vote had it at *statuito*; = KJV 25b), **24** *Ac quisquis* (641, line start; = KJV 26).
  **For `versify`**: 1738 7:8–9 = KJV 11, 7:10 = KJV 12, … 7:12 = KJV 14, 7:13 = KJV 15–16, 7:14–17 = KJV 17–20,
  7:18–19 = KJV 21–22, 7:20 = KJV 23, 7:21 = KJV 24, 7:22–23 = KJV 25, 7:24 = KJV 26.
- **Ch. 8** (1738 has 38, KJV 36; 1738 8:1–2 = KJV 7:27–28): **1** *GRatias* (649; = KJV 7:27–28a), **2** *Ego igitur*
  (655; = KJV 7:28b), **3** *Atque hi* (659, indented; = KJV 8:1), **4** *Ex Phinee* (662; = KJV 2), **5** *Ex Sechenia*
  (664; = KJV 3), **6** *Ex Phahathmoabi* (667; = KJV 4), **7** *Ex G. Zathoe* (669; = KJV 5), **8** *Ex Adine* (672,
  line start; the vote had no mark; = KJV 6), **9** *Ex Elamo* (674; = KJV 7), **10** *Ex Sapha-/tia* (675; = KJV 8),
  **11** *Ex Ioabo* (677; = KJV 9), **12** *Ex G. Baani* (680; = KJV 10), **13** *Ex Bebai* (682; = KJV 11), **14** *Ex
  Azgado* (684; = KJV 12), **15** *Ex Adonicamo* (686; = KJV 13), **16** *Ex Begui* (689; = KJV 14), **17** *His ego*
  (692, indented; = KJV 15), **18** *misi Eliezerem* (697; the *18* beside *uenissem: misi*, a line opening mid-word,
  the start after the colon and wide space in that line; = KJV 16), **19** *iisque* (703; = KJV 17a), **20** *et verba
  suggessi* (705, line start; = KJV 17b), **21** *Itaque* (710; after *tur.*; = KJV 18a), **22** *et Serebiam* (714;
  after *prognatum,* and a wide space; = KJV 18b–19), **23** *tum dedi-/titios* (718; = KJV 20), **24** *Ibi* (722; =
  KJV 21), **25** *Puduerat* (726; = KJV 22a), **26** *nam regi* (729; = KJV 22b), **27** *Igitur quum* (733; = KJV
  23–24a), **28** *videlicet Serebiam* (737; after *cim,* and a wide space; = KJV 24b–25a), **29** *tum ab omnibus*
  (742; after *principibus:* and a wide space; = KJV 25b), **30** *videlicet argenti* (744; = KJV 26–27), **31**
  *Deinde* (751; = KJV 28), **32** *Proinde* (755; = KJV 29), **33** *Quumque* (760; = KJV 30–31a), **34** *Eo post-/quam*
  (766; numeral not visible; = KJV 31b–32), **35** *quarto die* (770; not visible; = KJV 33), **36** *et adpensa* (777;
  not visible; = KJV 34), **37** *Captiui* (779; = KJV 35), **38** *Ac postquam* (787; = KJV 36).
  **For `versify`**: 1738 8:1–2 = KJV 7:27–28; 8:n = KJV 8:(n−2) for 3–18; 8:19–20 = KJV 17; 8:21–22 = KJV 18–19;
  8:23–26 = KJV 20–22; 8:27–29 = KJV 23–25; 8:30 = KJV 26–27; 8:31–32 = KJV 28–29; 8:33–34 = KJV 30–32; 8:35–38 = KJV
  33–36.
- **Ch. 9** (to v. 14, as KJV): **1** *HIs* (792), **2** *Nam illorum* (801), **3** *Hac ego* (806), **4** *Tum ad me*
  (809), **5** *sub eam horam* (814; after *sedi:* and a wide space), **6** *o mi Deus* (818; after *dicebam:*), **7**
  *Iam a maiorum* (825; after *tingit.*; the vote had it at the line start), **8** *Nunc* (832), **9** *Sumus* (839),
  **10** *Iam vero* (848), **11** *qui per tuos* (850): **the *11* stands beside row 849** (*mus, o Deus noster,
  posteaquam*), a line opening mid-word with no sense break in it (*posteaquam tua præcepta reliquimus?* is KJV 10
  "for we have forsaken thy commandments"); placed at *qui* on the next line, after the question mark and a wide space
  (KJV 11 "Which thou hast commanded"); **please look** (leaf 537 col. 1, lines 78–79). **12** *Proinde* (857), **13**
  *Igi-/tur* (864), **14** *nosne* (870, line start).

## Letters lost in the gutter

Leaf **537 col. 0**: the inner margin cuts the first letter (or two) of many lines; supplied by the sense and the
word division (1750 has every one): 778 *numerum* (n half), 779 *descriptum* (d half), 780 *autem*, 783 *Israelitarum*,
784 *naginta* (n lost), 785 *ptem*, 786 *omnes*, 787 *ctandas* (the ct ligature half), 788 *data*, 789 *Syriæ*, 790
*num*, 795 *que*, 796 *rarum* (r lost), 797 *Chananæorum* (C half), 798 *rezæorum* (r lost), 799 *nitarum* (n lost),
800 *rum* (r lost), 801 *tari* (t lost), 802 *isque* (i lost), 803 *semen* (s half), 804 *nibus*, 805 *cipes*, 806
*primas*, 807 *ta,* (t lost), 808 *cerare* (c half), 809 *lere* (l lost), 810 *me* (m half), 811 *Israelitarum* (*Is*
lost), 812 *mine*, 813 *quam*, 814 *mærens*, 815 *ex* (e lost), 816 *scissa* (*sc* half), 817 *genibus* (g half), 818
*meum*, 819 *Deus* (D lost), 820 *um ad* (u lost), 821 *lere:* (*le* lost), 822 *multitudo*, 823 *nis*. Elsewhere none in
the text.

## Misprints and odd forms kept as printed

- **Row 777 *omnia ad-*** (8:36): the line ends *ad* with a hyphen (the same short mid-height stroke as the catchword's
  *nume-*), though *ad* is a whole word and the next leaf goes on *numerum*. Written `ad-` as printed. **For Claude**:
  the draft must not join it into *adnumerum*; the words are *ad numerum* (1750 *ad / numerum*).
- **Row 578 *re erudiendos*** (7:10): no stop after *erudiendos* (the line ends short before the indented *Dederat*);
  1750 has a comma. Nothing written.
- **Row 642 *dúbita-*** (7:24, *sine dúbitatione*): a clean acute stands over the *u* (6×). Written as printed;
  **please look** (leaf 535 col. 1, line 70). 1750 *dubitatione*.
- Names as printed: 587 *Chananæo* (7:12, KJV "perfect"; 1750 the same), 665 *Pharosum*, 667 *Phahathmoabi*, 668
  *Elioenais Zarahiæ*, 670 *Zathoe*, *Sechenias Iahazielis*, 672 *Ebedus Ionathanis*, 674 *Esaias Athaliæ*, 676
  *Saphatia Zabadias Michaelis*, 678 *Ioabo Abdias Iehielis*, 680 *Baani*, *Solomithus Iosiphiæ*, 682 *Bebai Zacharias
  Bebais*, 684–685 *Azgado Ioannes Hacca-/tanis* (the vote had *Mich-/aelis*), 686–688 *Adonicamo*, *Eli-/phelethus,
  Iehiel et Samaias*, 689–690 *Begui Vthais et Zabudus*, 697–702 *Eliezerem, Arielem, Semeiam, Elnathanem, Iaribum,
  Elnathanem, Nathanem, Zachariam et Mosollamum … Ioiaribum … Elnathanem*, 703/706–707 *Eddonem Chasphiæ*, *Eddoni*,
  *Chasphiam*, 713 *Moholi*, 714/737 *Serebiam*, 716/737 *Hasabiam*, *Esaiam Merari*, 722/764 *Ahauam*, *Ahaua* (the vote
  had *Abana*), 773–776 *Meremotho Vriæ*, *Eleazarus Phinee*, *Iozabadus Iesuæ*, *Noadias Bennois*, 797–799
  *Chananæorum, Hettæorum, Pherezæorum, Iebusæorum, Ammonitarum, Moabitarum, Aegyptiorum et Amorræorum*.
- Numerals (all in words): 666–667 *centum quinquaginta*, 669 *ducenti*, 671 *trecenti*, 673 *quinquaginta*, 675
  *septuaginta*, 677 *octoginta*, 679 *ducenti octodecim*, 681–682 *centum sexaginta*, 683–684 *octo et viginti*,
  685–686 *centum decem*, 689 *sexaginta*, 691 *septuaginta*, 715 *octodecim*, 718 *viginti*, 720–721 *ducentos
  viginti*, 745–746 *sexcenta quinquaginta*, 746 *centum*, 747 *centum*, 748 *viginti*, *mille*, 750 *duo*, 782 *duodecim*,
  783–784 *nonaginta sex*, 784–785 *septuaginta septem*, 785 *duodecim*; 623–624 *centum … centum … centenos*.
- Other forms: 594 capital *Iudæorum*; lower case 588 *israelitici*, 604/651 *hierosolymitan-*, 614–615 *hiero-/
  solymitanum*; 743/744 *ad-/pendi*, 759 *adpendis-/sent*, 772/777 *adpensa*, 802 *adsciscere*, 815 *adflictione*, 871
  *adfinitatem*; 629 *pœnas*, 759 *cœnaculis*, 856 *fœditate*, 809 *mæstus*, 814 *mærens*.
- Commas without a following space, kept: 632 *cantorum,ianitorum,dedititiorum,*, 660 *genus,qui*, 681 *filius,et*, 688
  *phelethus,Iehiel*, 730 *mus,Dei*, 739 *fratribus,quibus argentum,aurum,*, 793 *ostenderunt,ho-*, 830 *ferro,capti-*.
  **Row 800 *Amorræorum,flagitia***: a thin, faint comma set tight against *flagitia* (6×); written so; **please
  look** (leaf 537 col. 0, line 28; 1750 has no comma).
- Tight settings given their space: 680 *H. Solomithus* (*H.Solomithus*), 690 *et Zabudus*, 697 *misi Eliezerem*, 724
  *ab eo*, 808 *crines et*, 696 *vllos ex Leuitis*.
- Spaces before stops dropped (e.g. 585 *regum ,*, 594 *legem ,*, 606 *tauros ,*, 643 *morte ,*, 653 *consiliariorum ,*,
  660 *principes ,*, 696 *sem ,*, 729 *defenderent :*, 839 *serui :*, 874 *euadat ?*).
- **Stray marks, not written**: row **577** *Israelitas*: one small dot over the *e* (8×), not a diaeresis (1738 prints
  none elsewhere on these leaves, e.g. 783 *Israelitarum* plain; the vote's *Israélitas* came from it); row **622**
  *præstetur*: a thin slanted stroke over the second *t*, on a crease in the paper (6×), not on a vowel; row **807**
  *mea vestimenta*: a small faint dot after *mea* at the baseline, half the size of this font's full stops (6×; the
  sense runs on, *Hac ego re audita, mea vestimenta … lacerare*); **please look** at 807 (leaf 537 col. 0, line 35).

## Paragraph indents and drop capitals

Indented lines: rows **579** (*Dederat autem rex Artaxerxes*, 7:8), **659** (*Atque hi sunt suarum familiarum*, 8:3),
**692** (*His ego ad fluuium*, 8:17). No others (all six columns checked at the left edge). Drop capitals: row 649
*GRatias* (G over three lines), 792 *HIs* (H over three lines).

## Footnotes

- Row **824** `% a) firmitatem et mansionem.` (kept as the vote's row, 537 col. 0 line 53, at the foot of col. 0): the
  letter *a* (italic) stands in **col. 1, row 835**, before *palum* (9:8 *nobisque a palum in suo sacro loco*);
  taken out of the text row. The note is printed under col. 0 though its word is in col. 1.

## G./L./H. marks and asterisks

*G.* … *H.* kept as printed (italic on the page): row 669–670 *Ex G. / Zathoe H. Sechenias* (8:7), row 680 *Ex G.
Baani H. Solomithus* (8:12). No *L.* marks. No asterisks.

## Rows lost, added, removed

- Removed (2): 647, 648 (ch. 8's summary).
- Added (4): `+ 535 1 900 % Sapha-`, `+ 536 1 900 % nume-` (catchwords), `+ 537 1 900 % Gg` (signature), `+ 537 1 901
  % O Io-` (catchword).
- No text line lost; no line joined by the OCR. Words the vote garbled and the page has: 577 *iu-* (vote *Hi-*), 606
  *agnos* (*agiles*), 676 *Saphatia* (*aphafia*), 680 *Baani* (*Beaui*), 684–685 *Haccatanis* (*Michaelis*), 760
  *Le-* (lost), 764 *Ahaua* (*Abana*), 787 *ctandas* (*Pandas*), 734 *postulatum* (vote and 1750's OCR *postulatüm*: no
  umlaut on the page, 6×), 852 *terram* (*ren am*).

## Wording doubts (1738 against 1750)

- 8:24 *indixi, vt Deo nostro submissi* (1738, row 723, clear) – *indixi, et Deo nostro* (1750 OCR; possibly the
  OCR's). Kept.
- 7:24 *dúbitatione* (1738, accent) – *dubitatione* (1750).
- 9:1 *Amorræorum, flagitia* (1738, faint comma) – *Amorraeorum flagitia* (1750).
- Punctuation only: 7:10 *erudiendos* (no stop) – *erudiendos,*; 7:18 *rex omnibus* – *rex, omnibus*; 7:20 *Denique,
  quidquid* – *Denique quidquid*; 7:24 *paruerit;* – *;* (same); 8:28 *argentum,aurum, vasa,* – the same; 8:29 *omnibus,
  qui aderant,* – *omnibus qui aderant*; 8:30 *elegantia, ac* – *elegantia ac*; 8:31 *Iouæ, patrio ipsorum Deo,
  sponte* – *Iouae patrio ipsorum Deo sponte*; 9:8 *Ioua, Deus noster,* – *Ioua Deus noster,*; 9:13 *omnia, quæ* – *omnia quae*; 9:14 *supersit, qui* – *supersit qui*.
- Otherwise spelling (1750 *ae* for *æ*, *v* for *u* at some line starts, *Israëlitae*, *appendi* for *adpendi*) and OCR
  noise.

## Omission check (against KJV/BSB)

Each verse KJV 7:10b–9:14 read against the KJV. Castellio's renderings, not losses: 7:12 "perfect peace, and at such a
time" as *eximio Chananæo* (1750 the same); 7:13 "priests and Levites" as *sacerdotum Leuitarum* without a
conjunction (1750 the same); 7:27 "Blessed be the LORD" as *Gratias ago Iouæ*; 8:1 "and this is the genealogy" as
*eorumque genus*; 8:16 "Then sent I for Eliezer" as *misi Eliezerem*; 8:18 "a man of understanding" as *peritum
quemdam hominem*; 8:22 "the hand of our God is upon all them for good that seek him; but his power and his wrath is
against all them that forsake him" as *Dei nostri ope omnes eius studiosos iuuari: omnibus autem eius desertoribus,
eius viribus et ira noceri*; 8:27 "fine copper, precious as gold" as *æris vasa fulgentis et probi duo, perinde
elegantia, ac si essent aurea*; 8:31 "he delivered us from the hand of the enemy, and of such as lay in wait by the
way" as *ab hostibus et itineris insidiis defensi*; 9:8 "a nail" as *palum* (with note a); 9:8 "give us a little
reviving in our bondage" as *vt pauci nostrum in seruitute nostra conseruarentur*. Every other clause is present:
7:10–26 (the letter, the decree, the gifts, the offerings, the vessels, the treasurers, the exemption, the judges, the
penalties), 7:27–28 and 8:1–36 (the thanksgiving, the families and their numbers, the Levites sought at Ahava, the
Nethinims, the fast, the twelve priests, the weighing, the journey, the weighing at Jerusalem, the offerings, the
king's commissions), 9:1–14 (the princes' report, Ezra's grief, the gathering, the prayer). No clause the page has is
missing from my reading.

## Uncertain readings and how settled

- **9:11 at *qui*** (numeral beside row 849): placed by the sense; please look.
- **8:34–36** (numerals lost in the gutter): placed by the sense and wide spaces (*contendimus.  Eo*, *fuimus:  quarto*,
  *uitæ;  et adpensa*), as 1750.
- **Row 642 *dúbita-***, **row 800 comma**, **row 807 dot**: above; please look.
- **Row 777 *ad-***: hyphen as printed; the words are *ad numerum*.
- Stops checked at 5–6×: 637 *præsides,* (a faint comma), 649 *Iouæ,* (a blotted comma), 712 *tio,)* (comma then
  parenthesis), 642 *paruerit;* (semicolon).
- 537 col. 0 first letters: supplied (above).

## Summary

298 rows of the vote's range (577–874) read; 2 removed (647, 648); 4 added (catchwords *Sapha-*, *nume-*, *O Io-*,
signature *Gg*); 300 rows written (with the header, 301 lines); 223 rows changed from the vote. `\c 8` (646) and `\c
9` (791) checked on the page and kept. 1738's chapter 8 begins at KJV 7:27 (ch. 7 has 24 verses, ch. 8 has 38).

---

# Reader 04: rows 875–1005 (Ezra 9:15 *O Ioua* – 10:44 *ros genuerant.*), leaves 538–539

Every row was read on the whole page images (`1738-page-0538/0539.jpg`), each column cut into eight bands at 1.6× with
ffmpeg, the name lists of 539 again in strips at 2.2×, and doubtful letters and stops at 4–10×. The reading sheets
(062–072) were checked against the row labels. 1750 (`sources/archive/1750/text.txt` lines 66790–67032) was used only
as a check on wording and margin numbers. Verse numbering continues from reader 03: leaf 538 opens at a verse start
(9:15 *O Ioua*, the *15* beside the first line; reader 03's 537 ends 9:14 *qui euadat?*), so no continuation to place.

## Leaves and what is on them

- **538** (p. 466, verso, running head *ESDRAE Cap. 10.*, not in the vote): col. 0 rows 875–879 (9:15 *O Ioua* – *re
  stari non potest.*), rule, *CAPVT X.* and its three-line italic summary (*Populus ad Esdram consolandum, incusatio
  in Iudæos per Esdram. Coniugatorum contra legem nomina.*; not in the vote, nothing removed), `\c 10` (row 880), then
  **five text lines the vote lost** (10:1 *INterea dum flens Esdras* – *mulierum, puerorum frequentia.*; added, below),
  rows 881–914 (10:2 *Et magnum* – 10:9 *in templi area, tre-*); col. 1 rows 915–965 (10:9 *mentes* – 10:22 *Iozaba-*).
  Foot: catchword *dus* under col. 1 → added `+ 538 1 900 % dus`. No signature (verso). No footnote.
- **539** (p. 467, recto, running head *Cap. 10. 1. LIBER I. II.*): col. 0 rows 968–986 (10:22 *dus et Elasa* – 10:31
  *Ab Harimo*), col. 1 rows 987–1005 (10:31 *Eliezer* – 10:44 *ros genuerant.*), line 41 as the brief says. Below both
  columns a headpiece ornament, then *ESDRAE LIBER II.* (Nehemiah) with its *CAPVT I.*, footnote *b)* and signature *Gg 2*:
  not mine, not written. Ezra has no catchword or signature of its own on 539.

Line counts checked per column, the vote's labels match the page line for line apart from the lost lines: 538 col. 0 =
5 + 44 (the vote's line numbers jump 9 → 19 over *CAPVT X.*, the summary and the five lost lines), col. 1 = 51; 539
col. 0 = 19, col. 1 = 19.

**Chapter row.** `\c 10` (row 880, leaf 538 col. 0 line 9) stands where the page's *CAPVT X.* stands: kept.
**Rows removed (2)**: 966 (`LIBER I. II.`) and 967 (`Cap. io. i.`), the running head of 539.

## Verse numbers

Margins: 538 col. 0 on the left, clear; 538 col. 1 on the right, clear; **539 col. 0 on the left, in the gutter**: the
numerals are partly cut (23 `2ʒ`, 24 clear, 25 `ı5`, 26 `ı6`, 27 `ı7`, 28 `ı8`, 29 `·9`, 30 `|o`, 31 `I`), placed by the
fragment, the sequence and the sense (1750 numbers every one at the same place); 539 col. 1 on the right, clear (32–44).
No numeral misprinted. The vote's numbers were wrong throughout (it counted on from 1 at *Et magnum*, having lost 10:1,
then lost or misplaced most: `#7 O Ioua`, `#2 Surge`, `#3 Ad quos`, `#5 delectique`, `#6 estque`, `#9 A Phashure`, `#10`–`#27`
on ch. 10:25–44); every `#N` placed again.

- **Ch. 9** (my part): **15** *O Ioua* (875, line start; the *15* beside it). Chapter 9 ends at 15, as the KJV.
- **Ch. 10** (44, as KJV): **1** *INterea* (+900, drop capital), **2** *Et magnum* (881, line start; KJV 1's last clause
  "for the people wept very sore" is Castellio's *Et magnum populo ploratum edente* at the head of his 2), **3**
  *Agedum* (888, line start; the *3* between this line and the next), **4** *Surge* (893; the *4* stands between *lege
  fiat. Surge* and *ac nostra refert*; the start after *fiat.* and a wide space), **5** *Tum Esdras* (895, indented),
  **6** *Atque vbi iurarunt* (898; after *facturos.* and a wide space; = KJV 5's last clause "And they sware" + 6),
  **7** *Deinde* (903), **8** *ac quisquis* (906; the *8* stands between *lymam: ac quisquis* and *non venisset*, a
  line with no break; the start after the colon and a wide space), **9** *Igitur* (910), **10** *Ad quos* (917,
  indented), **11** *Quamobrem* (921), **12** *Ad hæc* (926, line start), **13** *Sed et* (929, line start), **14**
  *Quocirca* (933), **15** *Igitur præfectis* (941), **16** *delectique* (945): the *16* beside *runt exsules:
  delectique Esdras*, a line opening mid-word, but with a colon and a wide space inside it; the start there (= KJV 16b
  "And Ezra the priest"; KJV 16a "And the children of the captivity did so" is *paruerunt exsules* at the end of 1738's
  15), **17** *estque* (950; after *quærerent,* and a wide space), **18** *In-/uenti* (953), **19** *qui ad dimit-*
  (958; after the colon and a wide space), **20** *Ab Emmere* (961), **21** *Ab Harimo* (962), **22** *A Phashure* (964),
  **23** *Ex Leuitis* (968), **24** *Ex* (970, at the line's end after *Eliezer.* and a wide space; KJV 24 "Of the
  singers also"), **25** *Ex Israelitis* (973, line start), **26** *Ab* (975, line end, *Ab / Elamo*), **27** *A Zattu*
  (978, line start), **28** *a Benai* (980; after *ziza,* and a wide space), **29** *A Bani Mo-* (981), **30** *A Pha-*
  (983), **31** *Ab Harimo* (986), **32** *Beniamin* (988; *Simeon,* is followed by a very wide space, the start there;
  KJV 31 ends with Shimeon), **33** *Ab Hasomo* (989), **34** *A Bani Maadais* (992), then one verse a line, each at the
  line's start: **35** *Banaias* (993), **36** *Vanias* (994), **37** *Mattanias* (995), **38** *Banis* (996), **39**
  *Selemias* (997), **40** *Machnadebais* (998), **41** *Azarel* (999), **42** *Sellumus* (1000), **43** *A Nebone*
  (1001), **44** *Hi omnes* (1003; after *ias.* and a wide space; the vote had `#27` before *ias.*).
  **For `versify`**: 1738 10:1 = KJV 1 less its last clause, 10:2 = KJV 1 end + 2, 10:5 = KJV 5 less "And they sware",
  10:6 = KJV 5 end + 6, 10:15 = KJV 15–16a, 10:16 = KJV 16b; the rest = KJV, the name lists (18–44) verse for verse.

## Letters lost in the gutter

None in the text; only the margin numerals of 539 col. 0 (above).

## Misprints and odd forms kept as printed

- Names in 10:18–44, read letter by letter (zoomed at 2.2–6×): 882 *Sechenias Iehielis* (1750 OCR *Ichielis*), 900
  *Ioannis Eliasibi*, 942 *Ionathane Asaelis*, *Iaazia*, 943 *Thecuæ*, *Mosol-/lamo*, 944 *Sebethai*, 956 *Iesua
  Iosedeci*, 957–958 *Maaseias, Eliezer, Ia-/ribus et Godolias*, 961–962 *Emmere … Ha-/nanis et Zabadias*, 962–964
  *Harimo Maaseias, Elias, Semeias, Iehiel et Ozias*, 964–968 *Phashure Elionais, Ma-/aseias, Ismael, Nathanael,
  Iozaba-/dus et Elasa*, 968–970 *Iozaba-/dus, Semeis, Celaias, qui et Calita, Phataias, Iudas et Eliezer*, 971
  *Eliasibus*, 972 *Sellumus, Telemus et Vris*, 973–975 *Pharoso … Rami-/as, Iezias, Malcias, Miiamin, Elea-/zarus,
  Melchias et Banaias*, 976–977 *Elamo Mattanias, Zacharias, Ie-/hiel, Abdis, Ieremothus et Elias*, 978–980 *Zattu
  Elioenais, Eliasibus, Mattan-/ias, Ieremothus, Zabadus et A-/ziza*, 980–981 *Benai Ioannes, Hananias, Zabbais et
  Athlais*, 981–983 *Bani Mo-/sollamus, Malluchus, Adaias, Iasu-/bus, Saal et Ramothus*, 983–986 *Pha-/hathmoabo Adna,
  Chalal, Banaias, Maaseias, Mattanias, Basaleel, Ben-/nuis et Manasses*, 986–988 *Harimo Eliezer, Issias, Melchias,
  Semeias, Simeon, Beniamin, Malluchus et Samarias*, 989–991 *Hasomo Mattan-/ias, Mattatta, Zabadus, Eliphele-/tus,
  Ieremais, Manasses et Semeis*, 992 *Bani Maadais, Amramus, Vel*, 993 *Banaias, Bedias et Celuus*, 994 *Vanias,
  Meremotus, Eliasibus*, 995 *Mattanias, Mattenais, Iaasaus*, 996 *Banis, Bennuis, Semeis*, 997 *Selemias, Nathan,
  Adaias*, 998 *Machnadebais, Sasais, Sarais*, 999 *Azarel, Selemias, Samarias*, 1000 *Sellumus, Amarias et Iosephus*,
  1001–1003 *Nebone Ieiel, Mathathias, Zaba-/dus, Zebina, Iaddaus, Ioel et Bana-/ias*. Notes on some: 964 *Elionais*
  but 978 *Elioenais* (both as printed; KJV Elioenai both times); 987 *Issias* is printed *Isſias* (round s then long s;
  1750 OCR *Ifas*); 999 *Azarel*: the *e* and *l* are blotted together but the word has five letters after *A*, not
  *Azareel* (6×; 1750 *Azarel*); 992 *Vel* (KJV Uel), as printed with V.
- Lower case as printed: 883 *prognatus* (the vote's *Prognatus* is wrong). Capital *Iudæam* 903, *Iudæi* 911.
- **Row 1004 *libe*** (*nonnullæ libe / ros genuerant.*): no hyphen at the line's end (3×; 1750 has *libe-*). Kept.
- Commas without a following space, kept: 913 *bus,die*, 923 *Deo,gloriam,vt*, 925 *bus,et*, 978
  *Elioenais,Eliasibus,Mattan-*, 994 *Meremotus,Eliasibus,*.
- **Row 923 *Deo,gloriam***: the mark after *Deo* has its head on the base line and a tail below, with no dot above:
  a comma, not a semicolon (10×).
- Tight settings given their space: 912 *mitæ Hierosolymam* (*mitæHierosolymam*), 925 *ab alienis* (*abalienis*), 971
  *cantoribus Eliasibus*, 899 *a fani*, 890 *vt fert*.
- Spaces before stops dropped (e.g. 875 *Israelitarum ,*, 876 *es ,* and *nos ,*, 899 *vestibulo ,*, 907 *venisset ,*,
  919 *commisistis ,*, 936 *alienas ,*, 942 *Asaelis ,*, 946 *sacerdos ,*, 980 *ziza ,*, 983 *bus ,*, 988 *Simeon ,* and
  *Beniamin ,*, 1004 *extraneas ,*).
- **Stray marks, not written**: 899 a pale speck before *cubicu-* (6×, not an asterisk); 882 a speck between
  *Iehielis* and *filius*; 989 a tick after *Samarias.*; 936 a hairline scratch across *alienas, con-*.

## Paragraph indents and drop capitals

Indented lines: rows **895** (*Tum Esdras surrexit*, 10:5) and **917** (*Ad quos Esdras sacerdos*, 10:10). No others
(all four columns checked at the left edge; 926 *Ad hæc*, 929 *Sed et*, 973 *Ex Israelitis*, 992 *A Bani*, 1001 *A
Nebone* stand flush). Drop capital: *INterea* (the first lost line, +900; *I* over three lines, *N* a capital).

## Footnotes

None on 538, and none for Ezra on 539 (the *b)* at 539's foot, *scilicet regni Artaxerxis.*, belongs to Nehemiah 1:1).

## G./L./H. marks and asterisks

None.

## Rows lost, added, removed

- **Lost and added (5)**: the first five text lines of chapter 10 (538 col. 0, under *CAPVT X.* and its summary), which
  the vote lacks entirely (its line numbers jump from 9 to 19), added as `+ 538 0 900–904` right after `\c 10`:
  *INterea dum flens Esdras, et an- / te fanum iacens, orat, et pecca- / tum confitetur: conuenit ad / eum ingens
  Israelitarum, virorum, / mulierum, puerorum frequentia.* (1750 has them).
- Added (1): `+ 538 1 900 % dus` (catchword).
- Removed (2): 966, 967 (running head of 539).
- No line joined by the OCR. Words the vote lost or garbled and the page has: 879 *potest.* (stop), 893 *fiat* (vote
  *bat*), 912 *Beniamitæ* (vote *Benia-/itar*), 913 *diebus* (vote *die-/us*), 923 *Deo,* (lost), 933 *præficiantur*,
  942 *Iaazia* (vote *Iaatia*), 951 *transactum*, 959 *consenserunt,* (comma lost), 965 *Iozaba-* (vote *Icjaba-*),
  980 *Hananias* (vote *Ananias*, from 1750), 983 *Saal* (vote *Sal*, from 1750), 999 *Azarel* (vote *Azarei*), 1002
  *Ioel* (vote *loci*).

## Wording doubts (1738 against 1750)

No difference in wording beyond names and punctuation:
- 10:28 *Hananias* (1738, the *H* clear) – *Ananias* (1750 OCR). KJV Hananiah.
- 10:29 *Saal* (1738, clear at 2.2×) – *Sal* (1750). KJV Sheal.
- 10:37 *Mattenais* (1738) – *Mattenias* (1750 OCR). KJV Mattenai.
- 10:27 *Zattu* (1738) – *Zatu* (1750 OCR).
- 10:43 *Ioel* – *Ioël* (1750). 10:44 *libe / ros* – *libe- / ros* (1750).
- Punctuation only: 10:3 *eorum, qui … reuerentur, decretum* – *eorum qui … reverentur decretum*; 10:5 *Israelitas ad*
  – *Israélitas, ad*; 10:11 *Iouæ, maiorum vestrorum Deo,gloriam,vt* – *Iouae maiorum vestrorum Deo gloriam, vt*;
  10:15–16 *paruerunt exsules: delectique* – *paruerunt. exsules; delectique* (1750 OCR, noisy).
- Otherwise spelling (1750 *ae*, *v* for *u* at line starts, *Israëlitae*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 9:15 and 10:1–44 read against the KJV. Castellio's renderings, not losses: 10:1's "for the people wept very
sore" opens his 10:2 (*Et magnum populo ploratum edente*); 10:4 "we also will be with thee" as *nam tua æque ac nostra
refert*; 10:9 "sat in the street of the house of God" as *adfuerunt vniuersi in templi area*; 10:11 "make confession
unto the LORD" as *tribuite hanc Iouæ … gloriam*; 10:19 "a ram of the flock" as *arietem*; 10:20 ff. "of the sons of"
as *Ab/A … orti* or the ablative of the father's name. Every name in 10:18–44 is present, counted against the KJV
verse by verse (18: 4; 20: 2; 21: 5; 22: 6; 23: 6 with Kelita; 24: 1 + 3; 25: 7; 26: 6; 27: 6; 28: 4; 29: 6; 30: 8;
31–32: 8; 33: 7; 34–42: 3 a verse; 43: 7). Every other clause is present: 9:15 (righteous, escaped, trespasses, cannot
stand), 10:1–17 (the gathering, Shechaniah's counsel, the oath, Ezra's fast in Johanan's chamber, the proclamation
and its penalty, the assembly in the rain, Ezra's charge, the people's answer and proposal, Jonathan and Jahaziah, the
sitting of the tenth month, the end in the first month), 10:44. No clause the page has is missing from my reading.

## Uncertain readings and how settled (please look)

- **Row 879 *potest.*** (leaf 538 col. 0, line 8, end of 9:15): the *ſt* ligature's foot ends in a round blob touching
  it, where *nobis est.* (row 928) has the stop clearly apart; read as a full stop set tight against the *t* (8×). The
  vote has no stop. **Please look.**
- **Row 923 *Deo,gloriam***: comma, not semicolon (above, 10×).
- **Row 918 *ita***: the *i* is blotted into a dark mark; read *ita* (4×; 1750 *ita*).
- **Row 905 *mnes***: the *s* has lost its lower half; read *mnes*.
- **Row 938 *se-***: the *s* (long) and *e* blotted; read *se-* (*senatores*).
- **Row 957 *Eliezer***: the *z* is blotted; read *Eliezer* (5×).
- **Row 999 *Azarel***: see above.
- **10:4 at *Surge***, **10:8 at *ac quisquis***, **10:16 at *delectique***, **10:32 at *Beniamin***: placed after a stop
  and a wide space in the numeral's line (the margin numerals for 4 and 8 stand between two lines).
- 539 col. 0's numerals (23–31) placed by gutter fragments, the sequence and the sense; 1750 numbers them the same.

## Summary

131 rows of the vote's range (875–1005) read; 2 removed (966, 967); 6 added (the five lost lines of 10:1, the catchword
*dus*); 135 rows written (with the header, 136 lines); 105 rows changed from the vote.
