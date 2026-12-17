# Dan: the final audit's changes

Built by `python -m pipeline audit Dan --proposals` from the readers' verses (`data/review/audit/Dan/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:21** (slip,punct) S: ablative intellegentiā (parallel sapientiā; printed intelligentia, leaf 1001 col 0 line 36); no comma before et with shared verb; colon → ;
    **Apply:** `Dan.2.21` la: `sapientiā,` → `sapientiā`
    **Apply:** `Dan.2.21` la: `intellegentia:` → `intellegentiā;`

2. **5:7** (slip,punct) S: incollo → in collō (1738's line division in-/collo, dan1-12-phase2/p2.md; 5:16 in collō); 4B et … et; 2.2 colon before the proclamation hoc announces
    **Apply:** `Dan.5.7` la: `dīvīnōs,` → `dīvīnōs`
    **Apply:** `Dan.5.7` la: `Chaldæōs,` → `Chaldæōs`
    **Apply:** `Dan.5.7` la: `prōnūntiāvit,` → `prōnūntiāvit:`
    **Apply:** `Dan.5.7` la: `incollo` → `in collō`

3. **5:12** (slip,punct) capital flag: 1738's stop after imposuit (leaf 1008 col 0 line 47) is a misprint, the sentence runs on → comma; 2.4 no comma before the accusative and infinitive, none splitting the genitive of quality
    **Apply:** `Dan.5.12` la: `imposuit.` → `imposuit,`
    **Apply:** `Dan.5.12` la: `esset,` → `esset`
    **Apply:** `Dan.5.12` la: `ēnōdandīs,` → `ēnōdandīs`
    **Apply:** `Dan.5.12` la: `esse,` → `esse`

4. **7:19** (slip) S: exqui, rere → exquīrere (1738 comma for the hyphen, leaf 1011 col 0 lines 40–41); terribilisferreis → terribilis, ferreīs (1738 hyphen for the comma, lines 42–43); both documented dan1-12-phase2/p2.md
    **Apply:** `Dan.7.19` la: `exqui, rēre` → `exquīrere`
    **Apply:** `Dan.7.19` la: `terribilisferreis` → `terribilis, ferreīs`

5. **7:25** (slip) S: the second ad → et (1738 leaf 1011 col 1 l.70; 1554 canvas 524 OCR ad tempus & tempora & dimidium temporis)
    **Apply:** `Dan.7.25` la: `ad dīmidium` → `et dīmidium`

6. **7:27** (slip,punct) capital flag: 1738's stop after erit (leaf 1011 col 1 line 77) is a misprint inside the clause → removed
    **Apply:** `Dan.7.27` la: `erit.` → `erit`

7. **10:13** (slip,punct) S: 1738 prints regniPersici run together (leaf 1014 col 1 line 102; dan-orig-fixes keeps it in the printed text); apposition marked off
    **Apply:** `Dan.10.13` la: `regniPersici` → `rēgnī Persicī`
    **Apply:** `Dan.10.13` la: `Michāēl` → `Michāēl,`
    **Apply:** `Dan.10.13` la: `ducibus` → `ducibus,`

8. **11:17** (slip) S: 1738 misprint comitan-/bus (leaf 1016 col 0 lines 27–28) → comitantibus
    **Apply:** `Dan.11.17` la: `comitanbus` → `comitantibus`

9. **12:1** (slip,punct) S: 1738 misprint temporre (leaf 1017 col 0 line 46) → tempore; apposition marked off
    **Apply:** `Dan.12.1` la: `temporre` → `tempore`
    **Apply:** `Dan.12.1` la: `Michāēl` → `Michāēl,`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

10. **1:6** (form,punct) 2.4 no comma verb–subject; series A, B, C et D (1738 lost the comma at its line end); F: Āsarias → Āzarīās, the same man as 1:7, 1:11, 1:19, 2:17 (Āzarīās/-am/-æ/-ā); one name, one form (1738 leaf 999/1/77 prints Asarias)
    **Apply:** `Dan.1.6` la: `genere,` → `genere`
    **Apply:** `Dan.1.6` la: `Ananīās Misaēl,` → `Ananīās, Misaēl`
    **Apply:** `Dan.1.6` la: `Āsarias,` → `Āzarīās,`

11. **1:10** (form) S: case; the king, not God (elsewhere dominō meō rēgī, dominī meī rēgis)
    **Apply:** `Dan.1.10` la: `Dominum` → `dominum`

12. **4:16** (form,punct) S: brūto → brūtō (ablative with animō); 2.4 no comma before et, the phrases share animō
    **Apply:** `Dan.4.16` la: `prīvātus,` → `prīvātus`
    **Apply:** `Dan.4.16` la: `brūto` → `brūtō`

13. **5:10** (form,punct,para) S: coloremve → colōremve (colōr-, as 5:6, 5:9); 2.4 participle phrase marked off, vocative; 2.7 new speaker (the queen), NRSVue breaks
    **Apply:** `Dan.5.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Dan.5.10` la: `negōtium, rēgīna` → `negōtium rēgīna,`
    **Apply:** `Dan.5.10` la: `“Rēx` → `“Rēx,`
    **Apply:** `Dan.5.10` la: `coloremve` → `colōremve`

14. **6:18** (form,punct) S: incœnātus → incēnātus (Gaffiot; the text has cēnātiō 5:10, 1 Sam 9:22); stray comma inside the ablative absolute removed (1738 adhibitis,fidibus, leaf 1010 col 0 line 13)
    **Apply:** `Dan.6.18` la: `incœnātus,` → `incēnātus,`
    **Apply:** `Dan.6.18` la: `adhibitīs,` → `adhibitīs`

15. **10:21** (form) S: Michaēle → Michāēle, as Michāēl 10:13, 12:1 and settled 2 Chr 21:2 Michāēlem
    **Apply:** `Dan.10.21` la: `Michaēle` → `Michāēle`

16. **11:45** (form) S: marīa → maria (măria, pl. of mare; settled text maria 7×)
    **Apply:** `Dan.11.45` la: `marīa,` → `maria,`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

17. **7:9** (note,punct) note before the closing stop; 2.2 colon before the relative cujus → comma
    **Apply:** `Dan.7.9` la: `gerēbat.\f` → `gerēbat\f`
    **Apply:** `Dan.7.9` la: `7:21.\f*` → `7:21.\f*.`
    **Apply:** `Dan.7.9` la: `similī:` → `similī,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

18. **1:2** (punct) 2.4 participle phrase inlāta marked off
    **Apply:** `Dan.1.2` la: `vāsa` → `vāsa,`

19. **1:3** (punct) 2.4 apposition closed
    **Apply:** `Dan.1.3` la: `magistrō` → `magistrō,`

20. **1:5** (punct) 2.4 -que phrase, no commas; no comma after et before ablative absolute
    **Apply:** `Dan.1.5` la: `penū,` → `penū`
    **Apply:** `Dan.1.5` la: `pōtū,` → `pōtū`
    **Apply:** `Dan.1.5` la: `et,` → `et`

21. **1:7** (punct) 2.2 colons between list items → ;
    **Apply:** `Dan.1.7` la: `Baltasarem:` → `Baltasarem;`
    **Apply:** `Dan.1.7` la: `Sidracum:` → `Sidracum;`
    **Apply:** `Dan.1.7` la: `Misacum:` → `Misacum;`

22. **1:8** (punct) 2.4 no comma before the infinitive
    **Apply:** `Dan.1.8` la: `indūxit,` → `indūxit`

23. **1:9** (punct) 2.4 participle phrase marked off
    **Apply:** `Dan.1.9` la: `magister` → `magister,`

24. **1:11** (para,punct) 2.7 change of speaker (Daniel answers); 2.4 series
    **Apply:** `Dan.1.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Dan.1.11` la: `Misaēlī,` → `Misaēlī`

25. **1:12** (punct) 4B et…et short phrases
    **Apply:** `Dan.1.12` la: `cibum,` → `cibum`

26. **1:14** (punct) 2.4 participle phrase; 2.2 verse-final colon, narrative goes on → .
    **Apply:** `Dan.1.14` la: `ille` → `ille,`
    **Apply:** `Dan.1.14` la: `est:` → `est.`

27. **1:15** (punct) 2.5 new sentence; 4B et…et; no comma before comparative quam
    **Apply:** `Dan.1.15` la: `quibus` → `Quibus`
    **Apply:** `Dan.1.15` la: `lætiōrēs,` → `lætiōrēs`
    **Apply:** `Dan.1.15` la: `pinguiōrēs,` → `pinguiōrēs`

28. **1:18** (punct) 2.2 colon leads to nothing → ;
    **Apply:** `Dan.1.18` la: `addūcit:` → `addūcit;`

29. **1:19** (punct) no comma after et before ablative absolute
    **Apply:** `Dan.1.19` la: `et,` → `et`

30. **2:2** (punct) 2.4 series
    **Apply:** `Dan.2.2` la: `præstīgiātōrēs,` → `præstīgiātōrēs`

31. **2:4** (para,punct) 2.7 change of speaker; vocative; colon → ;
    **Apply:** `Dan.2.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Dan.2.4` la: `“Rēx` → `“Rēx,`
    **Apply:** `Dan.2.4` la: `vīve:` → `vīve;`

32. **2:5** (para,punct) 2.7 change of speaker; comma round an inquit speech (as 2:27)
    **Apply:** `Dan.2.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Dan.2.5` la: `respondēns:` → `respondēns,`

33. **2:6** (punct) 2.2 colon before the main clause after nisi/sīn → ,
    **Apply:** `Dan.2.6` la: `ostenderitis:` → `ostenderitis,`
    **Apply:** `Dan.2.6` la: `prōtuleritis:` → `prōtuleritis,`

34. **2:8** (para,punct) 2.7 change of speaker; no comma before acc.+inf.
    **Apply:** `Dan.2.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Dan.2.8` la: `ego,` → `ego`

35. **2:9** (punct) no comma before acc.+inf.
    **Apply:** `Dan.2.9` la: `sciam,` → `sciam`

36. **2:10** (para,punct) 2.7 change of speaker; ; or : before a dependent clause → ,; aut shared; verse-final colon → ; (estque follows)
    **Apply:** `Dan.2.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Dan.2.10` la: `expōnere:` → `expōnere,`
    **Apply:** `Dan.2.10` la: `dīvīnōve,` → `dīvīnōve`
    **Apply:** `Dan.2.10` la: `umquam:` → `umquam;`

37. **2:12** (para,punct) 2.7 new turn (NRSVue); no comma subject–verb
    **Apply:** `Dan.2.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Dan.2.12` la: `rēx,` → `rēx`

38. **2:16** (punct) 2.2 colon joining two verbs → ,
    **Apply:** `Dan.2.16` la: `adit:` → `adit,`

39. **2:19** (punct) 2.2 colon → ;
    **Apply:** `Dan.2.19` la: `arcānum:` → `arcānum;`

40. **2:23** (punct) vocative; colon → ,; no comma after conjunction before nested clause
    **Apply:** `Dan.2.23` la: `Tibi` → `Tibi,`
    **Apply:** `Dan.2.23` la: `Deus` → `Deus,`
    **Apply:** `Dan.2.23` la: `agō:` → `agō,`
    **Apply:** `Dan.2.23` la: `nunc,` → `nunc`

41. **2:25** (punct) no comma before acc.+inf.
    **Apply:** `Dan.2.25` la: `dīcit,` → `dīcit`

42. **2:26** (para,punct) 2.7 change of speaker; apposition marked off
    **Apply:** `Dan.2.26` la: `\v 26` → `\p \v 26`
    **Apply:** `Dan.2.26` la: `Daniēlem` → `Daniēlem,`
    **Apply:** `Dan.2.26` la: `Baltasarem` → `Baltasarem,`

43. **2:28** (punct) no comma subject–verb or before et with shared verb
    **Apply:** `Dan.2.28` la: `tuum,` → `tuum`
    **Apply:** `Dan.2.28` la: `vīsa,` → `vīsa`

44. **2:29** (punct) 2.2 colon → ;
    **Apply:** `Dan.2.29` la: `esset:` → `esset;`

45. **2:32** (punct) 2.2 list of clauses → ;
    **Apply:** `Dan.2.32` la: `probō:` → `probō;`
    **Apply:** `Dan.2.32` la: `argentea:` → `argentea;`
    **Apply:** `Dan.2.32` la: `aēnea:` → `aēnea;`

46. **2:33** (punct) 2.2 → ;
    **Apply:** `Dan.2.33` la: `ferreæ:` → `ferreæ;`

47. **2:34** (punct) no comma subject–object
    **Apply:** `Dan.2.34` la: `lapis,` → `lapis`

48. **2:35** (punct) 2.4 comparison tamquam … closed
    **Apply:** `Dan.2.35` la: `āreā` → `āreā,`

49. **2:38** (punct) no comma after ut before nested clause; series
    **Apply:** `Dan.2.38` la: `ut,` → `ut`
    **Apply:** `Dan.2.38` la: `pecorum,` → `pecorum`

50. **2:41** (punct) 2.2 colon after the quod clause → ,
    **Apply:** `Dan.2.41` la: `ferreōs:` → `ferreōs,`

51. **2:42** (punct) 2.2 colon after the quod clause → ,
    **Apply:** `Dan.2.42` la: `crētāceī:` → `crētāceī,`

52. **2:43** (punct) 2.2 colon after the quod clause and before dependent quōmodo → ,
    **Apply:** `Dan.2.43` la: `mixtum:` → `mixtum,`
    **Apply:** `Dan.2.43` la: `coalēscent:` → `coalēscent,`

53. **2:45** (punct) et joining two predicates with one verb
    **Apply:** `Dan.2.45` la: `vērum,` → `vērum`

54. **2:49** (punct) series; no comma object–verb
    **Apply:** `Dan.2.49` la: `Misacum,` → `Misacum`
    **Apply:** `Dan.2.49` la: `Abdenagonem,` → `Abdenagonem`

55. **3:1** (punct) apposition closed
    **Apply:** `Dan.3.1` la: `fīnibus` → `fīnibus,`

56. **3:3** (punct) 2.2 verse-final colon, the main clause follows in 3:4 → ,
    **Apply:** `Dan.3.3` la: `stārent:` → `stārent,`

57. **3:6** (punct) 2.2 colon before the main clause → ,
    **Apply:** `Dan.3.6` la: `fuerit:` → `fuerit,`

58. **3:7** (punct) 2.2 colon after simul ac clause → ,; series
    **Apply:** `Dan.3.7` la: `īnstrūmentōrum:` → `īnstrūmentōrum,`
    **Apply:** `Dan.3.7` la: `nātiōnēs,` → `nātiōnēs`

59. **3:8** (punct) 2.2 speech follows in 3:9 with no inquit → colon
    **Apply:** `Dan.3.8` la: `accūsārunt.` → `accūsārunt:`

60. **3:9** (punct) vocative
    **Apply:** `Dan.3.9` la: `“Rēx` → `“Rēx,`

61. **3:10** (punct) 2.2 the edict runs on in 3:11 → ,
    **Apply:** `Dan.3.10` la: `colossum:` → `colossum,`

62. **3:13** (para,punct) 2.7 change of speaker (NRSVue too); participle phrase marked off; no comma object–verb
    **Apply:** `Dan.3.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Dan.3.13` la: `Nabūchodonosor` → `Nabūchodonosor,`
    **Apply:** `Dan.3.13` la: `hominēs,` → `hominēs`

63. **3:14** (punct) series
    **Apply:** `Dan.3.14` la: `Misace,` → `Misace`

64. **3:16** (para,punct) 2.7 change of speaker; verse-final colon before dependent cum (3:17) → ,
    **Apply:** `Dan.3.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Dan.3.16` la: `respondeāmus:` → `respondeāmus,`

65. **3:18** (punct) colon after etsī clause → ,; 4B neque…nec
    **Apply:** `Dan.3.18` la: `esset:` → `esset,`
    **Apply:** `Dan.3.18` la: `deōs,` → `deōs`

66. **3:19** (punct) participle phrase marked off; verse-final colon, et follows → ,
    **Apply:** `Dan.3.19` la: `Nabūchodonosor` → `Nabūchodonosor,`
    **Apply:** `Dan.3.19` la: `accēnsa:` → `accēnsa,`

67. **3:21** (punct) series
    **Apply:** `Dan.3.21` la: `capitālibus,` → `capitālibus`

68. **3:22** (punct) series
    **Apply:** `Dan.3.22` la: `Misacum,` → `Misacum`

69. **3:27** (punct) et joining two predicates of one ablative absolute
    **Apply:** `Dan.3.27` la: `saraballis,` → `saraballis`

70. **3:29** (punct) series; colon before dependent quandoquidem → ,
    **Apply:** `Dan.3.29` la: `nātiōnis,` → `nātiōnis`
    **Apply:** `Dan.3.29` la: `Misaci,` → `Misaci`
    **Apply:** `Dan.3.29` la: `redigātur:` → `redigātur,`

71. **3:30** (punct) series
    **Apply:** `Dan.3.30` la: `Misacum,` → `Misacum`

72. **4:5** (punct) 2.4 no comma before -que joining two ablatives
    **Apply:** `Dan.4.5` la: `cōgitātiōnibus,` → `cōgitātiōnibus`

73. **4:7** (punct) 2.2 colon → ; before sed
    **Apply:** `Dan.4.7` la: `retulī:` → `retulī;`

74. **4:8** (punct) 2.2 speech (4:9) with no inquit: colon
    **Apply:** `Dan.4.8` la: `dētulī.` → `dētulī:`

75. **4:9** (punct) 2.4 vocative's apposition marked off
    **Apply:** `Dan.4.9` la: `“Baltasar` → `“Baltasar,`

76. **4:12** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Dan.4.12` la: `frūctum,` → `frūctum`

77. **4:13** (punct) 2.2 colon after the dum clause → comma
    **Apply:** `Dan.4.13` la: `aspiciō:` → `aspiciō,`

78. **4:14** (punct) 2.2 colons between asyndetic commands → commas, ; at the turn; ; before tantum (4:15)
    **Apply:** `Dan.4.14` la: `arborem:` → `arborem,`
    **Apply:** `Dan.4.14` la: `dētruncāte:` → `dētruncāte,`
    **Apply:** `Dan.4.14` la: `excutite:` → `excutite,`
    **Apply:** `Dan.4.14` la: `frūctum:` → `frūctum;`
    **Apply:** `Dan.4.14` la: `volucrēs,` → `volucrēs;`

79. **4:17** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Dan.4.17` la: `mortālēs,` → `mortālēs`

80. **4:18** (punct) 2.2 colon → ; ; colon before quandoquidem (dependent) → comma
    **Apply:** `Dan.4.18` la: `Nabūchodonosor:` → `Nabūchodonosor;`
    **Apply:** `Dan.4.18` la: `ēdissere:` → `ēdissere,`

81. **4:25** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `Dan.4.25` la: `Tū` → `Tū,`
    **Apply:** `Dan.4.25` la: `intellegās,` → `intellegās`

82. **4:26** (punct) 2.2 colon closing the quod clause → comma (as 4:23)
    **Apply:** `Dan.4.26` la: `relinquerētur:` → `relinquerētur,`

83. **4:32** (punct) 2.4 participle phrases marked off, no comma before et; no comma after dōnec before the ablative absolute; none before the accusative and infinitive
    **Apply:** `Dan.4.32` la: `tū rēgnō exāctus,` → `tū, rēgnō exāctus`
    **Apply:** `Dan.4.32` la: `dōnec,` → `dōnec`
    **Apply:** `Dan.4.32` la: `recognōscās,` → `recognōscās`

84. **4:33** (punct) ruling 4B: short et … et list
    **Apply:** `Dan.4.33` la: `aquilīs,` → `aquilīs`

85. **4:35** (punct) ruling 4B: short et … et list; no comma between the manner ablative and the objects
    **Apply:** `Dan.4.35` la: `suō,` → `suō`
    **Apply:** `Dan.4.35` la: `exercitū,` → `exercitū`

86. **4:36** (punct) 2.4 no comma between subject and verb; none after atque before the participle phrase
    **Apply:** `Dan.4.36` la: `majestās,` → `majestās`
    **Apply:** `Dan.4.36` la: `atque,` → `atque`

87. **4:37** (punct) 2.4 no comma between subject and verb
    **Apply:** `Dan.4.37` la: `Nabūchodonosor,` → `Nabūchodonosor`

88. **5:2** (punct) 2.4 no commas before -que/et/atque joining subjects of one verb
    **Apply:** `Dan.5.2` la: `rēx,` → `rēx`
    **Apply:** `Dan.5.2` la: `procerēs,` → `procerēs`
    **Apply:** `Dan.5.2` la: `uxōrēs,` → `uxōrēs`

89. **5:3** (punct) 2.4 no comma between verb's subject and its phrase; none before et/ac joining words
    **Apply:** `Dan.5.3` la: `rēx,` → `rēx`
    **Apply:** `Dan.5.3` la: `proceribus,` → `proceribus`
    **Apply:** `Dan.5.3` la: `uxōribus,` → `uxōribus`

90. **5:4** (punct) 2.4 no comma before the -que item of a series
    **Apply:** `Dan.5.4` la: `ligneōs,` → `ligneōs`

91. **5:6** (punct) ruling 5A: no comma after ut before the ablative absolute
    **Apply:** `Dan.5.6` la: `ut,` → `ut`

92. **5:8** (punct) 2.4 no comma before aut joining infinitives; ruling 5A: none after aut before the nested indirect question
    **Apply:** `Dan.5.8` la: `legere, aut,` → `legere aut`

93. **5:9** (punct) 2.4 participle phrase marked off; no comma between subject and verb
    **Apply:** `Dan.5.9` la: `perturbātus` → `perturbātus,`
    **Apply:** `Dan.5.9` la: `Balsasar,` → `Balsasar`

94. **5:11** (punct) 2.4 apposition avus tuus marked off; no comma before the -que item
    **Apply:** `Dan.5.11` la: `Nabūchodonosor` → `Nabūchodonosor,`
    **Apply:** `Dan.5.11` la: `Chaldæōrum,` → `Chaldæōrum`

95. **5:14** (punct) 2.4 no comma before the accusative and infinitive; participle phrase marked off; none before -que
    **Apply:** `Dan.5.14` la: `Audiō, tē` → `Audiō tē,`
    **Apply:** `Dan.5.14` la: `perītiæ,` → `perītiæ`

96. **5:16** (punct) 2.4 no comma before et joining infinitives that share posse / potueris
    **Apply:** `Dan.5.16` la: `dēclārāre,` → `dēclārāre`
    **Apply:** `Dan.5.16` la: `legere,` → `legere`

97. **5:17** (punct,para) 2.2 colon → ; before tamen; 2.7 change of speaker (NRSVue breaks)
    **Apply:** `Dan.5.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Dan.5.17` la: `cōnfertō:` → `cōnfertō;`

98. **5:19** (punct) quippe quī + subjunctive takes a comma; colons in the parallel series → ; (items with commas of their own); no comma after quī before the nested clause
    **Apply:** `Dan.5.19` la: `metuerent:` → `metuerent,`
    **Apply:** `Dan.5.19` la: `quī,` → `quī`
    **Apply:** `Dan.5.19` la: `occīderet:` → `occīderet;`
    **Apply:** `Dan.5.19` la: `cæderet:` → `cæderet;`
    **Apply:** `Dan.5.19` la: `efferret:` → `efferret;`

99. **5:20** (punct) ruling 5A: no comma after cum before the participle phrase
    **Apply:** `Dan.5.20` la: `cum,` → `cum`

100. **5:21** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Dan.5.21` la: `cognōvit,` → `cognōvit`

101. **5:22** (punct) 2.4 apposition/vocative marked off; 2.2 colon leading into nothing (5:23 ac …) → ;
    **Apply:** `Dan.5.22` la: `quoque` → `quoque,`
    **Apply:** `Dan.5.22` la: `omnia:` → `omnia;`

102. **5:26** (punct) 2.2 verse-final colon → . (5:27 begins its own heading)
    **Apply:** `Dan.5.26` la: `cōnsummāvit:` → `cōnsummāvit.`

103. **5:30** (punct) 2.4 detached apposition marked off
    **Apply:** `Dan.5.30` la: `Balsasar` → `Balsasar,`

104. **6:1** (punct) 2.4 no comma before the infinitive
    **Apply:** `Dan.6.1` la: `Dārīō,` → `Dārīō`

105. **6:3** (punct) 2.2 colon → ; before itaque
    **Apply:** `Dan.6.3` la: `præstāns:` → `præstāns;`

106. **6:6** (punct,para) 2.4 participle phrase closed, no comma subject–verb; vocative; 2.7 new speech, new scene (NRSVue breaks)
    **Apply:** `Dan.6.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Dan.6.6` la: `adortī` → `adortī,`
    **Apply:** `Dan.6.6` la: `satrapæ,` → `satrapæ`
    **Apply:** `Dan.6.6` la: `rēx` → `rēx,`

107. **6:10** (punct) ruling 5A: no comma after et before the ablative absolute (which includes Hierosolymam versus)
    **Apply:** `Dan.6.10` la: `et,` → `et`
    **Apply:** `Dan.6.10` la: `fenestrā,` → `fenestrā`

108. **6:11** (punct) 2.4 no comma before ac joining two participles of one object
    **Apply:** `Dan.6.11` la: `Daniēlem,` → `Daniēlem`

109. **6:13** (punct,para) colon before an inquit speech → comma (as 4:19); 4B neque … neque; 2.7 change of speaker
    **Apply:** `Dan.6.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Dan.6.13` la: `illī:` → `illī,`
    **Apply:** `Dan.6.13` la: `tuī,` → `tuī`

110. **6:14** (punct) 2.4 participle phrase marked off, no comma between subject and verb
    **Apply:** `Dan.6.14` la: `adfectus rēx,` → `adfectus, rēx`

111. **6:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Dan.6.15` la: `dēmōnstrant,` → `dēmōnstrant`

112. **6:20** (punct) capital after 6:19's full stop
    **Apply:** `Dan.6.20` la: `et ad` → `Et ad`

113. **6:21** (punct,para) 2.4 participle phrase marked off; 2.7 change of speaker
    **Apply:** `Dan.6.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Dan.6.21` la: `Daniēl` → `Daniēl,`

114. **6:22** (punct) the speech's last sentence ends: ; → . (6:23 Tum)
    **Apply:** `Dan.6.22` la: `commīsī;”` → `commīsī.”`

115. **6:23** (punct) capital (new sentence after 6:22); colon → . before the relative-linked ablative absolute
    **Apply:** `Dan.6.23` la: `tum` → `Tum`
    **Apply:** `Dan.6.23` la: `extrahī: quō` → `extrahī. Quō`

116. **6:24** (punct) 2.2 colon → . before the linking relative
    **Apply:** `Dan.6.24` la: `conjicī: quōs,` → `conjicī. Quōs,`

117. **6:25** (punct) 2.2 colon before the quoted letter
    **Apply:** `Dan.6.25` la: `scrīpsit.` → `scrīpsit:`

118. **6:26** (punct) 2.4 no comma before -que joining two participles
    **Apply:** `Dan.6.26` la: `vīvēns,` → `vīvēns`

119. **6:27** (punct) ruling 4B: short tum … tum
    **Apply:** `Dan.6.27` la: `cælō,` → `cælō`

120. **7:5** (punct) 2.4 adjective phrase and participle phrase marked off (Aramaic: raised on one side, with three ribs)
    **Apply:** `Dan.7.5` la: `simile` → `simile,`
    **Apply:** `Dan.7.5` la: `parte` → `parte,`

121. **7:6** (punct) 2.5 capital after 7:5's full stop
    **Apply:** `Dan.7.6` la: `deinde,` → `Deinde,`

122. **7:7** (punct) 2.4 series A, B ac C: no comma before ac
    **Apply:** `Dan.7.7` la: `horribile,` → `horribile`

123. **7:14** (punct) 2.4 no comma before ac/-que joining adjectives/phrases
    **Apply:** `Dan.7.14` la: `æternā,` → `æternā`
    **Apply:** `Dan.7.14` la: `potestāte,` → `potestāte`

124. **7:20** (punct) 2.4 no comma before et joining objects of one verb; none before comparative quam
    **Apply:** `Dan.7.20` la: `habēbat,` → `habēbat`
    **Apply:** `Dan.7.20` la: `majōris,` → `majōris`
    **Apply:** `Dan.7.20` la: `cētera,` → `cētera`

125. **7:23** (punct) colon before an inquit speech → comma (as 4:19)
    **Apply:** `Dan.7.23` la: `ille:` → `ille,`

126. **7:24** (punct) 2.4 no comma between subject and verb
    **Apply:** `Dan.7.24` la: `cornua,` → `cornua`

127. **7:26** (punct) ruling 5A: no comma after sed before the ablative absolute
    **Apply:** `Dan.7.26` la: `sed,` → `sed`

128. **7:28** (punct) 2.4 participle phrases marked off, no comma before et
    **Apply:** `Dan.7.28` la: `Daniēl` → `Daniēl,`
    **Apply:** `Dan.7.28` la: `perturbātus,` → `perturbātus`

129. **8:4** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Dan.8.4` la: `septentriōnēs,` → `septentriōnēs`

130. **8:7** (punct) 2.4 no comma after ac before the ablative absolute
    **Apply:** `Dan.8.7` la: `ac,` → `ac`

131. **8:8** (punct) 2.2 colon leading nowhere → full stop (new action); no comma after Atque before the nested clause
    **Apply:** `Dan.8.8` la: `modum: atque,` → `modum. Atque`

132. **8:9** (punct) 2.4 no comma before et joining phrases with one verb
    **Apply:** `Dan.8.9` la: `occidentem,` → `occidentem`

133. **8:12** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Dan.8.12` la: `cornū` → `cornū,`

134. **8:19** (punct) 2.4 participle phrase marked off; ; before nam
    **Apply:** `Dan.8.19` la: `ille` → `ille,`
    **Apply:** `Dan.8.19` la: `futūrum:` → `futūrum;`

135. **8:22** (punct) 2.4 no comma after the conjunction (quod) before the ablative absolute
    **Apply:** `Dan.8.22` la: `autem,` → `autem`

136. **9:3** (punct) 2.4 no comma before ac in A, B ac C
    **Apply:** `Dan.9.3` la: `centōne,` → `centōne`

137. **9:4** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Dan.9.4` la: `amantēs,` → `amantēs`

138. **9:6** (punct) 2.4 no comma before -que closing the list
    **Apply:** `Dan.9.6` la: `nostrōs,` → `nostrōs`

139. **9:10** (punct) 2.2 verse-final colon leading nowhere → ; (9:11 goes on with -que)
    **Apply:** `Dan.9.10` la: `prōposuerat:` → `prōposuerat;`

140. **9:11** (punct) 2.4 no comma between two subjects; verse-final colon → ; (9:12 goes on with -que)
    **Apply:** `Dan.9.11` la: `dīræ,` → `dīræ`
    **Apply:** `Dan.9.11` la: `peccāvimus:` → `peccāvimus;`

141. **9:14** (punct) 2.4 participle phrase marked off (no comma between subject and verb)
    **Apply:** `Dan.9.14` la: `noster malō` → `noster, malō`

142. **9:16** (punct) ; before nam
    **Apply:** `Dan.9.16` la: `monte:` → `monte;`

143. **9:18** (punct) 2.2 colon leading nowhere → comma (two verbs, one subject, parallel to aperī …, et respice)
    **Apply:** `Dan.9.18` la: `istam:` → `istam,`

144. **9:19** (punct) 2.4 vocatives marked off; 2.3 ; between members with commas of their own
    **Apply:** `Dan.9.19` la: `Domine exaudī, Domine ignōsce, Domine attende,` → `Domine, exaudī; Domine, ignōsce; Domine, attende;`

145. **9:21** (punct) 2.4 no comma after cum before the ablative absolute
    **Apply:** `Dan.9.21` la: `cum,` → `cum`

146. **9:23** (punct) 2.2 colon before itaque → ;
    **Apply:** `Dan.9.23` la: `es:` → `es;`

147. **9:24** (punct) 2.4 no comma before -que joining two datives
    **Apply:** `Dan.9.24` la: `populō,` → `populō`

148. **9:26** (punct) 2.4 no comma between the two objects of dēpopulētur
    **Apply:** `Dan.9.26` la: `urbemque,` → `urbemque`

149. **10:1** (punct) 2.4 no comma before et joining two predicates
    **Apply:** `Dan.10.1` la: `vēra,` → `vēra`

150. **10:7** (punct) 2.2 colon → ; (contrast); no comma after sed before the participle phrase
    **Apply:** `Dan.10.7` la: `vīdī:` → `vīdī;`
    **Apply:** `Dan.10.7` la: `sed,` → `sed`

151. **10:8** (punct) 2.4 participle phrase marked off; colon → ;
    **Apply:** `Dan.10.8` la: `Ego` → `Ego,`
    **Apply:** `Dan.10.8` la: `dēstitūtus:` → `dēstitūtus;`

152. **10:12** (punct) vocative comma; comma round inquit mihi (as Ezek's “…,” inquit mihi, “…”); no comma between the two gerund phrases
    **Apply:** `Dan.10.12` la: `metue` → `metue,`
    **Apply:** `Dan.10.12` la: `mihi:` → `mihi,`
    **Apply:** `Dan.10.12` la: `cōnsīderandum,` → `cōnsīderandum`

153. **10:14** (punct) ; before nam
    **Apply:** `Dan.10.14` la: `ēventūrum:` → `ēventūrum;`

154. **10:19** (para,punct) \p Daniel replies (change of speaker); colons leading nowhere → ;; vocative comma; no comma after Igitur before the ablative absolute
    **Apply:** `Dan.10.19` la: `jūcunde:` → `jūcunde;`
    **Apply:** `Dan.10.19` la: `es:` → `es;`
    **Apply:** `Dan.10.19` la: `Igitur,` → `\p Igitur`
    **Apply:** `Dan.10.19` la: `sānē` → `sānē,`

155. **11:4** (punct) ; before quippe (indicative); no comma before quam of comparison
    **Apply:** `Dan.11.4` la: `ipse,` → `ipse;`
    **Apply:** `Dan.11.4` la: `aliōs,` → `aliōs`

156. **11:12** (punct) 2.2 colon → ; (for Claude: exercitus reads oddly as subject after potītus exercitū 11:11; printed exer-/citus: leaf 1016 col 0 lines 6–7; perhaps exercitūs, object with legiōnēs)
    **Apply:** `Dan.11.12` la: `exercitus:` → `exercitus;`

157. **11:13** (punct) no comma before quam of comparison; none after ac before the ablative absolute
    **Apply:** `Dan.11.13` la: `majōrēs,` → `majōrēs`
    **Apply:** `Dan.11.13` la: `ante,` → `ante`
    **Apply:** `Dan.11.13` la: `ac,` → `ac`

158. **11:15** (punct) 2.4 no comma before -que joining two subjects, none between subject and object
    **Apply:** `Dan.11.15` la: `austrālis,` → `austrālis`
    **Apply:** `Dan.11.15` la: `hominēs,` → `hominēs`

159. **11:18** (punct) colon before sed → ;
    **Apply:** `Dan.11.18` la: `multās:` → `multās;`

160. **11:24** (punct) no commas in the short neque … neque pair; 2.3 ; before the clause with its own list
    **Apply:** `Dan.11.24` la: `ejus,` → `ejus`
    **Apply:** `Dan.11.24` la: `fēcerint,` → `fēcerint;`

161. **11:26** (punct) no comma after et before the participle phrase
    **Apply:** `Dan.11.26` la: `et,` → `et`

162. **11:27** (punct) 2.2 colon before the connecting relative → full stop (as Mark 6:28)
    **Apply:** `Dan.11.27` la: `loquentur: quod` → `loquentur. Quod`

163. **11:30** (punct) colon before itaque → ;
    **Apply:** `Dan.11.30` la: `Citiæ:` → `Citiæ;`

164. **11:31** (punct) verse-final colon leading nowhere → ; (11:32 goes on with autem)
    **Apply:** `Dan.11.31` la: `importābunt:` → `importābunt;`

165. **11:35** (punct) ; before nam
    **Apply:** `Dan.11.35` la: `tempus:` → `tempus;`

166. **11:36** (punct,para,punct) edge: \p the king who exalts himself (NRSVue), speech reopened; high: ; before nam; C: omnem Deum → deum, every god (the true God is deōrum Deum after it; reader 3 asked)
    **Apply:** `Dan.11.36` la: `\v 36 Aget` → `\p \v 36 “Aget`
    **Apply:** `Dan.11.36` la: `Deum,` → `deum,`
    **Apply:** `Dan.11.36` la: `supplicium:` → `supplicium;`

167. **11:37** (punct) 4B no commas in a neque … neque … nec list of short phrases
    **Apply:** `Dan.11.37` la: `patriōs,` → `patriōs`
    **Apply:** `Dan.11.37` la: `voluptātem,` → `voluptātem`

168. **11:38** (punct) no comma before -que closing the list
    **Apply:** `Dan.11.38` la: `gemmīs,` → `gemmīs`

169. **11:39** (punct) no comma before necnōn joining two objects
    **Apply:** `Dan.11.39` la: `Maozios,` → `Maozios`

170. **11:41** (punct) no comma before et in A, B et C
    **Apply:** `Dan.11.41` la: `Mōabītæ,` → `Mōabītæ`

171. **11:43** (punct) no comma before et joining two objects of potiētur
    **Apply:** `Dan.11.43` la: `argentīque,` → `argentīque`

172. **11:44** (punct) no comma after Sed before the participle phrase
    **Apply:** `Dan.11.44` la: `Sed,` → `Sed`

173. **12:7** (punct) no comma before the accusative and infinitive (fore), none before et joining two nouns
    **Apply:** `Dan.12.7` la: `immortālem,` → `immortālem`
    **Apply:** `Dan.12.7` la: `temporum,` → `temporum`

174. **12:8** (para,punct) \p Daniel speaks (change of speaker); the cum clause closed by a comma, the speech carried by inquam
    **Apply:** `Dan.12.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Dan.12.8` la: `percēpissem:` → `percēpissem,`

175. **12:9** (para,punct) \p change of speaker; vocative comma; comma round inquit (as 10:12)
    **Apply:** `Dan.12.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Dan.12.9` la: `“Abī` → `“Abī,`
    **Apply:** `Dan.12.9` la: `inquit:` → `inquit,`

176. **12:10** (punct) no comma before et in A, B et C; colon before at → ;
    **Apply:** `Dan.12.10` la: `dealbābuntur,` → `dealbābuntur`
    **Apply:** `Dan.12.10` la: `impiī:` → `impiī;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

177. **2:7** (para) 2.7 change of speaker
    **Apply:** `Dan.2.7` la: `\v 7` → `\p \v 7`

178. **2:27** (para) 2.7 change of speaker
    **Apply:** `Dan.2.27` la: `\v 27` → `\p \v 27`

179. **3:24** (para) 2.7 new scene after the insertion (NRSVue); change of speaker inside the verse
    **Apply:** `Dan.3.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Dan.3.24` la: `conjēcimus?”` → `conjēcimus?” \p`

180. **3:25** (para) 2.7 change of speaker (the king again)
    **Apply:** `Dan.3.25` la: `\v 25` → `\p \v 25`

181. **4:19** (para) 2.7 \p at each change of speaker (king, then Daniel)
    **Apply:** `Dan.4.19` la: `tacuit.` → `tacuit. \p`
    **Apply:** `Dan.4.19` la: `perturbārī.”` → `perturbārī.” \p`

182. **4:31** (para) 2.7 change of speaker (the voice answers the king's 4:30)
    **Apply:** `Dan.4.31` la: `\v 31` → `\p \v 31`

183. **6:28** (para) S: no paragraph marker after the \q1 line, so the prose verse sits in the poem; \p (NRSVue breaks)
    **Apply:** `Dan.6.28` la: `\v 28` → `\p \v 28`

184. **10:15** (para) 2.7 change of speaker: Daniel speaks in this sentence (10:16); NRSVue breaks here
    **Apply:** `Dan.10.15` la: `\v 15` → `\p \v 15`

185. **10:18** (para) 2.7 change of speaker: the figure speaks (10:19); NRSVue breaks here
    **Apply:** `Dan.10.18` la: `\v 18` → `\p \v 18`

186. **12:5** (para) 2.7 speech ends, new scene and new speaker (12:6); NRSVue breaks here
    **Apply:** `Dan.12.5` la: `\v 5` → `\p \v 5`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 33. They are paragraph breaks where the NRSVue breaks (2:17, 2:31, 2:36, 5:29, 6:16, 6:19, chapter 8, 10:2, 10:10, 10:20 and inside the angel's speech in chapter 11, each reopening the quotation), brackets turned to commas or kept with stray commas removed, colons before broken-off or *inquit* speech, the vocative commas through the Song of the Three (3:23), and commas removed before *fore* at 9:25.

Words checked and kept: 8:9 *occidentem* (Hebrew east) and 10:6 *facium*, as 1554 prints them (canvases 524–525, OCR); 10:20 *quī*; 11:12 *exercitus* (not found in 1554's OCR); the 3:1 note (1738's margin has *G.*, leaf 1002). Open for Nathan: 5:19 *cæderet*, where the Aramaic reads "kept alive" and Castellio follows the Vulgate (no note added).

187. **2:17** (para) 2.7 new scene, NRSVue breaks (edge)
    **Apply:** `Dan.2.17` la: `\v 17` → `\p \v 17`

188. **2:30** (punct) paren flag: brackets kept (commas would pile up: vērō, nōn…, quā…, patefactum), stray commas round them removed (edge)
    **Apply:** `Dan.2.30` la: `vērō,` → `vērō`
    **Apply:** `Dan.2.30` la: `antecellam,)` → `antecellam)`

189. **2:31** (para,quote,punct) 2.7 Daniel's speech 2:27–45 is ~450 words; break at the dream (NRSVue), quote reopened (edge); 4B et…et
    **Apply:** `Dan.2.31` la: `\v 31 Tū,` → `\p \v 31 “Tū,`
    **Apply:** `Dan.2.31` la: `ingēns,` → `ingēns`

190. **2:36** (para,quote) 2.7 the interpretation begins (NRSVue); quote reopened (edge)
    **Apply:** `Dan.2.36` la: `\v 36 Hoc` → `\p \v 36 “Hoc`

191. **3:15** (punct) ablative absolute closed; colon after the broken-off conditional → ; (edge: the apodosis is unspoken, as the Aramaic)
    **Apply:** `Dan.3.15` la: `īnstrūmentōrum` → `īnstrūmentōrum,`
    **Apply:** `Dan.3.15` la: `colossum:` → `colossum;`

192. **3:23** (slip,punct) S: Domī num → Dominum (1738 prints "Domi num", leaf 1004 col 1 line 86); apposition closed; colons → ; or , (before relative/ut clauses); 4B neque…neque, nec…nec; brackets round ut es mīrificus → commas (paren flag); no comma before acc.+inf.; vocatives marked off in the Song (edge: the many vocative commas in the refrain lines, Vulgate-style Benedicite, omnia opera…)
    **Apply:** `Dan.3.23` la: `Abdenago` → `Abdenago,`
    **Apply:** `Dan.3.23` la: `fēcistī:` → `fēcistī;`
    **Apply:** `Dan.3.23` la: `audīvimus,` → `audīvimus`
    **Apply:** `Dan.3.23` la: `cōnservāvimus,` → `cōnservāvimus`
    **Apply:** `Dan.3.23` la: `servīs,` → `servīs`
    **Apply:** `Dan.3.23` la: `grātiā:` → `grātiā;`
    **Apply:** `Dan.3.23` la: `Isrāēlis:` → `Isrāēlis,`
    **Apply:** `Dan.3.23` la: `pollicitus es, \q2` → `pollicitus es \q2`
    **Apply:** `Dan.3.23` la: `sīderum,` → `sīderum`
    **Apply:** `Dan.3.23` la: `nostra:` → `nostra;`
    **Apply:** `Dan.3.23` la: `frāctō,` → `frāctō`
    **Apply:** `Dan.3.23` la: `litēmus,` → `litēmus`
    **Apply:** `Dan.3.23` la: `victimīs:` → `victimīs;`
    **Apply:** `Dan.3.23` la: `(ut` → `ut`
    **Apply:** `Dan.3.23` la: `mīrificus,)` → `mīrificus,`
    **Apply:** `Dan.3.23` la: `Domine:` → `Domine,`
    **Apply:** `Dan.3.23` la: `adficiunt:` → `adficiunt,`
    **Apply:** `Dan.3.23` la: `potestās:` → `potestās,`
    **Apply:** `Dan.3.23` la: `intellegātur,` → `intellegātur`
    **Apply:** `Dan.3.23` la: `attingeret,` → `attingeret`
    **Apply:** `Dan.3.23` la: `læderet,` → `læderet`
    **Apply:** `Dan.3.23` la: `es Domine` → `es, Domine`
    **Apply:** `Dan.3.23` la: `dignus,` → `dignus`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte omnia opera Dominī Dominum,` → `\q1 Prædicāte, omnia opera Dominī, Dominum,`
    **Apply:** `Dan.3.23` la: `Prædicāte cælī Dominī Dominum,` → `Prædicāte, cælī Dominī, Dominum,`
    **Apply:** `Dan.3.23` la: `Prædicāte angelī Dominī Domī num, \q2 et æternā commendātiōne extollite. \q1 Prædicāte omnēs aquæ cælestēs` → `Prædicāte, angelī Dominī,`
    **Apply:** `Dan.3.23` la: `extollite. \q1 Prædicāte omnēs Dominī potestātēs` → `extollite. \q1 Prædicāte, omnēs aquæ cælestēs,`
    **Apply:** `Dan.3.23` la: `Prædicāte sōl et lūna` → `Prædicāte, omnēs Dominī potestātēs,`
    **Apply:** `Dan.3.23` la: `Prædicāte cælestia sīdera` → `Prædicāte, sōl et lūna,`
    **Apply:** `Dan.3.23` la: `Prædicāte omnis imber et rōs` → `Prædicāte, cælestia sīdera,`
    **Apply:** `Dan.3.23` la: `Prædicāte omnēs spīritus` → `Prædicāte, omnis imber et rōs,`
    **Apply:** `Dan.3.23` la: `Prædicāte ignis et ārdor` → `Prædicāte, omnēs spīritus,`
    **Apply:** `Dan.3.23` la: `Prædicāte rōrēs` → `Prædicāte, ignis`
    **Apply:** `Dan.3.23` la: `pruīnæ` → `ārdor,`
    **Apply:** `Dan.3.23` la: `Prædicāte noctēs diēsque` → `Prædicāte, rōrēs et pruīnæ,`
    **Apply:** `Dan.3.23` la: `Prædicāte lūmen tenebræque` → `Prædicāte, noctēs diēsque,`
    **Apply:** `Dan.3.23` la: `Prædicāte gelū frīgusque` → `Prædicāte, lūmen tenebræque,`
    **Apply:** `Dan.3.23` la: `Prædicāte glaciēs nivēsque` → `Prædicāte, gelū frīgusque,`
    **Apply:** `Dan.3.23` la: `Prædicāte fulgura nūbēsque` → `Prædicāte, glaciēs nivēsque, Dominum, \q2 et æternā commendātiōne extollite. \q1 Prædicāte, fulgura nūbēsque,`
    **Apply:** `Dan.3.23` la: `Prædicāte montēs` → `Prædicāte, montēs`
    **Apply:** `Dan.3.23` la: `collēs` → `collēs,`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte omnia ex` → `\q1 Prædicāte, omnia ex`
    **Apply:** `Dan.3.23` la: `nāscentia` → `nāscentia,`
    **Apply:** `Dan.3.23` la: `Prædicāte fontēs` → `Prædicāte, fontēs,`
    **Apply:** `Dan.3.23` la: `Prædicāte mare fluviīque` → `Prædicāte, mare fluviīque,`
    **Apply:** `Dan.3.23` la: `Prædicāte cētē` → `Prædicāte, cētē`
    **Apply:** `Dan.3.23` la: `moventia` → `moventia,`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte omnēs volucrēs āeriæ` → `\q1 Prædicāte, omnēs volucrēs āeriæ,`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte omnēs bēstiæ pecoraque` → `\q1 Prædicāte, omnēs bēstiæ pecoraque,`
    **Apply:** `Dan.3.23` la: `Prædicāte hominum genus` → `Prædicāte, hominum genus,`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte Dominī sacerdōtēs` → `\q1 Prædicāte, Dominī sacerdōtēs,`
    **Apply:** `Dan.3.23` la: `\q1 Prædicāte Dominī cultōrēs Dominum,` → `\q1 Prædicāte, Dominī cultōrēs, Dominum,`
    **Apply:** `Dan.3.23` la: `Prædicāte jūstōrum` → `Prædicāte, jūstōrum`
    **Apply:** `Dan.3.23` la: `animīque` → `animīque,`
    **Apply:** `Dan.3.23` la: `Prædicāte sānctī` → `Prædicāte, sānctī`
    **Apply:** `Dan.3.23` la: `humilēs` → `humilēs,`
    **Apply:** `Dan.3.23` la: `Prædicāte Ananīā,` → `Prædicāte, Ananīā,`
    **Apply:** `Dan.3.23` la: `clēmentia. \q1 Prædicāte omnēs Dominī cultōrēs deōrum` → `clēmentia. \q1 Prædicāte, omnēs Dominī cultōrēs, deōrum`

