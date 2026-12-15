# 2Chr: the final audit's changes

Built by `python -m pipeline audit 2Chr --proposals` from the readers' verses (`data/review/audit/2Chr/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **13:2** (note,punct) note before the closing full stop; colon after the cum clause → comma (main clause 13:4 surrēxit)
    **Apply:** `2Chr.13.2` la: `Gabāēnsem.\f` → `Gabāēnsem\f`
    **Apply:** `2Chr.13.2` la: `fīlia.\f*` → `fīlia.\f*.`
    **Apply:** `2Chr.13.2` la: `Jeroboāmum:` → `Jeroboāmum,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:4** (punct) 2.3 colon before dependent sīquidem → ,; final colon → ; (quidem … sed runs into 1:5)
    **Apply:** `2Chr.1.4` la: `dēstinātum:` → `dēstinātum,`
    **Apply:** `2Chr.1.4` la: `tetenderat:` → `tetenderat;`

3. **1:5** (punct) 2.4 participle phrase ā Beselēle … facta marked off; ; after cum clause → ,
    **Apply:** `2Chr.1.5` la: `āra` → `āra,`
    **Apply:** `2Chr.1.5` la: `tabernāculum;` → `tabernāculum,`

4. **1:6** (punct) 2.2 colon closing the cum clause before the main verb (1:7) → ,
    **Apply:** `2Chr.1.6` la: `immolāsset:` → `immolāsset,`

5. **1:8** (para,punct) 2.7 change of speaker (reply to God's reported word, 1:7); colon after the ut clause before main petō (1:9) → ,
    **Apply:** `2Chr.1.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Chr.1.8` la: `creārēs:` → `creārēs,`

6. **1:11** (para,punct) 2.7 change of speaker; 2.4 participle phrase closed; no comma before aut in A, B, C aut D; colon after Quoniam clause before main clause (1:12) → ,
    **Apply:** `2Chr.1.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Chr.1.11` la: `præditus` → `præditus,`
    **Apply:** `2Chr.1.11` la: `glōriam,` → `glōriam`
    **Apply:** `2Chr.1.11` la: `regās:` → `regās,`

7. **1:16** (punct) 2.4 no comma between subject and object
    **Apply:** `2Chr.1.16` la: `societās,` → `societās`

8. **1:17** (punct) 2.2 colon before a coordinated clause → ;
    **Apply:** `2Chr.1.17` la: `quīnquāgēnīs:` → `quīnquāgēnīs;`

9. **2:1** (punct) 4B et … et short phrases; colon after the Cum clause before main dēstināvit (2:2) → ,
    **Apply:** `2Chr.2.1` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `2Chr.2.1` la: `cōnstruere:` → `cōnstruere,`

10. **2:3** (para,punct) 2.7 new speech (the letter to Hiram; NRSVue breaks); colon after the Quandoquidem clause before main scītō (2:4) → ,
    **Apply:** `2Chr.2.3` la: `\v 3` → `\p \v 3`
    **Apply:** `2Chr.2.3` la: `habitāret:` → `habitāret,`

11. **2:4** (punct) 2.4 no comma before acc.+inf.; no serial comma before et
    **Apply:** `2Chr.2.4` la: `scītō,` → `scītō`
    **Apply:** `2Chr.2.4` la: `novilūniīs,` → `novilūniīs`

12. **2:5** (punct) 2.3 colon before dependent quippe cum → ,; final colon → . (2:6 begins with relative connective Ad cujus)
    **Apply:** `2Chr.2.5` la: `ingēns:` → `ingēns,`
    **Apply:** `2Chr.2.5` la: `noster:` → `noster.`

13. **2:6** (punct) 2.5 capital after the sentence break (2:5); no comma before -que; colon after cum clause → ,; 2.5 capital after ? (flag)
    **Apply:** `2Chr.2.6` la: `ad cujus` → `Ad cujus`
    **Apply:** `2Chr.2.6` la: `cælī,` → `cælī`
    **Apply:** `2Chr.2.6` la: `capiant:` → `capiant,`
    **Apply:** `2Chr.2.6` la: `sed` → `Sed`

14. **2:8** (punct) 2.4 no comma before -que
    **Apply:** `2Chr.2.8` la: `pīneam,` → `pīneam`

15. **2:10** (punct) 2.4 no comma before et joining items sharing the verb
    **Apply:** `2Chr.2.10` la: `mīllia, et` → `mīllia et`

16. **2:12** (punct) 2.4 no comma before et joining words sharing a noun; 4B et … et short phrases
    **Apply:** `2Chr.2.12` la: `sapientem,` → `sapientem`
    **Apply:** `2Chr.2.12` la: `templum,` → `templum`

17. **2:14** (punct) 2.2 colon continuing the list of skills → ,; no comma before et/-que joining phrases sharing perītum/perītīs; note checked, kept
    **Apply:** `2Chr.2.14` la: `perītum:` → `perītum,`
    **Apply:** `2Chr.2.14` la: `sculpendī,` → `sculpendī`
    **Apply:** `2Chr.2.14` la: `tuīs,` → `tuīs`

18. **2:15** (punct) 2.4 no comma after the connective before the nested quod clause; final colon before a new clause (2:16) → ;
    **Apply:** `2Chr.2.15` la: `Quamobrem,` → `Quamobrem`
    **Apply:** `2Chr.2.15` la: `domine:` → `domine;`

19. **2:16** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Chr.2.16` la: `Joppicum:` → `Joppicum;`

20. **2:17** (punct) 2.2 colon after the cum clause before main fēcit (2:18) → ,
    **Apply:** `2Chr.2.17` la: `sescentī:` → `sescentī,`

21. **3:1** (punct) 2.4 no comma before et joining participles sharing fuerat
    **Apply:** `2Chr.3.1` la: `mōnstrātus,` → `mōnstrātus`

22. **3:2** (punct) 2.2 final colon → . (3:3 begins with relative connective Cujus)
    **Apply:** `2Chr.3.2` la: `rēgnī:` → `rēgnī.`

23. **3:3** (punct) 2.5 capital: new sentence after 3:2
    **Apply:** `2Chr.3.3` la: `cujus` → `Cujus`

24. **3:4** (punct) 2.4 participle phrase templī … respondēns marked off; colon before coordinated clause → ;
    **Apply:** `2Chr.3.4` la: `longitūdō` → `longitūdō,`
    **Apply:** `2Chr.3.4` la: `vīgintī:` → `vīgintī;`

25. **3:11** (punct) 2.2 colon before relative connective → . + capital; final colon before contrasting alteræ (3:12) → ;
    **Apply:** `2Chr.3.11` la: `cubitōrum: quārum` → `cubitōrum. Quārum`
    **Apply:** `2Chr.3.11` la: `attingēbat:` → `attingēbat;`

26. **3:16** (punct) 2.4 no comma before et joining participles of one ablative absolute
    **Apply:** `2Chr.3.16` la: `pūnicīs,` → `pūnicīs`

27. **3:17** (punct) 2.2 colon before a coordinated (elliptic) clause → ;
    **Apply:** `2Chr.3.17` la: `sinistrā:` → `sinistrā;`

28. **4:4** (punct) 2.2 colon before ita subjectīs (agrees with būbus, same clause) → ,; no serial comma before et
    **Apply:** `2Chr.4.4` la: `superincumbēbat:` → `superincumbēbat,`
    **Apply:** `2Chr.4.4` la: `merīdiem,` → `merīdiem`

29. **4:6** (punct) 2.3 colon before relative → ,; no comma before et joining phrases sharing pōnēbat
    **Apply:** `2Chr.4.6` la: `decem:` → `decem,`
    **Apply:** `2Chr.4.6` la: `dextram,` → `dextram`

30. **4:8** (punct) 2.4 no comma before et joining phrases sharing pōnēbat
    **Apply:** `2Chr.4.8` la: `dextram,` → `dextram`

31. **4:9** (punct) 2.4 no comma before et joining objects sharing the verb
    **Apply:** `2Chr.4.9` la: `ātrium,` → `ātrium`

32. **4:11** (punct) 2.2 colon before a coordinated clause → ;
    **Apply:** `2Chr.4.11` la: `phialās:` → `phialās;`

33. **4:17** (punct) 2.2 final colon where the narrative goes on (atque, 4:18) → ;
    **Apply:** `2Chr.4.17` la: `Sarēdātham:` → `Sarēdātham;`

34. **4:22** (punct) 4B et … et list of short items
    **Apply:** `2Chr.4.22` la: `īnstrūmentīs,` → `īnstrūmentīs`
    **Apply:** `2Chr.4.22` la: `phialīs,` → `phialīs`
    **Apply:** `2Chr.4.22` la: `capēdinibus,` → `capēdinibus`

35. **5:1** (punct) 2.4 no serial comma before et
    **Apply:** `2Chr.5.1` la: `aurum,` → `aurum`

36. **5:2** (punct) 2.4 no comma before et joining two objects
    **Apply:** `2Chr.5.2` la: `senātōrēs,` → `senātōrēs`

37. **5:3** (punct) 2.4 in fēstō inside the ablative absolute (as 1 Kgs 8:2)
    **Apply:** `2Chr.5.3` la: `Isrāēlītīs,` → `Isrāēlītīs`

38. **5:4** (punct) 2.3 colon after the cum clause → comma (as 1 Kgs 8:3)
    **Apply:** `2Chr.5.4` la: `senātōrēs:` → `senātōrēs,`

39. **5:5** (punct) 2.4 no comma before et joining objects; 2.2 colon → full stop, new sentence at Quibus (as 1 Kgs 8:5)
    **Apply:** `2Chr.5.5` la: `tabernāculum,` → `tabernāculum`
    **Apply:** `2Chr.5.5` la: `supellectilem: quibus` → `supellectilem. Quibus`

40. **5:6** (punct) 2.4 no comma inside the compound subject
    **Apply:** `2Chr.5.6` la: `rēx,` → `rēx`

41. **5:9** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `2Chr.5.9` la: `arca:` → `arca;`

42. **5:13** (punct) 2.4 no comma before -que item, nor between two predicates of one verb; colon after the cum clause → comma
    **Apply:** `2Chr.5.13` la: `cymbalīs,` → `cymbalīs`
    **Apply:** `2Chr.5.13` la: `bonus,` → `bonus`
    **Apply:** `2Chr.5.13` la: `concelebrandō:` → `concelebrandō,`

43. **6:1** (punct) 2.4 vocative marked off (as 1 Kgs 8:12)
    **Apply:** `2Chr.6.1` la: `tibi` → `tibi,`

44. **6:3** (para,punct) 2.7 new action after the poetry, NRSVue and 1 Kgs 8:14 break: \m → \p; 2.4 no comma before et joining the two participles
    **Apply:** `2Chr.6.3` la: `\m \v 3` → `\p \v 3`
    **Apply:** `2Chr.6.3` la: `rēx,` → `rēx`

45. **6:5** (punct) 2.4 no comma before the accusative and infinitive; colon between the long neque members → ;
    **Apply:** `2Chr.6.5` la: `enim,` → `enim`
    **Apply:** `2Chr.6.5` la: `dēstināsse:` → `dēstināsse;`

46. **6:7** (punct) 2.4 no comma before the infinitive; colon closing the cum clause → comma
    **Apply:** `2Chr.6.7` la: `esset,` → `esset`
    **Apply:** `2Chr.6.7` la: `cōnstruere:` → `cōnstruere,`

47. **6:9** (punct) 2.4 participle phrase marked off (as 1 Kgs 8:19)
    **Apply:** `2Chr.6.9` la: `fīlium` → `fīlium,`

48. **6:10** (punct) 2.2 colon before nam → full stop (as 1 Kgs 8:20)
    **Apply:** `2Chr.6.10` la: `præstitit: nam` → `præstitit. Nam`

49. **6:12** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `2Chr.6.12` la: `Jōvæ` → `Jōvæ,`

50. **6:14** (punct) 4B no commas in the short neque … neque pair; colon before the relative → comma; verse-final colon before 6:15's relative → comma
    **Apply:** `2Chr.6.14` la: `est,` → `est`
    **Apply:** `2Chr.6.14` la: `cælīs,` → `cælīs`
    **Apply:** `2Chr.6.14` la: `terrīs:` → `terrīs,`
    **Apply:** `2Chr.6.14` la: `obtemperantēs:` → `obtemperantēs,`

51. **6:16** (punct) 2.3 colon before the sī clause → comma (as 1 Kgs 8:25)
    **Apply:** `2Chr.6.16` la: `sedeat:` → `sedeat,`

52. **6:17** (punct) 2.4 vocative marked off on both sides
    **Apply:** `2Chr.6.17` la: `Nunc` → `Nunc,`

53. **6:19** (punct) 2.3 ; between the two imperative clauses after the vocative (as 1 Kgs 8:28)
    **Apply:** `2Chr.6.19` la: `Deus,` → `Deus;`

54. **6:22** (punct) 2.3 ; inside the sī clause → comma; colon before the apodosis → comma (as 1 Kgs 8:31)
    **Apply:** `2Chr.6.22` la: `fuerit;` → `fuerit,`
    **Apply:** `2Chr.6.22` la: `fuerit:` → `fuerit,`

55. **6:23** (punct) 4B no comma in the short et … et pair
    **Apply:** `2Chr.6.23` la: `damnātō,` → `damnātō`

56. **6:24** (punct) 2.2 colon before the apodosis → comma (as 1 Kgs 8:33)
    **Apply:** `2Chr.6.24` la: `ōrābunt:` → `ōrābunt,`

57. **6:25** (punct) ; → , in the run of imperatives, as 1 Kgs 8:34
    **Apply:** `2Chr.6.25` la: `ignōscitō;` → `ignōscitō,`

58. **6:26** (punct) 2.4 no comma before -que joining the ablative absolutes, none after et before the ablative absolute; colon before the apodosis → comma
    **Apply:** `2Chr.6.26` la: `cælō,` → `cælō`
    **Apply:** `2Chr.6.26` la: `et,` → `et`
    **Apply:** `2Chr.6.26` la: `recēdent:` → `recēdent,`

59. **6:27** (punct) 2.4 no comma before et joining two genitives; ; → , as 1 Kgs 8:36
    **Apply:** `2Chr.6.27` la: `servōrum,` → `servōrum`
    **Apply:** `2Chr.6.27` la: `dīrigēns;` → `dīrigēns,`

60. **6:28** (punct) 2.2 verse-final colon, the sentence running on (6:29 objects of 6:30) → comma
    **Apply:** `2Chr.6.28` la: `erit:` → `erit,`

61. **6:29** (punct) 5A no comma after quī before the participle phrase (as 1 Kgs 8:38)
    **Apply:** `2Chr.6.29` la: `quī,` → `quī`

62. **6:30** (punct) paren flag: bracket kept round the nam aside, ; before it and : inside dropped, comma after (as 1 Kgs 8:39)
    **Apply:** `2Chr.6.30` la: `habēbis;` → `habēbis`
    **Apply:** `2Chr.6.30` la: `perspicis:)` → `perspicis),`

63. **6:31** (punct) 5A no comma after ut before the participle phrase
    **Apply:** `2Chr.6.31` la: `ut,` → `ut`

64. **6:32** (punct) 2.4 no commas before et/-que joining words of one phrase (as 1 Kgs 8:41-42); colon before the apodosis → comma
    **Apply:** `2Chr.6.32` la: `extrāneī,` → `extrāneī`
    **Apply:** `2Chr.6.32` la: `nōmine,` → `nōmine`
    **Apply:** `2Chr.6.32` la: `fortī,` → `fortī`
    **Apply:** `2Chr.6.32` la: `fuerint:` → `fuerint,`

65. **6:33** (punct) 2.3 colons before ut and utque → commas; 2.4 no comma before the accusative and infinitive (as 1 Kgs 8:43)
    **Apply:** `2Chr.6.33` la: `concēditō:` → `concēditō,`
    **Apply:** `2Chr.6.33` la: `tuī:` → `tuī,`
    **Apply:** `2Chr.6.33` la: `sciātur,` → `sciātur`

66. **6:34** (punct) 2.4 participle phrase marked off (as 1 Kgs 8:44); colon before the apodosis → comma
    **Apply:** `2Chr.6.34` la: `tuī` → `tuī,`
    **Apply:** `2Chr.6.34` la: `cōnstrūctam:` → `cōnstrūctam,`

67. **6:36** (punct) paren flag: bracket kept as 1 Kgs 8:46, comma after it, relative marked off; 5A no comma after Sī; 4B sīve … sīve
    **Apply:** `2Chr.6.36` la: `“Sī,` → `“Sī`
    **Apply:** `2Chr.6.36` la: `peccāverint,` → `peccāverint`
    **Apply:** `2Chr.6.36` la: `enim` → `enim,`
    **Apply:** `2Chr.6.36` la: `peccet,)` → `peccet),`
    **Apply:** `2Chr.6.36` la: `remōtiōrem,` → `remōtiōrem`

