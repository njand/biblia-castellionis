# Ezek: the final audit's changes

Built by `python -m pipeline audit Ezek --proposals` from the readers' verses (`data/review/audit/Ezek/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **3:8** (slip,punct) S: fron tem → frontem (1738 fron-/tem, leaf 947 col. 1 lines 54–55; p1's draft fix in ezek1-48-draft-fixes.md never applied); verse-final colon → ; (3:9 new main clause)
    **Apply:** `Ezek.3.8` la: `fron tem:` → `frontem;`

2. **8:10** (slip,punct) 2.4 no comma between subject and verb (bare participle fused); none before atque joining two genitives of one noun; S: domus → domūs, genitive
    **Apply:** `Ezek.8.10` la: `ingressus,` → `ingressus`
    **Apply:** `Ezek.8.10` la: `serpentium,` → `serpentium`
    **Apply:** `Ezek.8.10` la: `domus` → `domūs`

3. **8:11** (slip) S: suumquemque → suum quemque, two words (1738 leaf 951 col 1 l.93 runs them together; 1554 canvas 491 image ſuum quemq;)
    **Apply:** `Ezek.8.11` la: `suumquemque` → `suum quemque`

4. **10:4** (slip,punct) S: ablative absolute's participle ēvectā (ēvecta → ēvectāque, with clāritāte); no comma before et joining two subjects of one verb
    **Apply:** `Ezek.10.4` la: `ēvectaque` → `ēvectāque`
    **Apply:** `Ezek.10.4` la: `nebulā,` → `nebulā`

5. **11:24** (slip,punct) S: ablative absolute's participle dīgressā (dīgressa → dīgressāque, with vīsiōne); colon → ;
    **Apply:** `Ezek.11.24` la: `adflātū: dīgressaque` → `adflātū; dīgressāque`

6. **13:8** (slip,punct) S: in quit → inquit (1738 in-/quit, leaf 955 col. 1 line 73 to leaf 956 col. 0 line 4); verse-final colon → , (13:9 et ita runs on)
    **Apply:** `Ezek.13.8` la: `in quit Dominus Jōva:` → `inquit Dominus Jōva,`

7. **13:18** (slip,form) S: vō bis → vōbīs (1738 vo-/bis, leaf 956 col. 0 lines 48–49); form: pulvinulos → pulvīnulōs (pulvīnus)
    **Apply:** `Ezek.13.18` la: `pulvinulos` → `pulvīnulōs`
    **Apply:** `Ezek.13.18` la: `vō bis` → `vōbīs`

8. **14:7** (slip,punct) S: grātia → grātiā (ablative, as 3:18 āvertendī grātiā); colon after the quisquis clause → ,
    **Apply:** `Ezek.14.7` la: `grātia:` → `grātiā,`

9. **14:13** (slip) S: immissa → immissā (ablative absolute with famē)
    **Apply:** `Ezek.14.13` la: `immissa` → `immissā`

10. **14:19** (slip) S: immissa → immissā (ablative absolute with peste)
    **Apply:** `Ezek.14.19` la: `immissa` → `immissā`

11. **16:60** (slip,punct) S: tua → tuā (ablative with puerīlī ætāte); 2.3 ; closing the relative before the main clause → ,
    **Apply:** `Ezek.16.60` la: `tua` → `tuā`
    **Apply:** `Ezek.16.60` la: `est;` → `est,`

12. **17:22** (slip,punct) S: dē … coma → comā (ablative); 2.4 no comma between object and verb
    **Apply:** `Ezek.17.22` la: `coma,` → `comā,`
    **Apply:** `Ezek.17.22` la: `flagellum,` → `flagellum`

13. **18:15** (slip) S: domus → domūs, genitive
    **Apply:** `Ezek.18.15` la: `\b \q1 \v 15` → `\q1 \v 15`
    **Apply:** `Ezek.18.15` la: `domus` → `domūs`

14. **18:26** (slip,punct) S: omissā jūstitia → jūstitiā (ablative absolute); colon after the cum clause → ,
    **Apply:** `Ezek.18.26` la: `jūstitia` → `jūstitiā`
    **Apply:** `Ezek.18.26` la: `moritur:` → `moritur,`

15. **20:33** (slip) S: effūsaque → effūsāque (ablative absolute with bīle)
    **Apply:** `Ezek.20.33` la: `effūsaque` → `effūsāque`

16. **20:34** (slip) S: effūsaque → effūsāque (ablative absolute with bīle)
    **Apply:** `Ezek.20.34` la: `effūsaque` → `effūsāque`

17. **20:44** (slip,punct) S: grātia → grātiā (ablative, as r3 14:7); no comma before the acc.+inf.
    **Apply:** `Ezek.20.44` la: `sciētisque,` → `sciētisque`
    **Apply:** `Ezek.20.44` la: `grātia` → `grātiā`

18. **20:47** (slip) S: inexstīncta … flamma → inexstīnctā … flammā (ablative absolute with flammante; quā follows)
    **Apply:** `Ezek.20.47` la: `inexstīncta` → `inexstīnctā`
    **Apply:** `Ezek.20.47` la: `flamma,` → `flammā,`

19. **21:21** (slip) S: grātia → grātiā (ablative)
    **Apply:** `Ezek.21.21` la: `grātia:` → `grātiā:`

20. **21:31** (slip,punct) S: meaque → meāque (agrees with sævitiā); colon announcing nothing → ;
    **Apply:** `Ezek.21.31` la: `meaque` → `meāque`
    **Apply:** `Ezek.21.31` la: `perfundam:` → `perfundam;`

21. **22:7** (slip,punct) S: injūriā → injūria (the subject of facta est); colons in the list → ;
    **Apply:** `Ezek.22.7` la: `injūriā est:` → `injūria est;`
    **Apply:** `Ezek.22.7` la: `viduæ:` → `viduæ;`

22. **22:15** (slip) S?: fordibus is no Latin word (phase 2 flagged it "unknown: no source"); sordibus, the filth (Hebrew טֻמְאָתֵךְ), long ſ read as f; 1738 leaf 967 col. 1 lines 61–62 (for-/dibus): Claude to check the page; Claude: high, long ſ read as f (fordibus is not Latin; 1554 OCR canvas 499)
    **Apply:** `Ezek.22.15` la: `fordibus` → `sordibus`

23. **22:27** (slip,punct) S: grātia → grātiā (ablative); participle phrase marked off both sides (no lone comma between subject and verb)
    **Apply:** `Ezek.22.27` la: `prīncipēs` → `prīncipēs,`
    **Apply:** `Ezek.22.27` la: `grātia.` → `grātiā.`

24. **23:25** (slip) S: conlāpsa → conlāpsā (ablative absolute with tē); cōnsūmeris → cōnsūmēris (future passive, with eximent, auferent)
    **Apply:** `Ezek.23.25` la: `conlāpsa,` → `conlāpsā,`
    **Apply:** `Ezek.23.25` la: `cōnsūmeris` → `cōnsūmēris`

25. **23:44** (slip,punct) S: femina → fēmina (as fēminās in the same verse); apposition closed by a comma
    **Apply:** `Ezek.23.44` la: `femina` → `fēmina`
    **Apply:** `Ezek.23.44` la: `fēminās` → `fēminās,`

26. **24:4** (slip,punct) S?: ossās (twice) is no form of os/ossa (neuter); offās, the pieces (Hebrew נְתָחֶיהָ), ſſ read as ss or a 1738 misprint: leaf 970 col. 0 lines 16–17, Claude to check the page; colon → ; (high); Claude: high, long ſ read as f (ossās is not Latin; Hebrew pieces; 1554 OCR offas canvas 501)
    **Apply:** `Ezek.24.4` la: `ossās in` → `offās in`
    **Apply:** `Ezek.24.4` la: `ossās,` → `offās,`
    **Apply:** `Ezek.24.4` la: `armōs:` → `armōs;`

27. **24:6** (slip,punct) S?: forte → sorte (no lot cast; Hebrew גּוֹרָל), long ſ read as f: leaf 970 col. 0 line 27, Claude to check the page; ! after the exclamation opened by heu, capital after it (high); Claude: high, long ſ read as f (Hebrew lot; 1554 OCR for-te canvas 501)
    **Apply:** `Ezek.24.6` la: `spūma:` → `spūma!`
    **Apply:** `Ezek.24.6` la: `frustātim,` → `Frustātim,`
    **Apply:** `Ezek.24.6` la: `forte.` → `sorte.`

28. **26:7** (slip) S: magnaque → magnāque (ablative with multitūdine)
    **Apply:** `Ezek.26.7` la: `magnaque` → `magnāque`

29. **27:18** (slip,punct) S: nitidaque → nitidāque (ablative with lānā); 2.4 no comma between subject and verb, none before -que
    **Apply:** `Ezek.27.18` la: `multitūdinem,` → `multitūdinem`
    **Apply:** `Ezek.27.18` la: `vīnō, nitidaque` → `vīnō nitidāque`

30. **27:32** (slip) S: edentque → ēdentque (ēdō, give forth a dirge, as 26:17 ēdent; edō is eat)
    **Apply:** `Ezek.27.32` la: `edentque` → `ēdentque`

31. **27:34** (slip) S: cūnctaque → cūnctāque (ablative absolute with multitūdine … conlāpsā)
    **Apply:** `Ezek.27.34` la: `cūnctaque` → `cūnctāque`

32. **29:18** (slip,punct) S: operis → operīs (opera, ablative plural with tantīs; 1738 operis, leaf 975 col. 1 line 89); 4B nec ipse nec ejus exercitus without commas
    **Apply:** `Ezek.29.18` la: `operis` → `operīs`
    **Apply:** `Ezek.29.18` la: `Tyrō,` → `Tyrō`
    **Apply:** `Ezek.29.18` la: `ipse,` → `ipse`

33. **29:21** (slip,punct) 2.4 no comma before the acc.+inf.; S: domus → domūs, genitive
    **Apply:** `Ezek.29.21` la: `domus` → `domūs`
    **Apply:** `Ezek.29.21` la: `scientque,` → `scientque`

34. **30:4** (slip) S: in Æthiopia → in Æthiopiā (ablative)
    **Apply:** `Ezek.30.4` la: `Æthiopia` → `Æthiopiā`

35. **30:11** (slip) S: ūnaque → ūnāque (adverb ūnā, together)
    **Apply:** `Ezek.30.11` la: `ūnaque` → `ūnāque`

36. **30:23** (slip) S: Ægyptiosque → Ægyptiōsque (accusative plural)
    **Apply:** `Ezek.30.23` la: `Ægyptiosque` → `Ægyptiōsque`

37. **30:24** (slip) S?: fauciōrum (no Latin word) → sauciōrum, long ſ read as f (Hebrew חָלָל, the wounded; 30:4 sauciī); 1738 leaf 977 col. 0 line 5, for Claude to check on the page; Claude: high, fauciōrum is not a Latin word
    **Apply:** `Ezek.30.24` la: `fauciōrum` → `sauciōrum`