193. **3:26** (punct) colon dropped before an inquit speech (edge, 1738 prints et:); vocative apposition closed
    **Apply:** `Dan.3.26` la: `et:` → `et`
    **Apply:** `Dan.3.26` la: `cultōrēs` → `cultōrēs,`

194. **4:23** (slip,punct) S: terrestribusesse → terrestribus esse (1738 runs them together, leaf 1007 col 0 line 15; dan1-12-phase2/r1.md); edge: brackets round the ablative absolute → commas; comma inside the participle phrase ære, vīnctum removed; final colon → comma (the quod clause leads into the main clause hæc est, 4:24)
    **Apply:** `Dan.4.23` la: `(relictā` → `relictā`
    **Apply:** `Dan.4.23` la: `terrā,)` → `terrā,`
    **Apply:** `Dan.4.23` la: `ære,` → `ære`
    **Apply:** `Dan.4.23` la: `terrestribusesse` → `terrestribus esse`
    **Apply:** `Dan.4.23` la: `tempora:` → `tempora,`

195. **5:23** (punct) edge: both bracketed relative clauses → commas (paren and spacing flags); 4B et/nec lists; no commas before -que/et/ac joining subjects
    **Apply:** `Dan.5.23` la: `tū,` → `tū`
    **Apply:** `Dan.5.23` la: `procerēs,` → `procerēs`
    **Apply:** `Dan.5.23` la: `aureōs,` → `aureōs`
    **Apply:** `Dan.5.23` la: `æreōs,` → `æreōs`
    **Apply:** `Dan.5.23` la: `ferreōs,` → `ferreōs`
    **Apply:** `Dan.5.23` la: `ligneōs,` → `ligneōs`
    **Apply:** `Dan.5.23` la: `(quī` → `quī`
    **Apply:** `Dan.5.23` la: `vident,` → `vident`
    **Apply:** `Dan.5.23` la: `audiunt,` → `audiunt`
    **Apply:** `Dan.5.23` la: `intellegunt,)` → `intellegunt,`
    **Apply:** `Dan.5.23` la: `Deō,(cujus` → `Deō, cujus`
    **Apply:** `Dan.5.23` la: `sunt,)` → `sunt,`

