# Acts: the final audit's changes

Built by `python -m pipeline audit Acts --proposals` from the readers' verses (`data/review/audit/Acts/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **8:34** (slip) S: ipsō nē → ipsōne, the enclitic -ne of -ne … an (nē makes no sense here); lower dē after ? is the alternative
    **Apply:** `Acts.8.34` la: `ipsō nē,` → `ipsōne,`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **10:13** (form, punct) imperative mactā (as 11:7; Gaffiot mactō, āre); vocative Petre marked off
    **Apply:** `Acts.10.13` la: `“Age` → `“Age,`
    **Apply:** `Acts.10.13` la: `macta` → `mactā`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:2** (punct) verse-final colon → . (v.3 Quibus begins a sentence)
    **Apply:** `Acts.1.2` la: `est:` → `est.`

4. **1:8** (punct) no comma in an et … et list
    **Apply:** `Acts.1.8` la: `Hierosolymæ,` → `Hierosolymæ`

5. **1:10** (punct) no comma after a conjunction that an ablative absolute follows
    **Apply:** `Acts.1.10` la: `dum,` → `dum`

6. **1:14** (punct) no comma before et joining words that share a verb
    **Apply:** `Acts.1.14` la: `fēminīs,` → `fēminīs`

7. **1:16** (punct) verse-final colon → . (v.17 Quī Jūdās begins a sentence)
    **Apply:** `Acts.1.16` la: `comprehendērunt:` → `comprehendērunt.`

8. **1:18** (punct) verse-final colon → . (v.19 Id quod begins a sentence); note kept
    **Apply:** `Acts.1.18` la: `vīscera:` → `vīscera.`

9. **1:26** (punct) colon (not speech/explanation) → ; consequence
    **Apply:** `Acts.1.26` la: `jēcērunt:` → `jēcērunt;`

10. **2:2** (punct) verse-final colon → . (v.3 Iīsque begins a sentence)
    **Apply:** `Acts.2.2` la: `sedēbant:` → `sedēbant.`

11. **2:3** (punct) verse-final colon → . (v.4 Replētīque begins a sentence)
    **Apply:** `Acts.2.3` la: `īnsēdit:` → `īnsēdit.`

12. **2:13** (punct) no comma before an accusative and infinitive
    **Apply:** `Acts.2.13` la: `dīcēbant,` → `dīcēbant`

13. **2:15** (punct) comma before sed (v.16) after the parenthesis
    **Apply:** `Acts.2.15` la: `tertia)` → `tertia),`

14. **2:17** (punct) colon → ; (clauses joined); verse-final colon → . (v.18 Quīn begins a sentence)
    **Apply:** `Acts.2.17` la: `fīliæ:\qt*` → `fīliæ;\qt*`
    **Apply:** `Acts.2.17` la: `somniābunt:\qt*` → `somniābunt.\qt*`

15. **2:18** (punct) verse-final colon → . (v.19 Dabōque begins a sentence)
    **Apply:** `Acts.2.18` la: `vāticinentur:\qt*` → `vāticinentur.\qt*`

16. **2:23** (punct) verse-final colon → . (v.24 Quem begins a sentence)
    **Apply:** `Acts.2.23` la: `sustulistis:` → `sustulistis.`

17. **2:28** (punct) colon → ; (two clauses joined)
    **Apply:** `Acts.2.28` la: `viās:\qt*` → `viās;\qt*`

18. **2:30** (punct) no comma before acc. + inf. (twice); verse-final ; → , (cum clause, main verb dīxit v.31)
    **Apply:** `Acts.2.30` la: `scīret,` → `scīret`
    **Apply:** `Acts.2.30` la: `prōmīsisse,` → `prōmīsisse`
    **Apply:** `Acts.2.30` la: `conlocātūrum;` → `conlocātūrum,`

19. **2:31** (punct) no comma before an accusative and infinitive
    **Apply:** `Acts.2.31` la: `dīxit,` → `dīxit`

20. **2:33** (punct) participle phrases marked off both sides
    **Apply:** `Acts.2.33` la: `Is` → `Is,`

21. **2:37** (punct) participle phrase marked off both sides
    **Apply:** `Acts.2.37` la: `illī` → `illī,`

22. **2:39** (punct) no comma before et joining words that share a verb
    **Apply:** `Acts.2.39` la: `prōmissiō,` → `prōmissiō`
    **Apply:** `Acts.2.39` la: `nātōs,` → `nātōs`

23. **2:41** (punct) ablative absolute marked off both sides
    **Apply:** `Acts.2.41` la: `illī` → `illī,`

24. **2:45** (punct) verse-final colon → . (v.46 Ac cotīdiē begins a sentence)
    **Apply:** `Acts.2.45` la: `dispertiēbant:` → `dispertiēbant.`

25. **3:1** (punct) verse-final colon → . (v.2 Et quīdam begins a sentence)
    **Apply:** `Acts.3.1` la: `nōnam:` → `nōnam.`

26. **3:3** (punct) participle phrase marked off both sides
    **Apply:** `Acts.3.3` la: `Is` → `Is,`

27. **3:4** (punct) participle with words of its own marked off
    **Apply:** `Acts.3.4` la: `intuitus` → `intuitus,`

28. **3:5** (punct) participle phrase marked off both sides
    **Apply:** `Acts.3.5` la: `ille` → `ille,`

29. **3:6** (punct) colon before sed (contrast) → ;
    **Apply:** `Acts.3.6` la: `est:` → `est;`

30. **3:7** (punct) ablative absolute marked off both sides
    **Apply:** `Acts.3.7` la: `ille` → `ille,`

31. **3:9** (punct) no comma before -que joining words that share a verb
    **Apply:** `Acts.3.9` la: `ingredientem,` → `ingredientem`

32. **3:13** (punct) no comma in an et … et list
    **Apply:** `Acts.3.13` la: `Abrāhāmī,` → `Abrāhāmī`
    **Apply:** `Acts.3.13` la: `Isaacī,` → `Isaacī`

33. **3:15** (punct) colon (not speech/explanation) → . with capital (new action); verse-final colon → . (v.16 Cujusque begins a sentence)
    **Apply:** `Acts.3.15` la: `occīdistis: quem` → `occīdistis. Quem`
    **Apply:** `Acts.3.15` la: `sumus:` → `sumus.`

34. **3:17** (punct) no comma before acc. + inf.; verse-final colon → . (v.18 Sed Deus begins a sentence)
    **Apply:** `Acts.3.17` la: `sciō,` → `sciō`
    **Apply:** `Acts.3.17` la: `magistrātūs:` → `magistrātūs.`

35. **3:19** (punct) verse-final colon → , (v.20 dum clause continues the sentence)
    **Apply:** `Acts.3.19` la: `peccāta:` → `peccāta,`

36. **3:20** (punct) Dum → dum: a dependent clause continuing v.19; note kept
    **Apply:** `Acts.3.20` la: `Dum` → `dum`

37. **3:22** (punct) colon (not explanation) → ; two clauses joined
    **Apply:** `Acts.3.22` la: `similem:` → `similem;`

38. **3:25** (punct) no comma before an accusative and infinitive
    **Apply:** `Acts.3.25` la: `Abrāhāmō,` → `Abrāhāmō`

39. **4:1** (punct) no comma before et/ac joining subjects of one verb
    **Apply:** `Acts.4.1` la: `pontificēs,` → `pontificēs`
    **Apply:** `Acts.4.1` la: `antistes,` → `antistes`

40. **4:4** (punct) colon → ; (not speech or explanation)
    **Apply:** `Acts.4.4` la: `crēdidērunt:` → `crēdidērunt;`

41. **4:6** (punct) no commas in et … et list; verse-final colon → . (4.7 begins a sentence)
    **Apply:** `Acts.4.6` la: `pontifex,` → `pontifex`
    **Apply:** `Acts.4.6` la: `Caiāphās,` → `Caiāphās`
    **Apply:** `Acts.4.6` la: `Jōhannēs,` → `Jōhannēs`
    **Apply:** `Acts.4.6` la: `Alexander,` → `Alexander`
    **Apply:** `Acts.4.6` la: `pontificiō:` → `pontificiō.`

42. **4:7** (punct) no comma before aut joining words of one verb
    **Apply:** `Acts.4.7` la: `potestāte,` → `potestāte`

43. **4:8** (punct) participle phrase marked off both sides; no comma before et joining the vocatives
    **Apply:** `Acts.4.8` la: `Petrus` → `Petrus,`
    **Apply:** `Acts.4.8` la: `populī,` → `populī`

44. **4:9** (punct) verse-final colon → , : the sī clause's apodosis is 4.10
    **Apply:** `Acts.4.9` la: `sit:` → `sit,`

45. **4:10** (punct) Hoc → hoc, continuing 4.9's sentence
    **Apply:** `Acts.4.10` la: `Hoc` → `hoc`

46. **4:11** (punct) verse-final colon → . (4.12 begins a sentence)
    **Apply:** `Acts.4.11` la: `angulī’\qt*:` → `angulī’\qt*.`

47. **4:13** (punct) participle phrases marked off as one; no comma before et joining them, none between acc.+inf. and its verb
    **Apply:** `Acts.4.13` la: `illī` → `illī,`
    **Apply:** `Acts.4.13` la: `spectantēs,` → `spectantēs`
    **Apply:** `Acts.4.13` la: `esse,` → `esse`

48. **4:14** (punct) relative clause quī cūrātus fuerat marked off both sides
    **Apply:** `Acts.4.14` la: `eum` → `eum,`

49. **4:18** (punct) ablative absolute marked off (none after Itaque)
    **Apply:** `Acts.4.18` la: `ēvocātīs` → `ēvocātīs,`

50. **4:19** (punct) no comma before the infinitive, none before comparative quam
    **Apply:** `Acts.4.19` la: `sit,` → `sit`
    **Apply:** `Acts.4.19` la: `potius,` → `potius`

51. **4:20** (punct) no comma in et … et
    **Apply:** `Acts.4.20` la: `vīdimus,` → `vīdimus`

52. **4:21** (punct) bare participle: no comma between subject and verb
    **Apply:** `Acts.4.21` la: `interminātī,` → `interminātī`

53. **4:23** (punct) bare participle: no comma before the verb; colon → , (two verbs, one subject)
    **Apply:** `Acts.4.23` la: `dīmīsī,` → `dīmīsī`
    **Apply:** `Acts.4.23` la: `contulērunt:` → `contulērunt,`

54. **4:24** (punct) no commas in et … et list
    **Apply:** `Acts.4.24` la: `cælum,` → `cælum`
    **Apply:** `Acts.4.24` la: `terram,` → `terram`

55. **4:25** (punct) capital after ? (a second question, not an alternative)
    **Apply:** `Acts.4.25` la: `populī` → `Populī`

56. **4:29** (punct) no comma before the infinitive phrase
    **Apply:** `Acts.4.29` la: `dā,` → `dā`
    **Apply:** `Acts.4.29` la: `lībertāte,` → `lībertāte`

57. **4:31** (punct) colon → ;
    **Apply:** `Acts.4.31` la: `congregātī:` → `congregātī;`

58. **4:32** (punct) no comma before -que joining subjects; colon → ;
    **Apply:** `Acts.4.32` la: `mēns,` → `mēns`
    **Apply:** `Acts.4.32` la: `animus:` → `animus;`

59. **5:1** (punct) verse-final colon → . (5.2 begins a sentence)
    **Apply:** `Acts.5.1` la: `vēndidit:` → `vēndidit.`

60. **5:2** (punct) no comma after a conjunction an ablative absolute follows
    **Apply:** `Acts.5.2` la: `Et,` → `Et`

61. **5:5** (punct) colon → . (new subject)
    **Apply:** `Acts.5.5` la: `est: quæ` → `est. Quæ`

62. **5:7** (punct, para) new time and person (Sapphira); NRSVue breaks; verse-final colon → .
    **Apply:** `Acts.5.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Acts.5.7` la: `est:` → `est.`

63. **5:9** (punct) no comma before acc.+inf.; relative clause marked off both sides
    **Apply:** `Acts.5.9` la: `Scītō, eōrum` → `Scītō eōrum,`

64. **5:10** (punct) participle phrase marked off as one; no comma before -que joining the participles
    **Apply:** `Acts.5.10` la: `adulēscentēs ingressī,` → `adulēscentēs, ingressī`

65. **5:11** (punct) no comma before et joining objects of one verb
    **Apply:** `Acts.5.11` la: `ecclēsiam,` → `ecclēsiam`

66. **5:16** (punct) no comma before et joining objects
    **Apply:** `Acts.5.16` la: `ægrōtōs,` → `ægrōtōs`

67. **5:17** (punct) no comma before et joining subjects
    **Apply:** `Acts.5.17` la: `pontifex,` → `pontifex`

68. **5:19** (punct) ablative absolute marked off (none after et)
    **Apply:** `Acts.5.19` la: `iīs` → `iīs,`

69. **5:21** (punct) participle phrase marked off; colon → , (two verbs, one subject); no comma after et before the ablative absolute
    **Apply:** `Acts.5.21` la: `illī` → `illī,`
    **Apply:** `Acts.5.21` la: `adfuērunt: et,` → `adfuērunt, et`

70. **5:22** (punct) verse-final colon → . (5.23 has its own verb)
    **Apply:** `Acts.5.22` la: `sunt:` → `sunt.`

