# Isaiah 1–66: 1738's slips taken out of the draft

*2026-12-04, phase 2, as `eccl1-12-draft-fixes.md` and `prov1-31-draft-fixes.md`. The draft (`text/draft/ISA.usfm`)
was built from the lines read on the page, so 1738's printing slips came through into the edition's starting text. The
printed text (`text/orig/ISA.usfm`) keeps them all (decision 58); the edition reads the words Castellio meant. Each slip
was read on the page in phase 1 (`isa1-66-transcription.md`, § Misprints and odd forms kept as printed and § For phase
2; the leaf, column and line given are the read lines', `data/witnesses/read-1738/Isa1-66.tsv`) and is checked here
against **1573** (Basel, Perna; MDZ bsb10141277, Isaiah on canvases 485–518, their hOCR fetched to
`sources/mdz-1573/`, and three page crops where a letter mattered) and 1750's OCR. 1750 has no aligned witness for
Isaiah (`data/witnesses/ocr-1750/` holds Genesis and the Gospels only), so it was read by phrase in the whole OCR
(`sources/archive/1750/text.txt`). Isaiah has no *G.*, *L.* or *H.* marks to drop. A word-by-word comparison of the
draft with the printed text (u/v, i/j, æ and accents folded) found them identical but for 51:9's space (item 18).*

*Checked and needing no fix (1573 prints as 1738): 1:9 *reliquias nobis reliquas fecisset* (1750 *reliquias … 
reliquias*; 1573 *reliquias nobis reli-/quas fecisset*, canvas 485, hOCR), 4:4 *Sioniarum* (Wikisource *Sionarum*;
1573 *sordes Sioniarũ*, canvas 487, hOCR; 1750 *Sioniarum*), 5:10 *reddent* (Wikisource *reddunt*; 1573 *reddent vnum
modium*, canvas 487, hOCR; 1750 *reddent*), 33:15 *suam manum* (1750's OCR *tuam*; 1573 *ſuam manum*, canvas 501,
seen on a crop), 41:22 *quae sint eventura* (1750 *quae sunt*; 1573 *quæ ſint euẽtura*, canvas 505, seen on a crop),
41:23 *prodeste* (1573 *prodeſte*, canvas 505, hOCR; 1750 the same: the imperative of *prosum*), 65:7 *suffiverunt*
(1573 *ſuffiuerunt*, canvas 517, hOCR; 1750 the same: the perfect of *suffio*). 11:10 *isaeam* is lower case as 1738
sets the gentile adjectives (46:3 *jacobea*, where 1573 prints *Iacobea*, canvas 508); 1573 *Iſæam* (canvas 491,
hOCR): a capital for phase 2's layout, not a slip. The accents of 41:27 *Hierosolýmæ*, 43:14 *cláustra*, 47:14 *Illì*,
51:3 *Iouanî* and 57:17 *vía* are already gone from the draft (*Hierosolymae*, *claustra*, *Illi*, *Jovani*, *via*).
The catchword *clu-* (leaf 870) and the footnotes' slips (850 *fitum*, 835 *Aegyptj.* …) are not in the draft.*

**Applied to the draft** (§1, 2026-12-04, `review apply --to text/draft/ISA.usfm`: 28 ok, 27 lines changed; `propose` rerun) under decision 30's standing rule; §5 waits on Nathan.

## 1. Printing slips (21 items) and u/v, i/j slips of the draft (16)

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-04)

1. **10:23** *quidrm* → *quidem*: a turned or wrong letter (leaf 827, column 1, line 68); 1573 *& quidem atrocem*
   (canvas 491, hOCR).
    **Apply:** `Isa.10.23` la: `et quidrm atrocem` → `et quidem atrocem`
2. **10:30** *attenpe* → *attende* (leaf 827, column 1, lines 90–91, *at-/tenpe*); 1573 *attende Laiſa* (canvas 491,
   hOCR), 1750 *at-/tende Laifa*; the imperative, as *ede* before it.
    **Apply:** `Isa.10.30` la: `attenpe Laisa` → `attende Laisa`
