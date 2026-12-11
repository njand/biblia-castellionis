# 1Cor: the final audit's changes

Built by `python -m pipeline audit 1Cor --proposals` from the readers' verses (`data/review/audit/1Cor/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:3** (punct) no comma before et joining words that share the verb
    **Apply:** `1Cor.1.3` la: `nostrō,` → `nostrō`

2. **1:10** (punct) colon inside the ut-clause → comma (nēve continues it); no comma before -que joining words
    **Apply:** `1Cor.1.10` la: `loquāminī:` → `loquāminī,`
    **Apply:** `1Cor.1.10` la: `mente,` → `mente`

3. **1:11** (punct) no comma before accusative and infinitive
    **Apply:** `1Cor.1.11` la: `domesticīs,` → `domesticīs`

4. **1:14** (punct) verse-final colon → comma: v15 nē-clause depends on this sentence
    **Apply:** `1Cor.1.14` la: `Gāium:` → `Gāium,`

5. **1:15** (punct) dependent nē-clause continues v14: lower case; no comma before accusative and infinitive
    **Apply:** `1Cor.1.15` la: `Nē` → `nē`
    **Apply:** `1Cor.1.15` la: `dīcat,` → `dīcat`

6. **1:17** (punct) colon before dependent nē-clause → comma
    **Apply:** `1Cor.1.17` la: `ērudītiōne:` → `ērudītiōne,`

7. **1:18** (punct) colon → ; (contrast)
    **Apply:** `1Cor.1.18` la: `stultitia:` → `stultitia;`

8. **1:20** (punct) capital after ? (separate questions, not alternatives)
    **Apply:** `1Cor.1.20` la: `ubi litterātus? ubi hujus` → `Ubi litterātus? Ubi hujus`

9. **1:21** (punct) no comma before the infinitive; verse-final colon → . (v22 begins a sentence)
    **Apply:** `1Cor.1.21` la: `Deō,` → `Deō`
    **Apply:** `1Cor.1.21` la: `fīdentēs:` → `fīdentēs.`

10. **1:23** (punct) verse-final colon → . (v24 Sed … begins a sentence)
    **Apply:** `1Cor.1.23` la: `stultitiam:` → `stultitiam.`

11. **1:24** (punct) no comma before -que joining words
    **Apply:** `1Cor.1.24` la: `potentiam,` → `potentiam`

12. **1:25** (punct) colon → ; (two parallel main clauses)
    **Apply:** `1Cor.1.25` la: `hominēs:` → `hominēs;`

13. **1:27** (punct) mid colon → ; ; verse-final colon → . (v28 Et … begins a sentence)
    **Apply:** `1Cor.1.27` la: `cōnfūtāret: et` → `cōnfūtāret; et`
    **Apply:** `1Cor.1.27` la: `fortia cōnfūtāret:` → `fortia cōnfūtāret.`

14. **1:28** (punct) verse-final colon → comma: v29 nē-clause depends on it
    **Apply:** `1Cor.1.28` la: `abolēret:` → `abolēret,`

15. **1:29** (punct) dependent nē-clause continues v28: lower case
    **Apply:** `1Cor.1.29` la: `Nē` → `nē`

16. **1:30** (punct) no comma before et joining words; verse-final colon → comma: v31 ut-clause depends on it
    **Apply:** `1Cor.1.30` la: `jūstitia,` → `jūstitia`
    **Apply:** `1Cor.1.30` la: `sānctitās,` → `sānctitās`
    **Apply:** `1Cor.1.30` la: `līberātiō:` → `līberātiō,`

17. **1:31** (punct) dependent ut-clause continues v30: lower case
    **Apply:** `1Cor.1.31` la: `Ut,` → `ut,`

18. **2:2** (punct) no comma before the infinitive
    **Apply:** `1Cor.2.2` la: `enim,` → `enim`

19. **2:3** (punct) verse-final colon → comma: v4 participle ūsus continues the sentence
    **Apply:** `1Cor.2.3` la: `vōs:` → `vōs,`

20. **2:4** (punct) continues v3: lower case et; verse-final colon → comma before the dependent nē-clause of v5
    **Apply:** `1Cor.2.4` la: `Et` → `et`
    **Apply:** `1Cor.2.4` la: `cōnstāret:` → `cōnstāret,`

21. **2:5** (punct) dependent nē-clause continues v4: lower case
    **Apply:** `1Cor.2.5` la: `Nē` → `nē`

22. **2:6** (punct) verse-final colon → . (v7 Sed … begins a sentence)
    **Apply:** `1Cor.2.6` la: `abolentur:` → `abolentur.`

23. **2:11** (punct) capital after ?
    **Apply:** `1Cor.2.11` la: `sīc` → `Sīc`

24. **2:12** (punct) verse-final colon → . (v13 Quæ … begins a sentence)
    **Apply:** `1Cor.2.12` la: `est:` → `est.`

25. **2:14** (punct) colon → ; (consequence)
    **Apply:** `1Cor.2.14` la: `stultitia:` → `stultitia;`

26. **3:4** (punct) colon after the cum-clause → comma
    **Apply:** `1Cor.3.4` la: `Apollō”:` → `Apollō”,`

27. **3:6** (punct) colon → ; (contrast)
    **Apply:** `1Cor.3.6` la: `inrigāvit:` → `inrigāvit;`

28. **3:8** (punct) colon → ; (contrast)
    **Apply:** `1Cor.3.8` la: `sunt:` → `sunt;`

29. **3:9** (punct) colon → ; (two joined main clauses)
    **Apply:** `1Cor.3.9` la: `adjūtōrēs:` → `adjūtōrēs;`

30. **3:10** (punct) colon → ; (contrast)
    **Apply:** `1Cor.3.10` la: `jēcī:` → `jēcī;`

31. **3:13** (punct) two colons → ; (reason, consequence)
    **Apply:** `1Cor.3.13` la: `dēclārābit:` → `dēclārābit;`
    **Apply:** `1Cor.3.13` la: `patefīet:` → `patefīet;`