68. **6:38** (punct) 2.4 no comma before -que joining two ablatives; colon before the apodosis → comma
    **Apply:** `2Chr.6.38` la: `mente,` → `mente`
    **Apply:** `2Chr.6.38` la: `ædificāvī:` → `ædificāvī,`

69. **6:40** (punct) 4B no comma in the short et … et pair
    **Apply:** `2Chr.6.40` la: `apertōs,` → `apertōs`

70. **6:41** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Chr.6.41` la: `fortitūdinis:` → `fortitūdinis;`

71. **6:42** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Chr.6.42` la: `āversārī:` → `āversārī;`

72. **7:1** (punct) 2.2 colon after the postquam clause before its main clause → comma
    **Apply:** `2Chr.7.1` la: `fēcit:` → `fēcit,`

73. **7:3** (punct) 2.4 no comma before et joining two objects of videntēs; ablative absolute closed by a comma
    **Apply:** `2Chr.7.3` la: `dēferrī,` → `dēferrī`
    **Apply:** `2Chr.7.3` la: `vultibus` → `vultibus,`

74. **7:4** (punct) 2.2 verse-final colon leads into nothing; 7:5 goes on with -que → ;
    **Apply:** `2Chr.7.4` la: `fēcērunt:` → `fēcērunt;`

75. **7:5** (punct) 2.2 colon → ; (consequence); verse-final ; → comma, since 7:6's ablative absolutes belong to this sentence (2.3)
    **Apply:** `2Chr.7.5` la: `mīllia:` → `mīllia;`
    **Apply:** `2Chr.7.5` la: `populus;` → `populus,`

76. **7:6** (punct) 2.2/2.3 colon before the second relative clause (et per quæ) → comma
    **Apply:** `2Chr.7.6` la: `celebrandum:` → `celebrandum,`

77. **7:7** (punct) 2.3 colons before quoniam and causal quod → commas; 4B no comma in the short et … et list
    **Apply:** `2Chr.7.7` la: `positum:` → `positum,`
    **Apply:** `2Chr.7.7` la: `fēcit:` → `fēcit,`
    **Apply:** `2Chr.7.7` la: `fertum,` → `fertum`

78. **7:11** (punct) 2.2 colon after the postquam clause (main clause appāruit in 7:12) → comma; 4B no comma in a short tum … tum pair
    **Apply:** `2Chr.7.11` la: `templō,` → `templō`
    **Apply:** `2Chr.7.11` la: `absolvit:` → `absolvit,`

79. **7:13** (punct) 2.3 no ; before the dependent sī clause of 7:14 (the protasis runs on to ego … exaudiam)
    **Apply:** `2Chr.7.13` la: `immīserō;` → `immīserō,`

80. **7:14** (punct) 2.3 colon between protasis and apodosis → comma; 5A no comma after et before the ablative absolute
    **Apply:** `2Chr.7.14` la: `præsentiam:` → `præsentiam,`
    **Apply:** `2Chr.7.14` la: `et,` → `et`

81. **7:16** (punct) 2.3 colon inside the ut clause (habeam still depends on ut) → comma, as the audited 1 Kgs 9:3
    **Apply:** `2Chr.7.16` la: `perpetuum:` → `perpetuum,`

82. **7:17** (punct) 2.3 colon between protasis and apodosis (7:18 ego … stabiliam) → comma, as 1 Kgs 9:4
    **Apply:** `2Chr.7.17` la: `cōnservāveris:` → `cōnservāveris,`

83. **7:18** (punct) 2.3 colon before quemadmodum → comma; 2.4 no comma before the accusative and infinitive (dēfutūrum), as 1 Kgs 9:5
    **Apply:** `2Chr.7.18` la: `stabiliam:` → `stabiliam,`
    **Apply:** `2Chr.7.18` la: `sum,` → `sum`

84. **7:21** (punct) 2.3 colon inside the ut clause (quærant still depends on ut) → comma
    **Apply:** `2Chr.7.21` la: `stupōrī:` → `stupōrī,`

85. **7:22** (punct) 2.2 colon → ; (consequence, proptereā), as the audited 1 Kgs 9:9
    **Apply:** `2Chr.7.22` la: `coluerint:` → `coluerint;`

86. **8:5** (punct) 4B short tum … tum pair; 2.4 no comma before -que closing a series; verse-final colon → ; (8:6 continues the list of objects, items with commas of their own)
    **Apply:** `2Chr.8.5` la: `superiōrem,` → `superiōrem`
    **Apply:** `2Chr.8.5` la: `portīs,` → `portīs`
    **Apply:** `2Chr.8.5` la: `mūnīta:` → `mūnīta;`

87. **8:6** (punct) 4B short vel … vel pair without comma; colon before breviter kept (summary)
    **Apply:** `2Chr.8.6` la: `Hierosolymīs,` → `Hierosolymīs`

88. **8:11** (punct) 2.4 no comma before the accusative and infinitive; colon before quoniam → comma
    **Apply:** `2Chr.8.11` la: `negāns,` → `negāns`
    **Apply:** `2Chr.8.11` la: `habitāret:` → `habitāret,`

89. **8:12** (punct) 2.2 verse-final colon leads into nothing; 8:13 solēbatque → ;
    **Apply:** `2Chr.8.12` la: `exstrūxerat:` → `exstrūxerat;`

90. **8:13** (punct) 4B no commas in the short et … et lists; verse-final colon → ; (8:14 statuitque)
    **Apply:** `2Chr.8.13` la: `sabbatīs,` → `sabbatīs`
    **Apply:** `2Chr.8.13` la: `novilūniīs,` → `novilūniīs`
    **Apply:** `2Chr.8.13` la: `azȳmālibus,` → `azȳmālibus`
    **Apply:** `2Chr.8.13` la: `umbrāculāribus:` → `umbrāculāribus;`

91. **8:14** (punct) 2.4 no comma before et joining two phrases with one verb; colon → ; before the next item (tum etiam); verse-final colon → . (8:15 can begin a sentence). Comma after ratiōnem kept so mūneris is not read with it
    **Apply:** `2Chr.8.14` la: `laudēs,` → `laudēs`
    **Apply:** `2Chr.8.14` la: `postulāret:` → `postulāret;`
    **Apply:** `2Chr.8.14` la: `præceptum:` → `præceptum.`

92. **8:15** (punct) 2.5 capital at the new sentence; 2.4 no comma before aut joining two phrases
    **Apply:** `2Chr.8.15` la: `neque` → `Neque`
    **Apply:** `2Chr.8.15` la: `rē,` → `rē`

93. **8:17** (punct) 2.4 no comma before et joining two phrases with one verb
    **Apply:** `2Chr.8.17` la: `Asiōngāber,` → `Asiōngāber`

94. **8:18** (punct) 2.4 no comma before et joining two objects
    **Apply:** `2Chr.8.18` la: `mīsit,` → `mīsit`

95. **9:3** (punct) 2.4 no comma before -que joining two objects of contemplāta, as the audited 1 Kgs 10:4
    **Apply:** `2Chr.9.3` la: `sapientiam,` → `sapientiam`

96. **9:4** (punct) 4B short et … et list without commas; participle phrase stupōre exanimāta closed by a comma; as the audited 1 Kgs 10:5
    **Apply:** `2Chr.9.4` la: `vīctum,` → `vīctum`
    **Apply:** `2Chr.9.4` la: `accubātiōnem,` → `accubātiōnem`
    **Apply:** `2Chr.9.4` la: `vestītum,` → `vestītum`
    **Apply:** `2Chr.9.4` la: `exanimāta` → `exanimāta,`

97. **9:6** (punct) 5A no comma after ut before the nested cum clause; 2.4 no comma before the accusative and infinitive
    **Apply:** `2Chr.9.6` la: `ut,` → `ut`
    **Apply:** `2Chr.9.6` la: `comperiam,` → `comperiam`

98. **9:9** (punct) 2.4 no comma before et joining two objects; colon before the connecting relative (a new statement) → .
    **Apply:** `2Chr.9.9` la: `talenta,` → `talenta`
    **Apply:** `2Chr.9.9` la: `cōpiam: cum` → `cōpiam. Cum`

99. **9:11** (punct) 2.4 no comma before et joining the last item
    **Apply:** `2Chr.9.11` la: `citharāsque,` → `citharāsque`

100. **9:13** (punct) 2.2 verse-final colon → comma (9:14 præter ea continues), as 1 Kgs 10:14
    **Apply:** `2Chr.9.13` la: `talenta:` → `talenta,`

101. **9:20** (punct) 2.4 no comma before -que joining two subjects; colon before nam → ;
    **Apply:** `2Chr.9.20` la: `pōtōria,` → `pōtōria`
    **Apply:** `2Chr.9.20` la: `probātissimō:` → `probātissimō;`

102. **9:23** (punct) 2.3 no ; before the parallel ut clause (utque) → comma; no comma before the causā phrase; as 1 Kgs 10:24
    **Apply:** `2Chr.9.23` la: `Solomōnis,` → `Solomōnis`
    **Apply:** `2Chr.9.23` la: `habēbat;` → `habēbat,`

103. **9:25** (punct) 2.4 no comma before et joining two objects; verse-final colon → ; (9:26 imperāvitque)
    **Apply:** `2Chr.9.25` la: `mīlle,` → `mīlle`
    **Apply:** `2Chr.9.25` la: `disposuit:` → `disposuit;`

104. **10:1** (punct) colon inside the bracket leads into nothing; comma after it as the audited 1 Kgs 12:1
    **Apply:** `2Chr.10.1` la: `creārent:)` → `creārent),`

105. **10:2** (punct) 2.4 apposition marked off; stray comma before the bracket dropped (as 1 Kgs 12:2)
    **Apply:** `2Chr.10.2` la: `Jeroboāmus` → `Jeroboāmus,`
    **Apply:** `2Chr.10.2` la: `Ægyptō,` → `Ægyptō`

106. **10:4** (punct) no comma after ut before the nested clause (5A); none before -que joining objects; colon → ; (1 Kgs 12:4)
    **Apply:** `2Chr.10.4` la: `ut,` → `ut`
    **Apply:** `2Chr.10.4` la: `servitūtem,` → `servitūtem`
    **Apply:** `2Chr.10.4` la: `levāret:` → `levāret;`

107. **10:6** (punct) 2.1 indirect question (ecquid + subjunctive) loses its ?
    **Apply:** `2Chr.10.6` la: `respondērētur?` → `respondērētur.`

108. **10:7** (punct) reported speech: colons → commas round the sī clause (as the audited 1 Kgs 12:7)
    **Apply:** `2Chr.10.7` la: `respondent:` → `respondent,`
    **Apply:** `2Chr.10.7` la: `det:` → `det,`

109. **10:9** (punct) no commas inside the prepositional phrase ā jugō … impositō (as 1 Kgs 12:9)
    **Apply:** `2Chr.10.9` la: `jugō,` → `jugō`
    **Apply:** `2Chr.10.9` la: `impositō,` → `impositō`

110. **10:10** (punct) no comma before comparative quam; verse-final colon → ; (as 1 Kgs 12:10)
    **Apply:** `2Chr.10.10` la: `esse,` → `esse`
    **Apply:** `2Chr.10.10` la: `truncum:` → `truncum;`

111. **10:11** (punct) 2.2 colon → ; (as 1 Kgs 12:11)
    **Apply:** `2Chr.10.11` la: `esse:` → `esse;`

112. **10:12** (punct) colon after the cum clause before its main clause (10:13) → comma
    **Apply:** `2Chr.10.12` la: `revertissent:` → `revertissent,`

113. **10:13** (punct) colon leads into nothing → comma (as 1 Kgs 12:13)
    **Apply:** `2Chr.10.13` la: `asperius:` → `asperius,`

114. **10:14** (punct) 2.2 colon → ; between the two halves, commas within them (as the audited 1 Kgs 12:14)
    **Apply:** `2Chr.10.14` la: `pressit;` → `pressit,`
    **Apply:** `2Chr.10.14` la: `augēbō:` → `augēbō;`
    **Apply:** `2Chr.10.14` la: `animadvertit;` → `animadvertit,`

115. **10:15** (punct) colon before the ablative absolute → comma (1 Kgs 12:15); apposition marked off
    **Apply:** `2Chr.10.15` la: `rēx:` → `rēx,`
    **Apply:** `2Chr.10.15` la: `Jeroboāmō` → `Jeroboāmō,`
    **Apply:** `2Chr.10.15` la: `fīliō` → `fīliō,`

116. **10:17** (punct) verse-final colon leads into nothing (10:18 relative connective ā quō) → ;
    **Apply:** `2Chr.10.17` la: `Roboāmus:` → `Roboāmus;`

117. **11:3** (punct) 2.4 apposition marked off (as 1 Kgs 12:23)
    **Apply:** `2Chr.11.3` la: `Roboāmō` → `Roboāmō,`
    **Apply:** `2Chr.11.3` la: `fīliō` → `fīliō,`

118. **11:4** (punct) ; before enim (as 1 Kgs 12:24)
    **Apply:** `2Chr.11.4` la: `reverterentur:` → `reverterentur;`

119. **11:10** (punct) colon before a relative clause → comma
    **Apply:** `2Chr.11.10` la: `Hebrōnem:` → `Hebrōnem,`

120. **11:14** (punct) ablative absolute marked off; ; before the dependent proptereā quod clause → comma
    **Apply:** `2Chr.11.14` la: `Lēvītæ` → `Lēvītæ,`
    **Apply:** `2Chr.11.14` la: `recēperant;` → `recēperant,`

121. **11:16** (punct) no comma between object and subject; verse-final colon → ; (11:17 atque ita)
    **Apply:** `2Chr.11.16` la: `Lēvītās,` → `Lēvītās`
    **Apply:** `2Chr.11.16` la: `sacrificandum:` → `sacrificandum;`

122. **11:17** (punct) ; before nam
    **Apply:** `2Chr.11.17` la: `stabilīvērunt:` → `stabilīvērunt;`

123. **11:18** (punct) appositions marked off; verse-final colon before the relative ex quā (11:19) → comma
    **Apply:** `2Chr.11.18` la: `Mahalatham` → `Mahalatham,`
    **Apply:** `2Chr.11.18` la: `Abīchāilem` → `Abīchāilem,`
    **Apply:** `2Chr.11.18` la: `Vulgāta.\f*:` → `Vulgāta.\f*,`

124. **11:19** (punct) no comma before et in A, B et C
    **Apply:** `2Chr.11.19` la: `Samarīam,` → `Samarīam`

125. **11:21** (punct) bracket kept (an aside; commas would pile); stray comma before it dropped; colon → ; inside; no comma in the short et pair; comma after the bracket, 11:22 goes on
    **Apply:** `2Chr.11.21` la: `concubīnās,` → `concubīnās`
    **Apply:** `2Chr.11.21` la: `sexāgintā: genuitque` → `sexāgintā; genuitque`
    **Apply:** `2Chr.11.21` la: `duodētrīgintā,` → `duodētrīgintā`
    **Apply:** `2Chr.11.21` la: `sexāgintā:)` → `sexāgintā),`

126. **11:22** (punct) no comma between object and its predicate complement
    **Apply:** `2Chr.11.22` la: `Ābīam,` → `Ābīam`

127. **12:1** (punct) 5A no comma after cum before the ablative absolute; no commas in the compound subject; colon before the main clause (12:2–3) → comma
    **Apply:** `2Chr.12.1` la: `cum,` → `cum`
    **Apply:** `2Chr.12.1` la: `simul,` → `simul`
    **Apply:** `2Chr.12.1` la: `Isrāēlītæ, dēseruissent:` → `Isrāēlītæ dēseruissent,`

128. **12:2** (punct) apposition marked off (as 1 Kgs 14:25)
    **Apply:** `2Chr.12.2` la: `Sesacus` → `Sesacus,`
    **Apply:** `2Chr.12.2` la: `rēx` → `rēx,`

129. **12:7** (punct) no comma before acc. + inf.; colon after the cum clause → comma; ; after the quoniam clause → comma
    **Apply:** `2Chr.12.7` la: `Jōva,` → `Jōva`
    **Apply:** `2Chr.12.7` la: `summīsisse:` → `summīsisse,`
    **Apply:** `2Chr.12.7` la: `summīsērunt;` → `summīsērunt,`

130. **12:10** (punct) verse-final colon before the relative quōs (12:11) → comma (as 1 Kgs 14:27)
    **Apply:** `2Chr.12.10` la: `commīsit:` → `commīsit,`

131. **12:12** (punct) colon after the cum clause → comma
    **Apply:** `2Chr.12.12` la: `summīsisset:` → `summīsisset,`

