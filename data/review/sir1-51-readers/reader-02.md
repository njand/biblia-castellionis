# Reader 02: rows 171–454, leaves 775–777: Sirach 3:3 *tiam in liberis sanxit* – 6:21 *ita vt eam abii-*

I read these on `1738-page-0775.jpg` (p. 703, head *Cap. 3. 4.* / *ECCLESIASTICVS.*), `1738-page-0776.jpg` (p. 704, head
*ECCLESIASTICVS.* / *Cap. 4. 5.*) and `1738-page-0777.jpg` (p. 705, head *Cap. 5. 6.* / *ECCLESIASTICVS.*). I cropped
each column into bands at full size and zoomed doubtful letters and stops 2–6x. I used the 1750 OCR
(`sources/archive/1750/text.txt` lines ~99800–100200) and, for the margin numbers that 777's gutter hides, 1750's own
page images. I fetched those with `archive.page_image('1750', 701/702)` into the git-ignored cache
`sources/archive/crops/1750-page-0701.jpg` and `-0702.jpg` (pp. 680–681). The 1738 page decided every word.

## Leaves and rows
- **Leaf 775**: col. 0, rows 171–219 (3:3 *tiam* – 3:23 *ea san-*). Col. 1, rows 220–252 (3:23 *cte meditare* – 3:34
  *niculum inueniat.*). Then *CAPVT IIII.* (row 253, `\c 4`: right) with its italic summary *In egenos benignitas, modestia,
  caritas, misericordia.* (not in the vote, not text). Then rows 254–264 (4:1 *FIli* (drop capital F) – 4:5 *detestandi te.*).
  - Foot: the vote's row 266 (*Nam qui non est inaMtus,*) was a fragment of footnote h). I rewrote it as the whole note h) and
    moved it after col. 1 (line 901). Footnote g) was missing from the vote: added (`+`, line 900). Row 265 is the catchword
    ***Nam***, kept as `% Nam` after the notes (line 902). No signature.
- **Leaf 776**: col. 0, rows 267–314 (4:6 *Nam si te* – 4:26 *detrimentum*).
  - **The line *stitiæ viam præit. G. Eam qui a-* (4:12–13) had been joined to col. 1's row 334 by the vote.** I split it
    out as a `+` row (col. 0, line 22) and kept row 334 for col. 1's *que decerta pro veritate, L. et vel*. The vote's
    col. 0 line numbers jump from 21 to 42 here, but no other line is missing.
  - Col. 1, rows 315–345 (4:26 *adferat.* – 4:35 *contractam.*). **The vote had broken col. 1's first two lines into four
    rows (315 *adferat.*, 316 *G. Quiim cftaliquisde-*, 317 *fendendus, orationem ne'*, 318 *cohi-*).** I rebuilt them as
    the two printed lines: row 315 *adferat. #27 G. Quum est aliquis de-* and row 317 *fendendus, orationem ne cohi-*.
    **Rows 316 and 318 are removed (merged).**
  - Then *CAPVT V.* (row 346, `\c 5`: right) with its summary *Nulla spes in opibus collocanda, neque mortalium potentia.*
    (not text). Then rows 347–361 (5:1 *NOli* (drop capital N) – 5:6 *neue sic*).
  - Three footnotes i), k), l) at the foot, all missing from the vote, are added as `+` rows (lines 900–902). Row 362, the
    catchword ***cogites,***, becomes `% cogites,` (line 903). No signature.
- **Leaf 777**: col. 0, rows 363–397 (5:6 *cogites* – 5:18 *imprudenter age.*). Then *CAPVT VI.* (row 398, `\c 6`: right)
  with its summary *Bilingues. Insolentes. Mansuetudo.* (not text). Then rows 399–406 (6:1 *NOli* (drop capital N) – 6:3
  *teque tamquam*).
  - Col. 1, rows 407–453 (6:3 *aridam* – 6:21 *ita vt eam abii-*).
  - Four footnotes a)–d) at the foot, all missing from the vote, are added (lines 900–903). Row 454, the catchword
    ***cere***, becomes `% cere` (line 904). The signature ***Yy*** under the notes is added as `% Yy` (line 905).