32. **3:16** (punct) no comma before accusative and infinitive, nor before -que joining them
    **Apply:** `1Cor.3.16` la: `nescītis,` → `nescītis`
    **Apply:** `1Cor.3.16` la: `templum,` → `templum`

33. **3:17** (punct) colon → ; (a reason, not an explanation led up to)
    **Apply:** `1Cor.3.17` la: `Deus:` → `Deus;`

34. **3:20** (punct) no comma before accusative and infinitive
    **Apply:** `1Cor.3.20` la: `Dominus,` → `Dominus`

35. **3:21** (punct) colon → ; (a reason)
    **Apply:** `1Cor.3.21` la: `hominēs:` → `hominēs;`

36. **4:1** (punct) no comma before et joining words that share a verb
    **Apply:** `1Cor.4.1` la: `ministrīs,` → `ministrīs`

37. **4:2** (punct) verse-final colon → . (4:3 begins a sentence)
    **Apply:** `1Cor.4.2` la: `comperiātur:` → `comperiātur.`

38. **4:3** (punct) no comma before the infinitive or before vel; colon → ; before quīn
    **Apply:** `1Cor.4.3` la: `faciō,` → `faciō`
    **Apply:** `1Cor.4.3` la: `vōbīs,` → `vōbīs`
    **Apply:** `1Cor.4.3` la: `jūdicārī:` → `jūdicārī;`

39. **4:6** (punct) no comma before the infinitive phrase or before comparative quam
    **Apply:** `1Cor.4.6` la: `discātis,` → `discātis`
    **Apply:** `1Cor.4.6` la: `suprā,` → `suprā`
    **Apply:** `1Cor.4.6` la: `est,` → `est`

40. **4:7** (punct) capital after ? (flag)
    **Apply:** `1Cor.4.7` la: `quod sī` → `Quod sī`

41. **4:8** (punct) colon → ; (no speech, list or explanation)
    **Apply:** `1Cor.4.8` la: `rēgnātis:` → `rēgnātis;`

42. **4:9** (punct) colon → comma before the dependent relative clause
    **Apply:** `1Cor.4.9` la: `habet:` → `habet,`

43. **4:10** (punct) colons → ; between list items with commas of their own
    **Apply:** `1Cor.4.10` la: `prūdentēs:` → `prūdentēs;`
    **Apply:** `1Cor.4.10` la: `fortēs:` → `fortēs;`

44. **4:12** (punct) colon → ; between parallel clauses; verse-final colon → . (4:13 begins a sentence)
    **Apply:** `1Cor.4.12` la: `precāmur:` → `precāmur;`
    **Apply:** `1Cor.4.12` la: `patimur:` → `patimur.`

45. **4:13** (punct) colon → ;
    **Apply:** `1Cor.4.13` la: `sōlāmur:` → `sōlāmur;`

46. **4:14** (punct) colon → comma before sed
    **Apply:** `1Cor.4.14` la: `scrībō:` → `scrībō,`

47. **4:18** (punct) verse-final colon → . (4:19 begins Sed veniam)
    **Apply:** `1Cor.4.18` la: `quīdam:` → `quīdam.`

48. **4:21** (punct) no comma before an or before -que joining words
    **Apply:** `1Cor.4.21` la: `vōs,` → `vōs`
    **Apply:** `1Cor.4.21` la: `cāritāte,` → `cāritāte`

49. **5:1** (punct) no comma before the accusative and infinitive; verse-final colon → . (5:2 begins a sentence)
    **Apply:** `1Cor.5.1` la: `audītur,` → `audītur`
    **Apply:** `1Cor.5.1` la: `habeat:` → `habeat.`

50. **5:2** (punct) capital after ? (flag)
    **Apply:** `1Cor.5.2` la: `et` → `Et`

51. **5:6** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.5.6` la: `nescītis,` → `nescītis`

52. **5:7** (punct) verse-final colon → . (5:8 begins Proinde)
    **Apply:** `1Cor.5.7` la: `Chrīstus:` → `Chrīstus.`

53. **5:8** (punct) no comma before -que joining words
    **Apply:** `1Cor.5.8` la: `sincēritātis,` → `sincēritātis`

54. **5:10** (punct) no comma before aut joining words; colon → ; (consequence)
    **Apply:** `1Cor.5.10` la: `impudīcīs,` → `impudīcīs`
    **Apply:** `1Cor.5.10` la: `avārīs,` → `avārīs`
    **Apply:** `1Cor.5.10` la: `rapācibus,` → `rapācibus`
    **Apply:** `1Cor.5.10` la: `deastricolīs:` → `deastricolīs;`

55. **5:11** (punct) no comma before aut joining words that share a verb
    **Apply:** `1Cor.5.11` la: `est,` → `est`
    **Apply:** `1Cor.5.11` la: `avārus,` → `avārus`
    **Apply:** `1Cor.5.11` la: `deastricola,` → `deastricola`
    **Apply:** `1Cor.5.11` la: `convīciātor,` → `convīciātor`
    **Apply:** `1Cor.5.11` la: `ēbriōsus,` → `ēbriōsus`

56. **6:2** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.6.2` la: `nescītis,` → `nescītis`

57. **6:3** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.6.3` la: `præterit,` → `præterit`

58. **6:7** (punct) capital after ? (flag)
    **Apply:** `1Cor.6.7` la: `cūr` → `Cūr`

59. **6:9** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.6.9` la: `latet,` → `latet`

60. **6:11** (punct) colon → comma before sed; no comma before -que joining phrases
    **Apply:** `1Cor.6.11` la: `erātis:` → `erātis,`
    **Apply:** `1Cor.6.11` la: `Jēsū,` → `Jēsū`

61. **6:12** (punct) colon → . between two parallel sentences (Greek .)
    **Apply:** `1Cor.6.12` la: `condūcit:` → `condūcit.`

