# Nehemiah 1–13, phase 1: the readers' notes

The five readers' notes as written (2026-11-27), three or four leaves each, for `neh1-13-transcription.md`. Row numbers
are those of `data/witnesses/read-1738/Neh1-13.voted.tsv` (and of the `row` column of `Neh1-13.corrections.tsv`);
verse numbers are 1738's. The readers' rows, the brief, `STATUS.md` and `merge.py` are in `data/review/neh1-13-readers/`;
the aligner's report is `align-1.md` there.

## Settled by Claude at the merge (2026-11-27)

Each looked at on the reading sheet (`sources/archive/crops/sheets/lines/Neh1-13.voted-NNN.jpg`).

- **Readers' asks, looked at and kept**: row 221 *Henadadì* (3:18): a short slanted stroke over the last *i*, not the
  round dot of the line's other *i*s; written as a grave, as reader 01 read it. Row 328 *hostibns* (4:15) and row
  1073 *Sàllus* (11:7) are left as the readers read them at 8× (not looked at again), with the other asks (rows 10,
  105, 274, 370, 379, 604, 931, 1022, 1065, 1123, 1313, 1347, 1392; the footnotes' *hostes* and *Deuteron,*).
- **Paragraphs**: the hOCR's indents and the readers' agree but at one place: row 78 (*Et rex adsidente*, 2:6; leaf 540
  col. 0 line 42) starts flush beside its margin numeral, after a full line: the hOCR's paragraph taken out
  (`data/decisions/Neh.orig.tsv`).
- **Line ends printed without a hyphen or with a stop**: 2:12 *homi- / minum* (the syllable printed twice: the printed
  text joins at the hyphen, *homiminum*), 11:22 *fu. / it* (a stop where the hyphen belongs: the printed text has *fu.
  it*): questions for Nathan (`neh1-13-transcription.md`).
- **Verse starts** placed by the readers a line from the margin numeral, or by sense where the gutter took the numeral,
  were left as they placed them: the aligner moved every verse to the KJV's starts in any case.

---

# Reader 01: rows 2–236 (Neh 1:1 *ANNO* – 3:23 *Deinde Beniamin et Hasubus con-*), leaves 539–541

Every row was read on the whole page images (`1738-page-0539/0540/0541.jpg`), each column cut into bands at 1.2× with
ffmpeg, and at 3–7× for doubtful letters, stops, accents and margin numerals; the gutter margins (540 col. 1, 541
col. 0) were cut separately with raised contrast for numeral fragments. The reading sheets were not needed: the vote's
leaf/column/line labels match the pages line for line (539 col. 0 = 18 lines of Nehemiah below the title + footnote,
col. 1 = 21 + signature/catchword; 540 col. 0 = 11 + 33 after *CAPVT II.*, col. 1 = 51 + catchword; 541 col. 0 = 10
+ 35 after *CAPVT III.* + footnote, col. 1 = 50 + signature/catchword). 1750 (`sources/archive/1750/text.txt` lines
67038–67360, set line for line like 1738 here) was used only as a check on wording and on the margin numbers the gutter
cut.

## Leaves and what is on them

- **539** (p. 467, recto, running head *Cap. 10. 1. LIBER I. II.*): end of Ezra (10:25 *dus et Elasa* – 10:44) in both
  columns above the ornament (not mine), title *ESDRAE LIBER II.*, then in col. 0 *CAPVT I.* and its italic summary
  (*Nehemiæ Hachaliæ filii historia, lacrimæ, precatioque ad Iouam.*; not in the vote, nothing removed). Col. 0 rows
  3–20 (1:1 *ANNO* – 1:5 *et clementia*; `\c 1` = row 2), footnote *b)* row 21 (the vote's own row, line 65); col. 1
  rows 22–42 (1:5 *vteris* – 1:9 *et in locum,quem*), signature and catchword row 43 `% Gg 2 tuo`. **Labels**: the
  vote's col. 0 (lines 44–65) and col. 1 (lines 66–87) are right: Nehemiah's text begins in the left column under the
  title and runs on in the right column beside the chapter heading; no row is in the wrong column.
- **540** (p. 468, verso, *ESDRAE Cap. 1. 2.*): col. 0 rows 44–54 (1:9 *tuo nomini* – 1:11 *concilies.*), rule,
  *CAPVT II.* and summary (*Nehemias regis prægustator. Ad illum rex, benignus, exoratus. Muri hierosolymitani ruina.
  Piorum derisiones ab improbis.*; not in the vote), `\c 2` (row 55), rows 56–88 (2:1 *ERam* – 2:8 *ligna suggerat*);
  col. 1 rows 89–139 (2:8 *ad resarciendas* – 2:19 *Sanaballatus Horoni-*). Foot: catchword *us,* under col. 1 →
  added `+ 540 1 900 % us,`. No signature (verso), no footnote.
- **541** (p. 469, recto, *Cap. 2. 3. LIBER II.*): col. 0 rows 140–149 (2:19 *us, et Tobias* – 2:20 *Hierosolymis.*),
  rule, *CAPVT III.* and summary (*Muri vrbis instauratio. Instauratores.*; not in the vote), `\c 3` (row 150), rows
  151–185 (3:1 *ERgo* – 3:9 *partis Hieroso-*); footnote *c)* at the page foot (set across, under col. 0, its call in
  col. 0) → added `+ 541 0 900 % c) vsque ad eum locum, secundum quem solium prætoris erat.`; col. 1 rows 186–235
  (3:9 *lymorum.* – 3:23 *Hasubus con-*), signature and catchword row 236 `% Gg 3 tra`.

**Chapter rows.** `\c 1` (2), `\c 2` (55), `\c 3` (150) stand where the page's *CAPVT I./II./III.* stand: kept.

## Verse numbers

Margins: 539 col. 0 on the left, in the gutter but legible (1–5, partly cut); 539 col. 1 on the right, clear (6–9);
540 col. 0 on the left, clear (10, 11; ch. 2 1–8); **540 col. 1 on the right, in the gutter**: 9 clear, 10–16 show
only the first digit `1`, **17, 18, 19 not visible at all**; **541 col. 0 on the left, in the gutter**: only a `)`
fragment (the right side of *20*'s 0) beside row 144 and a `,` tail (of *2*) beside row 157; ch. 3's 1, 3–9 not
visible; 541 col. 1 on the right, clear (10–23). No numeral misprinted. The vote's numbers were off throughout (ch. 1
counted from 2 at *Hiero-/solymis*, ch. 2 and 3 lagging by up to fourteen); every `#N` placed again.