71. **5:23** (punct) no comma between acc.+inf. and its verb; colon → ; before sed
    **Apply:** `Acts.5.23` la: `comperiisse,` → `comperiisse`
    **Apply:** `Acts.5.23` la: `adstantēs:` → `adstantēs;`

72. **5:24** (punct) no comma before et/ac joining subjects, none between subject and verb
    **Apply:** `Acts.5.24` la: `sacerdōs,` → `sacerdōs`
    **Apply:** `Acts.5.24` la: `antistes,` → `antistes`
    **Apply:** `Acts.5.24` la: `pontificēs,` → `pontificēs`

73. **5:25** (punct) no comma before acc.+inf.
    **Apply:** `Acts.5.25` la: `nūntiāvit,` → `nūntiāvit`

74. **5:29** (punct) no comma before comparative quam
    **Apply:** `Acts.5.29` la: `est,` → `est`

75. **5:31** (punct) no comma before -que joining objects
    **Apply:** `Acts.5.31` la: `corrēctiōnem,` → `corrēctiōnem`

76. **5:32** (punct) no comma before -que joining subjects of one verb
    **Apply:** `Acts.5.32` la: `rērum,` → `rērum`

77. **5:36** (punct) quotquot clause marked off both sides
    **Apply:** `Acts.5.36` la: `et quotquot` → `et, quotquot`

78. **5:38** (punct) verse-final colon → ; (contrast with 5.39 sīn)
    **Apply:** `Acts.5.38` la: `abolēbitur:` → `abolēbitur;`

79. **5:39** (punct) Sīn → sīn after 5.38's ;
    **Apply:** `Acts.5.39` la: `Sīn` → `sīn`

80. **5:41** (punct) verse-final colon → . (5.42 begins a sentence)
    **Apply:** `Acts.5.41` la: `ignōminiā:` → `ignōminiā.`

81. **5:42** (punct) no commas in et … et, none before et joining infinitives, none between the infinitives and their verb
    **Apply:** `Acts.5.42` la: `fānō,` → `fānō`
    **Apply:** `Acts.5.42` la: `parietēs, docēre,` → `parietēs docēre`
    **Apply:** `Acts.5.42` la: `nūntiāre,` → `nūntiāre`

82. **6:2** (punct) no comma before acc.+inf.
    **Apply:** `Acts.6.2` la: `placet,` → `placet`

83. **6:3** (punct) verse-final colon → . (6.4 begins a sentence)
    **Apply:** `Acts.6.3` la: `mandābimus:` → `mandābimus.`

84. **6:5** (punct) colon → ; (consequence); no commas in et … et list
    **Apply:** `Acts.6.5` la: `multitūdinī:` → `multitūdinī;`
    **Apply:** `Acts.6.5` la: `Philippum,` → `Philippum`
    **Apply:** `Acts.6.5` la: `Prochorum,` → `Prochorum`
    **Apply:** `Acts.6.5` la: `Nīcānorem,` → `Nīcānorem`
    **Apply:** `Acts.6.5` la: `Tīmōnem,` → `Tīmōnem`
    **Apply:** `Acts.6.5` la: `Parmenam,` → `Parmenam`

85. **6:6** (punct) bare participle: no comma between subject and verb
    **Apply:** `Acts.6.6` la: `comprecātī,` → `comprecātī`

86. **6:8** (punct) adjective phrase with words of its own marked off both sides
    **Apply:** `Acts.6.8` la: `vērō` → `vērō,`

87. **6:9** (punct) no commas in the et … et / -que list
    **Apply:** `Acts.6.9` la: `Cȳrēnēnsium,` → `Cȳrēnēnsium`
    **Apply:** `Acts.6.9` la: `Alexandrīnōrum, Cilicumque,` → `Alexandrīnōrum Cilicumque`

88. **6:10** (punct) Nōn → nōn: main clause of 6.9's cum clause
    **Apply:** `Acts.6.10` la: `Nōn` → `nōn`

89. **6:11** (punct) no commas round dēque joining phrases; verse-final colon → . (reported speech, 6.12 begins a sentence)
    **Apply:** `Acts.6.11` la: `Mōse,` → `Mōse`
    **Apply:** `Acts.6.11` la: `Deō,` → `Deō`
    **Apply:** `Acts.6.11` la: `dīcerent:` → `dīcerent.`

90. **6:12** (punct) no comma before atque joining objects
    **Apply:** `Acts.6.12` la: `senātōrēs,` → `senātōrēs`

91. **6:13** (punct) no comma before -que joining phrases of one verb
    **Apply:** `Acts.6.13` la: `locum,` → `locum`

92. **6:14** (punct) no comma before acc.+inf.
    **Apply:** `Acts.6.14` la: `dīcere,` → `dīcere`

93. **7:4** (punct) participle phrase marked off; verse-final colon → . (v5 opens with connective In quā)
    **Apply:** `Acts.7.4` la: `ille` → `ille,`
    **Apply:** `Acts.7.4` la: `incolitis:` → `incolitis.`

94. **7:5** (punct) colon → ; (contrast, et tamen)
    **Apply:** `Acts.7.5` la: `pedis:` → `pedis;`

95. **7:12** (punct) participle phrase marked off, no comma before acc.+inf.; verse-final colon → . (v13 Estque begins a sentence)
    **Apply:** `Acts.7.12` la: `Jācōbus audiēns,` → `Jācōbus, audiēns`
    **Apply:** `Acts.7.12` la: `mīsit:` → `mīsit.`

96. **7:14** (punct) no comma before et joining objects of one verb
    **Apply:** `Acts.7.14` la: `Jācōbum,` → `Jācōbum`

97. **7:18** (punct) dōnec clause depends on v17: lower case
    **Apply:** `Acts.7.18` la: `Dōnec` → `dōnec`

98. **7:20** (punct) verse-final colon → . (v21 opens with connective Quem)
    **Apply:** `Acts.7.20` la: `acceptus:` → `acceptus.`

99. **7:23** (punct) no comma before the infinitive; verse-final colon → . (v24 Cumque begins a sentence)
    **Apply:** `Acts.7.23` la: `mentem,` → `mentem`
    **Apply:** `Acts.7.23` la: `vīsere:` → `vīsere.`

100. **7:24** (punct) ablative absolute marked off both sides
    **Apply:** `Acts.7.24` la: `injūriam` → `injūriam,`

101. **7:25** (punct) no comma before acc.+inf. (twice); colon → ; (contrast)
    **Apply:** `Acts.7.25` la: `autem,` → `autem`
    **Apply:** `Acts.7.25` la: `intellegere,` → `intellegere`
    **Apply:** `Acts.7.25` la: `dare:` → `dare;`

102. **7:31** (punct) comma after the ablative absolute
    **Apply:** `Acts.7.31` la: `accēdente` → `accēdente,`

103. **7:32** (punct) colon → . (new subject and action)
    **Apply:** `Acts.7.32` la: `intuērī: et` → `intuērī. Et`

104. **7:33** (punct) colon → ; before nam
    **Apply:** `Acts.7.33` la: `pedibus:` → `pedibus;`

105. **7:34** (punct) colon → ; before itaque (consequence)
    **Apply:** `Acts.7.34` la: `audīvī:` → `audīvī;`

106. **7:38** (punct) colon before a relative clause → ,
    **Apply:** `Acts.7.38` la: `nostrīs:` → `nostrīs,`

107. **7:40** (punct) colon → ; before nam
    **Apply:** `Acts.7.40` la: `antecēderent:` → `antecēderent;`

108. **7:44** (punct) verse-final colon → . (v45 opens with connective Quod)
    **Apply:** `Acts.7.44` la: `vīdisset:` → `vīdisset.`

109. **7:45** (punct) colon before the dōnec clause → ,
    **Apply:** `Acts.7.45` la: `extermināvit:` → `extermināvit,`

110. **7:55** (punct) participle phrase marked off both sides; no comma before -que joining objects of one verb
    **Apply:** `Acts.7.55` la: `autem` → `autem,`
    **Apply:** `Acts.7.55` la: `splendōrem,` → `splendōrem`

111. **7:56** (punct) dīxit continues v55's sentence: lower case; no comma before et joining objects of one verb
    **Apply:** `Acts.7.56` la: `Dīxit:` → `dīxit:`
    **Apply:** `Acts.7.56` la: `apertōs,` → `apertōs`

112. **7:60** (punct) ablative absolute marked off both sides
    **Apply:** `Acts.7.60` la: `Deinde` → `Deinde,`

113. **8:5** (punct) participle phrase marked off both sides; verse-final colon → . (v6 begins a sentence)
    **Apply:** `Acts.8.5` la: `vērō` → `vērō,`
    **Apply:** `Acts.8.5` la: `prædicābat:` → `prædicābat.`

114. **8:7** (punct) colon → ; between the clauses; no comma before et joining subjects of one verb; verse-final colon → , (v8 is a phrase, not a sentence)
    **Apply:** `Acts.8.7` la: `clāmōre:` → `clāmōre;`
    **Apply:** `Acts.8.7` la: `captī,` → `captī`
    **Apply:** `Acts.8.7` la: `claudī,` → `claudī`
    **Apply:** `Acts.8.7` la: `sunt:` → `sunt,`

115. **8:8** (punct) the ablative phrase completes v7's sentence: lower case
    **Apply:** `Acts.8.8` la: `Magnā` → `magnā`

116. **8:9** (punct) verse-final colon → . (v10 opens with connective Ā quō)
    **Apply:** `Acts.8.9` la: `dīcēns:` → `dīcēns.`

117. **8:10** (punct) no comma before acc.+inf.; verse-final colon → . (v11 Et ideō begins a sentence)
    **Apply:** `Acts.8.10` la: `dīcentēs,` → `dīcentēs`
    **Apply:** `Acts.8.10` la: `potentiam:` → `potentiam.`

118. **8:15** (punct) participle phrase marked off both sides
    **Apply:** `Acts.8.15` la: `quī` → `quī,`

119. **8:16** (punct) colon → ; (contrast)
    **Apply:** `Acts.8.16` la: `invāserat:` → `invāserat;`

120. **8:18** (punct) . → , since v19 dīcēns continues the sentence (Greek χρήματα λέγων)
    **Apply:** `Acts.8.18` la: `pecūniam.` → `pecūniam,`

121. **8:19** (punct) participle continues v18: lower case
    **Apply:** `Acts.8.19` la: `Dīcēns:` → `dīcēns:`

122. **8:21** (punct) colon → ; before nam
    **Apply:** `Acts.8.21` la: `cōnsors:` → `cōnsors;`

123. **8:23** (punct) no comma before et joining two acc.+inf. of one verb
    **Apply:** `Acts.8.23` la: `bīlem,` → `bīlem`

124. **8:25** (punct) participle phrase marked off; no comma before ac joining participles
    **Apply:** `Acts.8.25` la: `illī` → `illī,`
    **Apply:** `Acts.8.25` la: `testificātī,` → `testificātī`

125. **8:26** (punct) no comma between subject and verb
    **Apply:** `Acts.8.26` la: `angelus,` → `angelus`

126. **8:36** (punct) colon inside speech → ;
    **Apply:** `Acts.8.36` la: `aqua:` → `aqua;`

127. **8:39** (punct) colon → ;
    **Apply:** `Acts.8.39` la: `Dominī:` → `Dominī;`

128. **9:1** (punct) participle phrase marked off both sides; no comma before -que joining objects of one participle
    **Apply:** `Acts.9.1` la: `Saulus` → `Saulus,`
    **Apply:** `Acts.9.1` la: `adhūc,` → `adhūc`

129. **9:2** (punct) colon before the ut clause → ,; the sī clause closed by a comma
    **Apply:** `Acts.9.2` la: `collēgia:` → `collēgia,`
    **Apply:** `Acts.9.2` la: `invenīret` → `invenīret,`

130. **9:6** (punct) colon inside speech → ;
    **Apply:** `Acts.9.6` la: `ingredere:` → `ingredere;`

131. **9:8** (punct) ablative absolute closed by a comma (none after et); verse-final colon → . (v9 Ac per trēs diēs begins a sentence)
    **Apply:** `Acts.9.8` la: `oculīs` → `oculīs,`
    **Apply:** `Acts.9.8` la: `intrōdūxērunt:` → `intrōdūxērunt.`

132. **9:12** (punct) no comma before et joining participles
    **Apply:** `Acts.9.12` la: `ingressum,` → `ingressum`

133. **9:13** (punct) verse-final colon → . (v14 Quīn etiam begins a sentence)
    **Apply:** `Acts.9.13` la: `fēcerit:` → `fēcerit.`

134. **9:17** (punct) no comma before ac joining participle and ablative absolute; relative clause marked off both sides
    **Apply:** `Acts.9.17` la: `ingressus,` → `ingressus`
    **Apply:** `Acts.9.17` la: `is` → `is,`

135. **9:18** (punct) verse-final colon → . (v19 Ac cibō captō begins a sentence)
    **Apply:** `Acts.9.18` la: `est:` → `est.`

136. **9:20** (punct) no comma before acc.+inf.; ; → , before the ablative absolute of v21 (not a main clause); note checked: right word, formula, needed
    **Apply:** `Acts.9.20` la: `prædicābat,` → `prædicābat`
    **Apply:** `Acts.9.20` la: `Fīlium;` → `Fīlium,`

137. **9:24** (punct) ; → , : the cum clause leads into v25's main clause
    **Apply:** `Acts.9.24` la: `observārent;` → `observārent,`

138. **9:25** (punct) ablative absolute closed by a comma (none after et)
    **Apply:** `Acts.9.25` la: `sportā` → `sportā,`

