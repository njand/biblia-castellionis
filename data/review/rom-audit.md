# Rom: the final audit's changes

Built by `python -m pipeline audit Rom --proposals` from the readers' verses (`data/review/audit/Rom/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **10:15** (form punct) aut continues the alternatives of 10:14 (lower case, as there); capital after ? for Quemadmodum; extat → exstat (Gaffiot exstō; the text has exstat 50 times, extat only here)
    **Apply:** `Rom.10.15` la: `Aut` → `aut`
    **Apply:** `Rom.10.15` la: `quemadmodum extat` → `Quemadmodum exstat`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:3** (punct) colon → , (the apposition runs on into 4)
    **Apply:** `Rom.1.3` la: `attinet:` → `attinet,`

3. **1:4** (punct) continues 3: capital → dēfīnītō; final colon → , (5 is a relative clause)
    **Apply:** `Rom.1.4` la: `Dēfīnītō` → `dēfīnītō`
    **Apply:** `Rom.1.4` la: `noster:` → `noster,`

4. **1:5** (punct) relative clause continues the sentence: Per → per
    **Apply:** `Rom.1.5` la: `Per` → `per`

5. **1:9** (punct) parentheses → commas round the relative clause
    **Apply:** `Rom.1.9` la: `est (quem` → `est, quem`
    **Apply:** `Rom.1.9` la: `colō)` → `colō,`

6. **1:10** (punct) parentheses → commas round the relative clause
    **Apply:** `Rom.1.10` la: `ut (quod` → `ut, quod`
    **Apply:** `Rom.1.10` la: `fīat)` → `fīat,`

7. **1:15** (punct) no comma before the infinitive
    **Apply:** `Rom.1.15` la: `sum,` → `sum`