3. **16:5** *properet* with no stop at the verse's end (leaf 833, column 1, line 55); 1573 *iuſtitiam properet .*
   (canvas 493, hOCR), 1750 *properet.*; 16:6 begins *Audimus* with a capital.
    **Apply:** `Isa.16.5` la: `et justitiam properet` → `et justitiam properet.`
4. **19:4** *Dominns* → *Dominus*: a turned *u* (leaf 835, column 0, line 16); 1573 *ait Dominus Io-/ua* (canvas 495,
   hOCR), 1750 *ait Dominus*.
    **Apply:** `Isa.19.4` la: `ait Dominns Jova` → `ait Dominus Jova`
5. **24:12** *vastitáte* → *vastitate*: a stray accent (leaf 838, column 1, line 81); 1573 *vaſtitate porta*
   (canvas 497, hOCR), 1750 *vaftitate*.
    **Apply:** `Isa.24.12` la: `est vastitáte porta` → `est vastitate porta`
6. **24:16** *agnnt* → *agunt*: a turned *u* (leaf 838, column 1, line 94); 1573 *perfidi perfidè agunt* (canvas 497,
   hOCR), 1750 *perfide agunt*; the second *agunt* of the verse is printed right.
    **Apply:** `Isa.24.16` la: `perfidi perfide agnnt, et perfidiose` → `perfidi perfide agunt, et perfidiose`
7. **37:3** *Pariendum* → *pariendum*: a capital inside the sentence (leaf 849, column 0, line 4; the transcription
   notes it may be a raised *p*); 1573 *ad pariendum viribus* (canvas 503, hOCR), 1750 *pariendum*.
    **Apply:** `Isa.37.3` la: `ad Pariendum viribus` → `ad pariendum viribus`
8. **41:6** *adiuant* → *adjuvant*: a dropped *u* (leaf 852, column 1, line 98), which the draft then turned into
   *adivant*; 1573 *Alij alios adiuuant* (canvas 505, hOCR), 1750 *adiuuant*.
    **Apply:** `Isa.41.6` la: `Alii alios adivant` → `Alii alios adjuvant`
9. **42:20** *nee* → *nec* (leaf 854, column 0, line 50); 1573 *Cernuntur multa , nec obſeruantur* (canvas 506,
   hOCR); the verse's second *nec* is printed right.
    **Apply:** `Isa.42.20` la: `nee observantur` → `nec observantur`
10. **44:24** *pórrexi* → *porrexi*: a stray accent (leaf 856, column 1, line 73); 1573 *terram per me porrexi*
   (canvas 508, hOCR), 1750 *porrexi*.
    **Apply:** `Isa.44.24` la: `per me pórrexi` → `per me porrexi`
11. **45:10** *gignat,,* → *gignat,*: a doubled comma (leaf 857, column 0, line 28); 1573 *quid gignat , aut*
   (canvas 508, hOCR).
    **Apply:** `Isa.45.10` la: `quid gignat,, aut` → `quid gignat, aut`
12. **46:3** *omnnes* → *omnes*: a doubled letter (leaf 858, column 0, line 8); 1573 *& omnes Iſraeliticę* (canvas
   508, hOCR).
    **Apply:** `Isa.46.3` la: `et omnnes israeliticae` → `et omnes israeliticae`
13. **49:4** *consumô* → *consumo*: a stray accent (leaf 860, column 0, line 11); 1573 *vires meas conſumo* (canvas
   510, hOCR), 1750 *confumo*.
    **Apply:** `Isa.49.4` la: `vires meas consumô:` → `vires meas consumo:`
14. **51:17** *Expergi cere* → *Expergiscere*: a dropped *s* (leaf 862, column 0, line 46; kept as printed in the
   printed text, decision of 2026-12-04); 1573 *Expergiſcere , expergiſcere* (canvas 512, hOCR), 1750
   *Expergifcere*.
    **Apply:** `Isa.51.17` la: `Expergi cere, expergiscere` → `Expergiscere, expergiscere`
15. **55:11** *In verbo* → *in verbo*: a capital inside the sentence (leaf 865, column 0, line 18); 1573 *ita accidet
   in verbo* (canvas 513, hOCR).
    **Apply:** `Isa.55.11` la: `ita accidet In verbo` → `ita accidet in verbo`