196. **5:29** (para) 2.7 new scene after Daniel's speech; NRSVue breaks
    **Apply:** `Dan.5.29` la: `\v 29` → `\p \v 29`

197. **6:7** (punct) edge: brackets kept (a vocative inside, commas would pile), stray commas outside/inside removed (as r1 at 2:30); no comma before the accusative and infinitive; 4B vel … vel
    **Apply:** `Dan.6.7` la: `prætōrēs,` → `prætōrēs`
    **Apply:** `Dan.6.7` la: `deōrum,` → `deōrum`
    **Apply:** `Dan.6.7` la: `hominum,` → `hominum`
    **Apply:** `Dan.6.7` la: `rēx,)` → `rēx)`

198. **6:12** (punct,para) edge: brackets as 6:7; 2.7 \p at the king's reply
    **Apply:** `Dan.6.12` la: `homine,` → `homine`
    **Apply:** `Dan.6.12` la: `rēx,)` → `rēx)`
    **Apply:** `Dan.6.12` la: `specum?”` → `specum?” \p`

199. **6:16** (punct,para) 2.4 no comma before et joining infinitives of jubet (high); edge: \p, the king's sentence and speech, NRSVue breaks
    **Apply:** `Dan.6.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Dan.6.16` la: `addūcī,` → `addūcī`

