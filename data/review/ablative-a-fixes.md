# The final *-a*: ablatives written short, and other cases written long

Proposed 2026-12-09, from Nathan's spot check of Ezekiel 9:1 (*magna vōce*). The macronizer leaves a word in *-a*
short unless a verse's call marks it, and the verse-by-verse calls missed some ablatives: mostly ablative
absolutes (*āmissa spē*), adjectives beside a third-declension noun (*magna vōce*) and *ea* after *ex*. Ezekiel has
most of them.

How they were found: a script listed every word in `text/*.usfm` ending in short *-a* whose *-ā* form the lexicon
(`python -m pipeline latin macron`) gives as a feminine ablative singular, standing within three words (no stop,
colon, semicolon, question mark or quotation mark between) of a word the lexicon gives only as an ablative singular,
or straight after an ablative-only preposition: 581 places, every one read in context. A second pass looked for *eadem*
before an ablative noun; a third for the reverse, a word in *-ā* beside a noun that can only be nominative or
accusative (20 places, read); a fourth for *eadem*, *ea*, the possessives and a few adjectives in *-a* beside a word in *-ā* (48 places, read). Section 2 holds the reverse errors found by both. The search only sees pairs where
the lexicon knows both words; a pair it doesn't know, or an agreement more than three words away, can still hide one.

Each item is one word (or two agreeing words) in one verse; `python -m pipeline review check` passes on all.

## 1. Ablatives written short (44)

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

1. *opera* → *operā*: *ut tuā causā atque operā meæ ūtilitātī salūtīque cōnsulātur*, "by your help", beside *tuā causā*; the clause is impersonal and has no nominative for *opera*.
   **Apply:** `Gen.12.13` la: `atque opera meæ` → `atque operā meæ`
2. *mea* → *meā*: *vēscere ferīnā meā*, *vēscor* with the ablative.
   **Apply:** `Gen.27.19` la: `ferīnā mea,` → `ferīnā meā,`
3. *eadem* → *eādem*: *eādem mēcum mātre nātī*, "born of the same mother as I".
   **Apply:** `Judg.8.19` la: `eadem mēcum mātre` → `eādem mēcum mātre`
4. *eadem* → *eādem*: *Gērsōniōrum eādem ratiōne recēnsītōrum summa*, "counted in the same way".
   **Apply:** `Num.4.38` la: `eadem ratiōne recēnsītōrum` → `eādem ratiōne recēnsītōrum`
5. *eadem* → *eādem*: *eādem cāritāte præditī*, *præditus* with the ablative.
   **Apply:** `Phil.2.2` la: `eadem cāritāte` → `eādem cāritāte`
6. *eadem* → *eādem*: *vōs quoque eādem mente armāminī*, "arm yourselves with the same mind".
   **Apply:** `1Pet.4.1` la: `eadem mente` → `eādem mente`
7. *mea* → *meā*: *Salūtātiō meā Paulī manū*, "with my own hand"; Galatians 6:11 and Philemon 19 already have *meā manū*.
   **Apply:** `1Cor.16.21` la: `mea Paulī manū` → `meā Paulī manū`
8. *mea* → *meā*: *Salūtātiō meā manū Paulī*.
   **Apply:** `2Thess.3.17` la: `mea manū` → `meā manū`
9. *mea* → *meā*: *Salūtātiō meā manū Paulī*.
   **Apply:** `Col.4.18` la: `mea manū` → `meā manū`
10. *tua* → *tuā*: *Mulier, solūta es ab īnfirmitāte tuā*.
   **Apply:** `Luke.13.12` la: `īnfirmitāte tua.` → `īnfirmitāte tuā.`
11. *ista* → *istā*: *Deī dictum istā, quam trādidistis, īnstitūtiōne rescindentēs*, agreeing with *īnstitūtiōne*.
   **Apply:** `Mark.7.13` la: `ista, quam trādidistis, īnstitūtiōne` → `istā, quam trādidistis, īnstitūtiōne`
12. *tua* → *tuā*: *ex tuā, ō rēx, manū*.
   **Apply:** `Dan.3.17` la: `ex tua, ō rēx,` → `ex tuā, ō rēx,`
13. *ea* → *eā*: *Erant autem eōrum faciēs eā figūrā, ut…*, ablative of description ("of such a form that").
   **Apply:** `Ezek.1.10` la: `ea figūrā, ut illa` → `eā figūrā, ut illa`
14. *ea* → *eā* (twice) and *eadem* → *eādem*: *eā figūrā atque opere, ut speciem referrent chrȳsolithī, eādem eārum quattuor figūrā, eā fōrmā atque opere*, the same ablatives of description as 1:10.
   **Apply:** `Ezek.1.16` la: `ea figūrā atque opere` → `eā figūrā atque opere`
   **Apply:** `Ezek.1.16` la: `eadem eārum quattuor figūrā, ea fōrmā` → `eādem eārum quattuor figūrā, eā fōrmā`
