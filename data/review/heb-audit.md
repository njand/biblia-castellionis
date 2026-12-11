# Heb: the final audit's changes

Built by `python -m pipeline audit Heb --proposals` from the readers' verses (`data/review/audit/Heb/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:4** (punct) no comma before comparative quam
    **Apply:** `Heb.1.4` la: `excellentius,` → `excellentius`
    **Apply:** `Heb.1.4` la: `illī,` → `illī`

2. **1:6** (punct) cum clause marked off both sides (cf. 1:13 Item, cui)
    **Apply:** `Heb.1.6` la: `Item` → `Item,`

3. **1:8** (punct) colon → ; between two main clauses
    **Apply:** `Heb.1.8` la: `æternitātem:\qt*` → `æternitātem;\qt*`

4. **1:9** (punct) colon → ; (consequence); no comma before comparative quam (potius … quam)
    **Apply:** `Heb.1.9` la: `improbitātem:\qt*` → `improbitātem;\qt*`
    **Apply:** `Heb.1.9` la: `inūnxit,\qt*` → `inūnxit\qt*`

5. **1:10** (punct) verse-final colon → ; (no explanation follows; 1:11 lowercased)
    **Apply:** `Heb.1.10` la: `cælī:\qt*` → `cælī;\qt*`

6. **1:11** (punct) after ; no capital (et); colon → ; (12 continues the clause chain)
    **Apply:** `Heb.1.11` la: `Et` → `et`
    **Apply:** `Heb.1.11` la: `inveterāscent:\qt*` → `inveterāscent;\qt*`

7. **1:12** (punct) after ; no capital (et)
    **Apply:** `Heb.1.12` la: `Et` → `et`

8. **2:2** (punct) no comma before ac joining subjects of luit; colon after the sī clause → , (apodosis follows in 2:3)
    **Apply:** `Heb.2.2` la: `dēlictum,` → `dēlictum`
    **Apply:** `Heb.2.2` la: `pœnās:` → `pœnās,`

9. **2:3** (punct) apodosis of 2:2's sī clause, lowercase; ablative absolute marked off both sides
    **Apply:** `Heb.2.3` la: `Quōmodo` → `quōmodo`
    **Apply:** `Heb.2.3` la: `Quæ` → `Quæ,`

10. **2:7** (punct) colon → ; between parallel main clauses
    **Apply:** `Heb.2.7` la: `fēcistī:\qt*` → `fēcistī;\qt*`

11. **2:8** (punct) verse-final colon → . (2:9 Sed begins a sentence)
    **Apply:** `Heb.2.8` la: `subjecta:` → `subjecta.`

12. **2:11** (punct) no comma before the infinitive
    **Apply:** `Heb.2.11` la: `pudet,` → `pudet`

13. **2:14** (punct) verse-final colon → , (2:15 continues the ut clause)
    **Apply:** `Heb.2.14` la: `diabolum:` → `diabolum,`

14. **2:15** (punct) second verb of 2:14's ut clause: lowercase
    **Apply:** `Heb.2.15` la: `Eōsque` → `eōsque`

15. **2:16** (punct) verse-final colon → . (2:17 Et proinde begins a sentence)
    **Apply:** `Heb.2.16` la: `adsūmpsit:` → `adsūmpsit.`

16. **2:17** (punct) no comma before -que joining predicates of fieret
    **Apply:** `Heb.2.17` la: `fieret,` → `fieret`

17. **2:18** (punct) dum clause and relative clause marked off both sides
    **Apply:** `Heb.2.18` la: `ipse` → `ipse,`
    **Apply:** `Heb.2.18` la: `temptantur` → `temptantur,`

18. **3:3** (punct) no comma before comparative quam (twice)
    **Apply:** `Heb.3.3` la: `majōre,` → `majōre`
    **Apply:** `Heb.3.3` la: `Mōsēs,` → `Mōsēs`
    **Apply:** `Heb.3.3` la: `habet,` → `habet`
    **Apply:** `Heb.3.3` la: `domus,` → `domus`

