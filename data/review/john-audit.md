# John: the final audit's changes

Built by `python -m pipeline audit John --proposals` from the readers' verses (`data/review/audit/John/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:49** (para slip) 2.7 same exchange: \p off; S: stray soft hyphen (U+00AD) inside Isrāēlītārum removed
    **Apply:** `John.1.49` la: `\p \v 49` → `\v 49`
    **Apply:** `John.1.49` la: `Isrāēlī­tārum.”` → `Isrāēlītārum.”`

2. **4:9** (slip, para) S: soft hyphen inside Samarītānā removed; 2.7 merged: answer within one exchange (NRSVue 7–15)
    **Apply:** `John.4.9` la: `\p \v 9` → `\v 9`
    **Apply:** `John.4.9` la: `Sama­rītānā` → `Samarītānā`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **4:37** (form) ablative hōc (as 4:20, 4:21)
    **Apply:** `John.4.37` la: `hoc` → `hōc`

4. **5:23** (form) 2.1 lower case: the purpose clause continues 5:22
    **Apply:** `John.5.23` la: `Ut` → `ut`

5. **5:27** (form) 2.1 lower case after 5:26's comma
    **Apply:** `John.5.27` la: `Eīque` → `eīque`

6. **6:23** (form, punct) 2.1 lower case: the accusative and infinitive continues 6:22's vidēns; 2.4 ablative absolute marked off
    **Apply:** `John.6.23` la: `Aliās` → `aliās`
    **Apply:** `John.6.23` la: `pānem` → `pānem,`
    **Apply:** `John.6.23` la: `grātiīs` → `grātiīs,`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **19:38** (note, punct) ut clause marked off after the parenthesis; note's Greek mixed TR ἦρε with SBLGNT αὐτοῦ → SBLGNT ἦρεν
    **Apply:** `John.19.38` la: `Jūdæōrum)` → `Jūdæōrum),`
    **Apply:** `John.19.38` la: `ἦρε` → `ἦρεν`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

8. **1:15** (punct) 2.4 relative clause completing est marked off; participle phrase marked off both sides
    **Apply:** `John.1.15` la: `est quem` → `est, quem`
    **Apply:** `John.1.15` la: `quī post` → `quī, post`

9. **1:19** (punct) 2.4 indirect question marked off
    **Apply:** `John.1.19` la: `quærerent` → `quærerent,`

10. **1:22** (para punct) 2.7 same exchange: \p off; 2.4 relative clause marked off
    **Apply:** `John.1.22` la: `\p \v 22` → `\v 22`
    **Apply:** `John.1.22` la: `iīs` → `iīs,`

11. **1:27** (punct) 2.4 relative clauses marked off (Is est, quī; dignus, quī)
    **Apply:** `John.1.27` la: `est` → `est,`
    **Apply:** `John.1.27` la: `dignus` → `dignus,`

12. **1:30** (punct) 2.4 relative clause completing est marked off
    **Apply:** `John.1.30` la: `est` → `est,`

13. **1:33** (punct) 2.4 relative clause completing est marked off
    **Apply:** `John.1.33` la: `est` → `est,`

14. **1:40** (punct) 2.4 ablative absolute marked off
    **Apply:** `John.1.40` la: `eum` → `eum,`
    **Apply:** `John.1.40` la: `Jōhanne` → `Jōhanne,`

15. **1:42** (punct) 2.1 the stop after the parenthesis, as 1:41
    **Apply:** `John.1.42` la: `sonat.)` → `sonat).`

16. **2:5** (para punct) 2.7 the mother's reply to Jesus, same exchange: \p off; 2.4 relative clause marked off
    **Apply:** `John.2.5` la: `\p \v 5` → `\v 5`
    **Apply:** `John.2.5` la: `ut` → `ut,`

17. **2:8** (punct) 2.4 ut-clause completing jussit opened
    **Apply:** `John.2.8` la: `jussit` → `jussit,`

18. **2:12** (punct) 2.5 no commas in an et … et … list
    **Apply:** `John.2.12` la: `mātre,` → `mātre`
    **Apply:** `John.2.12` la: `frātribus,` → `frātribus`

19. **2:14** (punct) 2.5 no commas in the et … et … list of animals
    **Apply:** `John.2.14` la: `bovēs, et ovēs, et` → `bovēs et ovēs et`

20. **2:17** (punct) 2.5 no comma before the accusative and infinitive
    **Apply:** `John.2.17` la: `discipulī,` → `discipulī`

21. **2:23** (punct) 2.4 indirect (exclamatory) question marked off
    **Apply:** `John.2.23` la: `videntēs` → `videntēs,`

22. **2:25** (punct) 2.4 ut-clause completing opus erat opened; indirect question marked off
    **Apply:** `John.2.25` la: `erat` → `erat,`
    **Apply:** `John.2.25` la: `nōsset` → `nōsset,`

23. **3:4** (para punct) 2.7 same exchange: \p off; 2.5 no comma before atque joining two infinitives of one verb
    **Apply:** `John.3.4` la: `\p \v 4` → `\v 4`
    **Apply:** `John.3.4` la: `ingredī,` → `ingredī`

24. **3:7** (punct) 2.4 quod-clause opened; 2.5 no comma before the accusative and infinitive
    **Apply:** `John.3.7` la: `mīrārī` → `mīrārī,`
    **Apply:** `John.3.7` la: `dīxerim,` → `dīxerim`

25. **3:12** (punct) 2.4 cum- and sī-clauses marked off both sides
    **Apply:** `John.3.12` la: `Sī` → `Sī,`
    **Apply:** `John.3.12` la: `quōmodo` → `quōmodo,`

26. **3:15** (punct) 2.4 quisquis-clause marked off both sides
    **Apply:** `John.3.15` la: `ut` → `ut,`

27. **3:16** (punct) 2.4 quisquis-clause marked off both sides
    **Apply:** `John.3.16` la: `ut quisquis` → `ut, quisquis`

28. **3:18** (punct) 2.3 two contrasted main clauses: comma → ;
    **Apply:** `John.3.18` la: `damnābitur,` → `damnābitur;`

29. **3:19** (punct) 2.4 cum-clause marked off
    **Apply:** `John.3.19` la: `quod` → `quod,`

30. **3:25** (para punct) 2.7 new episode (the dispute), NRSVue 25; 2.5 no commas inside the ablative absolute's et-pair
    **Apply:** `John.3.25` la: `\v 25` → `\p \v 25`
    **Apply:** `John.3.25` la: `discipulōs,` → `discipulōs`
    **Apply:** `John.3.25` la: `Jūdæōs,` → `Jūdæōs`

31. **3:28** (punct) 2.5 no comma before the accusatives and infinitives
    **Apply:** `John.3.28` la: `estis,` → `estis`
    **Apply:** `John.3.28` la: `dīxisse,` → `dīxisse`

32. **3:31** (punct) 2.5 no comma in an et … et … pair
    **Apply:** `John.3.31` la: `est, et` → `est et`

33. **4:5** (punct) 2.4 relative clause marked off
    **Apply:** `John.4.5` la: `locum` → `locum,`

34. **4:6** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `John.4.6` la: `Jēsūs` → `Jēsūs,`

35. **4:10** (punct, para) 2.4 relative clause marked off; 2.7 merged: answer in the exchange
    **Apply:** `John.4.10` la: `\p \v 10` → `\v 10`
    **Apply:** `John.4.10` la: `sit` → `sit,`

36. **4:17** (punct, para) 2.7 both breaks merged: answers in the exchange (NRSVue 16–26); 2.5 no comma before the accusative and infinitive
    **Apply:** `John.4.17` la: `\p \v 17` → `\v 17`
    **Apply:** `John.4.17` la: `\p Et` → `Et`
    **Apply:** `John.4.17` la: `dīcis,` → `dīcis`

37. **4:18** (punct) 2.4 relative clause marked off
    **Apply:** `John.4.18` la: `nunc` → `nunc,`
    **Apply:** `John.4.18` la: `habēs` → `habēs,`

38. **4:21** (punct, para) 2.4 vocative marked off; 2.7 merged: answer in the exchange
    **Apply:** `John.4.21` la: `\p \v 21` → `\v 21`
    **Apply:** `John.4.21` la: `“Mulier` → `“Mulier,`

39. **4:22** (punct) 2.4 indirect question marked off
    **Apply:** `John.4.22` la: `colātis` → `colātis,`

40. **4:25** (punct, para) paren flag: stop outside the parenthesis; 2.4 cum clause marked off; 2.7 merged: answer in the exchange
    **Apply:** `John.4.25` la: `\p \v 25` → `\v 25`
    **Apply:** `John.4.25` la: `dīcitur.) Is` → `dīcitur). Is,`

41. **4:27** (punct) 2.4 indirect questions marked off
    **Apply:** `John.4.27` la: `tamen` → `tamen,`
    **Apply:** `John.4.27` la: `loquerētur` → `loquerētur,`

42. **4:34** (punct) 2.5 no comma before the infinitive (subject)
    **Apply:** `John.4.34` la: `est,` → `est`

43. **4:35** (punct) 2.5 no comma before the accusative and infinitive; 2.4 indirect question (ut = how) marked off
    **Apply:** `John.4.35` la: `dīcitis,` → `dīcitis`
    **Apply:** `John.4.35` la: `aspicite` → `aspicite,`

44. **4:38** (punct) 2.4 relative clause marked off
    **Apply:** `John.4.38` la: `metendum` → `metendum,`

45. **4:39** (punct) 2.5 no comma before the accusative and infinitive; 2.4 quidquid clause marked off
    **Apply:** `John.4.39` la: `testificantis,` → `testificantis`
    **Apply:** `John.4.39` la: `sibi` → `sibi,`
    **Apply:** `John.4.39` la: `fēcisset` → `fēcisset,`

46. **4:40** (punct) 2.4 ut clause marked off
    **Apply:** `John.4.40` la: `rogārunt` → `rogārunt,`

47. **4:42** (punct) 2.5 no comma before the accusative and infinitive; decision 52: ὁ Χριστός TR only, bracketed
    **Apply:** `John.4.42` la: `dīcēbant,` → `dīcēbant`
    **Apply:** `John.4.42` la: `Chrīstum.` → `[Chrīstum].`

48. **4:44** (punct) 2.5 no comma before the accusative and infinitive
    **Apply:** `John.4.44` la: `est,` → `est`

49. **4:45** (punct) 2.4 ut and relative clauses marked off
    **Apply:** `John.4.45` la: `Galilæam` → `Galilæam,`
    **Apply:** `John.4.45` la: `vīdissent` → `vīdissent,`

50. **4:47** (punct) 2.4 participle phrase and ut clause marked off
    **Apply:** `John.4.47` la: `Is` → `Is,`
    **Apply:** `John.4.47` la: `rogāvitque` → `rogāvitque,`

51. **4:49** (punct, para) 2.4 priusquam clause marked off; 2.7 merged: answer in the exchange
    **Apply:** `John.4.49` la: `\p \v 49` → `\v 49`
    **Apply:** `John.4.49` la: `“dēscende` → `“dēscende,`

52. **4:50** (punct, para) 2.4 ablative absolute marked off; 2.7 both breaks merged: the episode runs on (NRSVue 46–54)
    **Apply:** `John.4.50` la: `\p \v 50` → `\v 50`
    **Apply:** `John.4.50` la: `\p Hīc` → `Hīc,`
    **Apply:** `John.4.50` la: `audītīs` → `audītīs,`

53. **4:52** (punct) 2.4 indirect question marked off
    **Apply:** `John.4.52` la: `scīscitantī` → `scīscitantī,`

54. **5:2** (punct) 2.4 relative clause marked off
    **Apply:** `John.5.2` la: `ea` → `ea,`

55. **5:5** (punct) 2.4 participle phrase marked off
    **Apply:** `John.5.5` la: `quīdam` → `quīdam,`

56. **5:11** (punct) 2.4 ut clause marked off
    **Apply:** `John.5.11` la: `jussit` → `jussit,`

57. **5:12** (punct) 2.4 indirect question and ut clause marked off
    **Apply:** `John.5.12` la: `interrogārunt` → `interrogārunt,`
    **Apply:** `John.5.12` la: `jussisset` → `jussisset,`

58. **5:13** (punct) 2.4 indirect question marked off; 2.2 verse-final colon → . (5:14 begins a sentence)
    **Apply:** `John.5.13` la: `nesciēbat` → `nesciēbat,`
    **Apply:** `John.5.13` la: `locō:` → `locō.`