16. **60:21** *qnod* → *quod*: a turned *u* (leaf 869, column 0, line 18); 1573 *quod mihi ſit honeſtamento* (canvas
   516, hOCR), 1750 *quod*.
    **Apply:** `Isa.60.21` la: `opus, qnod mihi` → `opus, quod mihi`
17. **61:10** *fuo* → *suo*: an *f* for a long *ſ* (leaf 869, column 1, line 69); 1573 *ſponſa ſuo ornatur mundo*
   (canvas 516, hOCR), 1750 *fponfa fuo* (its OCR's *f* for *ſ* throughout).
    **Apply:** `Isa.61.10` la: `sponsa fuo ornatur` → `sponsa suo ornatur`
18. **51:9** *temporibus.Nonne* → *temporibus. Nonne*: the stop set tight (leaf 862, column 0, line 17), which the
   draft kept with no space, the one such place in the draft; the printed text has *temporibus. Nonne*.
    **Apply:** `Isa.51.9` la: `temporibus.Nonne` → `temporibus. Nonne`

19. **19:15** *juncusue* → *juncusve*: not 1738's slip but the draft's: its u/v conversion left the enclitic *-ue*
   (1738 *iuncusue*, leaf 835, column 0, line 50) unconverted. Found by Claude's sweep of the draft for a *u* before a
   vowel after a consonant (not *q*, *g*), every word of it read. Items 19–28 are applied with the section's decision
   (the item numbers restart in §5, so `review apply --items` would take §5's items with them).
    **Apply:** `Isa.19.15` la: `ramus juncusue faciat` → `ramus juncusve faciat`
20. **25:7** *laruati* → *larvati* (1738 *laruati*, leaf 839, column 1, line 52), the participle of *larvo*, after
   *larvam*, which the draft converted.
    **Apply:** `Isa.25.7` la: `qua laruati sunt` → `qua larvati sunt`
21. **28:27** *voluitur* → *volvitur* (1738 *vol-/uitur*, leaf 842, column 0, lines 15–16).
    **Apply:** `Isa.28.27` la: `cumino voluitur:` → `cumino volvitur:`
22. **34:11** *coruique* → *corvique* (1738 *coruique*, leaf 847, column 0, line 15); KJV "the raven".
    **Apply:** `Isa.34.11` la: `coruique habitabunt` → `corvique habitabunt`
23. **34:15** *milui* → *milvi* (1738 *milui*, leaf 847, column 0, line 29), the plural of *milvus*; KJV "the
   vultures".
    **Apply:** `Isa.34.15` la: `et milui inter` → `et milvi inter`
24. **35:8** *imperuja* → *impervia*: the conversion went wrong both ways (1738 *imperuia*, leaf 847, column 1, line
   68).
    **Apply:** `Isa.35.8` la: `pollutis imperuja,` → `pollutis impervia,`
25. **57:13** *cateruarii* → *catervarii* (1738 *cateruarii*, leaf 866, column 0, line 39).
    **Apply:** `Isa.57.13` la: `tui cateruarii, quos` → `tui catervarii, quos`
26. **58:5** *curuet* → *curvet* (1738 *curuet*, leaf 866, column 1, line 96).
    **Apply:** `Isa.58.5` la: `modum curuet,` → `modum curvet,`
27. **51:9** *Eja, eja … eja* → *Eia, eia … eia* (1738 *Eia, eia … eia*, leaf 862, column 0, lines 14–15): the draft
   took the *i* for a consonant; Gaffiot has *eiă* (`pipeline latin macron eia`), and the settled books print *eia*
   (six times, none *eja*).
    **Apply:** `Isa.51.9` la: `Eja, eja, indue potentiam, lacerte Jovae: eja,` → `Eia, eia, indue potentiam, lacerte Jovae: eia,`
28. **52:1** *Eja, eja* → *Eia, eia* (1738 *EIa, eia*, leaf 862, column 1, line 80), as item 27.
    **Apply:** `Isa.52.1` la: `Eja, eja, indue tuam` → `Eia, eia, indue tuam`
29. **35:4** *festi nis* → *festinis*: 1738 breaks the word at a line's end with no hyphen (*animi feſti / nis:*, leaf 847,
   column 1, lines 53–54; seen by Claude at 2.5× and verse reader r6 at 3×); the printed text keeps the two pieces as
   printed. 1573 *feſtinis* (verse reader r6, `isa1-66-phase2/r6.md`). Applied by hand (2026-12-04).
    **Apply:** `Isa.35.4` la: `dicite animi festi nis:` → `dicite animi festinis:`
30. **32:20** *immitentes* → *immittentes*: 1738's misprint, a *t* dropped (leaf 845, column 1, line 78, as read in phase 1); 1573 *immittentes*
   in the verse and in its annotation (hOCR, verse reader r6). Applied by hand (2026-12-04).
    **Apply:** `Isa.32.20` la: `humorem, immitentes bovis` → `humorem, immittentes bovis`
31. **44:16** *incalvit*, *concalvi* → *incaluit*, *concalui*: the draft's u/v conversion took the perfect's vowel *u* for
   a consonant (1738 *incaluit*, *concalui*, as the printed text; verse reader r8). Applied by hand (2026-12-04).
    **Apply:** `Isa.44.16` la: `neque non incalvit, et euge, inquit, concalvi,` → `neque non incaluit, et euge, inquit, concalui,`

32. **49:7** *suis* → *sui*: 1738's misprint (*ſuis*, leaf 860, column 0, line 26, seen by Claude at 2× and verse reader
   r9); 1573 *sui* (canvas 510, column 0, seen by r9) and 1750 *ſui* (`sources/archive/1750/text.txt`, read by
   Claude). *sancti sui Israelitae vindex*: the genitive goes with *sancti*; *suis* makes no sense. Applied by hand
   (2026-12-04).
    **Apply:** `Isa.49.7` la: `sancti suis Israelitae vindex` → `sancti sui Israelitae vindex`