- **Ch. 1** (11 verses, as KJV): **1** *ANNO* (3), **2** *aduenit* (5; the *2* beside *Susis essem: aduenit*, after
  the colon and a wide space), **3** *responderunt* (10; **placed by sense**: the *3* stands beside *solymis
  interroganti responderunt,*, a line opening mid-word with no stop in it; the KJV's 3 begins "And they said unto
  me", so the start is *responderunt*; **please look**, leaf 539 col. 0, the eighth line of Nehemiah), **4** *His
  ergo* (15, line start), **5** *o Ioua* (18; after *interpellaui:* and a wide space), **6** *habe* (23; after
  *conseruantes,* and a wide space), **7** *Quæ nos* (29), **8** *Me-/mento* (33), **9** *Quumque* (38), **10** *Atque
  tui serui* (45), **11** *Obsecro* (48, line start).
- **Ch. 2** (20 verses; 1738's 2:1 begins with *ERam autem regis prægustator.* = KJV 1:11b, then *Igitur in mense
  Nisan* = KJV 2:1): **1** *ERam* (56), **2** *qui fit* (63, line start; KJV 2 begins a line earlier at *ita me rex
  adlocutus est*), **3** *Hic ego* (65; after *est.* and a wide space; KJV 3 begins at *rex in perpetuum viue*, row
  66), **4** *Et rex* (71; after *consumtis?* and a wide space), **5** *si tibi, rex* (73; after *ita dixi:* and a wide
  space; KJV 5 "And I said" = *ita dixi*), **6** *Et rex adsidente* (78, line start), **7** *si tibi placet* (83; the
  *7* beside *spondi: si tibi placet*, a line opening mid-word; the start after the colon and wide space in that line,
  as Ezra 8:18; KJV 7 "Moreover I said" = *atque ita re-/spondi*), **8** *Præter-/ea* (86), **9** *Tum rex mihi* (92,
  line start; = KJV 8b–9), **10** *Quod vbi audiuit* (96; `1` visible), **11** *Ego postquam* (102, indented; `1`
  visible), **12** *neque cui-/quam* (105; the `1` beside *minum comitatu: neque cui-*, a line opening mid-word; the
  start after the colon and wide space; KJV 12 begins earlier at *no-/ctu surrexi*, row 103–104; **please look**),
  **13** *Igitur noctu* (110; `1` visible), **14** *perrexi ad* (115; `1`), **15** *adscendi* (119; `1`), **16**
  *Nesciebant* (122; `1`), **17** *Tum eis* (128; not visible; after *caueram.* and a wide space), **18** *Itaque no-/bis*
  (131; not visible; placed as 1750, whose *18* stands beside the same line *portis igne combustis. Itaque no-*; KJV
  18 begins later at *Quumque eis ostendissem*, row 134), **19** *Quod vbi audiuere* (138; not visible; 1750 the same
  line), **20** *Qui-/bus* (144; the `)` fragment beside the line; after *rebellaremus.* and a wide space).
  **For `versify`**: 1738 2:1 = KJV 1:11b + 2:1; 2:3 = KJV 2:2b–3a; 2:9 = KJV 2:8b–9; 2:12 begins mid KJV 12; 2:18
  begins inside KJV 17.
- **Ch. 3** (to v. 23, as KJV): **1** *ERgo* (151), **2** *Secundum hunc* (157; `,` fragment), **3** *Portam autem*
  (159), **4** *Secundum hos refecit Me-* (163), **5** *Se-/cundum hos refecere Thecuani* (167; after *filius.*), **6**
  *Portam veterem* (171, line start), **7** *Secundum eos* (175), **8** *Secundum hos refecit Oziel* (179, line start),
  **9** *Secundum hos refecit Raphaias* (183): 3–9 not visible, placed by the sense, the stops and wide spaces and the
  KJV's divisions (1750 has *2*, *3*, *4* at the same places); **10** *Et porro Iadaias* (186), **11** *Al-/teram* (188),
  **12** *Secun-/dum* (191), **13** *Portam vallis* (195), **14** *quam refecit Melchias* (200; after *fimariam,* and a
  wide space), **15** *Portam fontis* (203), **16** *Post hunc* (210), **17** *Post eum refecerunt Leuitæ* (216, line
  start), **18** *Post eum refecerunt eorum cognati* (220), **19** *Secundum hunc refecit Ezer* (223), **20** *Post
  hunc ad mon-/tem* (226), **21** *Post eum Meremothus* (230), **22** *Post hunc sacerdotes* (234), **23** *Deinde
  Beniamin* (235).

## Letters lost in the gutter

None in the text: 541 col. 0's first letters and 540 col. 1's last letters are all visible, though close to the fold.
Only the margin numerals are lost (above).

## Misprints and odd forms kept as printed

- **Rows 104–105 *homi-/minum*** (2:12): the page prints *homi-* at the line end and *minum comitatu:* on the next line
  (the syllable *mi* set twice; zoomed 3×). Written as printed; the vote had *hom-/inum*. 1750 *ho-/minum*. The edited
  text will want *hominum*.
- **Row 142 *contemtione*** (2:19): printed *conte* + *n* + a separate undotted minim + *tione* (4×): an *m* whose last
  arch is broken, not *contenitione* (vote) nor *contentione*; written *contemtione* (1750 *contemtione*).
- **Row 221 *Henadadì*** (3:18): over the last *i* stands a short stroke slanting down to the right (5–7×), unlike the
  round dots of *filius* beside it; written as a grave, as printed. **Please look** (leaf 541 col. 1, line 36): if it
  is only a slanted dot, *Henadadi*.
- **Row 165 *Mosollamus***: the first *o* has a bar through it (a damaged *o*, like θ, 4×); written *o*.
- **Row 221 *Bauais*** (KJV Bavai): the *u* worn to two minims; *Bauais* (vote *Baneis*; 1750 *Bauais*).
- Names as printed: 4 *Casleu*, 5 *Susis*, 6 *Hananis*, 87 *Asaphum*, 97/139 *Sanaballatus Horonius*, 98/140 *Tobias
  … Ammonita*, 141 *Gesemus Arabs*, 151 *Eliasibus*, 156–157 *Hana-/neelis*, 158 *Hierichuntii*, 159 *Zacchur Amris*,
  160–161 *Has-/naæ*, 164 *Meremothus Vriæ*, *Haccosi*, 165–166 *Mosollamus Barach-/iæ*, *Mesezabelis*, 167 *Sadocus
  Baanæ*, 168 *Thecuani*, 171–172 *Ioiada / Phasææ*, *Mosollamus Besodiæ*, 175–177 *Ma-/latias Gabaonensis*, *Iadon
  Mero-/notita*, *Gabaonenses*, ***Masphani*** (vote *Maspham*; 4×, clear *ni* with its dot), 179–180 *Oziel Hara-/iæ*,
  181 *Ananias Haracaimi*, 184 *Raphaias Huris*, 186–187 *Iadaias Haro-/maphi*, 188 *Hattus Hasabaniæ*, 190–191
  *Melchias Harimi*, *Hasu-/bus Phahathmoabi*, 192 *Sellumus Halois*, 195–196 *Ha-/num et Zanoenses*, 200–202 *Melchias
  Rechabi*, *Bethaccaremæ*, 204–205 *Sellum Cholhozis*, *Masphensis*, 208 *Siloæ*, 211 *Nehemias Azboci*, 213
  *bethzurensis* (lower case), 216–217 *Rehu-/mus Banis*, 218 *Hasabias*, 219/222 *ceilani* (lower case), 223 *Ezer
  Iesuæ*, 224 *Masphæ*, 227 *Baruchus Zabbais*, 229/232–233 *Eliasibi*, *Elia-/sibi*, 230 *Meremothus*, 235 *Beniamin et
  Hasubus*. Numeral in words: 199 *mille*.
- Other forms: 59 *adpositum* (vote *appositum*), 62 *adlocutus*, 78 *adsidente*, 94 *adgressus*, 119 *adscendi*, 147
  *adgredi*; 71 *consumtis*; 137 *cœperunt*; 64 *ægrotes*; 69 *vrbe* lower case (vote *Vrbe*); 124 *Iudæis* and 100
  *Israelitarum* capital (vote lower case); 7 *Iudæa* (æ, 3.5×); 114–115 *comb-/ustas*; 213 *ctus* after *tra-*.
- Commas without a following space, kept: 29 *te,ego*, 42 *locum,quem*, 85 *epistolæ,qui*, 92 *mihi,Dei*, 187
  *filius,idque*, 214 *sepulcrum,et*.
- Tight settings given their space: 24 *quæso et*, 35 *tuo promisisti*, 120 *inspectis muris*, 216 *Leuitæ Rehu-*, 223
  *Ezer Iesuæ*, 230 *eum Meremothus*.
- Worn hyphens printed as round raised dots, written as hyphens (as earlier readers did): 8 *captiui-*, 15 *ali-*, 125
  *primati-*, 212 *tra-*.
- Spaces before stops dropped (e.g. 4 *Casleu ,*, 46 *sunt ,*, 51 *precibus :*, 62 *tristis :*, 80 *es ?*, 156
  *centenariam ,*, 177 *notita ,*).
- **Stray marks, not written**: row 61 *que apud*: a faint smudge between the words at mid-height (3×), no stop (the
  sense runs on *idque apud eum præter solitum tristis*); row 155 *ostiis*: nothing; row 162 *ostia*: the *i* dot
  slants a little (4×), an ordinary dot.

## Paragraph indents and drop capitals

Indented line: row **102** (*Ego postquam Hierosolymam*, 2:11; the line above, *ret.*, ends short). No others (all six
columns checked at the left edge). Drop capitals: row 3 *ANNO* (A over four lines), 56 *ERam* (E over three lines),
151 *ERgo* (E over three lines).

## Footnotes

- Row **21** `% b) scilicet regni Artaxerxis.` (the vote's row, 539 col. 0 line 65): the italic *b* stands after
  **ANNO** (1:1 *ANNO b vicesimo*, row 3); taken out of the text row.
- Added `+ 541 0 900 % c) vsque ad eum locum, secundum quem solium prætoris erat.`: printed across the page foot under
  col. 0; the italic *c* stands before **vsque** (3:7 *et Masphani c vsque ad solium prætoris Syriæ*, row 178); taken
  out of the text row (the vote had `c vsque`).

## G./L./H. marks and asterisks

None on these leaves.

## Rows lost, added, removed

- Removed: none.
- Added (2): `+ 540 1 900 % us,` (catchword), `+ 541 0 900 % c) …` (footnote).
- Rows 43 and 236 rewritten as `% Gg 2 tuo` and `% Gg 3 tra` (signature and catchword; the vote had `Gg % tuo`, `G g 3
  tra`).
- No text line lost; no line joined by the OCR. Words the vote garbled and the page has: 44 *tuo nomini* (*uo
  notnini*), 48–51 *Obsecro … attentam … tum … tui* (first letters lost by the OCR), 56–58 (*T~^Ram*, *Ki Igitur*,
  `"*— ^no`), 97 *Sanaballatus* (*banaballatus*), 104–105 *homi-/minum* (*hom-/inum*), 142 *contemtione*
  (*contenitione*), 144 *Qui-* (the vote's `>` was the numeral fragment), 177 *Masphani* (*Maspham*), 186–187
  *Haro-/maphi filius,idque* (*Hero / filius idque*), 213 *ctus* (*gus*), 221 *Bauais Henadadì* (*Baneis Henadadi*),
  226–227 *mon-/tem* (*mon / rem*), 230 *Meremothus* (*Meremothusi*).

## Wording doubts (1738 against 1750)

- 1:10 *Atque tui serui sunt* (1738, row 45, clear) – *Atqui tui serui sunt* (1750 OCR). Kept.
- 2:12 *homi-/minum* (1738) – *ho-/minum* (1750): 1738's misprint (above).
- Punctuation only: 1:3 *interroganti responderunt* – *interroganti, responderunt*; 1:10 *magna vi et valida* – *magna
  vi, et valida*; 2:5 *Iudæam ad vrbem* – *Iudaeam, ad vrbem*; 2:6 *Tum ego,* – *Tum ego*; 2:7 *qui me, donec* – *qui
  me donec*; 2:9 *et equitibus, a rege* – *et equitibus a rege*; 2:10 *Ammonita, ægerrime* – *Ammonita: aegerrime*; 2:15
  *vallis, et, per eam* – *vallis, et per eam*; 2:20 *cultores eo propitio, ædificationem* – *cultores, eo propitio
  aedificationem*; 3:1 *et iidem, erectis eius ostiis, eam* – *et iidem erectis eius ostiis eam*; 3:3 *contignarunt, et*
  – *contignarunt et*; 3:21 *Eliasibi vsque* – *Eliasibi, vsque*.
- Otherwise spelling (1750 *ae* for *æ*, *Israëlitarum*, *Ceilani* capital, *appositum*) and OCR noise (*quum Mosi*,
  *adhorrentes*, *solidum*, *bethurensis*, *Repumus*).

## Omission check (against KJV/BSB)

Each verse KJV 1:1–3:23 read against the KJV. Castellio's renderings, not losses: 1:1 "The words of Nehemiah the son of
Hachaliah" is not in the text (it is in the chapter summary, *Nehemiæ Hachaliæ filii historia*); 1:11 "For I was the
king's cupbearer" opens 1738's ch. 2 (*ERam autem regis prægustator.*); 2:8 "the gates of the palace which appertained
to the house" as *portas arcis, quæ ad templum sita est*; 2:18 "And they said, Let us rise up and build. So they
strengthened their hands" as *illi probe confirmati, cœperunt ad ædificandum inuicem cohortari*; 3:1 "the tower of
Meah … the tower of Hananeel" as one tower, *turrim centenariam, quæ Hananeelis vocatur*; 3:8 "of the goldsmiths" as
*aurifex*, "the son of one of the apothecaries" as *Haracaimi filius* (a name); 3:7 the governor's throne glossed by
note *c*; 3:14 "he built it, and set up the doors thereof, the locks thereof, and the bars thereof" as *eaque
instaurata seras et repagula posuit* (no *ostia*; 1750 the same); 3:20 "earnestly" as *ad montem* (Castellio's
reading). Every other clause is present: 1:2–11 (Hanani's report, the mourning, the whole prayer), 2:1–20 (the king's
question, the request, the letters, Sanballat and Tobiah, the night inspection, the call to build, the mockery and the
answer), 3:1–23 (each builder and gate). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **1:3 at *responderunt*** (row 10), **2:12 at *neque*** (row 105), **2:18 at *Itaque*** (row 131, numeral lost;
  1750): placed as above; please look at the first two.
- **Row 221 *Henadadì***: grave or slanted dot; please look.
- **2:17–19, 3:1, 3:3–9**: numerals lost in the gutter; placed by the stops, wide spaces and sense (and 1750 where it
  has them).
- Stops checked at 3–4×: 18 *interpellaui:* (colon), 63 *tristi?*, 72 *petis?*, 80 *es?* and *rediturus?* (question
  marks), 101 *ret.*, 125 *primati-* (worn hyphen, not a stop), 234 *pagorum.* (stop).

## Summary

235 rows of the vote's range (2–236) read; 0 removed; 2 added (catchword *us,*, footnote *c)*); 237 rows written
(with the header, 238 lines); 191 rows changed from the vote. `\c 1` (2), `\c 2` (55), `\c 3` (150) checked on the
page and kept. 1738's chapter 2 begins at KJV 1:11b (*ERam autem regis prægustator.*).

---

# Reader 02: rows 237–523 (Nehemiah 3:23 *tra domos suas* – 6:17 *Atque illo quidem tempore com-*), leaves 542–544

Every row was read on the whole page images (`1738-page-0542/0543/0544.jpg`), each column cut into eight bands at
1.5× with ffmpeg, and at 4–7× for doubtful letters, stops and marks; 543 col. 0's gutter margin was cut separately
with raised contrast for the numeral fragments. The reading sheets were not needed beyond the row labels. 1750
(`sources/archive/1750/text.txt` lines 67350–67800) was used only as a check on wording. The vote's leaf/column/line
labels match the pages line for line, except leaf 544 col. 0's last four lines (rows 472–475), which the vote labels
lines 92–95 (the OCR's order; they are col. 0's lines 48–51 on the page, under *opere occupatum*): labels kept as
the vote gives them, the rows in page order.

## Leaves and what is on them

- **542** (p. 470, verso, running head *ESDRAE Cap. 3. 4.*, not in the vote): col. 0 rows 237–269 (3:23 *tra domos
  suas* – 3:32 *negotiato-/res.*), rule, *CAPVT IIII.* and its italic summary (*Derisores aduersarii. Muri absolutio
  per armatos. Instauratorum adsiduitas, et studium.*; not in the vote, nothing removed), `\c 4` (row 270), rows
  271–281 (4:1 *POstquam* – 4:3 *Et Tobias Ammonita, qui*); footnote d) under col. 0 → added `+ 542 0 900 % d) sæpe.`;
  col. 1 rows 282–331 (4:3 *apud eum erat* – 4:15 *in muros rediimus.*). Foot: catchword *Atque* under col. 1 → added
  `+ 542 1 900 % Atque`. No signature (verso).
- **543** (p. 471, recto, *Cap. 4. 5. LIBER II.*): col. 0 rows 332–362 (4:16 *Atque ex eo die* – 4:23 *tenen-/tes.*),
  rule, *CAPVT V.* and summary (*Fœneratorum iniquitas. Nehemiæ concio, probitas, preces ad Iouam.*; not in the vote),
  `\c 5` (row 363), rows 364–377 (5:1 *INterea* – 5:5 *Iam quum*); col. 1 rows 378–427 (5:5 *eiusdem sint* – 5:14
  *ego meique co-*). Foot: signature *Gg 4* and catchword *gnati* under col. 1: the vote's row 428 (`G g 4 gnati`),
  written `% Gg 4 gnati` (the form of Ezra's `% Ff 5 nagin-`).
- **544** (p. 472, verso, *ESDRAE Cap. 5. 6.*): col. 0 rows 429–454 (5:14 *gnati victu prætorio* – 5:19 *ei populo
  feci.*), rule, *CAPVT VI.* and summary (*In Nehemiam insidiæ ab aduersariis. Istius ad insidiatores responsio
  virilis.*), `\c 6` (row 455), rows 458–475 (6:1 *POstquam auditum est* – 6:4 *eadem respon-*); footnote e) printed
  across the page's foot (under both columns), its letter in col. 0 → added `+ 544 0 900`; col. 1 rows 476–523 with
  two lines added (6:4 *dissem:* – 6:17 *Atque illo quidem tempore com-*). Foot: catchword *pluri-* under col. 1 →
  added `+ 544 1 902 % pluri-`. No signature (verso).

**Chapter rows.** `\c 4` (270), `\c 5` (363) and `\c 6` (455) stand where the page's *CAPVT IIII.*, *CAPVT V.* and
*CAPVT VI.* stand: kept. **Rows removed (2)**: 456 (`#1 Jfliiu`) and 457 (`ltd inJi'Jiaitres responsio virifit.`), the
OCR's reading of chapter 6's italic summary; the `#1` moved to 458 *POstquam*.

## Verse numbers

Margins: 542 col. 0 on the left, clear (24–32; ch. 4's 1–3); 542 col. 1 on the right, clear (4–15); 543 col. 0 on
the left, **in the gutter**: 16–23 show only the second digit (`6`, `7`, `8`, `9`, `o`, `1`, `2`, `3`), ch. 5's 1–5
only slivers (a stroke beside *INterea*, a comma-like fragment beside *rela.*, half a `3` beside *uamus.*, a fragment
beside *comparemus.* and *sumsimus*), placed by the sequence, the wide spaces and the sense (1750 and the KJV agree);
543 col. 1 on the right, clear (6–14); 544 col. 0 on the left, clear (15–19; ch. 6's 1–4); 544 col. 1 on the right,
clear (5–17). No numeral misprinted. 1738's chapters 3–6 number as the KJV (ch. 4 begins at KJV 4:1, *Sanballat
heard*). The vote's numbers were off throughout (`#16 Deinde Bennuis`, `#23 et Hanun`, `#2 qui apud eum`, `#6 Atque
ex eo die`, `#1`/`#2` in ch. 6 on the summary …); every `#N` placed again.

- **Ch. 3** (from 24): **24** *Deinde Bennuis* (239; after *ædes suas.*), **25** *Deinde Phalal* (242), **26** *et
  dedititii* (246; the *26* beside *Phaadias Pharosi filius, et dediti-*, the start after the comma and a wide space:
  *Phaadias Pharosi filius* ends KJV 25, *et dedititii, Ophel incolentes* is KJV 26), **27** *Deinde Thecuani* (249),
  **28** *A porta equorum* (252), **29** *Deinde Sadocus* (254), **30** *Deinde Ananias* (258; the vote's `#23` at *et
  Hanun* removed: one verse, as KJV 30), **31** *Deinde Melchias* (262), **32** *Inter cœnaculum* (266).
- **Ch. 4**: **1** *POstquam* (271), **2** *Quid faciunt* (274): the *2* stands beside *cœpit deridere Iudæos. Quid*,
  a line opening with a whole word (*iratus,* / *cœpit*); placed at *Quid* after the stop and a wide space (KJV 4:1
  ends *mocked the Jews*, 4:2 *What do these feeble Jews?*); **please look** (leaf 542 col. 0, the line under *gna cum
  indignatione iratus,*). **3** *Et Tobias* (281), **4** *Exaudi* (285), **5** *Ne eorum* (289), **6** *Igitur* (292),
  **7** *postquam audiuere* (296; after *haberet;* and a wide space), **8** *vt vniuersi* (301; after *tulerunt,* and
  a wide space; KJV 8 *And conspired*), **9** *At nos* (304), **10** *quamuis* (307; after *muniuimus:* and a wide
  space), **11** *Statuerant* (311), **12** *Sed id* (314), **13** *collocaui* (318; after *sent:* and a wide space),
  **14** *et prouisa re* (321; after *armatos,* and a wide space; KJV 14 *And I looked*; the vote had it at
  *optimates*), **15** *Ita postquam* (327), **16** *Atque ex eo die* (332, line start), **17** *Qui onera* (337), **18**
  *Aedificatores* (340), **19** *Monueram* (342), **20** *Proinde* (346), **21** *Ita nobis* (350), **22** *Atque
  eodem* (353), **23** *nec ego* (358; after *essemus:* and a wide space).
- **Ch. 5**: **1** *INterea* (364), **2** *Erant qui* (367), **3** *Alii sic* (371), **4** *Nonnulli ita* (374), **5**
  *Iam quum* (377), **6** *Hac ego* (385), **7** *Ac postquam* (387), **8** *ergo nos* (392; the *8* beside *concione,
  ita locutus sum:  ergo*, placed after the colon and the wide space; *ita locutus sum* thus closes 1738's v. 7,
  though KJV 8 begins *And I said unto them*), **9** *Nonne in metu* (400; the *9* beside *tis, inquam ego. Nonne in
  me-*, a line opening mid-word, the start after *ego.* and a wide space; *istud non recte facitis, inquam ego* (KJV
  9a *It is not good that ye do*) thus stays in 1738's v. 8), **10** *Ego quoque* (403), **11** *reddite* (407, line
  start), **12** *Tum illi* (411), **13** *Deinde gremium* (416, line start, not indented), **14** *Ceterum* (422),
  **15** *quum decessores* (430, line start), **16** *Nec solum* (436), **17** *Iudæi autem* (440), **18** *Itaque*
  (444), **19** *Memento* (452, line start).
- **Ch. 6**: **1** *POstquam* (458), **2** *miserunt* (464; after *portis:)* and a wide space; KJV 2 *That Sanballat
  and Geshem sent*), **3** *Quibus ego* (469), **4** *Quumque* (474, line start), **5** *misit* (476; after *dissem:*
  and a wide space), **6** *fama est* (479), **7** *Quin etiam* (483), **8** *Ad hæc* (488, line start; the numeral
  level with this line), **9** *Omnes enim* (490), **10** *Quumque domum* (494), **11** *respondi* (501), **12**
  *Deinde intellexi* (504), **13** *et ideo* (509, line start), **14** *Memento* (512), **15** *Est autem* (517,
  indented), **16** *Cuius rei fama* (519), **17** *Atque illo* (523, line start, not indented).

## Letters lost in the gutter

None in the text: 543 col. 0's inner margin cuts only the verse numerals (above). Row 435 *taceam*: the *t* faint but
there.

## Misprints and odd forms kept as printed

- **Row 328 *hostibns*** (4:15 *auditum est hostibns nostris*): the third-last letter is shaped as an *n* at 7× (arched
  and closed at the top, open below), i.e. a turned *u*; written `hostibns` as printed. **Please look** (leaf 542 col.
  1, the line under *dimicarent. Ita postquam audi-*). 1750 *hostibus*. The vote lost the word (`ditum est nostris`).
- **Row 420 *vacuus Et*** (5:13): no stop after *vacuus* (checked at 5×: a wide space, then the capital *Et*); 1750
  *vacuus. Et*. Written as printed.
- **Row 249 *turrim, Deinde*** (3:26–27): a clear comma (4×) before the new verse's capital *Deinde*; 1750 *turrim.*.
  Written as printed.
- **Row 379 *nos eorumque*** (5:5): between *nos* and *eorumque* a wide space and only a tiny faint speck at mid-height
  (6×), not the shape of a comma; nothing written; 1750 *nos, eorumque*. **Please look** (leaf 543 col. 1, line 2).
- **Row 403 *euitetis***: the first *t* is broken (only its stem and a dot show; the vote read `eui-etis`); the letter is
  a *t*, written so.
- Row 277 lower case *samaritanos* (long s); row 340 *Aedificatores* with *A* and *e* separate (not Æ; 4×); row 425
  *tricesimum* (1750 *trigesimum*); rows 389 *fœnus*, 265–266 *cœnaculum*, 274 *cœpit*, 299 *cœpta*.
- Names as printed: 238 *Maaseiæ*, *Ananiæ*, 239–240 *Bennuis Henadadi* (no accent; 1750 *Henadádi*), 241 *Azariæ*,
  242–243 *Phalal Vzais*, 246 *Phaadias Pharosi*, 247 *Ophel*, 249–250 *Thecuani*, 251–252 *Ophelis*, 254–255 *Sadocus
  Emmeris*, 256–257 *Semeias Secheniæ*, 258–259 *Ananias Selemiæ*, *Hanun Salaphi*, 260–261 *Mosollamus Barachiæ*,
  262 *Melchias*, 271/297 *Sanaballatus*, 281/297 *Tobias Ammonita*, 298 *Ammonitæ et Azotii*, 459/465/480 *Gosemo*,
  *Gosemus*, 467 *Onone*, 495 *Semeiæ Dalaiæ filii, Metabeelis*, 506–507 *Tobia*, *Sanaballato*, 513–514 *Tobiæ et
  Sanaballati*, *Noadiæ*, 518 *Elulis*, 425 *Artaxerxis*.
- Numerals (all in words): 259 *sextus*, 316 *decies*, 425–426 *vicesimo, ad tricesimum secundum*, 427 *duodecim*, 431
  *quadragenos*, 442 *centum quinquaginta*, 446 *sex*, 447 *decimo*, 474 *quater*, 476 *quinto*, 518–519 *vicesima
  quinta*, *quinquagesimo secundo*, 409 *centesimam*.
- Commas and a colon without a following space, kept: 283 *inquit,in*, 452 *Memento,vt*, *consulas,mi*, + row
  *increbuit:territæ* (4×: the colon touches *territæ*).
- Tight settings given their space: 239 *ædes suas*, 245 *ad atrium*, 261 *mus Barachiæ*, 294 *et eo iam*, 309 *tis
  baiulorum*, 312 *nec opinantes* (a thin space, 3×; 1750 *nec opinantes*), 317 *nobis accolebant*, 330 *et nos*, 334
  *arcus et*, 341 *accincti ædificabant*, 359 *cognati et*, *et me*, 387 *Ac postquam*, 414 *ego dixissem*, 418 *hoc
  præstiterit*, 429 *victu prætorio*, 446 *et balantes*, 450 *non exigebam*, 497 *ab aliis*, *vt nos in*, 505 *id ei*.
- Spaces before stops dropped (e.g. 237 *suas :*, 240 *filius ,*, 244 *turri ,*, 276–277 *samaritanos, )*, 296
  *haberet ;*, 300 *refici :*, 320 *ratim ,*, 386 *auditis ,*, 488 *respondi ,*, 499 *obseraremus ;*).
- **Stray marks, not written**: row **370** *inde*: a thin curved stroke over the final *e*, running on over the *f* of
  *frumentum* (5×), the shape of a hair or crease, not of this font's short wedge accents; row **486** *quum ea*: a
  small raised tick after *quum* (3.5×), on no letter. **Please look** at 370 (leaf 543 col. 0, the line above
  *uamus. Alii sic*).

## Paragraph indents and drop capitals

Indented line: row **517** (*Est autem absolutus murus die*, 6:15). No others (all six columns checked at the left
edge; 416 *Deinde gremium*, 332 *Atque ex eo die*, 523 *Atque illo* are flush). Drop capitals: row 271 *POstquam* (P
over two lines), 364 *INterea* (I over three lines), 458 *POstquam* (P over two lines).

## Footnotes

- `+ 542 0 900 % d) sæpe.` at the foot of 542 col. 0: its letter (italic *d*) stands in **col. 1, row 316**, before
  *decies* (4:12 *Iudæi illorum finitimi d decies ex omnibus locis*); taken out of the text row. The note is printed
  under col. 0 though its word is in col. 1.
- `+ 544 0 900 % e) collato a populo cellæ nomine, vt solebat prætoribus conferri.` printed across the foot of leaf 544
  (one line under both columns): its letter (a small raised *e*) stands in **col. 0, row 429**, between *victu* and
  *prætorio* (5:14 *victu e prætorio non viximus*, the governor's bread); taken out of the text row; placed after col.
  0's last row (475). The stop after *nomine* is a comma (5×, blotted).

## G./L./H. marks and asterisks

No *G.*, *L.* or *H.* marks. **One asterisk**, row 317 `accolebant,*` (4:12 *in quibus nobis accolebant, indicatum
venissent*), after the comma, with no footnote for it on the leaf (the only note, d), has its letter at *decies*):
taken out.

## Rows lost, added, removed

- Removed (2): 456, 457 (ch. 6's summary).
- Added (6): `+ 542 0 900 % d) sæpe.`, `+ 544 0 900 % e) collato …` (footnotes); `+ 542 1 900 % Atque`, `+ 544 1 902
  % pluri-` (catchwords); **`+ 544 1 900 postquam apud omnes hostes no-` and `+ 544 1 901 stros increbuit:territæ
  omnes nobis`** (6:16): two lines of 544 col. 1 that the vote had pasted onto the ends of col. 0's rows 470 and 471
  (`… me in tanto postquam apud omnes hostes no`, `opere occupatum, non posse dis- ftrosincrebuit:territae omnes
  nobis`); split off, the col. 0 rows keep only their own words.
- No other text line lost. Words the vote garbled and the page has: 239 *ædes* (*ardes*), 258 *lis.* (*o"s.*), 263
  *ædes* (*ides*), 281 *uis?* (*uis i*), 328 *hostibns* (lost), 379 *ti atque nos* (*at*), 380 *que nostri* (*ene*),
  392 *ergo* (*er*), 425 *tricesi-* (*triges-*), 429 *victu* (*vic"hj **), 431 *pulum* (*pviliiin*), 435 *taceam*
  (*laccam*), 453 *quæ* (lost), 502 *non eum* (*non cura*), 516 *tum,* (*rum,*).

## Wording doubts (1738 against 1750)

- 4:15 *hostibns* (1738, turned *u*) – *hostibus* (1750).
- 5:14 *tricesimum* (1738, clear) – *trigesimum* (1750).
- 3:25 *Phalal Vzais filius, a versuræ regione* (1738) – *Phalal / zais, a versurae regione* (1750's OCR, without
  *filius*; possibly the OCR's).
- 6:13 *peccarem, et apud eos* (1738) – *peccarem, / apud eos* (1750's OCR; probably the OCR lost *et* at the line end).
- 5:14 *victu e prætorio* (1738, note e) – *viu praetorio* (1750's OCR; no note letter seen).
- Punctuation only: 3:26 *turrim,* – *turrim.*; 5:5 *nos eorumque* – *nos, eorumque*; 5:13 *vacuus Et* – *vacuus. Et*;
  4:2 *lapidibus, iisque* – *lapidibus iisque*; 4:22 *auroræ, donec* – *aurorae donec*; 5:12 *facturosque, vt* –
  *facturosque vt*; 5:19 *Memento,vt … consulas,mi* – *Memento vt … consulas mi*; 6:10 *enim, qui* – *enim qui*; 6:12
  *persuasum,* – *persuasum*; 6:14 *vatum, qui* – *vatum qui*; 6:16 *intelligentes,* – *intelligentes*; 3:24 *domo ad*
  – *domo , ad*; 3:27 *prominentis vsque* – *prominentis , vsque*; 3:29 *filius contra* – *filius, contra*; 3:31
  *filius vsque*, *negotiatorum contra*, *anguli. Inter* – *filius, vsque*, *negotiatorum, contra*, *anguli, Inter*.
- Layout: 1750 runs 6:15 on (*deterrebant. Est autem*); 1738 indents it.
- Otherwise spelling (1750 *ae* for *æ*, *v* for *u* at some line starts, *iudaeos* lower case) and OCR noise.

## Omission check (against KJV/BSB)

Each verse KJV 3:23b–6:17a read against the KJV. Castellio's renderings, not losses: 4:2 *will they fortify
themselves? … will they make an end in a day? will they revive the stones* as *idne permittetur eis, vt sacrificent? vt
aliquando perficiant? vt ruderum lapidibus, iisque combustis, vtantur rediuiuis?* (no "fortify themselves"); 4:5 *for
they have provoked thee to anger before the builders* as *qui contra ædificantes indignentur*; 4:12 *they said unto us
ten times, From all places whence ye shall return unto us they will be upon you* as *decies ex omnibus locis, in
quibus nobis accolebant, indicatum venissent* (note d *sæpe*); 4:13 *in the lower places behind the wall, and on the
higher places* as *inferioribus locis post muros in fossis* (**the page has no "higher places"**; 1750 the same); 4:14
*your sons, and your daughters* as *liberis*; 4:23 *saving that every one put them off for washing* as *suum quisque
telum dextra tenentes*; 5:8 *or shall they be sold unto us?* folded into *et vos consanguineos vestros a nobis redemtos
emetis?*; 5:11 *that ye exact of them* as *quæ eis mutua dedistis*; 5:13 *Amen* as *ita faxit*; 5:18 *because the
bondage was heavy upon this people* as *quandoquidem populus is satis ipso opere onerabatur*; 6:2 *saying, Come, let us
meet together* as indirect *vt ad eos venirem, quo simul … consultaremus*; 6:9 *Now therefore, O God, strengthen my
hands* as *Itaque confirmaui ipse me*; 6:10 *who was shut up* as *quæ domus erat semota ab aliis*; 6:11 *who is there,
that, being as I am, would go into the temple to save his life?* as *non eum esse me, vt … in ædem euadendi caussa
intrarem*; 6:16 *they were much cast down in their own eyes* as *multum de arrogantia deposuerunt*. Every other clause
is present: 3:23–32 (each builder and stretch), 4:1–23 (the mockery, the prayer, the conspiracy, the watch, the
complaint of Judah, the enemies' plan, the families armed, the exhortation, the half working and half armed, the
trumpet, the night watch, the clothes), 5:1–19 (the outcry, the three complaints, the rebuke, the assembly, the
restitution, the oath, the shaking of the lap, the twelve years, the former governors, the table of 150), 6:1–17a (the
four invitations, the open letter, the answer, Shemaiah, the hired prophets, Noadiah, the wall finished, the nations'
fear, the letters). No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **4:2 at *Quid*** (numeral beside row 274, a line opening with a whole word): placed by the wide space and the
  sense; please look.
- **5:8 at *ergo***, **5:9 at *Nonne*** (numerals beside rows 392, 400): placed at the wide spaces, against the KJV's
  verse starts by a clause; noted for `versify`.
- **Row 328 *hostibns***, **row 379 speck after *nos***, **row 370 stroke over *inde***: above; please look.
- **Leaf 543 col. 0, ch. 5's 1–5**: numerals almost wholly in the gutter; placed by fragments, sequence and sense.
- Stops checked at 4–6×: 374 *comparemus.* (a worn full stop, the same shape as 377 *mutuam.* and 411 *dedistis.*),
  493 *ceretur.* (full stop), 487 *consultemus.*, 249 *turrim,* (comma), 420 *vacuus* (none), footnote e) *nomine,*.

## Summary

287 rows of the vote's range (237–523) read; 2 removed (456, 457); 6 added (footnotes d) and e), catchwords *Atque* and
*pluri-*, and the two lines of 6:16 the vote had pasted onto rows 470–471); 291 rows written (with the header, 292
lines); 222 rows changed from the vote. `\c 4` (270), `\c 5` (363) and `\c 6` (455) checked on the page and kept.
1738's chapters 3–6 follow the KJV's verse numbers (ch. 3 to 32, ch. 4 23, ch. 5 19, ch. 6 to 17 on these leaves).

---

# Reader 03: rows 524–780 (Nehemiah 6:17 *plurium Iudææ primatum* – 9:5 *celebrationem atque laudem extol-*), leaves 545–547

Every row was read on the whole page images (`1738-page-0545/0546/0547.jpg`), each column cut into eight bands at
1.4× with ffmpeg, and at 3–8× for doubtful letters, stops, marks and margin numerals; the gutter margins (545 col. 0,
547 col. 0) were cut separately with raised contrast for the numeral fragments. The reading sheets were not needed
beyond the row labels. 1750 (`sources/archive/1750/text.txt` lines 67795–68185) was used only as a check on wording
and on the numerals the gutter cut. The vote's leaf/column/line labels match the pages line for line, except where
the OCR lost lines (below); added lines are numbered from 900 as the brief asks.

## Leaves and what is on them

- **545** (p. 473, recto, running head *Cap. 6. 7. LIBER II.*, not in the vote): col. 0 rows 524–536 (6:17 *plurium
  Iudææ* – 6:19 *teras.*), rule, *CAPVT VII.* and its italic summary (*Muri hierosolymitani custodes. Reduces familiæ
  iudææ. Collata munera ad murum instaurandum.*; not in the vote, nothing removed), `\c 7` (row 537), rows 538–554
  (7:1 *EXstructis* – 7:5 *ego diuino impulsu prima-*), then **15 lines the OCR lost** (7:5 *tes et magistratus* – 7:7
  *Nahumo et Baana, hominum in-*), added as `+ 545 0 900`–`914`. Col. 1 rows 555–590 (7:7 *quam Israelitarum* – 7:34
  *Ab Elamo altero*), then **15 more lines lost** (7:34 *orti mille ducenti* – 7:44 *Cantores Asapho*), added as `+ 545
  1 900`–`914`. Foot: signature and catchword `+ 545 1 915 % Gg pro-` (an ink blot stands where the signature's
  numeral would be: *Gg* then a black blot; the numeral, 5 by sequence after 543's *Gg 4*, cannot be seen, so it is not
  written). This is why the leaf had only 67 voted rows: 30 text lines and the signature line were lost.
- **546** (p. 474, verso, *ESDRAE Cap. 7. 8.*): col. 0 rows 591–638 (7:44 *prognati centum* – 7:69 *cameli
  quadrin-*); footnotes f) and g) at the foot (under col. 0, g) running on under col. 1 and onto a second line), their
  calls both in col. 0 → added `+ 546 0 900`, `901`. Col. 1 rows 639–657 (7:69 *genti triginta* – 7:73 *suis in
  oppidis.*), rule, *CAPVT VIII.* and summary (*Esdras sacerdos ad populum. Vmbraculorum festum. Quotidiana legis
  recitatio.*; not in the vote), `\c 8` (row 658), rows 659–682 (8:1 *IAmque* – 8:4 *Melchia, Hasumo,*). Row 683
  (`Hasba-`, the vote's line 99) is the **catchword**, set right under the last line (548 is not yet; 547 opens
  *Hasbadana*): written `% Hasba-`. No signature (verso).
- **547** (p. 475, recto, *Cap. 8. 9. LIBER II.*): **row 684 (`LIBER IF.`) is the running head: removed.** Col. 0 rows
  685–734 (8:4 *Hasbadana* – 8:15 *Hierosolymis, edi-*); col. 1 rows 735–753 (8:15 *ceretur* – 8:18 *feriæ.*), rule
  (**row 754, `-~~t r - i ■ ^i—i`, the OCR's reading of the rule: removed**), *CAPVT IX.* and summary (*Ieiunia
  Israelitarum. Leuitarum laudationes de Ioua. Beneficia Dei, populi peccata.*; not in the vote), `\c 9` (row 755),
  rows 756–780 (9:1 *EIusdem* – 9:5/6 *laudem extol-*). Foot: under col. 1's last line, set right, **`latur.` is the
  catchword** (548 opens *latur. Solus tu Ioua*, seen on 548's top; the vote's row 781 there is reader 04's) → added
  `+ 547 1 901 % latur.`; footnote h) printed across the page foot (its call in col. 1) → added `+ 547 1 900`, before
  the catchword as in 2 Chronicles' `% d)` / `% derent,`. No signature seen.

**Chapter rows.** `\c 7` (537), `\c 8` (658) and `\c 9` (755) stand where the page's *CAPVT VII.*, *CAPVT VIII.* and
*CAPVT IX.* stand: kept. The vote put no summary lines into the text here (nothing to remove but 684 and 754).

## Verse numbers

Margins: 545 col. 0 on the left, **in the gutter** (8, 9 of ch. 6 clear; ch. 7's 1, 2, 3, 4 clear; **5 and 6 cut on the
left**: beside *ctis: ego diuino* only the right side of a 5 (its flag and tail, like a semicolon), beside *peri: qui
prouinciales* the right half of a 6, which looks like a 5 at first sight (the top curl and the right half of the bowl;
1750 has 6 there); 7 clear). 545 col. 1 on the right, clear (8–44). 546 col. 0 on the left, clear (45–69). 546 col. 1
on the right, clear (70–73; ch. 8's 1–4). 547 col. 0 on the left, **in the gutter**: 5–9 clear, then **10 shows only a
sliver (`)` beside *pulus, audito*), 12 a dot beside *die mærerent*, and 11, 13, 14, 15 are not visible**: placed by
the sense, the wide spaces and 1750, which numbers 10 beside *pulus audito*, 12 beside *die maererent*, 13 beside
*Altero die*, 14 beside *et inuentum*, 15 beside *manerent in vmbraculis, vtque*. 547 col. 1 on the right, clear (16–18;
ch. 9's 1–6). No numeral misprinted. 1738's chapters 6–9 here number as the KJV, except where noted. The vote's numbers
were off throughout (`#16 Erant enim`, `#17 atque`, `#3 Ab Ara`, `#22 Ab Elamo`, `#40 sacerdotio`, `#52` … in the list);
every `#N` placed again.

- **Ch. 6** (from 18): **18** *Erant enim* (526; after *ferebantur.* and a wide space), **19** *atque eius laudes* (532;
  after *set:* and a wide space).
- **Ch. 7**: **1** *EXstructis* (538), **2** *præcepi* (541; after *uitis:*), **3** *vt Hieroso-/lymorum* (544; after
  *religioso,* and a wide space; KJV 3 *And I said unto them, Let not the gates*), **4** *Quumque* (551, line start),
  **5** *ego diuino* (554; after *ctis:*), **6** *qui prouinciales* (+905; after *peri:*), **7** *qui quidem venerunt*
  (+910, line start). The list (col. 1 of 545, each numeral beside the line where the family begins, after a stop and
  a wide space): **8** *A Pharaso* (556, line start), **9** *A Sephatia* (557), **10** *Ab Ara* (558), **11** *A /
  Phahathmoabo* (559; the *A* at the line end), **12** *Ab Elamo* (562), **13** *A Zattu* (563), **14** *A Zachæo*
  (565, line start), **15** *A Bennoi* (566, line start), **16** *A Bebai* (567, line start), **17** *Ab Azgaddo* (568,
  line start), **18** *Ab Adonicamo* (569), **19** *A Beguai* (570), **20** *Ab / Adine* (571), **21** *Ab Atere* (573),
  **22** *Ab Hasumo* (574), **23** *A Besai* (575), **24** *Ab Haripho* (576), **25** *A Gabaone* (577), **26**
  *Bethlehemi-/tæ* (578), **27** *Anathotenses* (580), **28** *Bethazmauetani* (581), **29** *Cariathiari-/menses*
  (582), **30** *Ha-/ramani* (584), **31** *Machmantini* (586), **32** *Bethelenses* (587), **33** *Nebonis* (589, line
  start), **34** *Ab Elamo altero* (590), **35** *Ab Harimo* (+901), **36** *Ab Hierichone* (+902), **37** *A Lodha-/dide*
  (+903), **38** *A Senaa* (+905), **39** *Sacerdotes Iadaia* (+906), **40** *Ab Emmere* (+908), **41** *A Phashu-/re*
  (+909), **42** *Ab Harimo* (+911), **43** *Leuitæ* (+912), **44** *Cantores Asapho* (+914), **45** *Ianitores* (592,
  line start), **46** *Dedititii* (594; after *octo.*), **47** *Ceroso* (596): **the *47* stands beside *tho, Ceroso,
  Cia, Phadone,*, a line opening mid-word** (*Tabbao-/tho*); placed at *Ceroso* after *tho,* and a wide space (KJV 46
  ends *Tabbaoth*, 47 *Keros*). **48–56** each at its line's start (597–605: *Lebana*, *Hanane*, *Raaia*, *Gazamo*,
  *Besai*, *Bacbuco*, *Baslitho*, *Barçoso*, *Nasia*; the list is set one verse to a line here), **57** *tum prognati*
  (606, line start), **58** *Iaala* (607): the *58* beside *pheretho, Pharida, Iaala, Dar-*, a line opening mid-word
  (*So-/pheretho*); placed at *Iaala* after *Pharida,* and a wide space (KJV 57 *Sotai, Sophereth, Perida*, 58 *Jaala,
  Darkon*). **59** *Saphatia* (608): beside *cone, Giddele, Saphatia, Hatti-*, mid-word opening; at *Saphatia* after
  the wide space (KJV 59 *Shephatiah*). **60** *quorum* (610): beside *ne prognati, quorum dedititio-*, mid-word
  opening; at *quorum* after the wide space (KJV 60 *All the Nethinims …*). **61** *A Thelmela* (613), **62** *A Dalaia*
  (617), **63** *De sacerdo-/tibus* (619), **64** *Hi inquam* (624, line start), **65** *sacerdotio* (626, line start;
  the vote's `#40`), **66** *Totius omnino* (629), **67** *præter* (632, line start), **68** *equi* (636; the *68* beside
  *quinque: equi septingenti tri-*, after the colon and a wide space), **69** *cameli* (638; likewise after *quinque:*),
  **70** *Nonnulli* (641, indented), **71** *Tum quidam* (646), **72** *Reliqua plebs* (650), **73** *Consederunt*
  (654).
- **Ch. 8**: **1** *IAmque* (659), **2** *Tum Esdras* (666), **3** *eam-/que recitauit* (671; after *mensis,* and a wide
  space), **4** *idque e* (677; after *intentis,* and a wide space), **5** *Igitur Esdras* (686), **6** *Io-/uam Deum*
  (690): the *6* beside *riente adstabat totus populus) Io-*, a line opening mid-word; placed at *Io-* after the
  parenthesis and the wide space (KJV 6 *And Ezra blessed the LORD*). **7** *Iesua autem* (695), **8** *Igitur diuinæ*
  (701), **9** *Nehemias* (704, line start), **10** *ite* (711; numeral a sliver; after *sermone,)* and a wide space; KJV
  10 *Go your way*), **11** *Leuitæ quoque* (717; not visible; after *tudo.* and a wide space), **12** *Ita discessit*
  (720; a dot of the numeral), **13** *Altero die* (725, line start; not visible), **14** *et inuentum* (729, line start;
  not visible), **15** *vtque* (732; not visible; after *vmbraculis,* and a wide space; KJV 15 *And that they should
  publish*), **16** *Itaque vulgo* (739, indented), **17** *atque in iis* (743; after *Ephraimitarum:*), **18** *quum
  interea* (749; after *lætitia:*).
- **Ch. 9**: **1** *EIusdem* (756), **2** *israeliticam* (759; after *conspersi,* and a wide space), **3** *suoque loco*
  (763; after *sunt;*), **4** *Deinde conscenso* (768, line start), **5** *dixe-/runtque* (772; after *inuocauerunt:*),
  **6** *et tuum, o Ioua* (778, line start; the *6* level with this line).

**For `versify`**: (1) **1738's chapter 7 ends with KJV 7:73a** (*Consederunt … suis in oppidis.*); **its 8:1 *IAmque
propinquante mense septimo, quum Israelitæ degerent in suis oppidis* is KJV 7:73b** + 8:1. (2) **1738's 9:6 begins at
*et tuum, o Ioua, gloriosum nomen ita celebretur …*, which is KJV 9:5b** (*and blessed be thy glorious name, which is
exalted above all blessing and praise*); 548's first line (reader 04's) has a *7* beside *latur. Solus tu Ioua* (KJV
9:6 *Thou, even thou, art LORD alone*), so 1738's ch. 9 runs one ahead of the KJV from here, at least until reader 04
says otherwise.