132. **12:13** (punct) no comma between subject and verb; 5A none after ut before the participle phrase
    **Apply:** `2Chr.12.13` la: `Roboāmus,` → `Roboāmus`
    **Apply:** `2Chr.12.13` la: `ut,` → `ut`

133. **12:15** (punct) no comma before et joining two genitives
    **Apply:** `2Chr.12.15` la: `vātis,` → `vātis`

134. **12:16** (punct) colon after the postquam clause → comma
    **Apply:** `2Chr.12.16` la: `est:` → `est,`

135. **13:4** (punct) 2.1 no ! after a command with vocatives
    **Apply:** `2Chr.13.4` la: `Isrāēlītæ!` → `Isrāēlītæ.`

136. **13:5** (punct) 2.2 colon before the explanation of hoc (no comma before acc. + inf.); apposition closed
    **Apply:** `2Chr.13.5` la: `est,` → `est:`
    **Apply:** `2Chr.13.5` la: `Deum` → `Deum,`

137. **13:6** (punct) apposition marked off; verse-final colon (13:7 relative connective ad quem) → ;
    **Apply:** `2Chr.13.6` la: `Jeroboāmus` → `Jeroboāmus,`
    **Apply:** `2Chr.13.6` la: `fēcit:` → `fēcit;`

138. **13:7** (punct) apposition marked off; colon leads into nothing → ;
    **Apply:** `2Chr.13.7` la: `Roboāmum` → `Roboāmum,`
    **Apply:** `2Chr.13.7` la: `fīlium cōnspirārunt:` → `fīlium, cōnspirārunt;`

139. **13:8** (punct) colon leads into nothing → ;
    **Apply:** `2Chr.13.8` la: `multitūdō:` → `multitūdō;`

140. **13:9** (punct) no comma before et joining the two nouns of the ablative absolute
    **Apply:** `2Chr.13.9` la: `prōgnātīs,` → `prōgnātīs`

141. **13:10** (punct) colon inside the et … et object list → comma closing the relative
    **Apply:** `2Chr.13.10` la: `relīquimus:` → `relīquimus,`