200. **6:19** (punct,para) 2.2 verse-final colon where the narrative goes on → . (6:20 Et capital); edge: \p, the morning, NRSVue breaks
    **Apply:** `Dan.6.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Dan.6.19` la: `contulit:` → `contulit.`

201. **7:15** (punct) paren flag: brackets kept (commas inside), stray commas moved: apposition opened after Daniēl, closed after the bracket (verb accessī 7:16)
    **Apply:** `Dan.7.15` la: `Daniēl` → `Daniēl,`
    **Apply:** `Dan.7.15` la: `compos,` → `compos`
    **Apply:** `Dan.7.15` la: `perturbātiō,)` → `perturbātiō),`

202. **8:2** (punct) brackets round the cum clause (an aside) → commas
    **Apply:** `Dan.8.2` la: `(cum` → `cum`
    **Apply:** `Dan.8.2` la: `fluvium,)` → `fluvium,`

203. **8:5** (para) 2.7 new scene (the goat); NRSVue breaks here
    **Apply:** `Dan.8.5` la: `\v 5` → `\p \v 5`

204. **8:14** (para,punct) edge: \p for the answer to the reported question (change of speaker); high: colon → ; inside the speech
    **Apply:** `Dan.8.14` la: `prōculcārī.` → `prōculcārī. \p`
    **Apply:** `Dan.8.14` la: `trecenta:` → `trecenta;`