## Verse numbers (as 1738 prints them)
On these three pages each margin numeral stands beside the line in which its verse begins. Ch. 4's first five on 775
col. 1 sit a little lower, between two lines, and there the verse begins in the upper one. Col. 0's numbers are at the
left on all three pages and col. 1's at the right. The vote's numbers were wrong almost everywhere, mostly one behind.
I placed every one again.
- **Ch. 3 (here 3:3 end – 34; 34 verses = the Vulgate's 34, Greek 29)**: **4** *Qui patrem obseruabit*; **5** *H. Et qui
  matrem*; **6** *Qui patrem obseruabit, liberis*; **7** *Qui patrem honorabit*; **8** *et qui Dominum*; **9** *Et re et
  verbis*; **10** *L. eiusque*; **11** *G. Patris enim*; **12** *Noli ex tui*; **13** *Nam hominis*; **14** *Fili,*; **15**
  *et si sensibus* (line start); **16** *Nam adhibita*; **17** *In tuis rebus*; **18** *O quam*; **19** *Fili, res*; **20**
  *Quanto*; **21** *Nam magna*; **22** *Maiora*; **23** *Quæ tibi*; **24** *Quæ ad tua*; **25** *Nam plura*; **26** *Multos
  enim*; **27** *Durus animus tandem*; **28** *Animus duabus* (after *bit L.*); **29** *Durus animus laboribus* (after
  *offendet. G.*); **30** *Persuasionis*; **31** *Prudentum*; **32** *Sapiens* (after *tum. L.*); **33** *G. Vt*; **34** *Qui
  gratiam*. These follow the Vulgate's verses throughout.
- **Ch. 4 (35 verses; Vulgate 36, Greek 31; 1750 numbers 36)**: **1** *FIli*; **2** *Esurientem*; **3** *Irritatum*; **4**
  *Supplicem*; **5** *Ab egente*; **6** *Nam si te*; **7** *Præbe te*; **8** *Præbe aurem*; **9** *Libera eum*; **10** *Esto
  pupillis*; **11** *et eris Supremo*; **12** *Sapientia filios*; **13** *Eam qui amat* (after *præit. G.*); **14** *Ea
  potitus*; **15** *Hanc qui colent*; **16** *Sapientiæ qui*; **17** *Si se fidum*; **18** *Ea quidem*; **19** *eique metum*;
  **20** *Deinde*; **21** *et ei arcana*; **22** *G. Quod si*; **23** *neue te de temetipso* (see doubt 1); **24** *Nam alius
  pudor*; **25** *Ne personarum*; **26** *neue G. L. alterum*; **27** *G. Quum est*; **28** *Nam ex sermone*; **29** *G. Noli
  vllo modo*; **30** *Ne verecundare*; **31** *Ne obnitere*; **32** *Potentis*; **33** *Ne lingua*; **34** *Ne esto domi*;
  **35** *G. Ne manum*. 1–22 follow the Vulgate. From 23 on, 1738 is one behind the Vulgate and 1750 (1750: 23 *G.
  Obserua*, 24 *neue*, … 36 *G. Ne manum*).
- **Ch. 5 (18 verses = the Vulgate's 18 and 1750's; Greek 15)**: **1** *NOli*; **2** *G. Noli tuæ libidini*; **3** *Ne
  dixeris nihil*; **4** *Dominum enim*; **5** *Ne securus*; **6** *neue sic*; **7** *Quum enim*; **8** *Ne cunctare*; **9**
  *nam ex improuiso*; **10** *Ne specta*; **11** *Neque quolibet*; **12** *In tua certa*; **13** *G. Esto*; **14** *Si rem*;
  **15** *G. In sermone*; **16** *Caue, L. si tuam*; **17** *Nam quum furem*; **18** *Nihil tantum* (after *infamia. G.*).
  The total matches the Vulgate's, but 1738's 3–4 divide differently: its 3 is the Vulgate's 4, its 4 is the second half
  of the Vulgate's 4, and *neue te ita potentem* (the Vulgate's 3) sits inside 1738's 2.