142. **13:11** (punct) verse-final colon: 13:12 can begin a sentence → . (capital in 13:12's row)
    **Apply:** `2Chr.13.11` la: `dērelictī:` → `dērelictī.`

143. **13:13** (punct) colon → ;; 4B no comma in the short et … et pair
    **Apply:** `2Chr.13.13` la: `tergō:` → `tergō;`
    **Apply:** `2Chr.13.13` la: `mīlitēs,` → `mīlitēs`

144. **13:14** (punct) no comma before acc. + inf.; colon after the cum clause → comma
    **Apply:** `2Chr.13.14` la: `vidērent,` → `vidērent`
    **Apply:** `2Chr.13.14` la: `tergō:` → `tergō,`

145. **13:15** (punct) colon leads into nothing → ;
    **Apply:** `2Chr.13.15` la: `Jūdæī:` → `Jūdæī;`

146. **13:19** (punct) participle phrase marked off, not the subject from its verb; verse-final colon (13:20 nec deinceps) → ;
    **Apply:** `2Chr.13.19` la: `persecūtus Ābīās,` → `persecūtus, Ābīās`
    **Apply:** `2Chr.13.19` la: `colōniīs:` → `colōniīs;`

147. **13:21** (punct) no comma between subject (with bare participle) and verb; none before et joining objects
    **Apply:** `2Chr.13.21` la: `corrōborātus,` → `corrōborātus`
    **Apply:** `2Chr.13.21` la: `vīgintī,` → `vīgintī`

148. **13:22** (punct) no comma before -que joining nouns
    **Apply:** `2Chr.13.22` la: `rēbus,` → `rēbus`

149. **14:1** (punct) 2.4 postquam clause closed by comma, not colon; apposition marked off (as 1 Kgs 15:24); colon before the relative → ,
    **Apply:** `2Chr.14.1` la: `est:` → `est,`
    **Apply:** `2Chr.14.1` la: `Asa` → `Asa,`
    **Apply:** `2Chr.14.1` la: `fīlius:` → `fīlius,`

150. **14:3** (punct) list of clauses explaining 14:2's colon: colons → ;
    **Apply:** `2Chr.14.3` la: `sustulit:` → `sustulit;`
    **Apply:** `2Chr.14.3` la: `succīdit:` → `succīdit;`

151. **14:4** (punct) no comma before -que joining two infinitives of one verb; colon → ; (list goes on in 14:5)
    **Apply:** `2Chr.14.4` la: `studēre,` → `studēre`
    **Apply:** `2Chr.14.4` la: `jussit:` → `jussit;`

152. **14:6** (punct) colon before the dependent quoniam clause → ,
    **Apply:** `2Chr.14.6` la: `Jūdæā:` → `Jūdæā,`

153. **14:7** (punct) colon before the dependent quandoquidem clause → ,
    **Apply:** `2Chr.14.7` la: `est:` → `est,`

154. **14:8** (punct) colon before the relative → ,
    **Apply:** `2Chr.14.8` la: `mīllia:` → `mīllia,`

155. **14:9** (punct) no comma before et joining two phrases of one verb; verse-final colon closing the cum clause → ,
    **Apply:** `2Chr.14.9` la: `mīllibus,` → `mīllibus`
    **Apply:** `2Chr.14.9` la: `pervēnisset:` → `pervēnisset,`

156. **14:12** (punct) 2.4 participle phrase marked off; verse-final colon before the relative of 14:13 → ,
    **Apply:** `2Chr.14.12` la: `Æthiopēs` → `Æthiopēs,`
    **Apply:** `2Chr.14.12` la: `fūgērunt:` → `fūgērunt,`

157. **15:2** (punct) colons between joined main clauses → ;
    **Apply:** `2Chr.15.2` la: `eō:` → `eō;`
    **Apply:** `2Chr.15.2` la: `vōbīs:` → `vōbīs;`

158. **15:3** (punct) verse-final colon before sed (15:4) → ;
    **Apply:** `2Chr.15.3` la: `Isrāēlītæ:` → `Isrāēlītæ;`

159. **15:4** (punct) colon closing the cum clause → ,
    **Apply:** `2Chr.15.4` la: `quæsīssent:` → `quæsīssent,`

160. **15:5** (punct) colon before the causal quod clause → ,
    **Apply:** `2Chr.15.5` la: `commeābant:` → `commeābant,`

161. **15:6** (punct) no comma before et joining two short subjects of one verb; ; before the ablative absolute → ,
    **Apply:** `2Chr.15.6` la: `gente,` → `gente`
    **Apply:** `2Chr.15.6` la: `cōnflīgeret;` → `cōnflīgeret,`

162. **15:7** (punct) colon before enim → ;
    **Apply:** `2Chr.15.7` la: `remollēscite:` → `remollēscite;`

163. **15:8** (punct) no comma before et joining two ex-phrases of one verb (sustulit)
    **Apply:** `2Chr.15.8` la: `fīnibus,` → `fīnibus`

164. **15:9** (punct) no comma before the accusative and infinitive; the tum … tum members are long, commas kept
    **Apply:** `2Chr.15.9` la: `vidērent,` → `vidērent`

165. **15:11** (punct) no comma before -que joining two objects (600 for 700 documented, edition.md Left out)
    **Apply:** `2Chr.15.11` la: `sescentōs,` → `sescentōs`

166. **15:12** (punct) verse-final colon: the ut clause runs on (ac … morerētur, 15:13) → ,
    **Apply:** `2Chr.15.12` la: `studērent:` → `studērent,`

167. **15:13** (punct) verse-final colon leading into nothing → ; (the main clause goes on, et … jūrārunt)
    **Apply:** `2Chr.15.13` la: `fēmina:` → `fēmina;`

168. **15:15** (punct) 2.4 participle phrase marked off (no comma between it and the object only)
    **Apply:** `2Chr.15.15` la: `quī` → `quī,`

169. **15:17** (punct) verse-final colon leading into nothing → ;
    **Apply:** `2Chr.15.17` la: `integrō:` → `integrō;`

170. **15:18** (punct) apposition list closed by a comma (as 1 Kgs 15:15); colon leading into nothing → ;
    **Apply:** `2Chr.15.18` la: `vāsa` → `vāsa,`
    **Apply:** `2Chr.15.18` la: `intulit:` → `intulit;`

171. **16:1** (punct) colon before the ut clause → ,
    **Apply:** `2Chr.16.1` la: `mūniēbat:` → `mūniēbat,`

172. **16:3** (punct) no comma before -que joining phrases (as 1 Kgs 15:19); colon → . (as 1 Kgs 15:19 *mittō. Ī*)
    **Apply:** `2Chr.16.3` la: `tē,` → `tē`
    **Apply:** `2Chr.16.3` la: `mittō: age,` → `mittō. Age,`

173. **16:6** (punct) colon before the relative → , (as 1 Kgs 15:22)
    **Apply:** `2Chr.16.6` la: `sustulērunt:` → `sustulērunt,`

174. **16:7** (punct) 2.4 participle phrase marked off
    **Apply:** `2Chr.16.7` la: `fātidicus` → `fātidicus,`

175. **16:8** (punct) no comma before -que joining two subjects of one verb
    **Apply:** `2Chr.16.8` la: `cōpiæ,` → `cōpiæ`

176. **16:12** (punct) colon leading into nothing → ;
    **Apply:** `2Chr.16.12` la: `morbō:` → `morbō;`

177. **16:13** (punct) verse-final colon leading into nothing → ; (et humātus est follows)
    **Apply:** `2Chr.16.13` la: `quadrāgēsimō:` → `quadrāgēsimō;`

178. **16:14** (punct) colon leading into nothing → ;
    **Apply:** `2Chr.16.14` la: `excīderat:` → `excīderat;`

179. **17:1** (punct) apposition marked off (as 1 Kgs 15:24 *Jōsāphātus, ejus fīlius*)
    **Apply:** `2Chr.17.1` la: `Jōsāphātus` → `Jōsāphātus,`

180. **17:2** (punct) 4B no comma in a short tum … tum pair
    **Apply:** `2Chr.17.2` la: `Jūdæā,` → `Jūdæā`

181. **17:3** (punct) ; before the dependent quoniam clause → ,
    **Apply:** `2Chr.17.3` la: `Jōvā;` → `Jōvā,`

182. **17:4** (punct) colon before the comparative clause → ,
    **Apply:** `2Chr.17.4` la: `vīxit:` → `vīxit,`

183. **17:7** (punct) verse-final colon: the object list runs on (et cum iīs Lēvītās, 17:8) → ,
    **Apply:** `2Chr.17.7` la: `docērent:` → `docērent,`

184. **17:9** (punct) colon before the relative → ,; 2.4 participle phrase marked off
    **Apply:** `2Chr.17.9` la: `circumferentēs: quī` → `circumferentēs, quī,`

185. **17:11** (punct) no comma before et joining subjects/objects of one verb; colon before sed → , (nec sōlum … sed etiam)
    **Apply:** `2Chr.17.11` la: `pendēbātur,` → `pendēbātur`
    **Apply:** `2Chr.17.11` la: `tribūtum:` → `tribūtum,`
    **Apply:** `2Chr.17.11` la: `septingentōs,` → `septingentōs`

186. **17:12** (punct) colon closing the cum clause → ,
    **Apply:** `2Chr.17.12` la: `Jōsāphātus:` → `Jōsāphātus,`

187. **17:16** (punct) apposition marked off
    **Apply:** `2Chr.17.16` la: `Amasīās` → `Amasīās,`

188. **18:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Chr.18.2` la: `multitūdinem:` → `multitūdinem;`

189. **18:3** (para,punct) 2.7 \p at the direct reply to reported speech (as 1 Kgs 22:4); colon before sed (18:4) → ;
    **Apply:** `2Chr.18.3` la: `comitārī.` → `comitārī. \p`
    **Apply:** `2Chr.18.3` la: `tuīs:` → `tuīs;`

190. **18:5** (punct) 2.1 indirect question loses ? (as 1 Kgs 22:6); ; before nam
    **Apply:** `2Chr.18.5` la: `necne?` → `necne.`
    **Apply:** `2Chr.18.5` la: `adoriātur:` → `adoriātur;`

191. **18:7** (para,punct) 2.7 \p at each change of speaker (as 1 Kgs 22:8); colon between two relatives → , (as 1 Kgs)
    **Apply:** `2Chr.18.7` la: `\v 7` → `\p \v 7`
    **Apply:** `2Chr.18.7` la: `petere:` → `petere,`
    **Apply:** `2Chr.18.7` la: `fīlius.”` → `fīlius.” \p`

192. **18:10** (punct) 2.4 no comma before acc. and inf.
    **Apply:** `2Chr.18.10` la: `Jōva,` → `Jōva`

193. **18:11** (punct) 2.2 colon between clauses (command, then promise) → ;
    **Apply:** `2Chr.18.11` la: `Galaadītārum:` → `Galaadītārum;`

194. **18:12** (punct) 2.4 no comma after ut before the nested quoniam clause
    **Apply:** `2Chr.18.12` la: `ut,` → `ut`

195. **18:13** (punct) 2.4 no comma before acc. and inf. (as 1 Kgs 22:14)
    **Apply:** `2Chr.18.13` la: `est,` → `est`

196. **18:14** (para,punct) 2.7 \p at the new scene (NRSVue 14) and at the reply (as 1 Kgs 22:15); ubi clause marked off; colon → ;
    **Apply:** `2Chr.18.14` la: `\v 14 Deinde` → `\p \v 14 Deinde,`
    **Apply:** `2Chr.18.14` la: `nōn?”` → `nōn?” \p`
    **Apply:** `2Chr.18.14` la: `vertat:` → `vertat;`

197. **18:15** (para,punct) 2.7 change of speaker; no comma before comparative quam (as 1 Kgs 22:16)
    **Apply:** `2Chr.18.15` la: `\v 15` → `\p \v 15`
    **Apply:** `2Chr.18.15` la: `aliud,` → `aliud`
    **Apply:** `2Chr.18.15` la: `vērum,` → `vērum`

198. **18:16** (para,punct) 2.7 change of speaker; inner colon → ; (as 1 Kgs 22:17)
    **Apply:** `2Chr.18.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Chr.18.16` la: `dominōs:` → `dominōs;`

199. **18:17** (para,punct) 2.7 change of speaker; no comma before acc. and inf.
    **Apply:** `2Chr.18.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Chr.18.17` la: `prædīxī,` → `prædīxī`

200. **18:19** (punct) 2.4 no comma after ut before the participle phrase; colon after the ablative absolute (main clause follows in 18:20) → , (as 1 Kgs 22:20)
    **Apply:** `2Chr.18.19` la: `ut,` → `ut`
    **Apply:** `2Chr.18.19` la: `dīcentibus:` → `dīcentibus,`

201. **18:22** (punct) 2.4 no comma before acc. and inf. (as 1 Kgs 22:23)
    **Apply:** `2Chr.18.22` la: `scītō,` → `scītō`

202. **18:26** (punct) 2.4 no comma before atque joining two infinitives of one verb (as 1 Kgs 22:27)
    **Apply:** `2Chr.18.26` la: `jubēte,` → `jubēte`

203. **18:29** (punct) 2.4 participle phrase closed by comma (as 1 Kgs 22:30); note kept
    **Apply:** `2Chr.18.29` la: `initūrus` → `initūrus,`

204. **18:31** (punct) 2.2 colon after the cum clause (no speech: Hebrew he cried out) → ,
    **Apply:** `2Chr.18.31` la: `Jōsāphātus:` → `Jōsāphātus,`

205. **18:32** (punct) 2.4 no comma before acc. and inf.
    **Apply:** `2Chr.18.32` la: `prīncipēs,` → `prīncipēs`

206. **18:34** (punct) 2.4 ablative absolute marked off (as 1 Kgs 22:35)
    **Apply:** `2Chr.18.34` la: `diē` → `diē,`

207. **19:2** (punct) 2.4 no comma before et joining two infinitives of one construction; colon before sed (19:3) → ;
    **Apply:** `2Chr.19.2` la: `auxilium,` → `auxilium`
    **Apply:** `2Chr.19.2` la: `darēs:` → `darēs;`

208. **19:4** (punct) 2.4 participle phrase marked off
    **Apply:** `2Chr.19.4` la: `Jōsāphātus` → `Jōsāphātus,`

209. **19:10** (punct) 2.2 colon closing the dependent clauses before the main verb → ,
    **Apply:** `2Chr.19.10` la: `est:` → `est,`

210. **19:11** (punct) 2.2 colon between parallel clauses → ; colon before a new sentence (exhortation) → .
    **Apply:** `2Chr.19.11` la: `Jōvānā:` → `Jōvānā;`
    **Apply:** `2Chr.19.11` la: `erunt: præstāte` → `erunt. Præstāte`

211. **20:4** (punct) 2.2 colon closing the cum clause before main locūtus est (20:5) → ,
    **Apply:** `2Chr.20.4` la: `convēnissent:` → `convēnissent,`

212. **20:5** (punct) 2.4 participle phrase marked off
    **Apply:** `2Chr.20.5` la: `Jōsāphātus` → `Jōsāphātus,`

213. **20:12** (punct) 2.2 colon before a consequence clause → ;
    **Apply:** `2Chr.20.12` la: `sustineāmus:` → `sustineāmus;`

214. **20:15** (punct) 2.4 vocatives marked off; ; before enim
    **Apply:** `2Chr.20.15` la: `“Attendite` → `“Attendite,`
    **Apply:** `2Chr.20.15` la: `tū rēx` → `tū, rēx`
    **Apply:** `2Chr.20.15` la: `expavēscātis:` → `expavēscātis;`

215. **20:16** (punct) ; before enim
    **Apply:** `2Chr.20.16` la: `eōs:` → `eōs;`

216. **20:17** (punct) 2.2 colon leading into nothing (a further command) → ;
    **Apply:** `2Chr.20.17` la: `Hierosolymītānī:` → `Hierosolymītānī;`

217. **20:20** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `2Chr.20.20` la: `cōnsistētis:` → `cōnsistētis;`

218. **20:25** (punct) colon → ;; paren flag: bracket kept round the aside, stray comma before it dropped, comma after it closing the ablative absolute (as 11:21)
    **Apply:** `2Chr.20.25` la: `dīripiunt:` → `dīripiunt;`
    **Apply:** `2Chr.20.25` la: `diēbus,` → `diēbus`
    **Apply:** `2Chr.20.25` la: `cōpia,)` → `cōpia),`

219. **20:27** (punct) 2.3 ; before dependent quod → ,
    **Apply:** `2Chr.20.27` la: `lætitiā;` → `lætitiā,`

220. **20:29** (punct) 2.3 ; before dependent cum → ,; no comma before acc.+inf.; final colon before ōtiumque (20:30) → ;
    **Apply:** `2Chr.20.29` la: `terrārum;` → `terrārum,`
    **Apply:** `2Chr.20.29` la: `audīrent,` → `audīrent`
    **Apply:** `2Chr.20.29` la: `pugnāvisse:` → `pugnāvisse;`

221. **20:31** (punct) 2.2 colon → ; (as 1 Kgs 22:42); numbers 35, 25 = Hebrew
    **Apply:** `2Chr.20.31` la: `ingressus:` → `ingressus;`

222. **20:35** (punct) 2.4 relative clause marked off; final colon leading into nothing → ;
    **Apply:** `2Chr.20.35` la: `eō` → `eō,`
    **Apply:** `2Chr.20.35` la: `gessit:` → `gessit;`

223. **20:36** (punct) 2.2 colon before relative connective → . + capital
    **Apply:** `2Chr.20.36` la: `Ciliciam: quās` → `Ciliciam. Quās`

224. **21:1** (punct) 2.3 ; closing the postquam clause before the main clause → ,
    **Apply:** `2Chr.21.1` la: `est;` → `est,`

225. **21:2** (punct) 2.2 final colon before the relative quibus (21:3) → ,
    **Apply:** `2Chr.21.2` la: `rēgis:` → `rēgis,`

226. **21:3** (punct) 2.2 colon before a contrasting clause (autem) → ;
    **Apply:** `2Chr.21.3` la: `Jūdæā:` → `Jūdæā;`

227. **21:4** (punct) 2.4 no comma before et joining two participle phrases / two objects of one verb
    **Apply:** `2Chr.21.4` la: `adeptus,` → `adeptus`
    **Apply:** `2Chr.21.4` la: `suōs,` → `suōs`

228. **21:5** (punct) 2.2 colon → ; (regnal formula, as 20:31); 32, 8 = Hebrew
    **Apply:** `2Chr.21.5` la: `cœpit:` → `cœpit;`

229. **21:6** (punct) paren flag: bracket kept round the nam aside, comma inside dropped and moved after it; final colon before neque tamen (21:7) → ;
    **Apply:** `2Chr.21.6` la: `exemplō,` → `exemplō`
    **Apply:** `2Chr.21.6` la: `mātrimōniō,)` → `mātrimōniō),`
    **Apply:** `2Chr.21.6` la: `offendit:` → `offendit;`

230. **21:7** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `2Chr.21.7` la: `prōmīserat,` → `prōmīserat`

231. **21:9** (punct) 2.2 colon closing the cum clause before main dūrat (21:10) → ,
    **Apply:** `2Chr.21.9` la: `dēvīcisset:` → `dēvīcisset,`

232. **21:10** (punct) 2.3 colon before dependent quoniam → ,
    **Apply:** `2Chr.21.10` la: `dēfēcit:` → `dēfēcit,`

233. **21:12** (punct) 2.4 detached apposition (as 20:19 ad Jōvam, Isrāēlītārum Deum,); no comma before aut joining two objects
    **Apply:** `2Chr.21.12` la: `Jōva` → `Jōva,`
    **Apply:** `2Chr.21.12` la: `tuum,` → `tuum`

234. **21:13** (punct) 2.2 colon closing the quoniam clause before main scītō (21:14) → ,
    **Apply:** `2Chr.21.13` la: `interfēcistī:` → `interfēcistī,`

235. **21:16** (punct) 2.2 final colon before the relative quī (21:17) → ,
    **Apply:** `2Chr.21.16` la: `proximōrum:` → `proximōrum,`

236. **21:19** (punct) no comma after ut before the ablative absolutes (ruling 5A); colon before neque → ;
    **Apply:** `2Chr.21.19` la: `ut,` → `ut`
    **Apply:** `2Chr.21.19` la: `gravissimō:` → `gravissimō;`

237. **21:20** (punct) 2.2 colons in the series of clauses → ;; 32, 8 = Hebrew
    **Apply:** `2Chr.21.20` la: `duōs:` → `duōs;`
    **Apply:** `2Chr.21.20` la: `octō:` → `octō;`
    **Apply:** `2Chr.21.20` la: `dēsīderātus:` → `dēsīderātus;`

238. **22:1** (punct) colon before nam → ;
    **Apply:** `2Chr.22.1` la: `minimus:` → `minimus;`

239. **22:2** (punct) 2.2 colons leading into nothing → . (as the audited 2 Kgs 8:26: Rēgnāvit … Mātrem habuit …)
    **Apply:** `2Chr.22.2` la: `20).\f*: rēgnāvit` → `20).\f*. Rēgnāvit`
    **Apply:** `2Chr.22.2` la: `annum: mātrem` → `annum. Mātrem`

240. **22:5** (punct) no comma inside the place name Rāmōtha Galaadītārum (as its 12 other occurrences in 1–2 Kgs and 2 Chr)
    **Apply:** `2Chr.22.5` la: `Rāmōtha,` → `Rāmōtha`

241. **22:6** (punct) 2.2 colon closing the cum clause → ,
    **Apply:** `2Chr.22.6` la: `accēperat:` → `accēperat,`

242. **22:7** (punct) 2.2 verse-final colon closing the cum clause (main verb conquīsīvit 22:9) → ,
    **Apply:** `2Chr.22.7` la: `Jorāmō:` → `Jorāmō,`

243. **22:8** (punct) 2.3 ; before the main verb conquīsīvit (22:9) → , (the cum clause closes)
    **Apply:** `2Chr.22.8` la: `perēmisset;` → `perēmisset,`

244. **22:12** (punct) 2.2 colon closing the postquam clause (main advocāvit 23:1) → ,
    **Apply:** `2Chr.22.12` la: `fuit:` → `fuit,`

245. **23:2** (punct) colon inside the relative clause → ,; no comma after et before the ablative absolute
    **Apply:** `2Chr.23.2` la: `obīvērunt: et,` → `obīvērunt, et`

246. **23:3** (punct) 2.2 colon closing the cum clause → ,
    **Apply:** `2Chr.23.3` la: `inīvisset:` → `inīvisset,`

247. **23:4** (punct) 2.3 list of the thirds after the colon: verse-final colon → ;
    **Apply:** `2Chr.23.4` la: `aget:` → `aget;`

248. **23:5** (punct) 2.3 list items → ;
    **Apply:** `2Chr.23.5` la: `rēgiam:` → `rēgiam;`
    **Apply:** `2Chr.23.5` la: `fundāmentī:` → `fundāmentī;`

249. **23:6** (punct) colon before relative quī → ,; colon before the contrasting clause → ;
    **Apply:** `2Chr.23.6` la: `administrōs:` → `administrōs,`
    **Apply:** `2Chr.23.6` la: `sunt:` → `sunt;`

250. **23:7** (punct) no comma after ut before the nested relative; colon → ;
    **Apply:** `2Chr.23.7` la: `ut,` → `ut`
    **Apply:** `2Chr.23.7` la: `moriātur:` → `moriātur;`

251. **23:10** (punct) 2.2 colon closing the ablative absolute (main prōdūcunt 23:11) → ,
    **Apply:** `2Chr.23.10` la: `circumstantibus:` → `circumstantibus,`

252. **23:12** (punct) verse-final colon, the narrative going on (et … discerpit 23:13) → ; (as 2 Kgs 11:13)
    **Apply:** `2Chr.23.12` la: `templum:` → `templum;`

253. **23:13** (punct) colon closing the participle phrase → ,
    **Apply:** `2Chr.23.13` la: `præfantēs:` → `præfantēs,`

254. **23:14** (punct) no comma after ac before the nested sī clause (as 2 Kgs 11:15)
    **Apply:** `2Chr.23.14` la: `ac,` → `ac`

255. **23:17** (punct) participle phrase marked off (as 2 Kgs 11:18)
    **Apply:** `2Chr.23.17` la: `ūniversī` → `ūniversī,`

256. **23:20** (punct) 2.2 colon closing the ubi clause → ,
    **Apply:** `2Chr.23.20` la: `est:` → `est,`

257. **23:21** (punct) colon between joined main clauses → ;
    **Apply:** `2Chr.23.21` la: `incolæ:` → `incolæ;`

258. **24:1** (punct) colon leading into nothing → . (as 22:2 and the audited 2 Kgs 12:1); apposition nōmine Sebiā marked off as 2 Kgs 15:2 mātre Hierosolymītānā, nōmine Jecholiā
    **Apply:** `2Chr.24.1` la: `iniit: rēgnāvit` → `iniit. Rēgnāvit`
    **Apply:** `2Chr.24.1` la: `Bersabēnsī` → `Bersabēnsī,`

259. **24:4** (punct) 2.2 colon closing the cum clause (main congregāvit 24:5) → ,
    **Apply:** `2Chr.24.4` la: `reficere:` → `reficere,`

260. **24:5** (punct) no comma after ut before the participle phrase; colon closing the cum clause (main questus est 24:6) → ,
    **Apply:** `2Chr.24.5` la: `ut,` → `ut`
    **Apply:** `2Chr.24.5` la: `Lēvītæ:` → `Lēvītæ,`

261. **24:10** (punct) 4B no comma in a tum … tum list of single words
    **Apply:** `2Chr.24.10` la: `prīncipēs,` → `prīncipēs`

262. **24:13** (punct) verse-final colon, the same subject going on with et … retulērunt (24:14) → ,
    **Apply:** `2Chr.24.13` la: `cōnfirmārunt:` → `cōnfirmārunt,`

263. **24:14** (punct) no comma after et before the ablative absolute; the colon before the list kept
    **Apply:** `2Chr.24.14` la: `et,` → `et`

264. **24:16** (punct) colon before the quoniam clause → ,
    **Apply:** `2Chr.24.16` la: `est:` → `est,`

265. **24:17** (punct) 2.3 no ; before -que inside the cum clause; colon closing it → ,
    **Apply:** `2Chr.24.17` la: `Jūdææ;` → `Jūdææ`
    **Apply:** `2Chr.24.17` la: `colerent:` → `colerent,`

266. **24:19** (punct) 2.2 colon closing the cum clause → ,
    **Apply:** `2Chr.24.19` la: `revocārent:` → `revocārent,`

267. **24:22** (punct) detached apposition illīus patre marked off
    **Apply:** `2Chr.24.22` la: `Jojādā` → `Jojādā,`
    **Apply:** `2Chr.24.22` la: `patre` → `patre,`

268. **24:23** (punct) colon between joined clauses, same subject → ,
    **Apply:** `2Chr.24.23` la: `expedītiōnem:` → `expedītiōnem,`

269. **24:24** (punct) 2.2 colon closing the quamquam clause → ,
    **Apply:** `2Chr.24.24` la: `mīlitēs:` → `mīlitēs,`

270. **24:26** (punct) 2.2 colon before a list of names
    **Apply:** `2Chr.24.26` la: `hī,` → `hī:`

271. **25:1** (punct) 2.2 colon leading into nothing → . (as 22:2, 24:1 and the audited 2 Kgs 14:2)
    **Apply:** `2Chr.25.1` la: `quīntō: rēgnāvit` → `quīntō. Rēgnāvit`

272. **25:3** (punct) 2.2 verse-final colon leading into nothing (25:4 sed …) → ; (as the audited 2 Kgs 14:5)
    **Apply:** `2Chr.25.3` la: `occīderant:` → `occīderant;`

273. **25:7** (punct) colon before enim → ;
    **Apply:** `2Chr.25.7` la: `ūtī:` → `ūtī;`

274. **25:12** (punct) colon leading into nothing (consequence) → ;
    **Apply:** `2Chr.25.12` la: `præcipitāvērunt:` → `præcipitāvērunt;`

275. **25:13** (punct) colon leading into nothing → ;
    **Apply:** `2Chr.25.13` la: `Bēthōrōnem:` → `Bēthōrōnem;`

276. **25:15** (punct) no comma between subject Jōva and verb mīsit
    **Apply:** `2Chr.25.15` la: `Jōva,` → `Jōva`

277. **25:16** (para,punct) 2.5 capital after ? (flag); 2.7 change of speaker at the verse (Amaziah answers the prophet of 25:15) and inside it (the prophet)
    **Apply:** `2Chr.25.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Chr.25.16` la: `dēsine,` → `Dēsine,`
    **Apply:** `2Chr.25.16` la: `occīdāris.”` → `occīdāris.” \p`

278. **25:17** (punct) 2.4 appositions opened after Jōam (as the audited 2 Kgs 14:8)
    **Apply:** `2Chr.25.17` la: `Jōam` → `Jōam,`

279. **25:21** (punct) no commas between subject and verb (naming title, as the audited 2 Kgs 14:11 Jōās Isrāēlītārum rēx) nor before the prepositional phrase
    **Apply:** `2Chr.25.21` la: `Jōās,` → `Jōās`
    **Apply:** `2Chr.25.21` la: `rēx,` → `rēx`
    **Apply:** `2Chr.25.21` la: `rēge,` → `rēge`

280. **25:23** (punct) appositions marked off as the audited 2 Kgs 14:13; no commas inside ā … ad … or between dīruit and its object (as 2 Kgs 14:13); colons → ; (verse-final: 25:24 ablātōque …)
    **Apply:** `2Chr.25.23` la: `Amasīam` → `Amasīam,`
    **Apply:** `2Chr.25.23` la: `rēgem` → `rēgem,`
    **Apply:** `2Chr.25.23` la: `Bēthsemem:` → `Bēthsemem;`
    **Apply:** `2Chr.25.23` la: `Hierosolymæ,` → `Hierosolymæ`
    **Apply:** `2Chr.25.23` la: `angulī,` → `angulī`
    **Apply:** `2Chr.25.23` la: `cubitōs:` → `cubitōs;`

281. **25:24** (punct) 2.4 ablative absolute closed before the main verb
    **Apply:** `2Chr.25.24` la: `obsidibus` → `obsidibus,`

282. **25:25** (punct) as the audited 2 Kgs 14:17: apposition opened after Amasīās; the genitive chain unbroken
    **Apply:** `2Chr.25.25` la: `Amasīās` → `Amasīās,`
    **Apply:** `2Chr.25.25` la: `Jōæ,` → `Jōæ`
    **Apply:** `2Chr.25.25` la: `fīliī,` → `fīliī`
    **Apply:** `2Chr.25.25` la: `rēgis,` → `rēgis`

283. **25:27** (punct) colon → ;; no comma after et before the nested cum clause; participle phrase opened after quī
    **Apply:** `2Chr.25.27` la: `conjūrātiō: et,` → `conjūrātiō; et`
    **Apply:** `2Chr.25.27` la: `quī` → `quī,`

284. **26:3** (punct) 2.2 colon leading into nothing → . (as 25:1 and the audited 2 Kgs 15:2)
    **Apply:** `2Chr.26.3` la: `sextō: rēgnāvit` → `sextō. Rēgnāvit`

285. **26:5** (punct) colon → ;; no comma after ac before the nested dōnec clause
    **Apply:** `2Chr.26.5` la: `perītī: ac,` → `perītī; ac`

286. **26:9** (punct) 4B no commas in an et … et list of short phrases; colon → ;
    **Apply:** `2Chr.26.9` la: `angulī,` → `angulī`
    **Apply:** `2Chr.26.9` la: `vallis,` → `vallis`
    **Apply:** `2Chr.26.9` la: `versūram:` → `versūram;`

287. **26:10** (punct) colon before enim → ;; 4B no comma in tum … tum; second colon (list item) → ;; cum … tum keeps its comma
    **Apply:** `2Chr.26.10` la: `cavāvit:` → `cavāvit;`
    **Apply:** `2Chr.26.10` la: `vallibus,` → `vallibus`
    **Apply:** `2Chr.26.10` la: `campestribus:` → `campestribus;`

288. **26:12** (punct) verse-final colon before the relative quibus (26:13) → ,
    **Apply:** `2Chr.26.12` la: `sescentī:` → `sescentī,`

289. **26:15** (punct) colon before the relative clause → ,; no comma before -que joining the subjects
    **Apply:** `2Chr.26.15` la: `artificiōsē:` → `artificiōsē,`
    **Apply:** `2Chr.26.15` la: `tēla,` → `tēla`

290. **26:18** (punct) nōn … sed takes a comma; colon before enim → ;
    **Apply:** `2Chr.26.18` la: `suffīre;` → `suffīre,`
    **Apply:** `2Chr.26.18` la: `sacrāriō:` → `sacrāriō;`

291. **26:19** (punct) colon → ;; no comma after ac before the nested dum clause
    **Apply:** `2Chr.26.19` la: `tenēns: ac,` → `tenēns; ac`

292. **26:20** (punct) no comma between subject and verb inside the cum clause; colon closing it → ,
    **Apply:** `2Chr.26.20` la: `sacerdōtēs,` → `sacerdōtēs`
    **Apply:** `2Chr.26.20` la: `lepram:` → `lepram,`

293. **26:21** (punct) as the audited 2 Kgs 15:5: first colon → ;, the second before the ablative absolute → ,
    **Apply:** `2Chr.26.21` la: `mortem:` → `mortem;`
    **Apply:** `2Chr.26.21` la: `habitāvit:` → `habitāvit,`

294. **27:1** (punct) 2.2 colon leading into nothing → . (as 25:1, 26:3 and the audited 2 Kgs 15:33); 25, 16 = Hebrew
    **Apply:** `2Chr.27.1` la: `quīntō: rēgnāvit` → `quīntō. Rēgnāvit`

295. **27:2** (punct) 2.3 ; before the dependent nisi quod clause → ,; colon before sed → ;; verse-final colon, 27:3 a new sentence → .
    **Apply:** `2Chr.27.2` la: `imitātus;` → `imitātus,`
    **Apply:** `2Chr.27.2` la: `intrāvit:` → `intrāvit;`
    **Apply:** `2Chr.27.2` la: `dēprāvātī:` → `dēprāvātī.`

296. **27:3** (punct) 2.5 capital after 27:2's full stop; colons between the building clauses → ; (27:4 goes on with oppida)
    **Apply:** `2Chr.27.3` la: `portam` → `Portam`
    **Apply:** `2Chr.27.3` la: `īnstaurāvit:` → `īnstaurāvit;`
    **Apply:** `2Chr.27.3` la: `ædificāvit:` → `ædificāvit;`

297. **27:5** (punct) colon between joined main clauses → ;; 100 talents, 10,000 cors = Hebrew
    **Apply:** `2Chr.27.5` la: `totidem:` → `totidem;`

298. **27:6** (punct) 2.3 colon before the dependent quoniam clause → ,
    **Apply:** `2Chr.27.6` la: `Jōthamus:` → `Jōthamus,`

299. **27:9** (punct) as 26:23 (r9) and the audited 2 Kgs 15:7: no comma before et joining the participles; colon closing the ablative absolute → ,
    **Apply:** `2Chr.27.9` la: `profectō,` → `profectō`
    **Apply:** `2Chr.27.9` la: `sepultō:` → `sepultō,`

300. **28:1** (punct) regnal formula as 27:1 and the audited 2 Kgs 16:2 (Rēgnāvit … sēdecim. Is …): comma and colon → .; verse-final colon, the sentence going on with sed (28:2) → ,
    **Apply:** `2Chr.28.1` la: `vīcēsimō, rēgnāvit` → `vīcēsimō. Rēgnāvit`
    **Apply:** `2Chr.28.1` la: `sēdecim: nec` → `sēdecim. Nec`
    **Apply:** `2Chr.28.1` la: `pāruit:` → `pāruit,`

301. **28:4** (punct) no commas round et joining phrases that share the verb (as the audited 2 Kgs 16:4)
    **Apply:** `2Chr.28.4` la: `collibus,` → `collibus`
    **Apply:** `2Chr.28.4` la: `arboribus,` → `arboribus`

302. **28:5** (punct) colon before the relative quī → ,; verse-final colon, 28:6 going on with -que → ;
    **Apply:** `2Chr.28.5` la: `dēdidit:` → `dēdidit,`
    **Apply:** `2Chr.28.5` la: `accēpit:` → `accēpit;`

303. **28:6** (punct) 2.3 colon before the dependent quoniam clause → ,; 120,000 = Hebrew
    **Apply:** `2Chr.28.6` la: `mīlitēs:` → `mīlitēs,`

304. **28:7** (punct) verse-final colon, 28:8 going on with -que → ;
    **Apply:** `2Chr.28.7` la: `rēge:` → `rēge;`

305. **28:8** (punct) no comma inside the noun phrase ducenta … mīllia (before -que joining its genitives); 200,000 = Hebrew
    **Apply:** `2Chr.28.8` la: `mulierum,` → `mulierum`

306. **28:9** (punct) participle phrase opened after quī; 2.2 colon closing the cum clause → ,
    **Apply:** `2Chr.28.9` la: `quī` → `quī,`
    **Apply:** `2Chr.28.9` la: `dēdiderit:` → `dēdiderit,`

307. **28:11** (punct) colon before the consequence aliōquī → ;
    **Apply:** `2Chr.28.11` la: `redūcite:` → `redūcite;`

308. **28:12** (para,punct) 2.7 new speakers after Oded's speech → \p; participle phrase in eōs … incitātī opened with a comma
    **Apply:** `2Chr.28.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Chr.28.12` la: `Hadalis` → `Hadalis,`

309. **28:13** (punct) colon before nam → ;; 2.3 ; before the dependent quasi clause → ,
    **Apply:** `2Chr.28.13` la: `captīvōs:` → `captīvōs;`
    **Apply:** `2Chr.28.13` la: `augentēs;` → `augentēs,`

310. **28:18** (punct) colon between joined main clauses → ;
    **Apply:** `2Chr.28.18` la: `colōniīs:` → `colōniīs;`

311. **28:19** (punct) no comma between the prepositional phrase and the ablative absolute it belongs to
    **Apply:** `2Chr.28.19` la: `Jōvā,` → `Jōvā`

312. **28:21** (punct) 2.3 ; closing the dependent quamvīs clause → ,
    **Apply:** `2Chr.28.21` la: `dedisset;` → `dedisset,`

313. **28:23** (punct) no comma before the accusative and infinitive; colon → ;; 4B no comma in the short tum … tum list
    **Apply:** `2Chr.28.23` la: `dīcēns,` → `dīcēns`
    **Apply:** `2Chr.28.23` la: `opitulārī:` → `opitulārī;`
    **Apply:** `2Chr.28.23` la: `eī,` → `eī`

314. **28:24** (punct) no comma before et joining the two ablatives absolute (as 27:9)
    **Apply:** `2Chr.28.24` la: `mutilātīs,` → `mutilātīs`

315. **28:25** (punct) no comma between the prepositional (gerund) phrase and the verb it modifies
    **Apply:** `2Chr.28.25` la: `fēcit,` → `fēcit`

316. **28:26** (punct) no comma before -que joining the phrases under one Dē (as 27:7)
    **Apply:** `2Chr.28.26` la: `rēbus,` → `rēbus`

317. **29:1** (punct) 2.2 colon leading into nothing → . (as 27:1 and the audited 2 Kgs 18:2); 25, 29 = Hebrew
    **Apply:** `2Chr.29.1` la: `quīntum: rēgnāvit` → `quīntum. Rēgnāvit`

318. **29:5** (punct) colon leading into nothing (a new command) → .
    **Apply:** `2Chr.29.5` la: `Lēvītæ: lūstrāminī` → `Lēvītæ. Lūstrāminī`

319. **29:7** (punct) ablatives absolute closed by a comma, none before -que joining them; 4B no comma in the neque … neque list
    **Apply:** `2Chr.29.7` la: `valvīs,` → `valvīs`
    **Apply:** `2Chr.29.7` la: `lucernīs` → `lucernīs,`
    **Apply:** `2Chr.29.7` la: `suffītum,` → `suffītum`

320. **29:10** (punct) no comma before the infinitive
    **Apply:** `2Chr.29.10` la: `habeō,` → `habeō`

321. **29:11** (punct) colon before enim → ;
    **Apply:** `2Chr.29.11` la: `esse:` → `esse;`

322. **29:12** (punct) 2.2 list items with commas of their own: colons → ;
    **Apply:** `2Chr.29.12` la: `Cahathīnīs:` → `Cahathīnīs;`
    **Apply:** `2Chr.29.12` la: `Jalaleēlis:` → `Jalaleēlis;`
    **Apply:** `2Chr.29.12` la: `Jōæ:` → `Jōæ;`

323. **29:13** (punct) list items → ;; no comma between ex … and its names (as ex Merārēnsibus autem Cīs, 29:12, ex Hēmānēnsibus Jahīēl, 29:14)
    **Apply:** `2Chr.29.13` la: `Elsāphānēnsibus,` → `Elsāphānēnsibus`
    **Apply:** `2Chr.29.13` la: `Jahīēl:` → `Jahīēl;`
    **Apply:** `2Chr.29.13` la: `Āsāphānīs,` → `Āsāphānīs`
    **Apply:** `2Chr.29.13` la: `Mathanīās:` → `Mathanīās;`

324. **29:14** (punct) list items → ;; no comma after ex Jedūthūnēnsibus (as 29:13); verse-final colon before the relative quī (29:15) → ,
    **Apply:** `2Chr.29.14` la: `Semeis:` → `Semeis;`
    **Apply:** `2Chr.29.14` la: `Jedūthūnēnsibus,` → `Jedūthūnēnsibus`
    **Apply:** `2Chr.29.14` la: `Ozīēl:` → `Ozīēl,`

325. **29:17** (punct) participle phrase closed by a comma (none after Ac); 1st, 8th, 8 days, 16th = Hebrew
    **Apply:** `2Chr.29.17` la: `exōrsī` → `exōrsī,`

326. **29:18** (punct) no comma before the accusative and infinitive
    **Apply:** `2Chr.29.18` la: `renūntiant,` → `renūntiant`

327. **29:22** (punct) colon between parallel clauses → ;; no comma after -que before the ablative absolute
    **Apply:** `2Chr.29.22` la: `effundunt: itemque,` → `effundunt; itemque`

328. **29:24** (punct) colon before nam → ;
    **Apply:** `2Chr.29.24` la: `propitiātōrium:` → `propitiātōrium;`

329. **29:27** (punct) colon between joined main clauses → ;
    **Apply:** `2Chr.29.27` la: `fierī:` → `fierī;`

330. **29:30** (punct) 2.2 colon closing the cum clause (main jussit 29:31) → ,
    **Apply:** `2Chr.29.30` la: `adōrāssent:` → `adōrāssent,`

331. **29:33** (punct) no comma before et joining the two subjects; 600, 3,000 = Hebrew
    **Apply:** `2Chr.29.33` la: `sescentī,` → `sescentī`

332. **29:34** (punct) 2.2 colon closing the quoniam clause → ,; colon before nam → ;; no comma before comparative quam without a verb
    **Apply:** `2Chr.29.34` la: `victimās:` → `victimās,`
    **Apply:** `2Chr.29.34` la: `sacerdōtēs:` → `sacerdōtēs;`
    **Apply:** `2Chr.29.34` la: `sē,` → `sē`

333. **29:35** (punct) no comma before et joining the two objects of præter
    **Apply:** `2Chr.29.35` la: `salūte,` → `salūte`

334. **29:36** (punct) no comma before the accusative and infinitive
    **Apply:** `2Chr.29.36` la: `reliquī,` → `reliquī`

335. **30:2** (punct) 2.4 no comma before -que/et joining the subjects, none before the infinitive
    **Apply:** `2Chr.30.2` la: `rēx,` → `rēx`
    **Apply:** `2Chr.30.2` la: `procerēs,` → `procerēs`
    **Apply:** `2Chr.30.2` la: `rēspūblica,` → `rēspūblica`

336. **30:4** (punct) 4B tum … tum short members, no commas; no comma before the infinitive statuere (30:5)
    **Apply:** `2Chr.30.4` la: `est,` → `est`
    **Apply:** `2Chr.30.4` la: `rēgī,` → `rēgī`
    **Apply:** `2Chr.30.4` la: `conventuī,` → `conventuī`

337. **30:6** (punct) 2.2 verse-final colon leading into nothing (30:7 nēve …) → ;
    **Apply:** `2Chr.30.6` la: `ēvāsērunt:` → `ēvāsērunt;`

338. **30:7** (punct) 2.3 colon before the relative quī → comma
    **Apply:** `2Chr.30.7` la: `imitāminī:` → `imitāminī,`

339. **30:8** (punct) 2.2 colon (contrast, no announcement) → ;
    **Apply:** `2Chr.30.8` la: `offirmāre:` → `offirmāre;`

340. **30:14** (punct) 4B tum … tum single words, no comma between
    **Apply:** `2Chr.30.14` la: `cēterīs,` → `cēterīs`

341. **30:15** (punct) 2.4 participle phrase marked off both sides; verse-final colon leading into nothing → ; (30:16 et …); 14th of the 2nd month = Hebrew
    **Apply:** `2Chr.30.15` la: `Lēvītæ` → `Lēvītæ,`
    **Apply:** `2Chr.30.15` la: `intrōdūxērunt:` → `intrōdūxērunt;`

342. **30:18** (punct) 2.4 no comma before et joining the two participles of one ablative absolute; colon before the reported prayer kept
    **Apply:** `2Chr.30.18` la: `precātō,` → `precātō`

343. **30:19** (punct) 2.3 ; before the dependent etiamsī clause → ,
    **Apply:** `2Chr.30.19` la: `applicuissent;` → `applicuissent,`

344. **30:21** (punct) 2.4 no comma between verb and its complements; ; before the cum clause → ,
    **Apply:** `2Chr.30.21` la: `diēs,` → `diēs`
    **Apply:** `2Chr.30.21` la: `lætitiā;` → `lætitiā,`

345. **30:22** (punct) 2.4 no comma before et joining two participle phrases that share one verb
    **Apply:** `2Chr.30.22` la: `facientēs,` → `facientēs`

346. **30:23** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Chr.30.23` la: `agere:` → `agere;`