205. **8:17** (para,punct) edge: \p, Gabriel now speaks after the voice of 8:16 (NRSVue breaks at 8:18 instead); high: vocative commas, ; before nam
    **Apply:** `Dan.8.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Dan.8.17` la: `“Attende` → `“Attende,`
    **Apply:** `Dan.8.17` la: `tū:` → `tū;`

206. **8:27** (para,punct) edge: \p, narrative resumes after the speech (NRSVue); high: colon → full stop, no comma after Atque
    **Apply:** `Dan.8.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Dan.8.27` la: `aliquot: atque` → `aliquot. Atque`

207. **9:7** (punct) edge: brackets round the aside → commas, ; at the contrast's joint
    **Apply:** `Dan.9.7` la: `æquitās,` → `æquitās;`
    **Apply:** `Dan.9.7` la: `(ut` → `ut`
    **Apply:** `Dan.9.7` la: `appāret,)` → `appāret,`

208. **9:25** (punct) edge: 2.4 no comma before et joining two dē phrases nor before the accusative and infinitive (fore); the fronted time phrase belongs to it
    **Apply:** `Dan.9.25` la: `reditū,` → `reditū`
    **Apply:** `Dan.9.25` la: `Hierosolymā,` → `Hierosolymā`
    **Apply:** `Dan.9.25` la: `prīncipem,` → `prīncipem`