19. **3:4** (punct) colon → ; (contrast, autem)
    **Apply:** `Heb.3.4` la: `conditur:` → `conditur;`

20. **3:5** (punct) verse-final colon → . (3:6 At Chrīstus begins a sentence)
    **Apply:** `Heb.3.5` la: `dīcenda:` → `dīcenda.`

21. **3:10** (punct) no comma before the accusative and infinitive, nor before -que joining the two infinitives
    **Apply:** `Heb.3.10` la: `cōgitāns,` → `cōgitāns`
    **Apply:** `Heb.3.10` la: `errāre,\qt*` → `errāre\qt*`

22. **3:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Heb.3.11` la: `jūrāvī,\qt*` → `jūrāvī\qt*`

23. **3:12** (punct) vocative marked off; verse-final colon → . (3:13 Quīn begins a sentence)
    **Apply:** `Heb.3.12` la: `Vidēte` → `Vidēte,`
    **Apply:** `Heb.3.12` la: `Deō:` → `Deō.`

24. **3:17** (punct) capital after ? (a new question, not an alternative)
    **Apply:** `Heb.3.17` la: `nōnne` → `Nōnne`

25. **3:18** (punct) no comma before the accusative and infinitive
    **Apply:** `Heb.3.18` la: `jūrāvit,` → `jūrāvit`

26. **4:3** (punct) no comma before the accusative and infinitive; colon before the cum clause → ,
    **Apply:** `Heb.4.3` la: `jūrāvī,\qt*` → `jūrāvī\qt*`
    **Apply:** `Heb.4.3` la: `ingressūrōs”:\qt*` → `ingressūrōs”,\qt*`

27. **4:12** (punct) verse-final colon → . (4:13 Adeōque begins a sentence)
    **Apply:** `Heb.4.12` la: `jūdex:` → `jūdex.`

28. **4:15** (punct) colon → , before sed (two relative clauses contrasted)
    **Apply:** `Heb.4.15` la: `possit:` → `possit,`

29. **5:1** (punct) participle phrase marked off both sides; verse-final colon → . (5.2 begins Potestque)
    **Apply:** `Heb.5.1` la: `pontifex` → `pontifex,`
    **Apply:** `Heb.5.1` la: `peccātīs:` → `peccātīs.`

30. **5:2** (punct) colon before the dependent utpote cum clause → ,
    **Apply:** `Heb.5.2` la: `ālūcinantibus:` → `ālūcinantibus,`

31. **5:7** (punct) cum clause marked off both sides
    **Apply:** `Heb.5.7` la: `Chrīstus` → `Chrīstus,`

32. **5:8** (punct) verse-final colon → . (5.9 begins Et perfectus)
    **Apply:** `Heb.5.8` la: `obœdientiam:` → `obœdientiam.`

33. **5:12** (punct) colon between two joined main clauses → ;
    **Apply:** `Heb.5.12` la: `sint:` → `sint;`

34. **6:6** (punct) colon before the relative clause quī … fīgant → ,
    **Apply:** `Heb.6.6` la: `renoventur:` → `renoventur,`

35. **6:9** (punct) no comma before et joining two objects of persuāsimus
    **Apply:** `Heb.6.9` la: `nōbīs,` → `nōbīs`

36. **6:10** (punct) no comma before -que joining objects, none in et … et; verse-final colon → . (6.11 begins Vērum)
    **Apply:** `Heb.6.10` la: `vestrum,` → `vestrum`
    **Apply:** `Heb.6.10` la: `ministrāstis,` → `ministrāstis`
    **Apply:** `Heb.6.10` la: `ministrātis:` → `ministrātis.`

37. **7:7** (punct) verse-final colon → . (7.8 begins Et hīc)
    **Apply:** `Heb.7.7` la: `faustitās:` → `faustitās.`

38. **7:8** (punct) colon before contrasting at → ;
    **Apply:** `Heb.7.8` la: `accipiunt:` → `accipiunt;`

39. **7:11** (punct) sī clause closed by a comma after the parenthesis (paren kept)
    **Apply:** `Heb.7.11` la: `populō)` → `populō),`

40. **7:14** (punct) no comma before the accusative and infinitive; colon → ; before the connecting relative clause
    **Apply:** `Heb.7.14` la: `enim,` → `enim`
    **Apply:** `Heb.7.14` la: `nostrum:` → `nostrum;`

41. **7:18** (punct) verse-final colon → , : 7.19 quandoquidem is dependent on this clause
    **Apply:** `Heb.7.18` la: `inūtilitātem:` → `inūtilitātem,`

42. **7:19** (punct) quandoquidem clause continues 7.18 (lower case); verse-final colon → . (7.20 begins Meliōris)
    **Apply:** `Heb.7.19` la: `Quandoquidem` → `quandoquidem`
    **Apply:** `Heb.7.19` la: `accēdimus:` → `accēdimus.`

43. **7:20** (punct) verse-final colon → . (7.21 Hic vērō can begin a sentence)
    **Apply:** `Heb.7.20` la: `sacerdōtēs:` → `sacerdōtēs.`

44. **7:21** (punct) participle phrase nōn mūtātūrus sententiam marked off
    **Apply:** `Heb.7.21` la: `Dominus` → `Dominus,`

45. **7:24** (punct) verse-final colon → . (7.25 begins Et idcircō)
    **Apply:** `Heb.7.24` la: `sacerdōtium:` → `sacerdōtium.`

46. **8:2** (punct) no comma before et joining two genitives of sacrificus
    **Apply:** `Heb.8.2` la: `sacrificus,` → `sacrificus`

47. **8:3** (punct) colon before the consequence ideōque → ;
    **Apply:** `Heb.8.3` la: `cōnstituitur:` → `cōnstituitur;`

48. **8:8** (punct) participle phrase eōs accūsāns marked off
    **Apply:** `Heb.8.8` la: `ille` → `ille,`
    **Apply:** `Heb.8.8` la: `accūsāns` → `accūsāns,`

49. **8:12** (punct) quoniam clause continues 8.11 (lower case)
    **Apply:** `Heb.8.12` la: `Quoniam` → `quoniam`

50. **9:1** (punct) no comma before -que joining two objects of habēbat
    **Apply:** `Heb.9.1` la: `cærimōniārum,` → `cærimōniārum`

51. **9:2** (punct) no commas in the et … et list sharing erat
    **Apply:** `Heb.9.2` la: `candēlābrum,` → `candēlābrum`
    **Apply:** `Heb.9.2` la: `mēnsa,` → `mēnsa`

52. **9:3** (punct) no comma before et joining objects of habēns; verse-final colon → . (v4 In quā begins a sentence)
    **Apply:** `Heb.9.3` la: `tūribulum,` → `tūribulum`
    **Apply:** `Heb.9.3` la: `aurō:` → `aurō.`

53. **9:6** (punct) verse-final colon → . (v7 At in secundum begins a sentence)
    **Apply:** `Heb.9.6` la: `obeuntēs:` → `obeuntēs.`

54. **9:7** (punct) no comma in et … et; verse-final colon → . (v8 begins a sentence with its ablative absolute)
    **Apply:** `Heb.9.7` la: `ipsō,` → `ipsō`
    **Apply:** `Heb.9.7` la: `lībat:` → `lībat.`

55. **9:10** (punct) no commas before -que and et joining words that share posita
    **Apply:** `Heb.9.10` la: `pōtiōnibus,` → `pōtiōnibus`
    **Apply:** `Heb.9.10` la: `lōtiōnibus,` → `lōtiōnibus`

56. **9:13** (punct) no comma before -que joining the subjects; sī-clause closed by comma, not colon, before its apodosis in v14
    **Apply:** `Heb.9.13` la: `sanguis,` → `sanguis`
    **Apply:** `Heb.9.13` la: `pūritātem:` → `pūritātem,`

57. **9:14** (punct) apodosis of v13's sī-clause: lowercase quantō
    **Apply:** `Heb.9.14` la: `Quantō` → `quantō`

58. **9:21** (punct) no comma before et joining two objects
    **Apply:** `Heb.9.21` la: `quoque,` → `quoque`

59. **9:23** (punct) no comma before acc. and infinitive; colon → ; (contrast); no comma before comparative quam
    **Apply:** `Heb.9.23` la: `ergō,` → `ergō`
    **Apply:** `Heb.9.23` la: `pūrgārī:` → `pūrgārī;`
    **Apply:** `Heb.9.23` la: `sacrificiīs,` → `sacrificiīs`

60. **9:24** (punct) colon before sed → comma
    **Apply:** `Heb.9.24` la: `foret:` → `foret,`

61. **9:25** (punct) verse-final colon → . (v26 Aliōquin begins a sentence)
    **Apply:** `Heb.9.25` la: `aliēnō:` → `aliēnō.`

62. **9:27** (punct) quōmodo clause correlative with v28 ita: colon → comma
    **Apply:** `Heb.9.27` la: `jūdicium:` → `jūdicium,`

63. **9:28** (punct) main clause of v27's quōmodo: lowercase ita; participle phrase marked off both sides
    **Apply:** `Heb.9.28` la: `Ita Chrīstus` → `ita Chrīstus,`

64. **10:2** (punct) no comma between subject and verb inside the quod clause
    **Apply:** `Heb.10.2` la: `immolātōrēs,` → `immolātōrēs`

65. **10:5** (punct) participle phrase marked off; colon → . (v6 Victimīs begins a sentence; no speech or explanation follows)
    **Apply:** `Heb.10.5` la: `Itaque` → `Itaque,`
    **Apply:** `Heb.10.5` la: `ingrediēns` → `ingrediēns,`
    **Apply:** `Heb.10.5` la: `mihi:\qt*` → `mihi.\qt*`

66. **10:11** (punct) no comma before et joining two infinitives of pergat; cum-clause closed by comma before its main clause in v12, not colon
    **Apply:** `Heb.10.11` la: `fungī,` → `fungī`
    **Apply:** `Heb.10.11` la: `possunt:` → `possunt,`

67. **10:12** (punct) main clause of v11's cum: lowercase ille; participle phrase marked off both sides
    **Apply:** `Heb.10.12` la: `Ille` → `ille,`

68. **10:14** (punct) verse-final colon → . (v15 Id quod begins a sentence)
    **Apply:** `Heb.10.14` la: `lūstrandōs:` → `lūstrandōs.`

69. **10:16** (punct) relative clause marked off
    **Apply:** `Heb.10.16` la: `testāmentum` → `testāmentum,`

70. **10:20** (punct) v19's cum-clause continues with cumque in v21: colon → comma
    **Apply:** `Heb.10.20` la: `corpus:` → `corpus,`

71. **10:21** (punct) second cum-clause of the sentence begun in v19: lowercase
    **Apply:** `Heb.10.21` la: `Cumque` → `cumque`

72. **10:28** (punct) verse-final colon → . (v29 Quantō begins a sentence)
    **Apply:** `Heb.10.28` la: `moritur:` → `moritur.`

73. **10:31** (punct) no comma before the infinitive
    **Apply:** `Heb.10.31` la: `est,` → `est`

74. **10:33** (punct) colon → ; between the partim … partim members
    **Apply:** `Heb.10.33` la: `fuistis:` → `fuistis;`

75. **10:34** (punct) no comma before the acc. and infinitive; no comma before et joining meliōrēs … dūrābilēs
    **Apply:** `Heb.10.34` la: `intellegentēs,` → `intellegentēs`
    **Apply:** `Heb.10.34` la: `cælīs],` → `cælīs]`

76. **10:36** (punct) participle phrase marked off (none after ut)
    **Apply:** `Heb.10.36` la: `exsecūtī` → `exsecūtī,`

77. **10:38** (punct) colon → ; (no speech, list or explanation)
    **Apply:** `Heb.10.38` la: `vīvet:\qt*` → `vīvet;\qt*`

78. **11:3** (punct) no comma before the acc. and infinitive
    **Apply:** `Heb.11.3` la: `intellegimus,` → `intellegimus`

79. **11:5** (punct) colon → ; between main clauses; no comma before the acc. and infinitive; verse-final colon → . (v6 Cui begins a sentence)
    **Apply:** `Heb.11.5` la: `sit:` → `sit;`
    **Apply:** `Heb.11.5` la: `est, eum` → `est eum`
    **Apply:** `Heb.11.5` la: `Deō:` → `Deō.`

80. **11:8** (punct) colon → comma: closes the relative clause; two verbs, one subject
    **Apply:** `Heb.11.8` la: `erat:` → `erat,`

81. **11:12** (punct) no comma before aut joining two subjects of est
    **Apply:** `Heb.11.12` la: `numerus,` → `numerus`

82. **11:16** (punct) colon before the dependent quippe quibus clause → comma
    **Apply:** `Heb.11.16` la: `appellētur:` → `appellētur,`

83. **11:17** (punct) colon → ; between main clauses; vv17–19 one sentence (v19 cōgitāns has no verb of its own, agrees with is): final . → comma
    **Apply:** `Heb.11.17` la: `temptārētur:` → `temptārētur;`
    **Apply:** `Heb.11.17` la: `fuerant.` → `fuerant,`

84. **11:18** (punct) second relative on is (v17): lowercase cui; no comma before the acc. and infinitive; colon → comma before v19's participle
    **Apply:** `Heb.11.18` la: `Cui` → `cui`
    **Apply:** `Heb.11.18` la: `fuerat,` → `fuerat`
    **Apply:** `Heb.11.18` la: `īrī:` → `īrī,`

85. **11:19** (punct) participle continuing v17's sentence: lowercase; no comma before the acc. and infinitive; colon → ; (consequence)
    **Apply:** `Heb.11.19` la: `Cōgitāns,` → `cōgitāns`
    **Apply:** `Heb.11.19` la: `posse:` → `posse;`

86. **11:21** (punct) no comma between subject and object
    **Apply:** `Heb.11.21` la: `moriēns,` → `moriēns`

87. **11:22** (punct) no comma between subject and object
    **Apply:** `Heb.11.22` la: `dēcēdēns,` → `dēcēdēns`

88. **11:25** (punct) no comma before comparative quam; colon → comma: v26 ratus has no verb of its own and depends on māluit
    **Apply:** `Heb.11.25` la: `patī,` → `patī`
    **Apply:** `Heb.11.25` la: `fruitiōnem:` → `fruitiōnem,`

89. **11:26** (punct) continues v25's sentence: lowercase; no comma before comparative quam
    **Apply:** `Heb.11.26` la: `Majōrēs` → `majōrēs`
    **Apply:** `Heb.11.26` la: `probrum,` → `probrum`

90. **11:27** (punct) colon → ; (reason, no speech or list)
    **Apply:** `Heb.11.27` la: `īram:` → `īram;`

91. **11:32** (punct) capital after ?; no comma before et ending the list
    **Apply:** `Heb.11.32` la: `dēficiet` → `Dēficiet`
    **Apply:** `Heb.11.32` la: `Samuēle,` → `Samuēle`

92. **11:36** (punct) no commas before et and -que joining objects of expertī sunt
    **Apply:** `Heb.11.36` la: `lūdibria,` → `lūdibria`
    **Apply:** `Heb.11.36` la: `scuticās,` → `scuticās`

93. **11:38** (punct) no commas in the list joined by et and -que
    **Apply:** `Heb.11.38` la: `dēserta,` → `dēserta`
    **Apply:** `Heb.11.38` la: `montēs, antraque,` → `montēs antraque`

94. **11:39** (punct) participle phrase marked off both sides
    **Apply:** `Heb.11.39` la: `omnēs` → `omnēs,`

95. **12:1** (punct) participle phrase marked off; no comma before -que (one ablative absolute)
    **Apply:** `Heb.12.1` la: `quoque` → `quoque,`
    **Apply:** `Heb.12.1` la: `onere,` → `onere`

96. **12:6** (punct) colon → ; (no speech or explanation follows)
    **Apply:** `Heb.12.6` la: `castīgat:\qt*` → `castīgat;\qt*`

97. **12:9** (punct) flag: capital after ? (new question, no an); cum clause marked off both sides
    **Apply:** `Heb.12.9` la: `Ergōne` → `Ergōne,`
    **Apply:** `Heb.12.9` la: `nōn` → `Nōn`

98. **12:10** (punct) colon → ; (contrast)
    **Apply:** `Heb.12.10` la: `castīgābant:` → `castīgābant;`

99. **12:11** (punct) colon → ; (contrast, vērum)
    **Apply:** `Heb.12.11` la: `cernitur:` → `cernitur;`

100. **12:12** (punct) no comma before -que joining objects of one verb
    **Apply:** `Heb.12.12` la: `manūs,` → `manūs`

101. **12:14** (punct) no comma before et joining objects; verse-final colon → , (15 is a participle continuing the sentence)
    **Apply:** `Heb.12.14` la: `persequiminī,` → `persequiminī`
    **Apply:** `Heb.12.14` la: `vidēbit:` → `vidēbit,`

102. **12:15** (punct) lower case (continues 14); participle phrase marked off both sides
    **Apply:** `Heb.12.15` la: `Dispicientēs,` → `dispicientēs,`
    **Apply:** `Heb.12.15` la: `acerbitātis` → `acerbitātis,`

103. **12:16** (punct) no comma before aut joining words of one verb
    **Apply:** `Heb.12.16` la: `impudīcus,` → `impudīcus`

104. **12:19** (punct) no comma before et joining objects
    **Apply:** `Heb.12.19` la: `sonitum,` → `sonitum`

105. **12:24** (punct) no comma before comparative quam
    **Apply:** `Heb.12.24` la: `loquentem,` → `loquentem`

106. **12:25** (punct) colon → , (sī clause closes before its main clause)
    **Apply:** `Heb.12.25` la: `dētrectārunt:` → `dētrectārunt,`

107. **13:2** (punct) colon → ; (reason with enim)
    **Apply:** `Heb.13.2` la: `mandāte:` → `mandāte;`

108. **13:4** (punct) no comma before -que (shares estō)
    **Apply:** `Heb.13.4` la: `omnibus,` → `omnibus`

109. **13:6** (punct) colon → ; (consequence)
    **Apply:** `Heb.13.6` la: `est:\qt*` → `est;\qt*`

110. **13:7** (punct) colon → ;
    **Apply:** `Heb.13.7` la: `doctrīnam:` → `doctrīnam;`

111. **13:8** (punct) no comma in et … et list; verse-final colon → . (9 begins a sentence)
    **Apply:** `Heb.13.8` la: `herī,` → `herī`
    **Apply:** `Heb.13.8` la: `hodiē,` → `hodiē`
    **Apply:** `Heb.13.8` la: `sempiternum:` → `sempiternum.`

112. **13:16** (punct) colon → ; (reason with enim)
    **Apply:** `Heb.13.16` la: `nōlīte:` → `nōlīte;`

113. **13:17** (punct) flag paren kept; comma opens the ut clause; colon → ;
    **Apply:** `Heb.13.17` la: `redditūrī)` → `redditūrī),`
    **Apply:** `Heb.13.17` la: `gementēs:` → `gementēs;`

114. **13:21** (punct) colon → . before Āmēn
    **Apply:** `Heb.13.21` la: `perennitātem:` → `perennitātem.`

115. **13:22** (punct) colon → ; (reason)
    **Apply:** `Heb.13.22` la: `sermōnem:` → `sermōnem;`

116. **13:23** (punct) no comma before acc. and inf.; colon → ;
    **Apply:** `Heb.13.23` la: `Scītōte,` → `Scītōte`
    **Apply:** `Heb.13.23` la: `esse:` → `esse;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