- **Ch. 6 (here 1–21)**: **1** *NOli*; **2** *Ne te ipsum*; **3** *tuaque folia* (no stop before it: after the wide space
  following *discerpat,*); **4** *Nam improbus*; **5** *Suaue guttur* (line start, after the line-final *G.*); **6**
  *Pacatos*; **7** *Si amicum*; **8** *Est enim*; **9** *Est amicus, qui ad*; **10** *Est et amicus*; **11** *Rebus
  quidem*; **12** *Quod si*; **13** *Ab inimicis*; **14** *Fidus amicus, firmum*; **15** *Amicum fidelem*; **16** *Fidus
  amicus salutaris*; **17** *Qui Dominum reueretur*; **18** *Fili, ab ineunte*; **19** *Eam quasi*; **20** *Nam in eius*;
  **21** *Ea est*. All of these match the Vulgate's verses.
- **Margins hidden or cut (777 col. 0, the gutter)**:
  - 7, 8, 9 are legible. Of 10–17 only the second digit, or part of it, shows. I placed them from those fragments and the
    sequence, and each agrees with 1750's margin.
  - **18** (5:18): only a sliver shows beside *citiæ, atque infamia. G. Nihil tan-*. I placed it from 1750's margin
    (p. 681, 18 beside the same line).
  - **6:1, 6:2, 6:3**: the margin is wholly hidden in the gutter. I placed them from 1750's margin (p. 681: 1 at *Noli*, 2
    beside *improbus bilinguis. Ne te ipsum*, 3 beside *discerpat, tuaque folia depascat,*) at the sense break.
- **Where a number goes beside a mark**: I followed the spacing, as reader 01 did. Where the wide space comes before
  the mark, the number goes before it (`#5 H. Et`, `#10 L. eiusque`, `#11 G. Patris`, `#33 G. Vt`, `#22 G. Quod`, `#27 G.
  Quum`, `#29 G. No-`, `#35 G. Ne`, `#2 G. Noli`, `#13 G. Es-`, `#15 G. In`). Where the mark closes the previous verse and
  the wide space follows it, the number goes after (`L. #28`, `G. #29`, `L. #32`, `G. #13 Eam`, `G. #18 Nihil`).

## Footnotes (calls taken out of the text)
- 775: **g)** *est id quod cupiunt.*: the call is an italic *g* in *auditorum auris g cupiditas* (3:31, row 244). **h)**
  *sibi prospicit in futurum. Nam qui non est ingratus, huic libenter subuenimus.*: the call *h* comes before *memor* (3:34,
  row 250; the vote had it as `*`).
- 776: **i)** *Dei sacerdotes erunt, hoc est beati.*: the call comes before *fano* (4:15, row 288). **k)** *ne impudenter
  nega, sed verecunde fatere.*: the call comes before *pudeat* (4:29, row 328). **l)** *effræni stultitiæ non magis obniti
  potest quam flumini.*: the call comes before *Ne obnitere* (4:31, row 330).
- 777: **a)** *vt solent tauri vastare stirpes.*: the call comes before *quasi taurus* (6:2, row 404). **b)** *si quid in
  te peccauerint, obiurgabit, eis-/que libere imperabit, tibi ea ratione adulans.*: the call comes before *vtetur* (6:11,
  row 428). I joined it as *eisque*. **c)** *verum amicum Dei munere nanciscitur.*: the call comes before *recta* (6:17,
  row 441). **d)** *cos.*: the call comes before *probator* (6:21, row 453).
- In k) the *m* of *impudenter* is broken and looks like *inpudenter* at a glance. It has three minims, so I read *m*.

## Castellio's marks (kept as printed)
- **H.**: 3:5 *exaudietur. H. Et qui matrem* (italic *H.*, the only one in my range).
- Ch. 3:
  - 3:4 *expiabit, L. et ab eis sese continebit …*
  - 3:9 *verbis L. cum omni patientia, G. honora*
  - 3:10 *L. eiusque*
  - 3:11 *G. Patris*
  - 3:23 *bi L. a Deo G. præcepta … L. nec in multis eius operibus esto curiosus.G. Non enim* (*curiosus.G.* is set tight, as
    printed)
  - 3:27 *peribit L.*
  - 3:28 *offendet. G.*
  - 3:31 *sapientum. L.*
  - 3:33 *G. Vt*
