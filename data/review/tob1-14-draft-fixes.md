# Tobit 1–14: fixes to the draft (phase 2)

*2026-12-09.* Fixes to `text/draft/TOB.usfm` before the verse readers start. Applied with `python -m pipeline review apply
data/review/tob1-14-draft-fixes.md --write`. The printed text (`text/orig/TOB.usfm`) keeps everything as 1738 prints it.

## 1. Castellio's marks dropped, their words kept (160 lines)

**Decision:** accept (Nathan, 2026-12-09: "Drop marks, one note"; HUMAN.md decision 92)

The *G.*, *L.* and *H.* marks bracket the passages Castellio took from the Greek or the Latin beside his Hebrew-based text
(`tob1-14-transcription.md` item 6). As Esther's and Proverbs' §2, the marks go and the words stay; unlike them, no note
per passage: one note at the head of the book explains them (to be written with the notes). 11:24's *I.* is the misprinted
*L.* (transcription, checked on the page). Two marks are printed against the next word (*L.quibus*, *L.atque*).

    **Apply:** `Tob.1.6` la: `L. eumque a pueris` → `eumque a pueris`
    **Apply:** `Tob.1.6` la: `peccato abstinere docui. H.` → `peccato abstinere docui.`
    **Apply:** `Tob.1.8` la: `L. mihique quolibet eundi,` → `mihique quolibet eundi,`
    **Apply:** `Tob.1.9` la: `H. Deposui autem apud` → `Deposui autem apud`
    **Apply:** `Tob.1.9` la: `L. quem inter multos` → `quem inter multos`
    **Apply:** `Tob.1.9` la: `G. qui in Mediae` → `qui in Mediae`
    **Apply:** `Tob.1.9` la: `H. argenti talenta decem,` → `argenti talenta decem,`
    **Apply:** `Tob.2.1` la: `G. religiosos, H. ad` → `religiosos, H. ad`
    **Apply:** `Tob.2.1` la: `H. ad epulandum,` → `ad epulandum,`
    **Apply:** `Tob.2.11` la: `G. calidum, H. quas` → `calidum, H. quas`
    **Apply:** `Tob.2.11` la: `H. quas mihi in` → `quas mihi in`
    **Apply:** `Tob.2.13` la: `L. Haec autem adversa` → `Haec autem adversa`
    **Apply:** `Tob.2.17` la: `H. Et per id` → `Et per id`
    **Apply:** `Tob.2.21` la: `mortalibus nota turpitudo? L.` → `mortalibus nota turpitudo?`
    **Apply:** `Tob.2.22` la: `probris me incessebat. H.` → `probris me incessebat.`
    **Apply:** `Tob.3.9` la: `L. quum triduo precibus` → `quum triduo precibus`
    **Apply:** `Tob.3.9` la: `H. apud Jovam tristi` → `apud Jovam tristi`
    **Apply:** `Tob.3.16` la: `laetitiam abunde adfers. H.` → `laetitiam abunde adfers.`
    **Apply:** `Tob.4.4` la: `L. audi, fili mi,` → `audi, fili mi,`
    **Apply:** `Tob.4.4` la: `H. Quum mortuus fuero:` → `Quum mortuus fuero:`
    **Apply:** `Tob.4.8` la: `G. ac per omnem` → `ac per omnem`
    **Apply:** `Tob.4.9` la: `H. et quantumcumque tibi` → `et quantumcumque tibi`
    **Apply:** `Tob.4.11` la: `G. nec sinit immergi` → `nec sinit immergi`
    **Apply:** `Tob.4.12` la: `H. ac quisquis beneficentiam` → `ac quisquis beneficentiam`
    **Apply:** `Tob.4.13` la: `L. neve committito, ut` → `neve committito, ut`
    **Apply:** `Tob.4.13` la: `H. et uxorem ducito` → `et uxorem ducito`
    **Apply:** `Tob.4.14` la: `G. eorumque posteri terram` → `eorumque posteri terram`
    **Apply:** `Tob.4.16` la: `L. Superbiam numquam in` → `Superbiam numquam in`
    **Apply:** `Tob.4.16` la: `G. nam perniciosissima est` → `nam perniciosissima est`
    **Apply:** `Tob.4.16` la: `famis mater immanitas. H.` → `famis mater immanitas.`
    **Apply:** `Tob.4.19` la: `G. neve improbis dato.` → `neve improbis dato.`
    **Apply:** `Tob.4.19` la: `neve improbis dato. H.` → `neve improbis dato.`
    **Apply:** `Tob.4.23` la: `L. quam, te puero,` → `quam, te puero,`
    **Apply:** `Tob.4.23` la: `H. ea est decem` → `ea est decem`
    **Apply:** `Tob.4.24` la: `L. Quaere, qua ratione` → `Quaere, qua ratione`
    **Apply:** `Tob.4.24` la: `H. nam incertum est,` → `nam incertum est,`
    **Apply:** `Tob.4.24` la: `G. neve hoc te` → `neve hoc te`
    **Apply:** `Tob.4.24` la: `quod pauperes sumus. H.` → `quod pauperes sumus.`
    **Apply:** `Tob.4.25` la: `G. illiusque voluntati obsecutus` → `illiusque voluntati obsecutus`
    **Apply:** `Tob.4.25` la: `H. magnas ab eo` → `magnas ab eo`
    **Apply:** `Tob.5.6` la: `L. juvenem elegantem, accinctum` → `juvenem elegantem, accinctum`
    **Apply:** `Tob.5.6` la: `H. Raphaelem Jovae angelum,` → `Raphaelem Jovae angelum,`
    **Apply:** `Tob.5.7` la: `G. aut loca illa` → `aut loca illa`
    **Apply:** `Tob.5.8` la: `H. inquit angelus: equidem` → `inquit angelus: equidem`
    **Apply:** `Tob.5.12` la: `L. admiratus, H. voca` → `admiratus, H. voca`
    **Apply:** `Tob.5.12` la: `H. voca eum ad` → `voca eum ad`
    **Apply:** `Tob.5.15` la: `L. bono animo es.` → `bono animo es.`
    **Apply:** `Tob.5.15` la: `H. Qui tibi oculorum` → `Qui tibi oculorum`
    **Apply:** `Tob.5.16` la: `L. ad Gabelem H.` → `ad Gabelem H.`
    **Apply:** `Tob.5.16` la: `H. proficisci: possisne cum` → `proficisci: possisne cum`
    **Apply:** `Tob.5.16` la: `L. ubi redieris, H.` → `ubi redieris, H.`
    **Apply:** `Tob.5.16` la: `H. mercedem solvam.` → `mercedem solvam.`
    **Apply:** `Tob.5.21` la: `L. ne te sollicitum` → `ne te sollicitum`
    **Apply:** `Tob.5.21` la: `H. ego sum Azarias` → `ego sum Azarias`
    **Apply:** `Tob.5.30` la: `G. comitante cane adolescentis,` → `comitante cane adolescentis,`
    **Apply:** `Tob.5.30` la: `H. coepit illius plorare` → `coepit illius plorare`
    **Apply:** `Tob.5.32` la: `G. Nam quantum nobis` → `Nam quantum nobis`
    **Apply:** `Tob.5.32` la: `in divitiis deputassemus. H.` → `in divitiis deputassemus.`
    **Apply:** `Tob.6.2` la: `L. immanis, H. de` → `immanis, H. de`
    **Apply:** `Tob.6.2` la: `H. de flumine ad` → `de flumine ad`
    **Apply:** `Tob.6.3` la: `L. perterritus H. puer` → `perterritus H. puer`
    **Apply:** `Tob.6.3` la: `H. puer exclamare L.` → `puer exclamare L.`
    **Apply:** `Tob.6.3` la: `L. voce magna: invadit` → `voce magna: invadit`
    **Apply:** `Tob.6.3` la: `invadit me, domine. H.` → `invadit me, domine.`
    **Apply:** `Tob.6.4` la: `L. branchiis, et ad` → `branchiis, et ad`
    **Apply:** `Tob.6.4` la: `H. et noli eum` → `et noli eum`
    **Apply:** `Tob.6.4` la: `G. et in terram` → `et in terram`
    **Apply:** `Tob.6.4` la: `L. ante pedes palpitantem,` → `ante pedes palpitantem,`
    **Apply:** `Tob.6.4` la: `ante pedes palpitantem, H.` → `ante pedes palpitantem,`
    **Apply:** `Tob.6.6` la: `L. Cetera saliverunt, quae` → `Cetera saliverunt, quae`
    **Apply:** `Tob.6.6` la: `in Mediam pervenissent. H.` → `in Mediam pervenissent.`
    **Apply:** `Tob.6.11` la: `G. tuus cognatus, H.` → `tuus cognatus, H.`
    **Apply:** `Tob.6.11` la: `H. qui filiam habet` → `qui filiam habet`
    **Apply:** `Tob.6.12` la: `G. nam tibi debetur` → `nam tibi debetur`
    **Apply:** `Tob.6.12` la: `H. Est bonae indolis,` → `Est bonae indolis,`
    **Apply:** `Tob.6.13` la: `G. nisi velit capitale` → `nisi velit capitale`
    **Apply:** `Tob.6.13` la: `H. Nos eam ducemus` → `Nos eam ducemus`
    **Apply:** `Tob.6.14` la: `G. qui eam amans,` → `qui eam amans,`
    **Apply:** `Tob.6.14` la: `cum ea congrediuntur. H.` → `cum ea congrediuntur.`
    **Apply:** `Tob.6.16` la: `L. attende et ostendam` → `attende et ostendam`
    **Apply:** `Tob.6.16` la: `potestatem habet daemon. H.` → `potestatem habet daemon.`
    **Apply:** `Tob.6.20` la: `H. sumito cor piscis,` → `sumito cor piscis,`
    **Apply:** `Tob.6.22` la: `L. liberorum amore magis,` → `liberorum amore magis,`
    **Apply:** `Tob.6.22` la: `H. ex qua liberos` → `ex qua liberos`
    **Apply:** `Tob.7.5` la: `L. quum ille multa` → `quum ille multa`
    **Apply:** `Tob.7.5` la: `H. Tobias ita dixit:` → `Tobias ita dixit:`
    **Apply:** `Tob.7.7` la: `G. Sed postquam audivit,` → `Sed postquam audivit,`
    **Apply:** `Tob.7.7` la: `flevit prae dolore. H.` → `flevit prae dolore.`
    **Apply:** `Tob.7.14` la: `H. scio, inquit Tobiae,` → `scio, inquit Tobiae,`
    **Apply:** `Tob.7.20` la: `G. alterum H. cubiculum` → `alterum H. cubiculum`
    **Apply:** `Tob.7.20` la: `H. cubiculum paret, in` → `cubiculum paret, in`
    **Apply:** `Tob.8.2` la: `L. e pera H.` → `e pera H.`
    **Apply:** `Tob.8.2` la: `H. cor piscis, eoque` → `cor piscis, eoque`
    **Apply:** `Tob.8.6` la: `precari obnixe coeperunt.) H.` → `precari obnixe coeperunt.)`
    **Apply:** `Tob.8.8` la: `G. ex quibus hominum` → `ex quibus hominum`
    **Apply:** `Tob.8.9` la: `H. perspectum, Jova, cognitumque` → `perspectum, Jova, cognitumque`
    **Apply:** `Tob.8.10` la: `G. ut consenescamus, H.` → `ut consenescamus, H.`
    **Apply:** `Tob.8.10` la: `H. et filiis fortunato,` → `et filiis fortunato,`
    **Apply:** `Tob.8.17` la: `G. Celebrandus es Deus` → `Celebrandus es Deus`
    **Apply:** `Tob.8.19` la: `L. repuleris a nobis` → `repuleris a nobis`
    **Apply:** `Tob.8.20` la: `G. Utere, Jova, ea` → `Utere, Jova, ea`
    **Apply:** `Tob.8.20` la: `orbe esse Deum. H.` → `orbe esse Deum.`
    **Apply:** `Tob.9.2` la: `L. attende verbis meis,` → `attende verbis meis,`
    **Apply:** `Tob.9.3` la: `H. adsume hinc quatuor` → `adsume hinc quatuor`
    **Apply:** `Tob.9.10` la: `L. nam viri optimi,` → `nam viri optimi,`
    **Apply:** `Tob.9.12` la: `G. suaeque, uxori fausta` → `suaeque, uxori fausta`
    **Apply:** `Tob.10.2` la: `G. Et Tobaeus, exacta` → `Et Tobaeus, exacta`
    **Apply:** `Tob.10.2` la: `L. Tobia moram nuptiarum` → `Tobia moram nuptiarum`
    **Apply:** `Tob.10.5` la: `L. senectutis nostrae baculum,` → `senectutis nostrae baculum,`
    **Apply:** `Tob.10.5` la: `debuimus amandare te. H.` → `debuimus amandare te.`
    **Apply:** `Tob.10.15` la: `G. qui nunc tui` → `qui nunc tui`
    **Apply:** `Tob.10.15` la: `H. magno in honore` → `magno in honore`
    **Apply:** `Tob.10.15` la: `L. maritum diligito, familiam` → `maritum diligito, familiam`
    **Apply:** `Tob.10.15` la: `teipsam inculpatam praestato, H.` → `teipsam inculpatam praestato,`
    **Apply:** `Tob.10.17` la: `G. Tobiam sic adloquens:` → `Tobiam sic adloquens:`
    **Apply:** `Tob.10.19` la: `ite sane incolumes. H.` → `ite sane incolumes.`
    **Apply:** `Tob.11.2` la: `L. undecimo die H.` → `undecimo die H.`
    **Apply:** `Tob.11.2` la: `H. pervenit: sic eum` → `pervenit: sic eum`
    **Apply:** `Tob.11.5` la: `G. subsequente cane H.` → `subsequente cane H.`
    **Apply:** `Tob.11.5` la: `H. irent: monuit Raphael` → `irent: monuit Raphael`
    **Apply:** `Tob.11.9` la: `L. Quocirca tu, quum` → `Quocirca tu, quum`
    **Apply:** `Tob.11.11` la: `te laetus videbit. H.` → `te laetus videbit.`
    **Apply:** `Tob.11.14` la: `L. praecurrit canis, qui` → `praecurrit canis, qui`
    **Apply:** `Tob.11.14` la: `cauda laetus blandiebatur. H.` → `cauda laetus blandiebatur.`
    **Apply:** `Tob.11.18` la: `G. bono es animo` → `bono es animo`
    **Apply:** `Tob.11.19` la: `L. Deinde exspectata dimidia` → `Deinde exspectata dimidia`
    **Apply:** `Tob.11.19` la: `Tobias prehensas revulsit.) H.` → `Tobias prehensas revulsit.)`
    **Apply:** `Tob.11.24` la: `I. post septem dies` → `post septem dies`
    **Apply:** `Tob.11.24` la: `H. progressi, magnopere cum` → `progressi, magnopere cum`
    **Apply:** `Tob.11.27` la: `G. L. Tum Achior et` → `Tum Achior et`
    **Apply:** `Tob.11.28` la: `H. suntque Tobiae, et` → `suntque Tobiae, et`
    **Apply:** `Tob.12.3` la: `L. eamque mihi conciliavit,` → `eamque mihi conciliavit,`
    **Apply:** `Tob.12.3` la: `piscis faucibus eripuit. H.` → `piscis faucibus eripuit.`
    **Apply:** `Tob.12.6` la: `G. sevocatis illis duobus,` → `sevocatis illis duobus,`
    **Apply:** `Tob.12.6` la: `H. Tobaeum et ejus` → `Tobaeum et ejus`
    **Apply:** `Tob.12.8` la: `H. Nam plus apud` → `Nam plus apud`
    **Apply:** `Tob.12.8` la: `G. L. et omne peccatum` → `et omne peccatum`
    **Apply:** `Tob.12.11` la: `G. Dixi autem arcana` → `Dixi autem arcana`
    **Apply:** `Tob.12.11` la: `opera patefacere, gloriosum. H.` → `opera patefacere, gloriosum.`
    **Apply:** `Tob.12.14` la: `G. septem H. principibus,` → `septem H. principibus,`
    **Apply:** `Tob.12.14` la: `H. principibus, qui ad` → `principibus, qui ad`
    **Apply:** `Tob.12.14` la: `G. sanctorumque preces deferunt.` → `sanctorumque preces deferunt.`
    **Apply:** `Tob.12.14` la: `sanctorumque preces deferunt. H.` → `sanctorumque preces deferunt.`
    **Apply:** `Tob.12.17` la: `G. Non enim mea` → `Non enim mea`
    **Apply:** `Tob.12.17` la: `Dei vestri voluntate. H.` → `Dei vestri voluntate.`
    **Apply:** `Tob.12.19` la: `L. Nam equidem cibo` → `Nam equidem cibo`
    **Apply:** `Tob.12.19` la: `adspectum non cadente. H.` → `adspectum non cadente.`
    **Apply:** `Tob.12.23` la: `G. L. Tum illi per` → `Tum illi per`
    **Apply:** `Tob.12.24` la: `angelus adparuisset, praedicaverunt. H.` → `angelus adparuisset, praedicaverunt.`
    **Apply:** `Tob.13.2` la: `G. cujus manum qui` → `cujus manum qui`
    **Apply:** `Tob.13.2` la: `effugiat nemo est, H.` → `effugiat nemo est,`
    **Apply:** `Tob.1.9` la: `decem, L.quibus me rex` → `decem, quibus me rex`
    **Apply:** `Tob.8.24` la: `possidebis, L.atque ejus rei` → `possidebis, atque ejus rei`