209. **10:2** (para) 2.7 Daniel's own account begins after the heading verse (NRSVue)
    **Apply:** `Dan.10.2` la: `\v 2` → `\p \v 2`

210. **10:10** (para) 2.7 the hand's touch begins the next episode (NRSVue)
    **Apply:** `Dan.10.10` la: `\v 10` → `\p \v 10`

211. **10:20** (para,punct) high: \p change of speaker, comma before the indirect question; edge: colon before the relative quī → comma (the quī reads oddly: Hebrew 'when I go out, the prince of Greece will come'; printed so, leaf 1015 col 0 line 33)
    **Apply:** `Dan.10.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Dan.10.20` la: `“Scīn` → `“Scīn,`
    **Apply:** `Dan.10.20` la: `Persiæ:` → `Persiæ,`

212. **11:2** (slip,para) high S: 1738 prints inPerside run together (leaf 1015 col 1 line 50); edge: \p where the prophecy proper begins (NRSVue 11:2), the speech reopened
    **Apply:** `Dan.11.2` la: `Cum` → `\p “Cum`
    **Apply:** `Dan.11.2` la: `inPerside,` → `in Perside,`

213. **11:5** (para,punct) edge: \p new king (NRSVue), speech reopened; high: no comma after ac before the participle phrase
    **Apply:** `Dan.11.5` la: `\v 5 Invalēscet` → `\p \v 5 “Invalēscet`
    **Apply:** `Dan.11.5` la: `ac,` → `ac`