117. **1:5** (para) new section (prologue 1–4 ends, catena on the angels begins); NRSVue breaks here
    **Apply:** `Heb.1.5` la: `\v 5` → `\p \v 5`

## Edge cases, for Nathan

**Decision:** accept 122, 141 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

118. **1:3** (note,punct) no comma before et joining two predicates of sit (high); edge: [nostrōrum] = TR-only ἡμῶν, bracket per decision 52
    **Apply:** `Heb.1.3` la: `splendor,` → `splendor`
    **Apply:** `Heb.1.3` la: `nostrōrum,` → `[nostrōrum],`

119. **2:4** (punct) edge: no comma before -que / et joining ablatives sharing attestante
    **Apply:** `Heb.2.4` la: `mīrāculīs,` → `mīrāculīs`
    **Apply:** `Heb.2.4` la: `prōdigiīs,` → `prōdigiīs`

120. **2:6** (punct) edge: capital after ?; Greek ἢ but the Latin has no an/aut, so a second question, not an alternative
    **Apply:** `Heb.2.6` la: `quid` → `Quid`

121. **3:13** (quote) edge: the quoted word (τὸ Σήμερον) marked as in 4:7 “hodiē” dīcēns
    **Apply:** `Heb.3.13` la: `hodiē` → `“hodiē”`