Seven more, printed against punctuation (found after the first pass was applied):

    **Apply:** `Tob.1.9` la: `rex donaverat.H.` → `rex donaverat.`
    **Apply:** `Tob.3.13` la: `contaminasse.L. Numquam` → `contaminasse. Numquam`
    **Apply:** `Tob.6.19` la: `introjeris, (L. per tres` → `introjeris, (per tres`
    **Apply:** `Tob.7.10` la: `Raguel. (L. territus est` → `Raguel. (territus est`
    **Apply:** `Tob.8.4` la: `oremus (L. hodie, cras` → `oremus (hodie, cras`
    **Apply:** `Tob.11.16` la: `accurrit, (L. quem pater` → `accurrit, (quem pater`
    **Apply:** `Tob.12.7` la: `(G. Regis arcana` → `(Regis arcana`

## 2. Castellio's remark at 13:6 moved to a note

**Decision:** accept (Nathan, 2026-12-09: "Move it to a note"; HUMAN.md decision 92)

The parenthesis *(Hactenus ex hebræo. Quæ sequuntur præterea, habentur in Græca lingua et partim in Latina.)* comes out
of the verse; the notes give his words at 13:6.

    **Apply:** `Tob.13.6` la: `amen. (Hactenus ex hebraeo. Quae sequuntur praeterea, habentur in Graeca lingua et partim in Latina.)` → `amen.`