347. **30:24** (punct) 2.4 no comma before et joining two objects of one verb (the comma before the new subject prīmāriī stays); 1,000 and 7,000 = Hebrew; prīmāriī totidem for 10,000 documented (2chr1-36-edition.md, left out)
    **Apply:** `2Chr.30.24` la: `mīlle,` → `mīlle`

348. **30:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Chr.30.27` la: `sunt:` → `sunt;`

349. **31:1** (punct) 4B et … et short phrases sharing one verb, no commas
    **Apply:** `2Chr.31.1` la: `Jūdæā,` → `Jūdæā`
    **Apply:** `2Chr.31.1` la: `Benjamītārum,` → `Benjamītārum`

350. **31:3** (punct) 4B tum … tum short phrases, no comma between
    **Apply:** `2Chr.31.3` la: `vespertīna,` → `vespertīna`

351. **31:6** (punct) 2.4 no comma before -que/et joining genitives of one noun
    **Apply:** `2Chr.31.6` la: `boum, bālantumque,` → `boum bālantumque`

352. **31:7** (punct) 2.4 participle phrase marked off both sides (no comma between subject and verb); 3rd, 7th month = Hebrew
    **Apply:** `2Chr.31.7` la: `quī` → `quī,`

353. **31:8** (punct) 2.4 colon closing the cum clause → comma
    **Apply:** `2Chr.31.8` la: `prīncipēs:` → `prīncipēs,`

354. **31:10** (punct) 2.4 no comma before et joining two datives of one verb; explanatory colon kept
    **Apply:** `2Chr.31.10` la: `suīs,` → `suīs`

355. **31:12** (punct) 4B et … et single words, and no comma between subject and verb; verse-final colon before the relative quibus (31:13) → comma
    **Apply:** `2Chr.31.12` la: `honōrārium,` → `honōrārium`
    **Apply:** `2Chr.31.12` la: `decumæ,` → `decumæ`
    **Apply:** `2Chr.31.12` la: `illum:` → `illum,`

356. **31:15** (punct) 2.4 participle phrase marked off both sides; six names = Hebrew
    **Apply:** `2Chr.31.15` la: `quī` → `quī,`

357. **31:18** (punct) 2.4 no comma before -que/et joining genitives; bare participle recēnsītæ fused with its noun
    **Apply:** `2Chr.31.18` la: `parvulōrum,` → `parvulōrum`
    **Apply:** `2Chr.31.18` la: `eōrum,` → `eōrum`
    **Apply:** `2Chr.31.18` la: `multitūdinī,` → `multitūdinī`

358. **31:21** (punct) 2.4 no comma before -que joining two phrases
    **Apply:** `2Chr.31.21` la: `opus,` → `opus`

359. **32:1** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Chr.32.1` la: `rēx` → `rēx,`