*Checked and needing no fix: 44:28 *quippe Hierosolymam* (1738, leaf 856, column 1, line 85, seen by verse reader r8),
where 1573 prints *quique* (canvas 508, seen by r8): 1750 prints *quippe* as 1738 (`sources/archive/1750/text.txt`,
read by Claude), so the draft keeps it under §5's rule.*

33. **The prophet's name** *Esajas* → *Esaias* (15 places): 1738 prints *Esaias*, *Esaiæ*, *Esaiam*, *Esaia* (`text/orig/ISA.usfm`), and
   the settled 2 Kings 19–20, which tell the same story, and the New Testament write *Ēsāiās*, *Ēsāiam*, *Ēsāiā* (the lexicon:
   *Ēsāiās*); the draft's conversion took the *i* between vowels for a consonant. (Claude, 2026-12-04, found on settling.)
    **Apply:** `Isa.1.1` la: `Esajae` → `Esaiae`
    **Apply:** `Isa.2.1` la: `Esajas` → `Esaias`
    **Apply:** `Isa.7.3` la: `Esaja` → `Esaia`
    **Apply:** `Isa.13.1` la: `Esajas` → `Esaias`
    **Apply:** `Isa.20.2` la: `Esajam` → `Esaiam`
    **Apply:** `Isa.20.3` la: `Esajas` → `Esaias`
    **Apply:** `Isa.37.2` la: `Esajam` → `Esaiam`
    **Apply:** `Isa.37.5` la: `Esajae` → `Esaiae`
    **Apply:** `Isa.37.6` la: `Esajas` → `Esaias`
    **Apply:** `Isa.37.21` la: `Esajas` → `Esaias`
    **Apply:** `Isa.38.1` la: `Esajas` → `Esaias`
    **Apply:** `Isa.38.4` la: `Esaja` → `Esaia`
    **Apply:** `Isa.38.21` la: `Esajas` → `Esaias`
    **Apply:** `Isa.39.3` la: `Esajas` → `Esaias`
    **Apply:** `Isa.39.5` la: `Esajas` → `Esaias`