15. *trutina* → *trutinā*: *ac sūmptā trutinā partītus pilōs*, an ablative absolute; *sūmptā* is already long.
   **Apply:** `Ezek.5.1` la: `sūmptā trutina` → `sūmptā trutinā`
16. *magna* → *magnā*: *magnā vōce clāmāns dīxit* (Nathan's spot check).
   **Apply:** `Ezek.9.1` la: `magna vōce clāmāns dīxit` → `magnā vōce clāmāns dīxit`
17. *immissa* → *immissā*: *immissā manū suā inter cherūbōs*, an ablative absolute.
   **Apply:** `Ezek.10.7` la: `immissa manū` → `immissā manū`
18. *eadem* → *eādem*: *eādem faciērum effigiē*.
   **Apply:** `Ezek.10.22` la: `eadem faciērum` → `eādem faciērum`
19. *ista* → *istā*: *in istā urbe*.
   **Apply:** `Ezek.11.6` la: `in ista urbe` → `in istā urbe`
20. *ea* → *eā*: *vōs autem ego ex eā ēdūcam* (out of the city).
   **Apply:** `Ezek.11.7` la: `ex ea ēdūcam` → `ex eā ēdūcam`
21. *magna* → *magnā*: *magnā vōce clāmāns dīxī*.
   **Apply:** `Ezek.11.13` la: `magna vōce clāmāns dīxī` → `magnā vōce clāmāns dīxī`
22. *ea* → *eā*: *tollent ex eā omnia ejus scelera* (from the land).
   **Apply:** `Ezek.11.18` la: `ex ea omnia` → `ex eā omnia`
23. *ea* → *eā*: *hominēs ex eā bēstiāsque exscindam*.
   **Apply:** `Ezek.14.13` la: `ex ea bēstiāsque` → `ex eā bēstiāsque`
24. *ea* → *eā*: *exscindam ex eā tum hominēs tum bēstiās*.
   **Apply:** `Ezek.14.17` la: `ex ea tum hominēs` → `ex eā tum hominēs`
25. *ea* → *eā*: *hominēs bēstiāsque ex eā exstirpandō*.
   **Apply:** `Ezek.14.19` la: `ex ea exstirpandō` → `ex eā exstirpandō`
26. *ea* → *eā*: *hominum pecorumque ex eā exstirpandōrum grātiā*.
   **Apply:** `Ezek.14.21` la: `ex ea exstirpandōrum` → `ex eā exstirpandōrum`
27. *tua* → *tuā*: *frēta tuā pulchritūdine*, *frētus* with the ablative.
   **Apply:** `Ezek.16.15` la: `frēta tua` → `frēta tuā`
28. *tua* → *tuā*: *eōsque luxuriā tuā condūcis*.
   **Apply:** `Ezek.16.33` la: `luxuriā tua` → `luxuriā tuā`
29. *tua ista* → *tuā istā*: *sitque in tē, tuā istā libīdine, contrā mulierum cōnsuētūdinem*, agreeing with *libīdine*.
   **Apply:** `Ezek.16.34` la: `tua ista libīdine` → `tuā istā libīdine`
30. *sublāta mea* → *sublātā meā*: *sublātāque meā in tē obtrectātiōne, quiēscam*, an ablative absolute.
   **Apply:** `Ezek.16.42` la: `sublātaque mea` → `sublātāque meā`
31. *ea* → *eā*: *ut ab eā… inrigārētur* (watered from it).
   **Apply:** `Ezek.17.7` la: `ab ea per` → `ab eā per`
32. *magna* → *magnā*: *Nec magnā sānē manū multīsque cōpiīs ūtētur*, parallel to *multīs cōpiīs*.
   **Apply:** `Ezek.17.9` la: `magna sānē manū` → `magnā sānē manū`
33. *perpēnsa* → *perpēnsā*: *quodque, perpēnsā rē, ab omnibus… peccātīs recesserit*, an ablative absolute.
   **Apply:** `Ezek.18.28` la: `perpēnsa rē` → `perpēnsā rē`
34. *āmissa* → *āmissā*: *At illa, vidēns, āmissā spē, frūstrā sē exspectāre*, an ablative absolute.
   **Apply:** `Ezek.19.5` la: `āmissa spē` → `āmissā spē`
35. *cūra* → *cūrā*: *fervefac jūs ejus, / et cūrā, ut in eā coquantur ejus artūs*, the imperative of *cūrō*, beside *fervefac*.
   **Apply:** `Ezek.24.5` la: `et cūra, ut` → `et cūrā, ut`
36. *ista* → *istā*: *ab istā impūritāte*.
   **Apply:** `Ezek.24.13` la: `ab ista impūritāte` → `ab istā impūritāte`
37. *īrāta* → *īrātā*: *iīsque īrātā animadversiōne tantās inrogābō pœnās*.
   **Apply:** `Ezek.25.17` la: `īrāta animadversiōne` → `īrātā animadversiōne`
38. *porta* → *portā*: *Erant autem illæ in portā cellæ versus orientem*, place where.
   **Apply:** `Ezek.40.10` la: `in porta cellæ` → `in portā cellæ`
39. *pluvia* → *pluviā*: *quod eās ā pluviā et ārdōribus prōtegeret*.
   **Apply:** `Ezek.40.43` la: `ā pluvia` → `ā pluviā`
40. *eadem* → *eādem*: *et ante ea iter, eādem fōrmā, quā erant cēnācula*.
   **Apply:** `Ezek.42.11` la: `eadem fōrmā` → `eādem fōrmā`
41. *eadem* → *eādem*: *eādem et longitūdine et lātitūdine*, the same verse.
   **Apply:** `Ezek.42.11` la: `eadem et longitūdine` → `eādem et longitūdine`
42. *ultima* → *ultimā*: *in cēnāculōrum ultimā parte*.
   **Apply:** `Ezek.46.19` la: `ultima parte` → `ultimā parte`

43. *eadem* → *eādem*: *ambās ex eādem terrā profectās*.
   **Apply:** `Ezek.21.19` la: `ex eadem terrā` → `ex eādem terrā`
44. *vestra* → *vestrā*: *atquī ego in vestrā præsentiā exāmināns*, *in* with the ablative, agreeing with *præsentiā*.
   **Apply:** `Luke.23.14` la: `in vestra præsentiā` → `in vestrā præsentiā`

## 2. Not ablatives, written long (8)

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

45. *dīversā* → *dīversa*: *Fēcitque Deus dīversa genera terrestrium ferārum*, the object, neuter plural with *genera*.
   **Apply:** `Gen.1.25` la: `dīversā genera` → `dīversa genera`
46. *pūblicā* → *pūblica*: *Hæc vōbīs dīcit ūniversa Jōvāna rēs pūblica*, the subject of *dīcit*.
   **Apply:** `Josh.22.16` la: `rēs pūblicā:` → `rēs pūblica:`
47. *pūblicā* → *pūblica*: *(tantum Jōvāna rēs pūblica vulnus accēpit)*, the subject of *accēpit*. Leviticus 4:13 already has *cūncta Isrāēlītārum rēs pūblica* as the subject.
   **Apply:** `Josh.22.17` la: `rēs pūblicā vulnus` → `rēs pūblica vulnus`
48. *tuā* → *tua*: *quī, Jōva, omnia postulāta tua perficiat*, with *postulāta* (neuter plural, object).
   **Apply:** `Ps.20.5` la: `postulāta tuā` → `postulāta tua`
49. *Nātūrā* → *Nātūra*: *Nātūra fīxa pācem pācem tuēbitur*, the subject of *tuēbitur* (the Hebrew *yēṣer sāmûk*, "the mind stayed", is the subject).
   **Apply:** `Isa.26.3` la: `Nātūrā fīxa` → `Nātūra fīxa`
50. *impudīcitiā* → *impudīcitia*: *quasi parum esset impudīcitia tua*, the subject of *esset* ("as if your harlotry were too little"); the text had the noun long and its adjective short.
   **Apply:** `Ezek.16.20` la: `parum esset impudīcitiā tua` → `parum esset impudīcitia tua`
51. *meā* → *mea*: *ut postulābant īnstitūta mea*, the subject of *postulābant*, beside *sententiās meās*.
   **Apply:** `Ezek.20.13` la: `īnstitūta meā,` → `īnstitūta mea,`
52. *cōnsūmptā* → *cōnsūmpta*: *liquēscat in eā ejus immunditia, / cōnsūmpta spūma*, a second subject parallel to *immunditia* (the Hebrew: "that its scum be consumed"); the text had the participle long and its noun short. (*cōnsūmptā spūmā*, an ablative absolute, would also make sense; the Hebrew points to the nominative.)
   **Apply:** `Ezek.24.11` la: `cōnsūmptā spūma` → `cōnsūmpta spūma`

## 3. A doubtful one (1)

**Decision:** accept all (Nathan, 2026-12-09: "Apply both")

53. *eadem… culpa* → *eādem… culpā*: *luentque suam culpam eādem cōnsultōris culpā, quā vātis*. As it stands, *eadem… culpa* (nominative) clashes with the ablative relative *quā*: a nominative would need *quæ vātis*. Read as an ablative ("the inquirer bearing the same guilt as the prophet"), both words are long. 1738 prints *eadem consultoris culpa, qua vatis*, which allows either. Recommend the ablative.
   **Apply:** `Ezek.14.10` la: `eadem cōnsultōris culpa, quā` → `eādem cōnsultōris culpā, quā`