360. **32:2** (punct) 2.4 participle phrase marked off; no comma before the acc.+inf.
    **Apply:** `2Chr.32.2` la: `Ezechīās vidēns,` → `Ezechīās, vidēns`

361. **32:4** (punct) 2.4 no comma before et joining the subjects; ; before the dependent nē clause → ,; 5A none after nē before the nested sī clause
    **Apply:** `2Chr.32.4` la: `fontēs,` → `fontēs`
    **Apply:** `2Chr.32.4` la: `mānābat; nē,` → `mānābat, nē`

362. **32:5** (punct) colon closing the cum clause → ,
    **Apply:** `2Chr.32.5` la: `sē:` → `sē,`

363. **32:7** (punct) 2.4 no comma before aut joining two objects; ; before nam; none before comparative quam
    **Apply:** `2Chr.32.7` la: `rēgem,` → `rēgem`
    **Apply:** `2Chr.32.7` la: `exhorrēte:` → `exhorrēte;`
    **Apply:** `2Chr.32.7` la: `adsunt,` → `adsunt`

364. **32:8** (punct) 2.2 colon (contrast, no announcement) → ;
    **Apply:** `2Chr.32.8` la: `corporeum:` → `corporeum;`

365. **32:9** (punct) 2.4 no comma before et joining two phrases of one verb
    **Apply:** `2Chr.32.9` la: `rēgem,` → `rēgem`

366. **32:13** (punct) 2.4 no comma before -que joining the subjects, none between subject and object
    **Apply:** `2Chr.32.13` la: `ego,` → `ego`
    **Apply:** `2Chr.32.13` la: `meī,` → `meī`

367. **32:15** (punct) 2.4 no comma before aut joining two infinitives of nōlīte
    **Apply:** `2Chr.32.15` la: `dēcipī,` → `dēcipī`

368. **32:17** (punct) 2.4 participle phrase marked off, no comma before atque joining its participles; colon inside quemadmodum … sīc → ,
    **Apply:** `2Chr.32.17` la: `quibus` → `quibus,`
    **Apply:** `2Chr.32.17` la: `dētrahēns,` → `dētrahēns`
    **Apply:** `2Chr.32.17` la: `dēfendissent:` → `dēfendissent,`

369. **32:18** (punct) 2.4 ablative absolute closed by a comma (5A none after ut)
    **Apply:** `2Chr.32.18` la: `perturbātīs` → `perturbātīs,`

370. **32:19** (punct) 2.4 no comma before comparative quam
    **Apply:** `2Chr.32.19` la: `locūtī,` → `locūtī`

371. **32:20** (punct) 2.4 no comma before et joining the two subjects
    **Apply:** `2Chr.32.20` la: `rēx,` → `rēx`

372. **32:22** (punct) 2.3 ; after the cum clause, main clause in 32:23 → ,
    **Apply:** `2Chr.32.22` la: `abāctīs;` → `abāctīs,`

373. **32:23** (punct) 4B et … et short phrases, no comma
    **Apply:** `2Chr.32.23` la: `mūnera,` → `mūnera`

374. **32:26** (punct) 2.3 colon before the dependent quamquam clause → ,; note checked, kept
    **Apply:** `2Chr.32.26` la: `Hierosolymītānī:` → `Hierosolymītānī,`

375. **32:27** (punct) 2.2 verse-final colon, the list of objects going on (32:28 tum …) → ;
    **Apply:** `2Chr.32.27` la: `supellectilis:` → `supellectilis;`

376. **32:28** (punct) 2.4 no comma before -que closing the series, none before et joining objects of one verb
    **Apply:** `2Chr.32.28` la: `mustī,` → `mustī`
    **Apply:** `2Chr.32.28` la: `prōventum,` → `prōventum`

377. **32:30** (punct) 2.2 verse-final colon before the dependent nisi quod (32:31) → ,
    **Apply:** `2Chr.32.30` la: `fēlīciter:` → `fēlīciter,`

378. **32:32** (punct) 2.4 no comma before et joining two phrases of one verb
    **Apply:** `2Chr.32.32` la: `fīliī,` → `fīliī`

379. **32:33** (punct) 2.4 no comma before et inside the ablative absolute (as the audited 2 Kgs 10:35, 2Chr 28:27)
    **Apply:** `2Chr.32.33` la: `sepultō,` → `sepultō`

380. **33:1** (punct) 2.4 participle phrase opened by a comma (as r8 22:9); 12, 55 = Hebrew
    **Apply:** `2Chr.33.1` la: `Quī` → `Quī,`

381. **33:2** (punct) 2.4 participle phrase marked off both sides; final colon before the list of his deeds kept
    **Apply:** `2Chr.33.2` la: `Is gentium` → `Is, gentium`

382. **33:3** (punct) 2.2 colons within a list of clauses → ;
    **Apply:** `2Chr.33.3` la: `īnstaurāvit:` → `īnstaurāvit;`
    **Apply:** `2Chr.33.3` la: `ērēxit:` → `ērēxit;`
    **Apply:** `2Chr.33.3` la: `fēcit:` → `fēcit;`
    **Apply:** `2Chr.33.3` la: `coluitque:` → `coluitque;`

383. **33:4** (punct) 2.3 colon before the cum clause → ,; no comma before the acc.+inf.; list colon → ;
    **Apply:** `2Chr.33.4` la: `cōnstrūxit:` → `cōnstrūxit,`
    **Apply:** `2Chr.33.4` la: `dīxisset,` → `dīxisset`
    **Apply:** `2Chr.33.4` la: `sempiternum:` → `sempiternum;`

384. **33:5** (punct) 2.2 list colon → ;
    **Apply:** `2Chr.33.5` la: `cōnstrūxit:` → `cōnstrūxit;`

385. **33:7** (punct) 2.3 colon before the cum clause → ,; no comma before the acc.+inf.
    **Apply:** `2Chr.33.7` la: `fānō:` → `fānō,`
    **Apply:** `2Chr.33.7` la: `prōmīsisset,` → `prōmīsisset`

386. **33:9** (punct) 5A no comma after Igitur before the cum clause; ; between two cum clauses (main clause 33:11) → ,
    **Apply:** `2Chr.33.9` la: `Igitur,` → `Igitur`
    **Apply:** `2Chr.33.9` la: `facerent;` → `facerent,`

387. **33:10** (punct) colon closing the cum clause → ,
    **Apply:** `2Chr.33.10` la: `neglegerent:` → `neglegerent,`

388. **33:15** (punct) capital after 33:14's full stop; no comma before -que joining objects; 4B vel … vel short; final colon → ; (33:16 -que)
    **Apply:** `2Chr.33.15` la: `deōs` → `Deōs`
    **Apply:** `2Chr.33.15` la: `templō,` → `templō`
    **Apply:** `2Chr.33.15` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `2Chr.33.15` la: `prōjēcit:` → `prōjēcit;`

389. **33:18** (punct) 2.4 no comma before et/-que joining phrases of one dē
    **Apply:** `2Chr.33.18` la: `rēbus,` → `rēbus`
    **Apply:** `2Chr.33.18` la: `Deum,` → `Deum`

390. **33:20** (punct) 2.4 no comma before et inside the ablative absolute (as 32:33, 2 Kgs 10:35)
    **Apply:** `2Chr.33.20` la: `dēfūnctō,` → `dēfūnctō`

391. **33:21** (punct) regnal formula as 27:1, 28:1 and the audited 2 Kgs: colon → .; 22, 2 = Hebrew
    **Apply:** `2Chr.33.21` la: `secundō: rēgnāvit` → `secundō. Rēgnāvit`

392. **33:22** (punct) 2.2 verse-final colon, the sentence going on with neque (33:23) → ;
    **Apply:** `2Chr.33.22` la: `servīvit:` → `servīvit;`

393. **34:1** (punct) 2.4 participle phrase marked off (as 2Chr 33:1, 2 Kgs 24:18)
    **Apply:** `2Chr.34.1` la: `Jōsīās` → `Jōsīās,`

394. **34:2** (punct) 2.2 colon joining clauses → ;
    **Apply:** `2Chr.34.2` la: `pāruit:` → `pāruit;`

395. **34:3** (punct) 2.2 verse-final colon, narrative runs on with -que → ;
    **Apply:** `2Chr.34.3` la: `pūrgāre:` → `pūrgāre;`

396. **34:4** (punct) 2.2 two colons joining clauses → ;
    **Apply:** `2Chr.34.4` la: `discerpsit:` → `discerpsit;`
    **Apply:** `2Chr.34.4` la: `sparsit:` → `sparsit;`

397. **34:7** (punct) 2.2 colon → ;; 5A no comma after et before the ablative absolute
    **Apply:** `2Chr.34.7` la: `ēvertit:` → `ēvertit;`
    **Apply:** `2Chr.34.7` la: `et,` → `et`

398. **34:9** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Chr.34.9` la: `hī` → `hī,`

399. **34:10** (punct) 2.2/2.3 colon before the relative (purpose subjunctive) → ,; participle phrase marked off; verse-final colon → , (purpose phrase runs into 11)
    **Apply:** `2Chr.34.10` la: `præpositīs:` → `præpositīs,`
    **Apply:** `2Chr.34.10` la: `cūrātōrēs` → `cūrātōrēs,`
    **Apply:** `2Chr.34.10` la: `occupātī` → `occupātī,`
    **Apply:** `2Chr.34.10` la: `strūctōrēs:` → `strūctōrēs,`

400. **34:11** (punct) 2.4 no comma before -que or before et joining phrases that share the verb
    **Apply:** `2Chr.34.11` la: `quadrāta,` → `quadrāta`
    **Apply:** `2Chr.34.11` la: `commissūrās,` → `commissūrās`

401. **34:13** (punct) 2.2 colon joining clauses → ;
    **Apply:** `2Chr.34.13` la: `urgēbant:` → `urgēbant;`

402. **34:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Chr.34.15` la: `scrībæ,` → `scrībæ`

403. **34:16** (punct) 2.2 verse-final colon, the reported list runs on into 17 → ,
    **Apply:** `2Chr.34.16` la: `fēcisse:` → `fēcisse,`

404. **34:18** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Chr.34.18` la: `scrība,` → `scrība`

405. **34:19** (para,punct) 2.7 \p: NRSVue breaks here, as the audited 2 Kgs 22:11 (Rēx, audītīs …); 2.4 ablative absolutes marked off
    **Apply:** `2Chr.34.19` la: `\v 19 Rēx` → `\p \v 19 Rēx,`
    **Apply:** `2Chr.34.19` la: `veste` → `veste,`

406. **34:21** (punct) 2.4 no comma before the prepositional phrase; 2.2 colon before enim → . (as 2 Kgs 22:13 Jōvam enim)
    **Apply:** `2Chr.34.21` la: `reliquīs,` → `reliquīs`
    **Apply:** `2Chr.34.21` la: `repertī: magnam` → `repertī. Magnam`

407. **34:22** (punct) 2.4 detached apposition marked off, as the audited 2 Kgs 22:14
    **Apply:** `2Chr.34.22` la: `vātem Sellumī` → `vātem, Sellumī,`

408. **34:24** (punct) 2.4 no comma before et joining the objects; 2.2 verse-final colon before the quoniam clause → ,
    **Apply:** `2Chr.34.24` la: `istum,` → `istum`
    **Apply:** `2Chr.34.24` la: `dēscrīptīs:` → `dēscrīptīs,`

409. **34:25** (punct) 5A no comma after quoniam before the ablative absolute; ; before the dependent quō clause → , (as 2 Kgs 22:17)
    **Apply:** `2Chr.34.25` la: `quoniam,` → `quoniam`
    **Apply:** `2Chr.34.25` la: `aliēnīs;` → `aliēnīs,`

410. **34:26** (punct) 2.4 Jōva Deus Isrāēlītārum without comma, as 34:23 and 2 Kgs 22:18
    **Apply:** `2Chr.34.26` la: `Jōva,` → `Jōva`

411. **34:27** (punct) 2.2 colon between the quoniam clause and the main clause → , (as 2 Kgs 22:19)
    **Apply:** `2Chr.34.27` la: `flēvistī:` → `flēvistī,`

412. **34:28** (punct) 2.2 verse-final colon closing the postquam clause → , (as 2 Kgs 22:20)
    **Apply:** `2Chr.34.28` la: `est:` → `est,`

413. **34:31** (punct) 2.4 no comma before the accusative and infinitive, nor between the objects and their verb
    **Apply:** `2Chr.34.31` la: `Jōvam,` → `Jōvam`
    **Apply:** `2Chr.34.31` la: `dēcrēta,` → `dēcrēta`

414. **34:33** (punct) 2.2 colon → ;; 2.4 relative marked off, no comma between object and verb
    **Apply:** `2Chr.34.33` la: `nefās:` → `nefās;`
    **Apply:** `2Chr.34.33` la: `omnēs` → `omnēs,`
    **Apply:** `2Chr.34.33` la: `sunt Isrāēlītās,` → `sunt, Isrāēlītās`

415. **35:6** (punct) 2.4 bare participle needs no comma before its clause's object
    **Apply:** `2Chr.35.6` la: `lūstrātīque,` → `lūstrātīque`

416. **35:8** (punct) 2.4 detached apposition æditimī marked off
    **Apply:** `2Chr.35.8` la: `Jehīēl æditimī` → `Jehīēl, æditimī,`

417. **35:9** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Chr.35.9` la: `mīllia,` → `mīllia`