## Letters lost in the gutter

None in the text: the gutters of 545 col. 0 and 547 col. 0 cut only the verse numerals (above).

## Misprints and odd forms kept as printed

- **Row 604 *Barçoso*** (7:55, KJV *Barkos*): the *c* has a clear cedilla-shaped tail (8×), the shape of a ç; written
  `Barçoso` as printed. 1750's OCR *Barcofo*. **Please look** (leaf 546 col. 0, the line beside *55*).
- **Row 571 *duo millia sexcenti septem*** (7:19, Bigvai): 2,607 as printed (KJV 2,067; Ezra 2:14 2,056); 1750 the
  same (*fexcenti feptem*). Kept; not a reading problem, noted for the notes pass.
- Names as printed (letter by letter): 6:18 *Secheniæ Aræ*, *Mosollami Barachiæ*; 7:2 *Hanani*, *Ananiæ*; 7:6 *Nabuchodonosor*; 7:7 *Zorobabele, Iesua, Nehemia, Azaria, Raamia, Nahamani,
  Mardochæo, Belsane, Misperetho, Beguai, Nahumo et Baana*; 7:8–44 *Pharaso, Sephatia, Ara, Phahathmoabo, Iesua,
  Ioabo, Elamo, Zattu, Zachæo, Bennoi, Bebai, Azgaddo, Adonicamo, Beguai, Adine, Atere, Ezechia, Hasumo, Besai,
  Haripho, Gabaone, Bethlehemitæ, Netophaenses, Anathotenses, Bethazmauetani, Cariathiarimenses, Cephirani,
  Berothenses, Haramani, Gabaenses, Machmantini, Bethelenses, Haienses, Nebonis, Elamo, Harimo, Hierichone, Lodhadide,
  Onone, Senaa, Iadaia, Iesuæ, Emmere, Phashure, Harimo, Iesua, Cadmiele, Odauiæ, Asapho*; 7:45–60 *Sellumo, Atere,
  Talmone, Accubo, Hattita, Sobai; Siha, Hasupha, Tabbaotho, Ceroso, Cia, Phadone, Lebana, Negaba, Salmai, Hanane,
  Giddele, Gahare, Raaia, Rasine, Necoda, Gazamo, Vza, Phasea, Besai, Munimo, Nephussimo, Bacbuco, Hacupha, Harehure,
  Baslitho, Mahida, Harsa, Barçoso, Sisara, Thama, Nasia, Hatipha; Solomoniis, Sotai, Sopheretho, Pharida, Iaala,
  Darcone, Giddele, Saphatia, Hattile, Pocheretho, Sebaimenses, Amone*; 7:61–65 *Thelmela, Thelharsa, Cherubus, Addon,
  Emmer, Dalaia, Tobia, Necoda, Habaia, Haccoso, Berzelai, Berzelais Galaaditæ, Atersatha*; 7:70 *Atersatha*; 8:4
  *Mathathia, Sema, Ania, Vria, Helcia, Maaseia; Phadaia, Misaele, Melchia, Hasumo, Hasbadana, Zacharia, Mosollamo*;
  8:7 *Iesua, Banis, Serebias, Iamin, Accubus, Sabethais, Hodias, Maaseias, Celita, Azarias, Iozabadus, Hanan,
  Phalaias*; 8:9 *Athersatha* (with *h*; 7:65, 7:70 *Atersatha* without); 8:17 *Iosuæ Nunis*; 9:4 *Iesua, Banis,
  Cadmiel, Sebanias, Bonnis, Serebias, Banis, Benanis*; 9:5 *Iesua, Cadmiel, Banis, Hasabnias, Serebias, Hodias,
  Sebanias, Phathahias*.