122. **3:16** (note) R: Castellio reads τινὲς (some rebelled, not all); the Greek as now accented asks who rebelled, answer all who left Egypt; the opposite sense, so a note
    **Apply:** `Heb.3.16` la: `ēgressī.` → `ēgressī\f + \fr 3:16 \ft Græcē τίνες … ἀλλʼ οὐ πάντες …, ‘quī enim, cum audīssent, jūrgātī sunt? nōnne omnēs, quī ex Ægyptō ēgressī sunt?’; Castelliō τινὲς legit.\f*.`

123. **6:17** (punct) edge: commas off the dative and object of dēmōnstrāre (no comma between verb and object); participle phrase ends before jūsjūrandum
    **Apply:** `Heb.6.17` la: `Deus,` → `Deus`
    **Apply:** `Heb.6.17` la: `prōmissī,` → `prōmissī`
    **Apply:** `Heb.6.17` la: `cōnsiliī` → `cōnsiliī,`

124. **6:18** (punct) edge: parentheses kept (paren flag); ut clause inside marked off as in 6.4
    **Apply:** `Heb.6.18` la: `quibus` → `quibus,`
    **Apply:** `Heb.6.18` la: `mentiātur` → `mentiātur,`

125. **7:2** (punct) edge: colon (not speech, list or explanation) before the relative quī Melchisedechus → , inside the sentence 7.1–3
    **Apply:** `Heb.7.2` la: `Abrāhāmus:` → `Abrāhāmus,`