## 3. Printing slips read as the words meant

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-09)

- 1:0 *fuisser* (leaf 571, row 11, read on the page by reader 01): *fuisset*, as the sense (*quum … fuisset*).
- 14:6 *pacatiorcs* (leaf 585, row 1462, the c seen on the page by Claude): *pacatiores*, as 1750 and Wikisource.

    **Apply:** `Tob.1.0` la: `ex incolis fuisser oppidi` → `ex incolis fuisset oppidi`
    **Apply:** `Tob.14.6` la: `aliquamdiu pacatiorcs.` → `aliquamdiu pacatiores.`

Left to the verse readers, with the evidence in the readers' notes: 5 *redite alui* (*salui* in the other witnesses),
*Mathanem* (*Nathanem*), *venirent*, *si salveo*; 12:6 *ejus* (1738 elsewhere *eius*: the draft's j makes it moot).

## 4. Three more slips, from verse reader r1

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-09; r1's evidence in `tob1-14-phase2/r1.md`)

- 1:0 *cu / jusdam*, split at a line end with no hyphen (leaf 571, rows 11–12): *cujusdam*.
- 5:23 *Mathanem*: *Nathanem*, as 1750 and Wikisource (the Greek Ἰωνάθαν).
- 5:24 *redite alui*: *salvi*, as 1750 *salui* and Wikisource *salvi* (*salvī redīte*).

    **Apply:** `Tob.1.0` la: `oppidi cu jusdam` → `oppidi cujusdam`
    **Apply:** `Tob.5.23` la: `et Mathanem duos` → `et Nathanem duos`
    **Apply:** `Tob.5.24` la: `et redite alui,` → `et redite salvi,`

## 5. Names brought to one form (decision 88)

**Decision:** accept (Claude, 2026-12-09, decision 88: one form per name)

- 1:30, 1:31 *Esarhaddon*: the settled *Ēsaraddōn* (2 Kings 19:37, Isaiah 37:38; Ezra 4:2 *Ēsaraddōnis*).

    **Apply:** `Tob.1.30` la: `successit Esarhaddon ejus` → `successit Esaraddon ejus`
    **Apply:** `Tob.1.31` la: `Is Esarhaddon Aquicarem` → `Is Esaraddon Aquicarem`

## 6. Two slips, from verse reader r3

**Decision:** accept (Claude, under the standing rule of decision 30, 2026-12-09; r3's evidence in `tob1-14-phase2/r3.md`)

- 13:5 *beneficientia*: *beneficentia*, as Wikisource and as the same verse spells it twice.
- 14:15 *indutus* (as the page prints it, reader 08): *inductus*, as Wikisource and the sense (*laqueum … in quem inductus fuerat*,
  the snare he had been led into).

    **Apply:** `Tob.13.5` la: `utimini multa beneficientia,` → `utimini multa beneficentia,`
    **Apply:** `Tob.14.15` la: `in quem indutus fuerat.` → `in quem inductus fuerat.`