139. **9:31** (punct) no commas in an et … et list; note checked: right word, formula, kept
    **Apply:** `Acts.9.31` la: `Jūdæam,` → `Jūdæam`
    **Apply:** `Acts.9.31` la: `Galilæam,` → `Galilæam`

140. **9:34** (punct) colon inside speech → ;; verse-final colon → . (v35 Eumque begins a sentence)
    **Apply:** `Acts.9.34` la: `Chrīstus:` → `Chrīstus;`
    **Apply:** `Acts.9.34` la: `surrēxit:` → `surrēxit.`

141. **9:39** (punct) no comma before et joining participles
    **Apply:** `Acts.9.39` la: `plōrantēs,` → `plōrantēs`

142. **9:40** (punct) ablative absolutes positīs genibus and vīsō Petrō closed by commas
    **Apply:** `Acts.9.40` la: `genibus` → `genibus,`
    **Apply:** `Acts.9.40` la: `Petrō` → `Petrō,`

143. **9:41** (punct) ablative absolutes marked off; colon → . (a new action)
    **Apply:** `Acts.9.41` la: `ille` → `ille,`
    **Apply:** `Acts.9.41` la: `adlevāvit: et` → `adlevāvit. Et`
    **Apply:** `Acts.9.41` la: `viduīs` → `viduīs,`