126. **7:28** (punct) edge: comma between subject sermō and object Fīlium (verb cōnstituit understood) taken out
    **Apply:** `Heb.7.28` la: `sermō,` → `sermō`

127. **8:11** (punct) verse-final colon → , before the dependent quoniam of 8.12; edge: inner colon before nam → ;
    **Apply:** `Heb.8.11` la: `docēbunt:\qt*` → `docēbunt;\qt*`
    **Apply:** `Heb.8.11` la: `cognōscent:\qt*` → `cognōscent,\qt*`

128. **8:13** (para) edge: \m → \p, the comment after the long quotation turns; NRSVue breaks here
    **Apply:** `Heb.8.13` la: `\m \v 13` → `\p \v 13`

129. **9:8** (punct) colon → ; (no speech, list or explanation); edge: final . → , since v9 Quō tempore … lībārentur (subjunctive, no main verb through v10) depends on indicāret
    **Apply:** `Heb.9.8` la: `habente:` → `habente;`
    **Apply:** `Heb.9.8` la: `indicāret.` → `indicāret,`

130. **9:9** (punct) edge: lowercase quō, continuing v8's sentence (vv9–10 have no main verb of their own)
    **Apply:** `Heb.9.9` la: `Quō` → `quō`

131. **9:17** (punct) colon before the dependent sīquidem clause → comma (edge: . also possible)
    **Apply:** `Heb.9.17` la: `est:` → `est,`