- Ch. 4:
  - 4:7 *te L. pauperum G. cœtui amabilem, L. animumque tuum seniori, G. et optimati*
  - 4:8 *grauate L. Fungere officio tuo, G.eique* (tight, as printed)
  - 4:12–13 *L. et iustitiæ viam præit. G.*
  - 4:21 *teget, L. eumque*
  - 4:22 *G. Quod si … permittit, L. fili. G. Obserua*
  - 4:23 *temetipso L. verum dicere G.*
  - 4:26 *neue G. L. alterum*
  - 4:27 *G. Quum*
  - 4:28 *L. et prudentia*
  - 4:29 *G. Noli*
  - 4:32 *veritate, L. et vel … iustitia, G. et dominus Deus pro te L. contra tuos inimicos G. propugnabit*
  - 4:34 *L. aut subditos*
  - 4:35 *G. Ne manum*
  - On 776 col. 0 the marks at *te L. paupe-*, *grauate L.*, *subuenit, L.*, *permittit, L. fili. G. Obser-* and *temetipso
    L. … dicere G.* are set in roman capitals, not italic. They are written the same. At 4:32 *L· contra* the point is set
    high: written *L.*.
- Ch. 5:
  - 5:1 *L. nihil enim*
  - 5:2 *G. Noli … neue te L. ita potentem esse G. cogites*
  - 5:12 *sententia, L. viaque Domini, et scientia G. firmus … L. verbaque pacata atque iusta sint tibi familiaria.*
  - 5:13 *G. Esto*
  - 5:14 *L. ne indocto*
  - 5:15 *G. In sermone*
  - 5:16 *Caue, L. si tuam vitam amas, G. ne*
  - 5:17 *L. pœnitentia,et G. grauissima … et L. calumniatorem … infamia. G.*
- Ch. 6:
  - 6:3 *aridam L. in siluis G. arborem*
  - 6:4 *L. ac in impiorum sortem deducit. G.*
  - 6:5 *L. et mitigat inimicos, G.*
  - 6:15 *L. auri argentiue G. pondus*
  - 6:16 *L. et immortalitas: G.*
- **Parentheses** (Castellio's sign for what not all Greek copies have, as the 772 notice explains):
  - 3:23 *(Pupulis orbus lumine carebis, itaque scientiam, cuius expers es, ne profitere.)*
  - 3:30 *(eorumque gressus conuellentur.)*
  - 4:27 *(neue tuam celaueris sapientiam, quum sit illustranda.)*
- **No asterisks** with no footnote. The vote's `*` at 3:34 was call h). The vote's `*` at *inimicus* (6:1), *pudeat* (4:29,
  call k) and *fructus* (6:19) are a stroke, a call and a stray mark respectively (see below).

## Readings settled on the zoom / kept as printed
- **5:4 *is vero te non finet impunitum***: the sense wants *sinet*. On the zoom the letter joins its *i* with what looks
  like a crossbar, as the *fi* of *cui fit iniuria* (4:9) does. It does not look like the free-standing *ſi* of *si quid*
  (4:29). I wrote ***finet*** as printed: a probable misprint, or a worn ſ, for Claude to check (1750's OCR also reads
  *finet*; the 1750 image of p. 681 shows *finet* too, as far as it can be read).
- **5:7 *in nocentes incumbit sæuitia***: printed as two words (1750 sets *innocentes*). Kept as printed. The sense
  (wrath falls on the guilty) supports *in nocentes*.
- 4:22 ***permittit*** as printed (1750 *permittet*).
- 6:17 *Qui Dominum **reueretur*** as printed (singular; 6:16 has *reuerentur*).
- Long ſ and f decided by the crossbar:
  - 4:27 ***quum sit illustranda*** is ſ, *sit* (the vote had *fit*).
  - 4:9 ***cui fit iniuria*** is f.
  - 6:19 ***aut serens*** is ſ (the vote had *ferens*).
  - 6:17 *vt sit ille* and 6:21 *rigida sit eis* are ſ.
  - 6:4 *sortem* and 4:22 *deseret* are ſ.
- Checked as f: *fidem*, *fidum*, *filios*, *fili*, *fano*, *facultates*, *fausta*, *funditus*, *fueris*, *fidelem*,
  *fidei*, *firmum*, *firmitas*, *fructus*, *folia*, *fabilitatis*, *factis*, *falsum*, *fluminis*, *furem*.
- Set tight, kept as printed:
  - *curiosus.G.* (3:23), *G.eique* (4:8), *debit,suisque* (4:17), *facultates,ne-* (5:1)
  - *perdaris,et* (5:9), *dedecus,suaque* (5:15), *tentia,et* (5:17)
  - *tu,et* (6:11), *exæquat,nec* (6:15), *disciplinam,et* (6:18)
- Spaces written where words were set tight: *ac eruditio* (4:28), *Ne te ipsum* (6:2, a thin space; 6:13 prints
  *teipsum* solid).
- Stray marks dropped (no footnote on the page answers them):
  - a tick above the comma after *patientia* (3:9)
  - a raised mark between *cuius* and *ex-* (3:23)
  - a horizontal stroke between *inimicus* and *fieri* (6:1; the vote had `*`)
  - a raised mark after *fructus* (6:19; the vote had `*`)
  - in footnote a), a vertical stroke between *vastare* and *stirpes*