59. **5:14** (punct) 2.2 colon → ; (consequence)
    **Apply:** `John.5.14` la: `ēvāsistī:` → `ēvāsistī;`

60. **5:15** (punct) 2.5 no comma before the accusative and infinitive; 2.4 relative clause marked off
    **Apply:** `John.5.15` la: `iit,` → `iit`
    **Apply:** `John.5.15` la: `esse` → `esse,`

61. **5:17** (punct) 2.5 no comma between subject and verb
    **Apply:** `John.5.17` la: `contrā,` → `contrā`

62. **5:20** (punct) 2.4 relative clause marked off; 2.2 colon → ;
    **Apply:** `John.5.20` la: `omnia` → `omnia,`
    **Apply:** `John.5.20` la: `ipse:` → `ipse;`

63. **5:21** (punct) 2.4 relative clause marked off
    **Apply:** `John.5.21` la: `Fīlius` → `Fīlius,`
    **Apply:** `John.5.21` la: `vult` → `vult,`

64. **5:22** (punct) 2.2 verse-final colon → , (5:23's ut clause depends on dedit)
    **Apply:** `John.5.22` la: `dedit:` → `dedit,`

65. **5:24** (punct) 2.4 relative clause marked off; 2.2 second colon → ;
    **Apply:** `John.5.24` la: `crēdit` → `crēdit,`
    **Apply:** `John.5.24` la: `æternam:` → `æternam;`

66. **5:25** (punct) 2.2 colon before the explanation of Illud (as 5:24); no comma before the accusative and infinitive
    **Apply:** `John.5.25` la: `habētōte,` → `habētōte:`

67. **5:28** (punct) 2.2 verse-final colon → , (5:29 continues the sentence)
    **Apply:** `John.5.28` la: `vōcem:` → `vōcem,`

68. **5:29** (punct) lower case (continues 5:28); 2.2 colon → ; between the two parts
    **Apply:** `John.5.29` la: `Et` → `et`
    **Apply:** `John.5.29` la: `resurgant:` → `resurgant;`

69. **5:30** (punct) 2.2 colon before the dependent quippe quī → ,; relative marked off; decision 52: πατρός TR only, bracketed
    **Apply:** `John.5.30` la: `jūdicium:` → `jūdicium,`
    **Apply:** `John.5.30` la: `ejus` → `ejus,`
    **Apply:** `John.5.30` la: `Patris` → `[Patris]`

70. **5:32** (punct) 2.2 colon → ;
    **Apply:** `John.5.32` la: `testātur:` → `testātur;`

71. **5:34** (punct) 2.2 colon → , before sed
    **Apply:** `John.5.34` la: `admittō:` → `admittō,`

72. **5:36** (punct) 2.5 no comma between subject and verb, none before the accusative and infinitive; 2.2 verse-final colon → . (5:37 begins a sentence)
    **Apply:** `John.5.36` la: `opera,` → `opera`
    **Apply:** `John.5.36` la: `testantur,` → `testantur`
    **Apply:** `John.5.36` la: `missum:` → `missum.`

73. **5:38** (punct) 2.2 colon before the dependent quoniam → ,
    **Apply:** `John.5.38` la: `vōbīs:` → `vōbīs,`

74. **5:39** (punct) 2.4 relative clause marked off; 2.2 verse-final colon → . (5:40 begins a sentence)
    **Apply:** `John.5.39` la: `sunt` → `sunt,`
    **Apply:** `John.5.39` la: `testantur:` → `testantur.`

75. **5:41** (punct) 2.2 verse-final colon → . (5:42 begins Vērum)
    **Apply:** `John.5.41` la: `admittō:` → `admittō.`

76. **5:43** (punct) 2.2 colon → ; (contrast)
    **Apply:** `John.5.43` la: `mē:` → `mē;`

77. **5:45** (punct) 2.2 colon → ;
    **Apply:** `John.5.45` la: `accūsem:` → `accūsem;`

78. **6:2** (punct) 2.4 indirect question (quam = how) marked off
    **Apply:** `John.6.2` la: `vidērent` → `vidērent,`

79. **6:5** (punct) 2.4 ablative absolute marked off
    **Apply:** `John.6.5` la: `oculīs` → `oculīs,`

80. **6:6** (punct) 2.2 colon → ; and 2.4 indirect question marked off
    **Apply:** `John.6.6` la: `grātiā:` → `grātiā;`
    **Apply:** `John.6.6` la: `ipse` → `ipse,`

81. **6:11** (punct) 2.2 colon → ; and 2.4 relative clause marked off
    **Apply:** `John.6.11` la: `discumbentibus:` → `discumbentibus;`
    **Apply:** `John.6.11` la: `piscibus` → `piscibus,`

82. **6:12** (punct) 2.4 ut clause marked off
    **Apply:** `John.6.12` la: `suīs` → `suīs,`

83. **6:14** (punct) 2.4 participle phrase marked off
    **Apply:** `John.6.14` la: `hominēs` → `hominēs,`

84. **6:15** (punct) 2.4 participle phrase marked off; 2.5 no comma before the accusative and infinitive
    **Apply:** `John.6.15` la: `Jēsūs intellegēns,` → `Jēsūs, intellegēns`

85. **6:17** (punct) 2.2 colon → ;
    **Apply:** `John.6.17` la: `Capharnaum:` → `Capharnaum;`

86. **6:18** (punct) 2.4 ablative absolute marked off
    **Apply:** `John.6.18` la: `lacus` → `lacus,`
    **Apply:** `John.6.18` la: `ventō` → `ventō,`

87. **6:19** (punct) 2.2 colon → ; (consequence)
    **Apply:** `John.6.19` la: `prōgressum:` → `prōgressum;`

88. **6:21** (punct) 2.2 colon → ;
    **Apply:** `John.6.21` la: `voluērunt:` → `voluērunt;`

89. **6:22** (punct) 2.4 relative clause marked off
    **Apply:** `John.6.22` la: `[illam` → `[illam,`

90. **6:24** (punct) 2.4 inquam marked off; 2.5 no comma before the accusative and infinitive, none in the nec … nec list
    **Apply:** `John.6.24` la: `Cum inquam` → `Cum, inquam,`
    **Apply:** `John.6.24` la: `illīc,` → `illīc`
    **Apply:** `John.6.24` la: `adesse,` → `adesse`

91. **6:27** (punct) 2.2 colon → ;
    **Apply:** `John.6.27` la: `dabit:` → `dabit;`

92. **6:32** (punct) 2.2 colon before the explanation of Hoc (as 5:19, 5:24); colon → , before sed
    **Apply:** `John.6.32` la: `cōnfirmō,` → `cōnfirmō:`
    **Apply:** `John.6.32` la: `cælō:` → `cælō,`

93. **6:35** (punct) 2.2 colon → ;
    **Apply:** `John.6.35` la: `ēsuriet:` → `ēsuriet;`

94. **6:37** (punct) 2.2 colon → ;
    **Apply:** `John.6.37` la: `veniet:` → `veniet;`

95. **6:39** (punct) 2.4 relative clause marked off (as 6:40); decision 52: πατρός TR only, bracketed
    **Apply:** `John.6.39` la: `ejus` → `ejus,`
    **Apply:** `John.6.39` la: `mīsit Patris` → `mīsit, [Patris]`

96. **6:41** (punct) 2.4 relative clause marked off
    **Apply:** `John.6.41` la: `pānem` → `pānem,`

97. **6:42** (punct) 2.4 ut clause marked off (as 4:9)
    **Apply:** `John.6.42` la: `ergō` → `ergō,`

98. **6:47** (punct) 2.2 colon before the explanation of Hoc
    **Apply:** `John.6.47` la: `cōnfirmō,` → `cōnfirmō:`

99. **6:50** (punct) 2.4 relative clause closed before the main verb
    **Apply:** `John.6.50` la: `vēscātur` → `vēscātur,`

100. **6:51** (punct) 2.2 colon → ; and 2.4 relative clause marked off
    **Apply:** `John.6.51` la: `dēscendit:` → `dēscendit;`
    **Apply:** `John.6.51` la: `autem` → `autem,`

101. **6:53** (punct) 2.5 no comma in an et … et list
    **Apply:** `John.6.53` la: `comēderitis,` → `comēderitis`

102. **6:57** (punct) 2.2 colon → ;
    **Apply:** `John.6.57` la: `vīvō:` → `vīvō;`

103. **6:60** (punct, para) 2.7 break: the disciples' reaction, a new episode (NRSVue 60); 2.4 ablative absolute marked off; comma → ; between two sentences
    **Apply:** `John.6.60` la: `\v 60` → `\p \v 60`
    **Apply:** `John.6.60` la: `audītīs` → `audītīs,`
    **Apply:** `John.6.60` la: `sermō,` → `sermō;`

104. **6:61** (punct) 2.4 participle phrase marked off; 2.5 no comma before the accusative and infinitive
    **Apply:** `John.6.61` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `John.6.61` la: `intellegēns,` → `intellegēns`

105. **6:62** (punct) 2.4 ubi clause marked off
    **Apply:** `John.6.62` la: `ascendentem` → `ascendentem,`

106. **6:63** (punct) 2.2 colon → ; and 2.4 relative clause marked off
    **Apply:** `John.6.63` la: `vīvificat:` → `vīvificat;`
    **Apply:** `John.6.63` la: `Verba` → `Verba,`

107. **6:64** (punct) 2.4 relative clauses marked off
    **Apply:** `John.6.64` la: `quīdam` → `quīdam,`
    **Apply:** `John.6.64` la: `essent` → `essent,`

108. **6:65** (punct) 2.5 no comma before the accusative and infinitive
    **Apply:** `John.6.65` la: `vōbīs,` → `vōbīs`

109. **6:68** (punct) 2.1 capital after ? (flag); 2.2 verse-final colon → . (6:69 begins Et nōs)
    **Apply:** `John.6.68` la: `tū` → `Tū`
    **Apply:** `John.6.68` la: `habēs:` → `habēs.`

110. **6:69** (punct) 2.5 no comma before the accusative and infinitive; note checked, kept
    **Apply:** `John.6.69` la: `nōvimus,` → `nōvimus`

111. **6:71** (punct) 2.2 colon → ;
    **Apply:** `John.6.71` la: `Iscariōtam:` → `Iscariōtam;`

112. **7:1** (punct) colon → ; (reason clause with enim, not led up to)
    **Apply:** `John.7.1` la: `Galilæā:` → `Galilæā;`

113. **7:6** (punct) colon → ; (contrast)
    **Apply:** `John.7.6` la: `tempus:` → `tempus;`

114. **7:7** (punct) colon → ; (contrast)
    **Apply:** `John.7.7` la: `vōs:` → `vōs;`

115. **7:8** (punct) colon → ; (contrast); note checked, kept
    **Apply:** `John.7.8` la: `fēstum:` → `fēstum;`

116. **7:10** (punct, para) postquam clause marked off both sides; new scene (Jesus goes up), NRSVue breaks here
    **Apply:** `John.7.10` la: `\v 10 Deinde` → `\p \v 10 Deinde,`

117. **7:11** (punct) verse-final colon → . (12 begins a sentence)
    **Apply:** `John.7.11` la: `quærēbant:` → `quærēbant.`

118. **7:15** (punct) indirect question marked off both sides
    **Apply:** `John.7.15` la: `nōsset` → `nōsset,`

119. **7:16** (punct) comma before relative quī
    **Apply:** `John.7.16` la: `ejus` → `ejus,`

120. **7:17** (punct) indirect question marked off; no comma before an
    **Apply:** `John.7.17` la: `doctrīnā` → `doctrīnā,`
    **Apply:** `John.7.17` la: `Deō,` → `Deō`

121. **7:18** (punct) colon → ; (contrast); no comma before et sharing est
    **Apply:** `John.7.18` la: `studet:` → `studet;`
    **Apply:** `John.7.18` la: `est, et` → `est et`

122. **7:22** (punct) colon → ;
    **Apply:** `John.7.22` la: `majōribus:` → `majōribus;`

123. **7:23** (punct) colon after the sī/ut clauses → comma
    **Apply:** `John.7.23` la: `lēx:` → `lēx,`

124. **7:25** (punct) comma before relative quem
    **Apply:** `John.7.25` la: `est` → `est,`

125. **7:26** (punct) no comma before accusative and infinitive
    **Apply:** `John.7.26` la: `procerēs,` → `procerēs`

126. **7:27** (punct) indirect question and cum clause marked off; colon → ; (contrast)
    **Apply:** `John.7.27` la: `scīmus` → `scīmus,`
    **Apply:** `John.7.27` la: `sit:` → `sit;`
    **Apply:** `John.7.27` la: `Chrīstus` → `Chrīstus,`

127. **7:28** (punct) participle phrase marked off; indirect question marked off; colon → ; (contrast); comma before relative quī
    **Apply:** `John.7.28` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `John.7.28` la: `sim nōstis:` → `sim, nōstis;`
    **Apply:** `John.7.28` la: `missus` → `missus,`

128. **7:31** (punct) cum clause marked off; no comma before comparative quam
    **Apply:** `John.7.31` la: `“Chrīstus` → `“Chrīstus,`
    **Apply:** `John.7.31` la: `ēdet,` → `ēdet`

129. **7:33** (punct) comma before relative quī
    **Apply:** `John.7.33` la: `eum` → `eum,`

130. **7:34** (punct) colon → ;
    **Apply:** `John.7.34` la: `inveniētis:` → `inveniētis;`

131. **7:35** (punct) no comma before -que sharing est
    **Apply:** `John.7.35` la: `est,` → `est`

132. **7:36** (punct) colon → ; as in 7:34
    **Apply:** `John.7.36` la: `inveniētis:` → `inveniētis;`

133. **7:40** (punct) ablative absolute marked off
    **Apply:** `John.7.40` la: `plēbe` → `plēbe,`

134. **7:43** (punct) verse-final colon → . (44 begins a sentence)
    **Apply:** `John.7.43` la: `dissidium:` → `dissidium.`

135. **7:44** (punct) colon → ;
    **Apply:** `John.7.44` la: `volēbant:` → `volēbant;`

136. **8:2** (punct) ablative absolute closed by a comma
    **Apply:** `John.8.2` la: `populō` → `populō,`

137. **8:4** (punct) comma before cum clause
    **Apply:** `John.8.4` la: `facinore` → `facinore,`

138. **8:7** (punct) colon → ;
    **Apply:** `John.8.7` la: `sē:` → `sē;`

139. **8:9** (punct) colon → ;; no comma before et joining subjects of one verb
    **Apply:** `John.8.9` la: `exōrsī:` → `exōrsī;`
    **Apply:** `John.8.9` la: `Jēsūs,` → `Jēsūs`

140. **8:10** (punct) ut clause marked off both sides
    **Apply:** `John.8.10` la: `Jēsūs` → `Jēsūs,`

141. **8:15** (punct) colon → ; (contrast); verse-final colon → . (16 begins a sentence)
    **Apply:** `John.8.15` la: `jūdicātis:` → `jūdicātis;`
    **Apply:** `John.8.15` la: `jūdicō:` → `jūdicō.`

142. **8:16** (punct) colon before the dependent utpote quī clause → comma
    **Apply:** `John.8.16` la: `esset:` → `esset,`

143. **8:17** (punct) no comma before accusative and infinitive
    **Apply:** `John.8.17` la: `est,` → `est`

144. **8:18** (punct) relative clause marked off
    **Apply:** `John.8.18` la: `is` → `is,`
    **Apply:** `John.8.18` la: `mīsit` → `mīsit,`

145. **8:20** (punct) colon → ;
    **Apply:** `John.8.20` la: `fānō:` → `fānō;`

146. **8:23** (punct) colon → ;
    **Apply:** `John.8.23` la: `sum:` → `sum;`

147. **8:24** (punct) no comma before accusative and infinitive
    **Apply:** `John.8.24` la: `vōbīs,` → `vōbīs`

148. **8:25** (punct) relative clause marked off
    **Apply:** `John.8.25` la: `“Id` → `“Id,`

149. **8:26** (punct) colon → ;
    **Apply:** `John.8.26` la: `jūdiciō:` → `jūdiciō;`

150. **8:33** (punct) colon → ;; comma before ut completing fit; none before acc+inf
    **Apply:** `John.8.33` la: `servīvimus:` → `servīvimus;`
    **Apply:** `John.8.33` la: `fit` → `fit,`
    **Apply:** `John.8.33` la: `dīcās,` → `dīcās`

151. **8:35** (punct) colon → ; (contrast)
    **Apply:** `John.8.35` la: `perpetuō:` → `perpetuō;`

152. **8:37** (punct) colon → ;
    **Apply:** `John.8.37` la: `esse:` → `esse;`

153. **8:38** (punct) relative clauses marked off both sides; colon → ;
    **Apply:** `John.8.38` la: `Ego` → `Ego,`
    **Apply:** `John.8.38` la: `loquor:` → `loquor;`
    **Apply:** `John.8.38` la: `vōs` → `vōs,`

154. **8:41** (punct) colon → ;
    **Apply:** `John.8.41` la: `sumus:` → `sumus;`

155. **8:42** (punct) colon → ;
    **Apply:** `John.8.42` la: `mē:` → `mē;`

156. **8:43** (punct) capital after ? (flag)
    **Apply:** `John.8.43` la: `quia` → `Quia`

157. **8:44** (punct) no comma before -que joining two predicates of sit
    **Apply:** `John.8.44` la: `mendāx,` → `mendāx`

158. **8:46** (punct) capital after ? (flag)
    **Apply:** `John.8.46` la: `quod` → `Quod`

159. **8:48** (punct) no comma before acc+inf nor inside et … et
    **Apply:** `John.8.48` la: `nōs,` → `nōs`
    **Apply:** `John.8.48` la: `Samarītānum,` → `Samarītānum`

160. **8:49** (punct) colon → ; (contrast)
    **Apply:** `John.8.49` la: `honōrō:` → `honōrō;`

161. **8:50** (punct) colon → ;; relative clause marked off
    **Apply:** `John.8.50` la: `studeō: est` → `studeō; est,`

162. **8:52** (punct) first colon → . (new statement), second → ;
    **Apply:** `John.8.52` la: `habēre:` → `habēre.`
    **Apply:** `John.8.52` la: `vātēs:` → `vātēs;`

163. **8:53** (punct) capital after ? (flag; relative connective); colon before a new question → .
    **Apply:** `John.8.53` la: `quī` → `Quī`
    **Apply:** `John.8.53` la: `sunt:` → `sunt.`

164. **8:54** (punct) relative clause marked off
    **Apply:** `John.8.54` la: `meus` → `meus,`
    **Apply:** `John.8.54` la: `laudat` → `laudat,`

165. **8:55** (punct) colon → ;
    **Apply:** `John.8.55` la: `nōvī:` → `nōvī;`

166. **9:1** (punct) no comma between subject and verb (bare participle)
    **Apply:** `John.9.1` la: `Jēsūs,` → `Jēsūs`

167. **9:2** (punct) no comma before an
    **Apply:** `John.9.2` la: `hic,` → `hic`

168. **9:4** (punct) relative clause marked off; note checked, kept
    **Apply:** `John.9.4` la: `ejus` → `ejus,`

169. **9:7** (punct) comma before ut completing jussit
    **Apply:** `John.9.7` la: `jussit` → `jussit,`

170. **9:8** (punct) indirect question marked off
    **Apply:** `John.9.8` la: `quærēbant` → `quærēbant,`

171. **9:9** (punct) no comma before acc+inf; verse-final colon → . (10 begins a sentence)
    **Apply:** `John.9.9` la: `Ipse,` → `Ipse`
    **Apply:** `John.9.9` la: `ajēbat:` → `ajēbat.`

172. **9:11** (punct) no comma between subject and verb; comma before ut completing jussit
    **Apply:** `John.9.11` la: `Jēsūs,` → `Jēsūs`
    **Apply:** `John.9.11` la: `jussitque` → `jussitque,`

173. **9:13** (punct) relative clause marked off both sides
    **Apply:** `John.9.13` la: `eum` → `eum,`

174. **9:16** (punct) no comma before acc+inf; cum clause marked off
    **Apply:** `John.9.16` la: `dīcere,` → `dīcere`
    **Apply:** `John.9.16` la: `Ita` → `Ita,`

175. **9:18** (punct, para) no comma inside et … et nor before the verb; relative marked off; new scene (the parents), NRSVue breaks here
    **Apply:** `John.9.18` la: `\v 18` → `\p \v 18`
    **Apply:** `John.9.18` la: `fuisse,` → `fuisse`
    **Apply:** `John.9.18` la: `dispexisse,` → `dispexisse`
    **Apply:** `John.9.18` la: `parentēs` → `parentēs,`

176. **9:19** (punct) comma before ut completing fit
    **Apply:** `John.9.19` la: `ergō` → `ergō,`

177. **9:20** (punct) no comma before et joining two acc+inf of scīmus; verse-final colon → ; (contrast with 21)
    **Apply:** `John.9.20` la: `nostrum,` → `nostrum`
    **Apply:** `John.9.20` la: `scīmus:` → `scīmus;`

178. **9:21** (punct) colons → ; . ;
    **Apply:** `John.9.21` la: `nescīmus: aut` → `nescīmus; aut`
    **Apply:** `John.9.21` la: `nescīmus: ipse` → `nescīmus. Ipse`
    **Apply:** `John.9.21` la: `interrogāte:` → `interrogāte;`

179. **9:23** (punct) no comma before acc+inf; colon → ;
    **Apply:** `John.9.23` la: `parentēs,` → `parentēs`
    **Apply:** `John.9.23` la: `esse:` → `esse;`

180. **9:24** (punct) colon → ;
    **Apply:** `John.9.24` la: `glōriam:` → `glōriam;`

181. **9:25** (punct) colon → ;; colon before the explanation ūnum leads up to
    **Apply:** `John.9.25` la: `“nesciō:` → `“nesciō;`
    **Apply:** `John.9.25` la: `sciō,` → `sciō:`

182. **9:26** (punct) a second direct question: new sentence, capital
    **Apply:** `John.9.26` la: `eī: “quō` → `eī. “Quō`

183. **9:27** (punct) colon → .; capital after ? (flag)
    **Apply:** `John.9.27` la: `audīstis: quid` → `audīstis. Quid`
    **Apply:** `John.9.27` la: `num` → `Num`

184. **9:28** (punct) colon → ;; colon after inquiunt → comma (the sentence goes on)
    **Apply:** `John.9.28` la: `fēcērunt:` → `fēcērunt;`
    **Apply:** `John.9.28` la: `inquiunt:` → `inquiunt,`

185. **9:29** (punct) no comma before acc+inf; colon → ; (contrast); indirect question closed
    **Apply:** `John.9.29` la: `scīmus,` → `scīmus`
    **Apply:** `John.9.29` la: `Deum:` → `Deum;`
    **Apply:** `John.9.29` la: `sit` → `sit,`

186. **9:30** (punct) indirect question marked off
    **Apply:** `John.9.30` la: `nescītis` → `nescītis,`

187. **9:31** (punct) no comma before acc+inf; colon → ;
    **Apply:** `John.9.31` la: `scīmus,` → `scīmus`
    **Apply:** `John.9.31` la: `audīrī:` → `audīrī;`

188. **9:32** (punct) no comma before acc+inf
    **Apply:** `John.9.32` la: `est,` → `est`

189. **9:35** (punct) participle phrase marked off (no comma before its object); note checked, kept
    **Apply:** `John.9.35` la: `Jēsūs audiēns,` → `Jēsūs, audiēns`

190. **9:37** (punct) colon before speech as elsewhere; comma after inquit, sentence goes on; relative marked off
    **Apply:** `John.9.37` la: `Jēsūs,` → `Jēsūs:`
    **Apply:** `John.9.37` la: `inquit:` → `inquit,`
    **Apply:** `John.9.37` la: `est` → `est,`

191. **9:39** (punct) colon inside the ut clause → comma
    **Apply:** `John.9.39` la: `videant:` → `videant,`

192. **9:40** (punct) relative clause marked off both sides
    **Apply:** `John.9.40` la: `Pharisæī` → `Pharisæī,`

193. **9:41** (punct) colon → ;; quia clause marked off; no comma before acc+inf
    **Apply:** `John.9.41` la: `vitiō: nunc` → `vitiō; nunc,`
    **Apply:** `John.9.41` la: `dīcitis,` → `dīcitis`

194. **10:4** (punct) colon → ; (no explanation or speech)
    **Apply:** `John.10.4` la: `viam:` → `viam;`

195. **10:6** (punct) commas off the indirect question and the relative clause
    **Apply:** `John.10.6` la: `intellegerent` → `intellegerent,`
    **Apply:** `John.10.6` la: `ea` → `ea,`

196. **10:7** (punct) no comma before the accusative and infinitive
    **Apply:** `John.10.7` la: `scītōte,` → `scītōte`

197. **10:8** (punct) relative clause marked off both sides
    **Apply:** `John.10.8` la: `Omnēs` → `Omnēs,`

198. **10:10** (punct) commas before the nisi ut and ut clauses
    **Apply:** `John.10.10` la: `venit` → `venit,`
    **Apply:** `John.10.10` la: `vēnī` → `vēnī,`

199. **10:12** (punct) colon → ; (consequence)
    **Apply:** `John.10.12` la: `ovibus:` → `ovibus;`

200. **10:16** (punct) colon → ; (no explanation)
    **Apply:** `John.10.16` la: `ovīlis:` → `ovīlis;`

201. **10:17** (punct) colon before the ut clause → comma
    **Apply:** `John.10.17` la: `pōnō:` → `pōnō,`

202. **10:20** (punct) comma between two main clauses (statement, then question) → ;
    **Apply:** `John.10.20` la: `īnsānit,` → `īnsānit;`

203. **10:21** (punct) colon → ;
    **Apply:** `John.10.21` la: `sunt:` → `sunt;`

204. **10:25** (punct) relative clause marked off; verse-final colon → . (v.26 begins Sed)
    **Apply:** `John.10.25` la: `Opera` → `Opera,`
    **Apply:** `John.10.25` la: `testantur:` → `testantur.`

205. **10:26** (punct) colon before the quoniam clause → comma
    **Apply:** `John.10.26` la: `crēditis:` → `crēditis,`

206. **10:32** (punct) colon → ;
    **Apply:** `John.10.32` la: `ēdidī:` → `ēdidī;`

207. **10:33** (punct) colon → comma (et quod continues ob); cum clause marked off
    **Apply:** `John.10.33` la: `dicta:` → `dicta,`
    **Apply:** `John.10.33` la: `quod` → `quod,`

208. **10:36** (punct) lower case: the sentence runs on from v.35's comma
    **Apply:** `John.10.36` la: `Vōs` → `vōs`

209. **10:37** (punct) verse-final comma → . (v.38 begins Sīn, a new sentence)
    **Apply:** `John.10.37` la: `crēdite,` → `crēdite.`

210. **10:38** (punct) no comma in an et … et list
    **Apply:** `John.10.38` la: `mē,` → `mē`

211. **10:41** (punct) colons → ; and verse-final . (v.42 begins Multīque)
    **Apply:** `John.10.41` la: `veniēbant:` → `veniēbant;`
    **Apply:** `John.10.41` la: `vēra:` → `vēra.`

212. **11:2** (punct) colon before the relative clause → comma
    **Apply:** `John.11.2` la: `exterserat:` → `exterserat,`

213. **11:3** (punct) relative clause marked off
    **Apply:** `John.11.3` la: `eum` → `eum,`
    **Apply:** `John.11.3` la: `amās` → `amās,`

214. **11:5** (punct) no comma before -que joining objects of one verb
    **Apply:** `John.11.5` la: `Martham,` → `Martham`

215. **11:9** (punct) colon before an enim clause → ;
    **Apply:** `John.11.9` la: `offendit:` → `offendit;`

216. **11:13** (punct) colon → ; (contrast)
    **Apply:** `John.11.13` la: `morte:` → `morte;`

217. **11:15** (punct) no comma between the accusative and infinitive object and its verb
    **Apply:** `John.11.15` la: `adfuisse,` → `adfuisse`

218. **11:17** (punct) ubi clause marked off
    **Apply:** `John.11.17` la: `Jēsūs` → `Jēsūs,`

219. **11:20** (punct) ut clause and ablative absolute marked off; verse-final colon → . (v.21 begins Et sīc)
    **Apply:** `John.11.20` la: `Martha` → `Martha,`
    **Apply:** `John.11.20` la: `obviam` → `obviam,`
    **Apply:** `John.11.20` la: `iit:` → `iit.`

220. **11:25** (punct) verse-final colon → . (v.26 begins Et quisquis)
    **Apply:** `John.11.25` la: `revīvīscet:` → `revīvīscet.`

221. **11:27** (punct) no comma before the accusative and infinitive
    **Apply:** `John.11.27` la: `crēdō,` → `crēdō`

222. **11:28** (punct) no comma before the accusative and infinitive
    **Apply:** `John.11.28` la: `dīxit,` → `dīxit`

223. **11:32** (punct) ut clause marked off
    **Apply:** `John.11.32` la: `Marīa` → `Marīa,`

224. **11:33** (punct) ubi clause marked off; no comma before et joining objects of one verb
    **Apply:** `John.11.33` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `John.11.33` la: `plōrantem,` → `plōrantem`

225. **11:36** (punct) ? → ! (quantopere exclaims, not a question)
    **Apply:** `John.11.36` la: `amābat?”` → `amābat!”`

226. **11:38** (punct) participle phrase marked off
    **Apply:** `John.11.38` la: `igitur` → `igitur,`

227. **11:41** (punct) ablative absolute with words of its own marked off
    **Apply:** `John.11.41` la: `Jēsūs` → `Jēsūs,`

228. **11:42** (punct) colon before sed → ;
    **Apply:** `John.11.42` la: `audiās:` → `audiās;`

229. **11:46** (punct) relative clause marked off
    **Apply:** `John.11.46` la: `iīs` → `iīs,`
    **Apply:** `John.11.46` la: `Jēsūs` → `Jēsūs,`

230. **11:48** (punct) colon → ; (consequence)
    **Apply:** `John.11.48` la: `adjungent:` → `adjungent;`

231. **11:50** (punct) no comma before the accusative and infinitive; colon before comparative quam removed; note kept (accurate: SBLGNT ὑμῖν, TR ἡμῖν)
    **Apply:** `John.11.50` la: `cōgitātis,` → `cōgitātis`
    **Apply:** `John.11.50` la: `‘vōbīs’.\f*,` → `‘vōbīs’.\f*`
    **Apply:** `John.11.50` la: `morī:` → `morī`

232. **11:51** (punct) no comma before the accusative and infinitive; verse-final colon → comma (v.52 continues the sentence)
    **Apply:** `John.11.51` la: `est,` → `est`
    **Apply:** `John.11.51` la: `esse:` → `esse,`

233. **11:52** (punct) lower case: continues v.51's sentence
    **Apply:** `John.11.52` la: `Nec` → `nec`

234. **11:55** (para,punct) paragraph: new time (Passover near), NRSVue breaks here; relative clause marked off
    **Apply:** `John.11.55` la: `\v 55` → `\p \v 55`
    **Apply:** `John.11.55` la: `multī` → `multī,`

235. **12:3** (punct) ablative absolute with words of its own marked off
    **Apply:** `John.12.3` la: `vērō` → `vērō,`

236. **12:6** (punct) verse-final colon → . (v.7 begins Tum Jēsūs)
    **Apply:** `John.12.6` la: `portābat:` → `portābat.`

237. **12:7** (punct) inquit set off by commas, not a colon; verse-final comma → ; (v.8 a new main clause with enim); note kept (accurate: TR τετήρηκεν)
    **Apply:** `John.12.7` la: `inquit:` → `inquit,`
    **Apply:** `John.12.7` la: `servet’.\f*,` → `servet’.\f*;`

238. **12:8** (punct) colon before at → ;
    **Apply:** `John.12.8` la: `vōbīscum:` → `vōbīscum;`

239. **12:15** (punct) vocative marked off
    **Apply:** `John.12.15` la: `metue` → `metue,`

240. **12:16** (punct) colon before sed → ;; no comma in an et … et list
    **Apply:** `John.12.16` la: `discipulī:` → `discipulī;`
    **Apply:** `John.12.16` la: `scrīpta,` → `scrīpta`

241. **12:17** (punct) relative clause closed before the cum clause
    **Apply:** `John.12.17` la: `adfuerant` → `adfuerant,`

242. **12:20** (punct) relative clause marked off
    **Apply:** `John.12.20` la: `iīs` → `iīs,`
    **Apply:** `John.12.20` la: `ascenderant` → `ascenderant,`

243. **12:21** (punct) relative clause marked off
    **Apply:** `John.12.21` la: `eum quī` → `eum, quī`

244. **12:24** (punct) colon → ; (contrast)
    **Apply:** `John.12.24` la: `manet:` → `manet;`

245. **12:25** (punct) colon → ;
    **Apply:** `John.12.25` la: `perdet:` → `perdet;`

246. **12:26** (punct) colon → ;
    **Apply:** `John.12.26` la: `sequātur:` → `sequātur;`

247. **12:27** (punct) colons → ; (no explanation; before sed)
    **Apply:** `John.12.27` la: `animus:` → `animus;`
    **Apply:** `John.12.27` la: `hōrā:` → `hōrā;`

248. **12:28** (punct) vocative marked off
    **Apply:** `John.12.28` la: `Pater` → `Pater,`

249. **12:29** (punct) relative clause marked off
    **Apply:** `John.12.29` la: `hominum` → `hominum,`

250. **12:31** (punct) colon → ;; verse-final colon → . (v.32 begins Et ego)
    **Apply:** `John.12.31` la: `jūdicium:` → `jūdicium;`
    **Apply:** `John.12.31` la: `forās:` → `forās.`

251. **12:32** (punct) sī clause marked off
    **Apply:** `John.12.32` la: `ego` → `ego,`

252. **12:34** (punct) no comma before the accusatives and infinitives; colon → ;; capital after ? (flag)
    **Apply:** `John.12.34` la: `disciplīnā,` → `disciplīnā`
    **Apply:** `John.12.34` la: `permānsūrum:` → `permānsūrum;`
    **Apply:** `John.12.34` la: `dīcās,` → `dīcās`
    **Apply:** `John.12.34` la: `quis` → `Quis`

253. **12:35** (punct) dum clause and indirect question marked off; colon before quoniam → comma
    **Apply:** `John.12.35` la: `Ambulāte` → `Ambulāte,`
    **Apply:** `John.12.35` la: `tenebræ:` → `tenebræ,`
    **Apply:** `John.12.35` la: `nescit` → `nescit,`

254. **12:37** (punct) verse-final colon → comma: v.38's ut clause depends on it
    **Apply:** `John.12.37` la: `crēdēbant:` → `crēdēbant,`

255. **12:38** (punct) lower case ut (continues v.37); cum clause marked off; capital after ? (flag)
    **Apply:** `John.12.38` la: `Ut` → `ut`
    **Apply:** `John.12.38` la: `fieret` → `fieret,`
    **Apply:** `John.12.38` la: `et Jōvæ` → `Et Jōvæ`

256. **12:42** (punct) colon after the tametsī clause → comma
    **Apply:** `John.12.42` la: `crēdidērunt:` → `crēdidērunt,`

257. **12:43** (punct) no comma before comparative quam
    **Apply:** `John.12.43` la: `hominum,` → `hominum`

258. **12:44** (para,punct) paragraph: a new speech, not an answer (NRSVue heading); relative clause marked off; verse-final colon → . (v.45 begins Et quī)
    **Apply:** `John.12.44` la: `\v 44` → `\p \v 44`
    **Apply:** `John.12.44` la: `eum` → `eum,`
    **Apply:** `John.12.44` la: `mīsit:` → `mīsit.`

259. **12:45** (punct) relative clause marked off
    **Apply:** `John.12.45` la: `videt quī` → `videt, quī`

260. **12:48** (punct) relative clause marked off
    **Apply:** `John.12.48` la: `habet` → `habet,`

261. **12:49** (punct) verse-final colon → . (v.50 begins Et sciō)
    **Apply:** `John.12.49` la: `sim:` → `sim.`

262. **13:2** (punct) verse-final colon inside the sentence (main verb surgit 13:4) → comma
    **Apply:** `John.13.2` la: `prōderet:` → `prōderet,`

263. **13:3** (punct) sentence runs on from 13:2: Sciēns → sciēns
    **Apply:** `John.13.3` la: `Sciēns` → `sciēns`

264. **13:10** (punct) 2.4 comma before the nisi ut clause
    **Apply:** `John.13.10` la: `est nisi` → `est, nisi`

265. **13:11** (punct) two main clauses run together → ; no comma before the accusative and infinitive
    **Apply:** `John.13.11` la: `prōditōrem` → `prōditōrem;`
    **Apply:** `John.13.11` la: `dīcēbat,` → `dīcēbat`

266. **13:12** (punct) ablative absolute marked off; comma before the indirect question
    **Apply:** `John.13.12` la: `vestibus` → `vestibus,`
    **Apply:** `John.13.12` la: `“Intellegitis` → `“Intellegitis,`

267. **13:15** (punct) quemadmodum clause inside the ut clause marked off both sides
    **Apply:** `John.13.15` la: `ut` → `ut,`

268. **13:16** (punct) comma before the relative clause
    **Apply:** `John.13.16` la: `major quī` → `major, quī`

269. **13:18** (punct) commas off the indirect question, the ut clause after oportet and the relative quod
    **Apply:** `John.13.18` la: `sciō` → `sciō,`
    **Apply:** `John.13.18` la: `oportet` → `oportet,`
    **Apply:** `John.13.18` la: `fīat` → `fīat,`

270. **13:19** (punct) colon before the dependent ut clause → comma; cum clause marked off
    **Apply:** `John.13.19` la: `fīat: ut` → `fīat, ut,`

271. **13:21** (para, punct) new scene after the speech (NRSVue begins a section here); comma moved off the subject to the participle phrase; none before the accusative and infinitive, one before ut
    **Apply:** `John.13.21` la: `\v 21` → `\p \v 21`
    **Apply:** `John.13.21` la: `locūtus Jēsūs,` → `locūtus, Jēsūs`
    **Apply:** `John.13.21` la: `scītōte,` → `scītōte`
    **Apply:** `John.13.21` la: `esse` → `esse,`

272. **13:22** (punct) comma before the indirect question
    **Apply:** `John.13.22` la: `dubitantēs` → `dubitantēs,`

273. **13:24** (punct) comma before the indirect question
    **Apply:** `John.13.24` la: `scīscitārētur` → `scīscitārētur,`

274. **13:26** (punct) verse-final colon; 13:27 begins a sentence → .
    **Apply:** `John.13.26` la: `dat:` → `dat.`

275. **13:29** (punct) comma before the relative quæ
    **Apply:** `John.13.29` la: `emeret` → `emeret,`

276. **13:30** (punct) simul ac clause marked off; verse-final colon before the new paragraph → .
    **Apply:** `John.13.30` la: `ille` → `ille,`
    **Apply:** `John.13.30` la: `esset:` → `esset.`

277. **13:35** (punct) no comma before the accusative and infinitive
    **Apply:** `John.13.35` la: `omnēs,` → `omnēs`

278. **13:36** (punct) colon before sed (contrast) → ;
    **Apply:** `John.13.36` la: `sequī:` → `sequī;`

279. **13:37** (punct) capital after ?
    **Apply:** `John.13.37` la: `animam` → `Animam`

280. **13:38** (punct) no comma before the accusative and infinitive
    **Apply:** `John.13.38` la: `cōnfirmō,` → `cōnfirmō`

281. **14:2** (punct) colon between clauses joined in sense → ;
    **Apply:** `John.14.2` la: `sunt:` → `sunt;`

282. **14:3** (punct) ubi clause marked off both sides
    **Apply:** `John.14.3` la: `ut` → `ut,`

283. **14:6** (punct) no commas in an et … et list
    **Apply:** `John.14.6` la: `via,` → `via`
    **Apply:** `John.14.6` la: `vēritās,` → `vēritās`

284. **14:9** (punct) colon before a new question → .; ut clause marked off; colon before the quoted words
    **Apply:** `John.14.9` la: `vīdit: quī fit` → `vīdit. Quī fit,`
    **Apply:** `John.14.9` la: `dīcās,` → `dīcās:`

285. **14:10** (punct) no comma before the accusative and infinitive or in the et … et list; colon before sed → ;
    **Apply:** `John.14.10` la: `crēdis,` → `crēdis`
    **Apply:** `John.14.10` la: `Patre,` → `Patre`
    **Apply:** `John.14.10` la: `dīcō:` → `dīcō;`

286. **14:11** (punct) no comma before the accusative and infinitive or in the et … et list; colon → ;
    **Apply:** `John.14.11` la: `mihi,` → `mihi`
    **Apply:** `John.14.11` la: `Patre,` → `Patre`
    **Apply:** `John.14.11` la: `esse:` → `esse;`

287. **14:12** (punct) verse-final colon; 14:13 begins a sentence → .
    **Apply:** `John.14.12` la: `proficīscor:` → `proficīscor.`

288. **14:13** (punct) comma before the ut clause
    **Apply:** `John.14.13` la: `faciam` → `faciam,`

289. **14:17** (punct) apposition to cōnfirmātōrem 14:16 (1573 scilicet); colon before at → ;; colon before the quoniam clause → comma
    **Apply:** `John.14.17` la: `Scīlicet` → `scīlicet`
    **Apply:** `John.14.17` la: `cognōscit:` → `cognōscit;`
    **Apply:** `John.14.17` la: `cognōscitis:` → `cognōscitis,`

290. **14:18** (punct) colon between contrasting clauses → ;
    **Apply:** `John.14.18` la: `pūpillōs:` → `pūpillōs;`

291. **14:19** (punct) colon before at → ;
    **Apply:** `John.14.19` la: `mundus:` → `mundus;`

292. **14:20** (punct) no comma before the accusative and infinitive or in the et … et list
    **Apply:** `John.14.20` la: `intellegētis,` → `intellegētis`
    **Apply:** `John.14.20` la: `meō,` → `meō`
    **Apply:** `John.14.20` la: `mē,` → `mē`

293. **14:21** (punct) comma before the relative; colon → ;
    **Apply:** `John.14.21` la: `est` → `est,`
    **Apply:** `John.14.21` la: `meō:` → `meō;`

294. **14:24** (punct) comma before the relative
    **Apply:** `John.14.24` la: `Patris` → `Patris,`

295. **14:26** (punct) comma before the relative
    **Apply:** `John.14.26` la: `revocābit` → `revocābit,`

296. **14:28** (punct) comma before the indirect question; none before the accusatives and infinitives
    **Apply:** `John.14.28` la: `Audīstis` → `Audīstis,`
    **Apply:** `John.14.28` la: `vōbīs,` → `vōbīs`
    **Apply:** `John.14.28` la: `dīxissem,` → `dīxissem`

297. **14:29** (punct) priusquam and cum clauses marked off
    **Apply:** `John.14.29` la: `vōbīs` → `vōbīs,`
    **Apply:** `John.14.29` la: `ut` → `ut,`

298. **14:31** (punct) no comma before the accusative and infinitive; colon between the two infinitives removed; ut clause marked off
    **Apply:** `John.14.31` la: `est,` → `est`
    **Apply:** `John.14.31` la: `Patrem: et` → `Patrem et,`

299. **15:3** (punct) comma before the relative
    **Apply:** `John.15.3` la: `sermōnem` → `sermōnem,`

300. **15:4** (punct) colon between the quemadmodum clause and its sīc main clause → comma
    **Apply:** `John.15.4` la: `vīte:` → `vīte,`

301. **15:5** (punct) colon before the dependent sīquidem clause → comma
    **Apply:** `John.15.5` la: `frūctum:` → `frūctum,`

302. **15:10** (punct) colon before the dependent ut (as) clause → comma
    **Apply:** `John.15.10` la: `meō:` → `meō,`

303. **15:13** (punct) no comma before comparative quam
    **Apply:** `John.15.13` la: `est,` → `est`

304. **15:14** (punct) comma before the relative
    **Apply:** `John.15.14` la: `fēceritis` → `fēceritis,`

305. **15:15** (punct) comma before the indirect question
    **Apply:** `John.15.15` la: `nescit` → `nescit,`

306. **15:16** (punct) quidquid clause after ut marked off both sides
    **Apply:** `John.15.16` la: `ut quidquid` → `ut, quidquid`

307. **15:18** (punct) comma before the quod clause
    **Apply:** `John.15.18` la: `cognōscite` → `cognōscite,`

308. **15:20** (punct) colon between parallel clauses → ; and lowercase sī
    **Apply:** `John.15.20` la: `persequentur: Sī` → `persequentur; sī`

309. **15:21** (punct) colon before the dependent quoniam clause → comma; relative marked off
    **Apply:** `John.15.21` la: `meum:` → `meum,`
    **Apply:** `John.15.21` la: `eum quī` → `eum, quī`

310. **16:2** (punct) colon → ; (no speech, list or lead-up); relative quī marked off both sides
    **Apply:** `John.16.2` la: `collēgiīs:` → `collēgiīs;`
    **Apply:** `John.16.2` la: `omnēs` → `omnēs,`

311. **16:4** (punct) cum clause marked off both sides
    **Apply:** `John.16.4` la: `ut cum` → `ut, cum`

312. **16:5** (punct) relative quī marked off; colon → ; (contrast); verse-final colon → . (v6 begins a sentence)
    **Apply:** `John.16.5` la: `eum` → `eum,`
    **Apply:** `John.16.5` la: `mīsit:` → `mīsit;`
    **Apply:** `John.16.5` la: `proficīscar:` → `proficīscar.`

313. **16:7** (punct) comma splice before nisi enim → . (new sentence, as the Greek)
    **Apply:** `John.16.7` la: `discēdam, nisi` → `discēdam. Nisi`

314. **16:8** (punct) ubi clause marked off; no comma before et joining phrases that share a verb
    **Apply:** `John.16.8` la: `ille` → `ille,`
    **Apply:** `John.16.8` la: `peccātō,` → `peccātō`
    **Apply:** `John.16.8` la: `jūstitiā,` → `jūstitiā`

315. **16:10** (punct) verse-final colon → . (v11 begins a sentence, like v9)
    **Apply:** `John.16.10` la: `amplius:` → `amplius.`

316. **16:13** (punct) relative quæcumque clause marked off
    **Apply:** `John.16.13` la: `audierit` → `audierit,`

317. **16:15** (punct) colon → ; (consequence)
    **Apply:** `John.16.15` la: `sunt:` → `sunt;`

318. **16:19** (punct) participle phrase marked off; no comma before acc. + inf. (eōs velle, vōs … vīsūrōs)
    **Apply:** `John.16.19` la: `Jēsūs intellegēns,` → `Jēsūs, intellegēns`
    **Apply:** `John.16.19` la: `dīxī,` → `dīxī`

319. **16:20** (punct) second colon → ; (contrast)
    **Apply:** `John.16.20` la: `lætābitur:` → `lætābitur;`

320. **16:21** (punct) dum clause marked off; colon → ; (contrast)
    **Apply:** `John.16.21` la: `Mulier` → `Mulier,`
    **Apply:** `John.16.21` la: `vēnerit:` → `vēnerit;`

321. **16:22** (punct) colon → ; (contrast); verse-final colon → . (v23 begins a sentence)
    **Apply:** `John.16.22` la: `estis:` → `estis;`
    **Apply:** `John.16.22` la: `ēripiet:` → `ēripiet.`

322. **16:24** (punct) colon → ;
    **Apply:** `John.16.24` la: `petīstis:` → `petīstis;`

323. **16:26** (punct) no comma before acc. + inf.; verse-final colon → . (v27 begins a sentence)
    **Apply:** `John.16.26` la: `prōmittō,` → `prōmittō`
    **Apply:** `John.16.26` la: `Patrem:` → `Patrem.`

324. **16:30** (punct) no comma before acc. + inf.; ut clause marked off
    **Apply:** `John.16.30` la: `scīmus,` → `scīmus`
    **Apply:** `John.16.30` la: `scīre,` → `scīre`
    **Apply:** `John.16.30` la: `esse` → `esse,`

325. **16:33** (punct) colon → ; (contrast)
    **Apply:** `John.16.33` la: `cruciātū:` → `cruciātū;`

326. **17:1** (punct) ablative absolute marked off; verse-final colon → comma (v2 continues the sentence, as the Greek)
    **Apply:** `John.17.1` la: `oculīs` → `oculīs,`
    **Apply:** `John.17.1` la: `inlūstret:` → `inlūstret,`

327. **17:2** (punct) continues v1: lower-case quemadmodum; relative quōscumque clause marked off
    **Apply:** `John.17.2` la: `Quemadmodum` → `quemadmodum`
    **Apply:** `John.17.2` la: `ut` → `ut,`

328. **17:4** (punct) relative quod marked off; verse-final colon → . (v5 begins a sentence)
    **Apply:** `John.17.4` la: `absolvī` → `absolvī,`
    **Apply:** `John.17.4` la: `mandāverās:` → `mandāverās.`

329. **17:5** (punct) vocative marked off
    **Apply:** `John.17.5` la: `mē` → `mē,`

330. **17:9** (punct) relative quōs marked off
    **Apply:** `John.17.9` la: `iīs quōs` → `iīs, quōs`

331. **17:10** (punct) colon → ;
    **Apply:** `John.17.10` la: `sunt:` → `sunt;`

332. **17:11** (punct) relative quōs marked off
    **Apply:** `John.17.11` la: `eōs` → `eōs,`

333. **17:14** (punct) colon before a dependent quemadmodum clause → comma
    **Apply:** `John.17.14` la: `sunt:` → `sunt,`

334. **17:15** (punct) ut clause completing ōrō marked off
    **Apply:** `John.17.15` la: `ōrō` → `ōrō,`

335. **17:20** (punct) relative quī marked off
    **Apply:** `John.17.20` la: `iīs` → `iīs,`

336. **17:23** (punct) no comma before acc. + inf., nor before et joining the two that share cognōscat
    **Apply:** `John.17.23` la: `mundus,` → `mundus`
    **Apply:** `John.17.23` la: `missum,` → `missum`

337. **17:24** (punct) ut clause completing volō and ubi clause marked off; colon before ut clause → comma
    **Apply:** `John.17.24` la: `volō ut` → `volō, ut,`
    **Apply:** `John.17.24` la: `mēcum:` → `mēcum,`

338. **17:26** (punct) colon before a ut clause → comma
    **Apply:** `John.17.26` la: `dēclārābō:` → `dēclārābō,`

339. **18:3** (punct) ablative absolute marked off; no comma before et joining words that share a verb
    **Apply:** `John.18.3` la: `Jūdās` → `Jūdās,`
    **Apply:** `John.18.3` la: `fūnālibus,` → `fūnālibus`

340. **18:4** (punct) participle phrase and relative quæ marked off
    **Apply:** `John.18.4` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `John.18.4` la: `omnia` → `omnia,`

341. **18:8** (punct) no comma before acc. + inf.
    **Apply:** `John.18.8` la: `vōbīs,` → `vōbīs`

342. **18:11** (punct) relative quod clause marked off
    **Apply:** `John.18.11` la: `ut` → `ut,`

343. **18:15** (punct) no comma before et joining the two subjects; colon → . before the connecting relative (a new sentence, as the Greek)
    **Apply:** `John.18.15` la: `Petrus,` → `Petrus`
    **Apply:** `John.18.15` la: `discipulus: quī` → `discipulus. Quī`

344. **18:16** (punct) ut clause marked off
    **Apply:** `John.18.16` la: `jānitrīce` → `jānitrīce,`
    **Apply:** `John.18.16` la: `intrōmitteret` → `intrōmitteret,`

345. **18:18** (punct) colon → ; (flag: the parenthesis kept)
    **Apply:** `John.18.18` la: `calefīēbant:` → `calefīēbant;`

346. **18:19** (punct) the participle phrase runs into v20's main verb (sīc respondit): stray comma after Jēsūs off; verse-final . → comma
    **Apply:** `John.18.19` la: `Jēsūs,` → `Jēsūs`
    **Apply:** `John.18.19` la: `doctrīnā.` → `doctrīnā,`

347. **18:20** (punct) continues v19: lower-case sīc; colon → ; ; no comma before atque joining words that share docuī
    **Apply:** `John.18.20` la: `Sīc` → `sīc`
    **Apply:** `John.18.20` la: `sum:` → `sum;`
    **Apply:** `John.18.20` la: `docuī,` → `docuī`

348. **18:21** (punct) flag: capital after ?; relative quī marked off
    **Apply:** `John.18.21` la: `interrogā eōs` → `Interrogā eōs,`

349. **18:23** (punct) colon → ; (contrast)
    **Apply:** `John.18.23` la: `malō:` → `malō;`

350. **18:28** (punct) colon → ; (note checked: at its word, accurate, needed)
    **Apply:** `John.18.28` la: `esset:` → `esset;`

351. **18:32** (punct) indirect question marked off
    **Apply:** `John.18.32` la: `significāns` → `significāns,`

352. **18:34** (punct) no comma before an
    **Apply:** `John.18.34` la: `dīcis,` → `dīcis`

353. **18:37** (punct) ut clause marked off
    **Apply:** `John.18.37` la: `“Est` → `“Est,`

354. **19:1** (punct) verse-final colon, narrative goes on with a new sentence (Et mīlitēs) → .
    **Apply:** `John.19.1` la: `verberāvit:` → `verberāvit.`

355. **19:3** (punct) comma before the vocative
    **Apply:** `John.19.3` la: `“Salvē` → `“Salvē,`

356. **19:4** (punct) no comma before the accusative and infinitive
    **Apply:** `John.19.4` la: `sciātis,` → `sciātis`

357. **19:10** (punct) no comma before vel joining two gerunds
    **Apply:** `John.19.10` la: `fīgendī,` → `fīgendī`

358. **19:13** (punct) relative clause marked off; verse-final colon → . (14 begins Cum)
    **Apply:** `John.19.13` la: `locō` → `locō,`
    **Apply:** `John.19.13` la: `Gabbatha:` → `Gabbatha.`

359. **19:16** (punct) verse-final colon → . (17 begins Isque)
    **Apply:** `John.19.16` la: `abdūxērunt:` → `abdūxērunt.`

360. **19:17** (punct) participle phrase marked off
    **Apply:** `John.19.17` la: `Isque` → `Isque,`

361. **19:19** (punct) relative clause quem … imposuit closed before in quō
    **Apply:** `John.19.19` la: `imposuit` → `imposuit,`

362. **19:20** (punct) cum clause closed after the parenthesis; no comma before et ending the list
    **Apply:** `John.19.20` la: `Græcē,` → `Græcē`
    **Apply:** `John.19.20` la: `Latīnē)` → `Latīnē),`

363. **19:26** (punct) participle phrase marked off; relative marked off; no comma before et joining two objects
    **Apply:** `John.19.26` la: `igitur` → `igitur,`
    **Apply:** `John.19.26` la: `mātrem,` → `mātrem`
    **Apply:** `John.19.26` la: `discipulum` → `discipulum,`

364. **19:28** (punct) relative quod scrīptum erat marked off
    **Apply:** `John.19.28` la: `perficerētur` → `perficerētur,`

365. **19:29** (punct) no comma before et joining two participles of one object, none between object and verb
    **Apply:** `John.19.29` la: `spongiam,` → `spongiam`
    **Apply:** `John.19.29` la: `adfīxam,` → `adfīxam`

366. **19:30** (punct) ablative absolute marked off both sides
    **Apply:** `John.19.30` la: `Jēsūs` → `Jēsūs,`

367. **19:31** (punct) nē clause closed after the parenthesis
    **Apply:** `John.19.31` la: `Sabbatī)` → `Sabbatī),`

368. **19:33** (punct) verse-final colon → . (34 begins Sed)
    **Apply:** `John.19.33` la: `crūra:` → `crūra.`

369. **19:39** (punct) participle phrase marked off
    **Apply:** `John.19.39` la: `adierat)` → `adierat),`

370. **20:2** (punct) no comma before atque joining two objects of one verb; indirect question marked off
    **Apply:** `John.20.2` la: `Petrum,` → `Petrum`
    **Apply:** `John.20.2` la: `scīmus` → `scīmus,`

371. **20:3** (punct) no comma before et joining two subjects, none between subject and verb
    **Apply:** `John.20.3` la: `Petrus,` → `Petrus`
    **Apply:** `John.20.3` la: `discipulus,` → `discipulus`

372. **20:6** (punct) participle phrase eum sequēns marked off
    **Apply:** `John.20.6` la: `Petrus` → `Petrus,`
    **Apply:** `John.20.6` la: `sequēns` → `sequēns,`

373. **20:9** (punct) no comma before the accusative and infinitive
    **Apply:** `John.20.9` la: `intellegēbant,` → `intellegēbant`

374. **20:13** (punct) vocative marked off; indirect question marked off
    **Apply:** `John.20.13` la: `“Mulier` → `“Mulier,`
    **Apply:** `John.20.13` la: `sciō` → `sciō,`

375. **20:14** (punct) colon before a participle phrase (no speech, explanation or list) → ,
    **Apply:** `John.20.14` la: `Jēsum:` → `Jēsum,`

376. **20:15** (punct) participle phrase marked off; indirect question marked off
    **Apply:** `John.20.15` la: `Illa` → `Illa,`
    **Apply:** `John.20.15` la: `mihi` → `mihi,`

377. **20:17** (punct) no comma before the accusative and infinitive
    **Apply:** `John.20.17` la: `dīcitō,` → `dīcitō`

378. **20:18** (punct) no comma before the accusative and infinitive
    **Apply:** `John.20.18` la: `discipulīs,` → `discipulīs`

379. **20:20** (punct) ablative absolute marked off
    **Apply:** `John.20.20` la: `discipulī` → `discipulī,`
    **Apply:** `John.20.20` la: `Dominō` → `Dominō,`

380. **20:23** (punct) colon between two contrasted main clauses → ;
    **Apply:** `John.20.23` la: `erunt:` → `erunt;`

381. **20:24** (punct) detached apposition marked off; quandō clause marked off
    **Apply:** `John.20.24` la: `autem` → `autem,`
    **Apply:** `John.20.24` la: `iīs` → `iīs,`

382. **20:25** (punct) no comma before the accusative and infinitive
    **Apply:** `John.20.25` la: `dīxērunt,` → `dīxērunt`

383. **20:27** (punct) colons between joined commands (no explanation or list) → ;
    **Apply:** `John.20.27` la: `manūs:` → `manūs;`
    **Apply:** `John.20.27` la: `admovē:` → `admovē;`

384. **20:28** (punct) no comma before et joining two nouns
    **Apply:** `John.20.28` la: `meus,` → `meus`

385. **20:29** (punct) colon (no explanation) → ; between contrasted clauses
    **Apply:** `John.20.29` la: `“crēdis:` → `“crēdis;`

386. **21:2** (punct) list items with commas of their own: colons → ;
    **Apply:** `John.21.2` la: `appellātur:` → `appellātur;`
    **Apply:** `John.21.2` la: `Galilææ:` → `Galilææ;`

387. **21:3** (punct) no comma before the accusative and infinitive (twice)
    **Apply:** `John.21.3` la: `dīcit,` → `dīcit`
    **Apply:** `John.21.3` la: `dīxērunt,` → `dīxērunt`

388. **21:8** (punct) no comma before comparative quam; participle phrase marked off after the parenthesis
    **Apply:** `John.21.8` la: `terrā,` → `terrā`
    **Apply:** `John.21.8` la: `cubitōs)` → `cubitōs),`

389. **21:11** (punct) colon (no explanation or list) → ;
    **Apply:** `John.21.11` la: `tribus:` → `tribus;`

390. **21:12** (punct) indirect question marked off
    **Apply:** `John.21.12` la: `percontārī` → `percontārī,`

391. **21:15** (punct) postquam clause marked off; vocative marked off; indirect clause tē ut dīligam marked off
    **Apply:** `John.21.15` la: `Deinde` → `Deinde,`
    **Apply:** `John.21.15` la: `“Etiam` → `“Etiam,`
    **Apply:** `John.21.15` la: `scīs` → `scīs,`

392. **21:16** (punct) indirect clause marked off
    **Apply:** `John.21.16` la: `scīs` → `scīs,`

393. **21:17** (punct) participle phrase marked off, no comma before its accusative and infinitive; vocative marked off; indirect clause marked off
    **Apply:** `John.21.17` la: `Petrus` → `Petrus,`
    **Apply:** `John.21.17` la: `ferēns,` → `ferēns`
    **Apply:** `John.21.17` la: `“Domine` → `“Domine,`
    **Apply:** `John.21.17` la: `scīs` → `scīs,`

394. **21:18** (punct) relative clauses quō … marked off
    **Apply:** `John.21.18` la: `ībās` → `ībās,`
    **Apply:** `John.21.18` la: `dūcetque` → `dūcetque,`

395. **21:19** (punct) indirect question marked off
    **Apply:** `John.21.19` la: `significāns` → `significāns,`

396. **21:20** (punct) relative clauses marked off
    **Apply:** `John.21.20` la: `eum` → `eum,`
    **Apply:** `John.21.20` la: `est quī` → `est, quī`

397. **21:22** (punct) dōnec clause marked off
    **Apply:** `John.21.22` la: `manēre` → `manēre,`

398. **21:25** (punct) colon (no explanation or list) → ;
    **Apply:** `John.21.25` la: `Jēsūs:` → `Jēsūs;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

399. **1:21** (para) 2.7 one exchange (19–23): mid-verse \p off ×3; NRSVue none
    **Apply:** `John.1.21` la: `tū?” \p “Nōn sum,”` → `tū?” “Nōn sum,”`
    **Apply:** `John.1.21` la: `\p “Vātēs` → `“Vātēs`
    **Apply:** `John.1.21` la: `\p “Nōn,”` → `“Nōn,”`

400. **1:23** (para) 2.7 John's answer in the same exchange: \p off; NRSVue runs 19–23
    **Apply:** `John.1.23` la: `\p \v 23` → `\v 23`

401. **1:26** (para) 2.7 answer to 25 in one exchange: \p off; NRSVue runs 24–28
    **Apply:** `John.1.26` la: `\p \v 26` → `\v 26`

402. **1:37** (para) 2.7 no turn, the disciples' response in the same scene: \p off; NRSVue runs 35–42
    **Apply:** `John.1.37` la: `\p \v 37` → `\v 37`

403. **1:38** (para) 2.7 answer in a running exchange: mid-verse \p off
    **Apply:** `John.1.38` la: `\p Cui` → `Cui`

404. **1:39** (para) 2.7 Jesus' answer, same exchange: \p off, mid-verse \p off; NRSVue runs 35–42
    **Apply:** `John.1.39` la: `\p \v 39` → `\v 39`
    **Apply:** `John.1.39` la: `\p Et` → `Et`

405. **1:44** (para) 2.7 background aside, no turn: \p off; NRSVue runs 43–51
    **Apply:** `John.1.44` la: `\p \v 44` → `\v 44`

406. **1:46** (para) 2.7 answer to 45, one exchange: \p off, mid-verse \p off
    **Apply:** `John.1.46` la: `\p \v 46` → `\v 46`
    **Apply:** `John.1.46` la: `\p Et` → `Et`

407. **1:48** (para) 2.7 answer to 47 in one exchange (47–51): \p off, mid-verse \p off
    **Apply:** `John.1.48` la: `\p \v 48` → `\v 48`
    **Apply:** `John.1.48` la: `\p Cui` → `Cui`

408. **1:50** (para) 2.7 answer to 49, same exchange: \p off
    **Apply:** `John.1.50` la: `\p \v 50` → `\v 50`

409. **2:4** (para) 2.7 answer to 2:3 in one exchange: \p off; NRSVue runs 1–11
    **Apply:** `John.2.4` la: `\p \v 4` → `\v 4`

410. **2:19** (para) 2.7 answer to 2:18 in one exchange: \p off
    **Apply:** `John.2.19` la: `\p \v 19` → `\v 19`

411. **2:20** (para) 2.7 same exchange: \p off; NRSVue runs 13–22
    **Apply:** `John.2.20` la: `\p \v 20` → `\v 20`

412. **3:3** (para) 2.7 answer to 3:2 in one exchange (1–10): \p off; NRSVue runs 1–10
    **Apply:** `John.3.3` la: `\p \v 3` → `\v 3`

413. **3:5** (para) 2.7 same exchange: \p off
    **Apply:** `John.3.5` la: `\p \v 5` → `\v 5`

414. **3:9** (para) 2.7 same exchange: \p off
    **Apply:** `John.3.9` la: `\p \v 9` → `\v 9`

415. **3:10** (para) 2.7 answer to 3:9, same exchange: \p off
    **Apply:** `John.3.10` la: `\p \v 10` → `\v 10`

416. **3:27** (para) 2.7 answer to 3:26 in one exchange: \p off; NRSVue runs 25–30
    **Apply:** `John.3.27` la: `\p \v 27` → `\v 27`

417. **4:4** (para) 2.7 merged: the same episode (the journey to Sychar); the NRSVue runs 1–6 as one paragraph
    **Apply:** `John.4.4` la: `\p \v 4` → `\v 4`

418. **4:11** (para) 2.7 merged: answer in the exchange
    **Apply:** `John.4.11` la: `\p \v 11` → `\v 11`

419. **4:13** (para) 2.7 merged: answer in the exchange
    **Apply:** `John.4.13` la: `\p \v 13` → `\v 13`

420. **4:15** (para) 2.7 merged: answer in the exchange
    **Apply:** `John.4.15` la: `\p \v 15` → `\v 15`

421. **4:26** (para) 2.7 merged: answer in the exchange
    **Apply:** `John.4.26` la: `\p \v 26` → `\v 26`

422. **4:28** (para) 2.7 merged: the same scene goes on; the NRSVue runs 27–30
    **Apply:** `John.4.28` la: `\p \v 28` → `\v 28`

423. **4:32** (para) 2.7 merged: answer in the exchange (NRSVue 31–38)
    **Apply:** `John.4.32` la: `\p \v 32` → `\v 32`

424. **4:33** (para) 2.7 merged: the same exchange
    **Apply:** `John.4.33` la: `\p \v 33` → `\v 33`

425. **4:48** (para) 2.7 merged: answer in the exchange (NRSVue 46–54)
    **Apply:** `John.4.48` la: `\p \v 48` → `\v 48`

426. **4:53** (para) 2.7 merged: the same episode (NRSVue 46–54)
    **Apply:** `John.4.53` la: `\p \v 53` → `\v 53`

427. **6:59** (para) 2.7 merged: the narrator's close of the synagogue discourse (NRSVue 52–59); the break moves to 6:60
    **Apply:** `John.6.59` la: `\p \v 59` → `\v 59`

428. **6:66** (para) 2.7 break: a new turn (from then on many left); NRSVue 66; moved from 6:67
    **Apply:** `John.6.66` la: `\v 66` → `\p \v 66`

429. **6:67** (para) 2.7 merged: Jesus' question follows the departure (NRSVue 66–71)
    **Apply:** `John.6.67` la: `\p \v 67` → `\v 67`

430. **10:19** (para) paragraph: the speech ends, narrative of the reaction; NRSVue breaks here
    **Apply:** `John.10.19` la: `\v 19` → `\p \v 19`

431. **10:34** (para) no paragraph: an answer in the running exchange of 31–39; NRSVue none
    **Apply:** `John.10.34` la: `\p \v 34` → `\v 34`

432. **19:25** (para) new scene (the women at the cross) after Atque hæc quidem fēcēre mīlitēs; NRSVue breaks here
    **Apply:** `John.19.25` la: `\v 25` → `\p \v 25`

433. **20:10** (para) \p moved to 11: 10 closes the tomb visit, 11 turns to Mary (Marīa vērō); NRSVue breaks at 11
    **Apply:** `John.20.10` la: `\p \v 10` → `\v 10`

434. **20:11** (para) \p moved here from 10 (new episode, NRSVue)
    **Apply:** `John.20.11` la: `\v 11` → `\p \v 11`

435. **20:26** (para) new time (eight days later); NRSVue breaks here
    **Apply:** `John.20.26` la: `\v 26` → `\p \v 26`

436. **21:4** (para) new time (morning) and scene; NRSVue breaks here
    **Apply:** `John.21.4` la: `\v 4` → `\p \v 4`

437. **21:24** (para) the closing attestation turns from the story; NRSVue breaks here
    **Apply:** `John.21.24` la: `\v 24` → `\p \v 24`

## Edge cases, for Nathan

**Decision:** accept 440, 461 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

438. **1:28** (para) edge para: closing note of the same scene, no turn; NRSVue none (24–28)
    **Apply:** `John.1.28` la: `\p \v 28` → `\v 28`

439. **1:32** (para punct) colon before speech (hīs verbīs) high; edge para: \p off, the same day's testimony (NRSVue 29–34 one)
    **Apply:** `John.1.32` la: `\p \v 32` → `\v 32`
    **Apply:** `John.1.32` la: `Jōhannēs.` → `Jōhannēs:`

440. **1:34** (note) edge R: TR/Castellio υἱός, SBLGNT ἐκλεκτός (NRSVue Chosen One, footnotes Son); what is said of Christ; old witnesses divided, hence nōnnūllī
    **Apply:** `John.1.34` la: `Fīlium` → `Fīlium\f + \fr 1:34 \ft Cōdicēs antīquiōrēs nōnnūllī habent ὁ ἐκλεκτὸς τοῦ θεοῦ, ‘Deī ēlēctus’.\f*`

441. **1:51** (punct) 2.5 no comma before the infinitive futūrum esse; ut-clause opened; edge: comma off before et joining two objects of videātis
    **Apply:** `John.1.51` la: `cōnfirmō,` → `cōnfirmō`
    **Apply:** `John.1.51` la: `esse` → `esse,`
    **Apply:** `John.1.51` la: `videātis,` → `videātis`

442. **2:6** (para slip) S: stray soft hyphen (U+00AD) inside ternārumve removed (high); edge para: \p off, the jars are part of the same scene (NRSVue none)
    **Apply:** `John.2.6` la: `\p \v 6` → `\v 6`
    **Apply:** `John.2.6` la: `ter­nārumve` → `ternārumve`

443. **2:9** (para punct) 2.4 indirect question marked off (high); edge para: \p off, the tasting continues the scene (NRSVue none)
    **Apply:** `John.2.9` la: `\p \v 9` → `\v 9`
    **Apply:** `John.2.9` la: `ignārus` → `ignārus,`

444. **2:15** (punct) 2.4 ablative absolute marked off; edge: comma moved from after fānō to after bovēs, so the beasts are driven out (Greek τά τε πρόβατα καὶ τοὺς βόας with ἐξέβαλεν), not poured out with the coins
    **Apply:** `John.2.15` la: `scuticā` → `scuticā,`
    **Apply:** `John.2.15` la: `fānō,` → `fānō`
    **Apply:** `John.2.15` la: `bovēs` → `bovēs,`

445. **3:11** (para punct) edge para: break where the exchange turns into discourse (NRSVue 11), speech reopened with “; colon before the explanation cōnfirmō leads up to; relative clause opened (Castellio's comma before et kept)
    **Apply:** `John.3.11` la: `\v 11 Hoc` → `\p \v 11 “Hoc`
    **Apply:** `John.3.11` la: `cōnfirmō, nōs` → `cōnfirmō: nōs,`

446. **3:33** (punct) edge: Quippe cum (3:34) cannot stand alone as a sentence; . → , so it hangs on cōnsignat
    **Apply:** `John.3.33` la: `cōnsignat.` → `cōnsignat,`

447. **3:34** (punct) edge: joined to 3:33 (capital off); 2.4 relative clause marked off
    **Apply:** `John.3.34` la: `Quippe` → `quippe`
    **Apply:** `John.3.34` la: `is` → `is,`

448. **4:19** (para) 2.7 merged: answer in the same exchange though the woman turns to worship; the NRSVue runs 16–26 (edge: break kept would also be defensible)
    **Apply:** `John.4.19` la: `\p \v 19` → `\v 19`

449. **4:54** (para) 2.7 merged: the narrator's closing comment on the episode; the NRSVue keeps it in 46–54 (edge)
    **Apply:** `John.4.54` la: `\p \v 54` → `\v 54`

450. **5:4** (punct) 2.2 colon → ; (consequence); edge: postquam + accusative with no verb (see report)
    **Apply:** `John.5.4` la: `turbābat:` → `turbābat;`

451. **5:19** (punct, para) 2.7 break: Jesus' discourse begins after the narrative of 16–18 (NRSVue 19); 2.2 colon before the explanation of Illud, the later colon → ; (edge: the colons)
    **Apply:** `John.5.19` la: `\v 19` → `\p \v 19`
    **Apply:** `John.5.19` la: `cōnfirmō,` → `cōnfirmō:`
    **Apply:** `John.5.19` la: `vīderit:` → `vīderit;`

452. **6:9** (slip, punct) S (edge): tamen → tam (for so many, Greek εἰς τοσούτους; tamen makes no sense here), though 1573 and Wikisource both print tamen; 2.5 no comma before et joining objects; colon → , before sed
    **Apply:** `John.6.9` la: `hordeāceōs,` → `hordeāceōs`
    **Apply:** `John.6.9` la: `piscēs:` → `piscēs,`
    **Apply:** `John.6.9` la: `tamen` → `tam`

453. **7:39** (form) decision 52: Sānctus = TR ἅγιον, which SBLGNT omits → bracketed (edge: one word)
    **Apply:** `John.7.39` la: `Sānctus,` → `[Sānctus],`

454. **7:41** (punct) colon → ; between the two parties; verse-final colon → comma, 42 is a quippe cum clause that cannot stand alone
    **Apply:** `John.7.41` la: `Chrīstum:` → `Chrīstum;`
    **Apply:** `John.7.41` la: `negābant:` → `negābant,`

455. **7:42** (punct) lower case after 41's comma; no comma before acc+inf nor before et sharing it; parenthesis → commas round the relative clause (flag)
    **Apply:** `John.7.42` la: `Quippe` → `quippe`
    **Apply:** `John.7.42` la: `habērētur,` → `habērētur`
    **Apply:** `John.7.42` la: `sēmine,` → `sēmine`
    **Apply:** `John.7.42` la: `Bēthlehemā (quō` → `Bēthlehemā, quō`
    **Apply:** `John.7.42` la: `Dāvīd)` → `Dāvīd,`

456. **7:45** (punct, form) indirect question marked off; Pontificēs → pontificēs as 7:32 (edge: capital)
    **Apply:** `John.7.45` la: `Pontificēs` → `pontificēs`
    **Apply:** `John.7.45` la: `illīs` → `illīs,`

457. **7:49** (punct) the attribute ignāra lēgis marked off both sides rather than a comma between subject and verb
    **Apply:** `John.7.49` la: `plēbs` → `plēbs,`
    **Apply:** `John.7.49` la: `est.”` → `est.`

458. **7:53** (para) the bracketed passage begins (NRSVue heading here); edge: leaves 7:53 a one-verse paragraph before 8:1
    **Apply:** `John.7.53` la: `\v 53` → `\p \v 53`

459. **8:28** (punct) no comma before acc+inf; inner colon → comma (sed … loquī still hangs on intellegētis); verse-final colon → comma, 29 goes on with adesse
    **Apply:** `John.8.28` la: `intellegētis,` → `intellegētis`
    **Apply:** `John.8.28` la: `nihil:` → `nihil,`
    **Apply:** `John.8.28` la: `loquī:` → `loquī,`

460. **8:29** (punct, form) lower case, the acc+inf of 28 going on; relative clauses marked off; Pater = TR ὁ πατήρ, which SBLGNT omits → bracketed (decision 52)
    **Apply:** `John.8.29` la: `Eumque` → `eumque,`
    **Apply:** `John.8.29` la: `Pater,` → `[Pater],`
    **Apply:** `John.8.29` la: `semper` → `semper,`
    **Apply:** `John.8.29` la: `sint` → `sint,`

461. **10:29** (note) R: TR ὃς … μείζων (the Father greatest of all); SBLGNT ὃ, NRSVue what the Father gave is greater than all: what is said of God; note?
    **Apply:** `John.10.29` la: `omnium,` → `omnium\f + \fr 10:29 \ft Cōdicēs antīquiōrēs habent ὃ δέδωκέν μοι πάντων μεῖζων ἐστίν, ‘quod mihi dedit Pater, maximum est omnium’.\f*,`

462. **10:39** (para,punct) \p inside the verse removed (\p only before \v); sentence closed so v.40 can open a paragraph
    **Apply:** `John.10.39` la: `\p Sed` → `Sed`
    **Apply:** `John.10.39` la: `manū,` → `manū.`

463. **10:40** (para,punct) paragraph moved here from inside v.39 (new place, as NRSVue); Abiitque begins the sentence
    **Apply:** `John.10.40` la: `\v 40 abiitque` → `\p \v 40 Abiitque`

464. **11:40** (form) printed Dixi ne: the interrogative -ne (short), joined as Gaffiot writes it (cf. 10:21 potestne); nē with a macron is the affirmative particle
    **Apply:** `John.11.40` la: `“Dīxī nē` → `“Dīxīne`

465. **11:54** (para) paragraph: new place (withdrawal to Ephraim); NRSVue breaks here
    **Apply:** `John.11.54` la: `\v 54` → `\p \v 54`

466. **11:57** (punct) Pontificēs → pontificēs (as 11:47); sī clause and indirect question marked off (edge: comma after ut)
    **Apply:** `John.11.57` la: `Pontificēs` → `pontificēs`
    **Apply:** `John.11.57` la: `ut sī` → `ut, sī`
    **Apply:** `John.11.57` la: `scīret` → `scīret,`

467. **13:20** (punct) relative clauses marked off; colon between the clauses → ; (edge: dīcō, → dīcō: before the saying it announces)
    **Apply:** `John.13.20` la: `dīcō,` → `dīcō:`
    **Apply:** `John.13.20` la: `eum quem` → `eum, quem`
    **Apply:** `John.13.20` la: `mīserō` → `mīserō,`
    **Apply:** `John.13.20` la: `accipit:` → `accipit;`
    **Apply:** `John.13.20` la: `accipit quī` → `accipit, quī`

468. **14:5** (para, punct) vocative; indirect question; tantum abest, ut; comma between main clauses → ; (edge: \p dropped, Thomas answers in the running exchange; NRSVue none here)
    **Apply:** `John.14.5` la: `\p \v 5` → `\v 5`
    **Apply:** `John.14.5` la: `“Domine nescīmus` → `“Domine, nescīmus,`
    **Apply:** `John.14.5` la: `proficīscāris,` → `proficīscāris;`
    **Apply:** `John.14.5` la: `abest` → `abest,`

469. **14:8** (para) edge: break moved here from 14:5 (NRSVue's start; Philip's request turns the talk to the Father)
    **Apply:** `John.14.8` la: `\v 8` → `\p \v 8`

470. **14:16** (slip, punct) S: 1573 prints verè (accented adverb), edited vērō does not trace; vērē. Final . → , since 14:17 is in apposition (1573 lowercase scilicet)
    **Apply:** `John.14.16` la: `vērō` → `vērē`
    **Apply:** `John.14.16` la: `maneat.` → `maneat,`

471. **15:26** (para, punct) verse-final colon; 15:27 begins a sentence → . (edge: \p with “ reopened, the turn to the Spirit's witness, NRSVue's start)
    **Apply:** `John.15.26` la: `\v 26 Cum` → `\p \v 26 “Cum`
    **Apply:** `John.15.26` la: `testābitur:` → `testābitur.`

472. **16:12** (para) paragraph: the Spirit of truth's section begins (NRSVue breaks here); speech reopens with “
    **Apply:** `John.16.12` la: `\v 12 Adhūc` → `\p \v 12 “Adhūc`

473. **16:14** (punct) colon before a causal sīquidem clause → comma
    **Apply:** `John.16.14` la: `inlūstrābit:` → `inlūstrābit,`

474. **16:17** (punct) flag: one question, internal ? before itemque → comma; no comma before acc. + inf. after dīcit
    **Apply:** `John.16.17` la: `dīcit,` → `dīcit`
    **Apply:** `John.16.17` la: `sē?` → `sē,`

475. **16:25** (punct,para) colon → ; (contrast) [high]; paragraph: closing section on plain speech (NRSVue breaks here), speech reopens with “ [edge]
    **Apply:** `John.16.25` la: `\v 25 Hæc` → `\p \v 25 “Hæc`
    **Apply:** `John.16.25` la: `sum:` → `sum;`

476. **16:32** (punct) colon → ; (corrective quamquam with a main clause)
    **Apply:** `John.16.32` la: `relinquētis:` → `relinquētis;`

477. **17:12** (form,punct) decision 52: TR's ἐν τῷ κόσμῳ, which SBLGNT omits, bracketed [edge: bracket]; colon → ;; relative quod marked off
    **Apply:** `John.17.12` la: `in mundō` → `[in mundō]`
    **Apply:** `John.17.12` la: `custōdīvī:` → `custōdīvī;`
    **Apply:** `John.17.12` la: `ut` → `ut,`
    **Apply:** `John.17.12` la: `est` → `est,`

478. **17:21** (form,punct) continues v20: lower-case ut; vocative marked off; colon before ut clause → comma; decision 52: TR's ἓν, which SBLGNT omits, bracketed [edge: bracket]
    **Apply:** `John.17.21` la: `Ut` → `ut`
    **Apply:** `John.17.21` la: `tū Pater` → `tū, Pater,`
    **Apply:** `John.17.21` la: `ūnum:` → `[ūnum],`

479. **17:22** (punct) relative clause marked off on its left too [edge: Castellio's interlaced order]
    **Apply:** `John.17.22` la: `quoque` → `quoque,`

480. **17:25** (punct,para) colon → ; (contrast) [high]; paragraph: the prayer's closing address (NRSVue breaks here), “ reopens [edge]
    **Apply:** `John.17.25` la: `\v 25 Pater` → `\p \v 25 “Pater`
    **Apply:** `John.17.25` la: `nōvit:` → `nōvit;`

481. **18:12** (punct,para) no commas between the subjects and their verb [high]; paragraph: the arrest and the hearing before Annas (NRSVue breaks here) [edge]
    **Apply:** `John.18.12` la: `\v 12` → `\p \v 12`
    **Apply:** `John.18.12` la: `cohors,` → `cohors`
    **Apply:** `John.18.12` la: `tribūnus,` → `tribūnus`
    **Apply:** `John.18.12` la: `ministrī,` → `ministrī`

482. **18:33** (punct,para) participle phrase marked off [high]; paragraph: Pilate goes back inside, a new scene (NRSVue breaks here) [edge]
    **Apply:** `John.18.33` la: `\v 33` → `\p \v 33`
    **Apply:** `John.18.33` la: `Pīlātus` → `Pīlātus,`

483. **18:38** (punct) ! → ? : a direct question, no exclamatory word (Greek and NRSVue a question) [edge: Castellio's ! may be meant as scorn]
    **Apply:** `John.18.38` la: `vēritās!”` → `vēritās?”`

484. **19:6** (para, punct) edge: \p removed, the cry answers Pilate's presentation in one running exchange (NRSVue 1–7 one paragraph); ablative absolute marked off
    **Apply:** `John.19.6` la: `\p \v 6` → `\v 6`
    **Apply:** `John.19.6` la: `ministrī` → `ministrī,`
    **Apply:** `John.19.6` la: `vīsō` → `vīsō,`

485. **19:11** (para) edge: \p removed, Jesus' answer within the exchange begun at 8 (NRSVue 8–12 one paragraph)
    **Apply:** `John.19.11` la: `\p \v 11` → `\v 11`

486. **19:23** (punct) edge: colon (no explanation or list) → ; before itemque tunicam (or a comma?)
    **Apply:** `John.19.23` la: `ūnam:` → `ūnam;`

487. **19:24** (punct) no comma before acc+inf; edge: colon before the ut purpose clause → , (no ; or : before a dependent clause); relative quod … habētur marked off
    **Apply:** `John.19.24` la: `sēsē,` → `sēsē`
    **Apply:** `John.19.24` la: `esset:` → `esset,`
    **Apply:** `John.19.24` la: `fieret` → `fieret,`

488. **19:35** (punct) relative quī vīdit marked off; edge: colon (no explanation) → ;
    **Apply:** `John.19.35` la: `idem` → `idem,`
    **Apply:** `John.19.35` la: `vīdit` → `vīdit,`
    **Apply:** `John.19.35` la: `testimōnium:` → `testimōnium;`

489. **20:8** (punct) edge: colon (no explanation) → ; before vīditque
    **Apply:** `John.20.8` la: `monumentum:` → `monumentum;`

490. **20:31** (punct) colon before the dependent utque clause → ,; no comma after the bare participle crēdentēs; edge: Deī Fīlium set off as apposition
    **Apply:** `John.20.31` la: `Chrīstum` → `Chrīstum,`
    **Apply:** `John.20.31` la: `Fīlium:` → `Fīlium,`
    **Apply:** `John.20.31` la: `crēdentēs,` → `crēdentēs`

491. **21:9** (para, punct) no commas in an et … et list; edge: \p (landing, the meal scene; NRSVue breaks here)?
    **Apply:** `John.21.9` la: `\v 9` → `\p \v 9`
    **Apply:** `John.21.9` la: `prūnās,` → `prūnās`
    **Apply:** `John.21.9` la: `impositum,` → `impositum`

492. **21:23** (punct, quote) dōnec clause marked off; edge: before the quotation, comma before sed and colon before the quoted words (was : sed, “)
    **Apply:** `John.21.23` la: `moritūrum: sed,` → `moritūrum, sed:`
    **Apply:** `John.21.23` la: `manēre` → `manēre,`