34. **1:4** *deserverunt* → *deseruerunt*: the draft's u/v slip; 1738 prints *deseruerunt*, the perfect of *dēserō* ("they have
   forsaken"; the lexicon *dēseruērunt*, the settled text *dēseruērunt* 2×, never *-servērunt*). Found by proofreader p1;
   `BRIEF.md`'s remark that the draft's spelling was right was mistaken. (Claude, 2026-12-04.)
    **Apply:** `Isa.1.4` la: `deserverunt` → `deseruerunt`
35. **16:5** *jus que* → *jusque*: 1738 prints *ius que* apart (the printed text keeps it), 1573 *iusque* (hOCR, proofreader
   p1); the enclitic joined, as 51:9. (Claude, 2026-12-04.)
    **Apply:** `Isa.16.5` la: `jus que` → `jusque`

36. **22:24** *peluibus* → *pelvibus*: the draft's u/v slip; 1738 prints *peluibus*, from *pelvis* (the settled *pēlvis*,
   *pēlvēs*, never *pelu-*). Found by proofreader p2. (Claude, 2026-12-04.)
    **Apply:** `Isa.22.24` la: `peluibus` → `pelvibus`

37. **48:19** *tui alui progenies* → *alvi*: the genitive of *alvus* ("the offspring of thy womb", as *ab alvō* 46:3); 1738
   and 1573 (canvas 510) print *alui*, their u for v, which the draft kept, so the preview read *aluī* ("I nourished").
   Found by proofreader p3. (Claude, 2026-12-04.)
    **Apply:** `Isa.48.19` la: `tui alui progenies` → `tui alvi progenies`

## 5. Four words 1738 prints otherwise than 1573 (for Nathan: `isa1-66-edition.md`)

**Decision:** accept all (Nathan, 2026-12-04, "apply your recommendations"; recorded in `isa1-66-edition.md`)

The printed text keeps 1738's word either way. Recommended: the draft follows 1573 where 1750 agrees with it, as the
edition did for Job, Ezra, Nehemiah, Proverbs and Ecclesiastes. At 3:12, 19:4 and 49:23 1554 has 1573's word too
(MDZ bsb10196330, the search API's hits only, page images not seen; 47:9 not looked up in 1554), so 1738's readings
look like its printer's (or its editor's).

1. **3:12** *Mei populi magistratus infantes sunt* → *infames*: 1738 *in-/fantes* (leaf 821, column 1, lines 60–61);
   1573 *magiſtratus infames ſunt* (canvas 486, its verse 13, seen on a crop), 1750 *in-/fames*, Wikisource *infames*,
   1554 *infames* (canvas 422, search API). The Hebrew נֹגְשָׂיו מְעוֹלֵל has "children" (KJV "children are their
   oppressors"), which 1738's *infantes* matches; 1573, 1554 and 1750 all print *infames* ("disreputable"), so the
   recommendation follows them, but this one is a real choice of sense, not a look-alike slip.
    **Apply:** `Isa.3.12` la: `magistratus infantes sunt` → `magistratus infames sunt`
2. **19:4** *potestati duorum dominorum* → *durorum*: 1738 *duo-/rum* (leaf 835, column 0, lines 14–15); 1573
   *poteſtati durorum domi-/norum* (canvas 495, hOCR), 1750 *duro-/rum*, 1554 *durorum* (canvas 428, search API); KJV
   "a cruel lord", and *ferusque rex* follows.
    **Apply:** `Isa.19.4` la: `potestati duorum dominorum` → `potestati durorum dominorum`
3. **47:9** *Atque evenient tibi* → *Atqui*: 1738 *Atque eue-* (leaf 858, column 1, line 76); 1573 *Atqui euenient
   tibi hæc duo* (canvas 509, hOCR), 1750 *Atqui eue-/nient*. The adversative answers 47:8's boast (*quae vidua
   sessura non sis*), as *Atqui eveniet* opens 47:11.
    **Apply:** `Isa.47.9` la: `Atque evenient tibi` → `Atqui evenient tibi`
4. **49:23** *te dimisso ad terram vultu* → *demisso*: 1738 *te di-/misso* (leaf 860, column 1, lines 90–91); 1573 *te
   demiſſo ad terram vul-/tu* (canvas 511, hOCR), 1750 *te de-/miffo*, 1554 *te demiſſo* (canvas 441, search API);
   *demisso vultu*, "with face cast down" (KJV "with their face toward the earth").
    **Apply:** `Isa.49.23` la: `te dimisso ad terram` → `te demisso ad terram`