132. **10:7** (punct) edge: colon after adsum is not before speech; the scroll clause is a parenthesis (Greek: ἥκω … τοῦ ποιῆσαι), ut depends on adsum
    **Apply:** `Heb.10.7` la: `adsum: in` → `adsum (in`
    **Apply:** `Heb.10.7` la: `mē,\qt*` → `mē),\qt*`

133. **10:8** (slip,punct) no comma before the acc. and infinitive or in the et … et list; edge: deinde dīcit and its quotation are Greek v9 (τότε εἴρηκεν), moved there
    **Apply:** `Heb.10.8` la: `dīxisset, sacrificium,` → `dīxisset sacrificium`
    **Apply:** `Heb.10.8` la: `fertum,` → `fertum`
    **Apply:** `Heb.10.8` la: `victimās,` → `victimās`
    **Apply:** `Heb.10.8` la: `fīunt, deinde dīcit: \qt “Ēn adsum, ut exsequar, Deus, voluntātem tuam.”\qt*` → `fīunt,`

134. **10:9** (slip,note,punct) edge: receives deinde dīcit … from v8 (Greek v9); ὁ Θεός TR only, bracketed; final colon → . (v10 In quā begins a sentence)
    **Apply:** `Heb.10.9` la: `9` → `9 deinde dīcit: \qt “Ēn adsum, ut exsequar, [Deus,] voluntātem tuam.”\qt*`
    **Apply:** `Heb.10.9` la: `statuat:` → `statuat.`