8. **1:20** (punct) colon before ut → , ; final colon → , (21's quoniam-clause depends on it)
    **Apply:** `Rom.1.20` la: `perspiciuntur:` → `perspiciuntur,`
    **Apply:** `Rom.1.20` la: `inexcūsābilēs:` → `inexcūsābilēs,`

9. **1:22** (punct) verse-final colon → . (23 Et can begin a sentence)
    **Apply:** `Rom.1.22` la: `præstitērunt:` → `præstitērunt.`

10. **1:23** (punct) no commas in an et … et list
    **Apply:** `Rom.1.23` la: `mortālis,` → `mortālis`
    **Apply:** `Rom.1.23` la: `volucrum,` → `volucrum`
    **Apply:** `Rom.1.23` la: `quadrupedum,` → `quadrupedum`

11. **1:24** (punct) final colon → , (25 is a causal quod-clause with no main verb of its own)
    **Apply:** `Rom.1.24` la: `dēturpent:` → `dēturpent,`

12. **1:30** (punct) the list continues after 29's ; : Susurrōnēs → susurrōnēs
    **Apply:** `Rom.1.30` la: `Susurrōnēs,` → `susurrōnēs,`

13. **1:31** (punct) verse-final colon → . (32 Quī begins a sentence)
    **Apply:** `Rom.1.31` la: `immisericordēs:` → `immisericordēs.`

14. **2:2** (punct) no comma before an accusative and infinitive
    **Apply:** `Rom.2.2` la: `autem,` → `autem`

15. **2:3** (punct) parentheses → commas (vocative and its relative clause marked off)
    **Apply:** `Rom.2.3` la: `tū (quī` → `tū, quī`
    **Apply:** `Rom.2.3` la: `eadem)` → `eadem,`

16. **2:5** (punct) no comma before et joining words that share a verb or noun (twice)
    **Apply:** `Rom.2.5` la: `dūritās,` → `dūritās`
    **Apply:** `Rom.2.5` la: `diem,` → `diem`

17. **2:7** (punct) participle phrase marked off on both sides; no commas before -que/et in a list that shares a verb; colon → ; (contrast with 8's autem)
    **Apply:** `Rom.2.7` la: `quī` → `quī,`
    **Apply:** `Rom.2.7` la: `glōriam, honōremque,` → `glōriam honōremque`
    **Apply:** `Rom.2.7` la: `sempiternam:` → `sempiternam;`

18. **2:8** (punct) no comma before et joining words that share a verb
    **Apply:** `Rom.2.8` la: `autem,` → `autem`

19. **2:9** (punct) final , → ; between two verbless main clauses in contrast (10 glōria vērō)
    **Apply:** `Rom.2.9` la: `Jūdæī,` → `Jūdæī;`

20. **2:10** (punct) no commas in an et … et list
    **Apply:** `Rom.2.10` la: `vērō,` → `vērō`
    **Apply:** `Rom.2.10` la: `honōs,` → `honōs`

21. **2:11** (punct) verse-final colon → . (12 Nam begins a sentence)
    **Apply:** `Rom.2.11` la: `discrīmen:` → `discrīmen.`

22. **2:12** (punct) colon → ; between two parallel main clauses
    **Apply:** `Rom.2.12` la: `perībunt:` → `perībunt;`

23. **2:14** (punct) participle phrase marked off on both sides; verse-final colon → . (15 Quī quidem begins a sentence)
    **Apply:** `Rom.2.14` la: `iī` → `iī,`
    **Apply:** `Rom.2.14` la: `sunt:` → `sunt.`

24. **2:18** (punct) final colon → , (19 -que continues the series begun in 17)
    **Apply:** `Rom.2.18` la: `lēge:` → `lēge,`

25. **2:19** (punct) Tibique → tibique (continues 17–18); no comma before an accusative and infinitive
    **Apply:** `Rom.2.19` la: `Tibique persuādēs,` → `tibique persuādēs`

26. **2:21** (punct) capital after ?; no comma before an infinitive
    **Apply:** `Rom.2.21` la: `quī prædicās,` → `Quī prædicās`

27. **2:22** (punct) capital after ?
    **Apply:** `Rom.2.22` la: `quī` → `Quī`

28. **2:28** (punct) colon → ; ; verse-final colon → . (29 Sed begins a sentence)
    **Apply:** `Rom.2.28` la: `est: nec` → `est; nec`
    **Apply:** `Rom.2.28` la: `carne est:` → `carne est.`

29. **2:29** (punct) colon → ; between main clauses; colon before the connecting relative → . (cujus → Cujus)
    **Apply:** `Rom.2.29` la: `est:` → `est;`
    **Apply:** `Rom.2.29` la: `litterīs: cujus` → `litterīs. Cujus`

30. **3:9** (punct) capital after ?; no comma before an accusative and infinitive
    **Apply:** `Rom.3.9` la: `antecellimus?` → `Antecellimus?`
    **Apply:** `Rom.3.9` la: `enim,` → `enim`

31. **3:10** (punct) verse-final colon → . (11 Nōn est begins a sentence)
    **Apply:** `Rom.3.10` la: `quidem:\qt*` → `quidem.\qt*`

32. **3:12** (punct) colon → ; between main clauses
    **Apply:** `Rom.3.12` la: `sunt:\qt*` → `sunt;\qt*`

33. **3:13** (punct) colon → ; between main clauses
    **Apply:** `Rom.3.13` la: `ūtuntur:\qt*` → `ūtuntur;\qt*`

34. **3:14** (punct) verse-final colon → . (15 Pedēs begins a sentence)
    **Apply:** `Rom.3.14` la: `est:\qt*` → `est.\qt*`

35. **3:15** (punct) verse-final colon → . (16 Exitium begins a sentence)
    **Apply:** `Rom.3.15` la: `vēlōcēs:\qt*` → `vēlōcēs.\qt*`

36. **3:16** (punct) verse-final colon → . (17 Et can begin a sentence)
    **Apply:** `Rom.3.16` la: `viīs:\qt*` → `viīs.\qt*`

37. **3:23** (punct) final colon → , (24 jūstificandī agrees with omnēs)
    **Apply:** `Rom.3.23` la: `carent:` → `carent,`

38. **3:24** (punct) Jūstificandī → jūstificandī (continues 23); relative clause marked off; final colon → . (25 Quem, a connecting relative, begins a sentence)
    **Apply:** `Rom.3.24` la: `Jūstificandī` → `jūstificandī`
    **Apply:** `Rom.3.24` la: `līberātiōnem` → `līberātiōnem,`
    **Apply:** `Rom.3.24` la: `Jēsū:` → `Jēsū.`

39. **3:27** (punct) capital after ? (twice; Operum is a new question, not an alternative)
    **Apply:** `Rom.3.27` la: `exclūsa` → `Exclūsa`
    **Apply:** `Rom.3.27` la: `operum?` → `Operum?`

40. **3:28** (punct) no comma before an accusative and infinitive
    **Apply:** `Rom.3.28` la: `ergō,` → `ergō`

41. **3:29** (punct) final . → , (30 Quandoquidem is a dependent clause with no main clause of its own)
    **Apply:** `Rom.3.29` la: `extrāneōrum.` → `extrāneōrum,`

42. **3:30** (punct) Quandoquidem → quandoquidem (with 29); no comma in et … et
    **Apply:** `Rom.3.30` la: `Quandoquidem` → `quandoquidem`
    **Apply:** `Rom.3.30` la: `fidē,` → `fidē`

43. **3:31** (punct) colon → ; (contrast)
    **Apply:** `Rom.3.31` la: `Absit:` → `Absit;`

44. **4:1** (punct) no comma before the accusative and infinitive
    **Apply:** `Rom.4.1` la: `dīcēmus,` → `dīcēmus`

45. **4:10** (punct) capital after ? (a new question); no comma before an; verse-final colon → . (v11 Ac begins a sentence)
    **Apply:** `Rom.4.10` la: `habitam? cum in` → `habitam? Cum in`
    **Apply:** `Rom.4.10` la: `esset,` → `esset`
    **Apply:** `Rom.4.10` la: `præpūtiō:` → `præpūtiō.`

46. **4:17** (punct) colon → , before the relative quī
    **Apply:** `Rom.4.17` la: `Deum:` → `Deum,`

47. **4:18** (punct) no comma before the accusative and infinitive
    **Apply:** `Rom.4.18` la: `crēdidit,` → `crēdidit`

48. **4:19** (punct) verse-final colon → . (v20 Vērum begins a sentence)
    **Apply:** `Rom.4.19` la: `vulvam:` → `vulvam.`

49. **4:20** (punct) verse-final colon → , : v21 is a participle phrase of this sentence
    **Apply:** `Rom.4.20` la: `tribuit:` → `tribuit,`

50. **4:21** (punct) lower case, continuing v20's sentence; no comma before the accusative and infinitive
    **Apply:** `Rom.4.21` la: `Explōrātum habēns,` → `explōrātum habēns`

51. **4:23** (punct) no comma before the (accusative and) infinitive
    **Apply:** `Rom.4.23` la: `sōlum,` → `sōlum`

52. **4:24** (punct) verse-final colon → . (v25 connecting relative Quī Jēsūs begins a sentence)
    **Apply:** `Rom.4.24` la: `mortuīs:` → `mortuīs.`

53. **5:3** (punct) colon → , before the participle phrase (no explanation or speech)
    **Apply:** `Rom.5.3` la: `calamitātibus:` → `calamitātibus,`

54. **5:4** (punct) verse-final colon → . (v5 Spēs autem begins a sentence)
    **Apply:** `Rom.5.4` la: `spem:` → `spem.`

55. **5:9** (punct) participle phrase marked off on both sides
    **Apply:** `Rom.5.9` la: `magis` → `magis,`

56. **5:10** (punct) colon → , closing the sī clause
    **Apply:** `Rom.5.10` la: `mortem:` → `mortem,`

57. **5:13** (punct) inner colon → ; (contrast); verse-final colon → . (v14 Et tamen begins a sentence)
    **Apply:** `Rom.5.13` la: `mundō:` → `mundō;`
    **Apply:** `Rom.5.13` la: `lēx:` → `lēx.`

58. **5:16** (punct) no comma before et joining subjects of one verb; colon → ; before at
    **Apply:** `Rom.5.16` la: `jūdicium,` → `jūdicium`
    **Apply:** `Rom.5.16` la: `cōnsequerētur:` → `cōnsequerētur;`

59. **5:18** (punct) colon → , closing the quemadmodum clause
    **Apply:** `Rom.5.18` la: `damnārentur:` → `damnārentur,`

60. **5:19** (punct) colon → , closing the ut clause
    **Apply:** `Rom.5.19` la: `multī:` → `multī,`

61. **5:20** (punct) inner colon → ; (contrast); verse-final colon → , : v21's ut clause depends on this sentence
    **Apply:** `Rom.5.20` la: `dēlictī:` → `dēlictī;`
    **Apply:** `Rom.5.20` la: `grātia:` → `grātia,`

62. **5:21** (punct) lower case: the purpose clause continues v20's sentence
    **Apply:** `Rom.5.21` la: `Ut` → `ut`

63. **6:1** (punct) capital after ? (a new question, not an alternative)
    **Apply:** `Rom.6.1` la: `manēbimus` → `Manēbimus`

64. **6:4** (punct) colon → , before the purpose clause ut
    **Apply:** `Rom.6.4` la: `sepultī:` → `sepultī,`

65. **6:5** (punct) verse-final colon → , : v6 is a participle phrase of this sentence
    **Apply:** `Rom.6.5` la: `erimus:` → `erimus,`

66. **6:6** (punct) lower case, continuing v5's sentence (comma after illud kept: the accusative and infinitive explains illud)
    **Apply:** `Rom.6.6` la: `Illud` → `illud`

67. **6:8** (punct) verse-final colon → , : v9 is a participle phrase of this sentence
    **Apply:** `Rom.6.8` la: `crēdimus:` → `crēdimus,`

68. **6:9** (punct) lower case, continuing v8; no comma before the accusative and infinitive; participle phrase marked off on both sides
    **Apply:** `Rom.6.9` la: `Scientēs, Chrīstum` → `scientēs Chrīstum,`

69. **6:10** (punct) colon → ; (contrast)
    **Apply:** `Rom.6.10` la: `semel:` → `semel;`

70. **6:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Rom.6.11` la: `exīstimāte,` → `exīstimāte`

71. **6:13** (punct) colon → ; before sed (two commands in contrast)
    **Apply:** `Rom.6.13` la: `præbēte:` → `præbēte;`

72. **6:14** (punct) colon → , before the dependent clause quippe cum
    **Apply:** `Rom.6.14` la: `peccātum:` → `peccātum,`

73. **6:15** (punct) capital after ? (a new question)
    **Apply:** `Rom.6.15` la: `peccābimus,` → `Peccābimus,`

74. **6:17** (punct) verse-final colon → . (v18 Ac begins a sentence)
    **Apply:** `Rom.6.17` la: `est:` → `est.`

75. **6:21** (punct) comma before the relative clause quōrum
    **Apply:** `Rom.6.21` la: `eōrum` → `eōrum,`

76. **6:23** (punct) colon → ; before at (contrast)
    **Apply:** `Rom.6.23` la: `est:` → `est;`

77. **7:8** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Rom.7.8` la: `autem` → `autem,`

78. **7:9** (punct) colon → ; (contrast)
    **Apply:** `Rom.7.9` la: `vīvēbam:` → `vīvēbam;`

79. **7:10** (punct) colon → ; (consequence); participle phrase marked off both sides
    **Apply:** `Rom.7.10` la: `sum:` → `sum;`
    **Apply:** `Rom.7.10` la: `præceptum` → `præceptum,`

80. **7:11** (punct) 2.4 participle phrase marked off (as 7:8)
    **Apply:** `Rom.7.11` la: `enim` → `enim,`
    **Apply:** `Rom.7.11` la: `præceptum dēcēpit` → `præceptum, dēcēpit`

81. **7:13** (punct) colon after Nēquāquam → . (as Minimē. Sed 7:7)
    **Apply:** `Rom.7.13` la: `Nēquāquam: sed` → `Nēquāquam. Sed`

82. **7:14** (punct) no comma before acc.+inf.; colon → ; (contrast)
    **Apply:** `Rom.7.14` la: `enim,` → `enim`
    **Apply:** `Rom.7.14` la: `spīrituālem:` → `spīrituālem;`

83. **7:15** (punct) colon → ; before sed (contrast)
    **Apply:** `Rom.7.15` la: `agō:` → `agō;`

84. **7:18** (punct) no comma before acc.+inf.; colon → ; (contrast)
    **Apply:** `Rom.7.18` la: `enim,` → `enim`
    **Apply:** `Rom.7.18` la: `mihi:` → `mihi;`

85. **7:22** (punct) verse-final colon → . (7:23 begins Sed)
    **Apply:** `Rom.7.22` la: `attinet:` → `attinet.`

86. **8:2** (punct) no comma between subject and verb
    **Apply:** `Rom.8.2` la: `Chrīstō,` → `Chrīstō`

87. **8:5** (punct) colon → ; (contrast)
    **Apply:** `Rom.8.5` la: `sunt:` → `sunt;`

88. **8:6** (punct) colon → ; (contrast); no comma before atque joining words that share a verb; verse-final colon → . (8:7 begins Sīquidem)
    **Apply:** `Rom.8.6` la: `mors:` → `mors;`
    **Apply:** `Rom.8.6` la: `est,` → `est`
    **Apply:** `Rom.8.6` la: `pāx:` → `pāx.`

89. **8:7** (punct) colon → ;
    **Apply:** `Rom.8.7` la: `pāreat:` → `pāreat;`

90. **8:15** (punct) colon → ; before sed (contrast)
    **Apply:** `Rom.8.15` la: `metum:` → `metum;`

91. **8:16** (punct) no comma before acc.+inf.
    **Apply:** `Rom.8.16` la: `testātur,` → `testātur`

92. **8:17** (punct) colon before the dependent sī-clause → ,
    **Apply:** `Rom.8.17` la: `cohērēdēs:` → `cohērēdēs,`

93. **8:18** (punct) no comma before acc.+inf.
    **Apply:** `Rom.8.18` la: `autem,` → `autem`

94. **8:22** (punct) no comma before acc.+inf.
    **Apply:** `Rom.8.22` la: `enim,` → `enim`

95. **8:26** (punct) colon → ; before sed (contrast)
    **Apply:** `Rom.8.26` la: `nescīmus:` → `nescīmus;`

96. **8:28** (punct) no comma before acc.+inf.
    **Apply:** `Rom.8.28` la: `autem,` → `autem`

97. **8:30** (punct) colons → ; (chain of joined main clauses)
    **Apply:** `Rom.8.30` la: `vocat:` → `vocat;`
    **Apply:** `Rom.8.30` la: `jūstificat:` → `jūstificat;`

98. **9:3** (punct) no comma before acc.+inf.
    **Apply:** `Rom.9.3` la: `enim,` → `enim`

99. **9:6** (punct) no comma between subject and verb; verse-final colon → . (9:7 begins Neque)
    **Apply:** `Rom.9.6` la: `ortī,` → `ortī`
    **Apply:** `Rom.9.6` la: `Isrāēlītæ:` → `Isrāēlītæ.`

100. **9:19** (punct) capital after ? (nam is not an alternative or tag)
    **Apply:** `Rom.9.19` la: `nam` → `Nam`

101. **9:21** (punct) no comma before the infinitive
    **Apply:** `Rom.9.21` la: `figulō,` → `figulō`

102. **9:22** (punct) no comma before -que joining infinitives of one participle
    **Apply:** `Rom.9.22` la: `exercēre,` → `exercēre`

103. **9:30** (punct) capital after ?
    **Apply:** `Rom.9.30` la: `cēterās` → `Cēterās`

104. **9:31** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Rom.9.31` la: `autem` → `autem,`

105. **9:32** (punct) verse-final colon → . (9:33 begins Quemadmodum scrīptum est)
    **Apply:** `Rom.9.32` la: `impāctōrium:` → `impāctōrium.`

106. **9:33** (punct) comma before the relative cui
    **Apply:** `Rom.9.33` la: `illīsōriam\qt*` → `illīsōriam,\qt*`

107. **10:1** (punct) no comma between subject and verb, nor before et joining the two subjects
    **Apply:** `Rom.10.1` la: `prōpēnsiō,` → `prōpēnsiō`
    **Apply:** `Rom.10.1` la: `supplicātiō,` → `supplicātiō`

108. **10:5** (punct) no comma before the acc.+inf. hominem … vīctūrum esse
    **Apply:** `Rom.10.5` la: `Mōsēs,` → `Mōsēs`

109. **10:6** (punct) capital after ? (Hoc est, as 10:7)
    **Apply:** `Rom.10.6` la: `hoc` → `Hoc`

110. **10:17** (punct) colon → ; (two joined clauses, not an explanation)
    **Apply:** `Rom.10.17` la: `audītiōne:` → `audītiōne;`

111. **11:6** (punct) colon → ; twice (aliōquin: a consequence, not an explanation)
    **Apply:** `Rom.11.6` la: `opera:` → `opera;`
    **Apply:** `Rom.11.6` la: `grātia:` → `grātia;`

112. **11:7** (punct) capital after ?; colon → ; before the contrast at
    **Apply:** `Rom.11.7` la: `quod` → `Quod`
    **Apply:** `Rom.11.7` la: `adsecūtī:` → `adsecūtī;`

113. **11:9** (punct) no commas in an et … et … list sharing one verb
    **Apply:** `Rom.11.9` la: `laqueus,` → `laqueus`
    **Apply:** `Rom.11.9` la: `dēcipula,\qt*` → `dēcipula\qt*`
    **Apply:** `Rom.11.9` la: `offendiculum,` → `offendiculum`

114. **11:10** (punct) colon → ; (two main clauses joined by -que)
    **Apply:** `Rom.11.10` la: `videant:\qt*` → `videant;\qt*`

115. **11:15** (punct) colon → , closing the sī clause
    **Apply:** `Rom.11.15` la: `reconciliātiō:` → `reconciliātiō,`

116. **11:16** (punct) colon → ; between the two parallel sentences
    **Apply:** `Rom.11.16` la: `massa:` → `massa;`

117. **11:24** (punct) participle phrase marked off both sides; colon → , closing the sī clause
    **Apply:** `Rom.11.24` la: `tū ex` → `tū, ex`
    **Apply:** `Rom.11.24` la: `olīvam:` → `olīvam,`

118. **11:28** (punct) colon → ; (contrast)
    **Apply:** `Rom.11.28` la: `inimīcī:` → `inimīcī;`

119. **11:30** (punct) verse-final colon → , : the ut clause's main clause is 11:31 sīc …
    **Apply:** `Rom.11.30` la: `cōnsecūtī:` → `cōnsecūtī,`

120. **11:31** (punct) lower case: main clause of 11:30's ut … sīc
    **Apply:** `Rom.11.31` la: `Sīc` → `sīc`

121. **11:33** (punct) capital after ! twice
    **Apply:** `Rom.11.33` la: `quam penitus` → `Quam penitus`
    **Apply:** `Rom.11.33` la: `quam abstrūsæ` → `Quam abstrūsæ`

122. **11:35** (punct) aut: an alternative after ?, lower case as in 11:34's second line
    **Apply:** `Rom.11.35` la: `Aut` → `aut`

123. **12:3** (punct) no comma before comparative quam; colon → , before sed (still inside the nē clause)
    **Apply:** `Rom.12.3` la: `arroget, quam` → `arroget quam`
    **Apply:** `Rom.12.3` la: `dēbeat:` → `dēbeat,`

124. **12:4** (punct) verse-final colon → , : the ut clause's main clause is 12:5 sīc …
    **Apply:** `Rom.12.4` la: `habeant:` → `habeant,`

125. **12:5** (punct) lower case: main clause of 12:4's ut … sīc
    **Apply:** `Rom.12.5` la: `Sīc` → `sīc`

126. **12:6** (punct) list items with commas of their own: ; between them (the colon after habeāmus introduces the list)
    **Apply:** `Rom.12.6` la: `portiōne:` → `portiōne;`

127. **12:7** (punct) lower case inside the list; colons → ;
    **Apply:** `Rom.12.7` la: `Ut` → `ut`
    **Apply:** `Rom.12.7` la: `ministrandum:` → `ministrandum;`
    **Apply:** `Rom.12.7` la: `docendum:` → `docendum;`

128. **12:8** (punct) lower case inside the list; colons → ;
    **Apply:** `Rom.12.8` la: `Sīve` → `sīve`
    **Apply:** `Rom.12.8` la: `cohortandum:` → `cohortandum;`
    **Apply:** `Rom.12.8` la: `sincērē:` → `sincērē;`
    **Apply:** `Rom.12.8` la: `sēdulō:` → `sēdulō;`

129. **12:13** (punct) lower case: the list of participles from 12:9 runs on after 12:12's comma
    **Apply:** `Rom.12.13` la: `Sānctōrum` → `sānctōrum`

130. **12:18** (punct) space before the parenthesis; comma closing the sī clause
    **Apply:** `Rom.12.18` la: `potest(quantum` → `potest (quantum`
    **Apply:** `Rom.12.18` la: `est)` → `est),`

131. **12:20** (punct) colon → ; between the two parallel commands
    **Apply:** `Rom.12.20` la: `comedere:\qt*` → `comedere;\qt*`

132. **13:1** (punct) colon → ; (two clauses joined, no explanation led up to)
    **Apply:** `Rom.13.1` la: `Deō:` → `Deō;`

133. **13:2** (punct) colon → ;
    **Apply:** `Rom.13.2` la: `resistit:` → `resistit;`

134. **13:3** (punct) capital after ? (new sentence)
    **Apply:** `Rom.13.3` la: `benefacitō,` → `Benefacitō,`

135. **13:4** (punct) colon → ; before vērum; colon → , before the dependent quippe cum clause
    **Apply:** `Rom.13.4` la: `bonō:` → `bonō;`
    **Apply:** `Rom.13.4` la: `gestat:` → `gestat,`

136. **13:6** (punct) colon → ; (enim clause, nothing led up to)
    **Apply:** `Rom.13.6` la: `penditis:` → `penditis;`

137. **13:7** (punct) colon before the list kept; list items with their own commas → ;
    **Apply:** `Rom.13.7` la: `tribūtum:` → `tribūtum;`
    **Apply:** `Rom.13.7` la: `vectīgal:` → `vectīgal;`
    **Apply:** `Rom.13.7` la: `metum:` → `metum;`

138. **13:10** (punct) verse-final colon → . (13:11 begins a sentence and a paragraph)
    **Apply:** `Rom.13.10` la: `est:` → `est.`

139. **13:11** (punct) no comma before acc.+inf.; none before comparative quam
    **Apply:** `Rom.13.11` la: `sciāmus,` → `sciāmus`
    **Apply:** `Rom.13.11` la: `salūs,` → `salūs`

140. **13:14** (punct) colon → ;
    **Apply:** `Rom.13.14` la: `Chrīstum:` → `Chrīstum;`

141. **14:2** (punct) colon → ; (contrast)
    **Apply:** `Rom.14.2` la: `crēdit:` → `crēdit;`

142. **14:3** (punct) colon → ;
    **Apply:** `Rom.14.3` la: `contemnitō:` → `contemnitō;`

143. **14:4** (punct) capital after ?; colon → ; before the enim clause
    **Apply:** `Rom.14.4` la: `suō` → `Suō`
    **Apply:** `Rom.14.4` la: `autem:` → `autem;`

144. **14:5** (punct) colon → ; (contrast)
    **Apply:** `Rom.14.5` la: `discernit:` → `discernit;`

145. **14:7** (punct) colon → ; (note kept)
    **Apply:** `Rom.14.7` la: `vīvit:` → `vīvit;`

146. **14:8** (punct) colon → ;
    **Apply:** `Rom.14.8` la: `vīvimus:` → `vīvimus;`

147. **14:10** (punct) the cum clause cannot stand alone after ?: joined to the question (aut after ? stays lower case, alternative)
    **Apply:** `Rom.14.10` la: `dēspicis?` → `dēspicis,`

148. **14:13** (punct) colon → ; before sed; hoc led up to the infinitive: colon, not comma; no comma before aut joining words
    **Apply:** `Rom.14.13` la: `alium:` → `alium;`
    **Apply:** `Rom.14.13` la: `statuite,` → `statuite:`
    **Apply:** `Rom.14.13` la: `offēnsiōnī,` → `offēnsiōnī`

149. **14:17** (punct) colon → , before sed; no commas in the et … et list
    **Apply:** `Rom.14.17` la: `pōtiō:` → `pōtiō,`
    **Apply:** `Rom.14.17` la: `jūstitia,` → `jūstitia`
    **Apply:** `Rom.14.17` la: `pāx,` → `pāx`

150. **14:18** (punct) no comma in et … et
    **Apply:** `Rom.14.18` la: `acceptus,` → `acceptus`

151. **14:20** (punct) colon → , before sed
    **Apply:** `Rom.14.20` la: `sunt:` → `sunt,`

152. **14:22** (punct) colon → ;
    **Apply:** `Rom.14.22` la: `habēs:` → `habēs;`

153. **14:23** (punct) colon → ;
    **Apply:** `Rom.14.23` la: `fīdūciā:` → `fīdūciā;`

154. **15:3** (punct) colon → , before sed (a colon before the quotation follows)
    **Apply:** `Rom.15.3` la: `indulsit:` → `indulsit,`

155. **15:4** (punct) no comma before et joining words
    **Apply:** `Rom.15.4` la: `patientiam,` → `patientiam`

156. **15:8** (punct) no comma before acc.+inf.; verse-final colon → , (15:9 utque continues the sentence)
    **Apply:** `Rom.15.8` la: `autem,` → `autem`
    **Apply:** `Rom.15.8` la: `prōmissa:` → `prōmissa,`

157. **15:9** (punct) lower case: utque continues 15:8
    **Apply:** `Rom.15.9` la: `Utque` → `utque`

158. **15:10** (punct) vocative marked off
    **Apply:** `Rom.15.10` la: `“Lætāminī` → `“Lætāminī,`

159. **15:11** (punct) vocatives marked off
    **Apply:** `Rom.15.11` la: `Dominum` → `Dominum,`
    **Apply:** `Rom.15.11` la: `conlaudāte` → `conlaudāte,`

160. **15:21** (punct) colon → ; inside the quotation
    **Apply:** `Rom.15.21` la: `aspicient:\qt*` → `aspicient;\qt*`

161. **15:26** (punct) no comma before the infinitive
    **Apply:** `Rom.15.26` la: `Achæīs,` → `Achæīs`

162. **15:27** (punct) stray comma inside the sī clause removed
    **Apply:** `Rom.15.27` la: `sī,` → `sī`

163. **15:30** (punct) no comma before -que joining phrases
    **Apply:** `Rom.15.30` la: `Chrīstum,` → `Chrīstum`

164. **15:33** (punct) colon → . before Āmēn (as 16:27)
    **Apply:** `Rom.15.33` la: `adsit:` → `adsit.`

165. **16:4** (punct) lower case inside the parenthesis (the relative continues 16:3); colon → , before the relative quibus
    **Apply:** `Rom.16.4` la: `(Quī` → `(quī`
    **Apply:** `Rom.16.4` la: `cervīcēs:` → `cervīcēs,`

166. **16:5** (punct) detached apposition marked off (as 16:8, 16:9)
    **Apply:** `Rom.16.5` la: `Epænetum` → `Epænetum,`

167. **16:7** (punct) no comma before et joining the two appositions
    **Apply:** `Rom.16.7` la: `cognātōs,` → `cognātōs`

168. **16:9** (punct) colon → , (closes the apposition; one verb)
    **Apply:** `Rom.16.9` la: `adjūtōrem:` → `adjūtōrem,`

169. **16:14** (punct) no comma before et joining objects of one verb
    **Apply:** `Rom.16.14` la: `Hermem,` → `Hermem`

170. **16:25** (punct) no comma before et joining words
    **Apply:** `Rom.16.25` la: `euangelium,` → `euangelium`

## Edge cases, for Nathan

**Decision:** 

171. **1:6** (punct) edge: final colon → , so the address in 7 completes the salutation's one sentence
    **Apply:** `Rom.1.6` la: `Chrīstī:` → `Chrīstī,`

172. **1:7** (punct) edge: Omnibus → omnibus (with 6); no comma before et joining Deō Patre / Dominō
    **Apply:** `Rom.1.7` la: `Omnibus,` → `omnibus,`
    **Apply:** `Rom.1.7` la: `nostrō,` → `nostrō`

173. **1:13** (punct) edge: parentheses → commas; the ut-clause then follows the sed-clause, which may mislead (keep the parentheses?)
    **Apply:** `Rom.1.13` la: `vōs (sed` → `vōs, sed`
    **Apply:** `Rom.1.13` la: `sum)` → `sum,`

174. **1:21** (punct) edge: Quoniam → quoniam (continues 20); colon before sed → , ; final colon → . (22 begins a sentence)
    **Apply:** `Rom.1.21` la: `Quoniam,` → `quoniam,`
    **Apply:** `Rom.1.21` la: `tribuērunt:` → `tribuērunt,`
    **Apply:** `Rom.1.21` la: `animus:` → `animus.`

175. **1:25** (punct) Quod → quod (continues 24); edge: colon before Etiam (= Amen) → . Etiam.
    **Apply:** `Rom.1.25` la: `Quod` → `quod`
    **Apply:** `Rom.1.25` la: `sempiternum: etiam.` → `sempiternum. Etiam.`

176. **1:28** (punct) edge: . → , because plēnī (29–31) agrees with the subject of faciant
    **Apply:** `Rom.1.28` la: `faciant.` → `faciant,`

177. **1:29** (punct) edge: Plēnī → plēnī (with 28); colons between list groups → ;
    **Apply:** `Rom.1.29` la: `Plēnī` → `plēnī`
    **Apply:** `Rom.1.29` la: `malitiæ:` → `malitiæ;`
    **Apply:** `Rom.1.29` la: `nēquitiā:` → `nēquitiā;`

178. **2:4** (punct) no comma before ac (shared verb); edge: ? Ignōrāns → , ignōrāns (the participle belongs to contemnis, one question in the Greek); no comma before acc. + inf.
    **Apply:** `Rom.2.4` la: `facilitātem,` → `facilitātem`
    **Apply:** `Rom.2.4` la: `contemnis? Ignōrāns,` → `contemnis, ignōrāns`

179. **2:15** (punct) edge: colon before the appositive id quod → , ; second colon → ; ; no comma in vel … vel
    **Apply:** `Rom.2.15` la: `īnscrīptum:` → `īnscrīptum,`
    **Apply:** `Rom.2.15` la: `cōnscientia:` → `cōnscientia;`
    **Apply:** `Rom.2.15` la: `accūsābunt,` → `accūsābunt`

180. **2:26** (punct) edge: verse-final colon → ; (27 Damnābitque continues it; or . with Damnābitque capitalized?)
    **Apply:** `Rom.2.26` la: `habēbitur:` → `habēbitur;`

181. **2:27** (punct) edge: Damnābitque → damnābitque (with 26); participle phrase marked off on both sides
    **Apply:** `Rom.2.27` la: `Damnābitque,` → `damnābitque,`
    **Apply:** `Rom.2.27` la: `quī litteram` → `quī, litteram`

182. **3:3** (form) edge: the lookup gives diffidērunt only as diffindō "split"; the sense (ἠπίστησαν, cf. diffīdentia) is diffīdō, so ī (Castellio's perfect diffīdī)
    **Apply:** `Rom.3.3` la: `diffidērunt` → `diffīdērunt`

183. **4:5** (punct) verse-final colon → , (v6 Quemadmodum is a dependent clause with no main clause of its own)
    **Apply:** `Rom.4.5` la: `dūcitur:` → `dūcitur,`

184. **4:9** (para punct) para: \m → \p, new question after the psalm (NRSVue breaks here); no comma before an; no comma before the accusative and infinitive
    **Apply:** `Rom.4.9` la: `\m \v 9` → `\p \v 9`
    **Apply:** `Rom.4.9` la: `cadit,` → `cadit`
    **Apply:** `Rom.4.9` la: `enim,` → `enim`

185. **4:11** (punct) inner colon → , before the relative quæ fidēs; edge: verse-final colon → . since v12 restarts with capital Pater … inquam (resumption)
    **Apply:** `Rom.4.11` la: `fideī:` → `fideī,`
    **Apply:** `Rom.4.11` la: `circumcīsōrum:` → `circumcīsōrum.`

186. **4:13** (punct) no comma before aut joining datives of one verb, none before the accusative and infinitive; edge: comma after per lēgem dropped too (subject-verb run)
    **Apply:** `Rom.4.13` la: `lēgem,` → `lēgem`
    **Apply:** `Rom.4.13` la: `Abrāhāmō,` → `Abrāhāmō`
    **Apply:** `Rom.4.13` la: `posteritātī,` → `posteritātī`

187. **5:7** (punct) colon → ; (a qualifying afterthought, not an explanation the clause leads up to)
    **Apply:** `Rom.5.7` la: `moriātur:` → `moriātur;`

188. **5:12** (punct) no comma before et joining subjects of one verb; colon → , closing the quemadmodum clause (Castellio takes atque ita as its answer); edge: the anacoluthon
    **Apply:** `Rom.5.12` la: `intrāvit,` → `intrāvit`
    **Apply:** `Rom.5.12` la: `mors:` → `mors,`

189. **5:15** (para punct) no comma between subject and verb; edge para: Sed turns to the contrast of gift and trespass (NRSVue breaks here)
    **Apply:** `Rom.5.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Rom.5.15` la: `dōnum,` → `dōnum`

190. **6:16** (punct) one question: the vel … vel pair belongs to it; ? → , and ; → none in the vel … vel pair; edge: Castellio's first ?
    **Apply:** `Rom.6.16` la: `obœdiātis?` → `obœdiātis,`
    **Apply:** `Rom.6.16` la: `mortem;` → `mortem`

191. **6:22** (punct) participle phrase marked off on both sides; no comma before -que joining the two participles; edge: the -que comma
    **Apply:** `Rom.6.22` la: `nunc` → `nunc,`
    **Apply:** `Rom.6.22` la: `līberātī,` → `līberātī`

192. **9:4** (punct) edge: no comma before et joining subjects of one est (polysyndeton); verse-final colon → . (9:5 begins Quōrum)
    **Apply:** `Rom.9.4` la: `adoptiō,` → `adoptiō`
    **Apply:** `Rom.9.4` la: `glōria,` → `glōria`
    **Apply:** `Rom.9.4` la: `fœdera,` → `fœdera`
    **Apply:** `Rom.9.4` la: `lēgislātiō,` → `lēgislātiō`
    **Apply:** `Rom.9.4` la: `cultus,` → `cultus`
    **Apply:** `Rom.9.4` la: `prōmissiōnēs:` → `prōmissiōnēs.`

193. **9:25** (punct) edge: colons inside the quotation → ; (items with commas of their own) and . (9:26 begins Ac)
    **Apply:** `Rom.9.25` la: `meum:\qt*` → `meum;\qt*`
    **Apply:** `Rom.9.25` la: `amātam:\qt*` → `amātam.\qt*`

194. **10:2** (punct) no comma before acc.+inf.; hoc leads up to it, so colon (edge: or no stop)
    **Apply:** `Rom.10.2` la: `testor,` → `testor:`

195. **10:18** (punct) capital after ? (edge: the cum clause hangs on Quidnī; alternative Quidnī, cum …)
    **Apply:** `Rom.10.18` la: `cum` → `Cum`

196. **11:8** (punct) colon → , before id quod (a summing apposition, not an explanation; edge: or ;)
    **Apply:** `Rom.11.8` la: `audiant:\qt*` → `audiant,\qt*`

197. **11:11** (punct) no ? after an indirect question (Quærō … an impēgerint, subjunctive); edge: Castellio turned the Greek's direct question into an indirect one, the ? may be kept for the dialogue
    **Apply:** `Rom.11.11` la: `caderent?` → `caderent.`

198. **11:20** (punct) three colons: Rēctē. (answer); ; for the contrast; . before the new command (edge: the division)
    **Apply:** `Rom.11.20` la: `Rēctē: diffīdentiā` → `Rēctē. Diffīdentiā`
    **Apply:** `Rom.11.20` la: `sunt:` → `sunt;`
    **Apply:** `Rom.11.20` la: `stās: nē` → `stās. Nē`

199. **11:21** (note) R: quid sī … parcat follows the TR's μήπως; SBLGNT/NRSVue: he will not spare you (NRSVue footnote: some read perhaps). Edge: whether God's certain judgment matters enough for a note
    **Apply:** `Rom.11.21` la: `parcat?` → `parcat\f + \fr 11:21 \ft Cōdicēs antīquiōrēs habent οὐδὲ σοῦ φείσεται sine μήπως, ‘nē tibi quidem parcet’.\f*?`

200. **11:25** (punct) verse-final colon → , : 11:26 atque … serventur (subjunctive) continues the dōnec clause (edge: or . and read serventur as potential)
    **Apply:** `Rom.11.25` la: `numerus:` → `numerus,`

201. **11:26** (punct) lower case: continues 11:25's sentence (see there)
    **Apply:** `Rom.11.26` la: `Atque` → `atque`

202. **11:36** (punct) no commas in the et … et … list (high); colon → . before the doxology (edge: or ;)
    **Apply:** `Rom.11.36` la: `eō,` → `eō`
    **Apply:** `Rom.11.36` la: `eum,` → `eum`
    **Apply:** `Rom.11.36` la: `omnia:` → `omnia.`
    **Apply:** `Rom.11.36` la: `eī` → `Eī`

203. **12:16** (punct) colon → , in the list of participles (edge: not an explanation, though nōn … sed could be read as unpacking animātī)
    **Apply:** `Rom.12.16` la: `animātī:` → `animātī,`

204. **14:6** (punct) colons → ; ; edge: . before the second Item (parallel to the bracketed item); verse-final colon → . (14:7 begins a sentence)
    **Apply:** `Rom.14.6` la: `habet[:` → `habet[;`
    **Apply:** `Rom.14.6` la: `vēscitur:` → `vēscitur;`
    **Apply:** `Rom.14.6` la: `grātiās: item` → `grātiās. Item`
    **Apply:** `Rom.14.6` la: `agit Deō grātiās:` → `agit Deō grātiās.`

205. **14:9** (punct,form) no comma in et … et; edge: resurrēxit ac is TR's ἀνέστη καὶ, which SBLGNT omits: bracket per decision 52?
    **Apply:** `Rom.14.9` la: `est,` → `est`
    **Apply:** `Rom.14.9` la: `resurrēxit ac` → `[resurrēxit ac]`

206. **14:14** (punct) no comma before acc.+inf.; edge: Castellio's comma after Sciō kept (two verbs, one subject)
    **Apply:** `Rom.14.14` la: `habeō,` → `habeō`

207. **15:6** (punct) lower case: the ut clause continues 15:5's sentence (it ends with a comma); edge: no comma in Deum et Patrem (one God and Father, Greek τὸν θεὸν καὶ πατέρα)
    **Apply:** `Rom.15.6` la: `Ut` → `ut`
    **Apply:** `Rom.15.6` la: `Deum,` → `Deum`

208. **15:15** (punct) edge: . → , since 15:16 Ut sim (purpose) continues the sentence
    **Apply:** `Rom.15.15` la: `beneficiō.` → `beneficiō,`

209. **15:16** (punct) edge: lower case, continuing 15:15
    **Apply:** `Rom.15.16` la: `Ut` → `ut`

210. **15:18** (punct) edge: . → , since 15:19's ablatives and ut clause have no verb of their own and continue effēcerit
    **Apply:** `Rom.15.18` la: `rē.` → `rē,`

211. **15:19** (punct) edge: lower case, continuing 15:18; verse-final colon → . (15:20 Idque begins a sentence)
    **Apply:** `Rom.15.19` la: `Tantā` → `tantā`
    **Apply:** `Rom.15.19` la: `replēverim:` → `replēverim.`

212. **15:31** (punct) colon → , before the dependent utque clause; edge: . → , since 15:32 Quō (purpose) continues
    **Apply:** `Rom.15.31` la: `contumācēs:` → `contumācēs,`
    **Apply:** `Rom.15.31` la: `sānctīs.` → `sānctīs,`

213. **15:32** (punct) edge: lower case, continuing 15:31
    **Apply:** `Rom.15.32` la: `Quō` → `quō`

214. **16:15** (punct) edge: commas only between the Greek's groups (pairs, then Olympas and those with them)
    **Apply:** `Rom.16.15` la: `Philologum,` → `Philologum`
    **Apply:** `Rom.16.15` la: `Nēreum,` → `Nēreum`
    **Apply:** `Rom.16.15` la: `Olympam,` → `Olympam`

215. **16:26** (punct) edge: . → , so the dative Eī … (16:25) reaches its predicate in 16:27
    **Apply:** `Rom.16.26` la: `explicātī.` → `explicātī,`

216. **16:27** (punct) edge: lower case, continuing 16:25–26 (subscription untouched; see report)
    **Apply:** `Rom.16.27` la: `Sōlī` → `sōlī`