- Letter checks: 593 *Sobai* (vote *Sobal*), 573 *Atere* (vote *Arere*), 613 *Thelmela* (vote *Thdmela*), 698
  *Celita* (vote *Ceiita*; at 8× an *l* with its stem broken near the top), 770 *Bonnis* (vote *Bennis*; 1750 *Bonnis*),
  604 *Thama* (the *m*'s first stroke blotted), 580 *Anathotenses* (the *n* and *ſ* broken, letters clear in outline),
  682 *Misaele* (no diaeresis; 1750 *Misaële*), 627 *vetiti* (vote *veriti*), 696 *Iamin* (vote *iamin*), 632 *præter*
  lower case (vote *Praeter*), 759 *israeliticam* lower case, 542 *hierosolymitanæ* lower case, 716 *iouana* lower case.
- Numerals (all in words, each read on the page): 7:8 *duo millia centum septuaginta duo* … 7:66 *quadraginta duo
  millia trecenti sexaginta*, 7:67 *septem millia trecentos triginta septem*, *ducenti quadraginta quinque*, 7:68
  *septingenti triginta sex*, *ducenti quadraginta quinque*, 7:69 *quadringenti triginta quinque*, *sex millia
  septingenti viginti*, 7:70 *drachmas mille, phialas quinquaginta, tunicas … quingentas triginta*, 7:71 *viginti
  millia*, *duo millia ducentas*, 7:72 *viginti millia*, *duo millia*, *sexaginta septem*; all agree with the KJV but
  7:19 (above).
- Comma without a following space, kept: 602 *Hacupha,Harehure*, 746 *rant,mansit*.
- Tight settings given their space: 566 *A Bennoi* (*ABennoi*), 574 *ginta octo* and *Ab Hasumo*, 552 *que foret* and
  *in ea*, 627 *vesci sacrosanctis*, 631 *ginta duo millia trecenti*, 645 *sacerdotales quingen-*, 549 *mitanorum
  custodibus*, 690 *riente adstabat*, +905 *A Senaa tria*, +906 *ex stirpe*, 729 *quam Ioua*.
- Spaces before stops dropped (e.g. 529 *esset ,*, 542 *meo ,*, 548 *obserarentur ,*, 693 *amen ,*, 711 *sermone, )*,
  728 *conueniunt ;*, 763 *sunt ;*). Opening parenthesis written close: 688 *(nam*, 710 *(plorabat* (printed *( nam*).
- **Stray marks, not written**: 524 a grey raised space-like mark between *Iudææ* and *primatum* (4×; a spacing sort
  that took ink, no letter shape); +911 a faint dot over the *z* of *Azaria*; +914 a dot at mid-height before *Nahumo*;
  +906 a speck before *Sacerdotes*; 580 a speck over the *u* of *centum* (row 579); 639 the *i* of *quinque* has its dot
  run into a hairline toward the *n* (8×; not an accent); 691 a slanting tick above the *d* of *collaudauit* (no
  accent sits on a *d*; a stray).

## Paragraph indents and drop capitals

Indented lines: rows **641** (*Nonnulli de familiarum prima-*, 7:70) and **739** (*Itaque vulgo petiuerunt*, 8:16).
No others (all six columns checked at the left edge; 546 col. 0's edge drifts with the page's curve, and its list lines
*ne, Accubo* and *prognati Siha* sit a hair right of their neighbours without being indented; 556 *A Pharaso*, 551
*Quumque*, 725 *Altero die* are flush). Drop capitals: row 538 *EXstructis* (E over three lines, *Xstructis* in
capital X), 659 *IAmque* (I over three lines), 756 *EIusdem* (E over three lines).

## Footnotes

- `+ 546 0 900 % f) Galaadita factus fuerat.`: its letter (italic *f*) stands at the start of **row 623**, before *in
  illorum nomen concesserat* (7:63, Barzillai's son-in-law *was called after their name*); taken out of the text row.
- `+ 546 0 901 % g) Is erat Nehemias, vt sequenti capite declaratur.`: printed under the page across both columns, on
  two lines (*decla-/ratur.*), joined in one row; its letter (italic *g*) stands at the start of **row 627**, before
  *Atersatha* (7:65, the Tirshatha); taken out.
- `+ 547 1 900 % h) hæc extra vrbem fieri iusserat Deus, Sed hic metuebantur hostes.`: across the foot of 547; its
  letter (italic *h*) stands in **col. 1, row 740**, between *vmbracula* and *apud* (8:16 *fecerunt vmbracula h apud
  sua tecta*); taken out. **Kept as printed: *Deus,*** with a comma (8×) before the capital *Sed*. ***metuebantur***:
  the final *r* broken (looks like *ı*); ***hostes***: the *ſt* is printed so faint it looks like *ſi* (*hoſies*), read
  as the ligature; **please look** (leaf 547, the foot, right half).

## G./L./H. marks and asterisks

None on these leaves.

## Rows lost, added, removed

- Removed (2): **684** (`LIBER IF.`, 547's running head) and **754** (the rule under 8:18).
- Added (35): **30 text lines lost by the OCR on leaf 545**: col. 0 lines `+ 545 0 900`–`914` (7:5 *tes et magistratus*
  – 7:7 *Nahumo et Baana, hominum in-*, between rows 554 and 555), col. 1 lines `+ 545 1 900`–`914` (7:34 *orti mille
  ducenti* – 7:44 *Cantores Asapho*, between rows 590 and 591); signature/catchword `+ 545 1 915 % Gg pro-`; footnotes
  `+ 546 0 900` f), `+ 546 0 901` g), `+ 547 1 900` h); catchword `+ 547 1 901 % latur.`.
- Row 683 (`Hasba-`) kept as the catchword `% Hasba-`.
- Words the vote garbled and the page has: 525 *vicissim* (*vicisfira*), 530 *lius* (*lms*), 538 *EXstructis*
  (*X^Xftruclis*), 539 *res collocaui;* (*ri res collocauii*), 540 *ianitoribus* (*•*~^*), 557 *tre-* (*tre-9*), 561
  *octingenti octode-* (*o&ingenti o&ode-*), 567 *octo* (*0S0*), 579–580 *octo-/ginta octo* (*0&0-/gluta oclo*), 596
  *Ceroso* (*Ceroso, Cia,* with *#25*), 609 *le, Pocheretho* (*Je, Pochcretho*), 611 *rum et* (*rmn er*), 620 *tibus
  autem* (*ibusaui.em*), 633 *septem* (*eptem*), 645 *ginta … quingen-* (*gluta … *, *quingen-* lost), 646 *tas
  triginta* (*res triginta*), 649 *argenti … duo* (*argtnti … dn*), 677 *intentis* (*intends*), 680 *Sema, Ania*
  (*Seme, Auia*), 682 *Misaele* (*Miiacle*), 708 *hic* (*bic*), 718 *compescuere* (*compefcueie*), 756 *mensis*
  (*mends*).

## Wording doubts (1738 against 1750)

- 7:43 *Leuitæ Iesua ex Cadmiele* (1738, clear at 3×) – *Iefua et Cadmie-/le* (1750's OCR; *ex*/*et* may be the OCR's).
- 7:58 *Iaala* (1738) – *Taala* (1750's OCR, probably the OCR's *I*/*T*); 7:59 *Saphatia*, *Sebaimenses* – *Saphathia*,
  *Sabaimenses*; 7:57–58 *Sopheretho* – *Sophereto*; 9:4 *Benanis* – *Bananis*; 9:5 *Sebanias* – *Sabanias*; 8:4
  *Misaele* – *Misaële*.
- 6:19 *ferebant, quæ erant hæc: Tobiam* (1738) – *ferebant: quae erant haec, Tobian* (1750).
- 7:3 *et, ipsis adhuc præsentibus, clauderentur* – *et ipsis adhuc pracfentibus clauderentur*; 7:6 *rint, et* – *rint;
  et*; 9:1 *die vicesimo quarto congregati* – *quarto, congregati*.
- 8:16 note h) and its call *vmbracula h apud* (1738) – no note letter in 1750's OCR; 1750 runs 8:16 on (*fierent
  vmbracula. Itaque vulgo*) where 1738 indents it.
- 7:19 *sexcenti* (both; above). Otherwise spelling (1750 *ae*, *v* at some line starts) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 6:17b–9:5 read against the KJV. Castellio's renderings, not losses: 7:2 *the ruler of the palace* as *arcis
hierosolymitanæ præfecto*; 7:3 *Let not the gates … be opened until the sun be hot; and while they stand by, let them
shut the doors, and bar them* as *neque ante solis æstum patefierent: et, ipsis adhuc præsentibus, clauderentur atque
obserarentur*, *every one in his watch, and every one to be over against his house* as *qui contra suam quisque domum
excubarent*; 7:5 *my God put into mine heart* as *ego diuino impulsu*; 7:65 *Urim and Thummim* as *claritatis et
integritatis* (note g) on *Atersatha*); 8:10 *eat the fat, and drink the sweet* as *epulamini laute*; 8:15 *olive …
pine … myrtle … palm … thick trees* as *oliuæ, cupressi, citri, palmarum et myrti*; 9:3 *one fourth part of the day*
as *quater in die … quater*. Every clause and name is present: 6:17–19 (the letters, the oath, Shechaniah, Johanan,
Meshullam, the reports, Tobiah's letters); 7:1–7 (the doors, porters, singers, Levites, Hanani and Hananiah, the
order for the gates, the watches, the city large, the register, the twelve leaders); 7:8–73 (every family and number,
the Nethinim's 32 names, Solomon's servants' 10, the 392, Telmelah's five, the 642, the priests' three, the 42,360, the
7,337 and 245, the beasts, the gifts of the Tirshatha, the fathers and the people, the settling); 8:1–18 (the
assembly, the reading from morning to midday, the pulpit and its 13 names, the opening, the blessing, the 13 Levites,
the reading distinctly, the day holy, the feast, the second day, the booths, the eight days); 9:1–5 (the fast, the
separation, the confession, the stairs and their 8 names, the 8 Levites' call to bless). No clause the page has is
missing from my reading; nothing the Hebrew has is missing from the page beyond the renderings above.

## Uncertain readings and how settled

- **545 col. 0, 7:5 and 7:6 numerals** in the gutter: the fragment beside *ctis* read as a cut 5, the figure beside
  *peri* as a cut 6 (not a misprinted 5), by shape (8×), sequence and 1750.
- **547 col. 0, 8:10–15**: numerals mostly invisible; placed by sense, wide spaces and 1750.
- **8:6 at *Io-***, **7:47 at *Ceroso***, **7:58 at *Iaala***, **7:59 at *Saphatia***, **7:60 at *quorum***: numerals
  beside lines opening mid-word, placed at the wide space and the sense.
- **Row 604 *Barçoso*** (cedilla), **footnote h) *hostes***, **the signature numeral under the blot on 545**: please
  look.
- Stops checked at 3–8×: 528 *sociati;* (semicolon; vote full stop), 691 *collaudauit:* (colon), 763 *sunt;*
  (semicolon), 562 *cim.*, 575 *octo.*, 578 *quinque.*, 711 *sermone,)*, footnote h) *Deus,*.

## Summary

255 rows of the vote's range (524–780) read; 2 removed (684, 754); 35 added (30 lost text lines of leaf 545, its
signature/catchword, footnotes f), g), h), catchword *latur.*); 290 rows written (with the header, 291 lines); 214
rows changed from the vote. `\c 7` (537), `\c 8` (658) and `\c 9` (755) checked on the page and kept. 1738's ch. 7 ends
at KJV 7:73a (8:1 takes 7:73b); its 9:6 begins at KJV 9:5b (548's *7* at *Solus tu Ioua*).

---

# Reader 04: rows 781–1075 (Nehemiah 9:6/7 *latur. Solus tu Ioua* – 11:7 *Ioedi filii, Pha-*), leaves 548–550

Every row was read on the whole page images (`1738-page-0548/0549/0550.jpg`), each column cut into eight bands at
1.4× with ffmpeg, the signers' list (549 col. 1) again in five-line strips at 1.9×, and doubtful letters, stops, marks
and margin numerals at 4–10×; each column's left edge was cut into strips for the indents, and the page feet
separately for catchwords, signatures and footnotes. The reading sheets were not needed beyond the row labels. 1750
(`sources/archive/1750/text.txt` lines 68185–68600) was used only as a check on wording. No lines were lost by the OCR
on these leaves (every column's foot checked against the page); the vote's leaf/column labels match the pages.
**Line labels**: the vote's line numbers on 549 col. 1 jump from 87 (row 963 *moabus, Elamus*) to 100 (row 964 *Bunis,
Azgadus*): nothing stands between them on the page (*moabus …* is followed directly by *Bunis …*), so the labels are
kept as the vote gave them; likewise 550 col. 1 skips line 102, which is the catchword *daiæ* (added, below).

## Leaves and what is on them

- **548** (p. 476, verso, running head *ESDRAE Cap. 9.*, not in the vote): col. 0 rows 781–831 (9:6 *latur.* / 1738
  9:7 *Solus tu Ioua* – 1738 9:17 *ducem sibi ad suum repetendum*); col. 1 rows 832–882 (*cultum contumaciter
  creauerint:* – 9:27 *dedidisti: a quibus infestati, quum*). Foot: catchword *te* set right under col. 1 → added
  `+ 548 1 900 % te`. No signature (verso), no footnote.
- **549** (p. 477, recto, *Cap. 9. 10. LIBER II.*): col. 0 rows 883–933 (9:27 *te implorassent* – 9:36 *ecce nos in
  ea*); col. 1 rows 934–943 (*seruos, quæ tantos* – 9:38 *obsignetur.*), rule, *CAPVT X.* and its italic summary (*Fœdus
  nouum cum Ioua. Signatores. Populi iusiurandum. Annua munera pro templo. Ministri varii in fano.*; not in the vote,
  nothing removed), `\c 10` (row 944), rows 945–979 (10:1 *ERant autem signatores* – 10:28 *et quicumque a ceterarum
  regio-*). Foot: catchword *num* set right under col. 1 → added `+ 549 1 900 % num`. **No signature** seen at the foot
  (checked across the whole foot).
- **550** (p. 478, verso, *ESDRAE Cap. 10. 11.*): col. 0 rows 980–1029 (10:28 *num populis* – 10:37 *cellas
  adferremus: terræque nostræ*); col. 1 rows 1031–1043 (*decumas Leuitis* – 10:39 *deseramus.*), rule, *CAPVT XI.* and
  summary (*Hierosolyma sacra vrbs. Incolæ vrbis a captiuitate. Classium societas Iudæi, et Beniamitæ.*; not in the
  vote), `\c 11` (row 1044), rows 1045–1074 (11:1 *HAbitauerunt* – 11:7 *Mosollami filius, Ioedi filii, Pha-*). Foot:
  one line of two footnotes across the page, i) and k) (below); catchword *daiæ* set right under col. 1 → added `+ 550
  1 900 % daiæ`. No signature (verso).

**Chapter rows.** `\c 10` (944) and `\c 11` (1044) stand where the page's *CAPVT X.* (549 col. 1) and *CAPVT XI.* (550
col. 1) stand: kept as the vote gave them.

## Verse numbers

Margins: 548 col. 0 on the left, at the page's outer edge, where the crop cuts the first figure of the two-figure
numerals (7, 8, 9 clear; **10 shows only its 0**, **11 only its second 1**, **12 the foot of its 2**, 13–16 the right
halves, **17 only the 7**; all placed by the fragment, the sequence and the sense; where 1750's OCR shows the numerals, 12–16, they stand beside the same lines);
548 col. 1 on the right, clear (18–27). 549 col. 0 on the left, in the gutter but clear (28–36); 549 col. 1 on the
right, clear (37, 38; ch. 10's 1–28, one numeral to each list line from 14 on). 550 col. 0 on the left, outer edge,
29–33 a little cut but legible, **34, 35 and 36 set between two lines** (34 between *opus templi* and *super lignorum*,
35 between *legis comburenda* and *terræ nostræ*, 36 between *rendis* and *que nostrorum*), 37 clear; 550 col. 1 on
the right, clear (38, 39; ch. 11's 1–7). No numeral misprinted. The vote's numbers were wrong almost throughout (`#4
Etenim`, `#5 sed tuum`, `#9 et tua lege`, `#16 et in`, `#14 sicut`, `#15 et omnium`, no `#` at all for 10:4–8 except
wrongly at *Mai-/luchus*, *Baru-/chus* …); every `#N` placed again.

- **Ch. 9** (1738's numbering, from 7): **7** *Solus tu Ioua* (781; after *latur.* and a wide space), **8** *Tu Ioua
  Deus es* (787): the *8* beside *rat exercitus. Tu Ioua Deus es,*, a line opening mid-word; placed at *Tu* after the
  stop and the wide space. **9** *Etenim* (797; beside *iustus es, præstitisti. Etenim*, a mid-word line; after the stop
  and the wide space), **10** *et, editis* (801; beside *brum exaudiuisti: et,*; after the colon and the wide space),
  **11** *ac fisso* (807; after *parasti:*), **12** *Tum illos* (812, line start), **13** *Deinde* (815, line start),
  **14** *sacrum tuum sabbatum* (819, line start), **15** *panem fa-* (821; beside *sem tuum præcepisti, panem fa-*, after
  the wide space), **16** *Quumque et illi* (826, line start), **17** *ducem sibi* (831, line start; the *7* level with
  this line), **18** *Quin etiam* (836), **19** *tu tamen pro tua* (841, line start), **20** *sed tuum* (847), **21**
  *eos-/que annis* (851), **22** *Tum eis regna* (855), **23** *Dein-/de eorum natos* (859), **24** *Ita terram* (864),
  **25** *cepere munitas* (870, line start), **26** *et tua lege* (877; after *runt,* and a wide space), **27** *Itaque*
  (881, line start), **28** *At illi otium* (886), **29** *At illi, vt erant* (894), **30** *ac ne te quidem* (900),
  **31** *sic tamen* (905; after *dedidisti,* and a wide space), **32** *Quamobrem* (909), **33** *Et tu quidem* (917),
  **34** *nostri-/que reges* (920; beside *sti: et nos impie egimus, nostri-*; after *egimus,* and the wide space, since
  *et nos impie egimus* is KJV 9:33's *but we have done wickedly*), **35** *inque suo regno* (925; after *operam,* and a
  wide space), **36** *Ecce nos hodie* (930), **37** *quibus in nostra* (937, line start), **38** *Et ta-/men firmum*
  (939).
- **Ch. 10**: **1** *ERant* (945), **2** *Saraias* (947; the *2* beside *lius, Sedecias, Saraias, Azar-*; at *Saraias*
  after the wide space), **3** *Phashur* (948; beside *ias, Ieremias, Phashur,*), **4** *Hattus* (949; beside
  *Melchias, Hattus, …*), **5** *Harimus* (950; beside *luchus, Harimus*), **6** *Daniel* (951; beside *Abdias, Daniel*),
  **7** *Mosollamus* (952; beside *chus, Mosollamus*), **8** *Maazias* (953; beside *min, Maazias*): in 10:2–8 each
  numeral stands beside a line that opens with the last name of the verse before, and each is placed after that name
  and the wide space that follows it, as the KJV divides (2 Seraiah, 3 Pashur, 4 Hattush, 5 Harim, 6 Daniel, 7
  Meshullam, 8 Maaziah). **9** *Leuitæ autem* (955, line start), **10** *et eorum fratres* (957; after *miel:* and a wide
  space), **11** *Micha* (959; beside *nan, Micha*), **12**–**27** each at its line's start (960–976: *Zaccur*,
  *Hodias*, *Populi primarii*, *Bunis*, *Adonias*, *Ater*, *Hodias*, *Hariphus*, *Magpias*, *Mesezabeel*, *Phalatias*,
  *Osea*, *Hallohes*, *Rehumus*, *Achias*, *Harimus*; the list set one verse to a line, only 14 running onto a second
  line), **28** *Reliquus populus* (977), **29** *hi consanguineis* (983; after *capaces,* and a wide space), **30**
  *neque nos filias* (990, line start), **31** *neque ab* (992; after *adscituros,* and a wide space), **32** *His
  quoque* (998; after *suros.*), **33** *ad panem* (1002, line start), **34** *Præterea* (1008; numeral between this
  line and the next; after *nostri.* and the wide space), **35** *itemque de* (1015; numeral between the lines; after
  *comburenda:* and the wide space), **36** *et de filiorum* (1019; numeral between the lines; after *rendis,* and the
  wide space), **37** *Item vt frugum* (1025): **the *37* stands beside *tias, et exceptitia*, a line opening mid-word**;
  placed on the line above at *Item*, a line start after *sistendis.* (KJV 37 *And that we should bring the firstfruits
  of our dough*). **38** *Pontifex* (1033; after *rent:* and the footnote call), **39** *De-/bent enim* (1037).
- **Ch. 11**: **1** *HAbitauerunt* (1045), **2** *Collaudauitque* (1051), **3** *Atque hi* (1053), **4** *Hierosolymis
  inquam* (1060): the *4* stands beside *orti,) Hierosolymis inquam, qui*; placed at *Hierosolymis* after the closing
  parenthesis and the wide space (KJV 4 *And at Jerusalem dwelt …*; the vote had `#2` at *qui*). **5** *et Maa-/seias*
  (1065; after *referens:* and a wide space), **6** *Omnium* (1069), **7** *Beniamitæ vero* (1073).

**For `versify`**: (1) **1738's ch. 9 runs one ahead of the KJV from its 7 (*Solus tu Ioua* = KJV 9:6) to its 8 (*Tu
Ioua Deus es … qui Abramum elegisti … pepigisti … præstitisti*), which is KJV 9:7 + 9:8**; from its 9 (*Etenim maiorum
nostrorum in Aegypto* = KJV 9:9) 1738 numbers as the KJV again, to 9:38. (2) Within that, a few verse starts sit a
clause off the KJV's: **1738 9:17 begins at *ducem sibi*** (KJV 17 begins *And refused to obey* = *sed parere
recusantes*, row 828); **9:26 at *et tua lege*** (KJV 26 begins *Nevertheless they were disobedient, and rebelled* =
*contumaces in te rebellarunt*, row 876); **9:37 at *quibus in nostra et corpora*** (KJV 37 begins *And it yieldeth
much increase* = *quæ tantos regibus edit prouentus*, row 934); 10:2–8 and 11:4 as the KJV. (3) **Ch. 10 has 39 verses,
as the KJV**; its 10:1 = KJV 10:1 (*Now those that sealed were*; KJV 9:38 is 1738's 9:38).

## Letters lost in the gutter

None in the text. The outer margin of 548 col. 0 cuts the first figures of 10–17 (above); nothing of the text.

## Misprints and odd forms kept as printed

- **Row 975, 10:26 *Achias, Anan, Malluchus*: 1738 has no *Hanan* here** (KJV *Ahijah, Hanan, Anan*; Vulgate *Echaia,
  Hanan, Anan*; BSB the same). 1750 the same (*Achias, Anan, Malluchus*). The *Hanan* of 10:22 (*Phalatias, Hanan,
  Anaias*) is there. A name lacking in the printed list (Castellio's or his printer's); kept, for the notes pass.
- **Row 971, 10:22 *Anaias*** (clear at 1.9× and 4×; KJV *Anaiah*): 1750's OCR *Ananias*. Kept.
- **Row 1073, 11:7 *Sàllus*** with a grave accent on the *a* (8×: a clear dark stroke, falling left to right, the
  size of the accents in the text); written `Sàllus`. 1750's OCR has no accent shown. **Please look** (leaf 550 col. 1,
  the line beside *7*).
- **Row 946, 10:1 *Atersatha*** (no *h*, as 7:65, 7:70; 8:9 has *Athersatha*); 1750 *Atherfatha*. Kept.
- **Row 953, 10:8 *Sema-/ias*** (1750 *Seme-/ias*). **Row 957, 10:10 *Sechenias*** (KJV *Shebaniah*). Kept.
- **Row 807, 9:11 *ac fisso*** (from *findo*; 1750 *ac sciffo*, i.e. *scisso*). Clear at 1.4×: *fiſso*. Kept.
- **Row 1010, 10:34 *ecqui*** (as printed; 1750 the same). Row 1004 *uiluniorum* (u, not v, at the line start).
- Names as printed, letter by letter: 9:8 *Abramum, Vre Chaldæorum, Abrahamum, Chananæam, Hettæam, Amorræam,
  Pherezæam, Iebusæam, Gergesæam*; 9:13 *Sinam*; 9:22 *Sehonis hesebonii* (lower-case *h*), *Ogique Basanæ*; 9:24
  *Chananæos*; 10:1–8 *Nehemias Atersatha Hachaliæ filius, Sedecias, Saraias, Azarias, Ieremias, Phashur, Amarias,
  Melchias, Hattus, Sabanias, Malluchus, Harimus, Meremothus, Abdias, Daniel, Genthon, Baruchus, Mosollamus, Abias,
  Miiamin, Maazias, Belgais et Semaias*; 10:9–13 *Iesua Azaniæ filius, Bennuis ex Henadadi natis* (no accent on
  *Henadadi* here, 4×), *Cadmiel; Sechenias, Hodias, Celita, Phalaias, Hanan, Micha, Rohobus, Hasabias, Zaccur,
  Serebias, Sabanias, Hodias, Banis, Beninus*; 10:14–27 *Pharosus, Phahathmoabus, Elamus, Zattus, Banis, Bunis,
  Azgadus, Bebais, Adonias, Begoais, Adin, Ater, Ezechias, Azur, Hodias, Hasumus, Besais, Hariphus, Anathotus, Nebais,
  Magpias, Mosollamus, Hezir, Mesezabeel, Sadocus, Iadua, Phalatias, Hanan, Anaias, Osea, Ananias, Hassubus,
  Hallohes, Phileha, Sobecus, Rehumus, Hasabna, Maaseias, Achias, Anan, Malluchus, Harimus et Baana*; 10:38 *Aharone*;
  11:4–7 *Athaias, Pharem, Vziam, Zachariam, Amariam, Saphatiam, Mahalaleelem; Maaseias Baruchi filius, Chalhozis
  nepos, Hazaiæ pronepos, Adaiæ abnepos, Ioiaribi atnepos, Zachariæ Silonis filii trinepos; Phare; Sàllus Mosollami
  filius, Ioedi filii, Pha-/daiæ*.
- Letter checks against the vote: 791 *eum* (vote *cum*; 5×: an *e*), 838 *a quo essent ex* (vote lost *essent*), 892
  *clementia, tuebare diu* (vote *dementia, diu*), 941 *que scribimus* (vote *tque*), 946 *mias* (vote *V mias*), 950
  *Harimus* (the *m* broken, reads *Harinıus* at a glance), 953 *Maazias* (the *aa* small and close), 964 *Bunis* (vote
  *Bums*), 970 *Iadua* (vote *ladua*), 971 *Anaias* (vote *Anales*), 1026 *omnium* (vote *omhium*; a tick over the *n*,
  a stray), 1038 *Israelitæ* (vote *Israelite*), 1062 *Athaias*, 1068 *Ioiaribi* (vote *loiaribi*).
- Numerals in words: 9:21 *annis quadraginta*; 10:32 *sicli quadrantes*; 11:6 *quadringenti sexaginta octo* (KJV 468).
- Commas without a following space, kept: 805 *enim,illos*, 855 *rint,aut*, 871 *pinguem,et*, 879
  *redirent,admonebantur*, 962 *Pharosus,Phahath-*, 988 *præcepta,iura*, 1052 *omnes,qui*.
- Tight settings given their space: 805 *premi,)fa-* → `premi,) fa-`, 833 *tu tamen*, 834 *iram tarde*, 838 *essent
  ex*, 939 *in magna*, 957 *et eorum*, 981 *vna cum*.
- Spaces before stops dropped throughout (e.g. 783 *condidisti :*, 784 *ea ,*, 792 *præditum ,*, 835 *Deus ,*, 1033
  *rent :*); opening parentheses written close: 804 *(sciebas*, 878 *(a quibus*, 1055 *(nam* (printed *( …*); 1060
  *orti, )* → `orti,)`.
- **Stray marks, not written**: 931 a small light comma-shaped mark after the comma of *terramque,* (`terramque,,quam`
  in the vote; 4×: smaller and fainter than the comma, below it, with a speck beside it; read as a stray, not a second
  comma; 1750 one comma) (**please look**, leaf 549 col. 0, third line from the foot); 1022 a faint
  short stroke over the second *a* of *balantum* (8×; pale, not the weight of a printed accent); 1065 a faint point
  over the first *a* of *laleelem* (8×; a speck, not an accent); 1074 specks under *Ioedi* and *filii*; 879 a pen tick
  after *interfece-* (ink, in the margin); 950 a mark over the *o* of *Meremothus* (the descender of the comma of the
  line above); 972 a speck under the *s* of *Has-*.

## Paragraph indents and drop capitals

No indented line on leaves 548–550 (all six columns checked at the left edge in strips; 548 col. 0 and 550 col. 0
drift with the page's curve, but no line stands out from its neighbours; *Quumque tu subactos* 866, *Itaque tu* 881,
*Ergo tu eos* 904, *Leuitæ autem* 955, *Populi primarii* 962, *Reliquus populus* 977, *Item vt frugum* 1025 and *Phare
prognatorum* are flush). Drop capitals: row **945 *ERant*** (E over three lines) and row **1045 *HAbitauerunt*** (H over
three lines).

## Footnotes

- `1030 % i) vide Deuteron, 15, 1.`: printed on one line with k) at the foot of 550, under col. 0; the vote's row 1030
  held i) and the start of k) (`») vi<JcDcutet*n,lJ,i, A) vide N`), split: i) kept in row 1030 (after col. 0's last
  line), k) moved to row 1075. Its letter (italic *i*) stands in **row 997, between *omne* and *debitum*** (10:31 *the
  exaction of every debt*); taken out of the text row. **Kept as printed: *Deuteron,*** with a comma (4×, a comma's
  tail, not a stop). Faint marks over the second *e* and the *o* of *Deuteron* (8×) taken as specks. *15, 1.* and *18,
  8.*: a thin space after each comma (measured against the space after *Numer.*); written with the space.
- `1075 % k) vide Numer. 18, 8. et infra.`: the rest of the footnote line (the vote's row 1075 had `u«i«r. i8»8.
  etintr».`, the OCR's reading of *Numer. 18, 8. et infra.*, as col. 1's line 103); its letter (italic *k*, printed *k )*
  with a space) stands in **col. 1, row 1033, before *Pontifex*** (10:38 *And the priest the son of Aaron*); taken out.
  Placed after col. 1's last text row (its call is in col. 1) and before the catchword, as reader 03 did.

## G./L./H. marks and asterisks

- **Row 788, 9:7/8: *L. inquit Esdras, H.*** (italic capitals *L.* and *H.*, as printed): Castellio's mark for his own
  words (*inquit Esdras*) within the prayer. Kept in the text row.
- No asterisks.

## Rows lost, added, removed

- Removed: none (the vote had no running head, rule or summary row in this range).
- Added (3): catchwords `+ 548 1 900 % te`, `+ 549 1 900 % num`, `+ 550 1 900 % daiæ`.
- Split: the footnote line (row 1030 i), row 1075 k), above).
- No text line lost: the foot of each of the six columns checked against the page (548 col. 0 ends *ducem sibi ad suum
  repetendum*, col. 1 *dedidisti: a quibus infestati, quum*; 549 col. 0 *nisque vescerentur; ecce nos in ea*, col. 1 *et
  quicumque a ceterarum regio-*; 550 col. 0 *cellas adferremus: terræque nostræ*, col. 1 *Mosollami filius, Ioedi
  filii, Pha-*), each running on to the next column's or leaf's first line.
- Words the vote garbled and the page has: 786 *teque cælestis*, 796 *quod quidem tuum promissum*, 801 *exaudiuisti:
  et, editis* (*cwiuditiifti : et, cdifi-in*), 802 *Pharaonem omnesque* (*Pharaonau cmnesque*), 805 *enim,illos ab eis
  superbe premi,) fa-* (*enim.illosabcis superbe prcmijfa-*), 808 *in arido* (*in .inde*), 809 *transgressis*
  (*transgiofis*), 811 *saxa* (*sava*), 812 *Tum* (*Tun*), 816 *eosque de cælo adlocutus*, 837 *vitulum fusilem*, 849
  *dorum* (*ilonim*), 850 *eorum* (*corum*), 853 *sic … neque* (*sie … ncquc*), 855 *rint,aut* (*rinr,aut*), 861 *rum
  multitudinem*, 870 *cepere*, 871 *pinguem* (*pinguera*), 889 *stium potestatem*, 896 *exsequendis homini posita vita*,
  899 *obfirmatis ceruicibus*, 905 *sic* (*sie*), 931 *terramque, quam*, 932 *fructibus bo-*, 945 *ERant autem
  signatores*, 983 *lectus capaces* (*lefhis capacts*), 987 *victuros* (*vi6iuros*), 988 *Iouæ … præcepta*, 991 *neque
  eorum*, 1001 *templi* (*tempi!*), 1002 *ordinarium* (*urdinarium*), 1010 *ecqui*, 1020 *sicut* (*lient*), 1027 *ctus*
  (*£his*), 1032 *agriculturæ* (*agricultural*), 1041 *sacerdotes* (*sacerdote»*), 1056 *Iudææ* (*Iudxx*), 1063 *per
  Vziam patrem*, 1065 *laleelem genus* (*genus^*), 1066 *seias Baruchi filius*, 1070 *Hieroso-* (*Hierofo-*), 1073
  *Sàllus* (*Sallu*).

## Wording doubts (1738 against 1750)

- **10:26 *Achias, Anan, Malluchus*** — both lack the KJV's *Hanan* (above).
- **10:22 *Anaias*** (1738) – *Ananias* (1750's OCR; may be the OCR's).
- **9:11 *ac fisso*** (1738) – *ac sciffo* (1750, *scisso*): a different verb; 1738 clear.
- 10:1 *Atersatha* – *Atherfatha*; 10:8 *Semaias* – *Semeias*.
- 9:7/8 *Tu Ioua Deus es,* – *es.*; 9:9 *iustus es, præstitisti* – *iustus es praestitisti*; 9:10 *et, editis* – *et
  editis*; *(sciebas enim,illos ab eis superbe premi,)* – *( sciebas enim illos ab cis superbe premi)*; 9:16 *et eorum,
  quæ apud* – *et eorum quae apud*; 9:17 *propense Deus, non* – *propense, Deus, non*; 9:19 *cordia non eos* – *cordia ,
  non cos*; 9:26 *tuos vates, (a quibus, vt ad te redirent,admonebantur,)* – *tuos vates (a quibus vtad te redirent
  admonebantur)*; 9:27 *te implorassent; tu de cælo* – *implora(fent: tu*; 9:28 *et, qua es* – *etqua es*; 9:29 *pec-
  /cantes, humeris* – *pec-/cantes humeris*; 9:32 *quæ nobis, nostris regibus* – *quae nobis noflris regibus*; 9:35
  *tantis bonis, in eos* – *tantis bonis in eos*; 9:37 *quos tu reges nobis* – *nobis,*; 10:14 *Pharosus,Phahath-* –
  *Pharosus Phahath-*; 10:31 *indigenis, merces* – *indigenis merces*; 10:36 *primogenitis, in Dei* – *tis in Dei*;
  10:37 *mustum et oleum sacerdotibus* – *oleum; facerdotibus*; *adferremus* – *adferemus* (OCR?); 10:38 *cum Leuitis
  Leuitas* – *cum Leuitis, Leuitas*; 11:3 *consederunt, (nam* – *confederunt (nam*.
- 10:31, 10:38 footnote calls *i*, *k* and the notes (1738) – none in 1750's OCR.
- Otherwise spelling (1750 *ae*, *v* for *u* at some line starts: *vitae*, *viluniorum*) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 9:6–11:7 read against the KJV. Castellio's renderings, not losses: 9:6 *thou preservest them all* as *tu
vitam confers vniuersis*; 9:8 *hast performed thy words; for thou art righteous* as *quod quidem tuum promissum, vt
iustus es, præstitisti*; 9:10 *didst thou get thee a name* as *famam tibi … comparasti*, *they dealt proudly* in the
parenthesis; 9:11 *as a stone into the mighty waters* as *in vehementium fluctuum fundum, tamquam saxa*; 9:17 *to
return to their bondage* as *ad suum repetendum cultum*; 9:22 *didst divide them into corners* as *vt vltro citroque
dispersi*; 9:25 *delighted themselves in thy great goodness* as *fruiti*; 9:28 *many times didst thou deliver them* as
*tuebare diu*; 9:30 *testifiedst against them by thy spirit in thy prophets* as *tuo nomine tuorum vatum opera
commonefaciente*; 10:32 *the third part of a shekel* as *sicli quadrantes*; 10:37 *the firstfruits of our dough, and
our offerings* as *frugum nostrarum primitias, et exceptitia*; 10:38 *into the treasure house* as *in repositorii
cellas*; 11:6 *valiant men* as *homines militares*. Every clause is present: 9:6–38 (the creation, Abram, the covenant
and its six peoples, Egypt, the sea, the pillar, Sinai, the sabbath, the bread and the water, the land; the fathers'
pride, the captain, the calf, the forty years, Sihon and Og, the land taken, the rebellion, the prophets slain, the
oppressors and saviours, the warnings, the nations; the prayer, the confession, the servitude, the covenant sealed);
10:1–39 (the signers, the oath, the daughters, the sabbath and the seventh year, the shekel, the shewbread and the
offerings, the wood, the firstfruits, the firstborn, the tithes, the priest with the Levites, the house not forsaken);
11:1–7 (the lots, the willing, the chief of the province, Judah's line of Athaiah and Maaseiah, the 468, Sallu's line).
**The page itself lacks one name the Hebrew has: 10:26 *Hanan*** (KJV *Ahijah, Hanan, Anan*; 1738 *Achias, Anan*);
1750 lacks it too. No clause or name the page has is missing from my reading.

## Uncertain readings and how settled

- **Row 1073 *Sàllus*** (grave, written) and the fainter marks over *balantum* (1022) and *laleelem* (1065) (not
  written): please look at all three on leaf 550 (col. 0 four lines above the footnotes; col. 1 the lines beside *5*
  and *7*).
- **Row 931 *terramque, quam*** (the second, smaller comma-like mark read as a stray): please look (549 col. 0, third
  line from the foot).
- **Footnote i) *Deuteron,*** (comma, not a stop) and the faint marks over its *e* and *o*; *15, 1.* / *18, 8.* with a
  thin space.
- **548 col. 0 numerals 10–17** cut at the outer edge: placed by the fragments, the sequence, the sense and the wide
  spaces.
- **9:34 at *nostri-*** (not at *et nos*), **10:37 at *Item*** (numeral beside *tias*), **11:4 at *Hierosolymis*** (not
  *qui*): by the wide space and the sense.
- Stops checked at 4–8×: 814 *collustrares.* (a blotted full stop, no tail), 787 *es,* (comma), 883 *implorassent;*
  (semicolon), 900 *ebant;* (semicolon), 923 *secuti;* (semicolon), 933 *vescerentur;* (semicolon), 1062 *mitæ.*

## Summary

295 rows of the vote's range (781–1075) read; none removed; 3 added (catchwords *te*, *num*, *daiæ*); the footnote
line split between rows 1030 (i) and 1075 (k); 298 rows written (with the header, 299 lines); 221 rows changed from
the vote. `\c 10` (944) and `\c 11` (1044) checked on the page and kept. 1738's ch. 9 is one ahead of the KJV only in
9:7–8 (its 8 = KJV 7–8) and numbers as the KJV from 9:9 to 9:38; ch. 10 has 39 verses as the KJV; 10:26 lacks *Hanan*.

---

# Reader 05: rows 1076–1399 and the end of the book (Nehemiah 11:7 *daiæ filii* – 13:31 *tilitatem.*), leaves 551–554

Every row was read on the whole page images (`1738-page-0551/0552/0553/0554.jpg`), each column cut into eight bands
(five on 554) at 1.4× with ffmpeg, and at 2.5–6× for doubtful letters, stops, comma spacing and margin numerals; the
gutter of 553 col. 0 and of 554 col. 1 was cut separately with raised contrast. The reading sheets were not needed
beyond the row labels. 1750 (`sources/archive/1750/text.txt` lines 68610–69222) was used only as a check on wording.
The vote's leaf/column/line labels match the pages line for line (551 col. 0 51 lines, col. 1 28 + 17, 552 51 + 51,
553 col. 0 21 + 20, col. 1 51 and the signature line, 554 col. 0 31): **no line was lost on 551–553**. On 554 the vote
stops at col. 0's last line; **Nehemiah runs on into col. 1** (31 lines), not col. 0 as the vote's end suggested.

## Leaves and what is on them

- **551** (p. 479, recto, running head *Cap. 11. 12. LIBER II.*, not in the vote): col. 0 rows 1076–1126 (11:7 *daiæ
  filii* – 11:22 *ex prognatis Asapho cantori-*); col. 1 rows 1127–1154 (11:22 *bus, operi fani* – 11:36
  *communes.*), rule, *CAPVT XII.* and its italic summary (*Sacerdotes, Leuitæque cum Zorobabele. Leuitæ in dedicando
  vrbis sacræ muro. Rituum priscorum obseruatio.*; not in the vote), `\c 12` (row 1155), rows 1156–1172 (12:1
  *SAcerdotes* – 12:9 *nis, quibus attributi erant ipso-*). Foot of col. 1: **catchword `rum`** (552 opens *rum
  cognati*) → added `+ 551 1 900 % rum`. No signature, no footnote.
- **552** (p. 480, verso, *ESDRAE Cap. 12.*): col. 0 rows 1173–1223 (12:9 *rum cognati* – 12:29 *Hierosolymam
  exstruxerant can-*); col. 1 rows 1224–1274 (12:29 *tores,)* – 12:44 *Eodem-*). Foot of col. 1: **catchword `que`**
  (553 opens *que die*) → added `+ 552 1 900 % que`. No signature (verso), no footnote.
- **553** (p. 481, recto, *Cap. 12. 13. LIBER II.*): col. 0 rows 1275–1295 (12:44 *que die* – 12:47 *niis
  consecrabant.*), rule, *CAPVT XIII.* and its summary (*Mosis lex in Ammonitam, ac Moabitam. Abdicatio
  alienigenarum. Cellarum purificatio. Decumarum vsus. Ad Iouam Nehemias. Sabbati obseruatio. Vxorum alienarum
  repudiatio. Mulierum vis in Solomonem effeminatum. Primitiarum institutio. Pro semet Nehemias ad Iouam.*; not in the
  vote), `\c 13` (row 1296), rows 1297–1316 (13:1 *QVodam* – 13:5 *et frumenti, vini oleique decumæ,*); col. 1 rows
  1317–1367 (13:5 *Leuitis cantoribus* – 13:18 *Nonne*). Foot: **row 1368 is the signature and catchword**, *H h*
  under the left half of col. 1 and *pro-* set right (554 opens *propter*): written `% Hh pro-` (the vote's `H h pro-`).
- **554** (p. 482, verso, *ESDRAE LIBER II. III. Cap. 13. 1.*): col. 0 rows 1369–1399 (13:18 *propter simile* – 13:25
  *eos in iurgio de-*), the whole column; **col. 1 lines 1–31 continue Nehemiah** (13:25 *testatus* – 13:31 *Memento
  mei, mi Deus, ad meam vtilitatem.*), none of them in the vote → added `+ 554 1 900`–`930` (column 1, as they stand on
  the page). Under both columns: a row of ornaments, then *ESDRAE LIBER III.* and its *CAPVT I.* (not ours). No
  footnote, no catchword (the book ends), no signature.

**Chapter rows.** `\c 12` (1155) and `\c 13` (1296) stand where the page's *CAPVT XII.* (551 col. 1) and *CAPVT XIII.*
(553 col. 0) stand: kept unchanged. Nothing to remove: the vote put no head, summary or rule into my range.

## Verse numbers

Margins: 551 col. 0 on the left, **in the gutter**: the units digits clear, the tens cut (beside *dignitatis* only
*0*, beside *Sareias* only *1*, beside *ducens* a *2* shaped like an *a*; *0*, *1*, *2* again for 20–22); 551 col. 1 on
the right, clear (23–36; ch. 12's 1–9). 552 col. 0 on the left, clear (10–29). 552 col. 1 on the right, **in the
gutter**: the tens *3*/*4* clear, the units cut to slivers (30–44 by sequence, each fragment consistent). 553 col. 0 on
the left, **in the gutter**: 45 (*5*), 46 (half a *6*, looks like a *5*), 47 (*7*) as fragments; **ch. 13's 2–5 not
visible at all** (raised contrast: nothing but the gutter's shadow; 1 is the drop capital). 553 col. 1 on the right,
clear (6–18). 554 col. 0 on the left, clear (19–25). 554 col. 1 on the right, clear (26–30), **and no *31*** (below).
The vote's numbers were off almost everywhere (`#4 j eum`, `#6 arditimus`, `#12 Iesuam`, `#18 Gettaim`, `#5 Esdrae`,
`#15 tores`, `#17 sequentibus`, `#26 Eodem`, `#9 Memento`, `#2 Igitur` …); every `#N` placed again.

- **Ch. 11** (from 8): **8** *et post* (1077; the *8* beside *Ithielis filii, Esaiæ filii: et post*, after the colon
  and a wide space; KJV 8 *And after him Gabbai*), **9** *quibus* (1079), **10** *Ex sacerdo-/tibus* (1082), **11**
  *Sareias* (1084, line start), **12** *eorumque* (1087; after *ducens: æditimus,* and a wide space; KJV 11 ends *the
  ruler of the house of God* = *æditimus*), **13** *et eius cognati* (1093), **14** *et* (1097, line end; *et / eorum
  cognati, homines militares*), **15** *Ex Leuitis* (1100), **16** *Exteriori* (1103), **17** *Exordi-/endæ* (1105),
  **18** *Leuitæ in vrbe* (1112), **19** *Ianitores* (1114), **20** *Reliqui* (1117), **21** *Dedi-/titii* (1120), **22**
  *Leuitarum autem* (1122), **23** *Nam* (1127), **24** *Phathahias* (1130), **25** *Apud* (1133), **26** *Iesuam*
  (1137), **27** *Hasalsual* (1138: the *27* beside *Bethphalet, Hasalsual, Bersabam*; after *Bethphalet,* and a wide
  space; KJV 27 *And at Hazarshual*), **28** *Siceleg* (1139), **29** *Enremmo-/nem* (1140), **30** *Zano-/am* (1141),
  **31** *Beniamitæ* (1146, line start), **32** *Anathota* (1148), **33** *Hasor* (1149), **34** *Hadid* (1150), **35**
  *Lodam* (1151) (32–35 each a line of its own), **36** *Leuitarum autem classes* (1152).
- **Ch. 12**: **1** *SAcerdotes* (1156), **2** *Amar-/ias* (1159), **3** *Sechen-/ias* (1160), **4** *Iddo* (1162), **5**
  *Miniamin* (1163), **6** *Semeias* (1164), **7** *Sallus* (1165), **8** *Leuitæ autem* (1168), **9** *Bacbucias* (1171),
  **10** *Genuit* (1174), **11** *Ioiada Ionathanem* (1176; after *dam,*), **12** *Ac Ioacimi* (1177), **13** *Esdræ*
  (1180: the *13* beside *raias, Ieremiæ Ananias, Esdræ*; after the wide space; KJV 13 *Of Ezra, Meshullam*), **14**
  *Miliconis* (1182), **15** *Harimi Adna* (1183), **16** *Iddonis* (1184), **17** *et Ab-/iæ* (1185: the *17* beside
  *Genthonis Mosollamus, et Ab-*; after the wide space; KJV 16 ends *of Ginnethon, Meshullam*), **18** *Belgæ* (1187),
  **19** *Ioiaribi* (1188), **20** *Sallais* (1189: beside *Iadaiæ Ozis, Sallais Callais, A-*; KJV 19 ends *of Jedaiah,
  Uzzi*), **21** *Helciæ* (1190), **22** *Leuitæ Elia-/sibi* (1191), **23** *qui Leuitæ* (1195), **24** *quorum* (1198),
  **25** *custodiis* (1203), **26** *Atque hæc* (1207), **27** *Ad dedicationem* (1211), **28** *Ita congregato* (1217),
  **29** *exque Beth-/galgale* (1220), **30** *purificati* (1224; after *tores,)*), **31** *Et ego* (1226), **32**
  *se-/quentibus* (1231), **33** *A-/zaria* (1233), **34** *Iuda* (1234), **35** *et / ex sacerdotum* (1235, line end),
  **36** *eius-/que* (1240), **37** *Atque / hi quidem* (1245), **38** *Alter ordo* (1251, line start), **39** *et a porta
  Ephrai-* (1254), **40** *Ita constitere* (1259), **41** *Sacerdotes Eliaci-* (1262), **42** *Maaseias* (1265), **43**
  *Eo die* (1269, line start), **44** *Eodem-/que* (1274), **45** *Læ-/tabantur* (1280), **46** *Nam Dauidis* (1286),
  **47** *Itaque omnes* (1290, line start).
- **Ch. 13**: **1** *QVodam* (1297), **2** *quoniam* (1302; numeral not visible; after *tatem:* and a wide space; KJV 2
  *Because they met not*), **3** *Hac audita* (1308; not visible; after *omen.* and a wide space), **4** *Iam / vero
  antea* (1310; not visible; after *submota.* and a wide space), **5** *Tobiæ* (1313, line start; **not visible, and no
  wide space anywhere in 13:4–5**: Castellio runs KJV 4–5 into one sentence, *Iam vero antea Eliasibus pontifex, cellæ
  … præpositus, Tobiæ, cui propinquus erat, ingentem cellam fecerat*; placed at *Tobiæ*, the dative of *fecerat* after
  *præpositus,*; it could as well be *in-/gentem*; **please look**), **6** *Quæ quum fierent* (1319), **7** *Igitur*
  (1323), **8** *proiectisque* (1328: the *8* beside *probaui, proiectisque extra cel-*; after *probaui,* and a wide
  space), **9** *iussi* (1330), **10** *Quumque cognouissem* (1333, indented), **11** *eos, ob-/iurgatis* (1336), **12**
  *Ita factum* (1340), **13** *quem / ego penum* (1342, line end), **14** *Memento* (1350, line start), **15** *Eodem
  tempore* (1354, indented), **16** *Quumque Tyri* (1361), **17** *obiurga-/ui* (1364), **18** *Nonne* (1367), **19**
  *Et vos* (1372), **20** *Quumque mercato-* (1380), **21** *eos admo-/nui* (1383), **22** *Leuitis* (1387), **23**
  *Tum* (1393), **24** *eorumque natos* (1396), **25** *eos in iurgio* (1399), **26** *Ni-/mirum* (+904), **27** *Et nos
  sci-/licet* (+912), **28** *Item vnus* (+917), **29** *Memen-/to eorum* (+920), **30** *Igitur postquam* (+923).
  **No 31**: the margin beside +924–+930 is clean paper (raised contrast, 2×; the *30* above stands clear at the same
  place), so 1738 prints no 31; 1750's OCR has none either. Not placed.

**For `versify`** (1738 against the KJV, chapters 11–13; otherwise the same numbers):

1. **12:45 begins at *Lætabantur enim Iudæi*** (1280), which is KJV 12:44b (*for Judah rejoiced for the priests and
   for the Levites that waited*); KJV 45 begins *And both the singers and the porters* (= *cantoresque et ianitores*
   inside 1738's 45).
2. **13:8 begins at *proiectisque*** (1328); KJV 8 begins *And it grieved me sore* = *valde improbaui*, the end of
   1738's 7.
3. **13:19 begins at *Et vos Israelitarum pœnas violando sabbato augetis?*** (1372; the *19* clearly beside *cit? Et
   vos*), which is KJV 18b (*yet ye bring more wrath upon Israel by profaning the sabbath*); KJV 19 begins at *Itaque
   quum primum* on the next line.
4. **No 13:31**: KJV 31 (*And for the wood offering … Remember me, O my God, for good*) = *et de aduehendis certis
   temporibus lignis, deque primitiis caui. Memento mei, mi Deus, ad meam vtilitatem.* (+926–+930), inside 1738's 30.
5. 13:5 at *Tobiæ* placed by sense only (above).

## Letters lost in the gutter

None in the text: the gutters of 551 col. 0, 552 col. 1 and 553 col. 0 cut only the numerals (above).

## Misprints and odd forms kept as printed

- **Row 1123 *præfectus fu.*** (11:22, *fu-/it*): a full stop at the baseline where the hyphen should be (4×; the same
  height as the stop of *nepos.* below). Kept; **please look** (551 col. 0, fifth line from the foot).
- **Row 1078 *Gabbaisallais*** (11:8, KJV *Gabbai, Sallai*): set as one word, the *i* touching the long *ſ* with no
  gap at 4× (1750 the same, *Gabbaifallais*). Written as printed, without a space; **please look**, in case it counts
  as two words set tight (551 col. 0, third line).
- **Row 1235 *Semeia,.Ieremia:*** (12:34): a comma then a full stop, no space before *Ieremia* (4×). Kept.
- **Row 1232 *Osäia*** (12:32, KJV *Hoshaiah*): a diaeresis on the *a* (4×). Kept.
- **Row 1191 *Elia-*** (12:22, *Elia-/sibi*): the hyphen printed very faint, a grey stroke at mid-height (4×). Written.
- Comma without a following space, kept: 1086 *mum,Sadocum*, 1092 *abnepos,Phashuris*, 1162 *Genthon,Abias*, 1318
  *institutæ,et*, 1335 *daretur,passim*, 1341 *frumenti,vini*, 1356 *cari,manipulos* and *vehi,onerari*.
- Names as printed (letter by letter): 11:7–9 *Colaiæ, Maaseiæ, Ithielis, Esaiæ, Gabbaisallais, Ioel Zechris, Iudas
  Senuæ*; 11:10–14 *Iedaias Ioiaribi, Iachin, Sareias, Achitobo, Helciam, Mosollamum, Sadocum, Meraiothum, Adaias
  Ierohami, Phalaliæ, Amsis, Zachariæ, Phashuris, Melchiæ, Amassais, Azareelis, Ahzais, Mesillemothi, Emmeris,
  Zadbiele Gedolimi*; 11:15–17 ***Semaias** Hassubi, Azricami, Hasabiæ, Bunnis, Sabbethais, Iozabadus, Mathanias
  Michæ, Zabdis Asapho, Bacbucias, Abda Sammuæ, Galalis, Ieduthunis*; 11:19–24 *Accubus, Talmon, Ophel, Siha, Gispa,
  Ozis Banis, Hasabiæ, Mathaniæ, Michæ, Asapho, Phathahias Mesezabelis, Zara*; 11:25–35 *Cariatharbam, Dibonem,
  Cabseel, Iesuam, Moladam, Bethphalet, Hasalsual, Bersabam, Siceleg, Mochonam, Enremmonem, Saraam, Iarmutham,
  Zanoam, Odollamam, Lachim, Azecam, Bersaba, Hennomi, Gabo, Machmas, Aiam, Bethel, Anathota, Nobam, Ananiam, Hasor,
  Ramam, Gettaim, Hadid, Seboim, Neballatum, Lodam, Ononem*; 12:1–9 *Zorobabele Salathielis, Iesua; Saraias, Ieremias,
  Esdras, Amarias, Malluchus, Hattus, Sechenias, Rehumus, Meremothus, Iddo, Genthon, Abias, Miniamin, Maadias, Belga,
  Semeias, Ioiaribus, Iadaias, Sallus, Amocus, Helcias, Iadaias; Iesua, Bennuis, Cadmiel, Serebias, Iudas, Matthanias,
  Bacbucias, Vnnis*; 12:10–21 *Ioacimum, Eliasibum, Ioiadam, Ionathanem, Iaduam* (one *d*); *Saraiæ Maraias, Ieremiæ
  Ananias, Esdræ Mosollamus, Amariæ Ioannes, Miliconis Ionathan, Secheniæ Iosephus, Harimi Adna, Meraiothi Helcais,
  Iddonis Zacharias, Genthonis Mosollamus, Abiæ Zechris, Miniaminis Moadiæ filii Piltais, Belgæ Sammua, Semaiæ
  Ionathan, Ioiaribi Mathanais, Iadaiæ Ozis, Sallais Callais, Amoci Heber, Helciæ Hasabias, Iadaiæ Nathanael*;
  12:22–26 *Eliasibi, Ioiada, Ioannes, Iaddua* (two *d*s), *Darii, Hasabias, Serebias, Iesua Cadmielis, Mathanias,
  Bacbucias, Abdias, Mosollamus, Talmon, Accubus, Ioacimi Iesuæ, Iosedeci, Nehemiæ, Esdræ*; 12:29 *Bethgalgale,
  Gabanis, Azmothanis*; 12:32–36 *Osäia, Azaria, Esdra, Mosollamo, Iuda, Beniamine, Semeia, Ieremia, Zacharia,
  Ionathanem, Semeiam, Mathaniam, Michæam, Zaccurem, Semeia, Azarele, Malalai, Maai, Nathanaele, Iuda, Hanani*; 12:39
  *Hananeelis, Meam*; 12:41–42 *Eliacimus, Maaseias, Miniamin, Michæas, Elioenais, Zacharias, Ananias; Maaseias,
  Semeias, Eleazar, Ozis, Ioannes, Melchias, Elamus, Azer, Iezrahia*; 13 *Eliasibus/Eliasibi, Tobiæ/Tobiam,
  Artaxerxem, Selemiæ, Sadoco, Phadaiæ, Hananem Zaccuris, Mathaniæ, Ioiadæ, Sanaballati, Solomo*.
- Letter checks: 1079 *Ioel* (vote *loci*), 1083 *Iedaias* (vote *Jedaias*; a plain *I*, a stain under it), 1101
  ***Semaias*** (vote and 1750 *Semeias*; *a* clear at 3×), 1138 *Bethphalet* (vote *Bethphelet*), 1146 *Gabo* (vote
  *Gabe*), 1187 *Sammua* (the *mm* smudged, five stems) and *Sema-/iæ* (vote *Seme-*), 1231 *fimariam* (the *fi*
  ligature, not *ſi*; *porta fimaria*, the dung gate), 1316 *et frumenti* (*et* blotted), 1325 *Eliasibi* (the last *i*
  heavily dotted, no accent), 1352–1353 *benefi-/cia aboleto.* (the vote split it *be-/nefi.*), 1373 *Itaque* capital
  (vote *itaque*), 1394 *Iudæos* capital (vote *iudæos*), 1390 *gratia* (the *t* of the first *gratia* broken).
- Numerals (in words, each read): 11:8 *nongenti viginti octo*, 11:12 *octingenti viginti duo*, 11:13 *ducenti
  quadraginta duo*, 11:14 *centum viginti octo*, 11:18 *ducenti octoginta quatuor*, 11:19 *centum septuaginta duo*,
  12:23 *Darii*; all agree with the KJV.
- Tight settings given their space: 1099 *præfecto Zad-*, 1100 *biele Gedolimi*, 1276 *qui in*, 1284 *ianitores in*.
- Spaces before stops dropped throughout (*filii ,*, *ducens :*, *Iudæi ,*, *Ioiada ,* …).
- **Stray marks, not written**: 1304 a faint grey dot between *sent,* and *verum* (4×; a spacing sort); 1347 a faint
  speck above the comma of *tem,* (6×, raised contrast; too faint and offset for a semicolon's dot: read as a comma;
  1750 *tem, attribui*; **please look**, 553 col. 1, the line *tem, attribui: qui pro ea, quam*); 1367 a heavy
  horizontal stroke under the *m* of *diem* (a rule fragment below the baseline, not a comma; the vote's *diem,*); 1392
  a ghost of a comma after *mi* in *mi Deus* (4×; barely visible against well-inked letters; not written; 1750 *mi
  Deus,* without; **please look**, 554 col. 0, the line *mi Deus, et mihi pro tua singu-*).

## Paragraph indents and drop capitals

Indented lines: rows **1333** (*Quumque cognouissem*, 13:10) and **1354** (*Eodem tempore quum vidissem*, 13:15). No
others (all seven columns checked at the left edge; *Memento mei, mi Deus, ob hanc* 1350, *Hi cum suis* 1166, *Alter
ordo* 1251, *Itaque omnes* 1290 are flush). Drop capitals: row 1156 *SAcerdotes* (S over three lines), 1297 *QVodam*
(Q over three lines, then capital V).

## Footnotes

None on leaves 551–554 (no lettered calls in the text, nothing at the column feet).

## G./L./H. marks and asterisks

None in Nehemiah here (the *G. L.* on 554 col. 0 stands over *ESDRAE LIBER III.* 1:1, not ours).

## Rows lost, added, removed

- Removed: none.
- Added (33): catchwords `+ 551 1 900 % rum`, `+ 552 1 900 % que`; **the 31 lines of 13:25–31 on 554 col. 1**, `+ 554 1
  900`–`930` (*testatus, nonnullos eorum verbera-* – *tilitatem.*).
- Row 1368 (`H h pro-`) kept as `% Hh pro-`.
- Lines the vote garbled or ran together and the page has: 1171–1172 (the vote's *mnis praeerant. Bacbucias nis-^* /
  *quibus attributi*: printed *mnis præerant. Bacbucias et Vn-* / *nis, quibus attributi erant ipso-*), 1304–1305
  (*contra cos.* / *Balaamum*: printed *contra eos Ba-* / *laamum*), 1316 (*« et i ,*), 1330–1331 (*purifica* / *n ,*:
  printed *purifica-* / *ri,*), 1352–1353 (above), 1361 (*ssent.*: printed *sent vendenda.*), 1126 (*eant ori- i*:
  *cantori-*), 1159–1165 (margin numerals read as text: *Amat. $*, *Sechen-»*, *Abias, ^*, *Belga, 5*, *Iadaias, $*,
  *Iadaias. 7*), 1156–1157 (*qui E*, *fiU*), 1297–1299 (the drop capital's noise *y^V*, *1<\**, *^-^*).

## Wording doubts (1738 against 1750)

- 11:15 ***Semaias*** Hassubi (1738, clear) – *Semeias* (1750's OCR).
- 13:13 *et Phadaiæ **ex** Leuitis commisi* (1738) – *et Phadaiae Le-/vitis commisi* (1750's OCR, no *ex*).
- 12:34 *Semeia,.Ieremia* (1738, comma and stop) – *Semeia, Ieremia* (1750); 12:32 *Osäia* – *Ofaia* (OCR, no mark
  seen); 12:22 *Elia-* (faint hyphen) – *Elia-*.
- 12:47 *Aharoniis consecrabant.* – *Aharoniis, consecrabant.*; 13:21 *pernoctassent:* – *pernoctassent;*; 13:23
  *ammoniticas et moabiticas* – *ammoniticas, et moabiticas*; 13:24 *natos semiazotice* – *natos: semiazotice*; 13:12
  *vt Iudæi vulgo* – *vt iudaei vulgo:* (may be OCR noise).
- 11:8 *Gabbaisallais* (both).
- Otherwise spelling (1750 *ae*, *v* at some line starts) and OCR noise.

## Omission check (against KJV/BSB)

Each verse 11:7–13:31 read against the KJV. Castellio's renderings, not losses: 11:8 *Gabbai, Sallai* as one name;
11:11 the genealogy reversed (*ab Achitobo deinceps per patrem suum Helciam …*), *the ruler of the house of God* as
*æditimus*; 11:14 *the son of one of the great men* as *Gedolimi filio* (a name); 11:22 *the singers were over the
business of the house of God* as *operi fani vacantibus*; 12:24 *ward over against ward* moved into 12:25 (*custodiis
inter sese ita comparatis*); 12:31 *the dung gate* as *fimariam portam*; 13:6 *after certain days obtained I leave of
the king* moved into 13:7 (*aliquanto post regis concessu*); 13:14 *for the offices thereof* as *cærimonias*; 13:25 *I
contended with them, and cursed them* as *in iurgio detestatus*; 13:31 *for good* as *ad meam vtilitatem*. **The page
itself lacks one name: 12:36 *Gilalai*** (KJV *Shemaiah, and Azarael, Milalai, Gilalai, Maai, Nethaneel, and Judah,
Hanani*; 1738 *Semeia, Azarele, Malalai, Maai, Nathanaele, Iuda et Hanani*; 1750 the same): noted for the notes pass.
Every other name and number of the lists is present: 11:7–24 (the Benjamites, 928, the priests, 822, 242, 128, the
Levites, 284, the porters, 172, the Nethinim, Uzzi, Pethahiah), 11:25–36 (every town), 12:1–7 (22 priests), 12:8–9 (8
Levites), 12:10–11 (6 high priests), 12:12–21 (21 pairs), 12:22–26, 12:27–43 (the dedication: Hoshaiah and the 7 of
12:33–34, Zechariah's 6 forefathers, his 7 brethren (8 in the KJV), every gate and tower, the 7 trumpeters, the 8
singers and Jezrahiah), 12:44–47, 13:1–31. No clause the page has is missing from my reading.

## Uncertain readings and how settled

- **13:2–5 numerals** lost in 553's gutter: 2, 3, 4 at the wide spaces; **5 at *Tobiæ*** by sense only (please look).
- **No 13:31 numeral** on the page: not placed (please look at 554 col. 1's right margin, the lines from *eos ab
  omnibus* down).
- **13:19 at *Et vos*** (the numeral is clearly on that line, one clause before the KJV's 19).
- **1123 *fu.***, **1078 *Gabbaisallais***, **1347 *tem,*** (comma or semicolon), **1392 *mi Deus*** (ghost comma):
  please look.
- Stops checked at 3–6×: 1077 *filii:* (colon), 1087 *ducens:* (colon), 1235 *Semeia,.*, 1327 *fecisset;*
  (semicolon), 1367 *profanatis?*, 1372 *cit?*, 1373 *augetis?*, 1383 *pernoctassent:* (colon), +915 *mus?*, +917
  *admittamus?*.

## Summary

324 rows of the vote's range (1076–1399) read; none removed; 33 added (catchwords *rum* and *que*, and the 31 lines of
13:25–31 on 554 col. 1 the OCR never had); 357 rows written (with the header, 358 lines); 262 rows changed from the
vote. `\c 12` (1155) and `\c 13` (1296) checked on the page and kept. Nehemiah ends on 554 col. 1, line 31,
*tilitatem.* For `versify`: 12:45 at KJV 44b, 13:8 a clause late, 13:19 at KJV 18b, and no 13:31 (KJV 31 inside 1738's
30).