144. **10:5** (punct) no comma before the parenthesis that opens 10:6 (as 10:32 Petrus (is …)
    **Apply:** `Acts.10.5` la: `Petrum,` → `Petrum`

145. **10:6** (punct) paren flag: parenthesis inside the sentence, lower-case is (as 10:32)
    **Apply:** `Acts.10.6` la: `(Is` → `(is`

146. **10:12** (punct) 2.2 verse-final colon → . (10:13 Exstititque begins a sentence)
    **Apply:** `Acts.10.12` la: `volucrēs:` → `volucrēs.`

147. **10:14** (punct) colon before nihil enim → ;
    **Apply:** `Acts.10.14` la: `Domine:` → `Domine;`

148. **10:17** (punct) colon after the cum clause → comma; participle phrase ā Cornēliō missī marked off
    **Apply:** `Acts.10.17` la: `vīderat:` → `vīderat,`
    **Apply:** `Acts.10.17` la: `missī` → `missī,`

149. **10:20** (punct) colon before nam → ;
    **Apply:** `Acts.10.20` la: `proficīscere:` → `proficīscere;`

150. **10:21** (punct) colon between two main clauses → ;
    **Apply:** `Acts.10.21` la: `quæritis:` → `quæritis;`

151. **10:24** (punct) no comma before ac joining two nouns of one ablative absolute
    **Apply:** `Acts.10.24` la: `cognātīs,` → `cognātīs`

152. **10:28** (punct) colon before sed → ;; no comma before the acc. + inf.; verse-final colon → . (10:29 Itaque begins a sentence)
    **Apply:** `Acts.10.28` la: `aliēnigenæ:` → `aliēnigenæ;`
    **Apply:** `Acts.10.28` la: `ostendit,` → `ostendit`
    **Apply:** `Acts.10.28` la: `hominem:` → `hominem.`

153. **10:33** (punct) colon between main clauses → ;
    **Apply:** `Acts.10.33` la: `mīsī:` → `mīsī;`

154. **10:34** (punct) no comma before the acc. + inf.; verse-final colon → . (10:35 Quīn begins a sentence)
    **Apply:** `Acts.10.34` la: `comperiō,` → `comperiō`
    **Apply:** `Acts.10.34` la: `Deum:` → `Deum.`

155. **10:39** (punct) verse-final colon → . (10:40 Quem begins a sentence)
    **Apply:** `Acts.10.39` la: `fēcit:` → `fēcit.`

156. **10:42** (punct) no comma before the acc. + inf.
    **Apply:** `Acts.10.42` la: `testificēmur,` → `testificēmur`

157. **10:43** (punct) no comma before the acc. + inf.
    **Apply:** `Acts.10.43` la: `dant,` → `dant`

158. **10:44** (punct) verse-final colon → . (10:45 Suntque begins a sentence)
    **Apply:** `Acts.10.44` la: `audientēs:` → `audientēs.`

159. **11:7** (punct) vocative Petre marked off (as 10:13)
    **Apply:** `Acts.11.7` la: `‘Age` → `‘Age,`

160. **11:11** (punct) verse-final colon → . (11:12 Cum quibus begins a sentence)
    **Apply:** `Acts.11.11` la: `missī:` → `missī.`

161. **11:12** (punct) verse-final colon → . (11:13 Ac nōbīs begins a sentence)
    **Apply:** `Acts.11.12` la: `hī:` → `hī.`

162. **11:16** (punct) no comma before the acc. + inf.
    **Apply:** `Acts.11.16` la: `dīxerat,` → `dīxerat`

163. **11:17** (punct) colon after the sī clause → comma
    **Apply:** `Acts.11.17` la: `adjūnximus:` → `adjūnximus,`

164. **11:20** (punct) participle phrase marked off; verse-final colon → . (11:21 Quibus begins a sentence)
    **Apply:** `Acts.11.20` la: `quī Antiochīam` → `quī, Antiochīam`
    **Apply:** `Acts.11.20` la: `nūntiantēs:` → `nūntiantēs.`

165. **11:23** (punct) verse-final colon → comma: 11:24 utpote … plēnus has no verb and cannot begin a sentence
    **Apply:** `Acts.11.23` la: `est:` → `est,`

166. **11:24** (punct) lower case utpote, continuing 11:23's sentence
    **Apply:** `Acts.11.24` la: `Utpote` → `utpote`

167. **11:25** (punct) verse-final colon → . (11:26 Quem begins a sentence)
    **Apply:** `Acts.11.25` la: `grātiā:` → `grātiā.`

168. **11:26** (punct) colon between main clauses → ;
    **Apply:** `Acts.11.26` la: `docuērunt:` → `docuērunt;`

169. **11:28** (punct) participle phrase marked off; colon before the relative quæ → comma
    **Apply:** `Acts.11.28` la: `quī` → `quī,`
    **Apply:** `Acts.11.28` la: `adflātus` → `adflātus,`
    **Apply:** `Acts.11.28` la: `significāvit:` → `significāvit,`

170. **12:6** (punct) colon after the cum clause → comma; the main clause is 12:7 ecce adest
    **Apply:** `Acts.12.6` la: `agerent:` → `agerent,`

171. **12:7** (punct) lower case ecce, the main clause of 12:6's sentence
    **Apply:** `Acts.12.7` la: `Ecce` → `ecce`

172. **12:9** (punct) no comma between subject and verb (bare participle); colon before neque → ;
    **Apply:** `Acts.12.9` la: `ēgressus,` → `ēgressus`
    **Apply:** `Acts.12.9` la: `sequitur:` → `sequitur;`

173. **12:10** (punct) colon → . before a new action (Quā … apertā)
    **Apply:** `Acts.12.10` la: `ītur: quā` → `ītur. Quā`

174. **12:11** (punct) no comma before the acc. + inf.; none before et joining two ablatives of ēripuisse
    **Apply:** `Acts.12.11` la: `sciō,` → `sciō`
    **Apply:** `Acts.12.11` la: `manū,` → `manū`

175. **12:13** (punct) verse-final colon → . (12:14 Quæ begins a sentence)
    **Apply:** `Acts.12.13` la: `Rhodē:` → `Rhodē.`

176. **12:14** (punct) no comma between the acc. + inf. object and its verb
    **Apply:** `Acts.12.14` la: `adesse,` → `adesse`

177. **12:15** (punct) no comma before the acc. + inf.
    **Apply:** `Acts.12.15` la: `dīcēbant,` → `dīcēbant`

178. **12:17** (punct) colon → . before a new action
    **Apply:** `Acts.12.17` la: `renūntiārent: deinde` → `renūntiārent. Deinde`

179. **12:19** (punct) colon → . before a new action (the move to Caesarea)
    **Apply:** `Acts.12.19` la: `imperāvit: et` → `imperāvit. Et`

180. **12:20** (punct) colon between main clauses (new subject) → ;
    **Apply:** `Acts.12.20` la: `īnfēnsus:` → `īnfēnsus;`

181. **12:21** (punct) verse-final colon → . (12:22 Et populus begins a sentence; no speech follows)
    **Apply:** `Acts.12.21` la: `habēbat:` → `habēbat.`

182. **12:25** (punct) colon before the ablative absolute → comma
    **Apply:** `Acts.12.25` la: `rediērunt:` → `rediērunt,`

183. **13:1** (punct) detached apposition (participle phrase) marked off
    **Apply:** `Acts.13.1` la: `Manahēn` → `Manahēn,`

184. **13:3** (punct) verse-final colon → . (4 begins a sentence and a paragraph)
    **Apply:** `Acts.13.3` la: `dīmīsērunt:` → `dīmīsērunt.`

185. **13:4** (punct) participle phrase marked off
    **Apply:** `Acts.13.4` la: `iī` → `iī,`
    **Apply:** `Acts.13.4` la: `ēmissī` → `ēmissī,`

186. **13:7** (punct) verse-final colon → . (8 Sed obstābat new sentence)
    **Apply:** `Acts.13.7` la: `cōnābātur:` → `cōnābātur.`

187. **13:8** (punct) participle phrase marked off after the parenthesis (parenthesis kept)
    **Apply:** `Acts.13.8` la: `interpretārī)` → `interpretārī),`

188. **13:9** (punct) participle phrase illum intuitus marked off
    **Apply:** `Acts.13.9` la: `intuitus` → `intuitus,`

189. **13:13** (punct) no comma inside the subject; colon → ; (new subject); participle marked off
    **Apply:** `Acts.13.13` la: `autem,` → `autem`
    **Apply:** `Acts.13.13` la: `vēnērunt:` → `vēnērunt;`
    **Apply:** `Acts.13.13` la: `Jōhannēs` → `Jōhannēs,`

190. **13:14** (punct) participle phrase marked off
    **Apply:** `Acts.13.14` la: `Ipsī` → `Ipsī,`

191. **13:18** (punct) verse-final colon → . (19 Ac sublātīs new sentence)
    **Apply:** `Acts.13.18` la: `sōlitūdine:` → `sōlitūdine.`

192. **13:22** (punct) detached apposition Īsæī fīlium marked off
    **Apply:** `Acts.13.22` la: `Dāvīdem Īsæī` → `Dāvīdem, Īsæī`

193. **13:25** (punct) colon before sed → ;
    **Apply:** `Acts.13.25` la: `ille:` → `ille;`

194. **13:29** (punct) participle phrase marked off
    **Apply:** `Acts.13.29` la: `eum` → `eum,`

195. **13:30** (punct) ; → , before the relative clause in 31
    **Apply:** `Acts.13.30` la: `excitāvit;` → `excitāvit,`

196. **13:32** (punct) sentence runs on: 33 id … præstitisse is the acc+inf of nūntiāmus; . → ,
    **Apply:** `Acts.13.32` la: `Deus.` → `Deus,`

197. **13:33** (punct) Id → id (sentence from 32); colon between two clauses in the quotation → ;
    **Apply:** `Acts.13.33` la: `Id` → `id`
    **Apply:** `Acts.13.33` la: `Fīlius:` → `Fīlius;`

198. **13:38** (punct) colon → , : 39 continues the acc+inf (solvī)
    **Apply:** `Acts.13.38` la: `nūntiārī:` → `nūntiārī,`

199. **13:39** (punct) Ac → ac: second acc+inf under hoc nōtum estō, no sentence of its own
    **Apply:** `Acts.13.39` la: `Ac` → `ac`

200. **13:43** (punct) no comma before -que joining genitives; colon before relative → ,
    **Apply:** `Acts.13.43` la: `Jūdæōrum,` → `Jūdæōrum`
    **Apply:** `Acts.13.43` la: `Barnābam:` → `Barnābam,`

201. **13:45** (punct) participle phrase marked off
    **Apply:** `Acts.13.45` la: `Jūdæī` → `Jūdæī,`

202. **13:46** (punct) colon before sed → ;; no comma before acc+inf
    **Apply:** `Acts.13.46` la: `doctrīnam:` → `doctrīnam;`
    **Apply:** `Acts.13.46` la: `scītōte,` → `scītōte`

203. **13:48** (punct) comma before et: crēdidērunt has its own subject (quotquot …)
    **Apply:** `Acts.13.48` la: `doctrīnam` → `doctrīnam,`

204. **14:3** (punct) colon → , : the postquam clause has its main clause in 4 (scissa est)
    **Apply:** `Acts.14.3` la: `mīrācula:` → `mīrācula,`

205. **14:4** (punct) Scissa → scissa: main clause of the sentence begun in 3
    **Apply:** `Acts.14.4` la: `Scissa` → `scissa`

206. **14:6** (punct) no comma before atque joining two names
    **Apply:** `Acts.14.6` la: `Lystram,` → `Lystram`

207. **14:11** (punct) no comma before acc+inf
    **Apply:** `Acts.14.11` la: `dīcēbant,` → `dīcēbant`

208. **14:17** (punct) no comma before -que joining two objects of dandō
    **Apply:** `Acts.14.17` la: `pluviās,` → `pluviās`

209. **14:20** (punct) participle phrase marked off; verse-final colon → . (21 begins a paragraph)
    **Apply:** `Acts.14.20` la: `Ille` → `Ille,`
    **Apply:** `Acts.14.20` la: `discipulīs` → `discipulīs,`
    **Apply:** `Acts.14.20` la: `est:` → `est.`

210. **14:21** (punct) no commas in the et … et list; . → , : the participles of 22 belong to this sentence
    **Apply:** `Acts.14.21` la: `Lystram,` → `Lystram`
    **Apply:** `Acts.14.21` la: `Īconium,` → `Īconium`
    **Apply:** `Acts.14.21` la: `repetiērunt.` → `repetiērunt,`

211. **14:22** (punct) Cōnfirmantēs → cōnfirmantēs: no finite verb, continues 21
    **Apply:** `Acts.14.22` la: `Cōnfirmantēs` → `cōnfirmantēs`

212. **14:23** (punct) verse-final colon → . (24 Et peragrātā new sentence)
    **Apply:** `Acts.14.23` la: `commendārunt:` → `commendārunt.`

213. **14:24** (punct) verse-final colon → . (25 Ac Pergæ new sentence)
    **Apply:** `Acts.14.24` la: `vēnērunt:` → `vēnērunt.`

214. **15:1** (punct) participle phrase marked off
    **Apply:** `Acts.15.1` la: `autem` → `autem,`

215. **15:2** (punct) colon after the cum clause → ,; no commas in the et-joined datives before the infinitive
    **Apply:** `Acts.15.2` la: `contentiō:` → `contentiō,`
    **Apply:** `Acts.15.2` la: `Barnābæ,` → `Barnābæ`
    **Apply:** `Acts.15.2` la: `suīs,` → `suīs`

216. **15:3** (punct) participle phrase marked off; no comma between object and verb
    **Apply:** `Acts.15.3` la: `illī` → `illī,`
    **Apply:** `Acts.15.3` la: `frātrēs,` → `frātrēs`

217. **15:6** (punct) verse-final colon → . (7 Et magnā new sentence)
    **Apply:** `Acts.15.6` la: `convēnērunt:` → `convēnērunt.`

218. **15:8** (punct) verse-final colon → . (9 Nec new sentence)
    **Apply:** `Acts.15.8` la: `nōbīs:` → `nōbīs.`

219. **15:17** (punct) Ut → ut (purpose clause of 16); no comma before et joining two subjects of exquīrant
    **Apply:** `Acts.15.17` la: `Ut` → `ut`
    **Apply:** `Acts.15.17` la: `reliquī,\qt*` → `reliquī\qt*`

220. **15:19** (punct) no comma before acc+inf; verse-final colon → ; (contrast with 20 sed)
    **Apply:** `Acts.15.19` la: `jūdicō,` → `jūdicō`
    **Apply:** `Acts.15.19` la: `convertunt:` → `convertunt;`

221. **15:20** (punct) Sed → sed after ;; no commas in the et … et list
    **Apply:** `Acts.15.20` la: `Sed` → `sed`
    **Apply:** `Acts.15.20` la: `abstineant,` → `abstineant`
    **Apply:** `Acts.15.20` la: `stuprō,` → `stuprō`
    **Apply:** `Acts.15.20` la: `suffōcātīs,` → `suffōcātīs`

222. **15:22** (punct) cognōmine Barsabam marked off as in 13:1 (Simōn, cognōmine Niger, et)
    **Apply:** `Acts.15.22` la: `Jūdam` → `Jūdam,`

223. **15:24** (punct) participle phrase marked off; verse-final colon → , (main clause of quandoquidem is 25)
    **Apply:** `Acts.15.24` la: `quīdam` → `quīdam,`
    **Apply:** `Acts.15.24` la: `mandāverimus:` → `mandāverimus,`

224. **15:25** (punct) Vīsum → vīsum (main clause of 24); participle phrase marked off; ; → , before the relative clause in 26
    **Apply:** `Acts.15.25` la: `Vīsum` → `vīsum`
    **Apply:** `Acts.15.25` la: `nōbīs` → `nōbīs,`
    **Apply:** `Acts.15.25` la: `Paulō;` → `Paulō,`

225. **15:28** (punct) no comma before et joining datives or before the infinitive; none before comparative quam; colon before the list kept
    **Apply:** `Acts.15.28` la: `Spīrituī,` → `Spīrituī`
    **Apply:** `Acts.15.28` la: `nōbīs,` → `nōbīs`
    **Apply:** `Acts.15.28` la: `impōnere,` → `impōnere`

226. **15:29** (punct) no commas in the et … et list; colon → ; (a new main clause, rēctē faciētis)
    **Apply:** `Acts.15.29` la: `victimīs,` → `victimīs`
    **Apply:** `Acts.15.29` la: `sanguine,` → `sanguine`
    **Apply:** `Acts.15.29` la: `suffōcātō,` → `suffōcātō`
    **Apply:** `Acts.15.29` la: `stuprō:` → `stuprō;`

227. **15:30** (punct) colon → , (two verbs, one subject)
    **Apply:** `Acts.15.30` la: `Antiochīam:` → `Antiochīam,`

228. **15:31** (punct) verse-final colon → . (32 Et Jūdās new sentence)
    **Apply:** `Acts.15.31` la: `sunt:` → `sunt.`

229. **15:32** (punct) no commas inside the relative clause (subject, predicate, verb)
    **Apply:** `Acts.15.32` la: `quī,` → `quī`
    **Apply:** `Acts.15.32` la: `vātēs,` → `vātēs`

230. **15:38** (punct) no comma before acc+inf
    **Apply:** `Acts.15.38` la: `cēnsēbat,` → `cēnsēbat`

231. **15:39** (punct) ; → , : both verbs depend on ita ut (never ; inside a dependent clause)
    **Apply:** `Acts.15.39` la: `sint;` → `sint,`

232. **15:40** (punct) verse-final colon → , : 41 Syriamque … obiit continues the sentence
    **Apply:** `Acts.15.40` la: `frātribus:` → `frātribus,`

233. **16:2** (punct) no comma before -que joining two genitives
    **Apply:** `Acts.16.2` la: `Lystrēnsium,` → `Lystrēnsium`

234. **16:3** (punct) colon → ; (no speech/explanation); no comma before acc. + inf.
    **Apply:** `Acts.16.3` la: `proficīscī:` → `proficīscī;`
    **Apply:** `Acts.16.3` la: `omnēs,` → `omnēs`

235. **16:7** (punct) colon → ; before sed (contrast); note checked, accurate
    **Apply:** `Acts.16.7` la: `facere:` → `facere;`

236. **16:8** (punct) verse-final colon → . (16:9 begins a sentence)
    **Apply:** `Acts.16.8` la: `Trōadem:` → `Trōadem.`

237. **16:10** (punct) no comma before acc. + inf.
    **Apply:** `Acts.16.10` la: `adfirmantēs,` → `adfirmantēs`

238. **16:12** (punct) verse-final colon → , (participle phrase runs into exiimus 16:13)
    **Apply:** `Acts.16.12` la: `agentēs:` → `agentēs,`

239. **16:13** (punct) colon → ;
    **Apply:** `Acts.16.13` la: `supplicātiō:` → `supplicātiō;`

240. **16:14** (punct) colon → ;
    **Apply:** `Acts.16.14` la: `audīvit:` → `audīvit;`

241. **16:15** (punct) colon → ;
    **Apply:** `Acts.16.15` la: `dīverterēmus:` → `dīverterēmus;`

242. **16:16** (punct) no comma after ut before ablative absolute
    **Apply:** `Acts.16.16` la: `ut,` → `ut`

243. **16:17** (punct) participle phrase marked off both sides
    **Apply:** `Acts.16.17` la: `Ea` → `Ea,`

244. **16:18** (punct) participle phrase marked off; colon after the speech → . (new subject and action)
    **Apply:** `Acts.16.18` la: `Paulus` → `Paulus,`
    **Apply:** `Acts.16.18` la: `migrēs”: atque` → `migrēs.” Atque`

245. **16:22** (punct) verse-final colon → . (16:23 Multīsque begins a sentence)
    **Apply:** `Acts.16.22` la: `verberārī:` → `verberārī.`

246. **16:26** (punct) no comma after et before ablative absolute
    **Apply:** `Acts.16.26` la: `et,` → `et`

247. **16:27** (punct) no comma before et joining two participles of one subject
    **Apply:** `Acts.16.27` la: `carceris,` → `carceris`

248. **16:31** (punct) no comma before -que joining two subjects of one verb
    **Apply:** `Acts.16.31` la: `tū,` → `tū`

249. **16:32** (punct) no comma before et joining two datives of one verb
    **Apply:** `Acts.16.32` la: `sunt,` → `sunt`

250. **16:33** (punct) colon → ;
    **Apply:** `Acts.16.33` la: `abluit:` → `abluit;`

251. **16:34** (punct) comma inside the ablative absolute removed
    **Apply:** `Acts.16.34` la: `iīs,` → `iīs`

252. **16:37** (punct) colon → ; (contrast, not explanation)
    **Apply:** `Acts.16.37` la: `ita:` → `ita;`

253. **16:38** (punct) verse-final colon → , (dum clause closed; 16:39 īvērunt continues the sentence)
    **Apply:** `Acts.16.38` la: `audiunt:` → `audiunt,`

254. **16:40** (punct) participle phrase marked off; no comma after et before ablative absolute
    **Apply:** `Acts.16.40` la: `Illī` → `Illī,`
    **Apply:** `Acts.16.40` la: `et,` → `et`

255. **17:3** (punct) no comma before ac joining two infinitives; colon → ; between the two indirect clauses
    **Apply:** `Acts.17.3` la: `adficī,` → `adficī`
    **Apply:** `Acts.17.3` la: `oportuerit:` → `oportuerit;`

256. **17:4** (punct) no comma before et joining two subjects of one verb
    **Apply:** `Acts.17.4` la: `multitūdō,` → `multitūdō`

257. **17:5** (punct) colon → ;; verse-final colon → . (17:6 Iīsque begins a sentence)
    **Apply:** `Acts.17.5` la: `perturbāre:` → `perturbāre;`
    **Apply:** `Acts.17.5` la: `cōnārī:` → `cōnārī.`

258. **17:6** (punct) no comma before acc. + inf.
    **Apply:** `Acts.17.6` la: `clāmantēs,` → `clāmantēs`

259. **17:7** (punct) colon → ;
    **Apply:** `Acts.17.7` la: `esse:` → `esse;`

260. **17:12** (punct) no comma before et joining two genitives
    **Apply:** `Acts.17.12` la: `honestārum,` → `honestārum`

261. **17:13** (punct) no comma before acc. + inf.
    **Apply:** `Acts.17.13` la: `Jūdæī,` → `Jūdæī`

262. **17:14** (punct) colon → ;
    **Apply:** `Acts.17.14` la: `cōnferret:` → `cōnferret;`

263. **17:15** (punct) colon → ;
    **Apply:** `Acts.17.15` la: `dūxērunt:` → `dūxērunt;`

264. **17:18** (punct) verse-final colon → . (17:19 Eumque begins a sentence)
    **Apply:** `Acts.17.18` la: `nūntiābat:` → `nūntiābat.`

265. **17:19** (punct) no comma before et joining two participles of one object
    **Apply:** `Acts.17.19` la: `prehēnsum,` → `prehēnsum`

266. **17:20** (punct) colon → ; (consequence)
    **Apply:** `Acts.17.20` la: `adfers:` → `adfers;`

267. **17:21** (punct) no comma before comparative quam
    **Apply:** `Acts.17.21` la: `idōneī,` → `idōneī`

268. **17:22** (punct) participle phrase marked off both sides
    **Apply:** `Acts.17.22` la: `vērō` → `vērō,`

269. **17:24** (punct) no comma before et joining two objects of one verb
    **Apply:** `Acts.17.24` la: `mundum,` → `mundum`

270. **17:29** (punct) no comma before acc. + inf. or before aut joining datives
    **Apply:** `Acts.17.29` la: `exīstimāre,` → `exīstimāre`
    **Apply:** `Acts.17.29` la: `argentō,` → `argentō`

271. **17:31** (punct) colon → ;
    **Apply:** `Acts.17.31` la: `dēcrēvit:` → `dēcrēvit;`

272. **17:32** (para,punct) para: the speech ends and the hearers respond (NRSVue breaks); no comma before acc. + inf.
    **Apply:** `Acts.17.32` la: `\v 32` → `\p \v 32`
    **Apply:** `Acts.17.32` la: `dīcere,` → `dīcere`

273. **17:34** (punct) no comma before the first et of the list
    **Apply:** `Acts.17.34` la: `Arēopagīta,` → `Arēopagīta`

274. **18:1** (punct) no comma between subject and verb; verse-final colon → . (18:2 Et begins a sentence)
    **Apply:** `Acts.18.1` la: `Paulus,` → `Paulus`
    **Apply:** `Acts.18.1` la: `vēnit:` → `vēnit.`

275. **18:3** (punct) colons → ;; quia clause marked off both sides
    **Apply:** `Acts.18.3` la: `eōs: et` → `eōs; et,`
    **Apply:** `Acts.18.3` la: `operābātur:` → `operābātur;`

276. **18:6** (punct) ablative absolute marked off; colon → ;
    **Apply:** `Acts.18.6` la: `ille` → `ille,`
    **Apply:** `Acts.18.6` la: `luētis:` → `luētis;`

277. **18:8** (punct) colon → ;
    **Apply:** `Acts.18.8` la: `familiā:` → `familiā;`

278. **18:9** (punct) verse-final colon → . (18:10 Nam begins a sentence)
    **Apply:** `Acts.18.9` la: `tacētō:` → `tacētō.`

279. **18:10** (punct) colon → ;
    **Apply:** `Acts.18.10` la: `grātiā:` → `grātiā;`

280. **18:14** (punct) verse-final colon → . (18:15 Sed begins a sentence)
    **Apply:** `Acts.18.14` la: `ferrem:` → `ferrem.`

281. **18:15** (punct) no commas in the et … et list; colon → , closing the sī clause; colon → ;
    **Apply:** `Acts.18.15` la: `sermōne,` → `sermōne`
    **Apply:** `Acts.18.15` la: `nōminibus,` → `nōminibus`
    **Apply:** `Acts.18.15` la: `est:` → `est,`
    **Apply:** `Acts.18.15` la: `vīderitis:` → `vīderitis;`

282. **18:18** (punct) ablative absolutes marked off both sides; colon → ;
    **Apply:** `Acts.18.18` la: `autem` → `autem,`
    **Apply:** `Acts.18.18` la: `Cenchreīs:` → `Cenchreīs;`

283. **18:19** (punct) no comma after et before ablative absolute
    **Apply:** `Acts.18.19` la: `et,` → `et`

284. **18:20** (punct) ablative absolute closed by a comma; verse-final colon → . (18:21 Sed begins a sentence)
    **Apply:** `Acts.18.20` la: `rogantibus` → `rogantibus,`
    **Apply:** `Acts.18.20` la: `concessit:` → `concessit.`

285. **18:21** (punct) colon → ; before sed
    **Apply:** `Acts.18.21` la: `fēstum:` → `fēstum;`

286. **18:22** (punct) no comma after Et before ablative absolute, none before ac joining the two
    **Apply:** `Acts.18.22` la: `Et,` → `Et`
    **Apply:** `Acts.18.22` la: `exscēnsū,` → `exscēnsū`

287. **18:23** (punct) no comma before et joining two objects
    **Apply:** `Acts.18.23` la: `agrum,` → `agrum`

288. **18:28** (punct) no comma before acc. + inf.
    **Apply:** `Acts.18.28` la: `litterās,` → `litterās`

289. **19:1** (punct) dum clause marked off both sides
    **Apply:** `Acts.19.1` la: `Intereā` → `Intereā,`

290. **19:8** (punct) participle phrase marked off
    **Apply:** `Acts.19.8` la: `Ille` → `Ille,`

291. **19:9** (punct) colon after the quoniam clause → comma before its main clause; participle phrase marked off
    **Apply:** `Acts.19.9` la: `maledīcēbant: ille` → `maledīcēbant, ille,`

292. **19:12** (punct) no comma before aut joining two subjects
    **Apply:** `Acts.19.12` la: `sūdāria,` → `sūdāria`

293. **19:15** (punct) colon → ; before sed (contrast)
    **Apply:** `Acts.19.15` la: `nōvī:` → `nōvī;`

294. **19:19** (punct) colon → . before the relative connective; verse-final colon → . (19:20 begins a sentence)
    **Apply:** `Acts.19.19` la: `cremābant: quōrum` → `cremābant. Quōrum`
    **Apply:** `Acts.19.19` la: `mīllia:` → `mīllia.`

295. **19:25** (punct) no comma before the accusative and infinitive
    **Apply:** `Acts.19.25` la: `scītis,` → `scītis`

296. **19:27** (punct) colon → ; before vel potius
    **Apply:** `Acts.19.27` la: `habeātur:` → `habeātur;`

297. **19:35** (punct) no comma before the accusative and infinitive; none before et joining two genitives
    **Apply:** `Acts.19.35` la: `nesciat,` → `nesciat`
    **Apply:** `Acts.19.35` la: `Dīānæ,` → `Dīānæ`

298. **19:36** (punct) no comma before et joining infinitives under decet
    **Apply:** `Acts.19.36` la: `esse,` → `esse`

299. **19:38** (punct) no comma inside the subject before et; colon → ; (consequence)
    **Apply:** `Acts.19.38` la: `Dēmētrius,` → `Dēmētrius`
    **Apply:** `Acts.19.38` la: `prōcōnsulēs:` → `prōcōnsulēs;`

300. **20:4** (punct) colon → ; between the list's groups
    **Apply:** `Acts.20.4` la: `Tīmotheus:` → `Tīmotheus;`

301. **20:8** (punct) verse-final colon → comma: the cum clause's main clause is in 20:9
    **Apply:** `Acts.20.8` la: `fūnālia:` → `fūnālia,`

302. **20:9** (punct) continues 20:8's sentence (lower case); participle phrase somnō dēturbātus closed
    **Apply:** `Acts.20.9` la: `Quīdam` → `quīdam`
    **Apply:** `Acts.20.9` la: `dēturbātus` → `dēturbātus,`

303. **20:10** (punct) colon → ; before nam
    **Apply:** `Acts.20.10` la: `tumultuārī:` → `tumultuārī;`

304. **20:13** (punct) participle phrase marked off
    **Apply:** `Acts.20.13` la: `Nōs` → `Nōs,`

305. **20:15** (punct) colon → ;
    **Apply:** `Acts.20.15` la: `appulimus:` → `appulimus;`

306. **20:16** (punct) no comma before the infinitive; colon → ; (enim clause)
    **Apply:** `Acts.20.16` la: `Paulus,` → `Paulus`
    **Apply:** `Acts.20.16` la: `Asiā:` → `Asiā;`

307. **20:17** (punct) verse-final colon → . (20:18 begins a sentence)
    **Apply:** `Acts.20.17` la: `ecclēsiæ:` → `ecclēsiæ.`

308. **20:19** (punct) verse-final colon → comma: 20:20 ut (= how) continues the indirect question begun by quōmodo
    **Apply:** `Acts.20.19` la: `contigērunt:` → `contigērunt,`

309. **20:20** (punct) ut continues the sentence (lower case); verse-final colon → comma: 20:21's participle continues
    **Apply:** `Acts.20.20` la: `Ut` → `ut`
    **Apply:** `Acts.20.20` la: `parietēs:` → `parietēs,`

310. **20:21** (punct) continues the sentence (lower case); no comma after ut before the ablative absolute
    **Apply:** `Acts.20.21` la: `Et` → `et`
    **Apply:** `Acts.20.21` la: `ut,` → `ut`

311. **20:22** (punct) participle phrase marked off; verse-final colon → comma: 20:23 nisi quod continues
    **Apply:** `Acts.20.22` la: `ego` → `ego,`
    **Apply:** `Acts.20.22` la: `ignōrāns:` → `ignōrāns,`

312. **20:23** (punct) continues 20:22 (lower case); no comma before the accusative and infinitive
    **Apply:** `Acts.20.23` la: `Nisi` → `nisi`
    **Apply:** `Acts.20.23` la: `monet,` → `monet`

313. **20:24** (punct) no comma before et joining two objects of absolvam
    **Apply:** `Acts.20.24` la: `lætitiā],` → `lætitiā]`

314. **20:26** (punct) no comma before the accusative and infinitive
    **Apply:** `Acts.20.26` la: `diē,` → `diē`

315. **20:27** (punct) no comma before the infinitive
    **Apply:** `Acts.20.27` la: `parsī,` → `parsī`

316. **20:28** (punct) no comma in an et … et pair
    **Apply:** `Acts.20.28` la: `vōbīs,` → `vōbīs`

317. **20:29** (punct) no comma before the infinitive fore; verse-final colon → ; (20:30 utque continues fore)
    **Apply:** `Acts.20.29` la: `habeō,` → `habeō`
    **Apply:** `Acts.20.29` la: `parcant:` → `parcant;`

318. **20:30** (punct) continues 20:29 (lower case)
    **Apply:** `Acts.20.30` la: `Utque` → `utque`

319. **20:31** (punct) no comma before the accusative and infinitive
    **Apply:** `Acts.20.31` la: `recordantēs,` → `recordantēs`

320. **20:33** (punct) no comma before aut joining objects; verse-final colon → . (20:34 begins a sentence)
    **Apply:** `Acts.20.33` la: `argentum,` → `argentum`
    **Apply:** `Acts.20.33` la: `aurum,` → `aurum`
    **Apply:** `Acts.20.33` la: `concupīvī:` → `concupīvī.`

321. **20:34** (punct) no comma before the accusative and infinitive or in et … et
    **Apply:** `Acts.20.34` la: `scītis,` → `scītis`
    **Apply:** `Acts.20.34` la: `meīs,` → `meīs`

322. **20:35** (punct) colon → nothing before et joining infinitives under oporteat; no commas round comparative quam
    **Apply:** `Acts.20.35` la: `subvenīre:` → `subvenīre`
    **Apply:** `Acts.20.35` la: `dare,` → `dare`
    **Apply:** `Acts.20.35` la: `accipere,` → `accipere`

323. **21:1** (punct) posteā quam clause marked off; no comma before et (shared verb); verse-final colon → . (21:2 begins a sentence)
    **Apply:** `Acts.21.1` la: `Nōs` → `Nōs,`
    **Apply:** `Acts.21.1` la: `Rhodum,` → `Rhodum`
    **Apply:** `Acts.21.1` la: `Patara:` → `Patara.`

324. **21:4** (punct) colon → . before the relative connective; participle phrase marked off
    **Apply:** `Acts.21.4` la: `diēs: quī quidem` → `diēs. Quī quidem,`

325. **21:5** (punct) participle phrase urbem ēgressī marked off
    **Apply:** `Acts.21.5` la: `dōnec` → `dōnec,`

326. **21:6** (punct) colon → ; (contrast)
    **Apply:** `Acts.21.6` la: `cōnscendimus:` → `cōnscendimus;`

327. **21:7** (punct) ablative absolute marked off; colon → ;
    **Apply:** `Acts.21.7` la: `Nōs` → `Nōs,`
    **Apply:** `Acts.21.7` la: `pervēnimus:` → `pervēnimus;`

328. **21:8** (punct) participle phrase marked off
    **Apply:** `Acts.21.8` la: `Paulus` → `Paulus,`

329. **21:10** (punct) verse-final colon → . (21:11 Quī, relative connective)
    **Apply:** `Acts.21.10` la: `Agabus:` → `Agabus.`

330. **21:11** (punct) participle phrase opened after Quī
    **Apply:** `Acts.21.11` la: `Quī` → `Quī,`

331. **21:13** (punct) direct question takes ? (colon → ?), capital after
    **Apply:** `Acts.21.13` la: `angitis: ego` → `angitis? Ego`

332. **21:18** (punct) verse-final colon → . (21:19 Quibus, relative connective)
    **Apply:** `Acts.21.18` la: `omnēs:` → `omnēs.`

333. **21:22** (punct) colon → ;; no comma before the accusative and infinitive
    **Apply:** `Acts.21.22` la: `multitūdō:]` → `multitūdō;]`
    **Apply:** `Acts.21.22` la: `enim,` → `enim`

334. **21:24** (punct) no comma before the accusative and infinitive; relative clause closed
    **Apply:** `Acts.21.24` la: `omnēs,` → `omnēs`
    **Apply:** `Acts.21.24` la: `audiērunt` → `audiērunt,`

335. **21:25** (punct) no commas in the et … et list
    **Apply:** `Acts.21.25` la: `immolāta,` → `immolāta`
    **Apply:** `Acts.21.25` la: `sanguinem,` → `sanguinem`
    **Apply:** `Acts.21.25` la: `suffōcāta,` → `suffōcāta`

336. **21:26** (punct) colon → ;
    **Apply:** `Acts.21.26` la: `fānum:` → `fānum;`

337. **21:27** (punct) participle phrase marked off
    **Apply:** `Acts.21.27` la: `Jūdæī` → `Jūdæī,`

338. **21:31** (punct) no comma before the accusative and infinitive; verse-final ; → comma before 21:32's relative quī
    **Apply:** `Acts.21.31` la: `fāma,` → `fāma`
    **Apply:** `Acts.21.31` la: `cōnfūsam;` → `cōnfūsam,`

339. **21:32** (punct) ablative absolute closed
    **Apply:** `Acts.21.32` la: `centuriōnibus` → `centuriōnibus,`

340. **21:37** (punct) gerundive phrase marked off
    **Apply:** `Acts.21.37` la: `Paulus` → `Paulus,`

341. **21:39** (punct) parenthesis ōrō tē marked off
    **Apply:** `Acts.21.39` la: `Sed` → `Sed,`

342. **21:40** (punct) participle phrase marked off; mid-verse colon → ;
    **Apply:** `Acts.21.40` la: `Paulus` → `Paulus,`
    **Apply:** `Acts.21.40` la: `significāvit:` → `significāvit;`

343. **22:3** (punct) verse-final colon → . (22:4 begins Quī, a new sentence)
    **Apply:** `Acts.22.3` la: `hodiē:` → `hodiē.`

344. **22:5** (punct) no comma before et joining two subjects of one verb
    **Apply:** `Acts.22.5` la: `pontifex,` → `pontifex`

345. **22:9** (punct) colon before sed → ; (contrast)
    **Apply:** `Acts.22.9` la: `sunt]:` → `sunt];`

346. **22:10** (punct) colon → ; (consequence, not an explanation)
    **Apply:** `Acts.22.10` la: `Damascum:` → `Damascum;`

347. **22:11** (punct) cum clause marked off both sides
    **Apply:** `Acts.22.11` la: `Ego` → `Ego,`

348. **22:14** (punct) no ; before the dependent quoniam clause (22:15) → ,
    **Apply:** `Acts.22.14` la: `audiendam;` → `audiendam,`

349. **22:16** (punct) capital after ? (flag)
    **Apply:** `Acts.22.16` la: `age` → `Age`

350. **22:20** (punct) Utque → utque: second member of the indirect question begun in 22:19
    **Apply:** `Acts.22.20` la: `Utque,` → `utque,`

351. **22:22** (punct) no comma before the accusative and infinitive
    **Apply:** `Acts.22.22` la: `convenit,` → `convenit`

352. **22:29** (punct) colon → ; (two clauses, new subject)
    **Apply:** `Acts.22.29` la: `habitūrī:` → `habitūrī;`

353. **22:30** (para,punct) new paragraph: next day, before the council (NRSVue); participle phrase marked off; colon → ;
    **Apply:** `Acts.22.30` la: `\v 30` → `\p \v 30`
    **Apply:** `Acts.22.30` la: `diē` → `diē,`
    **Apply:** `Acts.22.30` la: `[vinculīs]:` → `[vinculīs];`

354. **23:8** (punct) no comma before aut joining objects of one verb; colon before at → ;
    **Apply:** `Acts.23.8` la: `resurrēctiōnem,` → `resurrēctiōnem`
    **Apply:** `Acts.23.8` la: `angelum,` → `angelum`
    **Apply:** `Acts.23.8` la: `negant:` → `negant;`

355. **23:21** (punct) colon before relative quī → ,; no comma in vel … vel; no comma between predicate and verb
    **Apply:** `Acts.23.21` la: `quadrāgintā:` → `quadrāgintā,`
    **Apply:** `Acts.23.21` la: `comederent,` → `comederent`
    **Apply:** `Acts.23.21` la: `parātī,` → `parātī`

356. **23:23** (punct) no comma before et joining two objects; verse-final colon → ; (23:24 continues the list)
    **Apply:** `Acts.23.23` la: `septuāgintā,` → `septuāgintā`
    **Apply:** `Acts.23.23` la: `tertiam:` → `tertiam;`

357. **23:24** (punct) Adhibitīs → adhibitīs: continues the order of 23:23
    **Apply:** `Acts.23.24` la: `Adhibitīs` → `adhibitīs`

358. **23:30** (punct) no comma before the infinitive fore
    **Apply:** `Acts.23.30` la: `mihi,` → `mihi`

359. **24:1** (punct) no comma before et joining two objects of cum
    **Apply:** `Acts.24.1` la: `senātōribus,` → `senātōribus`

360. **24:6** (punct) verse-final colon → . (24:7 begins Sed intervēnit)
    **Apply:** `Acts.24.6` la: `voluimus:` → `voluimus.`

361. **24:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Acts.24.11` la: `possīs,` → `possīs`

362. **24:12** (punct) colon inside the neque … nec … nec series → ,; verse-final colon → . (24:13 begins Nec)
    **Apply:** `Acts.24.12` la: `facientem:` → `facientem,`
    **Apply:** `Acts.24.12` la: `oppida:` → `oppida.`

363. **24:15** (punct) parenthesis (flag) → commas round the relative clause
    **Apply:** `Acts.24.15` la: `habēre (id` → `habēre, id`
    **Apply:** `Acts.24.15` la: `exspectant)` → `exspectant,`

364. **24:16** (punct) no commas in the et … et … list
    **Apply:** `Acts.24.16` la: `cōnscientiā,` → `cōnscientiā`
    **Apply:** `Acts.24.16` la: `semper,` → `semper`

365. **24:19** (punct) no comma before -que joining two infinitives of one verb
    **Apply:** `Acts.24.19` la: `esse,` → `esse`

366. **24:20** (punct) verse-final colon → . (24:21 Nisi forte begins a sentence)
    **Apply:** `Acts.24.20` la: `conciliō:` → `conciliō.`

367. **24:25** (punct) no commas in the et … et list; no comma between subject and verb; colon → ; (contrast)
    **Apply:** `Acts.24.25` la: `jūstitiā,` → `jūstitiā`
    **Apply:** `Acts.24.25` la: `continentiā,` → `continentiā`
    **Apply:** `Acts.24.25` la: `Fēlīx,` → `Fēlīx`
    **Apply:** `Acts.24.25` la: `abī:` → `abī;`

368. **25:1** (punct) participle phrase marked off; verse-final colon → . (25:2 begins a sentence)
    **Apply:** `Acts.25.1` la: `Fēstus` → `Fēstus,`
    **Apply:** `Acts.25.1` la: `ascendit:` → `ascendit.`

369. **25:2** (punct) no comma before et joining subjects of one verb, none after them
    **Apply:** `Acts.25.2` la: `pontifex,` → `pontifex`
    **Apply:** `Acts.25.2` la: `prīmī,` → `prīmī`

370. **25:3** (punct) colon before a participle phrase → ,; no comma before acc. + inf.
    **Apply:** `Acts.25.3` la: `arcesseret:` → `arcesseret,`
    **Apply:** `Acts.25.3` la: `habentēs,` → `habentēs`

371. **25:4** (punct) no comma before acc. + inf.
    **Apply:** `Acts.25.4` la: `respondit,` → `respondit`

372. **25:5** (punct) colon → , (two verbs, one subject); sī-clause marked off
    **Apply:** `Acts.25.5` la: `dēscendant: et` → `dēscendant, et,`

373. **25:6** (punct) colon → ;; participle phrase marked off
    **Apply:** `Acts.25.6` la: `dēscendit:` → `dēscendit;`
    **Apply:** `Acts.25.6` la: `postrīdiē` → `postrīdiē,`

374. **25:9** (punct) participle phrase marked off; no comma before et joining infinitives of one verb
    **Apply:** `Acts.25.9` la: `autem` → `autem,`
    **Apply:** `Acts.25.9` la: `ascendere,` → `ascendere`

375. **25:13** (punct) no comma between subject and verb
    **Apply:** `Acts.25.13` la: `Berenīcē,` → `Berenīcē`

376. **25:14** (punct) verse-final colon → . (25:15 Dē quō begins a sentence, connecting relative)
    **Apply:** `Acts.25.14` la: `vinculīs:` → `vinculīs.`

377. **25:16** (punct) no comma before acc. + inf. or infinitive subject
    **Apply:** `Acts.25.16` la: `respondī,` → `respondī`
    **Apply:** `Acts.25.16` la: `mōrem,` → `mōrem`

378. **25:17** (punct) ablative absolute marked off
    **Apply:** `Acts.25.17` la: `ego` → `ego,`

379. **25:18** (punct) verse-final colon → . (25:19 Sed begins a sentence)
    **Apply:** `Acts.25.18` la: `eram:` → `eram.`

380. **25:19** (punct) no comma before et joining phrases of one verb
    **Apply:** `Acts.25.19` la: `habēbant,` → `habēbant`

381. **25:20** (punct) participle phrase marked off; no comma before et joining infinitives of one verb
    **Apply:** `Acts.25.20` la: `Ego` → `Ego,`
    **Apply:** `Acts.25.20` la: `vellet,` → `vellet`

382. **25:24** (punct) no comma before et in the vocative; et … et list; none between subject and verb; none before acc. + inf.
    **Apply:** `Acts.25.24` la: `rēx,` → `rēx`
    **Apply:** `Acts.25.24` la: `multitūdō,` → `multitūdō`
    **Apply:** `Acts.25.24` la: `Hierosolymīs,` → `Hierosolymīs`
    **Apply:** `Acts.25.24` la: `vōciferāns,` → `vōciferāns`

383. **25:27** (punct) no comma before the infinitive; indirect question marked off
    **Apply:** `Acts.25.27` la: `vidētur,` → `vidētur`
    **Apply:** `Acts.25.27` la: `vīnctum, nec` → `vīnctum nec,`

384. **26:1** (punct) no comma before the infinitive
    **Apply:** `Acts.26.1` la: `tibi,` → `tibi`

385. **26:5** (punct) flag paren: the modo-clause in commas, not brackets
    **Apply:** `Acts.26.5` la: `scientēs (modo` → `scientēs, modo`
    **Apply:** `Acts.26.5` la: `fatērī)` → `fatērī,`

386. **26:8** (punct) no comma before acc. + inf.
    **Apply:** `Acts.26.8` la: `jūdicātur,` → `jūdicātur`

387. **26:11** (punct) colon → ; (no explanation or speech)
    **Apply:** `Acts.26.11` la: `loquī:` → `loquī;`

388. **26:14** (punct) no comma before et joining participles; colon before the speech
    **Apply:** `Acts.26.14` la: `mē,` → `mē`
    **Apply:** `Acts.26.14` la: `dīcentem,` → `dīcentem:`

389. **26:15** (punct) verse-final colon → . (26:16 Vērum begins a sentence)
    **Apply:** `Acts.26.15` la: `persequeris:` → `persequeris.`

390. **26:18** (punct) no comma before et joining phrases of one verb (twice)
    **Apply:** `Acts.26.18` la: `lūcem,` → `lūcem`
    **Apply:** `Acts.26.18` la: `veniam,` → `veniam`

391. **26:19** (para,punct) \p: Paul turns from the vision to his preaching (NRSVue breaks); colon → , before the dependent quīn-clause of 26:20
    **Apply:** `Acts.26.19` la: `\v 19 Nec` → `\p \v 19 “Nec`
    **Apply:** `Acts.26.19` la: `audiēns:` → `audiēns,`

392. **26:20** (punct) quīn + subjunctive depends on 26:19 (nōn fuī … quīn): lower-case
    **Apply:** `Acts.26.20` la: `Quīn` → `quīn`

393. **26:30** (para,punct) \p: the hearing ends (NRSVue breaks); no commas in the et … et list; verse-final colon → . (26:31 Et begins a sentence)
    **Apply:** `Acts.26.30` la: `\v 30` → `\p \v 30`
    **Apply:** `Acts.26.30` la: `rēx,` → `rēx`
    **Apply:** `Acts.26.30` la: `prætor,` → `prætor`
    **Apply:** `Acts.26.30` la: `Berenīcē,` → `Berenīcē`
    **Apply:** `Acts.26.30` la: `assessōrēs:` → `assessōrēs.`

394. **26:31** (punct) no comma before acc. + inf.
    **Apply:** `Acts.26.31` la: `sēsē,` → `sēsē`

395. **26:32** (punct) no comma before acc. + inf.
    **Apply:** `Acts.26.32` la: `dīxit,` → `dīxit`

396. **27:1** (punct) no comma before et joining subjects of one verb, none between subject and dative
    **Apply:** `Acts.27.1` la: `Paulus,` → `Paulus`
    **Apply:** `Acts.27.1` la: `[duo],` → `[duo]`

397. **27:3** (punct) colon → ;; participle phrase marked off; no comma before the infinitive
    **Apply:** `Acts.27.3` la: `sumus:` → `sumus;`
    **Apply:** `Acts.27.3` la: `Jūlius` → `Jūlius,`
    **Apply:** `Acts.27.3` la: `eī,` → `eī`

398. **27:5** (punct) no comma before -que; verse-final colon → . (27:6 Et ibi begins a sentence)
    **Apply:** `Acts.27.5` la: `Cilicō,` → `Cilicō`
    **Apply:** `Acts.27.5` la: `appulimus:` → `appulimus.`

399. **27:7** (punct) verse-final colon → . (27:8 Eamque begins a sentence)
    **Apply:** `Acts.27.7` la: `nāvigāvimus:` → `nāvigāvimus.`

400. **27:10** (punct) no comma before -que joining words
    **Apply:** `Acts.27.10` la: `dētrīmentō,` → `dētrīmentō`

401. **27:11** (punct) no comma before comparative quam
    **Apply:** `Acts.27.11` la: `nāviculāriō,` → `nāviculāriō`

402. **27:12** (punct) no comma before the infinitive
    **Apply:** `Acts.27.12` la: `cēpērunt,` → `cēpērunt`

403. **27:15** (punct) colon → ;
    **Apply:** `Acts.27.15` la: `cessimus:` → `cessimus;`

404. **27:16** (punct) verse-final colon → . (27:17 Quā subductā begins a sentence)
    **Apply:** `Acts.27.16` la: `potuimus:` → `potuimus.`

405. **27:17** (punct) colon → ;
    **Apply:** `Acts.27.17` la: `nāvem:` → `nāvem;`

406. **27:18** (punct) verse-final colon → . (27:19 Tertiō diē begins a sentence)
    **Apply:** `Acts.27.18` la: `est:` → `est.`

407. **27:21** (para,punct) \p: Paul's new speech (NRSVue breaks); participle phrase marked off; no comma before et joining infinitives
    **Apply:** `Acts.27.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Acts.27.21` la: `Paulus` → `Paulus,`
    **Apply:** `Acts.27.21` la: `solvere,` → `solvere`

408. **27:22** (punct) colon before nam → ;
    **Apply:** `Acts.27.22` la: `animō:` → `animō;`

409. **27:24** (punct) comma splice after the vocative → ;; colon before at → ;; no comma before acc. + inf.
    **Apply:** `Acts.27.24` la: `Paule,` → `Paule;`
    **Apply:** `Acts.27.24` la: `oportet:` → `oportet;`
    **Apply:** `Acts.27.24` la: `scītō,` → `scītō`

410. **27:25** (punct) colon before enim → ;; no comma before the infinitive
    **Apply:** `Acts.27.25` la: `virī:` → `virī;`
    **Apply:** `Acts.27.25` la: `Deō,` → `Deō`

411. **27:28** (punct) no comma before et joining participles; verse-final colon → . (27:29 Ac nē begins a sentence)
    **Apply:** `Acts.27.28` la: `prōgressī,` → `prōgressī`
    **Apply:** `Acts.27.28` la: `quīndecim:` → `quīndecim.`

412. **27:34** (punct) colon before enim → ;
    **Apply:** `Acts.27.34` la: `exhortor:` → `exhortor;`

413. **27:36** (punct) participle phrase marked off
    **Apply:** `Acts.27.36` la: `omnēs` → `omnēs,`

414. **27:40** (punct) colon → ;
    **Apply:** `Acts.27.40` la: `mare:` → `mare;`

415. **28:1** (punct) no comma before acc. + inf.
    **Apply:** `Acts.28.1` la: `intellēxērunt,` → `intellēxērunt`

416. **28:2** (punct) colon before nam → ;; no comma before et joining phrases of one verb
    **Apply:** `Acts.28.2` la: `sunt:` → `sunt;`
    **Apply:** `Acts.28.2` la: `pluviam,` → `pluviam`

417. **28:3** (punct) participle phrase marked off both sides
    **Apply:** `Acts.28.3` la: `ēgressa` → `ēgressa,`

418. **28:4** (punct) participle phrase marked off both sides
    **Apply:** `Acts.28.4` la: `quem` → `quem,`

419. **28:6** (punct) colon before sed → ;
    **Apply:** `Acts.28.6` la: `concideret:` → `concideret;`

420. **28:8** (punct) colon → ;; no comma before ac joining participles
    **Apply:** `Acts.28.8` la: `dēcumberet:` → `dēcumberet;`
    **Apply:** `Acts.28.8` la: `Paulus,` → `Paulus`

421. **28:9** (punct) verse-final colon → . (28:10 Quī begins a sentence)
    **Apply:** `Acts.28.9` la: `cūrābantur:` → `cūrābantur.`

422. **28:11** (punct) verse-final colon → . (28:12 Et begins a sentence)
    **Apply:** `Acts.28.11` la: `Castoribus:` → `Castoribus.`

423. **28:13** (punct) colon → ;; verse-final colon → . (28:14 Ubi begins a sentence)
    **Apply:** `Acts.28.13` la: `Rēgium:` → `Rēgium;`
    **Apply:** `Acts.28.13` la: `Puteolōs:` → `Puteolōs.`

424. **28:17** (para,punct) \p: new time and scene, the Jews of Rome (NRSVue breaks); no comma before -ve
    **Apply:** `Acts.28.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Acts.28.17` la: `populum,` → `populum`

425. **28:18** (punct) verse-final colon → . (28:19 Sed begins a sentence)
    **Apply:** `Acts.28.18` la: `crīmen:` → `crīmen.`

426. **28:22** (punct) no comma before the infinitive
    **Apply:** `Acts.28.22` la: `nōbīs,` → `nōbīs`

427. **28:23** (para,punct) \p: the appointed day, a new meeting (NRSVue breaks); colon → ;; no comma before et joining participles
    **Apply:** `Acts.28.23` la: `\v 23` → `\p \v 23`
    **Apply:** `Acts.28.23` la: `plūrēs:` → `plūrēs;`
    **Apply:** `Acts.28.23` la: `testificāns,` → `testificāns`

428. **28:24** (punct) verse-final colon → . (28:25 Cumque begins a sentence)
    **Apply:** `Acts.28.24` la: `crēdēbant:` → `crēdēbant.`

429. **28:26** (punct) ; before sed → , (twice); colon between the two halves → ;
    **Apply:** `Acts.28.26` la: `quidem;` → `quidem,`
    **Apply:** `Acts.28.26` la: `intellegētis:\qt*` → `intellegētis;\qt*`
    **Apply:** `Acts.28.26` la: `aspiciētis;` → `aspiciētis,`

430. **28:28** (punct) no comma before acc. + inf.
    **Apply:** `Acts.28.28` la: `estō,` → `estō`

431. **28:31** (punct) no comma before et joining participles
    **Apply:** `Acts.28.31` la: `pūblicāns,` → `pūblicāns`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

432. **4:5** (para) new day, new scene; NRSVue breaks here
    **Apply:** `Acts.4.5` la: `\v 5` → `\p \v 5`

433. **7:49** (para) duplicate \q1 after \v 49 removed
    **Apply:** `Acts.7.49` la: `49 \q1 \qt` → `49 \qt`

434. **11:27** (para) new time and episode (the prophets, Agabus); NRSVue breaks here
    **Apply:** `Acts.11.27` la: `\v 27` → `\p \v 27`

435. **12:18** (para) new time and scene (morning, the soldiers); NRSVue breaks here
    **Apply:** `Acts.12.18` la: `\v 18` → `\p \v 18`

436. **13:44** (para) new time (next Sabbath); NRSVue breaks here
    **Apply:** `Acts.13.44` la: `\v 44` → `\p \v 44`

437. **14:19** (para) new episode (Jews arrive, Paul stoned); NRSVue breaks here
    **Apply:** `Acts.14.19` la: `\v 19` → `\p \v 19`

438. **18:24** (para) para: Apollos, a new episode (NRSVue breaks)
    **Apply:** `Acts.18.24` la: `\v 24` → `\p \v 24`

439. **19:23** (para) the riot begins (new episode); NRSVue breaks here
    **Apply:** `Acts.19.23` la: `\v 23` → `\p \v 23`

440. **20:36** (para) speech ends, the farewell begins; NRSVue breaks here
    **Apply:** `Acts.20.36` la: `\v 36` → `\p \v 36`

441. **21:15** (para) new time and the last stage to Jerusalem; NRSVue breaks here
    **Apply:** `Acts.21.15` la: `\v 15` → `\p \v 15`

442. **23:11** (para) new paragraph: new time, the Lord's vision (NRSVue)
    **Apply:** `Acts.23.11` la: `\v 11` → `\p \v 11`

443. **23:16** (para) new paragraph: the nephew, a new episode (NRSVue)
    **Apply:** `Acts.23.16` la: `\v 16` → `\p \v 16`

444. **23:31** (para) new paragraph: the journey after the letter (NRSVue)
    **Apply:** `Acts.23.31` la: `\v 31` → `\p \v 31`

445. **24:24** (para) new paragraph: new time, Felix and Drusilla (NRSVue)
    **Apply:** `Acts.24.24` la: `\v 24` → `\p \v 24`

446. **24:27** (para) new paragraph: two years later (NRSVue)
    **Apply:** `Acts.24.27` la: `\v 27` → `\p \v 27`

447. **26:4** (para) \p: Paul turns from his exordium to his life (NRSVue breaks here); speech reopens with “
    **Apply:** `Acts.26.4` la: `\v 4 Ac` → `\p \v 4 “Ac`

448. **27:9** (para) \p: new time and Paul's first warning (NRSVue breaks)
    **Apply:** `Acts.27.9` la: `\v 9` → `\p \v 9`

449. **27:39** (para) \p: daybreak, the shipwreck (NRSVue breaks)
    **Apply:** `Acts.27.39` la: `\v 39` → `\p \v 39`

450. **28:7** (para) \p: new episode, Publius (NRSVue breaks)
    **Apply:** `Acts.28.7` la: `\v 7` → `\p \v 7`

451. **28:30** (para) \p: closing summary, two years (NRSVue breaks)
    **Apply:** `Acts.28.30` la: `\v 30` → `\p \v 30`

## Edge cases, for Nathan

**Decision:** 

452. **1:19** (punct) edge: no comma between verb and predicate noun (appellātus sit … Haceldama)
    **Apply:** `Acts.1.19` la: `linguā,` → `linguā`

453. **1:21** (punct) edge: parentheses round the relative clause (21–22) → commas, which mark it off
    **Apply:** `Acts.1.21` la: `virōrum (quī` → `virōrum, quī`

454. **1:22** (punct) edge: closing parenthesis → comma (with 1:21)
    **Apply:** `Acts.1.22` la: `est)` → `est,`

455. **2:5** (para) edge: break where the Latin turns to the crowd (autem, new subject); NRSVue breaks here
    **Apply:** `Acts.2.5` la: `\v 5` → `\p \v 5`

456. **2:22** (para,punct,quote) edge (para): \m → \p, new section after the Joel quotation, fresh vocative, NRSVue breaks; speech reopens “; high: ; → , (Jēsum … hunc v.23 one sentence)
    **Apply:** `Acts.2.22` la: `\m \v 22 Virī` → `\p \v 22 “Virī`
    **Apply:** `Acts.2.22` la: `scītis;` → `scītis,`

457. **2:29** (para,punct,quote) edge (para): \m → \p, new section with fresh vocative, NRSVue breaks; speech reopens “; high: no comma in et … et
    **Apply:** `Acts.2.29` la: `\m \v 29 Hominēs` → `\p \v 29 “Hominēs`
    **Apply:** `Acts.2.29` la: `obiit,` → `obiit`

458. **2:36** (para,punct,quote) edge (para): \m → \p, the speech's conclusion (Quārē), NRSVue breaks; speech reopens “; no comma before acc. + inf. (or a colon after posteritās, hoc anticipating?)
    **Apply:** `Acts.2.36` la: `\m \v 36 Quārē` → `\p \v 36 “Quārē`
    **Apply:** `Acts.2.36` la: `posteritās,` → `posteritās`

459. **4:16** (punct) edge: no comma between the acc.+inf. subject and manifestius est; none before comparative quam
    **Apply:** `Acts.4.16` la: `factum,` → `factum`
    **Apply:** `Acts.4.16` la: `est,` → `est`

460. **4:34** (punct) edge: colon → ; before nam (a reason, not an explanation led up to)
    **Apply:** `Acts.4.34` la: `egēnus:` → `egēnus;`

461. **5:13** (punct) edge: inside the parenthesis, colon → ; (and 5.14 lowercased); or . keeping Accēdēbat?
    **Apply:** `Acts.5.13` la: `populus:` → `populus;`

462. **5:14** (punct) edge: Accēdēbat → accēdēbat after 5.13's ;; comma moved outside the closing parenthesis (5.15 adeō ut continues 5.12)
    **Apply:** `Acts.5.14` la: `Accēdēbat` → `accēdēbat`
    **Apply:** `Acts.5.14` la: `multitūdō,)` → `multitūdō),`

463. **5:26** (punct) no comma between subject and verb; edge: colon → ; before enim (or keep as explanation)
    **Apply:** `Acts.5.26` la: `ministrīs,` → `ministrīs`
    **Apply:** `Acts.5.26` la: `vī:` → `vī;`

464. **5:27** (para) edge: the hearing begins; NRSVue breaks; Latin continuous (Ita adductōs)
    **Apply:** `Acts.5.27` la: `\v 27` → `\p \v 27`

465. **6:7** (para) edge: Luke's summary (Ita …); NRSVue breaks here
    **Apply:** `Acts.6.7` la: `\v 7` → `\p \v 7`

466. **7:15** (para) paragraph moved from 15 to 17 (Joseph story runs on; NRSVue 9–16 one paragraph)
    **Apply:** `Acts.7.15` la: `\p \v 15 “Ita` → `\v 15 Ita`

467. **7:17** (para punct) new paragraph at the time turn Intereā (NRSVue 17), speech reopened with “; verse-final colon → , before dōnec
    **Apply:** `Acts.7.17` la: `\v 17 Intereā,` → `\p \v 17 “Intereā,`
    **Apply:** `Acts.7.17` la: `numerō:` → `numerō,`

468. **7:26** (punct) comma between a statement and a question → ; (edge: ; or .)
    **Apply:** `Acts.7.26` la: `vōs,` → `vōs;`

469. **7:35** (para) new paragraph where the narrative turns to Stephen's reflection on Moses (NRSVue 35); speech reopened with “
    **Apply:** `Acts.7.35` la: `\v 35 Hunc` → `\p \v 35 “Hunc`

470. **7:51** (para punct) new paragraph for the direct accusation (NRSVue 51) instead of \m, speech reopened with “; vocative marked off by comma, not colon
    **Apply:** `Acts.7.51` la: `\m \v 51 Dūrī` → `\p \v 51 “Dūrī`
    **Apply:** `Acts.7.51` la: `incircumcīsī:` → `incircumcīsī,`

471. **7:52** (punct) capital after ? (connective Cujus, not an alternative); no comma before et joining words of one verb; verse-final colon → . (v53 connective Quī)
    **Apply:** `Acts.7.52` la: `cujus` → `Cujus`
    **Apply:** `Acts.7.52` la: `fuistis,` → `fuistis`
    **Apply:** `Acts.7.52` la: `interfectōrēs:` → `interfectōrēs.`

472. **8:1** (punct) paren flag: the ablative absolute marked off by commas, not parentheses
    **Apply:** `Acts.8.1` la: `fīnēs (exceptīs apostolīs)` → `fīnēs, exceptīs apostolīs,`

473. **8:14** (para punct) new paragraph: new scene in Jerusalem (NRSVue 14); no comma before acc.+inf.
    **Apply:** `Acts.8.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Acts.8.14` la: `apostolī,` → `apostolī`

474. **8:33** (punct) after-? flag: the cum clause belongs to the question, so ? moves to its end
    **Apply:** `Acts.8.33` la: `ēloquātur?\qt*` → `ēloquātur,\qt*`
    **Apply:** `Acts.8.33` la: `ejus.”\qt*` → `ejus?”\qt*`

475. **9:32** (para punct) new paragraph: Peter's episode after the summary of v31 (NRSVue 32); participle phrase marked off
    **Apply:** `Acts.9.32` la: `\v 32` → `\p \v 32`
    **Apply:** `Acts.9.32` la: `Petrus` → `Petrus,`

476. **9:38** (slip punct) S?: Petrum Joppæ esse makes the Joppa disciples hear that Peter is at Joppa; Greek ἐν αὐτῇ = in Lydda; check the 1573 page before changing; participle phrase marked off
    **Apply:** `Acts.9.38` la: `discipulī` → `discipulī,`
    **Apply:** `Acts.9.38` la: `Joppæ esse` → `Lyddæ esse`

477. **10:11** (form) edge: ligātum is the TR's δεδεμένον (καὶ), which SBLGNT lacks; bracket it under decision 52?
    **Apply:** `Acts.10.11` la: `ligātum,` → `[ligātum,]`

478. **10:30** (form, punct) edge (form): Nudiūs → Nūdius, Gaffiot nūdĭustertĭus (final -us unmarked); colon before the dependent cum clause → comma
    **Apply:** `Acts.10.30` la: `“Nudiūs` → `“Nūdius`
    **Apply:** `Acts.10.30` la: `supplicābam:` → `supplicābam,`

479. **10:38** (punct) edge: colon before the relative quī → comma (dependent clause; alternative . Quī as a connecting relative)
    **Apply:** `Acts.10.38` la: `ūnxerit:` → `ūnxerit,`

480. **11:29** (punct) edge: verse-final colon → comma; 11:30 id quod fēcērunt continues the sentence
    **Apply:** `Acts.11.29` la: `frātribus:` → `frātribus,`

481. **11:30** (punct) edge: colon between clauses → ;
    **Apply:** `Acts.11.30` la: `fēcērunt:` → `fēcērunt;`

482. **12:24** (para) edge: summary turning from Herod's death to the mission; NRSVue breaks here; 20–25 is short
    **Apply:** `Acts.12.24` la: `\v 24` → `\p \v 24`

483. **13:11** (punct) edge: colon before acc+inf after Scītō dropped (no stop before acc+inf)
    **Apply:** `Acts.13.11` la: `Scītō:` → `Scītō`

484. **13:20** (note) edge: note removed; the difference is only a date (where the 450 years fall), which the brief says gets no note
    **Apply:** `Acts.13.20` la: `quīnquāgintā\f + \fr 13:20 \ft Cōdicēs antīquiōrēs habent ὡς ἔτεσι τετρακοσίοις καὶ πεντήκοντα. καὶ μετὰ ταῦτα ἔδωκεν κριτάς, ‘annīs circiter quadringentīs quīnquāgintā. Et posteā dedit jūdicēs’.\f*,` → `quīnquāgintā,`

485. **13:27** (punct) no comma inside the subject; participle marked off; colon → . (28 Et nūllō new sentence); edge: relative clause in commas instead of parentheses
    **Apply:** `Acts.13.27` la: `incolæ,` → `incolæ`
    **Apply:** `Acts.13.27` la: `magistrātūs` → `magistrātūs,`
    **Apply:** `Acts.13.27` la: `vōcēs (quæ` → `vōcēs, quæ`
    **Apply:** `Acts.13.27` la: `leguntur)` → `leguntur,`
    **Apply:** `Acts.13.27` la: `comprobārunt:` → `comprobārunt.`

486. **13:41** (punct) edge: ! after the vocative → , (no ! after a vocative; ō here only addresses); colon before nam → ;
    **Apply:** `Acts.13.41` la: `contemptōrēs!` → `contemptōrēs,`
    **Apply:** `Acts.13.41` la: `obtorpēscite:` → `obtorpēscite;`

487. **14:9** (punct) edge: participle phrases marked off as one; no comma before the acc+inf sē servātum īrī (content of fidem)
    **Apply:** `Acts.14.9` la: `Paulus` → `Paulus,`
    **Apply:** `Acts.14.9` la: `intuitus,` → `intuitus`
    **Apply:** `Acts.14.9` la: `habēre,` → `habēre`

488. **14:15** (punct) capital after ?; no commas in the et … et list; edge: verse-final colon → , (16 is a second relative clause on Deum)
    **Apply:** `Acts.14.15` la: `nōs` → `Nōs`
    **Apply:** `Acts.14.15` la: `fēcit,` → `fēcit`
    **Apply:** `Acts.14.15` la: `terram,` → `terram`
    **Apply:** `Acts.14.15` la: `mare,` → `mare`
    **Apply:** `Acts.14.15` la: `iīs:` → `iīs,`

489. **14:16** (punct) edge: Quī → quī, relative clause continuing 15
    **Apply:** `Acts.14.16` la: `Quī` → `quī`

490. **15:12** (para) edge: Peter's speech ends, narrative resumes; NRSVue breaks here
    **Apply:** `Acts.15.12` la: `\v 12` → `\p \v 12`

491. **15:16** (punct,quote) colon before the purpose clause (17 ut) → ,; edge: set-off Scripture in James's speech opens “‘ on its line
    **Apply:** `Acts.15.16` la: `‘Posteā` → `“‘Posteā`
    **Apply:** `Acts.15.16` la: `ērigam:\qt*` → `ērigam,\qt*`

492. **16:19** (para,punct) para (edge): new scene in the forum, NRSVue breaks here; verse-final colon → . (16:20 begins a sentence)
    **Apply:** `Acts.16.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Acts.16.19` la: `magistrātūs:` → `magistrātūs.`

493. **17:25** (punct) colon → , before the dependent cum clause; verse-final colon → . (edge: 17:26 Cumque taken as a new sentence, Castellio's chain of cum clauses having no main verb)
    **Apply:** `Acts.17.25` la: `egēnus:` → `egēnus,`
    **Apply:** `Acts.17.25` la: `cōnferat:` → `cōnferat.`

494. **17:26** (punct) no comma before et inside the ablative absolute; verse-final colon → , (edge: 17:27 Ut is the purpose of creāverit and cannot begin a sentence)
    **Apply:** `Acts.17.26` la: `temporibus,` → `temporibus`
    **Apply:** `Acts.17.26` la: `terminīs:` → `terminīs,`

495. **17:27** (punct) edge: Ut → ut (continues 17:26); ; → , before the dependent quamquam
    **Apply:** `Acts.17.27` la: `Ut` → `ut`
    **Apply:** `Acts.17.27` la: `invenīrent;` → `invenīrent,`

496. **17:28** (punct) edge: Cum → cum (continues remōtum, 17:27); no commas in the et … et list
    **Apply:** `Acts.17.28` la: `Cum` → `cum`
    **Apply:** `Acts.17.28` la: `vīvāmus,` → `vīvāmus`
    **Apply:** `Acts.17.28` la: `moveāmur,` → `moveāmur`

497. **18:5** (para,punct) para (edge): Silas and Timothy arrive, Paul's work turns (NRSVue breaks); participle phrase marked off; note checked, accurate
    **Apply:** `Acts.18.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Acts.18.5` la: `Paulus` → `Paulus,`

498. **19:10** (form) Jēsū is the TR's alone (Ἰησοῦ); bracket as [Chrīstum] in 19:4 (decision 52)
    **Apply:** `Acts.19.10` la: `Jēsū` → `[Jēsū]`

499. **19:11** (para) the miracles turn from the teaching summary of 19:10; NRSVue breaks here, not at 13
    **Apply:** `Acts.19.11` la: `\v 11` → `\p \v 11`

500. **19:13** (para,punct) edge: \p moved to 11 (NRSVue); no comma before the infinitive nōmināre (high)
    **Apply:** `Acts.19.13` la: `\p \v 13` → `\v 13`
    **Apply:** `Acts.19.13` la: `obtestātōribus,` → `obtestātōribus`

501. **19:24** (punct) paren flag: the parenthesis is a plain relative clause, set off by commas
    **Apply:** `Acts.19.24` la: `artificibus (quibus` → `artificibus, quibus`
    **Apply:** `Acts.19.24` la: `præstābat)` → `præstābat,`

502. **20:25** (punct,form) edge: comma → colon after hoc … sciō (the explanation it leads up to); dīvīnum renders the TR's τοῦ Θεοῦ alone, bracketed
    **Apply:** `Acts.20.25` la: `sciō,` → `sciō:`
    **Apply:** `Acts.20.25` la: `dīvīnum` → `[dīvīnum]`

503. **20:32** (punct,form) edge: frātrēs is the TR's ἀδελφοί alone, bracketed; no comma before et joining infinitives under potest (high)
    **Apply:** `Acts.20.32` la: `frātrēs,` → `[frātrēs,]`
    **Apply:** `Acts.20.32` la: `exædificāre,` → `exædificāre`

504. **20:37** (punct) edge: . → comma, as 20:38's participle dolentēs belongs to deōsculābantur
    **Apply:** `Acts.20.37` la: `deōsculābantur.` → `deōsculābantur,`

505. **20:38** (punct) edge: continues 20:37 (lower case)
    **Apply:** `Acts.20.38` la: `Eō` → `eō`

506. **21:3** (punct) paren flag: the enim clause is a main clause joined in sense, ; instead of ", ( … .)"
    **Apply:** `Acts.21.3` la: `sumus, (ibi` → `sumus; ibi`
    **Apply:** `Acts.21.3` la: `onus.)` → `onus.`

507. **21:21** (punct) edge: no comma before the accusatives and infinitives (tē … docēre; ā Mōse dēficiendum esse; iīs esse …); the commas round ā Mōse dēficiendum esse helped the reader
    **Apply:** `Acts.21.21` la: `accēpērunt, tē,` → `accēpērunt tē`
    **Apply:** `Acts.21.21` la: `esse,` → `esse`
    **Apply:** `Acts.21.21` la: `negantem,` → `negantem`

508. **22:6** (punct) verse-final colon inside the ut clause (22:7 audīverim still depends on ut) → ,
    **Apply:** `Acts.22.6` la: `circumfulserit:` → `circumfulserit,`

509. **22:7** (punct) Et → et: continues the ut clause of 22:6
    **Apply:** `Acts.22.7` la: `Et` → `et`

510. **22:12** (para) new paragraph: Ananias, a new scene (NRSVue breaks here); speech reopens with “
    **Apply:** `Acts.22.12` la: `\v 12 Ananīās` → `\p \v 12 “Ananīās`

511. **22:19** (punct) verse-final colon → , (22:20 utque continues the indirect question)
    **Apply:** `Acts.22.19` la: `habērent:` → `habērent,`

512. **22:25** (para) new paragraph: Paul's appeal opens a new exchange (NRSVue breaks here)
    **Apply:** `Acts.22.25` la: `\v 25` → `\p \v 25`

513. **23:6** (para,punct) new paragraph: Paul's new move, not an answer (NRSVue); no comma before the accusative and infinitive; colon → ;
    **Apply:** `Acts.23.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Acts.23.6` la: `Paulus,` → `Paulus`
    **Apply:** `Acts.23.6` la: `fīlius:` → `fīlius;`

514. **23:7** (punct) verse-final colon → . (23:8 begins a sentence with enim)
    **Apply:** `Acts.23.7` la: `est:` → `est.`

515. **23:26** (para) new paragraph: the letter (NRSVue)
    **Apply:** `Acts.23.26` la: `\v 26` → `\p \v 26`

516. **24:8** (punct) colon before the relative ex quō → ,
    **Apply:** `Acts.24.8` la: `adessent:]` → `adessent,]`

517. **24:17** (punct) verse-final colon → , (24:18's cum clause belongs to this sentence)
    **Apply:** `Acts.24.17` la: `lībārem:` → `lībārem,`

518. **24:18** (punct) Cum → cum: continues 24:17
    **Apply:** `Acts.24.18` la: `Cum` → `cum`

519. **25:7** (punct) verse-final colon → , : 25:8 is an ablative absolute that cannot stand as a sentence (edge: or . and leave 25:8)
    **Apply:** `Acts.25.7` la: `poterant:` → `poterant,`

520. **25:8** (punct) lower-case after 25:7's comma (edge, with 25:7)
    **Apply:** `Acts.25.8` la: `Illō` → `illō`

521. **25:10** (para) \p off: Paul's answer to Festus' question in 25:9, one exchange (edge: BSB breaks; NRSVue no break shown)
    **Apply:** `Acts.25.10` la: `\p \v 10` → `\v 10`

522. **26:9** (para,punct) no comma before acc. + inf. (high); \p where Paul turns to his persecuting (NRSVue breaks; edge)
    **Apply:** `Acts.26.9` la: `\v 9 Equidem statueram,` → `\p \v 9 “Equidem statueram`

523. **26:22** (punct) verse-final . → : the acc. + inf. of 26:23 (Vidēlicet …) explains ea … quæ dēnūntiārunt and has no verb of its own (edge, with 26:23)
    **Apply:** `Acts.26.22` la: `dēnūntiārunt.` → `dēnūntiārunt:`

524. **26:23** (punct) lower-case after 26:22's colon (edge, with 26:22)
    **Apply:** `Acts.26.23` la: `Vidēlicet` → `vidēlicet`

525. **27:43** (punct) participle phrase marked off (high); verse-final colon → . before the elliptical 27:44 Cēterī … (edge: or ; with cēterī)
    **Apply:** `Acts.27.43` la: `centuriō` → `centuriō,`
    **Apply:** `Acts.27.43` la: `ēvāderent:` → `ēvāderent.`