135. **10:18** (para) edge: \m → \p; the argument's conclusion after the quotation; NRSVue breaks here
    **Apply:** `Heb.10.18` la: `\m \v 18` → `\p \v 18`

136. **10:22** (punct) no comma before -que joining the two phrases; edge: no comma in the et … et pair of ablatives absolute
    **Apply:** `Heb.10.22` la: `animō,` → `animō`
    **Apply:** `Heb.10.22` la: `ablūtīs,` → `ablūtīs`

137. **10:24** (punct) edge: colon → comma, v25 nēve continuing the ut-clause (alternatively . and keep Nēve)
    **Apply:** `Heb.10.24` la: `prōvocēmus:` → `prōvocēmus,`

138. **10:25** (punct) colon before sed → comma (high); edge: lowercase nēve continuing v24's ut-clause
    **Apply:** `Heb.10.25` la: `Nēve` → `nēve`
    **Apply:** `Heb.10.25` la: `nōnnūllī:` → `nōnnūllī,`

139. **10:39** (para,punct) colon before sed → comma (high); edge: \m → \p, the application to the readers, NRSVue breaks here
    **Apply:** `Heb.10.39` la: `\m \v 39` → `\p \v 39`
    **Apply:** `Heb.10.39` la: `perniciem:` → `perniciem,`