214. **11:6** (para,punct) edge: \p (NRSVue), speech reopened; high: no comma before aut joining two subjects, none in the short -que/et … et list
    **Apply:** `Dan.11.6` la: `\v 6 Deinde,` → `\p \v 6 “Deinde,`
    **Apply:** `Dan.11.6` la: `ipse,` → `ipse`
    **Apply:** `Dan.11.6` la: `ipsa,` → `ipsa`
    **Apply:** `Dan.11.6` la: `ductōrēs,` → `ductōrēs`
    **Apply:** `Dan.11.6` la: `parēns,` → `parēns`

215. **11:10** (para) 2.7 new turn (the sons' war), NRSVue; speech reopened
    **Apply:** `Dan.11.10` la: `\v 10 Sed` → `\p \v 10 “Sed`

216. **11:14** (para) 2.7 new turn (NRSVue); speech reopened
    **Apply:** `Dan.11.14` la: `\v 14 Quibus` → `\p \v 14 “Quibus`

217. **11:20** (para) 2.7 new king (NRSVue); speech reopened
    **Apply:** `Dan.11.20` la: `\v 20 Succēdet` → `\p \v 20 “Succēdet`

218. **11:29** (para) 2.7 new campaign (NRSVue); speech reopened
    **Apply:** `Dan.11.29` la: `\v 29 Aliquantō` → `\p \v 29 “Aliquantō`

219. **11:40** (para,punct) edge: \p the time of the end (NRSVue), speech reopened; high: colon before the connecting relative → full stop
    **Apply:** `Dan.11.40` la: `\v 40 Extrēmō` → `\p \v 40 “Extrēmō`
    **Apply:** `Dan.11.40` la: `austrālis: in` → `austrālis. In`