38. **32:18** (slip) S: ūnaque → ūnāque (the adverb ūnā, with; printed unaque); the same slip at 30:11 (r5's block)
    **Apply:** `Ezek.32.18` la: `ūnaque` → `ūnāque`

39. **33:12** (slip,punct) S: suā jūstitiā → sua jūstitia (the subject of tuēbitur, parallel to improbitās; Hebrew צִדְקַת הַצַּדִּיק subject; printed sua iustitia, leaf 979 col 1 line 116); 2.2 colons between the parallel neque clauses → ;
    **Apply:** `Ezek.33.12` la: `jūstum suā jūstitiā` → `jūstum sua jūstitia`
    **Apply:** `Ezek.33.12` la: `peccāverit:` → `peccāverit;`
    **Apply:** `Ezek.33.12` la: `dēscīverit:` → `dēscīverit;`

40. **33:25** (slip) S: epulābāminī → epulābiminī, the future among futures (1738 leaf 980 col 0 l.49; 1554 canvas 506 image epulabimini)
    **Apply:** `Ezek.33.25` la: `epulābāminī,` → `epulābiminī,`

41. **35:8** (slip,punct) S: fauciīs → sauciīs (no Latin word; long ſ read as f; Hebrew חַלְלֵי־חֶרֶב; read line leaf 982 col 0 line 43 fauciis: Claude to check the page); 2.4 no comma before -que; 4B tum … tum
    **Apply:** `Ezek.35.8` la: `collēs,` → `collēs`
    **Apply:** `Ezek.35.8` la: `ēdita,` → `ēdita`
    **Apply:** `Ezek.35.8` la: `fauciīs` → `sauciīs`

42. **35:15** (slip,punct) S (edge): sias, no Latin word → fīās (ut vāstus fīās; printed ſ for f or a misprint; read line leaf 982 col 1 line 66 sias: Claude to check the page); 2.4 no comma before et joining the vocatives, none before the acc.+inf.; Claude: high, sias is not a Latin word; S: domus → domūs, genitive
    **Apply:** `Ezek.35.15` la: `domus` → `domūs`
    **Apply:** `Ezek.35.15` la: `sias,` → `fīās,`
    **Apply:** `Ezek.35.15` la: `Seir,` → `Seir`
    **Apply:** `Ezek.35.15` la: `sciēturque,` → `sciēturque`

43. **36:5** (slip) S: utī → ūtī (infinitive of ūtor with vehementiā; utī is the conjunction)
    **Apply:** `Ezek.36.5` la: `utī` → `ūtī`

44. **36:20** (slip) S: terra → terrā (ablative after ex)
    **Apply:** `Ezek.36.20` la: `terra` → `terrā`

45. **36:36** (slip,punct) S (edge): cōnferam → cōnseram (plant; Hebrew נָטַעְתִּי; long ſ read as f, as Jer 31:27–28 conseram; read line leaf 984 col 0 line 29 conferam: Claude to check the page); 4B no comma in the short et … et pair; Claude: high, 1554 canvas 508 image conſeram
    **Apply:** `Ezek.36.36` la: `īnstaurem,` → `īnstaurem`
    **Apply:** `Ezek.36.36` la: `cōnferam.` → `cōnseram.`

46. **40:2** (slip) S: ædifi cium → ædificium (1738 leaf 988 col 0 line 901 ædifi- at the line's end; the hyphenated word kept split)
    **Apply:** `Ezek.40.2` la: `ædifi cium` → `ædificium`

47. **43:14** (slip,form,punct) S: arcam is 1738's misprint for aream (Ezek.layout.tsv: an open c on the page, 1750 too; ārea twice in the verse, Hebrew עזרה); lāta → lātā (ablative with ab āreā); colon → ; ; verse-final colon, 43:15 begins a sentence → .
    **Apply:** `Ezek.43.14` la: `arcam` → `āream`
    **Apply:** `Ezek.43.14` la: `cubitī: et` → `cubitī; et`
    **Apply:** `Ezek.43.14` la: `lāta,` → `lātā`
    **Apply:** `Ezek.43.14` la: `quattuor cubitī:` → `quattuor cubitī.`

48. **46:14** (slip) S: tertia → tertiā, ablative with fertō under adhibitō (reader 8 asked; 1554 OCR canvas 515 the same words)
    **Apply:** `Ezek.46.14` la: `tertia` → `tertiā`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

49. **8:3** (form) macrons missing: obtrectatorium → obtrectātōrium (obtrectātiō in the same verse; -tōrius); the lexicon knows no form
    **Apply:** `Ezek.8.3` la: `obtrectatorium` → `obtrectātōrium`

50. **8:5** (form,punct) 2.4 ablative absolute marked off; macrons obtrectātōrium (as 8:3)
    **Apply:** `Ezek.8.5` la: `ego` → `ego,`
    **Apply:** `Ezek.8.5` la: `obtrectatorium` → `obtrectātōrium`

51. **8:12** (form,punct) -ne joined (Vidēs nē → Vidēsne); ; before the speech → colon (as 8:9 Et ille: “…,” inquit)
    **Apply:** `Ezek.8.12` la: `ille; “Vidēs nē,` → `ille: “Vidēsne,`

52. **8:15** (form) -ne joined (Vidēs nē → Vidēsne)
    **Apply:** `Ezek.8.15` la: `“Vidēs nē,` → `“Vidēsne,`

53. **9:4** (form) ablative in eā (in the city), as 12:19 eā continentur
    **Apply:** `Ezek.9.4` la: `ea` → `eā`

54. **10:2** (form) Cherūbum → cherūbum: the only capital in the book (cherūbō, cherūbus, cherūbōs everywhere else; 1738 prints Cherubum)
    **Apply:** `Ezek.10.2` la: `Cherūbum,` → `cherūbum,`

55. **10:22** (form) macron missing: antrorsum → antrōrsum (as retrōrsum, sūrsum in the settled text; ante-vorsum)
    **Apply:** `Ezek.10.22` la: `antrorsum` → `antrōrsum`

56. **11:7** (form,punct) ablative in eā; colons between clauses → ;; verse-final colon (11:8 new clause) → ;
    **Apply:** `Ezek.11.7` la: `ea` → `eā`
    **Apply:** `Ezek.11.7` la: `sunt:` → `sunt;`
    **Apply:** `Ezek.11.7` la: `est:` → `est;`
    **Apply:** `Ezek.11.7` la: `ēdūcam:` → `ēdūcam;`

57. **11:9** (form,punct) ablative eāque (as Acts, Jer, Tob ex eāque); verse-final colon → ;
    **Apply:** `Ezek.11.9` la: `eaque` → `eāque`
    **Apply:** `Ezek.11.9` la: `ēdam:` → `ēdam;`

58. **11:11** (form) ablative in eā
    **Apply:** `Ezek.11.11` la: `ea` → `eā`

59. **11:13** (form,punct) -ne joined (tū ne → tūne, as 9:8); colon → ;
    **Apply:** `Ezek.11.13` la: `est:` → `est;`
    **Apply:** `Ezek.11.13` la: `tū ne` → `tūne`

60. **11:15** (form) capital: isrāēlītica → Isrāēlītica (as 11:5, 11:17 and everywhere else)
    **Apply:** `Ezek.11.15` la: `isrāēlītica,` → `Isrāēlītica,`

61. **13:5** (form) form: sēptō sēpītis → sæptō sæpītis (the hedge, decision 18; sæptum as elsewhere in Ezekiel)
    **Apply:** `Ezek.13.5` la: `sēptō sēpītis,` → `sæptō sæpītis,`

62. **13:12** (form) form: trullissaveritis → trullissāveritis (trullissō, āre; Lev trullissātam)
    **Apply:** `Ezek.13.12` la: `trullissaveritis.` → `trullissāveritis.`

63. **13:14** (form,punct) form: trullissatis → trullissātis; 2.4 no comma before the acc.+inf.; verse-final colon leading into nothing → ;
    **Apply:** `Ezek.13.14` la: `trullissatis,` → `trullissātis,`
    **Apply:** `Ezek.13.14` la: `sciētisque,` → `sciētisque`
    **Apply:** `Ezek.13.14` la: `Jōvam:` → `Jōvam;`

64. **13:15** (form,punct) form: trullissatores → trullissātōrēs (-ātor); 2.4 no comma before the acc.+inf.; apposition vātēs Isrāēlītās marked off
    **Apply:** `Ezek.13.15` la: `vōbīs,` → `vōbīs`
    **Apply:** `Ezek.13.15` la: `trullissatores ejus` → `trullissātōrēs ejus,`

65. **13:20** (form,punct) form: pulvinulos → pulvīnulōs; 2.4 comma closing the relative clause at the verse's end (13:21 -que goes on)
    **Apply:** `Ezek.13.20` la: `pulvinulos` → `pulvīnulōs`
    **Apply:** `Ezek.13.20` la: `captātis` → `captātis,`

66. **13:21** (form,punct) form: pulvinulis → pulvīnulīs; 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.13.21` la: `pulvinulis,` → `pulvīnulīs,`
    **Apply:** `Ezek.13.21` la: `sciētisque,` → `sciētisque`

67. **14:14** (form,punct) form: in ea → in eā (ablative, as 9:4); no comma before et in the list; colon after the sī clause → ,
    **Apply:** `Ezek.14.14` la: `ea` → `eā`
    **Apply:** `Ezek.14.14` la: `Daniēl,` → `Daniēl`
    **Apply:** `Ezek.14.14` la: `Jōbus:` → `Jōbus,`

68. **14:15** (form) form: in ea → in eā
    **Apply:** `Ezek.14.15` la: `ea versante,` → `eā versante,`

69. **14:16** (form,punct) form: in ea → in eā; colon closing the protasis → ,; colon → ;
    **Apply:** `Ezek.14.16` la: `ea versantibus:` → `eā versantibus,`
    **Apply:** `Ezek.14.16` la: `līberābunt:` → `līberābunt;`

70. **14:17** (form) form: jussisque → jussīsque (ablative plural)
    **Apply:** `Ezek.14.17` la: `jussisque` → `jussīsque`

71. **14:18** (form,punct) form: in ea → in eā; colon closing the protasis → ,
    **Apply:** `Ezek.14.18` la: `ea versantibus:` → `eā versantibus,`

72. **14:20** (form,punct) form: in ea → in eā; no comma before et in the list; 4B neque … neque; colon closing the protasis → ,; colon → ;
    **Apply:** `Ezek.14.20` la: `Daniēl,` → `Daniēl`
    **Apply:** `Ezek.14.20` la: `ea fuerint:` → `eā fuerint,`
    **Apply:** `Ezek.14.20` la: `fīlium,` → `fīlium`
    **Apply:** `Ezek.14.20` la: `līberābunt:` → `līberābunt;`

73. **14:22** (form,punct) form: in ea → in eā; 2.4 no comma between the subject (mōrēs atque nātūra) and adferent
    **Apply:** `Ezek.14.22` la: `ea,` → `eā,`
    **Apply:** `Ezek.14.22` la: `nātūra,` → `nātūra`

74. **16:7** (form,punct) form: comenda → cōmenda (cōmō; cōmpsī 16:11); no comma before et joining two objects; colon before sed → ;
    **Apply:** `Ezek.16.7` la: `comenda` → `cōmenda`
    **Apply:** `Ezek.16.7` la: `mammās,` → `mammās`
    **Apply:** `Ezek.16.7` la: `adultōs:` → `adultōs;`

75. **16:10** (form) form: phrygianis → phrygiānīs (as elsewhere in Ezekiel)
    **Apply:** `Ezek.16.10` la: `phrygianis` → `phrygiānīs`

76. **16:13** (form,punct) form: phrygionatisque → phrygiōnātīsque (phrygiō, Exod phrygiōnis; -ātus); no comma before -que; verse-final ; before 16:14's cum clause → ,
    **Apply:** `Ezek.16.13` la: `sēricō, phrygionatisque` → `sēricō phrygiōnātīsque`
    **Apply:** `Ezek.16.13` la: `facta;` → `facta,`

77. **16:18** (form) form: phrygionatis → phrygiōnātīs
    **Apply:** `Ezek.16.18` la: `phrygionatis` → `phrygiōnātīs`

78. **17:10** (form,punct) after-? flag: Nōnne a new question, capital; form: vitium → vītium
    **Apply:** `Ezek.17.10` la: `nōnne` → `Nōnne`
    **Apply:** `Ezek.17.10` la: `vitium` → `vītium`

79. **18:24** (form,punct) form: is ne → isne (enclitic joined); colon after the sī clause → ,
    **Apply:** `Ezek.18.24` la: `imitātus: is ne` → `imitātus, isne`

80. **19:7** (form,punct) form: ea → eā (ablative, contained by it; as r3 in eā); 5A no comma after et before the nested clause
    **Apply:** `Ezek.19.7` la: `et,` → `et`
    **Apply:** `Ezek.19.7` la: `ea` → `eā`

81. **19:14** (form) form: in ea → in eā (ablative; r3's 14:14 etc.)
    **Apply:** `Ezek.19.14` la: `ea` → `eā`

82. **26:4** (form) form: puluisculō → pulvisculō (u for v; Gaffiot pulvisculus; 26:9 pulvis)
    **Apply:** `Ezek.26.4` la: `puluisculō` → `pulvisculō`

83. **26:11** (form) form: proculcabit → prōculcābit (Gaffiot prōculcō, -āre)
    **Apply:** `Ezek.26.11` la: `proculcabit,` → `prōculcābit,`

84. **27:15** (note,form) note: Dedanenses → Dedanēnsēs (-ēnsis long, as the text at 27:20)
    **Apply:** `Ezek.27.15` la: `‘Dedanenses’` → `‘Dedanēnsēs’`

85. **32:6** (form) form: alueī → alveī (u for v; Gaffiot alveus)
    **Apply:** `Ezek.32.6` la: `alueī,` → `alveī,`

86. **37:16** (form) S: genitive domūs (tōtīus … domūs, the whole house of Israel; Hebrew וְכָל־בֵּית יִשְׂרָאֵל)
    **Apply:** `Ezek.37.16` la: `domus` → `domūs`

87. **38:5** (form,punct) 2.4 A, B et C: no comma before et (Lybies left: see report); F: Lybies → Libyēs, as 27:10 and 30:5 (1738 leaf 985/1/81 prints Lybies)
    **Apply:** `Ezek.38.5` la: `Æthiopēs,` → `Æthiopēs`
    **Apply:** `Ezek.38.5` la: `Lybies` → `Libyēs`

88. **39:11** (form) S: ablative after cum: suā turbā (was turba)
    **Apply:** `Ezek.39.11` la: `turba` → `turbā`

89. **39:15** (form,punct) S: humātōrēs (Gaffiot humātor; phase 2 left it unknown); participle phrase marked off
    **Apply:** `Ezek.39.15` la: `illī` → `illī,`
    **Apply:** `Ezek.39.15` la: `humatores` → `humātōrēs`

90. **39:17** (form,punct) S: ālātīs, winged (Gaffiot ālātus; 39:4 ālātī; phase 2 left the homograph alātis); no comma before -que joining datives
    **Apply:** `Ezek.39.17` la: `alātis,` → `ālātīs`

91. **39:20** (form) S: ablative after in (on my table): mēnsā meā
    **Apply:** `Ezek.39.20` la: `mēnsa mea` → `mēnsā meā`

92. **40:40** (form,punct) S: genitive ascēnsūs (the outer side of the ascent; Hebrew לָעוֹלֶה); no commas between the phrases, verb and subject
    **Apply:** `Ezek.40.40` la: `ascēnsus,` → `ascēnsūs`
    **Apply:** `Ezek.40.40` la: `septentriōnālis,` → `septentriōnālis`

93. **40:43** (form,note) S: mēnsīs (dative pl. of mēnsa; mēnsis is month) and impositā (ablative absolute carne … impositā); note before the closing full stop
    **Apply:** `Ezek.40.43` la: `mēnsis imposita.` → `mēnsīs impositā.`
    **Apply:** `Ezek.40.43` la: `ātrium.\f` → `ātrium\f`
    **Apply:** `Ezek.40.43` la: `est.\f*` → `est.\f*.`

94. **41:1** (form) S: distributive sēnum (Gaffiot sēnī; 40:12 sēnōs)
    **Apply:** `Ezek.41.1` la: `senum` → `sēnum`

95. **41:8** (form) S: distributive sēnum
    **Apply:** `Ezek.41.8` la: `senum` → `sēnum`

96. **41:13** (form,punct) cōnsæptī (decision 18); ūnā cum … parietibus marked off; verse-final colon → ; (41:14 itemque)
    **Apply:** `Ezek.41.13` la: `cōnsēptī` → `cōnsæptī`
    **Apply:** `Ezek.41.13` la: `parietibus` → `parietibus,`
    **Apply:** `Ezek.41.13` la: `cubitīs:` → `cubitīs;`

97. **41:14** (form) cōnsæptō (decision 18)
    **Apply:** `Ezek.41.14` la: `cōnsēptō,` → `cōnsæptō,`

98. **41:15** (form,punct) cōnsæptī (decision 18); 4B et … et list of short subjects (with 41:16)
    **Apply:** `Ezek.41.15` la: `cōnsēptī,` → `cōnsæptī,`
    **Apply:** `Ezek.41.15` la: `interior,` → `interior`
    **Apply:** `Ezek.41.15` la: `vestibula,` → `vestibula`

99. **42:1** (form) cōnsæptum (decision 18)
    **Apply:** `Ezek.42.1` la: `cōnsēptum,` → `cōnsæptum,`

100. **42:10** (form) sæptī, cōnsæptī (decision 18; 42:7, 42:12 sæptum)
    **Apply:** `Ezek.42.10` la: `sēptī ātriī,` → `sæptī ātriī,`
    **Apply:** `Ezek.42.10` la: `cōnsēptī` → `cōnsæptī`

101. **42:13** (para,form,punct) \p: a new speech after the measuring (NRSVue 13); cōnsæptum (decision 18); 4B tum … tum, et … et; colon before quoniam → ,
    **Apply:** `Ezek.42.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Ezek.42.13` la: `septentriōnālia,` → `septentriōnālia`
    **Apply:** `Ezek.42.13` la: `cōnsēptum,` → `cōnsæptum,`
    **Apply:** `Ezek.42.13` la: `sacrōsāncta,` → `sacrōsāncta`
    **Apply:** `Ezek.42.13` la: `ferta,` → `ferta`
    **Apply:** `Ezek.42.13` la: `piāculāria,` → `piāculāria`
    **Apply:** `Ezek.42.13` la: `repōnent:` → `repōnent,`

102. **43:17** (form,punct) S: quattuordenos without macrons → quattuordēnōs (cf. duodēnum 43:16); 4B tum … tum
    **Apply:** `Ezek.43.17` la: `longa,` → `longa`
    **Apply:** `Ezek.43.17` la: `quattuordenos` → `quattuordēnōs`

103. **43:18** (form,punct) S: in ea → in eā (on the altar, ablative); no comma before -que joining the two gerundives
    **Apply:** `Ezek.43.18` la: `ea victimās,` → `eā victimās`

104. **44:22** (form) S: genitive domus → domūs
    **Apply:** `Ezek.44.22` la: `domus.` → `domūs.`

105. **45:6** (form) S: genitive domus → domūs
    **Apply:** `Ezek.45.6` la: `domus.` → `domūs.`

106. **45:7** (form) S: utraque → utrāque (ablative with ex)
    **Apply:** `Ezek.45.7` la: `utraque` → `utrāque`

107. **45:11** (form) S: ablative absolute: referenda → referendā
    **Apply:** `Ezek.45.11` la: `referenda` → `referendā`

108. **45:17** (form,punct) S: genitive domus → domūs; 4B et lists
    **Apply:** `Ezek.45.17` la: `victimæ,` → `victimæ`
    **Apply:** `Ezek.45.17` la: `ferta,` → `ferta`
    **Apply:** `Ezek.45.17` la: `fēstīs,` → `fēstīs`
    **Apply:** `Ezek.45.17` la: `novilūniīs,` → `novilūniīs`
    **Apply:** `Ezek.45.17` la: `domus` → `domūs`

109. **46:9** (form,punct) S: contrāria → contrāriā (ablative, viā understood); colon → ;
    **Apply:** `Ezek.46.9` la: `austrālis:` → `austrālis;`
    **Apply:** `Ezek.46.9` la: `contrāria` → `contrāriā`

110. **47:7** (form,punct) S: frequentissimas → frequentissimās (accusative plural); no comma between subject and verb
    **Apply:** `Ezek.47.7` la: `ego,` → `ego`
    **Apply:** `Ezek.47.7` la: `frequentissimas` → `frequentissimās`

111. **47:16** (form) S: name macron: Hemāthā in the same verse, Hemāthæ 47:17
    **Apply:** `Ezek.47.16` la: `Hemathæque` → `Hemāthæque`

112. **47:18** (form) S: Jordānis everywhere in the settled text
    **Apply:** `Ezek.47.18` la: `Jordanēnsem` → `Jordānēnsem`

113. **48:21** (form,punct) S: utraque → utrāque (ablative); ; before the main clause after its relative subject → ,
    **Apply:** `Ezek.48.21` la: `utraque` → `utrāque`
    **Apply:** `Ezek.48.21` la: `partēs;` → `partēs,`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

114. **3:9** (punct,quote) 2.3 ; before quamvīs → ,; quote closed (3:10 begins a new inquit-speech; 3:4's speech never closed)
    **Apply:** `Ezek.3.9` la: `expavēscās;` → `expavēscās,`
    **Apply:** `Ezek.3.9` la: `contumāx.` → `contumāx.”`

115. **3:10** (punct,quote) quote: opening “ missing before Homō; 4B no comma in short et … et
    **Apply:** `Ezek.3.10` la: `Homō,”` → `“Homō,”`
    **Apply:** `Ezek.3.10` la: `percipe,` → `percipe`

116. **6:2** (quote,punct) book convention (21:9, 21:28, 30:2, 34:2 “… vāticināre”: sīc dīcit …): ”; → ”: before the oracle
    **Apply:** `Ezek.6.2` la: `vāticināre”;` → `vāticināre”:`

117. **28:2** (quote) “Homō,” inquit (the book's form, as r4 21:2)
    **Apply:** `Ezek.28.2` la: `“Homō”,` → `“Homō,”`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

118. **1:3** (punct) 2.4 detached apposition marked off
    **Apply:** `Ezek.1.3` la: `Ezechiēlem` → `Ezechiēlem,`

119. **1:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.1.10` la: `faciem:` → `faciem;`

120. **1:11** (punct) 2.2 colon → ;
    **Apply:** `Ezek.1.11` la: `conjūnctæ:` → `conjūnctæ;`

121. **1:12** (punct) 2.2 colon → ;
    **Apply:** `Ezek.1.12` la: `tendentia:` → `tendentia;`

122. **1:13** (punct) 2.2 verse-final colon, narrative goes on (1:14 et …) → ;
    **Apply:** `Ezek.1.13` la: `fulgure:` → `fulgure;`

123. **1:15** (punct) 2.4 ablative gerundive phrase marked off
    **Apply:** `Ezek.1.15` la: `intuendīs` → `intuendīs,`

124. **1:19** (punct) 2.2 colon → ;
    **Apply:** `Ezek.1.19` la: `ea:` → `ea;`

125. **1:24** (punct) 2.3 ; before the main clause of 1:25 → , (cum clause is dependent)
    **Apply:** `Ezek.1.24` la: `ālās;` → `ālās,`

126. **1:26** (punct) 2.4 no comma between a prepositional phrase and its verb/subject (twice)
    **Apply:** `Ezek.1.26` la: `imminentem,` → `imminentem`
    **Apply:** `Ezek.1.26` la: `soliī, figūra` → `soliī figūra`

127. **1:27** (punct) 2.2 colon → ; (contrast suprā/īnfrā)
    **Apply:** `Ezek.1.27` la: `fōrmam:` → `fōrmam;`

128. **2:3** (punct) 4B no comma in short tum … tum; verse-final colon leading into nothing (2:4 resumes) → ;
    **Apply:** `Ezek.2.3` la: `ipsī,` → `ipsī`
    **Apply:** `Ezek.2.3` la: `dēfēcērunt:` → `dēfēcērunt;`

129. **2:4** (punct) 2.2 colon after the quotation leads into a relative (2:5) → ;
    **Apply:** `Ezek.2.4` la: `Jōva’:` → `Jōva’;`

130. **2:6** (punct) 2.3 ; before quamvīs (dependent) → , (twice); colon between the two main members → ;; verse-final colon before sed (2:7) → ;
    **Apply:** `Ezek.2.6` la: `timuerīs;` → `timuerīs,`
    **Apply:** `Ezek.2.6` la: `dēgās:` → `dēgās;`
    **Apply:** `Ezek.2.6` la: `expāverīs;` → `expāverīs,`
    **Apply:** `Ezek.2.6` la: `nātiō:` → `nātiō;`

131. **3:3** (punct) 2.2 colon after the speech leads into narrative → full stop inside, capital
    **Apply:** `Ezek.3.3` la: `præbeō”: itaque` → `præbeō.” Itaque`

132. **3:6** (punct) 2.2 colon → ;
    **Apply:** `Ezek.3.6` la: `intellegās:` → `intellegās;`

133. **3:7** (punct) 2.3 colon before quippe cum + subj. (dependent) → ,
    **Apply:** `Ezek.3.7` la: `mē:` → `mē,`

134. **3:11** (punct) 2.2 colon after the quotation leads into nothing → ;
    **Apply:** `Ezek.3.11` la: `Jōva’:` → `Jōva’;`

135. **3:12** (punct) 2.2 colon after the quotation: the sentence goes on with 3:13 sonitumque (second object) → ,
    **Apply:** `Ezek.3.12` la: `locō”:` → `locō”,`

136. **3:18** (punct) 2.2 colon between the dependent clauses and the main clause → ,
    **Apply:** `Ezek.3.18` la: `vīvat:` → `vīvat,`

137. **3:19** (punct) 2.2 colon after the sī clause → ,
    **Apply:** `Ezek.3.19` la: `revocāverit:` → `revocāverit,`

138. **3:20** (punct) 2.2 colon after the dependent clauses → ,; colon before sed → ;
    **Apply:** `Ezek.3.20` la: `admonueris:` → `admonueris,`
    **Apply:** `Ezek.3.20` la: `ratiōne:` → `ratiōne;`

139. **3:21** (punct) 2.2 colon after the sī clause → ,
    **Apply:** `Ezek.3.21` la: `peccāverit:` → `peccāverit,`

140. **3:25** (punct) 2.4 vocative marked off; verse-final colon → ; (3:26 -que)
    **Apply:** `Ezek.3.25` la: `quidem homō` → `quidem, homō,`
    **Apply:** `Ezek.3.25` la: `exeās:` → `exeās;`

141. **3:27** (punct) 2.2 speech with no inquit takes a colon; colon between parallel clauses → ;; ; before quandoquidem (dependent) → ,
    **Apply:** `Ezek.3.27` la: `dīcās,` → `dīcās:`
    **Apply:** `Ezek.3.27` la: `audiat:` → `audiat;`
    **Apply:** `Ezek.3.27` la: `omittat’;` → `omittat’,`

142. **4:3** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.4.3` la: `et,` → `et`

143. **4:9** (punct) 2.4 series A, B … et F: no comma before et
    **Apply:** `Ezek.4.9` la: `mīlium,` → `mīlium`

144. **5:1** (punct) 5A no comma after ac before the ablative absolute
    **Apply:** `Ezek.5.1` la: `ac,` → `ac`

145. **5:2** (punct) 2.2 colons in a series of clauses → ;
    **Apply:** `Ezek.5.2` la: `combūritō:` → `combūritō;`
    **Apply:** `Ezek.5.2` la: `accīditō:` → `accīditō;`

146. **5:3** (punct) 2.2 verse-final colon (5:4 et …) → ;
    **Apply:** `Ezek.5.3` la: `gremiīs:` → `gremiīs;`

147. **5:6** (punct) 2.4 no comma before comparative quam (twice); colon before quippe quæ + subj. → ,
    **Apply:** `Ezek.5.6` la: `sententiās magis, quam` → `sententiās magis quam`
    **Apply:** `Ezek.5.6` la: `placita magis, quam` → `placita magis quam`
    **Apply:** `Ezek.5.6` la: `fīnitimæ:` → `fīnitimæ,`

148. **5:7** (punct) 2.4 no comma before comparative quam, nor between the gerund and its verb
    **Apply:** `Ezek.5.7` la: `plūs,` → `plūs`
    **Apply:** `Ezek.5.7` la: `gentēs, tumultuandō,` → `gentēs tumultuandō`

149. **5:10** (punct) 2.2 colon → ;
    **Apply:** `Ezek.5.10` la: `comedent:` → `comedent;`

150. **5:11** (punct) 5A no comma after ut before the nested quoniam clause; colon closing it → ,
    **Apply:** `Ezek.5.11` la: `ut,` → `ut`
    **Apply:** `Ezek.5.11` la: `polluistī:` → `polluistī,`

151. **5:12** (punct) 2.2 colons in a series of clauses → ;
    **Apply:** `Ezek.5.12` la: `in tē: tertia` → `in tē; tertia`
    **Apply:** `Ezek.5.12` la: `tē: tertiam` → `tē; tertiam`

152. **5:13** (punct) 2.4 no comma before the acc.+inf.; verse-final colon (5:14 et …) → ;
    **Apply:** `Ezek.5.13` la: `scientque,` → `scientque`
    **Apply:** `Ezek.5.13` la: `cōnsūmpserō:` → `cōnsūmpserō;`

153. **5:15** (punct) 2.4 series: no comma before et
    **Apply:** `Ezek.5.15` la: `exemplum,` → `exemplum`

154. **5:16** (punct) 2.3 colon before a relative clause → ,
    **Apply:** `Ezek.5.16` la: `sagittās:` → `sagittās,`

155. **5:17** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Ezek.5.17` la: `immittam,` → `immittam`

156. **6:4** (punct) 4B short et … et; no comma between object and verb
    **Apply:** `Ezek.6.4` la: `vāstanda,` → `vāstanda`
    **Apply:** `Ezek.6.4` la: `perfringenda,` → `perfringenda`

157. **6:6** (punct) 5A no comma after ut before the ablatives absolute
    **Apply:** `Ezek.6.6` la: `ut,` → `ut`

158. **6:7** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.6.7` la: `intellegātis,` → `intellegātis`

159. **6:9** (punct) 2.2 colon → ;
    **Apply:** `Ezek.6.9` la: `captīvī:` → `captīvī;`

160. **6:10** (punct) 2.4 no comma before the acc.+inf. (twice)
    **Apply:** `Ezek.6.10` la: `scientque,` → `scientque`
    **Apply:** `Ezek.6.10` la: `putāsse,` → `putāsse`

161. **6:12** (punct) 2.2 colons in a series of clauses → ;
    **Apply:** `Ezek.6.12` la: `morientur:` → `morientur;`
    **Apply:** `Ezek.6.12` la: `cadent:` → `cadent;`

162. **6:13** (punct) 2.4 no comma before the acc.+inf.; colon before cum (dependent) → ,
    **Apply:** `Ezek.6.13` la: `scientque,` → `scientque`
    **Apply:** `Ezek.6.13` la: `esse:` → `esse,`

163. **6:14** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.6.14` la: `scientque,` → `scientque`

164. **7:4** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.7.4` la: `sciātisque,` → `sciātisque`

165. **7:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.7.6` la: `tē:` → `tē;`

166. **7:7** (punct) 2.2 colon → ;
    **Apply:** `Ezek.7.7` la: `terræ:` → `terræ;`

167. **7:8** (punct) 2.3 ; closing the ut clause before its main verb → , (as 7:3); verse-final colon, sentence runs on into 7:9 neque → , (as 7:3)
    **Apply:** `Ezek.7.8` la: `es;` → `es,`
    **Apply:** `Ezek.7.8` la: `rependam:` → `rependam,`

168. **7:9** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.7.9` la: `sciātisque,` → `sciātisque`

169. **7:11** (punct) 4B short nec … nec … aut subjects; no comma between subject and verb
    **Apply:** `Ezek.7.11` la: `ipsī,` → `ipsī`
    **Apply:** `Ezek.7.11` la: `multitūdō,` → `multitūdō`
    **Apply:** `Ezek.7.11` la: `opēs,` → `opēs`

170. **7:12** (punct) 2.4 comma between asyndetic main clauses; colon → ; ; colon before the dependent sīquidem clause → ,
    **Apply:** `Ezek.7.12` la: `tempus` → `tempus,`
    **Apply:** `Ezek.7.12` la: `diēs:` → `diēs;`
    **Apply:** `Ezek.7.12` la: `mæreat:` → `mæreat,`

171. **7:13** (punct) 2.3 colon before the dependent sīquidem clause → ,; no comma before aut joining two predicates of one sint
    **Apply:** `Ezek.7.13` la: `superstitēs:` → `superstitēs,`
    **Apply:** `Ezek.7.13` la: `sint,` → `sint`

172. **7:15** (punct) 2.2 first colon explains (kept); second, between parallel clauses → ;
    **Apply:** `Ezek.7.15` la: `moriētur:` → `moriētur;`

173. **7:17** (punct) 4B short et … et
    **Apply:** `Ezek.7.17` la: `relanguēscentēs,` → `relanguēscentēs`

174. **7:18** (punct) 4B short et … et; no comma between subject and object
    **Apply:** `Ezek.7.18` la: `omnēs,` → `omnēs`
    **Apply:** `Ezek.7.18` la: `pudōrem,` → `pudōrem`

175. **7:19** (punct) 4B short nec … nec subjects; colon → ;
    **Apply:** `Ezek.7.19` la: `argentum,` → `argentum`
    **Apply:** `Ezek.7.19` la: `Jōva:` → `Jōva;`

176. **7:23** (punct) 2.2 verse-final colon, 7:24 a new main clause (addūcam) → ;
    **Apply:** `Ezek.7.23` la: `est:` → `est;`

177. **7:27** (punct) 2.2 colons in a series of clauses → ;; 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.7.27` la: `rēx:` → `rēx;`
    **Apply:** `Ezek.7.27` la: `magistrātus:` → `magistrātus;`
    **Apply:** `Ezek.7.27` la: `turbābuntur:` → `turbābuntur;`
    **Apply:** `Ezek.7.27` la: `scientque,` → `scientque`

178. **8:7** (punct) 2.3 ; after the cum clause before its main clause → ,
    **Apply:** `Ezek.8.7` la: `forāmen;` → `forāmen,`

179. **8:16** (punct) 2.4 the participle phrases marked off as one, no comma before et joining them
    **Apply:** `Ezek.8.16` la: `quī ā` → `quī, ā`
    **Apply:** `Ezek.8.16` la: `āversī,` → `āversī`

180. **8:18** (punct) 2.2 colon → ;
    **Apply:** `Ezek.8.18` la: `parcēns:` → `parcēns;`

181. **9:5** (punct) 2.4 ablative absolute marked off
    **Apply:** `Ezek.9.5` la: `autem` → `autem,`
    **Apply:** `Ezek.9.5` la: `mē` → `mē,`

182. **9:6** (punct) 2.2 colons → ; (before sed; between parallel commands)
    **Apply:** `Ezek.9.6` la: `occīdite:` → `occīdite;`
    **Apply:** `Ezek.9.6` la: `accēdite:` → `accēdite;`

183. **9:7** (punct) 2.2 colon → ;
    **Apply:** `Ezek.9.7` la: `complēte:` → `complēte;`

184. **9:8** (punct) 2.4 ablative absolute marked off
    **Apply:** `Ezek.9.8` la: `cædentibus` → `cædentibus,`

185. **9:9** (punct) 2.4 no comma before et joining two subjects of one plēna est; none before the acc.+inf.
    **Apply:** `Ezek.9.9` la: `terra,` → `terra`
    **Apply:** `Ezek.9.9` la: `dīcunt,` → `dīcunt`

186. **10:6** (punct) 2.2 colon after the dependent clauses before the main clause → ,
    **Apply:** `Ezek.10.6` la: `caperet:` → `caperet,`

187. **10:7** (punct) 2.2 colon → ;
    **Apply:** `Ezek.10.7` la: `imposuit:` → `imposuit;`

188. **10:12** (punct) 4B short et … et list; no comma between subject and verb; verse-final colon before the relative quās (10:13) → ,
    **Apply:** `Ezek.10.12` la: `corpus,` → `corpus`
    **Apply:** `Ezek.10.12` la: `terga,` → `terga`
    **Apply:** `Ezek.10.12` la: `manūs,` → `manūs`
    **Apply:** `Ezek.10.12` la: `ālæ,` → `ālæ`
    **Apply:** `Ezek.10.12` la: `rotæ,` → `rotæ`
    **Apply:** `Ezek.10.12` la: `undique:` → `undique,`

189. **10:16** (punct) 2.2 colon → ;; 2.3 ; closing the ut clause before the main clause → ,
    **Apply:** `Ezek.10.16` la: `eōs:` → `eōs;`
    **Apply:** `Ezek.10.16` la: `subveherentur;` → `subveherentur,`

190. **10:17** (punct) 2.2 colon → ;
    **Apply:** `Ezek.10.17` la: `stābant:` → `stābant;`

191. **10:19** (punct) 2.4 the participle phrase marked off on both sides
    **Apply:** `Ezek.10.19` la: `cherūbī` → `cherūbī,`

192. **10:20** (punct) 2.4 no comma between two prepositional phrases of one verb
    **Apply:** `Ezek.10.20` la: `Deō,` → `Deō`

193. **11:1** (punct) 2.2 colon → ;
    **Apply:** `Ezek.11.1` la: `orientem:` → `orientem;`

194. **11:3** (punct) 2.2 colons between clauses → ;
    **Apply:** `Ezek.11.3` la: `est:` → `est;`
    **Apply:** `Ezek.11.3` la: `domus:` → `domus;`

195. **11:5** (punct) 2.3 ; after the cum clause → ,; paren flag: brackets kept (commas would tie 11:6 ut to nōvī)
    **Apply:** `Ezek.11.5` la: `esset;` → `esset,`

196. **11:10** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.11.10` la: `sciētisque,` → `sciētisque`

197. **11:12** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.11.12` la: `sciātis,` → `sciātis`

198. **11:17** (punct) 2.3 verse-final colon before the relative quō (11:18) → ,
    **Apply:** `Ezek.11.17` la: `dōnābō:` → `dōnābō,`

199. **11:23** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Ezek.11.23` la: `splendor` → `splendor,`

200. **12:2** (punct) ; before quippe (no quī + subjunctive here)
    **Apply:** `Ezek.12.2` la: `audiunt,` → `audiunt;`

201. **12:3** (punct) 2.4 vocative marked off; colon before the dependent sī clause → ,; no comma before the acc.+inf.
    **Apply:** `Ezek.12.3` la: `tū` → `tū,`
    **Apply:** `Ezek.12.3` la: `spectantibus:` → `spectantibus,`
    **Apply:** `Ezek.12.3` la: `videant,` → `videant`

202. **12:4** (punct) 2.2 colon → ;
    **Apply:** `Ezek.12.4` la: `illīs:` → `illīs;`

203. **12:6** (punct) 2.3 colon before the dependent quoniam clause → ,
    **Apply:** `Ezek.12.6` la: `cernēns:` → `cernēns,`

204. **12:7** (punct) 2.2 first colon explains (kept); second, contrast → ;
    **Apply:** `Ezek.12.7` la: `diē:` → `diē;`

205. **12:10** (punct) 2.2 verse-final colon, 12:11 a new main clause → ;
    **Apply:** `Ezek.12.10` la: `versantur:` → `versantur;`

206. **12:12** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Ezek.12.12` la: `is` → `is,`

207. **12:16** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.12.16` la: `sciāturque,` → `sciāturque`

208. **12:20** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.12.20` la: `sciētisque,` → `sciētisque`

209. **12:25** (punct) 5A no comma after et before the nested clause; colon → ;
    **Apply:** `Ezek.12.25` la: `et,` → `et`
    **Apply:** `Ezek.12.25` la: `fīet:` → `fīet;`

210. **13:6** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.13.6` la: `facientēs,` → `facientēs`

211. **13:7** (punct) 2.3 colon before the cum clause → ,
    **Apply:** `Ezek.13.7` la: `Jōva”:` → `Jōva”,`

212. **13:9** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.13.9` la: `sciētisque,` → `sciētisque`

213. **13:10** (punct) 2.4 no comma after et before the nested relative (5A); verse-final colon closing the quandoquidem clause before 13:11's main verb → ,
    **Apply:** `Ezek.13.10` la: `et,` → `et`
    **Apply:** `Ezek.13.10` la: `trullissant:` → `trullissant,`

214. **13:11** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.13.11` la: `inconditē,` → `inconditē`

215. **13:19** (punct) 2.4 no comma before -que joining two objects; 4B et … et short phrases
    **Apply:** `Ezek.13.19` la: `pugillōs,` → `pugillōs`
    **Apply:** `Ezek.13.19` la: `moritūrās,` → `moritūrās`

216. **13:22** (punct) 2.3 colon inside the quoniam clause → ,; 2.4 nē clause marked off, no comma after nē before the ablative absolute (5A)
    **Apply:** `Ezek.13.22` la: `auctor:` → `auctor,`
    **Apply:** `Ezek.13.22` la: `āctiōnēs nē,` → `āctiōnēs, nē`

217. **13:23** (punct) 2.2 colon → ;; 2.4 no commas round the acc.+inf. inside the ut clause
    **Apply:** `Ezek.13.23` la: `ēdētis:` → `ēdētis;`
    **Apply:** `Ezek.13.23` la: `ut,` → `ut`
    **Apply:** `Ezek.13.23` la: `esse,` → `esse`

218. **14:1** (punct) 2.3 verse-final colon closing the cum clause before 14:2's main clause → ,
    **Apply:** `Ezek.14.1` la: `sedērent:` → `sedērent,`

219. **14:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.14.3` la: `ferunt:` → `ferunt;`

220. **14:4** (punct) 2.4 participle phrases marked off; colon after the sī clause → ,; verse-final colon before 14:5's ut → ,
    **Apply:** `Ezek.14.4` la: `homō` → `homō,`
    **Apply:** `Ezek.14.4` la: `vātem:` → `vātem,`
    **Apply:** `Ezek.14.4` la: `respondēbō:` → `respondēbō,`

221. **14:5** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.14.5` la: `posterī,` → `posterī`

222. **14:8** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.14.8` la: `sciētisque,` → `sciētisque`

223. **14:9** (punct) 2.3 colon after the relative clause → ,
    **Apply:** `Ezek.14.9` la: `dīxerit:` → `dīxerit,`

224. **14:10** (punct) 2.3 verse-final colon before 14:11's nē clause → ,
    **Apply:** `Ezek.14.10` la: `vātis:` → `vātis,`

225. **14:23** (punct) 2.4 no comma after cum before the ablative absolute (5A); none before the acc.+inf.
    **Apply:** `Ezek.14.23` la: `cum,` → `cum`
    **Apply:** `Ezek.14.23` la: `intellegētis,` → `intellegētis`

226. **15:7** (punct) 2.4 no comma after et or ut before a participle phrase (5A); none before the acc.+inf.; verse-final colon before 15:8 quoniam → ,
    **Apply:** `Ezek.15.7` la: `et,` → `et`
    **Apply:** `Ezek.15.7` la: `ut,` → `ut`
    **Apply:** `Ezek.15.7` la: `sciētisque,` → `sciētisque`
    **Apply:** `Ezek.15.7` la: `reddiderō:` → `reddiderō,`

227. **16:3** (punct) 4B et … et short members
    **Apply:** `Ezek.16.3` la: `Amorræus,` → `Amorræus`

228. **16:5** (punct) 2.4 participle phrase marked off
    **Apply:** `Ezek.16.5` la: `Nūllus` → `Nūllus,`

229. **16:6** (punct) 2.4 participle phrase marked off
    **Apply:** `Ezek.16.6` la: `ego` → `ego,`

230. **16:8** (punct) 2.4 participle phrase marked off; colon closing the cum clause → ,
    **Apply:** `Ezek.16.8` la: `vērō` → `vērō,`
    **Apply:** `Ezek.16.8` la: `idōnea:` → `idōnea,`

231. **16:19** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.16.19` la: `objēcistī:` → `objēcistī;`

232. **16:27** (punct) 2.3 ; inside the cum clause → ,; verse-final colon closing it before 16:28 scortāta es → ,
    **Apply:** `Ezek.16.27` la: `dēdidissem;` → `dēdidissem,`
    **Apply:** `Ezek.16.27` la: `mōrum:` → `mōrum,`

233. **16:30** (punct) 2.3 colon before 16:31's dum clause → , (the exclamation closes with ! in 16:31)
    **Apply:** `Ezek.16.30` la: `impudentis:` → `impudentis,`

234. **16:31** (punct) 2.1 ! closing the exclamation Ō tē …; colon before 16:32 aut → ,
    **Apply:** `Ezek.16.31` la: `facis.` → `facis!`
    **Apply:** `Ezek.16.31` la: `quæstum:` → `quæstum,`

235. **16:36** (punct) 4B et … et; verse-final colon closing the quoniam clause before 16:37 proptereā → ,
    **Apply:** `Ezek.16.36` la: `profūsum,` → `profūsum`
    **Apply:** `Ezek.16.36` la: `dedistī:` → `dedistī,`

236. **16:40** (punct) 2.4 no comma after et before the ablative absolute (5A)
    **Apply:** `Ezek.16.40` la: `et,` → `et`

237. **16:43** (punct) 2.4 no comma after the conjunction (5A); ; before the main clause after the quoniam clause → ,
    **Apply:** `Ezek.16.43` la: `Quoniamque,` → `Quoniamque`
    **Apply:** `Ezek.16.43` la: `inrītāstī;` → `inrītāstī,`

238. **16:45** (punct) 2.2 colon → ;
    **Apply:** `Ezek.16.45` la: `respuit:` → `respuit;`

239. **16:46** (punct) 2.4 participle phrase marked off
    **Apply:** `Ezek.16.46` la: `est ad` → `est, ad`
    **Apply:** `Ezek.16.46` la: `habitāns` → `habitāns,`

240. **16:48** (punct) 2.4 the phrase ūnā cum tuīs fīliābus closed by a comma
    **Apply:** `Ezek.16.48` la: `fīliābus fēcistī.` → `fīliābus, fēcistī.`

241. **16:50** (punct) 2.2 colon → ;
    **Apply:** `Ezek.16.50` la: `fēcērunt:` → `fēcērunt;`

242. **16:51** (punct) 2.2 colon → ;; 2.4 no comma between object and complement
    **Apply:** `Ezek.16.51` la: `commīsit:` → `commīsit;`
    **Apply:** `Ezek.16.51` la: `sorōrēs,` → `sorōrēs`

243. **16:52** (punct) 2.3 ; before the dum clause → ,; 2.2 colon → ;
    **Apply:** `Ezek.16.52` la: `sīs;` → `sīs,`
    **Apply:** `Ezek.16.52` la: `tē:` → `tē;`

244. **16:53** (punct) 2.3 verse-final colon before 16:54's ut → ,
    **Apply:** `Ezek.16.53` la: `tuōs:` → `tuōs,`

245. **16:54** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Ezek.16.54` la: `illās:` → `illās;`

246. **16:55** (punct) 2.2 verse-final colon → ;
    **Apply:** `Ezek.16.55` la: `redībitis:` → `redībitis;`

247. **16:59** (punct) 2.4 unpaired comma after quæ off
    **Apply:** `Ezek.16.59` la: `quæ,` → `quæ`

248. **16:61** (punct) 2.4 participle phrase closed; 4B tum … tum
    **Apply:** `Ezek.16.61` la: `mōrēs` → `mōrēs,`
    **Apply:** `Ezek.16.61` la: `grandiōribus,` → `grandiōribus`

249. **16:62** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before 16:63's ut → ,
    **Apply:** `Ezek.16.62` la: `sciēsque,` → `sciēsque`
    **Apply:** `Ezek.16.62` la: `Jōvam:` → `Jōvam,`

250. **16:63** (punct) 2.3 colon inside the ut clause → ,
    **Apply:** `Ezek.16.63` la: `pudeat:` → `pudeat,`

251. **17:6** (punct) 2.4 no comma before -que joining two objects of habentem
    **Apply:** `Ezek.17.6` la: `palmitēs,` → `palmitēs`

252. **17:7** (punct) 2.4 no comma before -que joining two phrases (as 17:3 plēna plūmīs atque pictūrāta)
    **Apply:** `Ezek.17.7` la: `ālīs,` → `ālīs`

253. **17:8** (punct) 2.4 no comma before et joining two phrases with one participle
    **Apply:** `Ezek.17.8` la: `solō,` → `solō`

254. **17:13** (punct) 2.3 verse-final colon before 17:14's ut → ,
    **Apply:** `Ezek.17.13` la: `abstulit:` → `abstulit,`

255. **17:15** (punct) after-? flag: a new question, capital
    **Apply:** `Ezek.17.15` la: `ergōne` → `Ergōne`

256. **17:21** (punct) 2.2 colon → ;; 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.17.21` la: `cadent:` → `cadent;`
    **Apply:** `Ezek.17.21` la: `sciētisque,` → `sciētisque`

257. **18:2** (punct) 2.1 the direct question Quid sibi vult … takes ?
    **Apply:** `Ezek.18.2` la: `stupent.’` → `stupent’?`

258. **18:4** (punct) no comma before comparative quam (tam … quam); colon after the cum clauses → ,
    **Apply:** `Ezek.18.4` la: `patris,` → `patris`
    **Apply:** `Ezek.18.4` la: `mea:` → `mea,`

259. **18:9** (punct) 2.3 colon after the relative clause before is → ,
    **Apply:** `Ezek.18.9` la: `cōnservāverit:` → `cōnservāverit,`

260. **18:13** (punct) 2.3 colon after the sī clause → ,
    **Apply:** `Ezek.18.13` la: `ūsūram:` → `ūsūram,`

261. **18:17** (punct) 2.3 colon after the sī clause → ,
    **Apply:** `Ezek.18.17` la: `obsequitur:` → `obsequitur,`

262. **18:18** (punct) 2.3 colon after the sī clauses → ,
    **Apply:** `Ezek.18.18` la: `populārēs:` → `populārēs,`

263. **18:20** (punct) 2.2 second colon → ;; 4B et … et short phrases
    **Apply:** `Ezek.18.20` la: `luet:` → `luet;`
    **Apply:** `Ezek.18.20` la: `jūstus,` → `jūstus`

264. **18:27** (punct) 2.3 colon after the cum clause → ,
    **Apply:** `Ezek.18.27` la: `facit:` → `facit,`

265. **18:28** (punct) 2.4 no comma after quod before the ablative absolute (5A); the relative quæ exercuit marked off
    **Apply:** `Ezek.18.28` la: `quodque,` → `quodque`
    **Apply:** `Ezek.18.28` la: `omnibus` → `omnibus,`

266. **19:4** (punct) 2.3 colon closing the postquam clause → ,
    **Apply:** `Ezek.19.4` la: `gentēs:` → `gentēs,`

267. **19:6** (punct) 2.4 participle phrase inter leōnēs versātus marked off both sides
    **Apply:** `Ezek.19.6` la: `quī` → `quī,`

268. **19:9** (punct) 2.3 colon before the nē clause → ,
    **Apply:** `Ezek.19.9` la: `conjēcērunt:` → `conjēcērunt,`

269. **19:12** (punct) 2.4 participle phrase furenter ēruta marked off both sides
    **Apply:** `Ezek.19.12` la: `ea` → `ea,`

270. **20:3** (punct) 2.2 verse-final colon leads into nothing (20:4 is a new sentence of God to the prophet) → .
    **Apply:** `Ezek.20.3` la: `inquit Dominus Jōva:` → `inquit Dominus Jōva.`

271. **20:5** (punct) 2.4 no comma before the acc.+inf.; ; before the resumed cum clause of 20:6 → ,
    **Apply:** `Ezek.20.5` la: `recēpissem,` → `recēpissem`
    **Apply:** `Ezek.20.5` la: `Deum;` → `Deum,`

272. **20:6** (punct) 2.4 no comma before the acc.+inf. nor between the two prepositional phrases; verse-final colon before the main clause eōs monuī → ,
    **Apply:** `Ezek.20.6` la: `essem,` → `essem`
    **Apply:** `Ezek.20.6` la: `terrā,` → `terrā`
    **Apply:** `Ezek.20.6` la: `nōbilissima:` → `nōbilissima,`

273. **20:8** (punct) 2.2 verse-final colon before 20:9 sed → ;
    **Apply:** `Ezek.20.8` la: `Ægyptō:` → `Ægyptō;`

274. **20:12** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.20.12` la: `scīrētur,` → `scīrētur`

275. **20:15** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before the quoniam clause → ,
    **Apply:** `Ezek.20.15` la: `dēsertīs,` → `dēsertīs`
    **Apply:** `Ezek.20.15` la: `terrārum:` → `terrārum,`

276. **20:16** (punct) 5A no comma after nec before the nested ut clause
    **Apply:** `Ezek.20.16` la: `nec,` → `nec`

277. **20:20** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.20.20` la: `intellegerētur,` → `intellegerētur`

278. **20:21** (punct) 2.2 colon in a list of clauses → ;
    **Apply:** `Ezek.20.21` la: `sit:` → `sit;`

279. **20:22** (punct) 2.3 colon before the nē clause → ,
    **Apply:** `Ezek.20.22` la: `ratiōnem:` → `ratiōnem,`

280. **20:23** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before the quoniam clause → ,
    **Apply:** `Ezek.20.23` la: `cōnfirmāvī,` → `cōnfirmāvī`
    **Apply:** `Ezek.20.23` la: `esse:` → `esse,`

281. **20:28** (punct) 2.4 no comma before -que inside the ablative absolute
    **Apply:** `Ezek.20.28` la: `collibus,` → `collibus`

282. **20:30** (punct) 2.4 the participle phrases marked off both sides (no comma between subject and verb, none before et joining them)
    **Apply:** `Ezek.20.30` la: `vōs` → `vōs,`
    **Apply:** `Ezek.20.30` la: `pollūtī,` → `pollūtī`

283. **20:38** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.20.38` la: `sciētisque,` → `sciētisque`

284. **20:42** (punct) 2.4 no comma before the acc.+inf.; 2.3 colon before the relative quam terram → ,
    **Apply:** `Ezek.20.42` la: `sciētisque,` → `sciētisque`
    **Apply:** `Ezek.20.42` la: `intrōdūxerō:` → `intrōdūxerō,`

285. **20:48** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.20.48` la: `omnēs,` → `omnēs`

286. **21:2** (punct) ,” inquit as the book's majority (26 to 7) and the rule card's example
    **Apply:** `Ezek.21.2` la: `“Homō”,` → `“Homō,”`

287. **21:5** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.21.5` la: `omnēs,` → `omnēs`

288. **21:7** (punct) after-? flag: quōrsum ingemīscās is a true indirect question (subjunctive after interrogāverint), loses its ? and is closed by a comma; ,’ inquit
    **Apply:** `Ezek.21.7` la: `ingemīscās?` → `ingemīscās,`
    **Apply:** `Ezek.21.7` la: `fīetque’,` → `fīetque,’`

289. **21:10** (punct) 2.2 colon between the parallel members → ;; verse-final comma before the new main clause eum autem → ;
    **Apply:** `Ezek.21.10` la: `faciat:` → `faciat;`
    **Apply:** `Ezek.21.10` la: `repudiat,` → `repudiat;`

290. **21:11** (punct) verse-final comma before the new sentence (21:12 imperative, new stanza) → .
    **Apply:** `Ezek.21.11` la: `manum,` → `manum.`

291. **21:12** (punct) 2.5 capital at the new sentence; ; before nam; colons in a run of clauses → ;
    **Apply:** `Ezek.21.12` la: `vōciferāre` → `Vōciferāre`
    **Apply:** `Ezek.21.12` la: `homō:` → `homō;`
    **Apply:** `Ezek.21.12` la: `Isrāēlītīs:` → `Isrāēlītīs;`
    **Apply:** `Ezek.21.12` la: `populō:` → `populō;`

292. **21:13** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `Ezek.21.13` la: `explōrātiō:` → `explōrātiō;`

293. **21:17** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `Ezek.21.17` la: `sēdābō:` → `sēdābō;`

294. **21:24** (punct) 5A no comma after ut before the nested relative; 2.3 colons before the resumed quoniam clause and before the main clause → ,
    **Apply:** `Ezek.21.24` la: `ut,` → `ut`
    **Apply:** `Ezek.21.24` la: `appāreant:` → `appāreant,`
    **Apply:** `Ezek.21.24` la: `recolitis:` → `recolitis,`

295. **22:2** (punct) after-? flag: Immō begins a new sentence, capital
    **Apply:** `Ezek.22.2` la: `immō` → `Immō`

296. **22:3** (punct) verse-final colon after the vocative and its relatives, before the main clause tū … contrāxistī → ,
    **Apply:** `Ezek.22.3` la: `polluāris:` → `polluāris,`

297. **22:4** (punct) 2.4 no comma between the ablative and the verb (as istīs … dīvīs pollūta es); colon before quam ob causam → ;
    **Apply:** `Ezek.22.4` la: `cruōre,` → `cruōre`
    **Apply:** `Ezek.22.4` la: `tuōs:` → `tuōs;`

298. **22:5** (punct) 4B no comma inside the short et … et pair
    **Apply:** `Ezek.22.5` la: `pollūtam,` → `pollūtam`

299. **22:6** (punct) 2.2 colons in the list of clauses (22:6–12) → ;
    **Apply:** `Ezek.22.6` la: `funderent:` → `funderent;`

300. **22:8** (punct) 2.2 colon in the list → ;
    **Apply:** `Ezek.22.8` la: `sabbata:` → `sabbata;`

301. **22:9** (punct) 2.2 colons in the list → ;
    **Apply:** `Ezek.22.9` la: `sanguinis:` → `sanguinis;`
    **Apply:** `Ezek.22.9` la: `est:` → `est;`
    **Apply:** `Ezek.22.9` la: `incesta:` → `incesta;`

302. **22:10** (punct) 2.2 colons in the list → ;
    **Apply:** `Ezek.22.10` la: `sunt: in` → `sunt; in`
    **Apply:** `Ezek.22.10` la: `compressæ sunt:` → `compressæ sunt;`

303. **22:11** (punct) 2.2 colon in the list → ;
    **Apply:** `Ezek.22.11` la: `compressit:` → `compressit;`

304. **22:12** (punct) 2.2 colon in the list → ;
    **Apply:** `Ezek.22.12` la: `sanguinem:` → `sanguinem;`

305. **22:13** (punct) 2.3 colon before the quō minus clause → ,
    **Apply:** `Ezek.22.13` la: `explōsī:` → `explōsī,`

306. **22:14** (punct) 4B no comma in the short et … et pair
    **Apply:** `Ezek.22.14` la: `dīxī,` → `dīxī`

307. **22:16** (punct) 2.4 participle phrase marked off both sides; no comma before the acc.+inf.
    **Apply:** `Ezek.22.16` la: `tūte` → `tūte,`
    **Apply:** `Ezek.22.16` la: `cognōscās,` → `cognōscās`

308. **22:18** (punct) 2.4 no comma before et in a list A, B, C et D; colon announcing nothing → ;
    **Apply:** `Ezek.22.18` la: `ferrum,` → `ferrum`
    **Apply:** `Ezek.22.18` la: `fornāce:` → `fornāce;`

309. **22:20** (punct) 4B no commas in the et … et list of single words; colon before the correlative sīc → , (quōmodo clause dependent)
    **Apply:** `Ezek.22.20` la: `argentum,` → `argentum`
    **Apply:** `Ezek.22.20` la: `æs,` → `æs`
    **Apply:** `Ezek.22.20` la: `ferrum,` → `ferrum`
    **Apply:** `Ezek.22.20` la: `plumbum,` → `plumbum`
    **Apply:** `Ezek.22.20` la: `liquefīant:` → `liquefīant,`

310. **22:21** (punct) 2.2 verse-final colon announcing nothing → ;
    **Apply:** `Ezek.22.21` la: `argentum:` → `argentum;`

311. **22:22** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.22.22` la: `sciētisque,` → `sciētisque`

312. **22:28** (punct) no comma between subject and verb; speech with no inquit takes a colon (as r3 13:6)
    **Apply:** `Ezek.22.28` la: `ejus,` → `ejus`
    **Apply:** `Ezek.22.28` la: `dīcendō,` → `dīcendō:`

313. **23:4** (punct) 2.2 colon between the parallel members → ;
    **Apply:** `Ezek.23.4` la: `Samarīa:` → `Samarīa;`

314. **23:8** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.23.8` la: `et,` → `et`

315. **23:9** (punct) 2.3 ; before the relative quī of 23:10 → ,
    **Apply:** `Ezek.23.9` la: `adamāsset;` → `adamāsset,`

316. **23:13** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.23.13` la: `vīdī,` → `vīdī`

317. **23:17** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `Ezek.23.17` la: `polluērunt:` → `polluērunt;`

318. **23:18** (punct) 2.3 colon closing the cum clause → ,
    **Apply:** `Ezek.23.18` la: `patefēcisset:` → `patefēcisset,`

319. **23:20** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ezek.23.20` la: `colēs,` → `colēs`

320. **23:23** (punct) 2.4 no comma before -que closing a series
    **Apply:** `Ezek.23.23` la: `imperātōrēs,` → `imperātōrēs`

321. **23:24** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.23.24` la: `et,` → `et`

322. **23:29** (punct) 2.4 participle phrase marked off both sides; colon before the ut clause → ,
    **Apply:** `Ezek.23.29` la: `quī` → `quī,`
    **Apply:** `Ezek.23.29` la: `dētēctam:` → `dētēctam,`

323. **23:30** (punct) ; before quippe (colon announcing nothing)
    **Apply:** `Ezek.23.30` la: `sīs:` → `sīs;`

324. **23:34** (punct) 2.3 colon before the quoniam clause → ,
    **Apply:** `Ezek.23.34` la: `ūbera:` → `ūbera,`

325. **23:37** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `Ezek.23.37` la: `sanguinolentās:` → `sanguinolentās;`

326. **23:38** (punct) 2.2 verse-final colon announcing nothing → ;
    **Apply:** `Ezek.23.38` la: `profānārunt:` → `profānārunt;`

327. **23:39** (punct) 2.3 colon closing the cum clause → ,
    **Apply:** `Ezek.23.39` la: `immolāssent:` → `immolāssent,`

328. **23:42** (punct) no comma between Sabæīs and its phrase; 4B no comma in the short et … et pair
    **Apply:** `Ezek.23.42` la: `Sabæīs,` → `Sabæīs`
    **Apply:** `Ezek.23.42` la: `armillās,` → `armillās`

329. **23:45** (punct) no comma between subject and object/verb
    **Apply:** `Ezek.23.45` la: `jūstī,` → `jūstī`

330. **23:48** (punct) no comma between subject and verb
    **Apply:** `Ezek.23.48` la: `omnēs,` → `omnēs`

331. **24:3** (punct) 2.2 verse-final colon in a run of commands → ;
    **Apply:** `Ezek.24.3` la: `īnfunde:` → `īnfunde;`

332. **24:5** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `Ezek.24.5` la: `ossibus:` → `ossibus;`

333. **24:9** (punct) 2.1 ! after the exclamation opened by heu; capital after it
    **Apply:** `Ezek.24.9` la: `cruentam:` → `cruentam!`
    **Apply:** `Ezek.24.9` la: `ego` → `Ego`

334. **24:14** (punct) 4B no comma in the short et … et pair; colon announcing nothing → ;
    **Apply:** `Ezek.24.14` la: `dīxī,` → `dīxī`
    **Apply:** `Ezek.24.14` la: `faciam:` → `faciam;`

335. **24:17** (punct) colon in a run of commands → ;; no comma between the verb adhibētō and its object
    **Apply:** `Ezek.24.17` la: `continētō:` → `continētō;`
    **Apply:** `Ezek.24.17` la: `adhibētō,` → `adhibētō`

336. **24:18** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.24.18` la: `et,` → `et`

337. **24:21** (punct) 2.4 no comma before et ending the series; colon announcing nothing → ;
    **Apply:** `Ezek.24.21` la: `jūcunditātem,` → `jūcunditātem`
    **Apply:** `Ezek.24.21` la: `dēliciās:` → `dēliciās;`

338. **24:22** (punct) 2.2 colons in a run of clauses → ;
    **Apply:** `Ezek.24.22` la: `faciō:` → `faciō;`
    **Apply:** `Ezek.24.22` la: `vēlābitis:` → `vēlābitis;`
    **Apply:** `Ezek.24.22` la: `pāne:` → `pāne;`

339. **24:23** (punct) 4B no comma in the short et … et pair
    **Apply:** `Ezek.24.23` la: `capitibus,` → `capitibus`

340. **24:25** (para,punct) \p at the change of speaker (Ezekiel's speech closes at 24:24, God speaks), NRSVue breaks at 25; no comma before -que ending the series
    **Apply:** `Ezek.24.25` la: `\v 25` → `\p \v 25`
    **Apply:** `Ezek.24.25` la: `jūcunditātem,` → `jūcunditātem`

341. **24:26** (punct) 2.3 ; between the dependent clauses and the main clause tū, inquam, … loqueris → ,
    **Apply:** `Ezek.24.26` la: `fāmæ;` → `fāmæ,`

342. **25:3** (punct) 2.2 verse-final colon closing the quoniam clause → , (main clause proptereā 25:4)
    **Apply:** `Ezek.25.3` la: `exsilium:` → `exsilium,`

343. **25:5** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.25.5` la: `sciātis,` → `sciātis`

344. **25:6** (punct) 2.2 verse-final colon closing the quoniam clause → ,
    **Apply:** `Ezek.25.6` la: `gaudēns:` → `gaudēns,`

345. **25:7** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.25.7` la: `sciēsque,` → `sciēsque`

346. **25:8** (punct) 2.4 no comma before the acc.+inf.; verse-final colon closing the quoniam clause → ,
    **Apply:** `Ezek.25.8` la: `Seiriī,` → `Seiriī`
    **Apply:** `Ezek.25.8` la: `Isrāēlītārum:` → `Isrāēlītārum,`

347. **25:10** (punct) 2.2 colon leading into nothing (25:11 et … ēdam) → ;
    **Apply:** `Ezek.25.10` la: `Ammonītæ:` → `Ammonītæ;`

348. **25:11** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.25.11` la: `sciant,` → `sciant`

349. **25:12** (punct) 2.2 verse-final colon closing the quoniam clause → ,
    **Apply:** `Ezek.25.12` la: `commīsērunt:` → `commīsērunt,`

350. **25:13** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.25.13` la: `et,` → `et`

351. **25:15** (punct) 2.2 verse-final colon closing the quoniam clause → ,
    **Apply:** `Ezek.25.15` la: `expetīvērunt:` → `expetīvērunt,`

352. **25:17** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.25.17` la: `intellegant,` → `intellegant`

353. **26:2** (punct) 2.2 speech with no inquit takes a colon; verse-final colon closing the quoniam clause → ,
    **Apply:** `Ezek.26.2` la: `Hierosolymā,` → `Hierosolymā:`
    **Apply:** `Ezek.26.2` la: `vāstātā’:` → `vāstātā’,`

354. **26:5** (punct) 2.3 colon before the quoniam clause → ,; colon before et ipsa … erit → ;
    **Apply:** `Ezek.26.5` la: `marī:` → `marī,`
    **Apply:** `Ezek.26.5` la: `Jōva:` → `Jōva;`

355. **26:6** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.26.6` la: `sciēturque,` → `sciēturque`

356. **26:12** (punct) 4B no commas in the short et … et list
    **Apply:** `Ezek.26.12` la: `saxaque,` → `saxaque`
    **Apply:** `Ezek.26.12` la: `ligna,` → `ligna`

357. **26:14** (punct) 2.3 colon before the quoniam clause → ,
    **Apply:** `Ezek.26.14` la: `īnstauranda:` → `īnstauranda,`

358. **26:16** (punct) 2.2 colons leading into nothing → ;; no comma before -que / ac joining phrases that share the verb
    **Apply:** `Ezek.26.16` la: `prīncipēs:` → `prīncipēs;`
    **Apply:** `Ezek.26.16` la: `trabeīs,` → `trabeīs`
    **Apply:** `Ezek.26.16` la: `sedēbunt:` → `sedēbunt;`
    **Apply:** `Ezek.26.16` la: `pavidī,` → `pavidī`

359. **26:19** (punct) 2.2 verse-final colon closing the cum clauses → , (main clause dēmittam 26:20)
    **Apply:** `Ezek.26.19` la: `aquæ:` → `aquæ,`

360. **27:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.27.4` la: `meditulliō:` → `meditulliō;`

361. **27:5** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ezek.27.5` la: `cōnstrūxērunt:` → `cōnstrūxērunt;`
    **Apply:** `Ezek.27.5` la: `facerent:` → `facerent;`

362. **27:7** (punct) 2.4 no comma between subject and predicate; participle phrase marked off; colon → ;
    **Apply:** `Ezek.27.7` la: `versicolor,` → `versicolor`
    **Apply:** `Ezek.27.7` la: `est:` → `est;`
    **Apply:** `Ezek.27.7` la: `purpura` → `purpura,`

363. **27:9** (punct) 2.4 no comma before et joining two nouns that share ūteris
    **Apply:** `Ezek.27.9` la: `nāvibus,` → `nāvibus`

364. **27:10** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ezek.27.10` la: `Libyēs,` → `Libyēs`

365. **27:14** (punct) 2.4 comma closes the relative clause
    **Apply:** `Ezek.27.14` la: `Thogormæ` → `Thogormæ,`

366. **27:17** (punct) 2.4 no comma between the genitives and their verb
    **Apply:** `Ezek.27.17` la: `rēsīnæ,` → `rēsīnæ`

367. **27:19** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Ezek.27.19` la: `stactēn,` → `stactēn`

368. **27:21** (punct) 2.4 no comma between subject and verb, none before et in A, B et C
    **Apply:** `Ezek.27.21` la: `procerēs,` → `procerēs`
    **Apply:** `Ezek.27.21` la: `arietum,` → `arietum`

369. **27:22** (punct) 2.4 participle phrase marked off; no comma before -que / et in the genitive list or before the verb
    **Apply:** `Ezek.27.22` la: `Ramani` → `Ramani,`
    **Apply:** `Ezek.27.22` la: `arōmatum, gemmārumque,` → `arōmatum gemmārumque`
    **Apply:** `Ezek.27.22` la: `aurī,` → `aurī`

370. **27:23** (punct) 2.4 no comma before et in A, B et C; none between the subject and its verb in 27:24
    **Apply:** `Ezek.27.23` la: `Cannēnsēs,` → `Cannēnsēs`
    **Apply:** `Ezek.27.23` la: `Assyriī,` → `Assyriī`
    **Apply:** `Ezek.27.23` la: `tuī mercātōrēs,` → `tuī mercātōrēs`

371. **27:31** (punct) 2.4 no comma before -que joining two participles
    **Apply:** `Ezek.27.31` la: `attōnsī,` → `attōnsī`

372. **27:33** (punct) 2.4 ablative absolute marked off both sides (as 27:10 quī, suspēnsīs)
    **Apply:** `Ezek.27.33` la: `quæ exeuntibus` → `quæ, exeuntibus`

373. **27:35** (punct) 2.4 participle phrase marked off; 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.27.35` la: `rēgēs` → `rēgēs,`
    **Apply:** `Ezek.27.35` la: `conturbantur:` → `conturbantur;`

374. **27:36** (punct) 2.4 no comma before et joining two participle phrases
    **Apply:** `Ezek.27.36` la: `redāctam,` → `redāctam`

375. **28:4** (punct) 2.4 no comma between the phrase and its object
    **Apply:** `Ezek.28.4` la: `prūdentiāque,` → `prūdentiāque`

376. **28:6** (punct) 2.2 verse-final colon closing the quoniam clause → , (main clause 28:7)
    **Apply:** `Ezek.28.6` la: `deus:` → `deus,`

377. **28:10** (punct) 2.3 colon before the quoniam clause → ,
    **Apply:** `Ezek.28.10` la: `manū:` → `manū,`

378. **28:11** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ezek.28.11` la: `Jōva,` → `Jōva`

379. **28:16** (punct) 2.2 colon before itaque → ;
    **Apply:** `Ezek.28.16` la: `peccāstī:` → `peccāstī;`

380. **28:17** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.28.17` la: `tuō:` → `tuō;`

381. **28:18** (punct) 2.2 colon before itaque → ;
    **Apply:** `Ezek.28.18` la: `sacrārium:` → `sacrārium;`

382. **28:19** (punct) 2.4 no comma before et joining two participle phrases (as 27:36)
    **Apply:** `Ezek.28.19` la: `redāctō,` → `redāctō`

383. **28:22** (punct) 2.4 no comma before the acc.+inf.; 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.28.22` la: `sciātur,` → `sciātur`
    **Apply:** `Ezek.28.22` la: `exhibuerō:` → `exhibuerō;`

384. **28:23** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.28.23` la: `sciēturque,` → `sciēturque`

385. **28:24** (punct) 2.4 no comma before et joining two objects; none before the acc.+inf.
    **Apply:** `Ezek.28.24` la: `aculeōs,` → `aculeōs`
    **Apply:** `Ezek.28.24` la: `scientque,` → `scientque`

386. **28:25** (punct) 2.3 colon closing the cum clause → ,
    **Apply:** `Ezek.28.25` la: `colligam:` → `colligam,`

387. **28:26** (punct) 2.3 colon before the cum clause → ,; no comma before the acc.+inf.
    **Apply:** `Ezek.28.26` la: `tūtō:` → `tūtō,`
    **Apply:** `Ezek.28.26` la: `scientque,` → `scientque`

388. **29:5** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Ezek.29.5` la: `bēstiīs,` → `bēstiīs`

389. **29:6** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.29.6` la: `incolæ,` → `incolæ`

390. **29:7** (punct) 2.4 participle phrase marked off; 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.29.7` la: `quī` → `quī,`
    **Apply:** `Ezek.29.7` la: `et,` → `et`

391. **29:16** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.29.16` la: `scientque,` → `scientque`

392. **30:8** (punct) 2.4 no comma before the acc.+inf.; 5A no comma after cum before the ablative absolute
    **Apply:** `Ezek.30.8` la: `sciēturque,` → `sciēturque`
    **Apply:** `Ezek.30.8` la: `cum,` → `cum`

393. **30:12** (punct) 5A no comma after -que/et before the nested clause (as r4 19:7); 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.30.12` la: `eamque,` → `eamque`
    **Apply:** `Ezek.30.12` la: `ēvāstābō:` → `ēvāstābō;`

394. **30:13** (punct) 2.4 no comma before et joining two objects; 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.30.13` la: `dīvōs,` → `dīvōs`
    **Apply:** `Ezek.30.13` la: `gubernātor:` → `gubernātor;`

395. **30:18** (punct) 5A no comma after cum before the ablative absolute
    **Apply:** `Ezek.30.18` la: `cum,` → `cum`

396. **30:19** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.30.19` la: `intellegant,` → `intellegant`

397. **30:22** (punct) 4B tum … tum without comma; the apposition closed before frangam
    **Apply:** `Ezek.30.22` la: `validum,` → `validum`
    **Apply:** `Ezek.30.22` la: `frāctum` → `frāctum,`

398. **30:25** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.30.25` la: `sciēturque,` → `sciēturque`

399. **30:26** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.30.26` la: `sciant,` → `sciant`

400. **31:2** (punct) 2.4 no comma before -que joining two datives that share dīc
    **Apply:** `Ezek.31.2` la: `rēgī,` → `rēgī`

401. **31:6** (punct) 2.2 colon leading into nothing (31:7 adeō … pulchra est, a new main clause) → ;
    **Apply:** `Ezek.31.6` la: `dēgant:` → `dēgant;`

402. **31:8** (punct) 2.2/2.3 parallel main clauses: colons → ;, and ; before the last (dēnique)
    **Apply:** `Ezek.31.8` la: `cedrī:` → `cedrī;`
    **Apply:** `Ezek.31.8` la: `surculōs:` → `surculōs;`
    **Apply:** `Ezek.31.8` la: `comæ,` → `comæ;`

403. **31:10** (punct) 2.2 verse-final colon closing the quoniam clause → , (main clause ego … trādam 31:11)
    **Apply:** `Ezek.31.10` la: `extulit:` → `extulit,`

404. **31:12** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.31.12` la: `et,` → `et`

405. **31:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.31.15` la: `Libanum:` → `Libanum;`

406. **31:16** (punct) 2.3 ; before an apposition to arborēs → ,
    **Apply:** `Ezek.31.16` la: `arborēs;` → `arborēs,`

407. **32:2** (punct) 2.4 no comma before et joining a phrase that shares es (as r5 27:9 at a line end)
    **Apply:** `Ezek.32.2` la: `es,` → `es`

408. **32:3** (punct) 2.4 participle phrase with words of its own marked off
    **Apply:** `Ezek.32.3` la: `tēque` → `tēque,`

409. **32:7** (punct) 5A no comma after et before the gerund phrase; 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.32.7` la: `et,` → `et`
    **Apply:** `Ezek.32.7` la: `ātrābō:` → `ātrābō;`

410. **32:11** (punct) 2.2 verse-final colon leading into nothing (32:12 tuam ego …) → ;
    **Apply:** `Ezek.32.11` la: `invādet:` → `invādet;`

411. **32:15** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.32.15` la: `sciēturque,` → `sciēturque`

412. **32:22** (punct) 2.4 no comma before et joining two subjects of erit
    **Apply:** `Ezek.32.22` la: `Assyria,` → `Assyria`

413. **32:29** (punct) 2.4 no comma before et joining two nouns that share cum
    **Apply:** `Ezek.32.29` la: `præpūtiātīs,` → `præpūtiātīs`

414. **32:30** (punct) 2.4 no comma before -que joining two subjects
    **Apply:** `Ezek.32.30` la: `ūniversī,` → `ūniversī`

415. **32:31** (punct) 4B no comma in the short tum … tum list
    **Apply:** `Ezek.32.31` la: `Pharaō,` → `Pharaō`

416. **32:32** (punct) 2.4 no comma before et joining two subjects of jaceat
    **Apply:** `Ezek.32.32` la: `Pharaō,` → `Pharaō`

417. **33:3** (punct) 2.4 participle phrase with words of its own marked off
    **Apply:** `Ezek.33.3` la: `isque` → `isque,`
    **Apply:** `Ezek.33.3` la: `invādentēs` → `invādentēs,`

418. **33:4** (punct) 2.3 ; between the sī-clauses and their main clause → ,
    **Apply:** `Ezek.33.4` la: `perierit;` → `perierit,`

419. **33:5** (punct) 2.2 colon after the relative clause → ; (a new main clause); colon before the cum clause → ,; 5A no comma after cum before the nested sī clause
    **Apply:** `Ezek.33.5` la: `obtemperāverit:` → `obtemperāverit;`
    **Apply:** `Ezek.33.5` la: `periit: cum,` → `periit, cum`

420. **33:6** (punct) 5A no comma after itaque before the ablative absolute; 2.2 colon before sed → ;
    **Apply:** `Ezek.33.6` la: `itaque,` → `itaque`
    **Apply:** `Ezek.33.6` la: `oppressus:` → `oppressus;`

421. **33:8** (punct) 2.2 colon closing the sī-clauses → ,
    **Apply:** `Ezek.33.8` la: `retraherēs:` → `retraherēs,`

422. **33:9** (punct) 2.2 colon closing the sī-clauses → ,
    **Apply:** `Ezek.33.9` la: `dēscīverit:` → `dēscīverit,`

423. **33:10** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Ezek.33.10` la: `dēlicta,` → `dēlicta`

424. **33:11** (punct) 2.4 no comma before et joining two infinitives
    **Apply:** `Ezek.33.11` la: `suā,` → `suā`

425. **33:13** (punct) 2.2 colon closing the sī-clause → ,
    **Apply:** `Ezek.33.13` la: `fēcerit:` → `fēcerit,`

426. **33:14** (punct) 2.4 participle phrase marked off
    **Apply:** `Ezek.33.14` la: `is` → `is,`

427. **33:15** (punct) 2.2 colon closing the sī-clauses → ,
    **Apply:** `Ezek.33.15` la: `continēns:` → `continēns,`

428. **33:16** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ezek.33.16` la: `fēcerit:` → `fēcerit;`

429. **33:18** (punct) 2.2 colon closing the dum clause → ,
    **Apply:** `Ezek.33.18` la: `facit:` → `facit,`

430. **33:19** (punct) 2.2 colon closing the dum clause → ,
    **Apply:** `Ezek.33.19` la: `facit:` → `facit,`

431. **33:20** (punct) flag after ?: a new sentence takes a capital
    **Apply:** `Ezek.33.20` la: `ego` → `Ego`

432. **33:21** (punct) 2.4 no commas round the acc.+inf.; verse-final colon before the cum clause (33:22) → ,
    **Apply:** `Ezek.33.21` la: `quī,` → `quī`
    **Apply:** `Ezek.33.21` la: `esse, retulit:` → `esse retulit,`

433. **33:24** (punct) 2.2 colon before a consequence (ergō) → ;
    **Apply:** `Ezek.33.24` la: `possēdit:` → `possēdit;`

434. **33:27** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ezek.33.27` la: `cadent:` → `cadent;`
    **Apply:** `Ezek.33.27` la: `comedendōs:` → `comedendōs;`

435. **33:28** (punct) 2.2 verse-final colon leading into nothing (33:29 sciēturque) → ;
    **Apply:** `Ezek.33.28` la: `peragrentur:` → `peragrentur;`

436. **33:29** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.33.29` la: `sciēturque,` → `sciēturque`

437. **33:30** (punct) 2.4 no comma before et joining two phrases; no comma before the infinitive; 2.2 verse-final colon leading into nothing (33:31 tēque … conveniunt) → ;
    **Apply:** `Ezek.33.30` la: `parietēs,` → `parietēs`
    **Apply:** `Ezek.33.30` la: `aliī,` → `aliī`
    **Apply:** `Ezek.33.30` la: `ēmānārit:` → `ēmānārit;`

438. **33:33** (punct) 2.4 the relative clause closed by a comma; none before the acc.+inf.
    **Apply:** `Ezek.33.33` la: `adventat scient,` → `adventat, scient`

439. **34:2** (punct) 2.1 ! after the exclamatory heu; 2.4 no comma between the subject (infinitive) and est
    **Apply:** `Ezek.34.2` la: `pāscitis.` → `pāscitis!`
    **Apply:** `Ezek.34.2` la: `pāscere,` → `pāscere`

440. **34:6** (punct) 2.4 no comma before -que joining two phrases that share errant
    **Apply:** `Ezek.34.6` la: `montēs,` → `montēs`

441. **34:11** (punct) 2.4 no comma before et joining two participles that share sum
    **Apply:** `Ezek.34.11` la: `ovēs,` → `ovēs`

442. **34:12** (punct) 2.2 colon closing the quemadmodum clause → ,
    **Apply:** `Ezek.34.12` la: `suārum:` → `suārum,`

443. **34:13** (punct) 2.4 participle phrase marked off, no comma before et inside it; no comma before -que ending the list
    **Apply:** `Ezek.34.13` la: `eāsque` → `eāsque,`
    **Apply:** `Ezek.34.13` la: `ēductās,` → `ēductās`
    **Apply:** `Ezek.34.13` la: `loca,` → `loca`

444. **34:19** (punct) 4B no comma in the short et … et pair
    **Apply:** `Ezek.34.19` la: `pāscant,` → `pāscant`

445. **34:24** (punct) 2.2 colons leading into nothing → ; and . (the closing formula a sentence of its own)
    **Apply:** `Ezek.34.24` la: `erō:` → `erō;`
    **Apply:** `Ezek.34.24` la: `eōs: ego` → `eōs. Ego`

446. **34:27** (punct) 2.4 no comma before the acc.+inf.; 5A no comma after cum before the ablative absolute
    **Apply:** `Ezek.34.27` la: `scientque,` → `scientque`
    **Apply:** `Ezek.34.27` la: `cum,` → `cum`

447. **34:30** (punct) 2.4 no comma before the acc.+inf., nor before -que joining the second
    **Apply:** `Ezek.34.30` la: `scientque,` → `scientque`
    **Apply:** `Ezek.34.30` la: `adesse,` → `adesse`

448. **35:4** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before the quoniam clause (35:5) → ,
    **Apply:** `Ezek.35.4` la: `sciēsque,` → `sciēsque`
    **Apply:** `Ezek.35.4` la: `Jōvam:` → `Jōvam,`

449. **35:6** (punct) 2.3 colon before the second nī clause (dependent) → ,
    **Apply:** `Ezek.35.6` la: `persequētur:` → `persequētur,`

450. **35:9** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before the quandoquidem clause → ,
    **Apply:** `Ezek.35.9` la: `sciētisque,` → `sciētisque`
    **Apply:** `Ezek.35.9` la: `Jōvam:` → `Jōvam,`

451. **35:10** (punct) 2.4 no comma before the acc.+inf., nor before -que joining nouns and the second acc.+inf.
    **Apply:** `Ezek.35.10` la: `dīcis,` → `dīcis`
    **Apply:** `Ezek.35.10` la: `gentēs,` → `gentēs`
    **Apply:** `Ezek.35.10` la: `tuās,` → `tuās`

452. **35:11** (punct) 2.3 ; after the cum clause before its main clause → ,
    **Apply:** `Ezek.35.11` la: `ēdiderō;` → `ēdiderō,`

453. **35:12** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.35.12` la: `sciēsque,` → `sciēsque`

454. **35:14** (punct) 2.2 verse-final colon leading into nothing (35:15 quemadmodum … sīc) → ;
    **Apply:** `Ezek.35.14` la: `vāstum:` → `vāstum;`

455. **36:2** (punct) 2.2 verse-final colon closing the quoniam clause → , (resumed by proptereā 36:3, as r5 25:3)
    **Apply:** `Ezek.36.2` la: `dīcit:` → `dīcit,`

456. **36:3** (punct) 2.4 participle phrase marked off, no comma before et inside it; verse-final colon closing the quandoquidem clause → , (main clause 36:4)
    **Apply:** `Ezek.36.3` la: `vōs` → `vōs,`
    **Apply:** `Ezek.36.3` la: `vāstātī,` → `vāstātī`
    **Apply:** `Ezek.36.3` la: `vēnistis:` → `vēnistis,`

457. **36:4** (punct) 4B no commas in the et … et list of short members
    **Apply:** `Ezek.36.4` la: `montibus,` → `montibus`
    **Apply:** `Ezek.36.4` la: `collibus,` → `collibus`
    **Apply:** `Ezek.36.4` la: `locīs, vallibusque,` → `locīs vallibusque`
    **Apply:** `Ezek.36.4` la: `ruīnīs,` → `ruīnīs`

458. **36:7** (punct) 2.4 no comma before the acc.+inf.; 2.2 verse-final colon leading into nothing (36:8 vōs autem) → ;
    **Apply:** `Ezek.36.7` la: `gentēs,` → `gentēs`
    **Apply:** `Ezek.36.7` la: `esse:` → `esse;`

459. **36:11** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.36.11` la: `sciētisque,` → `sciētisque`

460. **36:13** (punct) 2.4 no comma before -que joining two nouns; verse-final colon closing the quoniam clause → , (proptereā 36:14)
    **Apply:** `Ezek.36.13` la: `cōnsūmptrīx,` → `cōnsūmptrīx`
    **Apply:** `Ezek.36.13` la: `dīceris:` → `dīceris,`

461. **36:17** (punct) 2.4 participle phrases marked off
    **Apply:** `Ezek.36.17` la: `posterī` → `posterī,`
    **Apply:** `Ezek.36.17` la: `ego` → `ego,`

462. **36:23** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.36.23` la: `gentēs, mē` → `gentēs mē`

463. **36:26** (punct) 4B no comma in the short et … et pair; 5A no comma after ac before the ablative absolute
    **Apply:** `Ezek.36.26` la: `novum,` → `novum`
    **Apply:** `Ezek.36.26` la: `ac,` → `ac`

464. **36:27** (punct) 5A no comma after et before the ablative absolute
    **Apply:** `Ezek.36.27` la: `et,` → `et`

465. **36:31** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ezek.36.31` la: `mōrēs,` → `mōrēs`

466. **36:34** (punct) 2.2 verse-final colon: the cum clause (36:33) ends, its main clause dīcētur follows (36:35) → ,
    **Apply:** `Ezek.36.34` la: `viātōribus:` → `viātōribus,`

467. **36:35** (punct) 2.4 no comma before the acc.+inf., nor before -que joining the second, nor between its subject and infinitive
    **Apply:** `Ezek.36.35` la: `dīcētur,` → `dīcētur`
    **Apply:** `Ezek.36.35` la: `viridāriī,` → `viridāriī`
    **Apply:** `Ezek.36.35` la: `ēversās,` → `ēversās`

468. **36:38** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.36.38` la: `scientque,` → `scientque`

469. **37:1** (punct) 2.2 verse-final colon leading into no speech (37:2 relative præter quæ ossa) → ;
    **Apply:** `Ezek.37.1` la: `plēnus:` → `plēnus;`

470. **37:2** (punct) 2.2 colon → ; (a new clause, no speech or list)
    **Apply:** `Ezek.37.2` la: `dēdūxit:` → `dēdūxit;`

471. **37:7** (punct) 2.2 colon → ;; 5A no comma after ac before the ablative absolute
    **Apply:** `Ezek.37.7` la: `jussus: ac,` → `jussus; ac`

472. **37:8** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.37.8` la: `animadvertī,` → `animadvertī`

473. **37:10** (punct) 2.2 colon → ;
    **Apply:** `Ezek.37.10` la: `jussus:` → `jussus;`

474. **37:11** (punct) 2.4 no comma before the acc.+inf. after dīcunt
    **Apply:** `Ezek.37.11` la: `dīcunt,` → `dīcunt`

475. **37:13** (punct) 2.4 no comma before the acc.+inf. (as r4–r6)
    **Apply:** `Ezek.37.13` la: `sciētisque,` → `sciētisque`

476. **37:14** (punct) 2.4 comma before ut (faciam, ut); none before the acc.+inf.
    **Apply:** `Ezek.37.14` la: `faciamque` → `faciamque,`
    **Apply:** `Ezek.37.14` la: `sciētisque,` → `sciētisque`

477. **37:18** (punct) 2.2 colon closing the sī clause before its main clause → ,
    **Apply:** `Ezek.37.18` la: `ista:` → `ista,`

478. **37:21** (punct) 2.4 no comma before et joining two participles that share one noun
    **Apply:** `Ezek.37.21` la: `arcessītōs,` → `arcessītōs`

479. **37:25** (punct) 2.2 colon → ;; subjects A -que B et C take no commas; participle phrase marked off
    **Apply:** `Ezek.37.25` la: `incoluērunt:` → `incoluērunt;`
    **Apply:** `Ezek.37.25` la: `ipsī,` → `ipsī`
    **Apply:** `Ezek.37.25` la: `nātī,` → `nātī`
    **Apply:** `Ezek.37.25` la: `nepōtēs,` → `nepōtēs`

480. **37:28** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.37.28` la: `gentēs,` → `gentēs`

481. **38:4** (punct) 5A no comma after et before the ablative absolute; no comma before et joining equōs et equitēs
    **Apply:** `Ezek.38.4` la: `et,` → `et`
    **Apply:** `Ezek.38.4` la: `equōs,` → `equōs`

482. **38:13** (punct) 2.4 no comma between the subject list's last member (ac leōnēs) and the rest, none before atque joining pecus and rēs under one gerundive
    **Apply:** `Ezek.38.13` la: `mercātōrēs,` → `mercātōrēs`
    **Apply:** `Ezek.38.13` la: `pecus,` → `pecus`

483. **38:14** (punct) 2.4 the ablative absolute cognitā rē marked off on both sides (closed by Castellio's comma)
    **Apply:** `Ezek.38.14` la: `tū cognitā` → `tū, cognitā`

484. **38:23** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.38.23` la: `sciēturque,` → `sciēturque`

485. **39:4** (punct) 2.4 no comma before et joining objects of trādam; the short attributive tē comitantēs not marked off
    **Apply:** `Ezek.39.4` la: `omnēs,` → `omnēs`
    **Apply:** `Ezek.39.4` la: `populōs,` → `populōs`
    **Apply:** `Ezek.39.4` la: `comitantēs,` → `comitantēs`

486. **39:5** (punct) 2.2 colon before the quoniam clause → ,; verse-final colon leading into nothing (39:6 immittamque) → ;
    **Apply:** `Ezek.39.5` la: `occumbēs:` → `occumbēs,`
    **Apply:** `Ezek.39.5` la: `Jōva:` → `Jōva;`

487. **39:6** (punct) 2.4 no comma before et joining two phrases under one verb; none before the acc.+inf.
    **Apply:** `Ezek.39.6` la: `Magōgum,` → `Magōgum`
    **Apply:** `Ezek.39.6` la: `sciant,` → `sciant`

488. **39:7** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.39.7` la: `gentēs,` → `gentēs`

489. **39:9** (punct) 2.4 no comma between subject and verb; 4B et … et list of single words
    **Apply:** `Ezek.39.9` la: `incolæ,` → `incolæ`
    **Apply:** `Ezek.39.9` la: `arma,` → `arma`
    **Apply:** `Ezek.39.9` la: `clipeōs,` → `clipeōs`

490. **39:13** (punct) 2.2 colon → ;
    **Apply:** `Ezek.39.13` la: `incolæ:` → `incolæ;`

491. **39:14** (punct) 2.4 no comma between verb and its purpose phrase
    **Apply:** `Ezek.39.14` la: `dēstinābunt,` → `dēstinābunt`

492. **39:22** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.39.22` la: `Isrāēlis,` → `Isrāēlis`

493. **39:28** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.39.28` la: `sciant,` → `sciant`

494. **40:3** (punct) 2.4 no comma before et joining two objects of habentem
    **Apply:** `Ezek.40.3` la: `līneam,` → `līneam`

495. **40:4** (punct) 2.2 ; before nam
    **Apply:** `Ezek.40.4` la: `mōnstrābō:` → `mōnstrābō;`

496. **40:5** (punct) 2.4 no comma before the adverb extrīnsecus; participle phrase marked off; no comma before et joining two objects of mēnsus est
    **Apply:** `Ezek.40.5` la: `templum,` → `templum`
    **Apply:** `Ezek.40.5` la: `ille` → `ille,`
    **Apply:** `Ezek.40.5` la: `decempedā, et` → `decempedā et`

497. **40:7** (punct) 2.4 no comma before ac joining two nouns; participle phrase marked off; relative clause closed
    **Apply:** `Ezek.40.7` la: `longitūdinem,` → `longitūdinem`
    **Apply:** `Ezek.40.7` la: `lātitūdinem` → `lātitūdinem,`
    **Apply:** `Ezek.40.7` la: `intus` → `intus,`

498. **40:13** (punct) 2.4 no comma between object and verb
    **Apply:** `Ezek.40.13` la: `tēctum,` → `tēctum`

499. **40:15** (punct) 2.4 no comma between the phrase and its verb
    **Apply:** `Ezek.40.15` la: `vestibulī,` → `vestibulī`

500. **40:17** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ezek.40.17` la: `cēnācula,` → `cēnācula`

501. **40:19** (punct) 4B tum … tum with single phrases: no comma between
    **Apply:** `Ezek.40.19` la: `orientem,` → `orientem`

502. **40:23** (punct) 2.4 no comma before quam of tam … quam; none between phrase and object
    **Apply:** `Ezek.40.23` la: `septentriōnem,` → `septentriōnem`
    **Apply:** `Ezek.40.23` la: `alteram,` → `alteram`

503. **40:27** (punct) 2.4 no comma between the phrase and its verb
    **Apply:** `Ezek.40.27` la: `versus, mēnsus` → `versus mēnsus`

504. **40:34** (punct) 2.2 colon → ;
    **Apply:** `Ezek.40.34` la: `pertinentibus:` → `pertinentibus;`

505. **40:36** (punct) 2.4 A, B et C: no comma before et
    **Apply:** `Ezek.40.36` la: `appendicēs,` → `appendicēs`

506. **40:42** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ezek.40.42` la: `hostiās,` → `hostiās`

507. **41:3** (punct) 2.2 colons between the measurements → ;
    **Apply:** `Ezek.41.3` la: `cubitīs:` → `cubitīs;`
    **Apply:** `Ezek.41.3` la: `sex:` → `sex;`

508. **41:5** (punct) 2.2 colon → ;
    **Apply:** `Ezek.41.5` la: `est:` → `est;`

509. **41:7** (punct) 2.2 colon before the quod clause → ,; the nested quantō clause marked off; 4B et … et
    **Apply:** `Ezek.41.7` la: `lātiōra,` → `lātiōra`
    **Apply:** `Ezek.41.7` la: `circuitus:` → `circuitus,`
    **Apply:** `Ezek.41.7` la: `ambitus` → `ambitus,`

510. **41:16** (punct) 4B et … et list of short subjects (with 41:15)
    **Apply:** `Ezek.41.16` la: `līmina,` → `līmina`
    **Apply:** `Ezek.41.16` la: `fenestræ,` → `fenestræ`

511. **41:17** (punct) 4B tum … tum single words
    **Apply:** `Ezek.41.17` la: `intrīnsecus,` → `intrīnsecus`

512. **41:19** (punct) 2.2 colon before the relative clause → ,
    **Apply:** `Ezek.41.19` la: `spectantibus:` → `spectantibus,`

513. **41:22** (punct) 4B et … et; colon leading into reported speech → ;; no comma before the acc.+inf.
    **Apply:** `Ezek.41.22` la: `versūrīs,` → `versūrīs`
    **Apply:** `Ezek.41.22` la: `longitūdine,` → `longitūdine`
    **Apply:** `Ezek.41.22` la: `ligneīs:` → `ligneīs;`
    **Apply:** `Ezek.41.22` la: `dīxit,` → `dīxit`

514. **41:23** (punct) 2.4 no comma between the subjects and the object (41:24 bīnās valvās); 4B
    **Apply:** `Ezek.41.23` la: `cella,` → `cella`
    **Apply:** `Ezek.41.23` la: `sacrārium,` → `sacrārium`

515. **42:5** (punct) quippe quæ + subjunctive: colon → , (Ezekiel brief)
    **Apply:** `Ezek.42.5` la: `contractiōra:` → `contractiōra,`

516. **42:6** (punct) 2.2 colon → ; before ideō
    **Apply:** `Ezek.42.6` la: `columnæ:` → `columnæ;`

517. **42:7** (punct) 2.3 ; between the relative clause and its main clause → ,
    **Apply:** `Ezek.42.7` la: `cēnāculōrum;` → `cēnāculōrum,`

518. **42:14** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ezek.42.14` la: `sacerdōtēs,` → `sacerdōtēs`

519. **42:20** (punct) 2.4 no comma before et joining two phrases under one verb
    **Apply:** `Ezek.42.20` la: `quīngentōrum, et` → `quīngentōrum et`

520. **43:5** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `Ezek.43.5` la: `animadvertīque,` → `animadvertīque`

521. **43:7** (punct) 2.4 vocative marked off; no comma before -que/aut joining words that share the verb; note 43:7 checked (Hebrew has no verb, LXX ἑώρακας), at its word
    **Apply:** `Ezek.43.7` la: `“Homō` → `“Homō,`
    **Apply:** `Ezek.43.7` la: `ipsī,` → `ipsī`
    **Apply:** `Ezek.43.7` la: `impudīcitiā,` → `impudīcitiā`

522. **43:8** (punct) 2.4 no commas between object, dative and verb; no comma after the conjunction before the two-word ablative absolute
    **Apply:** `Ezek.43.8` la: `līmina,` → `līmina`
    **Apply:** `Ezek.43.8` la: `līminī,` → `līminī`
    **Apply:** `Ezek.43.8` la: `ideōque,` → `ideōque`
    **Apply:** `Ezek.43.8` la: `mē,` → `mē`

523. **43:9** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ezek.43.9` la: `impudīcitiam,` → `impudīcitiam`

524. **43:16** (punct) 4B no comma in short tum … tum
    **Apply:** `Ezek.43.16` la: `longitūdine,` → `longitūdine`

525. **43:20** (punct) 2.4 no comma before et joining objects of intingās
    **Apply:** `Ezek.43.20` la: `versūrās,` → `versūrās`

526. **43:23** (punct) 2.4 no comma before et joining objects
    **Apply:** `Ezek.43.23` la: `integrum, et` → `integrum et`

527. **43:25** (punct) 2.4 no commas in the pair that shares fīet
    **Apply:** `Ezek.43.25` la: `bovīnō,` → `bovīnō`
    **Apply:** `Ezek.43.25` la: `pecore,` → `pecore`

528. **43:27** (punct) 2.4 no comma before et joining objects of facient
    **Apply:** `Ezek.43.27` la: `victimās,` → `victimās`

529. **44:2** (punct) 2.2 ; before nam
    **Apply:** `Ezek.44.2` la: `ingrediētur:` → `ingrediētur;`

530. **44:5** (punct) 4B tum … tum
    **Apply:** `Ezek.44.5` la: `templī,` → `templī`

531. **44:11** (punct) 4B tum … tum; colon leading into nothing → ;
    **Apply:** `Ezek.44.11` la: `solidās,` → `solidās`
    **Apply:** `Ezek.44.11` la: `hostiās:` → `hostiās;`

532. **44:17** (punct) 2.4 no comma before aut joining phrases
    **Apply:** `Ezek.44.17` la: `portīs,` → `portīs`

533. **44:23** (punct) 2.4 comma before the indirect question
    **Apply:** `Ezek.44.23` la: `meōs` → `meōs,`

534. **44:25** (punct) 4B single-word et list; ; before enim
    **Apply:** `Ezek.44.25` la: `patre,` → `patre`
    **Apply:** `Ezek.44.25` la: `mātre,` → `mātre`
    **Apply:** `Ezek.44.25` la: `fīliō,` → `fīliō`
    **Apply:** `Ezek.44.25` la: `fīliā,` → `fīliā`
    **Apply:** `Ezek.44.25` la: `frātre,` → `frātre`
    **Apply:** `Ezek.44.25` la: `habuerit:` → `habuerit;`

535. **44:26** (punct) 2.4 no comma between the prepositional phrase and its verb; verse-final colon leading into no speech → ;
    **Apply:** `Ezek.44.26` la: `pūrificātiōnem,` → `pūrificātiōnem`
    **Apply:** `Ezek.44.26` la: `agent:` → `agent;`

536. **44:29** (punct) 2.4 no comma in the et list, none between subject and verb
    **Apply:** `Ezek.44.29` la: `piācula,` → `piācula`
    **Apply:** `Ezek.44.29` la: `dēvōta,` → `dēvōta`

537. **44:30** (punct) 2.4 no comma before -que joining two subjects of erunt
    **Apply:** `Ezek.44.30` la: `prīmitiæ,` → `prīmitiæ`

538. **45:2** (punct) 4B tum … tum; no comma between subject and verb
    **Apply:** `Ezek.45.2` la: `longitūdinem,` → `longitūdinem`
    **Apply:** `Ezek.45.2` la: `quadrātum,` → `quadrātum`

539. **45:4** (punct) 4B short et … et
    **Apply:** `Ezek.45.4` la: `locum,` → `locum`

540. **45:5** (punct) 2.4 no comma between two subjects or before the verb
    **Apply:** `Ezek.45.5` la: `longitūdō,` → `longitūdō`
    **Apply:** `Ezek.45.5` la: `lātitūdō,` → `lātitūdō`

541. **45:9** (punct) 2.2 colons between parallel commands → ;
    **Apply:** `Ezek.45.9` la: `Isrāēlītārum:` → `Isrāēlītārum;`
    **Apply:** `Ezek.45.9` la: `facite:` → `facite;`

542. **45:12** (punct) 4B short et list (numbers 20, 25, 15 = Hebrew)
    **Apply:** `Ezek.45.12` la: `Vīgintī,` → `Vīgintī`
    **Apply:** `Ezek.45.12` la: `quīnque,` → `quīnque`

543. **45:14** (punct) 2.2 ; before nam
    **Apply:** `Ezek.45.14` la: `facientibus:` → `facientibus;`

544. **45:15** (punct) 4B short et list
    **Apply:** `Ezek.45.15` la: `dēstinābitur,` → `dēstinābitur`
    **Apply:** `Ezek.45.15` la: `sacrificiō,` → `sacrificiō`

545. **45:19** (punct) verse-final colon leading into no speech (45:20 itidemque) → ;
    **Apply:** `Ezek.45.19` la: `ātriī:` → `ātriī;`

546. **45:23** (punct) 2.4 no comma before -que joining two ablatives
    **Apply:** `Ezek.45.23` la: `taurīs,` → `taurīs`

547. **45:24** (punct) 2.4 no comma before et joining objects of faciet
    **Apply:** `Ezek.45.24` la: `taurōs,` → `taurōs`

548. **45:25** (punct) 4B tum … tum
    **Apply:** `Ezek.45.25` la: `piāculō,` → `piāculō`
    **Apply:** `Ezek.45.25` la: `sacrificiō,` → `sacrificiō`
    **Apply:** `Ezek.45.25` la: `fertō,` → `fertō`

549. **46:1** (punct) 2.2 colon between contrasting clauses → ;
    **Apply:** `Ezek.46.1` la: `profēstīs:` → `profēstīs;`

550. **46:2** (punct) 2.4 no comma before et joining objects
    **Apply:** `Ezek.46.2` la: `sacrificium,` → `sacrificium`

551. **46:3** (punct) 2.4 no commas between verb and object
    **Apply:** `Ezek.46.3` la: `portæ,` → `portæ`
    **Apply:** `Ezek.46.3` la: `novilūniīs,` → `novilūniīs`

552. **46:4** (punct) 2.4 no comma before et joining two subjects
    **Apply:** `Ezek.46.4` la: `integrī,` → `integrī`

553. **46:6** (punct) 2.4 no comma between an adverbial phrase and the verb; 4B et list
    **Apply:** `Ezek.46.6` la: `novilūniī,` → `novilūniī`
    **Apply:** `Ezek.46.6` la: `bōs, integer,` → `bōs integer`
    **Apply:** `Ezek.46.6` la: `agnī,` → `agnī`

554. **46:7** (punct) 4B short et list
    **Apply:** `Ezek.46.7` la: `taurōs,` → `taurōs`
    **Apply:** `Ezek.46.7` la: `arietem,` → `arietem`

555. **46:10** (punct) 2.4 no comma after et before the ablative absolute (5A); the two-word ablative absolutes fused with their verbs, alike
    **Apply:** `Ezek.46.10` la: `eōs,` → `eōs`
    **Apply:** `Ezek.46.10` la: `intrantibus, intrābit, et, exeuntibus,` → `intrantibus intrābit et exeuntibus`

556. **46:11** (punct) 2.4 no comma between verb and subject; 4B et list
    **Apply:** `Ezek.46.11` la: `sollemnibus,` → `sollemnibus`
    **Apply:** `Ezek.46.11` la: `taurum,` → `taurum`
    **Apply:** `Ezek.46.11` la: `arietem,` → `arietem`

557. **46:12** (punct) 2.4 no comma before aut; colon → ;
    **Apply:** `Ezek.46.12` la: `suum solidum sacrificium, aut prō` → `suum solidum sacrificium aut prō`
    **Apply:** `Ezek.46.12` la: `sabbatī:` → `sabbatī;`

558. **46:15** (punct) 4B et list; no commas between verb and object
    **Apply:** `Ezek.46.15` la: `agnō,` → `agnō`
    **Apply:** `Ezek.46.15` la: `fertō,` → `fertō`
    **Apply:** `Ezek.46.15` la: `oleō,` → `oleō`
    **Apply:** `Ezek.46.15` la: `mātūtīnīs,` → `mātūtīnīs`

559. **46:20** (punct) 2.4 no comma between the gerund phrase and the object of its clause
    **Apply:** `Ezek.46.20` la: `exterius,` → `exterius`

560. **47:4** (punct) 2.2 colon → ;
    **Apply:** `Ezek.47.4` la: `pertingēbat:` → `pertingēbat;`

561. **47:5** (punct) 2.4 comma before the relative
    **Apply:** `Ezek.47.5` la: `erat` → `erat,`

562. **47:6** (punct) 2.4 vocative marked off
    **Apply:** `Ezek.47.6` la: `“Vidēsne` → `“Vidēsne,`

563. **47:12** (punct) 4B short et … et
    **Apply:** `Ezek.47.12` la: `ēsuī,` → `ēsuī`

564. **47:14** (punct) 2.4 no commas inside the acc.+inf.
    **Apply:** `Ezek.47.14` la: `mē,` → `mē`
    **Apply:** `Ezek.47.14` la: `esse,` → `esse`

565. **48:1** (punct) 2.5 no capital after a colon
    **Apply:** `Ezek.48.1` la: `Ab` → `ab`

566. **48:10** (punct) 2.2 list items with commas of their own → ; (numbers = Hebrew)
    **Apply:** `Ezek.48.10` la: `quīnque mīllium: ab` → `quīnque mīllium; ab`
    **Apply:** `Ezek.48.10` la: `decem mīllium: ab ortū` → `decem mīllium; ab ortū`
    **Apply:** `Ezek.48.10` la: `decem mīllium: ab austrō` → `decem mīllium; ab austrō`

567. **48:13** (punct) 2.4 asyndeton: comma between the two members
    **Apply:** `Ezek.48.13` la: `mīllia lātitūdinis` → `mīllia, lātitūdinis`

568. **48:16** (punct) 4B et list
    **Apply:** `Ezek.48.16` la: `merīdiānō,` → `merīdiānō`
    **Apply:** `Ezek.48.16` la: `orientālī,` → `orientālī`

569. **48:17** (punct) 2.4 no comma before et in A, B et C; none between the phrase and the subject
    **Apply:** `Ezek.48.17` la: `oriente,` → `oriente`
    **Apply:** `Ezek.48.17` la: `occidente,` → `occidente`

570. **48:18** (punct) 2.4 comma before the relative
    **Apply:** `Ezek.48.18` la: `autem` → `autem,`

571. **48:31** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Ezek.48.31` la: `Jūdæa,` → `Jūdæa`

572. **48:32** (punct) 2.4 A, B et C
    **Apply:** `Ezek.48.32` la: `Benjamītica,` → `Benjamītica`

573. **48:33** (punct) 2.4 A, B et C
    **Apply:** `Ezek.48.33` la: `Issāchariāna,` → `Issāchariāna`

574. **48:34** (punct) 2.4 A, B et C
    **Apply:** `Ezek.48.34` la: `Āsēriānam,` → `Āsēriānam`

575. **48:35** (punct) 2.2 colon → ; (contrast autem; 18,000 = Hebrew)
    **Apply:** `Ezek.48.35` la: `mīllium:` → `mīllium;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

576. **4:15** (para) change of speaker (Ezekiel 4:14 → God)
    **Apply:** `Ezek.4.15` la: `\v 15` → `\p \v 15`

577. **37:3** (para) 2.7 change of speaker inside the verse: \p before Cui ego
    **Apply:** `Ezek.37.3` la: `ossa?”` → `ossa?” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 77. They are paragraph breaks at changes of speaker or scene where the NRSVue breaks (14:21, 15:6, chapter 18, chapter 23, 37:24, chapters 40–41, 43:10, 43:13 …), brackets turned to commas where nothing piles up, new sentences after *inquit*, one ? for a run of questions, the 37:26–27 move of *pōnamque … in sempiternum* to verse 26 (word order unchanged), forms the readers doubted (25:9 *Cariathaimō*, 27:11 *Gamadiīque*, 27:24 *cedrātīs*, 29:3 *tēmet ipsō*, 34:10 *sēmetipsōs*), 43:11 *fōrmās* (a macron, held only because it was marked punct) and 48:20 *vīcēna quīna* split from *vicenaquina*.

Words checked and kept: 8:2 fire above, brightness below (1554 canvas 490 the same); 21:7 *omne et cor* (as 1738 prints); 45:19 *āræ altāris* (1554 OCR *aræ altaris*, canvas 514); 40:49 *decem* (Castellio's number; Hebrew 11); 36:10 *frequentem* (not found in 1554's OCR; not seen on a page); 1:24 *ut præpotentem sonitum* (1738 so; the Latin reads); 33:25's and 36:1's quotation closing before the message (the book's convention). Open for Nathan: Hazar-enan in two unharmonized forms (47:17 *Hazarenon*, 48:1 *Hazerenane*; Numbers *Hazarēnāne*); the 22:25 note's modern-opinion clause; 30:21 *frangam* against the Hebrew past.

578. **2:5** (punct) paren flag: brackets round the aside → commas (edge); no comma before the acc.+inf.
    **Apply:** `Ezek.2.5` la: `(ut` → `ut`
    **Apply:** `Ezek.2.5` la: `contumāx,)` → `contumāx,`
    **Apply:** `Ezek.2.5` la: `intellegent,` → `intellegent`

579. **2:8** (punct,para) 2.2 colons → ; (high); para at 2:8 where the charge turns to the scroll, as the NRSVue, speech reopened with “ (edge)
    **Apply:** `Ezek.2.8` la: `\v 8 Tū` → `\p \v 8 “Tū`
    **Apply:** `Ezek.2.8` la: `ēloquor:` → `ēloquor;`
    **Apply:** `Ezek.2.8` la: `contumācī:` → `contumācī;`

580. **5:9** (punct) 4B short neque … neque; comma closes the relative so ob … flāgitia goes with faciam, as the Hebrew (edge: attachment)
    **Apply:** `Ezek.5.9` la: `fēcī,` → `fēcī`
    **Apply:** `Ezek.5.9` la: `deinceps` → `deinceps,`

581. **6:11** (punct) 2.1 ! after the interjection standing as a sentence; colon after it leads into the phrase super … flāgitiīs → none (edge)
    **Apply:** `Ezek.6.11` la: `“Āh”:` → `“Āh!”`

582. **8:17** (punct) paren flag: brackets round ut vidēs → commas, none after et (5A) (edge); new sentence after inquit, as 8:15 (edge); no comma before the infinitive (high)
    **Apply:** `Ezek.8.17` la: `mihi:` → `mihi.`
    **Apply:** `Ezek.8.17` la: `generī,` → `generī`
    **Apply:** `Ezek.8.17` la: `et, (ut vidēs,)` → `et ut vidēs,`

583. **12:11** (punct) 2.2 of two explanatory colons the first → ; (edge: either could announce)
    **Apply:** `Ezek.12.11` la: `prōdigiō:` → `prōdigiō;`

584. **12:19** (slip,punct) S (high): terrā → terra, the subject of dērelinquātur (1738 ter-/ra, leaf 955 col. 0 lines 40–41); edge: full stop before the oracle → colon, Et → et (as 7:5 Sīc dīcit Dominus Jōva:)
    **Apply:** `Ezek.12.19` la: `incolunt. Et` → `incolunt: et`
    **Apply:** `Ezek.12.19` la: `terrā ab` → `terra ab`

585. **14:21** (slip,punct,para,quote) S: grātia → grātiā (high); no comma before et; verse-final colon closing the cum clause before 14:22 tamen → , (high); edge: \p where the NRSVue breaks and the Latin turns to Jerusalem, the speech reopening “
    **Apply:** `Ezek.14.21` la: `\v 21 Enimvērō` → `\p \v 21 “Enimvērō`
    **Apply:** `Ezek.14.21` la: `ferās,` → `ferās`
    **Apply:** `Ezek.14.21` la: `grātia:` → `grātiā,`

586. **15:6** (para,quote) edge: \p where the NRSVue breaks (the parable's application), the speech reopening “
    **Apply:** `Ezek.15.6` la: `\v 6 Ergō` → `\p \v 6 “Ergō`

587. **16:23** (punct) paren flag: brackets kept round the aside (as commas they would pile up), their inner commas taken off as Isa's (sēsē enim scīre)
    **Apply:** `Ezek.16.23` la: `scelera,` → `scelera`
    **Apply:** `Ezek.16.23` la: `Jōva,)` → `Jōva)`

588. **16:33** (punct) edge: verse-final colon → , taking 16:34 sitque as part of the ut clause (; if it is a main clause)
    **Apply:** `Ezek.16.33` la: `undique:` → `undique,`

589. **16:49** (form,punct) form: victus → victūs (genitive, high); no comma before -que (high); colon closing the cum clause → , (high); edge: cum read as the conjunction with habērent and tum … tum a short list (4B), no comma after quod (5A)
    **Apply:** `Ezek.16.49` la: `ipsa,` → `ipsa`
    **Apply:** `Ezek.16.49` la: `fīliæ,` → `fīliæ`
    **Apply:** `Ezek.16.49` la: `victus saturitātem,` → `victūs saturitātem`
    **Apply:** `Ezek.16.49` la: `habērent:` → `habērent,`

590. **16:57** (punct) edge: the quæ clause of 16:56 leads to the main clause tū … luēs in 16:58; verse-final colon → , (with 16:58)
    **Apply:** `Ezek.16.57` la: `dēspicantur:` → `dēspicantur,`

591. **16:58** (punct) edge: Tū → tū, the main clause of the sentence from 16:56 (with 16:57)
    **Apply:** `Ezek.16.58` la: `Tū` → `tū`

592. **17:5** (punct) paren flag: brackets round the relative clause → commas (decision 101)
    **Apply:** `Ezek.17.5` la: `(quod` → `quod`
    **Apply:** `Ezek.17.5` la: `dēsūmpserat,)` → `dēsūmpserat,`

593. **17:9** (form,punct) form: vitium → vītium (of the vines), in ea tollenda → in eā tollendā (ablative) (high); no comma between subject and verb, none after ut before the ablative absolute (5A) (high); edge: paren flag, brackets round inquiēs → commas
    **Apply:** `Ezek.17.9` la: `(inquiēs,)` → `inquiēs,`
    **Apply:** `Ezek.17.9` la: `aquila,` → `aquila`
    **Apply:** `Ezek.17.9` la: `ut,` → `ut`
    **Apply:** `Ezek.17.9` la: `vitium` → `vītium`
    **Apply:** `Ezek.17.9` la: `ea tollenda` → `eā tollendā`

594. **17:24** (punct,para) 2.4 no comma before the acc.+inf.; colon → ; (high); edge: \b off, the stanza break falls inside Castellio's sentence from 17:22 (the NRSVue runs 22–24 as one stanza)
    **Apply:** `Ezek.17.24` la: `\b \q1 \v 24` → `\q1 \v 24`
    **Apply:** `Ezek.17.24` la: `arborēs,` → `arborēs`
    **Apply:** `Ezek.17.24` la: `virefacere:` → `virefacere;`

595. **18:5** (para,quote) edge: \p where the NRSVue breaks (the righteous man), the speech reopening “
    **Apply:** `Ezek.18.5` la: `\v 5 Ac` → `\p \v 5 “Ac`

596. **18:14** (para,quote) edge: \p where the NRSVue breaks (the third generation), the speech reopening “; the paragraph 10–23 runs over 250 words
    **Apply:** `Ezek.18.14` la: `\v 14 Rūrsum` → `\p \v 14 “Rūrsum`

597. **18:19** (punct,para,quote) 2.2 second colon → ; (high); edge: \p where the NRSVue breaks (the objection), the speech reopening “
    **Apply:** `Ezek.18.19` la: `\v 19 Quod` → `\p \v 19 “Quod`
    **Apply:** `Ezek.18.19` la: `obiit:` → `obiit;`

598. **18:21** (punct,para,quote) colon after the sī clause → , and verse-final , → ; before 22's new clause (high); edge: \p where the NRSVue breaks (the wicked who turns), the speech reopening “
    **Apply:** `Ezek.18.21` la: `\v 21 Quod` → `\p \v 21 “Quod`
    **Apply:** `Ezek.18.21` la: `fēcerit:` → `fēcerit,`
    **Apply:** `Ezek.18.21` la: `moriētur,` → `moriētur;`

599. **18:25** (para,quote) edge: \p where the NRSVue breaks (the people's objection), the speech reopening “
    **Apply:** `Ezek.18.25` la: `\v 25 Et` → `\p \v 25 “Et`

600. **18:30** (punct,para) the vocative belongs to jūdicābō: colon → ,; after inquit a new sentence, capital (high); edge: \p where the NRSVue breaks (the call to repent), the speech reopening “
    **Apply:** `Ezek.18.30` la: `\v 30 Itaque` → `\p \v 30 “Itaque`
    **Apply:** `Ezek.18.30` la: `jūdicābō:` → `jūdicābō,`
    **Apply:** `Ezek.18.30` la: `Jōva: “redīte,` → `Jōva. “Redīte,`

601. **18:32** (punct) edge: a new sentence after inquit (the first sentence complete), colon → . and capital
    **Apply:** `Ezek.18.32` la: `Jōva: “revocāte` → `Jōva. “Revocāte`

602. **19:2** (punct) 2.4 the apposition leæna … leōnēs marked off both sides (the lone comma stood between subject and verb)
    **Apply:** `Ezek.19.2` la: `māter` → `māter,`

603. **20:4** (punct) after-? flags: the repeated question is one sentence with one ? (as 22:2), the stray vocative homō. joined to it; Scelera begins the next sentence
    **Apply:** `Ezek.20.4` la: `iīs?` → `iīs,`
    **Apply:** `Ezek.20.4` la: `patrōcinēris? homō.` → `patrōcinēris, homō?`

604. **20:9** (punct) paren flag: brackets kept (as commas they would pile up round the nested relatives), their edge commas taken off as r3's 16:23
    **Apply:** `Ezek.20.9` la: `causā,` → `causā`
    **Apply:** `Ezek.20.9` la: `innōtueram,)` → `innōtueram),`

605. **20:31** (punct) colon at the joint of the ironic question → ; (it announces nothing; edge, as the question runs 20:30–31)
    **Apply:** `Ezek.20.31` la: `contāminātī:` → `contāminātī;`

606. **20:49** (punct) the speech has its inquam, so commas round it, no colon (rule card; Exod 5:17); comma inside the closing mark as the book's majority ,” inquit
    **Apply:** `Ezek.20.49` la: `ego:` → `ego,`
    **Apply:** `Ezek.20.49` la: `Jōva”,` → `Jōva,”`

607. **21:9** (punct) the oracle formula takes its colon as everywhere else in the book (comma before the poem)
    **Apply:** `Ezek.21.9` la: `Jōva,` → `Jōva:`

608. **21:15** (punct) 2.1 ! after the exclamation opened by heu (Hebrew אָח)
    **Apply:** `Ezek.21.15` la: `acūtī.` → `acūtī!`

609. **21:26** (punct) paren flag: brackets round the formula → commas (as r3 17:9); colons announcing nothing → ; (high)
    **Apply:** `Ezek.21.26` la: `(sīc` → `sīc`
    **Apply:** `Ezek.21.26` la: `Jōva,)` → `Jōva,`
    **Apply:** `Ezek.21.26` la: `corōnam:` → `corōnam;`
    **Apply:** `Ezek.21.26` la: `sit:` → `sit;`

610. **21:28** (punct) paren flag: (inquiēs,) → , inquiēs, (as r3 17:9); no comma before ac joining two gerunds (high)
    **Apply:** `Ezek.21.28` la: `(inquiēs,)` → `inquiēs,`
    **Apply:** `Ezek.21.28` la: `perimendum,` → `perimendum`

611. **23:5** (para) NRSVue breaks at 5 and the Latin turns to Oholah's story (new sentence); speech of 23:2 reopens with “
    **Apply:** `Ezek.23.5` la: `\v 5 Tabernaculana` → `\p \v 5 “Tabernaculana`

612. **23:11** (para) NRSVue breaks at 11 and the Latin turns to Oholibah (new sentence); speech reopens with “
    **Apply:** `Ezek.23.11` la: `\v 11 Eō` → `\p \v 11 “Eō`

613. **23:36** (punct) after-? flag: Quīn begins a new sentence, capital (high); edge: the speech has its inquit, so a comma, not a colon, before it (rule card), and ,” inquit
    **Apply:** `Ezek.23.36` la: `Jōva: “Homō”,` → `Jōva, “Homō,”`
    **Apply:** `Ezek.23.36` la: `quīn` → `Quīn`

614. **23:40** (para) NRSVue breaks at 40 and Jam vērō turns to a new charge (new sentence); speech of 23:36 reopens with “
    **Apply:** `Ezek.23.40` la: `\v 40 Jam` → `\p \v 40 “Jam`

615. **23:43** (para,punct) edge: \p where the NRSVue breaks (God's reflection, a new sentence), speech reopens with “; 5A no comma after Ac, none before the acc.+inf., the ablative absolute closed by a comma, verse-final colon before the main clause adīvērunt → , (high)
    **Apply:** `Ezek.23.43` la: `\v 43 Ac,` → `\p \v 43 “Ac`
    **Apply:** `Ezek.23.43` la: `cōgitante,` → `cōgitante`
    **Apply:** `Ezek.23.43` la: `scortātūrōs:` → `scortātūrōs,`

616. **23:46** (para) NRSVue breaks at 46, the sentence closing the speech and opening the sentence; speech reopens with “
    **Apply:** `Ezek.23.46` la: `\v 46 Sīc` → `\p \v 46 “Sīc`

617. **24:2** (punct) paren flag: brackets kept round the whole main clause (as commas it would splice), their edge commas taken off as r3's 16:23
    **Apply:** `Ezek.24.2` la: `diēī,` → `diēī`
    **Apply:** `Ezek.24.2` la: `Hierosolymam,)` → `Hierosolymam)`

618. **24:11** (slip) S?: cōnsūmpta spūma reads as an ablative absolute (the scum consumed; Hebrew תִּתֻּם חֶלְאָתָהּ) → cōnsūmptā spūmā; edge, a loose nominative is possible
    **Apply:** `Ezek.24.11` la: `cōnsūmpta spūma.` → `cōnsūmptā spūmā.`

619. **24:19** (para) NRSVue breaks at 19, the people's request and Ezekiel's direct reply (24:20), a new sentence
    **Apply:** `Ezek.24.19` la: `\v 19` → `\p \v 19`

620. **24:27** (punct) paren flag: brackets round the ablative absolute → commas (edge); no comma before the acc.+inf. (high)
    **Apply:** `Ezek.24.27` la: `(apertō` → `apertō`
    **Apply:** `Ezek.24.27` la: `tuō,)` → `tuō,`
    **Apply:** `Ezek.24.27` la: `scientque,` → `scientque`

621. **25:9** (form,punct) 2.4 no comma before et in A, B et C; edge: Cariathaimo → Cariathaimō (ablative after ā … vidēlicet; a name, Claude to confirm)
    **Apply:** `Ezek.25.9` la: `Baalmeone,` → `Baalmeone`
    **Apply:** `Ezek.25.9` la: `Cariathaimo,` → `Cariathaimō,`

622. **25:14** (punct) flag paren: brackets kept (commas would pile up with two ut clauses), their edge commas off (as r4 20:9); no comma before the acc.+inf.
    **Apply:** `Ezek.25.14` la: `Isrāēlītās,` → `Isrāēlītās`
    **Apply:** `Ezek.25.14` la: `mea,)` → `mea),`
    **Apply:** `Ezek.25.14` la: `sciātur,` → `sciātur`

623. **26:15** (punct) flag paren: brackets round the cum clause → commas
    **Apply:** `Ezek.26.15` la: `(cum` → `cum`
    **Apply:** `Ezek.26.15` la: `cædēs,)` → `cædēs,`

624. **27:11** (form,punct) 2.4 ablative absolute marked off (as 27:10 quī, suspēnsīs); edge: Gamadiique → Gamadiīque (nom. pl. -iī as Āradiī; a name, Claude to confirm)
    **Apply:** `Ezek.27.11` la: `Gamadiique` → `Gamadiīque`
    **Apply:** `Ezek.27.11` la: `quī` → `quī,`

625. **27:12** (punct) 2.4 detached apposition īnstitōrēs tuī marked off both sides (as 27:13, 27:17)
    **Apply:** `Ezek.27.12` la: `Cilicēs` → `Cilicēs,`

626. **27:16** (punct) 2.4 detached apposition tuī negōtiātōrēs marked off; no comma between the phrase and the object list
    **Apply:** `Ezek.27.16` la: `Syrī` → `Syrī,`
    **Apply:** `Ezek.27.16` la: `negōtiātōrēs` → `negōtiātōrēs,`
    **Apply:** `Ezek.27.16` la: `multitūdinem,` → `multitūdinem`

627. **27:24** (form) form: cedratis → cedrātīs (ablative plural with cōnstrictīs; participle from cedrus; lexicon knows no form, Claude to confirm)
    **Apply:** `Ezek.27.24` la: `cedratis,` → `cedrātīs,`

628. **27:25** (punct) 2.4 no comma before et joining the two participle phrases, none between the object and its verb subdūcent (27:26)
    **Apply:** `Ezek.27.25` la: `replētam,` → `replētam`
    **Apply:** `Ezek.27.25` la: `glōriōsissimam,` → `glōriōsissimam`

629. **28:5** (punct) flag paren: brackets round the relative → commas (edge); verse-final colon closing the quoniam clauses → , (main clause proptereā 28:6)
    **Apply:** `Ezek.28.5` la: `(quæ` → `quæ`
    **Apply:** `Ezek.28.5` la: `sapientia,)` → `sapientia,`
    **Apply:** `Ezek.28.5` la: `es:` → `es,`

630. **29:3** (form) form: temetipso → tēmet ipsō (macrons; the settled books mostly write tēmet ipsō/ipsum apart, 2 Esdras and Exodus; Sirach joins tēmetipsō: division edge)
    **Apply:** `Ezek.29.3` la: `temetipso` → `tēmet ipsō`

631. **29:9** (form,punct) form: teipso → tē ipsō (macrons; division as Acts 26:1, John 8:13); 2.4 no commas round the acc.+inf.; 2.3 colon before quoniam → ,
    **Apply:** `Ezek.29.9` la: `sciēturque,` → `sciēturque`
    **Apply:** `Ezek.29.9` la: `Jōvam:` → `Jōvam,`
    **Apply:** `Ezek.29.9` la: `tū,` → `tū`
    **Apply:** `Ezek.29.9` la: `habēre,` → `habēre`
    **Apply:** `Ezek.29.9` la: `teipso factum,` → `tē ipsō factum`

632. **30:2** (punct) formula's colon (as r4 21:9); ! after heu (Hebrew הָהּ; 2.1)
    **Apply:** `Ezek.30.2` la: `Jōva,` → `Jōva:`
    **Apply:** `Ezek.30.2` la: `diem:` → `diem!`

633. **30:3** (punct) capital after the ! of 30:2 (with 30:2)
    **Apply:** `Ezek.30.3` la: `nam` → `Nam`

634. **32:25** (punct) edge: cum dēgressīs in tartara is one phrase (as 32:24, 32:30); the comma inside it moved to before the participle phrase inter occīsōs positī
    **Apply:** `Ezek.32.25` la: `dederint,` → `dederint`
    **Apply:** `Ezek.32.25` la: `dēgressīs,` → `dēgressīs`
    **Apply:** `Ezek.32.25` la: `tartara` → `tartara,`

635. **33:17** (punct) 2.4 no comma before the acc.+inf.; flag after ?: the cum clause belongs to the question, so one ? at its end (edge)
    **Apply:** `Ezek.33.17` la: `tuī,` → `tuī`
    **Apply:** `Ezek.33.17` la: `ratiōnem?` → `ratiōnem,`
    **Apply:** `Ezek.33.17` la: `cōnstet.` → `cōnstet?`

636. **33:31** (punct) flag paren: brackets round the aside → commas (edge); 2.4 no comma between the subject meī and audiunt
    **Apply:** `Ezek.33.31` la: `(quōmodo` → `quōmodo`
    **Apply:** `Ezek.33.31` la: `fit,)` → `fit,`
    **Apply:** `Ezek.33.31` la: `meī,` → `meī`

637. **34:10** (form) form (edge): semetipsos → sēmetipsōs (sē-met, ipsōs; left unmarked in phase 2 for want of a lexicon answer; the only instance)
    **Apply:** `Ezek.34.10` la: `semetipsos,` → `sēmetipsōs,`

638. **36:1** (quote) quote (edge): the charge closed before the message, the book's convention (34:2, 35:2 …dīcitō”:); the message unquoted
    **Apply:** `Ezek.36.1` la: `dīc:` → `dīc”:`
    **Apply:** `Ezek.36.1` la: `dicta.”` → `dicta.`

639. **36:6** (punct) 2.4 no comma before -que joining the datives; edge: colon before the quoniam clause, which belongs to 36:7's main clause (hanc, inquam, ob causam) → . and a capital
    **Apply:** `Ezek.36.6` la: `collibus,` → `collibus`
    **Apply:** `Ezek.36.6` la: `loquor: quoniam` → `loquor. Quoniam`

640. **37:23** (punct) paren flag: brackets round the relative clause → commas, no comma after ac (edge); A, B et C without comma before et (high)
    **Apply:** `Ezek.37.23` la: `obscēnitātibus,` → `obscēnitātibus`
    **Apply:** `Ezek.37.23` la: `eōs,` → `eōs`
    **Apply:** `Ezek.37.23` la: `(in` → `in`
    **Apply:** `Ezek.37.23` la: `peccāverint,)` → `peccāverint,`

641. **37:24** (para,punct) \p: NRSVue breaks at 24, the Latin turns to David the king (edge); participle phrase marked off (high)
    **Apply:** `Ezek.37.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Ezek.37.24` la: `cūnctīque` → `cūnctīque,`

642. **37:26** (move) **Words changed without a slip or form kind.** move: pōnamque … in sempiternum to 26, where the Hebrew (וְנָתַתִּי אֶת־מִקְדָּשִׁי בְּתוֹכָם לְעוֹלָם) and KJV have it; same sentence, words and order unchanged
    **Apply:** `Ezek.37.26` la: `augēbō,` → `augēbō, pōnamque inter eōs meum fānum in sempiternum,`

643. **37:27** (move) **Words changed without a slip or form kind.** move: see 37:26; 27 begins at Hebrew 27 (מִשְׁכָּנִי = habitātiōnem)
    **Apply:** `Ezek.37.27` la: `pōnamque inter eōs meum fānum in sempiternum, et` → `et`

644. **40:31** (punct) colon → ; (high); verse end , → . to end Castellio's 40:28–31 sentence where the NRSVue breaks at the east gate (edge, with 40:32)
    **Apply:** `Ezek.40.31` la: `pertinentibus:` → `pertinentibus;`
    **Apply:** `Ezek.40.31` la: `gradūs,` → `gradūs.`

645. **40:32** (para,punct) new paragraph at the east gate (NRSVue 32; the Latin turns): capital Item, with 40:31's full stop
    **Apply:** `Ezek.40.32` la: `\v 32 item` → `\p \v 32 Item`

646. **40:35** (para) new paragraph at the north gate (NRSVue 35; a new sentence and place)
    **Apply:** `Ezek.40.35` la: `\v 35` → `\p \v 35`

647. **40:48** (para) new paragraph at the temple's vestibule (NRSVue 48; a new sentence and place)
    **Apply:** `Ezek.40.48` la: `\v 48` → `\p \v 48`

648. **41:12** (para,form) \p at the west building (NRSVue 12; edge); cōnsæptī (Gaffiot cōnsæptum, decision 18 as sæptum, circumsæptum in the same verse; high)
    **Apply:** `Ezek.41.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Ezek.41.12` la: `cōnsēptī` → `cōnsæptī`

649. **41:21** (para) new paragraph at the doorposts and altar (NRSVue 21; a new sentence and subject)
    **Apply:** `Ezek.41.21` la: `\v 21` → `\p \v 21`

650. **43:10** (para,quote,punct) edge: paragraph where the NRSVue breaks (the charge to show the house), the speech reopening with “; high: no comma after ut before the participle phrase (5A)
    **Apply:** `Ezek.43.10` la: `\v 10 Tū,` → `\p \v 10 “Tū,`
    **Apply:** `Ezek.43.10` la: `ut,` → `ut`

651. **43:11** (punct) **Words changed without a slip or form kind.** 4B short et … et list without commas; S: formās → fōrmās twice (fōrmam in the same verse, Gaffiot fōrma)
    **Apply:** `Ezek.43.11` la: `templī,` → `templī`
    **Apply:** `Ezek.43.11` la: `compositiōnem,` → `compositiōnem`
    **Apply:** `Ezek.43.11` la: `formās,` → `fōrmās,`
    **Apply:** `Ezek.43.11` la: `formās et` → `fōrmās et`

652. **43:13** (para,quote) paragraph where the NRSVue breaks (the altar), the Latin turns to the altar; the speech reopens with “
    **Apply:** `Ezek.43.13` la: `\v 13 Āræ` → `\p \v 13 “Āræ`

653. **43:19** (punct) paren flag: the brackets round the relative clause become commas (decision 101); prōgnātī phrase left unmarked inside the relative to keep commas from piling up (edge)
    **Apply:** `Ezek.43.19` la: `(quī,` → `quī`
    **Apply:** `Ezek.43.19` la: `prōgnātī,` → `prōgnātī`
    **Apply:** `Ezek.43.19` la: `ministrent,)` → `ministrent,`

654. **48:20** (form,punct) S high: in summa → in summā (adverbial ablative); edge: 1738 prints vicenaquina as one word (leaf 998 col 1 line 86), meaning vīcēna quīna (25,000 each way, Hebrew) — split and macronized; 4B tum … tum
    **Apply:** `Ezek.48.20` la: `summa` → `summā`
    **Apply:** `Ezek.48.20` la: `vicenaquina` → `vīcēna quīna`
    **Apply:** `Ezek.48.20` la: `longitūdine,` → `longitūdine`