62. **6:13** (punct) colon → ; (Paul's answer to the saying, contrast)
    **Apply:** `1Cor.6.13` la: `venter”:` → `venter”;`

63. **6:15** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.6.15` la: `nescītis,` → `nescītis`

64. **6:16** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.6.16` la: `nescītis,` → `nescītis`

65. **6:18** (punct) colon → comma before sed
    **Apply:** `1Cor.6.18` la: `est:` → `est,`

66. **7:1** (punct) no comma before the infinitive; verse-final colon → . (7:2 begins a sentence)
    **Apply:** `1Cor.7.1` la: `hominī,` → `hominī`
    **Apply:** `1Cor.7.1` la: `tangere:` → `tangere.`

67. **7:2** (punct) no comma before et joining words sharing a verb
    **Apply:** `1Cor.7.2` la: `uxōrem,` → `uxōrem`

68. **7:3** (punct) colon → ; (no speech or explanation)
    **Apply:** `1Cor.7.3` la: `solvat:` → `solvat;`

69. **7:4** (punct) colon → ;
    **Apply:** `1Cor.7.4` la: `vir:` → `vir;`

70. **7:5** (punct) colon → ;
    **Apply:** `1Cor.7.5` la: `vacētis:` → `vacētis;`

71. **7:7** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.7.7` la: `enim,` → `enim`

72. **7:8** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.7.8` la: `dīcō,` → `dīcō`

73. **7:9** (punct) colon → ; (reason with enim); no comma before comparative quam
    **Apply:** `1Cor.7.9` la: `mātrimōnium:` → `mātrimōnium;`
    **Apply:** `1Cor.7.9` la: `contrahere,` → `contrahere`

74. **7:14** (punct) colon → ;
    **Apply:** `1Cor.7.14` la: `uxōrem:` → `uxōrem;`

75. **7:15** (punct) colon → ;
    **Apply:** `1Cor.7.15` la: `soror:` → `soror;`

76. **7:17** (punct) colon → ;
    **Apply:** `1Cor.7.17` la: `gerat:` → `gerat;`

77. **7:18** (punct) colon → ;
    **Apply:** `1Cor.7.18` la: `præpūtiētur:` → `præpūtiētur;`

78. **7:21** (punct) colon → ;
    **Apply:** `1Cor.7.21` la: `cūrātō:` → `cūrātō;`

79. **7:25** (punct) colon → ; before sed (contrast)
    **Apply:** `1Cor.7.25` la: `habeō:` → `habeō;`

80. **7:26** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.7.26` la: `igitur,` → `igitur`

81. **7:27** (punct) colon → ;
    **Apply:** `1Cor.7.27` la: `solūtiōnem:` → `solūtiōnem;`

82. **7:28** (punct) colons → ;
    **Apply:** `1Cor.7.28` la: `peccāstī:` → `peccāstī;`
    **Apply:** `1Cor.7.28` la: `peccāvit:` → `peccāvit;`

83. **7:29** (punct) second colon → ;; verse-final colon → ; (the list of et quī … items runs on to 7:31)
    **Apply:** `1Cor.7.29` la: `est:` → `est;`
    **Apply:** `1Cor.7.29` la: `habeant:` → `habeant;`

84. **7:30** (punct) sentence continues from 7:29: lower-case et; list items with commas of their own take ;
    **Apply:** `1Cor.7.30` la: `Et` → `et`
    **Apply:** `1Cor.7.30` la: `plōrent:` → `plōrent;`
    **Apply:** `1Cor.7.30` la: `gaudeant:` → `gaudeant;`
    **Apply:** `1Cor.7.30` la: `teneant:` → `teneant;`

85. **7:31** (punct) lower-case et (sentence continues); verse-final colon → . (7:32 begins a sentence)
    **Apply:** `1Cor.7.31` la: `Et` → `et`
    **Apply:** `1Cor.7.31` la: `mundī:` → `mundī.`

86. **7:34** (punct) no commas round aut joining subjects of one verb; none in the et … et list; colon → ; before at
    **Apply:** `1Cor.7.34` la: `cælebs,` → `cælebs`
    **Apply:** `1Cor.7.34` la: `virgō,` → `virgō`
    **Apply:** `1Cor.7.34` la: `sit,` → `sit`
    **Apply:** `1Cor.7.34` la: `spīritū:` → `spīritū;`

87. **7:35** (punct) no comma before ac joining two adverbials of one verb
    **Apply:** `1Cor.7.35` la: `honestē,` → `honestē`

88. **7:37** (punct) no comma before the accusative and infinitive
    **Apply:** `1Cor.7.37` la: `statuit,` → `statuit`

89. **7:38** (punct) colon → ;
    **Apply:** `1Cor.7.38` la: `facit:` → `facit;`

90. **7:39** (punct) colon → ;; relative cui velit marked off both sides; verse-final colon → . (7:40 begins a sentence)
    **Apply:** `1Cor.7.39` la: `vir:` → `vir;`
    **Apply:** `1Cor.7.39` la: `velit` → `velit,`
    **Apply:** `1Cor.7.39` la: `Dominō:` → `Dominō.`

91. **8:4** (punct) no comma before the accusative and infinitive; colon → , between the two accusative-and-infinitive clauses of scīmus
    **Apply:** `1Cor.8.4` la: `scīmus,` → `scīmus`
    **Apply:** `1Cor.8.4` la: `deastrum:` → `deastrum,`

92. **8:6** (punct) colon → ;
    **Apply:** `1Cor.8.6` la: `nōs:` → `nōs;`

93. **8:8** (punct) colon → ; before nam; colon inside neque … neque → ,
    **Apply:** `1Cor.8.8` la: `Deō:` → `Deō;`
    **Apply:** `1Cor.8.8` la: `sumus:` → `sumus,`

94. **9:1** (punct) capital after ? (a new question, neither an alternative nor a tag)
    **Apply:** `1Cor.9.1` la: `scīlicet opus` → `Scīlicet opus`

95. **9:5** (punct) no commas in the et … et … list
    **Apply:** `1Cor.9.5` la: `apostolīs,` → `apostolīs`
    **Apply:** `1Cor.9.5` la: `frātribus,` → `frātribus`

96. **9:7** (punct) capital after ? (a new question); aut stays lower-case (alternative)
    **Apply:** `1Cor.9.7` la: `quis vīneam` → `Quis vīneam`

97. **9:15** (punct) no comma before comparative quam
    **Apply:** `1Cor.9.15` la: `est,` → `est`

98. **9:16** (punct) colon → , (ac joins the two verbs of the quippe cum clause)
    **Apply:** `1Cor.9.16` la: `cōgar:` → `cōgar,`

99. **9:17** (punct) colon → ;
    **Apply:** `1Cor.9.17` la: `adsequar:` → `adsequar;`

100. **9:18** (punct) capital after ? (the answer begins a new sentence)
    **Apply:** `1Cor.9.18` la: `sī` → `Sī`

101. **9:19** (punct) verse-final colon → . (9:20 Fuīque can begin a sentence)
    **Apply:** `1Cor.9.19` la: `lucrārer:` → `lucrārer.`

102. **9:20** (punct) colon → ; between parallel members
    **Apply:** `1Cor.9.20` la: `lucrifacerem:` → `lucrifacerem;`

103. **9:22** (punct) colon → ;
    **Apply:** `1Cor.9.22` la: `lucrifacerem:` → `lucrifacerem;`

104. **9:24** (punct) capital after ? (a new sentence, a command)
    **Apply:** `1Cor.9.24` la: `sīc` → `Sīc`

105. **9:25** (punct) colon → ; before at
    **Apply:** `1Cor.9.25` la: `corōnam:` → `corōnam;`

106. **9:26** (punct) colon → ;; verse-final colon → . (9:27 Quīn begins a sentence)
    **Apply:** `1Cor.9.26` la: `incertō:` → `incertō;`
    **Apply:** `1Cor.9.26` la: `verberem:` → `verberem.`

107. **10:8** (punct) colon → comma before the quemadmodum clause (as 10:9)
    **Apply:** `1Cor.10.8` la: `scortēmur:` → `scortēmur,`

108. **10:10** (punct) colon → comma, as the parallel 10:9 (no speech, list or explanation)
    **Apply:** `1Cor.10.10` la: `murmurārunt:` → `murmurārunt,`

109. **10:13** (punct) colon → comma before sed: the sed member continues the ut clause (sit … factūrus)
    **Apply:** `1Cor.10.13` la: `possītis:` → `possītis,`

110. **10:19** (punct) capital after ?: a new question, not an alternative; aut stays lower case
    **Apply:** `1Cor.10.19` la: `sacrificāta` → `Sacrificāta`

111. **10:21** (punct) colon → ; between two parallel main clauses
    **Apply:** `1Cor.10.21` la: `bibere:` → `bibere;`

112. **10:22** (punct) capital after ?: num opens a new question, not an alternative
    **Apply:** `1Cor.10.22` la: `num` → `Num`

113. **10:32** (punct) no comma in an et … et list; verse-final colon → comma, 10:33 is a dependent quemadmodum clause
    **Apply:** `1Cor.10.32` la: `Jūdæīs,` → `Jūdæīs`
    **Apply:** `1Cor.10.32` la: `Græcīs,` → `Græcīs`
    **Apply:** `1Cor.10.32` la: `innoxiōs:` → `innoxiōs,`

114. **10:33** (punct) lower case: the quemadmodum clause continues 10:32 and cannot begin a sentence
    **Apply:** `1Cor.10.33` la: `Quemadmodum` → `quemadmodum`

115. **11:2** (punct) colon → comma: the et member continues the praise (no speech, list or explanation)
    **Apply:** `1Cor.11.2` la: `meministis:` → `meministis,`

116. **11:3** (punct) no comma before the accusative and infinitive; colons in an asyndetic list → commas
    **Apply:** `1Cor.11.3` la: `vōs,` → `vōs`
    **Apply:** `1Cor.11.3` la: `Chrīstum:` → `Chrīstum,`
    **Apply:** `1Cor.11.3` la: `virum:` → `virum,`

117. **11:8** (punct) verse-final . → comma: 11:9 is a cum clause depending on this sentence
    **Apply:** `1Cor.11.8` la: `mulier.` → `mulier,`

118. **11:9** (punct) lower case: the cum clause cannot begin a sentence (see 11:8)
    **Apply:** `1Cor.11.9` la: `Cum` → `cum`

119. **11:11** (punct) no comma inside a neque … neque pair sharing one (understood) verb
    **Apply:** `1Cor.11.11` la: `vir,` → `vir`
    **Apply:** `1Cor.11.11` la: `fēminā,` → `fēminā`

120. **11:12** (punct) colon → ; (contrast with autem)
    **Apply:** `1Cor.11.12` la: `fēminam:` → `fēminam;`

121. **11:13** (punct) an … sit is an indirect question: no ?; no comma before the accusative and infinitive
    **Apply:** `1Cor.11.13` la: `sit,` → `sit`
    **Apply:** `1Cor.11.13` la: `dētēctam?` → `dētēctam.`

122. **11:14** (punct) no comma before the infinitive clause, nor between its subject (comam alere) and verb
    **Apply:** `1Cor.11.14` la: `docet,` → `docet`
    **Apply:** `1Cor.11.14` la: `alere,` → `alere`

123. **11:15** (punct) no comma between the infinitive subject and its verb
    **Apply:** `1Cor.11.15` la: `alere,` → `alere`

124. **11:18** (punct) verse-final colon → .: 11:19 Oportet enim begins a sentence
    **Apply:** `1Cor.11.18` la: `crēdō:` → `crēdō.`

125. **11:22** (punct) capitals after ?: laudem and in begin new sentences; an stays lower case (alternative)
    **Apply:** `1Cor.11.22` la: `laudem` → `Laudem`
    **Apply:** `1Cor.11.22` la: `in` → `In`

126. **11:24** (punct) colon inside the speech → ; (no explanation or list follows)
    **Apply:** `1Cor.11.24` la: `comedite:]` → `comedite;]`

127. **11:30** (punct) no comma before et joining two predicate adjectives that share sunt; the comma before the clause with its own subject stays
    **Apply:** `1Cor.11.30` la: `ægrī,` → `ægrī`

128. **11:31** (punct) verse-final colon → .: 11:32 begins a sentence
    **Apply:** `1Cor.11.31` la: `pūnīrēmur:` → `pūnīrēmur.`

129. **11:33** (punct) vocative marked off both sides
    **Apply:** `1Cor.11.33` la: `Quōcircā` → `Quōcircā,`

130. **11:34** (punct) cum clause marked off both sides
    **Apply:** `1Cor.11.34` la: `vēnerō` → `vēnerō,`

131. **12:3** (punct) no comma before the accusative and infinitive; participle phrase marked off both sides; colon → comma between the two accusative-and-infinitive clauses under dēclārō
    **Apply:** `1Cor.12.3` la: `vōbīs,` → `vōbīs`
    **Apply:** `1Cor.12.3` la: `quī dīvīnō` → `quī, dīvīnō`
    **Apply:** `1Cor.12.3` la: `exsecrētur:` → `exsecrētur,`

132. **12:8** (punct) colons in an asyndetic list (12:8–10) → commas
    **Apply:** `1Cor.12.8` la: `sapientiæ:` → `sapientiæ,`
    **Apply:** `1Cor.12.8` la: `Spīritū:` → `Spīritū,`

133. **12:9** (punct) list continues from 12:8: lower case, verse-final colon → comma
    **Apply:** `1Cor.12.9` la: `Aliī` → `aliī`
    **Apply:** `1Cor.12.9` la: `Spīritum:` → `Spīritum,`

134. **12:10** (punct) list continues from 12:9: lower case, colons → commas
    **Apply:** `1Cor.12.10` la: `Aliī` → `aliī`
    **Apply:** `1Cor.12.10` la: `effectiōnēs:` → `effectiōnēs,`
    **Apply:** `1Cor.12.10` la: `vāticinātiō:` → `vāticinātiō,`
    **Apply:** `1Cor.12.10` la: `dījūdicātiōnēs:` → `dījūdicātiōnēs,`
    **Apply:** `1Cor.12.10` la: `linguārum:` → `linguārum,`

135. **12:17** (punct) capital after ?: a new question
    **Apply:** `1Cor.12.17` la: `sī` → `Sī`

136. **12:21** (punct) colon after the first speech → none: aut joins the second speaker under the same potest dīcere
    **Apply:** `1Cor.12.21` la: `tē”:` → `tē”`

137. **12:23** (punct) colon → comma between coordinated main clauses with their own subjects
    **Apply:** `1Cor.12.23` la: `stīpāmus:` → `stīpāmus,`

138. **12:27** (punct) verse-final colon → .: 12:28 Et aliōs statuit Deus begins a sentence
    **Apply:** `1Cor.12.27` la: `membra:` → `membra.`

139. **12:29** (punct) capitals after ?: each numquid opens a new question
    **Apply:** `1Cor.12.29` la: `apostolī? numquid omnēs vātēs? numquid omnēs magistrī? numquid omnēs` → `apostolī? Numquid omnēs vātēs? Numquid omnēs magistrī? Numquid omnēs`

140. **12:30** (punct) capitals after ?: each numquid opens a new question
    **Apply:** `1Cor.12.30` la: `dōtēs? numquid omnēs` → `dōtēs? Numquid omnēs`
    **Apply:** `1Cor.12.30` la: `loquuntur? numquid omnēs` → `loquuntur? Numquid omnēs`

141. **12:31** (punct) colon → ; before sed (contrast)
    **Apply:** `1Cor.12.31` la: `dōtēs:` → `dōtēs;`

142. **13:1** (punct) no comma before aut joining words that share a verb
    **Apply:** `1Cor.13.1` la: `resonāns,` → `resonāns`

143. **13:2** (punct) no comma before -que joining two objects of teneam
    **Apply:** `1Cor.13.2` la: `arcāna,` → `arcāna`

144. **13:4** (punct) colon → ; (no explanation, list goes on)
    **Apply:** `1Cor.13.4` la: `est:` → `est;`

145. **13:6** (punct) verse-final colon → . (v. 7 Omnia begins a sentence)
    **Apply:** `1Cor.13.6` la: `lætātur:` → `lætātur.`

146. **13:12** (punct) two colons → ; before at (contrast)
    **Apply:** `1Cor.13.12` la: `ambāgēs:` → `ambāgēs;`
    **Apply:** `1Cor.13.12` la: `cognōscō:` → `cognōscō;`

147. **13:13** (punct) colon → ; before sed
    **Apply:** `1Cor.13.13` la: `cāritās:` → `cāritās;`

148. **14:4** (punct) colon → ; (contrast)
    **Apply:** `1Cor.14.4` la: `prōdest:` → `prōdest;`

149. **14:5** (punct) colon → ; before sed
    **Apply:** `1Cor.14.5` la: `linguīs:` → `linguīs;`

150. **14:6** (punct) no comma before aut in an aut … aut list of subjects
    **Apply:** `1Cor.14.6` la: `patefactiō,` → `patefactiō`
    **Apply:** `1Cor.14.6` la: `cognitiō,` → `cognitiō`
    **Apply:** `1Cor.14.6` la: `vāticinātiō,` → `vāticinātiō`

151. **14:14** (punct) colon → ; before sed; quod-clause marked off both sides
    **Apply:** `1Cor.14.14` la: `ōrō: sed` → `ōrō; sed,`

152. **14:15** (punct) colon → ; (parallel clauses)
    **Apply:** `1Cor.14.15` la: `ōrem:` → `ōrem;`

153. **14:17** (punct) colon → ; before sed
    **Apply:** `1Cor.14.17` la: `agis:` → `agis;`

154. **14:18** (punct) no comma before comparative quam (no verb of its own)
    **Apply:** `1Cor.14.18` la: `magis,` → `magis`
    **Apply:** `1Cor.14.18` la: `quisquam,` → `quisquam`

155. **14:20** (punct) colon → ; before sed
    **Apply:** `1Cor.14.20` la: `īnfantēs:` → `īnfantēs;`

156. **14:22** (punct) colon → ; (contrast)
    **Apply:** `1Cor.14.22` la: `īnfīdentibus:` → `īnfīdentibus;`

157. **14:23** (punct) no comma before aut joining two subjects
    **Apply:** `1Cor.14.23` la: `inlitterātī,` → `inlitterātī`

158. **14:24** (punct) no comma before aut joining two words
    **Apply:** `1Cor.14.24` la: `īnfīdēns,` → `īnfīdēns`

159. **14:26** (punct) comma → ; before the new main clause after the list (Greek ·)
    **Apply:** `1Cor.14.26` la: `habet, omnia` → `habet; omnia`

160. **14:27** (punct) no comma before aut joining words that share fīat
    **Apply:** `1Cor.14.27` la: `duōs,` → `duōs`

161. **14:35** (punct) no comma before the infinitive
    **Apply:** `1Cor.14.35` la: `fēminīs,` → `fēminīs`

162. **14:40** (punct) no comma before et joining two adverbs of one verb
    **Apply:** `1Cor.14.40` la: `fīant,` → `fīant`

163. **15:1** (punct) relative clauses marked off; verse-final . → , (v. 2 continues the relatives, cannot begin a sentence)
    **Apply:** `1Cor.15.1` la: `euangelium` → `euangelium,`
    **Apply:** `1Cor.15.1` la: `stātis.` → `stātis,`

164. **15:2** (punct) Et → et, continuing 15:1
    **Apply:** `1Cor.15.2` la: `Et` → `et`

165. **15:3** (punct) verse-final colon → , (vv. 4–6 go on with the acc. + inf. under trādidī)
    **Apply:** `1Cor.15.3` la: `litterīs:` → `litterīs,`

166. **15:4** (punct) Et → et (continues 15:3); verse-final colon → ,
    **Apply:** `1Cor.15.4` la: `Et` → `et`
    **Apply:** `1Cor.15.4` la: `habētur:` → `habētur,`

167. **15:5** (punct) Et → et (continues 15:3); verse-final colon → ,
    **Apply:** `1Cor.15.5` la: `Et` → `et`
    **Apply:** `1Cor.15.5` la: `duodecim:` → `duodecim,`

168. **15:6** (punct) Deinde → deinde: appāruisse still depends on trādidī (15:3)
    **Apply:** `1Cor.15.6` la: `Deinde` → `deinde`

169. **15:9** (punct) comma before the relative after indignus (dignus, quī)
    **Apply:** `1Cor.15.9` la: `indignus` → `indignus,`

170. **15:10** (punct) two colons → ; (no speech or explanation)
    **Apply:** `1Cor.15.10` la: `sum:` → `sum;`
    **Apply:** `1Cor.15.10` la: `labōrāverim:` → `labōrāverim;`

171. **15:11** (punct) colon → ;
    **Apply:** `1Cor.15.11` la: `prædicāmus:` → `prædicāmus;`

172. **15:12** (punct) comma before ut completing fit
    **Apply:** `1Cor.15.12` la: `fit` → `fit,`

173. **15:15** (punct) no comma before the acc. + inf.
    **Apply:** `1Cor.15.15` la: `sīmus,` → `sīmus`

174. **15:16** (punct) verse-final colon → . (v. 17 begins a sentence)
    **Apply:** `1Cor.15.16` la: `resurrēxit:` → `resurrēxit.`

175. **15:17** (punct) comma closing the sī-clause; colon → ;
    **Apply:** `1Cor.15.17` la: `resurrēxit` → `resurrēxit,`
    **Apply:** `1Cor.15.17` la: `fidēs:` → `fidēs;`

176. **15:20** (punct) colon → ;
    **Apply:** `1Cor.15.20` la: `surrēxit:` → `surrēxit;`

177. **15:23** (punct) verse-final colon → . (v. 24 Deinde begins a sentence); the first colon (list) kept
    **Apply:** `1Cor.15.23` la: `adventū:` → `adventū.`

178. **15:24** (punct) no comma before ac joining two objects
    **Apply:** `1Cor.15.24` la: `potentātum,` → `potentātum`

179. **15:25** (punct) verse-final colon → . (v. 26 begins a sentence)
    **Apply:** `1Cor.15.25` la: `subjēcerit:` → `subjēcerit.`

180. **15:29** (punct) relative clause marked off both sides
    **Apply:** `1Cor.15.29` la: `facient` → `facient,`

181. **15:34** (punct) colon → ;
    **Apply:** `1Cor.15.34` la: `Deum:` → `Deum;`

182. **15:37** (punct) no comma before aut joining two genitives
    **Apply:** `1Cor.15.37` la: `frūmentī,` → `frūmentī`

183. **15:45** (punct) no comma before the acc. + inf.
    **Apply:** `1Cor.15.45` la: `sit,` → `sit`

184. **15:47** (punct) colon → ; (contrast)
    **Apply:** `1Cor.15.47` la: `terrēnus:` → `terrēnus;`

185. **15:48** (punct) colon → ;
    **Apply:** `1Cor.15.48` la: `terrēnī:` → `terrēnī;`

186. **15:51** (punct) verse-final . → , (v. 52 has no verb of its own; Greek ,)
    **Apply:** `1Cor.15.51` la: `mūtābimur.` → `mūtābimur,`

187. **15:52** (punct) Ūnō → ūnō (continues 15:51); no comma before -que
    **Apply:** `1Cor.15.52` la: `Ūnō` → `ūnō`
    **Apply:** `1Cor.15.52` la: `pūnctō,` → `pūnctō`

188. **15:54** (punct) relative clause marked off
    **Apply:** `1Cor.15.54` la: `id quod` → `id, quod`

189. **16:9** (punct) no comma before et joining the two adjectives of jānua
    **Apply:** `1Cor.16.9` la: `patet,` → `patet`

190. **16:12** (punct) colon → ; before vērum
    **Apply:** `1Cor.16.12` la: `eundī:` → `eundī;`

191. **16:24** (punct) no commas in the et … et list of the subscription
    **Apply:** `1Cor.16.24` la: `Fortūnātum,` → `Fortūnātum`
    **Apply:** `1Cor.16.24` la: `Achāicum,` → `Achāicum`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

192. **14:34** (para) \p: new section of instruction (women); NRSVue breaks here; 33 ends Castellio's sentence
    **Apply:** `1Cor.14.34` la: `\v 34` → `\p \v 34`

193. **15:42** (para) \p: turns from the analogy to the resurrection itself; NRSVue breaks here
    **Apply:** `1Cor.15.42` la: `\v 42` → `\p \v 42`

## Edge cases, for Nathan

**Decision:** accept 198, 202 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

194. **1:2** (punct) colon → ; (list items with own commas); verse-final colon → . (v3 greeting can stand as its own sentence; edge: salutation)
    **Apply:** `1Cor.1.2` la: `sānctīs:` → `sānctīs;`
    **Apply:** `1Cor.1.2` la: `nostrō:` → `nostrō.`

195. **3:5** (punct) edge: nisi ministrī answers inside the question (TR ἀλλ' ἢ): one question, not a stray lower case after ?
    **Apply:** `1Cor.3.5` la: `Apollōs?` → `Apollōs,`
    **Apply:** `1Cor.3.5` la: `Dominus.` → `Dominus?`

196. **3:7** (punct) edge: comma closing the relative clause quī auget
    **Apply:** `1Cor.3.7` la: `auget` → `auget,`

197. **3:15** (punct) edge: colon → ; (corrective quamquam with indicative, a main clause)
    **Apply:** `1Cor.3.15` la: `facit:` → `facit;`

198. **3:22** (punct) edge: no commas in an et … et list (long list); verse-final colon → ; (v23 autem contrast)
    **Apply:** `1Cor.3.22` la: `Paulus,` → `Paulus`
    **Apply:** `1Cor.3.22` la: `Apollōs,` → `Apollōs`
    **Apply:** `1Cor.3.22` la: `Cēphās,` → `Cēphās`
    **Apply:** `1Cor.3.22` la: `mundus,` → `mundus`
    **Apply:** `1Cor.3.22` la: `vīta,` → `vīta`
    **Apply:** `1Cor.3.22` la: `mors,` → `mors`
    **Apply:** `1Cor.3.22` la: `præsentia,` → `præsentia`
    **Apply:** `1Cor.3.22` la: `sunt:` → `sunt;`

199. **5:4** (form) decision 52: SBLGNT lacks Χριστοῦ twice (TR adds); bracket as 5:1 and 5:7 do
    **Apply:** `1Cor.5.4` la: `Chrīstī,` → `[Chrīstī],`
    **Apply:** `1Cor.5.4` la: `Chrīstī potentiā,` → `[Chrīstī] potentiā,`

200. **5:5** (form) decision 52: SBLGNT lacks Ἰησοῦ (TR adds); bracket
    **Apply:** `1Cor.5.5` la: `Jēsū.` → `[Jēsū].`

201. **5:12** (punct) flag: the cum clause belongs to the question; one ? at its end rather than a capitalized fragment
    **Apply:** `1Cor.5.12` la: `attinet?` → `attinet,`
    **Apply:** `1Cor.5.12` la: `jūdicandum.` → `jūdicandum?`

202. **6:10** (punct) no comma between subject and verb; nec … nec list treated as et … et (edge: the nec list)
    **Apply:** `1Cor.6.10` la: `impudīcī,` → `impudīcī`
    **Apply:** `1Cor.6.10` la: `deastricolæ,` → `deastricolæ`
    **Apply:** `1Cor.6.10` la: `adulterī,` → `adulterī`
    **Apply:** `1Cor.6.10` la: `mollēs,` → `mollēs`
    **Apply:** `1Cor.6.10` la: `pædīcōnēs,` → `pædīcōnēs`
    **Apply:** `1Cor.6.10` la: `fūrēs,` → `fūrēs`
    **Apply:** `1Cor.6.10` la: `avārī,` → `avārī`
    **Apply:** `1Cor.6.10` la: `ēbriōsī,` → `ēbriōsī`
    **Apply:** `1Cor.6.10` la: `convīciātōrēs,` → `convīciātōrēs`
    **Apply:** `1Cor.6.10` la: `rapācēs,` → `rapācēs`

203. **6:19** (punct) flag: neque vōs esse vestrōs is the question's second accusative and infinitive; ? moved to 6:20 rather than a capitalized fragment; no comma before the accusative and infinitive
    **Apply:** `1Cor.6.19` la: `ignōrātis,` → `ignōrātis`
    **Apply:** `1Cor.6.19` la: `habētis?` → `habētis,`

204. **6:20** (punct) the question closes here (with 6:19); the command begins a new sentence
    **Apply:** `1Cor.6.20` la: `ēmptōs: honōrāte` → `ēmptōs? Honōrāte`

205. **8:1** (punct) edge: the fragment Dē iīs … deastrīs. joined to scīmus (ejus reī resumes it), . → ,; high: no comma before the accusative and infinitive
    **Apply:** `1Cor.8.1` la: `deastrīs. Scīmus,` → `deastrīs, scīmus`

206. **8:5** (punct) edge (paren flag): round brackets → commas round the ut clause; no comma in the et … et list; sentence runs on into 8:6
    **Apply:** `1Cor.8.5` la: `terrā (ut` → `terrā, ut`
    **Apply:** `1Cor.8.5` la: `diī, et` → `diī et`
    **Apply:** `1Cor.8.5` la: `dīcantur)` → `dīcantur,`

207. **8:7** (punct,para) edge: \p (the Latin turns from knowledge to the weak; NRSVue breaks here); high: participle phrase marked off both sides, colon → ;
    **Apply:** `1Cor.8.7` la: `\v 7` → `\p \v 7`
    **Apply:** `1Cor.8.7` la: `nōnnūllī` → `nōnnūllī,`
    **Apply:** `1Cor.8.7` la: `comedunt:` → `comedunt;`

208. **9:13** (punct) edge: the second accusative and infinitive still hangs on nescītis (one question in the Greek), so ? → ; rather than a capital; high: no comma before the accusative and infinitive
    **Apply:** `1Cor.9.13` la: `nescītis,` → `nescītis`
    **Apply:** `1Cor.9.13` la: `vēscī?` → `vēscī;`

209. **10:5** (punct) colon → ; before an enim reason the clause before does not lead up to (edge: could stand as explanation)
    **Apply:** `1Cor.10.5` la: `fuērunt:` → `fuērunt;`

210. **10:17** (punct) colon → ; before an enim reason (edge, as 10:5)
    **Apply:** `1Cor.10.17` la: `sumus:` → `sumus;`

211. **10:31** (para) paragraph: ergō sums up the section; NRSVue breaks here (edge: no present break)
    **Apply:** `1Cor.10.31` la: `\v 31` → `\p \v 31`

212. **11:4** (punct) no comma before aut joining two participles; the participle phrase marked off (edge: restrictive, could stand unmarked)
    **Apply:** `1Cor.11.4` la: `vir` → `vir,`
    **Apply:** `1Cor.11.4` la: `supplicāns,` → `supplicāns`

213. **11:5** (punct) as 11:4; colon → ; before a nam reason (edge, as 10:5)
    **Apply:** `1Cor.11.5` la: `mulier` → `mulier,`
    **Apply:** `1Cor.11.5` la: `supplicāns,` → `supplicāns`
    **Apply:** `1Cor.11.5` la: `turpificat:` → `turpificat;`

214. **11:23** (punct) parentheses → commas round the quemadmodum clause; no comma in et … et (edge: parentheses could stay)
    **Apply:** `1Cor.11.23` la: `Nam (quemadmodum` → `Nam, quemadmodum`
    **Apply:** `1Cor.11.23` la: `accēpī,` → `accēpī`
    **Apply:** `1Cor.11.23` la: `trādidī)` → `trādidī,`

215. **12:4** (para,punct) verse-final colon → .: 12:5 Et discrīmina begins a sentence (high); paragraph at sed: the gifts themselves after the 12:1–3 preface, NRSVue breaks here (edge)
    **Apply:** `1Cor.12.4` la: `\v 4` → `\p \v 4`
    **Apply:** `1Cor.12.4` la: `Spīritus:` → `Spīritus.`

216. **12:12** (punct) cum clause marked off both sides; colon → comma before the correlative main clause sīc (edge: the colon could stand as leading up)
    **Apply:** `1Cor.12.12` la: `ūnīus` → `ūnīus,`
    **Apply:** `1Cor.12.12` la: `est:` → `est,`

217. **12:25** (punct) verse-final colon → comma: 12:26's subjunctives (condolēscerent, congrātulārentur) continue the purpose clause (edge: could be read as a new sentence)
    **Apply:** `1Cor.12.25` la: `gererent:` → `gererent,`

218. **12:26** (punct) lower case: continues the purpose clause of 12:25 (edge, with 12:25)
    **Apply:** `1Cor.12.26` la: `Ac` → `ac`

219. **13:11** (para, punct) colon → ; before sed; edge: \p removed, the child image continues the argument of 8–12 (NRSVue one paragraph 8–13)
    **Apply:** `1Cor.13.11` la: `\p \v 11` → `\v 11`
    **Apply:** `1Cor.13.11` la: `cōgitābam:` → `cōgitābam;`

220. **14:25** (slip, punct) edge S: sit → fit (long ſ for f; idiom ita fit, ut; Greek καὶ οὕτως), check the 1573 page; colon → ; ; no comma before the acc. + inf. after cōnfitēns
    **Apply:** `1Cor.14.25` la: `perspicua:` → `perspicua;`
    **Apply:** `1Cor.14.25` la: `sit,` → `fit,`
    **Apply:** `1Cor.14.25` la: `cōnfitēns,` → `cōnfitēns`

221. **15:36** (punct) edge: colon after the vocative Ō dēmēns → , (or !?); relative quod seris marked off; verse-final colon → . (v. 37 begins a sentence)
    **Apply:** `1Cor.15.36` la: `dēmēns: tū` → `dēmēns, tū,`
    **Apply:** `1Cor.15.36` la: `sit:` → `sit.`

222. **15:58** (para) edge: \p for the closing exhortation (Proinde); NRSVue breaks here
    **Apply:** `1Cor.15.58` la: `\v 58` → `\p \v 58`

223. **16:15** (punct) edge: the scītis-clause interrupts the exhortation, whose content is the ut-clause of 16:16: set in parentheses (as at 14:10) instead of the colon; verse-final colon → , (16:16 cannot begin a sentence)
    **Apply:** `1Cor.16.15` la: `frātrēs: scītis` → `frātrēs (scītis`
    **Apply:** `1Cor.16.15` la: `sānctīs:` → `sānctīs),`

224. **16:16** (punct) edge: Ut → ut, the ut-clause completes Cohortor (15:15); no commas before et and -que joining the datives of pāreātis
    **Apply:** `1Cor.16.16` la: `Ut` → `ut`
    **Apply:** `1Cor.16.16` la: `tālibus,` → `tālibus`
    **Apply:** `1Cor.16.16` la: `adjuvantī,` → `adjuvantī`

225. **16:17** (punct) no comma in an et … et list; edge: verse-final colon → , since 16:18 Quippe quī continues the quod-clause
    **Apply:** `1Cor.16.17` la: `Fortūnātī,` → `Fortūnātī`
    **Apply:** `1Cor.16.17` la: `supplēvērunt:` → `supplēvērunt,`

226. **16:18** (punct) edge: Quippe → quippe, continuing 16:17
    **Apply:** `1Cor.16.18` la: `Quippe` → `quippe`