418. **35:12** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Chr.35.12` la: `quæ` → `quæ,`

419. **35:13** (punct) 2.2 colon joining contrasted clauses (quidem … autem) → ;
    **Apply:** `2Chr.35.13` la: `Lēvītæ:` → `Lēvītæ;`

420. **35:14** (punct) 2.2 colon before quippe (reason) → ;; colon before the new main clause → ;
    **Apply:** `2Chr.35.14` la: `parārunt:` → `parārunt;`
    **Apply:** `2Chr.35.14` la: `occupātīs:` → `occupātīs;`

421. **35:15** (punct) 4B no commas in the et … et list of names; 2.2 colon → ;
    **Apply:** `2Chr.35.15` la: `Dāvīdis,` → `Dāvīdis`
    **Apply:** `2Chr.35.15` la: `Āsāphī,` → `Āsāphī`
    **Apply:** `2Chr.35.15` la: `Hēmānis,` → `Hēmānis`
    **Apply:** `2Chr.35.15` la: `fātidicī:` → `fātidicī;`

422. **35:18** (punct) 2.2 colon joining clauses → ;
    **Apply:** `2Chr.35.18` la: `vātis:` → `vātis;`

423. **35:20** (punct) 2.2 colons closing the posteāquam and cum clauses → ,
    **Apply:** `2Chr.35.20` la: `Jōsīās: Nechō` → `Jōsīās, Nechō`
    **Apply:** `2Chr.35.20` la: `proficīscerētur Jōsīās:` → `proficīscerētur Jōsīās,`

424. **35:21** (punct) 2.5 capital after ? (new sentence)
    **Apply:** `2Chr.35.21` la: `jam` → `Jam`

425. **35:22** (punct) 2.2 colon → ;
    **Apply:** `2Chr.35.22` la: `dēstitit:` → `dēstitit;`

426. **35:23** (punct) 2.2 colon before enim → ;
    **Apply:** `2Chr.35.23` la: `trānsferrent:` → `trānsferrent;`

427. **35:24** (punct) 2.4 no comma before et joining the two participle phrases, none after the bare participle mortuus; 2.2 colon → ;
    **Apply:** `2Chr.35.24` la: `quadrīgā,` → `quadrīgā`
    **Apply:** `2Chr.35.24` la: `invehitur:` → `invehitur;`
    **Apply:** `2Chr.35.24` la: `mortuus,` → `mortuus`

428. **36:1** (punct) 2.4 comma before the participle phrase of 36:2
    **Apply:** `2Chr.36.1` la: `fīlius` → `fīlius,`

429. **36:3** (punct) 5A no comma after et before the ablative absolute (none was there); 2.4 no comma before et joining the two sums
    **Apply:** `2Chr.36.3` la: `talentīs,` → `talentīs`

430. **36:5** (punct) 2.4 participle phrase marked off (as 2 Kgs 24:18)
    **Apply:** `2Chr.36.5` la: `Jōācimus` → `Jōācimus,`

431. **36:8** (punct) 2.4 no comma before -que
    **Apply:** `2Chr.36.8` la: `rēbus,` → `rēbus`

432. **36:9** (punct) 2.2 verse-final colon closing the cum clause → ,
    **Apply:** `2Chr.36.9` la: `decem:` → `decem,`

433. **36:11** (punct) 2.4 participle phrase marked off (as 2 Kgs 24:18)
    **Apply:** `2Chr.36.11` la: `Sedecīās` → `Sedecīās,`

434. **36:14** (punct) 4B no commas in the short tum … tum pair (and none between it and its noun)
    **Apply:** `2Chr.36.14` la: `quoque,` → `quoque`
    **Apply:** `2Chr.36.14` la: `sacerdōtum,` → `sacerdōtum`

435. **36:15** (punct) 2.3 ; before the dependent quod clause → ,; 2.2 verse-final colon closing the cum clause → ,
    **Apply:** `2Chr.36.15` la: `missitāret;` → `missitāret,`
    **Apply:** `2Chr.36.15` la: `parcēbat:` → `parcēbat,`

436. **36:16** (punct) 2.3 ; before the dependent dōnec clause → ,
    **Apply:** `2Chr.36.16` la: `illūdēbant;` → `illūdēbant,`

437. **36:19** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `2Chr.36.19` la: `est:` → `est;`
    **Apply:** `2Chr.36.19` la: `dīrutī:` → `dīrutī;`

438. **36:20** (punct) 2.2 verse-final colon before the ut clause of 21 → ,
    **Apply:** `2Chr.36.20` la: `Persicum:` → `Persicum,`

439. **36:23** (punct) 2.2 colon closing the sī clause → ,
    **Apply:** `2Chr.36.23` la: `populō:` → `populō,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

440. **9:22** (para) \p at the summary of Solomon's greatness (Latin turns; NRSVue; the audited 1 Kgs 10:23)
    **Apply:** `2Chr.9.22` la: `\v 22` → `\p \v 22`

441. **18:6** (para) 2.7 change of speaker (as 1 Kgs 22:7)
    **Apply:** `2Chr.18.6` la: `\v 6` → `\p \v 6`

442. **18:23** (para) 2.7 change of speaker; NRSVue breaks (as 1 Kgs 22:24)
    **Apply:** `2Chr.18.23` la: `\v 23` → `\p \v 23`

443. **18:24** (para) 2.7 change of speaker (as 1 Kgs 22:25)
    **Apply:** `2Chr.18.24` la: `\v 24` → `\p \v 24`

444. **18:25** (para) 2.7 change of speaker (as 1 Kgs 22:26)
    **Apply:** `2Chr.18.25` la: `\v 25` → `\p \v 25`

445. **18:27** (para) 2.7 change of speaker (as 1 Kgs 22:28)
    **Apply:** `2Chr.18.27` la: `\v 27` → `\p \v 27`

446. **25:9** (para) 2.7 change of speaker inside the verse
    **Apply:** `2Chr.25.9` la: `dedī?”` → `dedī?” \p`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

Claude's recommendation (2026-12-15): accept all 84. They follow the rulings of the audited books: paragraphs where the NRSVue breaks or a direct reply answers reported speech (moved to the sentence's start where the break falls inside Castellio's sentence), brackets round a relative clause or aside turned into commas and kept where commas would pile up (5:11, 6:21, 20:10, 28:27), ruling 4B in short lists, connecting relatives after a colon made new sentences with a capital (22:9, 24:11, 24:18, 29:28–32, 32:21, 32:25, 33:24–25, 36:2; 33:6 and 34:12 keep `;` where the list or sentence runs on), and Chronicles punctuated as the audited 1 Kgs 8, 10, 22 and 2 Kgs 14, 22 where it repeats them.

Checked and left (no item): 34:5 *ossa sacrificiōrum* (printed *sacrificiorum*, leaf 524 col 1 line 101), where the Hebrew has the priests' bones and *sacrificōrum* (of the sacrificers) may have been meant; 1573's search found neither form beside *ossa*, so it stays unless Nathan rules it a slip. 6:37 *ad tē supplicandum*, 13:9 *sacerdōs fit*, 13:11 *mātūtīnīs* (Hebrew evening), 24:5 *sacerdōtēs Lēvītās*, 27:5 *penderunt*, as printed. 29:22's missing lambs clause (1738 lacks it too): no note added. Names left as decided: 4:17 *Sochōtha*, 16:6 *Gabam*, 17:8 *Tōbadōniam*, 25:1 *Jōadanā*, 34:22 *Thocoathi*.

447. **1:15** (punct) EDGE: et argentum … et cedrōs: the Hebrew has silver/gold like stones, cedars like sycamores; the comma as it stands makes cedars a standard of comparison
    **Apply:** `2Chr.1.15` la: `lapidēs` → `lapidēs,`
    **Apply:** `2Chr.1.15` la: `cedrōs,` → `cedrōs`

448. **2:13** (para,quote) EDGE: NRSVue breaks inside Hiram's speech here (blessing → business); speech reopens with “ (2:12 already left open)
    **Apply:** `2Chr.2.13` la: `\v 13 Itaque` → `\p \v 13 “Itaque`

449. **3:8** (para,punct) EDGE para: the most holy place begins (NRSVue breaks); 2.4 participle phrase marked off (high)
    **Apply:** `2Chr.3.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Chr.3.8` la: `longitūdō` → `longitūdō,`

450. **4:7** (para) EDGE: 1738 ¶ and NRSVue break here (lampstands)
    **Apply:** `2Chr.4.7` la: `\v 7` → `\p \v 7`

451. **4:19** (punct) EDGE: the list of the furnishings (4:19–22) introduced by colon; final colon inside the list → ,
    **Apply:** `2Chr.4.19` la: `īnstrūmentum,` → `īnstrūmentum:`
    **Apply:** `2Chr.4.19` la: `impōnerentur:` → `impōnerentur,`

452. **5:11** (punct) brackets kept (commas would pile up), comma moved outside; quotquot clause marked off; colon inside → none; the ablative absolute leads to 5:12's adstābant
    **Apply:** `2Chr.5.11` la: `sacerdōtibus,` → `sacerdōtibus`
    **Apply:** `2Chr.5.11` la: `sacerdōtēs` → `sacerdōtēs,`
    **Apply:** `2Chr.5.11` la: `observābant:)` → `observābant),`

453. **5:14** (punct) 2.2 asyndetic explanation: comma splice → colon (or ;)
    **Apply:** `2Chr.5.14` la: `sacerdōtēs,` → `sacerdōtēs:`

454. **6:18** (para,punct) after-? flag: the cum clause belongs to the one question, ? → comma; 2.7 NRSVue and 1 Kgs 8:27 break here, speech reopens with “ (6:17 left open)
    **Apply:** `2Chr.6.18` la: `\v 18 At` → `\p \v 18 “At`
    **Apply:** `2Chr.6.18` la: `terrīs?` → `terrīs,`

455. **6:20** (punct) paren flag: brackets round the relative clause → commas (as 1 Kgs 8:29)
    **Apply:** `2Chr.6.20` la: `(quem` → `quem`
    **Apply:** `2Chr.6.20` la: `dēstināstī,)` → `dēstināstī,`

456. **6:21** (punct) paren flags: the two asides keep their brackets, commas outside them dropped; the needed relative quibus … ōrābunt takes commas instead of brackets
    **Apply:** `2Chr.6.21` la: `Isrāēlītārum,` → `Isrāēlītārum`
    **Apply:** `2Chr.6.21` la: `populus,)` → `populus)`
    **Apply:** `2Chr.6.21` la: `(quibus` → `quibus`
    **Apply:** `2Chr.6.21` la: `ōrābunt)` → `ōrābunt,`
    **Apply:** `2Chr.6.21` la: `cælīs,` → `cælīs`
    **Apply:** `2Chr.6.21` la: `est,)` → `est)`

457. **7:15** (punct) 4B short et … et pair without inner comma; verse-final colon → ; (7:16 jamque joins closely). Edge: comma after precēs kept so ad … precēs is not read with oculōs (strictly a prepositional phrase takes none)
    **Apply:** `2Chr.7.15` la: `apertōs,` → `apertōs`
    **Apply:** `2Chr.7.15` la: `habēbō:` → `habēbō;`

458. **7:19** (para,punct) colon between protasis and apodosis (7:20 ego …) → comma (high); edge: \p with “ reopened where the speech turns from Solomon to the people (Sīn autem vōs; NRSVue breaks here)
    **Apply:** `2Chr.7.19` la: `\v 19 Sīn` → `\p \v 19 “Sīn`
    **Apply:** `2Chr.7.19` la: `contuleritis:` → `contuleritis,`

459. **8:3** (para) edge: \p at the campaign to Hamath-zobah (new action; NRSVue breaks here; 8:2 ends a sentence)
    **Apply:** `2Chr.8.3` la: `\v 3` → `\p \v 3`