- Restored from the page where the vote garbled or lost words:
  - 3:23 *ea san-/cte*
  - 3:34 *admi-/niculum*
  - 4:3 *Irrita-/tum*
  - 4:25 *Ne personarum* (vote *personatam*)
  - 4:31 *ag-/men*
  - 4:35 *G. Ne manum* (vote lost *Ne*)
  - 5:14 *turpiter ca-/piaris* (vote *turpi-/ter*)
  - 6:6 *habeto mul-/tos, consiliarios*
  - 6:15 *argentiue*
  - 6:18 *expete disciplinam,et* (vote lost *disciplinam*)
  - 4:19 *et eum* (vote *et cum*)
- Paragraph indents: none besides the three chapter openings (drop capitals *FIli* 4:1, *NOli* 5:1, *NOli* 6:1).

## Doubts left (for Claude, on the page)
1. **4:23**: 1738's margin 23 stands squarely beside *ua tempus, et caue malum, neue*, a line that opens mid-word and has a
   wide space before *neue*. I put `#23` at *neue te de temetipso*, so *G. Obserua tempus, et caue malum,* stays in 22.
   1750 numbers both (23 *G. Obser-*, 24 *neue*), as does the Vulgate (4:23 *Fili, conserva tempus*, 4:24 *Pro anima
   tua*). If 1738's 23 is meant for *G. Obserua* (on the line above), move it there. Either way 1738 has 35 verses in
   ch. 4, against 36 in 1750 and the Vulgate.
2. **5:4 *finet*** (above): misprint or worn ſ.
3. **5:18 and 6:1–3**: placed from 1750's margin because 777's gutter hides 1738's.

## Omission check
I compared each line with the next line on the page, and the verses with the Vulgate's 3:4–6:22, for lost lines. One line
was lost from its column: *stitiæ viam præit. G. Eam qui a-* had been pushed into row 334, and is restored. Words lost
inside lines are restored: *disciplinam* (6:18), *Ne* (4:35), *capiaris* (5:14). Castellio's text has every Vulgate verse
of this stretch. 6:21 continues on 778.

## Count
292 rows written: 282 of the 284 voted rows (rows 316 and 318 merged into 315 and 317) and 10 rows added. The added rows
are the col. 0 line split from 334, footnotes g), i), k), l), a), b), c), d) and the signature *Yy*. 219 voted rows differ
from the vote (OCR errors, verse numbers, stray marks, the footnote and catchword rows rewritten). The `\c 4`, `\c 5` and
`\c 6` rows are right as voted.