140. **11:4** (punct) no comma before comparative quam; colon → comma before the relative per quam; colon → ; before the coordinated main clause; edge: dropping quam's commas leaves Caīnus Deō side by side
    **Apply:** `Heb.11.4` la: `Abēl,` → `Abēl`
    **Apply:** `Heb.11.4` la: `Caīnus, Deō:` → `Caīnus Deō,`
    **Apply:** `Heb.11.4` la: `Deō: et` → `Deō; et`

141. **12:18** (punct) no comma in the et … et list; comma before ārdentemque kept so palpandum does not seem to govern the fire (edge)
    **Apply:** `Heb.12.18` la: `ignem,` → `ignem`
    **Apply:** `Heb.12.18` la: `cālīginem,` → `cālīginem`
    **Apply:** `Heb.12.18` la: `tenebrās,` → `tenebrās`

142. **12:21** (punct) verse-final colon before no speech (reported) → . since 22 begins a sentence; the cum clause stays a fragment (edge)
    **Apply:** `Heb.12.21` la: `dīxerit:` → `dīxerit.`

143. **13:9** (note,punct) no comma before the infinitive (high); note (edge): Greek grace, Castellio thanksgiving
    **Apply:** `Heb.13.9` la: `est,` → `est`
    **Apply:** `Heb.13.9` la: `āctiōne` → `āctiōne\f + \fr 13:9 \ft Græcē χάριτι, ‘grātiā’.\f*`

144. **13:18** (para) new section: the writer's own requests; NRSVue breaks here
    **Apply:** `Heb.13.18` la: `\v 18` → `\p \v 18`