460. **8:16** (para) edge: \p inside the verse at the sentence that opens the Ophir voyage (NRSVue breaks at 8:17, inside Castellio's sentence; moved to its start)
    **Apply:** `2Chr.8.16` la: `est.` → `est. \p`

461. **9:10** (para,punct) verse-final colon → comma before the relative quibus (high); edge: \p at the aside on Hiram's fleet (NRSVue; the audited 1 Kgs 10:11 has it)
    **Apply:** `2Chr.9.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Chr.9.10` la: `piceās:` → `piceās,`

462. **9:12** (para,punct) colon → . before Atque ita (high; as 1 Kgs 10:13); edge: \p back to the queen after the aside (NRSVue)
    **Apply:** `2Chr.9.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Chr.9.12` la: `rēx: atque` → `rēx. Atque`

463. **10:5** (para) 2.7 \p before the new scene (NRSVue 10:6), placed at the sentence start as in the audited 1 Kgs 12:5
    **Apply:** `2Chr.10.5` la: `reverterentur.` → `reverterentur. \p`

464. **10:16** (punct) no comma before acc. + inf. (twice, high); edge: colon → ; inside the cry, and the vocative Dāvīd marked off
    **Apply:** `2Chr.10.16` la: `videntēs,` → `videntēs`
    **Apply:** `2Chr.10.16` la: `rēgī,` → `rēgī`
    **Apply:** `2Chr.10.16` la: `Isrāēlītæ: tū Dāvīd` → `Isrāēlītæ; tū, Dāvīd,`

465. **11:15** (punct) edge: 4B, short et … et list without commas; verse-final colon → ; (11:16 relative connective)
    **Apply:** `2Chr.11.15` la: `sacellānōs,` → `sacellānōs`
    **Apply:** `2Chr.11.15` la: `satyrōrum,` → `satyrōrum`
    **Apply:** `2Chr.11.15` la: `cōnstituerat:` → `cōnstituerat;`

466. **12:9** (para,punct) edge: \p at the plunder (NRSVue); high: apposition marked off, no commas in et … et or before -que joining objects
    **Apply:** `2Chr.12.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Chr.12.9` la: `Sesacus` → `Sesacus,`
    **Apply:** `2Chr.12.9` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `2Chr.12.9` la: `thēsaurōs,` → `thēsaurōs`

467. **13:3** (punct) edge: brackets round the cum clause → commas (the sentence needs no aside marks here)
    **Apply:** `2Chr.13.3` la: `(cum` → `cum`
    **Apply:** `2Chr.13.3` la: `mīllia,)` → `mīllia,`

468. **13:12** (punct) high: capital after 13:11's full stop; ; before neque enim. Edge: the vocative taken with the command (Hebrew), colon → . before it
    **Apply:** `2Chr.13.12` la: `nōs` → `Nōs`
    **Apply:** `2Chr.13.12` la: `vōs, ō Isrāēlītæ:` → `vōs. Ō Isrāēlītæ,`
    **Apply:** `2Chr.13.12` la: `Deō:` → `Deō;`

469. **15:16** (para,punct) 2.7 \p at the new episode (NRSVue 15:16; Quīn etiam); colon → . before the relative connective (1 Kgs 15:13 has ; eumque); no comma between subject rēx and verb
    **Apply:** `2Chr.15.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Chr.15.16` la: `fēcerat: quem` → `fēcerat. Quem`
    **Apply:** `2Chr.15.16` la: `rēx,` → `rēx`

470. **16:10** (punct) comma between the subject Asa and the object dropped (the participle phrase is wrapped round the subject); colon → ;
    **Apply:** `2Chr.16.10` la: `Asa,` → `Asa`
    **Apply:** `2Chr.16.10` la: `carcerem:` → `carcerem;`

471. **17:13** (punct) no comma before et joining two objects of habuit (each with a place phrase)
    **Apply:** `2Chr.17.13` la: `Jūdææ,` → `Jūdææ`

472. **17:14** (punct) comma between verb and its complement → colon before the list (17:14–18)
    **Apply:** `2Chr.17.14` la: `erant,` → `erant:`

473. **19:7** (punct) ; before enim (high); edge: commas off the three phrases sharing aliēnus (2.4 no comma before et/-que joining phrases of one adjective)
    **Apply:** `2Chr.19.7` la: `gerātis:` → `gerātis;`
    **Apply:** `2Chr.19.7` la: `inīquitāte,` → `inīquitāte`
    **Apply:** `2Chr.19.7` la: `ratiōne,` → `ratiōne`

474. **20:2** (punct) 2.4 no comma before the acc.+inf. subject of nūntiātum est (edge: Quod resumed by it); final colon closing the ubi clause before main indīxit (20:3) → ,
    **Apply:** `2Chr.20.2` la: `est,` → `est`
    **Apply:** `2Chr.20.2` la: `esse:` → `esse,`

475. **20:6** (punct) 2.5 capital after ? (flag): Cujus as connecting relative, a new question (Hebrew a new clause)
    **Apply:** `2Chr.20.6` la: `cujus` → `Cujus`

476. **20:7** (punct) 2.1 the question runs on through the relatives quī (20:8) … eō cōnsiliō, ut … (20:9) to its ? at 20:9: ? → ,
    **Apply:** `2Chr.20.7` la: `dedistī?` → `dedistī,`

477. **20:9** (punct) paren flag: brackets round the relative clause → commas (decision 101)
    **Apply:** `2Chr.20.9` la: `(cujus` → `cujus`
    **Apply:** `2Chr.20.9` la: `est,)` → `est,`

478. **20:10** (punct) 4B no commas in the short et … et list; paren flag: bracket kept round the nam aside (as 6:30, 6:36), the comma moved after it before the resumptive hī, inquam (20:11)
    **Apply:** `2Chr.20.10` la: `Ammonītās,` → `Ammonītās`
    **Apply:** `2Chr.20.10` la: `Mōabītās,` → `Mōabītās`
    **Apply:** `2Chr.20.10` la: `sīvistī,` → `sīvistī`
    **Apply:** `2Chr.20.10` la: `vāstārunt)` → `vāstārunt),`

479. **20:22** (para,punct) colon closing the ablative absolute → , (high); EDGE para: \m → \p, the rout begins (NRSVue breaks)
    **Apply:** `2Chr.20.22` la: `\m \v 22` → `\p \v 22`
    **Apply:** `2Chr.20.22` la: `dīcentibus:` → `dīcentibus,`

480. **20:23** (punct) no comma between subject and verb: comma moved to close the participle phrase (edge, subject inside it); colon before deinde → ; (high)
    **Apply:** `2Chr.20.23` la: `incolās` → `incolās,`
    **Apply:** `2Chr.20.23` la: `Mōabītæ,` → `Mōabītæ`
    **Apply:** `2Chr.20.23` la: `excīdērunt:` → `excīdērunt;`

481. **21:18** (para) EDGE para: Jehoram's disease and death, a new section (Post hæc omnia; NRSVue breaks)
    **Apply:** `2Chr.21.18` la: `\v 18` → `\p \v 18`

482. **22:3** (punct) paren flag: brackets round the ablative absolute → commas; participle phrase marked off (main verb offendit 22:4)
    **Apply:** `2Chr.22.3` la: `quoque` → `quoque,`
    **Apply:** `2Chr.22.3` la: `(quippe` → `quippe`
    **Apply:** `2Chr.22.3` la: `cōnsultrīce,)` → `cōnsultrīce,`

483. **22:9** (punct) EDGE: colon before the connecting relative Quī → . with capital; participle phrase opened by a comma; colon before relative quī Jōsāphātus → , (high); final colon closing the cum clause (main cōnāta est 22:10) → , (high)
    **Apply:** `2Chr.22.9` la: `Ochozīam: quī` → `Ochozīam. Quī,`
    **Apply:** `2Chr.22.9` la: `nātus:` → `nātus,`
    **Apply:** `2Chr.22.9` la: `vindicāret:` → `vindicāret,`

484. **22:11** (punct) paren flag: brackets round the relative clause → commas (decision 101); appositions marked off as 2 Kgs 11:2; colon → ;
    **Apply:** `2Chr.22.11` la: `Jōsaba` → `Jōsaba,`
    **Apply:** `2Chr.22.11` la: `Jōam` → `Jōam,`
    **Apply:** `2Chr.22.11` la: `(cujus` → `cujus`
    **Apply:** `2Chr.22.11` la: `erat,)` → `erat,`
    **Apply:** `2Chr.22.11` la: `subripuit:` → `subripuit;`

485. **23:8** (para,punct) no comma before -que joining the subjects; colon before enim → ; (high); EDGE para: NRSVue breaks here, the speech done, as the audited 2 Kgs 11:9
    **Apply:** `2Chr.23.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Chr.23.8` la: `Lēvītæ,` → `Lēvītæ`
    **Apply:** `2Chr.23.8` la: `erat:` → `erat;`

486. **24:11** (punct) EDGE: colons before the connecting relatives Quī → . with capitals; colon closing the cum clause → ,; no comma before the acc.+inf. satis esse; none before et joining the two subjects; no comma after atque before the participle phrase; last colon → ;
    **Apply:** `2Chr.24.11` la: `mandāta: quī` → `mandāta. Quī`
    **Apply:** `2Chr.24.11` la: `vidēbant,` → `vidēbant`
    **Apply:** `2Chr.24.11` la: `pecūniæ:` → `pecūniæ,`
    **Apply:** `2Chr.24.11` la: `rēgis,` → `rēgis`
    **Apply:** `2Chr.24.11` la: `præsule: quī,` → `præsule. Quī,`
    **Apply:** `2Chr.24.11` la: `referēbant: atque,` → `referēbant; atque`

487. **24:18** (punct) EDGE: colon before the connecting relative Cujus → . with capital
    **Apply:** `2Chr.24.18` la: `est: cujus` → `est. Cujus`

488. **24:20** (para,punct) colon between the two parallel reported clauses → ; final colon closing the cum clause (main obruērunt 24:21) → , (high); EDGE para: NRSVue breaks at the Zechariah episode, 24:19 ends a sentence
    **Apply:** `2Chr.24.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Chr.24.20` la: `īnfortūnātōs:` → `īnfortūnātōs;`
    **Apply:** `2Chr.24.20` la: `esse:` → `esse,`

489. **24:25** (para,punct) no comma after Atque before the ablative absolute; colon closing the cum clause → ,; no comma before the prepositional phrase; colon before -que clause → , (high); EDGE para: NRSVue breaks at the conspiracy
    **Apply:** `2Chr.24.25` la: `\v 25 Atque,` → `\p \v 25 Atque`
    **Apply:** `2Chr.24.25` la: `relīquissent:` → `relīquissent,`
    **Apply:** `2Chr.24.25` la: `suī,` → `suī`
    **Apply:** `2Chr.24.25` la: `pontificis:` → `pontificis,`

490. **25:5** (punct) EDGE: the participles are the object's (convocātōs … distribūtōs … recēnsuit), so no comma between subject and object nor before et joining them; 4B no comma in vel … vel (high); colon → ; (high)
    **Apply:** `2Chr.25.5` la: `Amasīās,` → `Amasīās`
    **Apply:** `2Chr.25.5` la: `Jūdæōs,` → `Jūdæōs`
    **Apply:** `2Chr.25.5` la: `erant,` → `erant`
    **Apply:** `2Chr.25.5` la: `excesserant:` → `excesserant;`

491. **25:8** (punct) colon leading into nothing → ; (high); EDGE paren flag: brackets round the relative clause → commas
    **Apply:** `2Chr.25.8` la: `gere:` → `gere;`
    **Apply:** `2Chr.25.8` la: `(cujus` → `cujus`
    **Apply:** `2Chr.25.8` la: `potestās,)` → `potestās,`

492. **25:11** (para) EDGE para: the NRSVue breaks at the battle; 25:10 ends a sentence
    **Apply:** `2Chr.25.11` la: `\v 11` → `\p \v 11`

493. **25:18** (para,punct) colon leading into nothing → ; (high); EDGE para: Joash's direct reply to Amaziah's reported challenge, as the audited 2 Kgs 14:9 (NRSVue does not break)
    **Apply:** `2Chr.25.18` la: `\v 18` → `\p \v 18`
    **Apply:** `2Chr.25.18` la: `poscerent:` → `poscerent;`

494. **26:22** (para) EDGE para: the NRSVue breaks at the closing formula (as 25:25 here)
    **Apply:** `2Chr.26.22` la: `\v 22` → `\p \v 22`

495. **26:23** (punct) EDGE paren flag: brackets round the quod clause → commas; no comma before et joining the two participles (as the audited 2 Kgs 15:7); colon closing the ablative absolute → , (high)
    **Apply:** `2Chr.26.23` la: `dēfūnctō,` → `dēfūnctō`
    **Apply:** `2Chr.26.23` la: `(quod` → `quod`
    **Apply:** `2Chr.26.23` la: `esset,) sepultō:` → `esset, sepultō,`

496. **28:3** (punct) EDGE paren flag: brackets round the participle phrase and its relative → commas (decision 101)
    **Apply:** `2Chr.28.3` la: `(gentium` → `gentium`
    **Apply:** `2Chr.28.3` la: `erat,)` → `erat,`

497. **28:20** (punct) EDGE: no comma between subject and verb; the participle phrase before the subject closed by a comma instead (none after Itaque)
    **Apply:** `2Chr.28.20` la: `profectus` → `profectus,`
    **Apply:** `2Chr.28.20` la: `rēx,` → `rēx`

498. **28:22** (para,punct) EDGE paren flag: brackets round the parenthetical dīcō → commas, as round inquam; EDGE para: the NRSVue breaks here, the Latin turning from Assyria to Ahaz's apostasy
    **Apply:** `2Chr.28.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Chr.28.22` la: `(dē` → `dē`
    **Apply:** `2Chr.28.22` la: `dīcō,)` → `dīcō,`

499. **28:27** (punct) EDGE paren flag: brackets kept round the enim aside (a main clause, commas would pile up), its inner comma moved after the bracket (as the settled 2 Kgs 9:34); no comma before et joining the participles (as 27:9)
    **Apply:** `2Chr.28.27` la: `dēfūnctō,` → `dēfūnctō`
    **Apply:** `2Chr.28.27` la: `sepultō,` → `sepultō`
    **Apply:** `2Chr.28.27` la: `est,)` → `est),`

500. **29:2** (punct) EDGE with 29:3: the sentence ended here so the NRSVue's break at 29:3 (the temple cleansed) can stand
    **Apply:** `2Chr.29.2` la: `imitātus,` → `imitātus.`

501. **29:3** (para,punct) EDGE para: NRSVue breaks here, the Latin turning to the temple's reopening (needs 29:2's full stop); verse-final colon → ; (29:4 goes on with -que)
    **Apply:** `2Chr.29.3` la: `\v 3 atque` → `\p \v 3 Atque`
    **Apply:** `2Chr.29.3` la: `refēcit:` → `refēcit;`

502. **29:15** (punct) EDGE paren flag: brackets round the ut clause → commas (decision 101); verse-final colon → ; (29:16 goes on with et) (high)
    **Apply:** `2Chr.29.15` la: `(ut` → `ut`
    **Apply:** `2Chr.29.15` la: `postulābant,)` → `postulābant,`
    **Apply:** `2Chr.29.15` la: `sunt:` → `sunt;`

503. **29:25** (para,punct) colon before enim → ; (high); EDGE para: the NRSVue breaks here, the Latin turning from the sacrifices to the music
    **Apply:** `2Chr.29.25` la: `\v 25` → `\p \v 25`
    **Apply:** `2Chr.29.25` la: `vātis:` → `vātis;`

504. **29:28** (punct) EDGE: colons before the connecting relatives Quæ (and Quō, 29:29) → . with capital (as r8 at 22:9)
    **Apply:** `2Chr.29.28` la: `adōrāre: quæ` → `adōrāre. Quæ`
    **Apply:** `2Chr.29.28` la: `est:` → `est.`

505. **29:29** (punct) EDGE capital of the connecting relative (with 29:28); no comma before et joining the subjects (high)
    **Apply:** `2Chr.29.29` la: `quō` → `Quō`
    **Apply:** `2Chr.29.29` la: `rēx,` → `rēx`

506. **29:31** (punct) EDGE with 29:32: verse-final colon before the connecting relative Quārum → .
    **Apply:** `2Chr.29.31` la: `hostiās:` → `hostiās.`

507. **29:32** (punct) EDGE capital of the connecting relative (with 29:31); comma before the list → colon, colon after it → ; (high); 70, 100, 200 = Hebrew
    **Apply:** `2Chr.29.32` la: `quārum` → `Quārum`
    **Apply:** `2Chr.29.32` la: `fuit,` → `fuit:`
    **Apply:** `2Chr.29.32` la: `ducentī:` → `ducentī;`

508. **30:3** (punct) 2.4 colon before the ablatives absolute → comma (edge: or keep as explanation)
    **Apply:** `2Chr.30.3` la: `facere:` → `facere,`

509. **30:10** (para,punct) 2.4 colon closing the cum clause → comma (high); para at the couriers' reception, NRSVue (edge)
    **Apply:** `2Chr.30.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Chr.30.10` la: `peragrārent:` → `peragrārent,`

510. **30:25** (punct) 2.2 verse-final colon leading into nothing (30:26 fuitque) → ; (high); no comma before the quam of tam … quam (edge)
    **Apply:** `2Chr.30.25` la: `Lēvītārum,` → `Lēvītārum`
    **Apply:** `2Chr.30.25` la: `incolārum:` → `incolārum;`

511. **31:2** (para,punct) 2.4 comma closing the ut clause (high); para at the priests' divisions, NRSVue and the Latin's turn (edge; 31:3's break kept)
    **Apply:** `2Chr.31.2` la: `\v 2` → `\p \v 2`
    **Apply:** `2Chr.31.2` la: `postulābat` → `postulābat,`

512. **31:5** (punct) 2.4 no comma before -que closing the series (edge: the comma before omniumque, joining decumās to prīmitiās, kept for clarity)
    **Apply:** `2Chr.31.5` la: `mellis,` → `mellis`

513. **31:14** (punct) 2.4 no comma between the subject and its predicate (erat understood) (edge: verbless)
    **Apply:** `2Chr.31.14` la: `orientālis,` → `orientālis`

514. **31:19** (punct) 2.4 no comma between subject and object (high); colon before the resumptive præbērent, inquam → ; (edge)
    **Apply:** `2Chr.31.19` la: `manentibus:` → `manentibus;`
    **Apply:** `2Chr.31.19` la: `hominēs,` → `hominēs`

515. **31:20** (para,punct) 2.2 colon leading into nothing (31:21 et …) → ; (high); para at the summary of Hezekiah's reign, NRSVue (edge)
    **Apply:** `2Chr.31.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Chr.31.20` la: `gessit:` → `gessit;`

516. **32:16** (para) EDGE 2.7 para after the envoys' speech: the narrator's summary (NRSVue 16)
    **Apply:** `2Chr.32.16` la: `\v 16` → `\p \v 16`

517. **32:21** (punct) EDGE colon before the connecting relative Ubi → . with capital (as r8 22:9, 29:28)
    **Apply:** `2Chr.32.21` la: `repetīvit: ubi` → `repetīvit. Ubi`

518. **32:25** (punct) EDGE colon before the connecting relative Cujus → . with capital; 4B tum … tum short (high)
    **Apply:** `2Chr.32.25` la: `īnsolēsceret: cujus` → `īnsolēsceret. Cujus`
    **Apply:** `2Chr.32.25` la: `ipse,` → `ipse`

519. **33:6** (punct) 2.2 list colons → ; (high); EDGE the connecting relative quibus kept after ; (not .) since the list runs on with et in 33:7
    **Apply:** `2Chr.33.6` la: `trājēcit:` → `trājēcit;`
    **Apply:** `2Chr.33.6` la: `īnstituit:` → `īnstituit;`
    **Apply:** `2Chr.33.6` la: `inrītāvit:` → `inrītāvit;`

520. **33:13** (punct) quippe quī keeps a comma; vocative Domine marked off; ; at the main joint after the long address; no commas before et/ac/aut joining words of one verb; participle phrase marked off from tē; colon → ; before sed and atque ita; no comma before acc.+inf. (high); EDGE colon before the connecting relative Quī → . with capital. Note (L. mark in 1738) checked, kept
    **Apply:** `2Chr.33.13` la: `prōmissiōnis:` → `prōmissiōnis,`
    **Apply:** `2Chr.33.13` la: `abstinēns:` → `abstinēns;`
    **Apply:** `2Chr.33.13` la: `quidem` → `quidem,`
    **Apply:** `2Chr.33.13` la: `sontibus,` → `sontibus`
    **Apply:** `2Chr.33.13` la: `peccātōrum,` → `peccātōrum`
    **Apply:** `2Chr.33.13` la: `sontī: quī` → `sontī. Quī`
    **Apply:** `2Chr.33.13` la: `capitis,` → `capitis`
    **Apply:** `2Chr.33.13` la: `tē tot,` → `tē, tot,`
    **Apply:** `2Chr.33.13` la: `damnātō:` → `damnātō;`
    **Apply:** `2Chr.33.13` la: `redūxit:` → `redūxit;`
    **Apply:** `2Chr.33.13` la: `Manasses,` → `Manasses`

521. **33:14** (para,punct) 2.2 colon → ; and verse-final colon → . (33:15 a new action) (high); EDGE para at his building after the return (NRSVue 14)
    **Apply:** `2Chr.33.14` la: `\v 14` → `\p \v 14`
    **Apply:** `2Chr.33.14` la: `Ōphel:` → `Ōphel;`
    **Apply:** `2Chr.33.14` la: `disposuit:` → `disposuit.`

522. **33:19** (punct) EDGE no comma before -que/et joining the dē phrases (long members; Castellio's commas could stay)
    **Apply:** `2Chr.33.19` la: `impetrātiōne,` → `impetrātiōne`
    **Apply:** `2Chr.33.19` la: `crīminibus,` → `crīminibus`

523. **33:24** (punct) EDGE with 33:25: verse-final colon before the connecting relative Quōs → .
    **Apply:** `2Chr.33.24` la: `perēmērunt:` → `perēmērunt.`

524. **33:25** (punct) EDGE capital of the connecting relative (with 33:24)
    **Apply:** `2Chr.33.25` la: `quōs` → `Quōs`

525. **34:12** (punct) 2.2 colon before a connecting relative → ; (or ". Quibus", as r12 at 32:21?)
    **Apply:** `2Chr.34.12` la: `fidēliter:` → `fidēliter;`

526. **34:23** (para) 2.7 Huldah's direct reply to the reported errand (Quibus …, decision 101); 2 Kgs 22:15 has no break, but there the reply sits inside one sentence
    **Apply:** `2Chr.34.23` la: `\v 23` → `\p \v 23`

527. **35:7** (para) 2.7 \p: NRSVue breaks; the text turns from the Levites' charge to the gifts of victims
    **Apply:** `2Chr.35.7` la: `\v 7` → `\p \v 7`

528. **35:16** (para,punct) 2.4 no comma before et joining phrases; verse-final colon closing the ablative absolute → , (edge: \p, the NRSVue's break, the summary Ita īnstrūctō … as at 35:10)
    **Apply:** `2Chr.35.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Chr.35.16` la: `pascha,` → `pascha`
    **Apply:** `2Chr.35.16` la: `rēgis:` → `rēgis,`

529. **35:25** (punct) 2.2 colon before an ablative absolute with no verb of its own → , (edge: ; also possible)
    **Apply:** `2Chr.35.25` la: `Jōsīæ:` → `Jōsīæ,`

530. **36:2** (punct) 2.2 colon before the connecting relative → . (as r12 32:21; ; possible); verse-final colon closing the cum clause → ,
    **Apply:** `2Chr.36.2` la: `tertium: quī` → `tertium. Quī`
    **Apply:** `2Chr.36.2` la: `rēgnāsset:` → `rēgnāsset,`