## 6. A spelling the sense needs

**Decision:** accept (Nathan, 2026-12-04, "changing spelling where it makes a word sense fit the context better"; recorded in `isa1-66-edition.md`)

1. **58:4** *ad pugnis impie cedendum* → *caedendum*: "to strike with the fists" is *caedō* (the lexicon: *caedendum*
   ← *caedō*; *cēdendum* ← *cēdō*, "yield"). 1738 prints *ceden-/dum* (leaf 866, column 1, lines 90–91) and 1573
   *cedendum* (canvas 514, hOCR): the period's *ce-* for *cae-*, which the edition writes *cæ-* (the settled *cædem* 19,
   *cæde* 15). A word rule would also catch a true *cēdendum*, so the change is made here, for this verse only (verse
   reader r10's call).
    **Apply:** `Isa.58.4` la: `impie cedendum.` → `impie caedendum.`

## 7. A name brought to the settled form

**Decision:** accept (Nathan, 2026-12-04, "apply your recommendations"; recorded in `isa1-66-edition.md`)

1. **37:38** *Esaradon* → *Esaraddon*: 1738 prints *Esaradon* here (`text/orig/ISA.usfm`) and 1573 *Eſaradon* (canvas 504,
   hOCR), but both print *Esaraddon* in 2 Kings 19:37, the same sentence, which the settled text writes *Ēsaraddōn*.
   Castellio's own inconsistency between the two books; the edition gives a name one form (PLAN.md, phase 2: names
   brought to the settled form). The printed text keeps *Esaradon*. (Claude, 2026-12-04, found on settling.)
    **Apply:** `Isa.37.38` la: `Esaradon` → `Esaraddon`
2. **7:1, 7:4, 7:8, 8:6, 9:11** *Phacea*, *Rasin-* → *Phaca*, *Razin-*: 1738 prints *Phacea* and *Rasin*, *Rasine*, *Rasinis*
   (`text/orig/ISA.usfm`); 2 Kings 16:5, the same sentence as Isa 7:1, and 15:37 have the settled *Razīn*, *Razīnem*,
   *Phaca*, *Phacam* (1738 *Phaca* there too). Found by proofreader p1. (Claude, 2026-12-04.)
    **Apply:** `Isa.7.1` la: `Rasin` → `Razin`
    **Apply:** `Isa.7.1` la: `Phacea` → `Phaca`
    **Apply:** `Isa.7.4` la: `Rasinis` → `Razinis`
    **Apply:** `Isa.7.8` la: `Rasin` → `Razin`
    **Apply:** `Isa.8.6` la: `Rasine` → `Razine`
    **Apply:** `Isa.9.11` la: `Rasinis` → `Razinis`
3. **20:1** *Asotum* → *Azotum*, *Thartan* → *Tartan*: 1738 prints *Thartan* and *Asotum* here; the settled text has *Azōtum*
   (2×) and, at 2 Kgs 18:17, *Tartānem* (1738 *Tartanem*), the same officer. Found by proofreader p2. (Claude, 2026-12-04.)
    **Apply:** `Isa.20.1` la: `Asotum` → `Azotum`
    **Apply:** `Isa.20.1` la: `Thartan` → `Tartan`
4. **37:12** *Haranem* → *Charram*, **37:38** *Nesrochi* → *Nisrochi*: chapters 36–39 repeat 2 Kings 18–20, whose settled
   text has *Charram* (2 Kgs 19:12; the city also *Charram* in Genesis, where *Harān* is Abram's brother) and
   *Nisrōchī* (19:37); the Hebrew has the same names in both books. 39:1 *Merōdacus* is left (the Hebrew of Isaiah has
   Merodach, of Kings Berodach). Found by proofreader p3. (Claude, 2026-12-04.)
    **Apply:** `Isa.37.12` la: `Haranem` → `Charram`
    **Apply:** `Isa.37.38` la: `Nesrochi` → `Nisrochi`
