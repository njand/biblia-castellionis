# Matt: the final audit's changes

Built by `python -m pipeline audit Matt --proposals` from the readers' verses (`data/review/audit/Matt/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:19** (slip) S: soft hyphen (U+00AD) inside Jōsēphus
    **Apply:** `Matt.1.19` la: `Jōsē­phus` → `Jōsēphus`

2. **2:4** (slip,punct) S: nascitūrus → nāscitūrus (Gaffiot nāscĭtūrus; the text's nāscitur, nāscī); no comma before et joining two nouns; indirect question marked off
    **Apply:** `Matt.2.4` la: `pontificibus,` → `pontificibus`
    **Apply:** `Matt.2.4` la: `iīs` → `iīs,`
    **Apply:** `Matt.2.4` la: `nascitūrus` → `nāscitūrus`

3. **2:13** (slip) S: soft hyphens (U+00AD) in adsūmptō and Quæsītūrus; no comma before -que joining two nouns
    **Apply:** `Matt.2.13` la: `adsūm­ptō` → `adsūmptō`
    **Apply:** `Matt.2.13` la: `Quæsī­tūrus` → `Quæsītūrus`

4. **6:28** (slip punct) S: soft hyphen (U+00AD) inside labōrandō removed; indirect question marked off
    **Apply:** `Matt.6.28` la: `Discite` → `Discite,`
    **Apply:** `Matt.6.28` la: `labōran­dō,` → `labōrandō,`

5. **12:35** (slip) S: stray soft hyphen (U+00AD) inside prōmptuāriō
    **Apply:** `Matt.12.35` la: `prōmptu­āriō` → `prōmptuāriō`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

6. **2:16** (form,punct) magīs → Magīs as in the same verse and 2:1, 2:7; no comma before et joining two places; relative quod marked off
    **Apply:** `Matt.2.16` la: `Bēthlehemæ,` → `Bēthlehemæ`
    **Apply:** `Matt.2.16` la: `tempore` → `tempore,`
    **Apply:** `Matt.2.16` la: `magīs` → `Magīs`

7. **4:13** (form punct) ea … maritima nominative (subject and predicate of est), not ablative; comma before the ut clause of 4:14
    **Apply:** `Matt.4.13` la: `(eā` → `(ea`
    **Apply:** `Matt.4.13` la: `maritimā,` → `maritima,`
    **Apply:** `Matt.4.13` la: `Nephthālēnsibus)` → `Nephthālēnsibus),`

8. **5:22** (quote form punct) Jesus's own words, not a quotation: ‘…’ removed (as 5:28, 5:32); gehennā ablative like jūdiciō, cōnsessū; ; between clauses with commas of their own
    **Apply:** `Matt.5.22` la: `‘Quisquis` → `quisquis`
    **Apply:** `Matt.5.22` la: `jūdiciō,` → `jūdiciō;`
    **Apply:** `Matt.5.22` la: `cōnsessū,` → `cōnsessū;`
    **Apply:** `Matt.5.22` la: `gehenna.’` → `gehennā.`

9. **11:8** (form) Gaffiot vērumtamen, one word as 1573 Veruntamen and the text's 17 other cases
    **Apply:** `Matt.11.8` la: `Vērum tamen` → `Vērumtamen`

10. **21:38** (form) S: Hīc (here) → Hic (this one), Greek Οὗτός, 1573 Hic; as 21:11
    **Apply:** `Matt.21.38` la: `‘Hīc` → `‘Hic`

11. **25:27** (form punct) fænore → fēnore (Gaffiot fēnus; the text has fēnus/fēnore in Lev, Neh, Prov, Ezek; macron tool: fænore no source); cum clause marked off
    **Apply:** `Matt.25.27` la: `ego` → `ego,`
    **Apply:** `Matt.25.27` la: `fænore` → `fēnore`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

12. **1:7** (note) note straight after its word, before the full stop
    **Apply:** `Matt.1.7` la: `Ābīam.\f` → `Ābīam\f`
    **Apply:** `Matt.1.7` la: `14:31–15:8).\f*` → `14:31–15:8).\f*.`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

13. **2:15** (quote) quotation marks inside \qt, as at 1:23
    **Apply:** `Matt.2.15` la: `“\qt Ex` → `\qt “Ex`
    **Apply:** `Matt.2.15` la: `meum.\qt*”` → `meum.”\qt*`

14. **15:13** (quote) inquit outside the quotation marks
    **Apply:** `Matt.15.13` la: `planta,` → `planta,”`
    **Apply:** `Matt.15.13` la: `quam` → `“quam`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

15. **1:6** (punct) no comma before the parenthesis; relative clause marked off
    **Apply:** `Matt.1.6` la: `Solomōnem,` → `Solomōnem`
    **Apply:** `Matt.1.6` la: `eā` → `eā,`

16. **1:16** (punct) detached apposition Marīæ virum marked off
    **Apply:** `Matt.1.16` la: `Jōsēphum` → `Jōsēphum,`

17. **1:25** (punct) comma before the relative outside the bracket, so it stands when the bracket is dropped
    **Apply:** `Matt.1.25` la: `prīmōgenitum,]` → `prīmōgenitum],`

18. **2:3** (punct) comma after the ablative absolute
    **Apply:** `Matt.2.3` la: `audītis` → `audītis,`

19. **2:7** (punct) ablative absolute marked off both sides; relative quō marked off
    **Apply:** `Matt.2.7` la: `Hērōdēs` → `Hērōdēs,`
    **Apply:** `Matt.2.7` la: `tempus` → `tempus,`

20. **2:8** (punct) cum clause marked off both sides
    **Apply:** `Matt.2.8` la: `ac cum` → `ac, cum`

21. **2:9** (punct) relative ubi marked off
    **Apply:** `Matt.2.9` la: `locum` → `locum,`

22. **2:10** (punct) ablative absolute marked off both sides
    **Apply:** `Matt.2.10` la: `Illī` → `Illī,`

23. **2:14** (punct) no commas round -que joining two nouns
    **Apply:** `Matt.2.14` la: `puerō,` → `puerō`
    **Apply:** `Matt.2.14` la: `mātre,` → `mātre`

24. **2:20** (punct) no commas round -que joining two nouns
    **Apply:** `Matt.2.20` la: `puerō,` → `puerō`
    **Apply:** `Matt.2.20` la: `mātre,` → `mātre`

25. **2:21** (punct) no comma before -que joining two nouns
    **Apply:** `Matt.2.21` la: `puerō,` → `puerō`

26. **2:23** (punct) relative quod marked off
    **Apply:** `Matt.2.23` la: `fieret` → `fieret,`

27. **3:3** (punct) relative quī marked off
    **Apply:** `Matt.3.3` la: `enim` → `enim,`

28. **3:4** (punct) no comma before et joining two nouns
    **Apply:** `Matt.3.4` la: `lōcustæ,` → `lōcustæ`

29. **3:5** (punct) no commas before -que and et joining subjects of one verb
    **Apply:** `Matt.3.5` la: `Hierosolyma,` → `Hierosolyma`
    **Apply:** `Matt.3.5` la: `Jūdæa,` → `Jūdæa`

30. **3:9** (punct) colon before the quoted words; no comma before the accusative and infinitive
    **Apply:** `Matt.3.9` la: `dīcere,` → `dīcere:`
    **Apply:** `Matt.3.9` la: `vōbīs,` → `vōbīs`

31. **3:11** (punct) dignus, quī
    **Apply:** `Matt.3.11` la: `dignus` → `dignus,`

32. **3:12** (punct) participle phrase marked off both sides
    **Apply:** `Matt.3.12` la: `Is` → `Is,`

33. **3:14** (punct) ut clause marked off both sides
    **Apply:** `Matt.3.14` la: `“Mihi` → `“Mihi,`
    **Apply:** `Matt.3.14` la: `baptīzer` → `baptīzer,`

34. **3:16** (punct) simul ac clause marked off both sides
    **Apply:** `Matt.3.16` la: `Jēsūs` → `Jēsūs,`

35. **4:2** (punct) no comma before et joining objects of one verb
    **Apply:** `Matt.4.2` la: `diēs,` → `diēs`

36. **4:3** (punct) comma before ut completing jubē
    **Apply:** `Matt.4.3` la: `“jubē` → `“jubē,`

37. **4:8** (punct) no comma before et joining objects of one verb
    **Apply:** `Matt.4.8` la: `mundī,` → `mundī`

38. **4:22** (punct) ablative absolute marked off; no comma before -que joining words (as 4:20)
    **Apply:** `Matt.4.22` la: `prōtinus` → `prōtinus,`
    **Apply:** `Matt.4.22` la: `nāvī,` → `nāvī`

39. **4:24** (punct) verse-final colon → . (4:25 begins a sentence)
    **Apply:** `Matt.4.24` la: `sānābat:` → `sānābat.`

40. **4:25** (punct) no commas in an et … et … list
    **Apply:** `Matt.4.25` la: `Galilæā,` → `Galilæā`
    **Apply:** `Matt.4.25` la: `Decapolī,` → `Decapolī`
    **Apply:** `Matt.4.25` la: `Hierosolymīs,` → `Hierosolymīs`
    **Apply:** `Matt.4.25` la: `Jūdæā,` → `Jūdæā`

41. **5:15** (punct) ut clause and relative quī domī sunt marked off
    **Apply:** `Matt.5.15` la: `lucerna` → `lucerna,`
    **Apply:** `Matt.5.15` la: `omnibus` → `omnibus,`

42. **5:18** (punct) colon after Hoc … cōnfirmō leading up to the statement; no comma before comparative quam
    **Apply:** `Matt.5.18` la: `cōnfirmō,` → `cōnfirmō:`
    **Apply:** `Matt.5.18` la: `terram,` → `terram`

43. **5:20** (punct) colon after Hoc … dīcō leading up to the statement
    **Apply:** `Matt.5.20` la: `dīcō,` → `dīcō:`

44. **5:23** (punct) relative quod dē tē querātur marked off
    **Apply:** `Matt.5.23` la: `habēre` → `habēre,`

45. **5:28** (punct) comma → colon before the statement (as 5:32)
    **Apply:** `Matt.5.28` la: `dīcō,` → `dīcō:`

46. **5:29** (punct) no comma before the accusative and infinitive; none before comparative quam
    **Apply:** `Matt.5.29` la: `tibi,` → `tibi`
    **Apply:** `Matt.5.29` la: `perdī,` → `perdī`

47. **5:30** (punct) no comma before comparative quam
    **Apply:** `Matt.5.30` la: `perdī,` → `perdī`

48. **5:32** (punct) relative quī … repudiat closed; comma before ut completing in causā est
    **Apply:** `Matt.5.32` la: `causā)` → `causā),`
    **Apply:** `Matt.5.32` la: `est` → `est,`

49. **5:34** (punct) no comma before the accusative and infinitive
    **Apply:** `Matt.5.34` la: `dīcō,` → `dīcō`

50. **5:39** (punct) no comma before the accusative and infinitive
    **Apply:** `Matt.5.39` la: `dīcō,` → `dīcō`

51. **5:40** (punct) no comma before et joining infinitives of one verb
    **Apply:** `Matt.5.40` la: `lītigāre,` → `lītigāre`

52. **5:44** (punct) relative quī vōbīs imprecantur marked off
    **Apply:** `Matt.5.44` la: `iīs` → `iīs,`

53. **5:45** (punct) relative quī in cælīs est marked off
    **Apply:** `Matt.5.45` la: `Patris` → `Patris,`

54. **5:46** (punct) relative quī vōs amant marked off
    **Apply:** `Matt.5.46` la: `amātis` → `amātis,`

55. **5:48** (punct) relative quī in cælīs est marked off
    **Apply:** `Matt.5.48` la: `vester` → `vester,`

56. **6:2** (punct) colon after Hoc … cōnfirmō (as 5:18); no comma before the accusative and infinitive
    **Apply:** `Matt.6.2` la: `cōnfirmō,` → `cōnfirmō:`

57. **6:3** (punct) indirect question marked off
    **Apply:** `Matt.6.3` la: `sinistra` → `sinistra,`

58. **6:5** (punct) cum clause marked off both sides; no comma before et joining phrases of one verb; colon after Hoc … cōnfirmō
    **Apply:** `Matt.6.5` la: `quī` → `quī,`
    **Apply:** `Matt.6.5` la: `esse,` → `esse`
    **Apply:** `Matt.6.5` la: `cōnfirmō,` → `cōnfirmō:`

59. **6:16** (punct) colon after Hoc … cōnfirmō
    **Apply:** `Matt.6.16` la: `cōnfirmō,` → `cōnfirmō:`

60. **6:17** (punct) no comma between subject and verb (as 6:6 At tū supplicātūrus ingredere)
    **Apply:** `Matt.6.17` la: `jejūnāns,` → `jejūnāns`

61. **6:29** (punct) colon after hoc … dīcō (as 5:18)
    **Apply:** `Matt.6.29` la: `dīcō,` → `dīcō:`

62. **6:32** (punct) no comma before the accusative and infinitive
    **Apply:** `Matt.6.32` la: `Pater,` → `Pater`

63. **7:8** (punct) 2.4 second quisquis clause marked off like the first
    **Apply:** `Matt.7.8` la: `quærit` → `quærit,`

64. **7:13** (punct) no comma before et sharing est; relative clauses marked off (as 7:14)
    **Apply:** `Matt.7.13` la: `porta,` → `porta`
    **Apply:** `Matt.7.13` la: `via` → `via,`
    **Apply:** `Matt.7.13` la: `sunt` → `sunt,`

65. **7:14** (punct) no comma before et sharing est
    **Apply:** `Matt.7.14` la: `porta,` → `porta`

66. **7:17** (punct) no comma between subject and object
    **Apply:** `Matt.7.17` la: `bona,` → `bona`

67. **7:21** (punct) 2.4 relative quod clause marked off
    **Apply:** `Matt.7.21` la: `fēcerit` → `fēcerit,`

68. **7:23** (punct) vocative marked off
    **Apply:** `Matt.7.23` la: `mē` → `mē,`

69. **7:25** (punct) ablative absolutes marked off both sides (as 7:27)
    **Apply:** `Matt.7.25` la: `domus` → `domus,`

70. **8:14** (punct) no comma before ac joining two participles
    **Apply:** `Matt.8.14` la: `jacentem,` → `jacentem`

71. **8:19** (punct) no comma between subject and verb
    **Apply:** `Matt.8.19` la: `scrība,` → `scrība`

72. **8:20** (para,punct) para: answer in a running exchange; no comma before et sharing habent
    **Apply:** `Matt.8.20` la: `\p \v 20` → `\v 20`
    **Apply:** `Matt.8.20` la: `habent,` → `habent`

73. **8:25** (punct) no ! after a command or a statement
    **Apply:** `Matt.8.25` la: `nōs! Perīmus!”` → `nōs; perīmus.”`

74. **8:28** (punct) 2.4 ubi-clause marked off both sides
    **Apply:** `Matt.8.28` la: `Deinde` → `Deinde,`

75. **8:32** (para,punct) para: answer in the exchange; no comma between subject and verb
    **Apply:** `Matt.8.32` la: `\p \v 32` → `\v 32`
    **Apply:** `Matt.8.32` la: `ēgressī,` → `ēgressī`

76. **8:34** (punct) ablative absolute and ut-clause marked off
    **Apply:** `Matt.8.34` la: `vīsō rogārunt` → `vīsō, rogārunt,`

77. **9:2** (para,punct) para: new episode (NRSVue breaks at 2); vocative marked off
    **Apply:** `Matt.9.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Matt.9.2` la: `“Cōnfīde` → `“Cōnfīde,`

78. **9:3** (para,punct) para: same episode (NRSVue 2–8 one); no comma before acc.+inf.
    **Apply:** `Matt.9.3` la: `\p \v 3` → `\v 3`
    **Apply:** `Matt.9.3` la: `cōgitāre,` → `cōgitāre`

79. **9:8** (punct) no comma between subject and verb
    **Apply:** `Matt.9.8` la: `mīrāta,` → `mīrāta`

80. **9:11** (punct) participle phrase marked off both sides
    **Apply:** `Matt.9.11` la: `Pharisæī` → `Pharisæī,`

81. **9:12** (para,punct) para: answer in the exchange (NRSVue 10–13 one); ablative absolute marked off
    **Apply:** `Matt.9.12` la: `\p \v 12` → `\v 12`
    **Apply:** `Matt.9.12` la: `audītō` → `audītō,`

82. **9:13** (punct) indirect question marked off
    **Apply:** `Matt.9.13` la: `discite` → `discite,`

83. **9:14** (punct) cum-clause marked off both sides
    **Apply:** `Matt.9.14` la: `“Cūr` → `“Cūr,`

84. **9:15** (para,punct) para: answer in the exchange (NRSVue 14–17 one); relative clause marked off
    **Apply:** `Matt.9.15` la: `\p \v 15` → `\v 15`
    **Apply:** `Matt.9.15` la: `mærēre` → `mærēre,`

85. **9:22** (para,punct) para: same episode, his response (NRSVue 18–26 one); ablative absolute and vocative marked off
    **Apply:** `Matt.9.22` la: `\p \v 22` → `\v 22`
    **Apply:** `Matt.9.22` la: `vīsā` → `vīsā,`
    **Apply:** `Matt.9.22` la: `“Cōnfīde` → `“Cōnfīde,`

86. **9:23** (punct) relative clause marked off; no comma before et joining objects
    **Apply:** `Matt.9.23` la: `illīus` → `illīus,`
    **Apply:** `Matt.9.23` la: `tībīcinēs,` → `tībīcinēs`

87. **9:25** (punct) ablative absolute marked off both sides
    **Apply:** `Matt.9.25` la: `Deinde` → `Deinde,`

88. **9:27** (punct) vocative marked off
    **Apply:** `Matt.9.27` la: `nostrī` → `nostrī,`

89. **9:28** (para,punct) para: no \p inside a verse (answer in the exchange); vocative marked off
    **Apply:** `Matt.9.28` la: `\p “Etiam` → `“Etiam,`

90. **9:30** (punct) nē-clause marked off
    **Apply:** `Matt.9.30` la: `“Vidēte` → `“Vidēte,`

91. **9:31** (punct) no comma between subject and verb (dīgressī alone)
    **Apply:** `Matt.9.31` la: `dīgressī,` → `dīgressī`

92. **9:33** (punct) ablative absolute marked off (none after unde)
    **Apply:** `Matt.9.33` la: `dæmoniō` → `dæmoniō,`

93. **9:34** (para,punct) para: the episode's last word (NRSVue 32–34 one); no comma before acc.+inf.
    **Apply:** `Matt.9.34` la: `\p \v 34` → `\v 34`
    **Apply:** `Matt.9.34` la: `dīcēbant,` → `dīcēbant`

94. **9:35** (punct) no comma before atque joining objects
    **Apply:** `Matt.9.35` la: `omnēs,` → `omnēs`

95. **10:11** (punct) indirect question marked off
    **Apply:** `Matt.10.11` la: `exquīrite` → `exquīrite,`

96. **10:14** (punct) participle phrase marked off; no comma before aut joining words
    **Apply:** `Matt.10.14` la: `vōs exeuntēs` → `vōs, exeuntēs`
    **Apply:** `Matt.10.14` la: `domō,` → `domō`

97. **10:16** (punct) et … et pair: no commas; ut without a verb is not a clause
    **Apply:** `Matt.10.16` la: `ergō,` → `ergō`
    **Apply:** `Matt.10.16` la: `astūtī,` → `astūtī`
    **Apply:** `Matt.10.16` la: `serpentēs,` → `serpentēs`
    **Apply:** `Matt.10.16` la: `sincērī,` → `sincērī`

98. **10:19** (punct) indirect question marked off
    **Apply:** `Matt.10.19` la: `cūrāre` → `cūrāre,`

99. **10:20** (punct) relative clause marked off
    **Apply:** `Matt.10.20` la: `eritis` → `eritis,`

100. **10:34** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.10.34` la: `arbitrārī,` → `arbitrārī`

101. **10:40** (punct) relative clause marked off
    **Apply:** `Matt.10.40` la: `accipit quī` → `accipit, quī`

102. **11:4** (punct) relative clause marked off
    **Apply:** `Matt.11.4` la: `Jōhannī` → `Jōhannī,`

103. **11:6** (punct) relative clause marked off
    **Apply:** `Matt.11.6` la: `est` → `est,`

104. **11:10** (punct) relative clause marked off
    **Apply:** `Matt.11.10` la: `enim` → `enim,`

105. **11:19** (punct) no comma before et joining words
    **Apply:** `Matt.11.19` la: `pūblicānōrum,` → `pūblicānōrum`

106. **11:20** (punct) cum clause marked off both sides
    **Apply:** `Matt.11.20` la: `quæ` → `quæ,`

107. **11:21** (punct) vocatives marked off
    **Apply:** `Matt.11.21` la: `tibi Chōrazim,` → `tibi, Chōrazim,`
    **Apply:** `Matt.11.21` la: `tibi Bēthsaidan!` → `tibi, Bēthsaidan!`

108. **11:23** (punct) vocative marked off
    **Apply:** `Matt.11.23` la: `tū` → `tū,`

109. **11:24** (punct) no comma before comparative quam
    **Apply:** `Matt.11.24` la: `jūdiciī,` → `jūdiciī`

110. **11:25** (punct) no comma before -que joining words
    **Apply:** `Matt.11.25` la: `sapientēs,` → `sapientēs`

111. **11:29** (punct) no comma before et joining predicates of sum
    **Apply:** `Matt.11.29` la: `sum,` → `sum`

112. **11:30** (punct) et … et: no comma
    **Apply:** `Matt.11.30` la: `commodum,` → `commodum`

113. **12:1** (punct) cum clause marked off
    **Apply:** `Matt.12.1` la: `discipulī` → `discipulī,`

114. **12:3** (punct) cum clause marked off
    **Apply:** `Matt.12.3` la: `Dāvīd` → `Dāvīd,`

115. **12:5** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.12.5` la: `lēge,` → `lēge`

116. **12:7** (punct) indirect question marked off; no comma before comparative quam
    **Apply:** `Matt.12.7` la: `scīrētis` → `scīrētis,`
    **Apply:** `Matt.12.7` la: `mālō,` → `mālō`

117. **12:11** (punct) sī clause marked off
    **Apply:** `Matt.12.11` la: `“quī` → `“quī,`

118. **12:14** (punct) no comma between subject and verb (bare participle)
    **Apply:** `Matt.12.14` la: `ēgressī,` → `ēgressī`

119. **12:22** (punct) relative clause marked off
    **Apply:** `Matt.12.22` la: `mūtus quem` → `mūtus, quem`

120. **12:24** (punct) ablative absolute marked off; no comma before acc. and inf.
    **Apply:** `Matt.12.24` la: `Pharisæī` → `Pharisæī,`
    **Apply:** `Matt.12.24` la: `dīcere,` → `dīcere`

121. **12:28** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.12.28` la: `sequitur,` → `sequitur`

122. **12:31** (punct) no capital after a colon that is not speech
    **Apply:** `Matt.12.31` la: `Omne` → `omne`

123. **12:33** (punct) no comma before et joining objects of one verb
    **Apply:** `Matt.12.33` la: `bonam,` → `bonam`
    **Apply:** `Matt.12.33` la: `tætram,` → `tætram`

124. **12:36** (punct) relative clause marked off
    **Apply:** `Matt.12.36` la: `autem` → `autem,`

125. **12:38** (punct) vocative marked off
    **Apply:** `Matt.12.38` la: `“Magister` → `“Magister,`

126. **12:40** (punct) no comma before et joining words
    **Apply:** `Matt.12.40` la: `diēs,` → `diēs`

127. **12:50** (punct) et … et list: no commas
    **Apply:** `Matt.12.50` la: `frāter,` → `frāter`
    **Apply:** `Matt.12.50` la: `soror,` → `soror`

128. **13:1** (punct) 2.4 participle phrase marked off
    **Apply:** `Matt.13.1` la: `diē` → `diē,`
    **Apply:** `Matt.13.1` la: `domō` → `domō,`

129. **13:2** (punct) 2.4 ablative absolute marked off
    **Apply:** `Matt.13.2` la: `ipse` → `ipse,`
    **Apply:** `Matt.13.2` la: `nāvī` → `nāvī,`

130. **13:4** (punct) 2.4 comma closes the ablative absolute
    **Apply:** `Matt.13.4` la: `serente` → `serente,`

131. **13:7** (punct) 2.4 ablative absolute marked off
    **Apply:** `Matt.13.7` la: `eaque` → `eaque,`
    **Apply:** `Matt.13.7` la: `spīnīs` → `spīnīs,`

132. **13:8** (punct) 2.4 participle phrase marked off
    **Apply:** `Matt.13.8` la: `Alia` → `Alia,`

133. **13:11** (punct, para) no commas round the infinitive; \p off: answer in the running exchange (NRSVue no break)
    **Apply:** `Matt.13.11` la: `\p \v 11` → `\v 11`
    **Apply:** `Matt.13.11` la: `vōbīs,` → `vōbīs`
    **Apply:** `Matt.13.11` la: `nōsse,` → `nōsse`

134. **13:12** (punct) 2.4 relative clause marked off both sides
    **Apply:** `Matt.13.12` la: `etiam` → `etiam,`

135. **13:16** (punct) 2.4 relative clauses marked off
    **Apply:** `Matt.13.16` la: `oculī` → `oculī,`
    **Apply:** `Matt.13.16` la: `videant` → `videant,`
    **Apply:** `Matt.13.16` la: `aurēs` → `aurēs,`

136. **13:17** (punct) no comma before acc. + inf.; relative clauses marked off
    **Apply:** `Matt.13.17` la: `enim,` → `enim`
    **Apply:** `Matt.13.17` la: `vidēre` → `vidēre,`
    **Apply:** `Matt.13.17` la: `audīre` → `audīre,`

137. **13:19** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.13.19` la: `est quī` → `est, quī`

138. **13:20** (punct) 2.4 relative clause and participle phrase marked off
    **Apply:** `Matt.13.20` la: `est quī` → `est, quī,`

139. **13:21** (punct) 2.4 comma closes the ablative absolute
    **Apply:** `Matt.13.21` la: `vexātiōne` → `vexātiōne,`

140. **13:22** (punct) relative clause marked off; no comma between two subjects sharing a verb
    **Apply:** `Matt.13.22` la: `est quī` → `est, quī`
    **Apply:** `Matt.13.22` la: `sōlicitūdō,` → `sōlicitūdō`

141. **13:23** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.13.23` la: `est quī` → `est, quī`

142. **13:24** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.13.24` la: `homine` → `homine,`

143. **13:26** (punct) 2.4 ubi clause marked off both sides
    **Apply:** `Matt.13.26` la: `Deinde` → `Deinde,`

144. **13:35** (punct) 2.4 relative clause marked off; note kept
    **Apply:** `Matt.13.35` la: `fieret` → `fieret,`

145. **13:48** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.13.48` la: `sedentēs` → `sedentēs,`
    **Apply:** `Matt.13.48` la: `sunt` → `sunt,`

146. **13:51** (para, punct) mid-verse \p off (one exchange); comma before vocative
    **Apply:** `Matt.13.51` la: `\p “Etiam` → `“Etiam,`

147. **13:55** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.13.55` la: `est quæ` → `est, quæ`

148. **14:2** (punct) no comma before acc. + inf.
    **Apply:** `Matt.14.2` la: `suīs,` → `suīs`

149. **14:3** (punct) detached apposition marked off
    **Apply:** `Matt.14.3` la: `Hērōdiadem` → `Hērōdiadem,`

150. **14:4** (punct) no comma before acc. + inf.
    **Apply:** `Matt.14.4` la: `Jōhannēs,` → `Jōhannēs`

151. **14:7** (punct) no comma before the infinitive
    **Apply:** `Matt.14.7` la: `prōmīserit,` → `prōmīserit`

152. **14:9** (punct) no comma before et joining two nouns under one preposition
    **Apply:** `Matt.14.9` la: `jūsjūrandum,` → `jūsjūrandum`

153. **14:16** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.14.16` la: `iīs` → `iīs,`

154. **14:17** (punct) no comma before et joining two objects
    **Apply:** `Matt.14.17` la: `pānēs,` → `pānēs`

155. **14:19** (punct) no comma before -que joining two nouns
    **Apply:** `Matt.14.19` la: `pānibus,` → `pānibus`

156. **14:22** (punct) no comma before et joining two infinitives under one verb
    **Apply:** `Matt.14.22` la: `cōnscendere,` → `cōnscendere`

157. **14:23** (punct) 2.4 cum clause marked off
    **Apply:** `Matt.14.23` la: `autem` → `autem,`

158. **14:30** (punct) vocative marked off
    **Apply:** `Matt.14.30` la: `“Domine` → `“Domine,`

159. **14:31** (punct) 2.4 ablative absolute marked off
    **Apply:** `Matt.14.31` la: `continuō` → `continuō,`
    **Apply:** `Matt.14.31` la: `manū` → `manū,`

160. **14:34** (punct) comma closes the ablative absolute
    **Apply:** `Matt.14.34` la: `lacū` → `lacū,`

161. **14:35** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.14.35` la: `addūcerentur` → `addūcerentur,`

162. **14:36** (punct) 2.4 ut clause marked off
    **Apply:** `Matt.14.36` la: `ōrābant` → `ōrābant,`

163. **15:5** (punct) no comma before acc. + inf.
    **Apply:** `Matt.15.5` la: `dīxerit,` → `dīxerit`

164. **15:6** (punct) 2.4 ut clause marked off
    **Apply:** `Matt.15.6` la: `esse` → `esse,`

165. **15:17** (punct) no comma before et joining two infinitives with one subject
    **Apply:** `Matt.15.17` la: `ferrī,` → `ferrī`

166. **15:20** (punct) relative clause marked off; no comma between the infinitive subject and its verb
    **Apply:** `Matt.15.20` la: `sunt` → `sunt,`
    **Apply:** `Matt.15.20` la: `capere,` → `capere`

167. **15:22** (punct) ! → . after a command and vocative (printed has a colon)
    **Apply:** `Matt.15.22` la: `Dāvīdide!` → `Dāvīdide.`

168. **15:23** (punct) two main clauses joined in sense: , → ;
    **Apply:** `Matt.15.23` la: `eam,` → `eam;`

169. **15:26** (punct) no comma before et joining two infinitives
    **Apply:** `Matt.15.26` la: `pānem,` → `pānem`

170. **15:28** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.15.28` la: `Obtinētō` → `Obtinētō,`

171. **15:29** (punct) comma closes the ablative absolute (none after et)
    **Apply:** `Matt.15.29` la: `monte` → `monte,`

172. **15:30** (punct) no comma before et closing the list of objects
    **Apply:** `Matt.15.30` la: `mutilōs,` → `mutilōs`

173. **15:32** (punct) 2.4 participle phrase and relative clause marked off
    **Apply:** `Matt.15.32` la: `quī` → `quī,`
    **Apply:** `Matt.15.32` la: `habent` → `habent,`

174. **15:36** (punct) no comma before et joining two objects
    **Apply:** `Matt.15.36` la: `pānēs,` → `pānēs`

175. **16:6** (punct) 2.4 comma before ut completing Vidēte
    **Apply:** `Matt.16.6` la: `“Vidēte` → `“Vidēte,`

176. **16:7** (punct) no comma before acc. + inf.
    **Apply:** `Matt.16.7` la: `cōgitābant,` → `cōgitābant`

177. **16:9** (punct) indirect question (subj.) depends on meministis: no ? and capital before it, as in 16:10
    **Apply:** `Matt.16.9` la: `mīlium? Et` → `mīlium, et`

178. **16:11** (punct) comma before ut completing fit; none before acc. + inf.
    **Apply:** `Matt.16.11` la: `fit` → `fit,`
    **Apply:** `Matt.16.11` la: `intellegātis,` → `intellegātis`

179. **16:12** (punct) no comma before acc. + inf.
    **Apply:** `Matt.16.12` la: `intellēxērunt,` → `intellēxērunt`

180. **16:17** (punct) relative clause marked off
    **Apply:** `Matt.16.17` la: `meus` → `meus,`

181. **16:21** (punct) no comma before acc. + inf.
    **Apply:** `Matt.16.21` la: `discipulīs,` → `discipulīs`

182. **16:22** (punct) two main clauses: comma → ;
    **Apply:** `Matt.16.22` la: `Domine,` → `Domine;`

183. **16:28** (punct) relative clause quī hīc adsunt marked off (comma after proleptic hoc kept)
    **Apply:** `Matt.16.28` la: `eōrum` → `eōrum,`

184. **17:1** (punct) no comma before et/-que joining objects of one verb
    **Apply:** `Matt.17.1` la: `Petrum,` → `Petrum`
    **Apply:** `Matt.17.1` la: `Jācōbum,` → `Jācōbum`

185. **17:3** (punct) no comma before et joining subjects
    **Apply:** `Matt.17.3` la: `Mōsēs,` → `Mōsēs`

186. **17:8** (punct) ablative absolute marked off
    **Apply:** `Matt.17.8` la: `illī` → `illī,`
    **Apply:** `Matt.17.8` la: `oculīs` → `oculīs,`

187. **17:10** (punct) no comma before acc. + inf.
    **Apply:** `Matt.17.10` la: `scrībæ,` → `scrībæ`

188. **17:12** (punct) relative clause quæ voluēre marked off
    **Apply:** `Matt.17.12` la: `eī` → `eī,`
    **Apply:** `Matt.17.12` la: `voluēre` → `voluēre,`

189. **17:13** (punct) no comma before acc. + inf.
    **Apply:** `Matt.17.13` la: `discipulī,` → `discipulī`

190. **17:15** (punct) vocative marked off
    **Apply:** `Matt.17.15` la: `“Domine` → `“Domine,`

191. **17:24** (punct) colon before speech (introduced by hujusmodī verbīs): . → :
    **Apply:** `Matt.17.24` la: `exigēbant.` → `exigēbant:`

192. **17:25** (punct) no comma before an
    **Apply:** `Matt.17.25` la: `suīsne,` → `suīsne`

193. **18:1** (punct) indirect question marked off
    **Apply:** `Matt.18.1` la: `quærentēs` → `quærentēs,`

194. **18:6** (punct) no comma before the dat. + inf.; ablative absolute marked off
    **Apply:** `Matt.18.6` la: `præstāret, eī` → `præstāret eī,`

195. **18:7** (punct) relative clause marked off
    **Apply:** `Matt.18.7` la: `hominī` → `hominī,`

196. **18:9** (punct) no comma inside the infinitive phrase (as 18:8)
    **Apply:** `Matt.18.9` la: `habentem,` → `habentem`

197. **18:10** (punct) comma before nē completing Vidēte
    **Apply:** `Matt.18.10` la: `“Vidēte` → `“Vidēte,`

198. **18:12** (punct) ablative absolute marked off
    **Apply:** `Matt.18.12` la: `nōnne` → `nōnne,`

199. **18:13** (punct) no comma before comparative quam
    **Apply:** `Matt.18.13` la: `gaudēre,` → `gaudēre`

200. **18:25** (punct) no commas in a list of objects joined by -que/et
    **Apply:** `Matt.18.25` la: `ejus,` → `ejus`
    **Apply:** `Matt.18.25` la: `līberōs,` → `līberōs`

201. **18:32** (punct) participle phrase marked off both sides
    **Apply:** `Matt.18.32` la: `illud` → `illud,`

202. **19:1** (punct) 2.4 participle phrase marked off
    **Apply:** `Matt.19.1` la: `profectus` → `profectus,`

203. **19:22** (punct) 2.4 comma off the ablative absolute
    **Apply:** `Matt.19.22` la: `audītīs` → `audītīs,`

204. **19:24** (punct) no comma before comparative quam
    **Apply:** `Matt.19.24` la: `trājicī,` → `trājicī`

205. **19:29** (punct) no comma before aut joining objects of one verb
    **Apply:** `Matt.19.29` la: `domōs,` → `domōs`
    **Apply:** `Matt.19.29` la: `frātrēs,` → `frātrēs`
    **Apply:** `Matt.19.29` la: `sorōrēs,` → `sorōrēs`
    **Apply:** `Matt.19.29` la: `patrem,` → `patrem`
    **Apply:** `Matt.19.29` la: `mātrem,` → `mātrem`
    **Apply:** `Matt.19.29` la: `uxōrem,` → `uxōrem`
    **Apply:** `Matt.19.29` la: `līberōs,` → `līberōs`

206. **20:8** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Matt.20.8` la: `iīsque` → `iīsque,`

207. **20:9** (punct) relative clause marked off both sides
    **Apply:** `Matt.20.9` la: `vēnissent` → `vēnissent,`

208. **20:13** (punct) comma after the vocative
    **Apply:** `Matt.20.13` la: `‘Amīce` → `‘Amīce,`

209. **20:19** (punct) no comma in an et … et list
    **Apply:** `Matt.20.19` la: `illūdendum,` → `illūdendum`

210. **20:20** (punct) 2.4 ablative absolute marked off both sides
    **Apply:** `Matt.20.20` la: `præbitō` → `præbitō,`

211. **20:22** (punct) comma before the indirect question
    **Apply:** `Matt.20.22` la: `“Nescītis` → `“Nescītis,`

212. **20:25** (punct) ablative absolute marked off; no comma before the accusative and infinitive
    **Apply:** `Matt.20.25` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Matt.20.25` la: `iīs` → `iīs,`
    **Apply:** `Matt.20.25` la: `“Scītis,` → `“Scītis`

213. **20:28** (punct) ut clause marked off
    **Apply:** `Matt.20.28` la: `venit` → `venit,`

214. **20:34** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Matt.20.34` la: `vērō` → `vērō,`

215. **21:2** (punct) relative clause marked off; no comma before et joining two objects
    **Apply:** `Matt.21.2` la: `vīcum` → `vīcum,`
    **Apply:** `Matt.21.2` la: `ligātam,` → `ligātam`

216. **21:3** (punct) reported speech (accusative and infinitive): no colon
    **Apply:** `Matt.21.3` la: `dīcētis:` → `dīcētis`

217. **21:4** (punct) relative clause marked off
    **Apply:** `Matt.21.4` la: `accideret` → `accideret,`

218. **21:6** (punct) no comma between subject and verb (bare participle); sīcut clause marked off
    **Apply:** `Matt.21.6` la: `discipulī, fēcērunt` → `discipulī fēcērunt,`

219. **21:9** (punct) relative clause marked off
    **Apply:** `Matt.21.9` la: `eī` → `eī,`

220. **21:15** (punct) participle phrase marked off from the subject; indirect question marked off
    **Apply:** `Matt.21.15` la: `scrībæ videntēs` → `scrībæ, videntēs,`

221. **21:16** (punct) comma before the indirect question
    **Apply:** `Matt.21.16` la: `“Audīs` → `“Audīs,`

222. **21:18** (punct) 2.4 participle phrase marked off
    **Apply:** `Matt.21.18` la: `autem` → `autem,`
    **Apply:** `Matt.21.18` la: `repetēns` → `repetēns,`

223. **21:21** (punct) ut clause marked off
    **Apply:** `Matt.21.21` la: `jusseritis` → `jusseritis,`

224. **21:23** (punct) ? after each direct question (Greek ; twice)
    **Apply:** `Matt.21.23` la: `facis, et` → `facis? Et`

225. **21:24** (punct) comma before the indirect question
    **Apply:** `Matt.21.24` la: `dīcam` → `dīcam,`

226. **21:25** (punct) no comma before an
    **Apply:** `Matt.21.25` la: `cælōne,` → `cælōne`

227. **21:29** (punct) ablative absolute marked off
    **Apply:** `Matt.21.29` la: `tamen` → `tamen,`
    **Apply:** `Matt.21.29` la: `sententiā` → `sententiā,`

228. **21:30** (punct) comma before the vocative
    **Apply:** `Matt.21.30` la: `‘Faciam` → `‘Faciam,`

229. **21:43** (punct) no comma before the accusative and infinitive
    **Apply:** `Matt.21.43` la: `scītōte,` → `scītōte`

230. **22:2** (punct) relative clause (its verb dīmīsit in v3) marked off
    **Apply:** `Matt.22.2` la: `quōdam` → `quōdam,`

231. **22:3** (punct) sentence runs on from v2 (quī … dīmīsit): no capital
    **Apply:** `Matt.22.3` la: `Dīmīsit` → `dīmīsit`

232. **22:6** (punct) no comma between object and verb
    **Apply:** `Matt.22.6` la: `servōs,` → `servōs`

233. **22:10** (punct) relative clause quotquot invēnērunt marked off both sides
    **Apply:** `Matt.22.10` la: `congregārunt` → `congregārunt,`

234. **22:12** (punct) ut clause completing fit marked off
    **Apply:** `Matt.22.12` la: `fit` → `fit,`

235. **22:18** (punct) ablative absolute marked off both sides
    **Apply:** `Matt.22.18` la: `Jēsūs` → `Jēsūs,`

236. **22:24** (punct) sī clause marked off both sides
    **Apply:** `Matt.22.24` la: `ut` → `ut,`

237. **22:31** (punct) relative clause marked off
    **Apply:** `Matt.22.31` la: `lēgistis` → `lēgistis,`

238. **22:45** (punct) ut clause completing fit marked off
    **Apply:** `Matt.22.45` la: `fit` → `fit,`

239. **23:9** (punct) relative clause marked off
    **Apply:** `Matt.23.9` la: `Pater` → `Pater,`

240. **23:13** (punct) vocative marked off
    **Apply:** `Matt.23.13` la: `autem` → `autem,`

241. **23:14** (punct) vocative marked off
    **Apply:** `Matt.23.14` la: `vōbīs` → `vōbīs,`

242. **23:15** (punct) vocative marked off
    **Apply:** `Matt.23.15` la: `vōbīs` → `vōbīs,`

243. **23:16** (punct) vocative marked off
    **Apply:** `Matt.23.16` la: `vōbīs` → `vōbīs,`

244. **23:17** (punct) no comma before an; relative clause marked off
    **Apply:** `Matt.23.17` la: `aurum,` → `aurum`
    **Apply:** `Matt.23.17` la: `templum` → `templum,`

245. **23:19** (punct) no comma before an; relative clause marked off
    **Apply:** `Matt.23.19` la: `dōnārium,` → `dōnārium`
    **Apply:** `Matt.23.19` la: `āra` → `āra,`

246. **23:20** (punct) no comma in an et … et pair (as v21)
    **Apply:** `Matt.23.20` la: `jūrat, et` → `jūrat et`

247. **23:22** (punct) no comma in an et … et pair; relative clause marked off
    **Apply:** `Matt.23.22` la: `jūrat, et` → `jūrat et`
    **Apply:** `Matt.23.22` la: `eum` → `eum,`

248. **23:23** (punct) vocative and relative clause marked off; no comma before et joining words sharing a verb or in et … et
    **Apply:** `Matt.23.23` la: `vōbīs` → `vōbīs,`
    **Apply:** `Matt.23.23` la: `anēthum,` → `anēthum`
    **Apply:** `Matt.23.23` la: `omissīs` → `omissīs,`
    **Apply:** `Matt.23.23` la: `jūre,` → `jūre`
    **Apply:** `Matt.23.23` la: `pietāte,` → `pietāte`
    **Apply:** `Matt.23.23` la: `facere,` → `facere`

249. **23:25** (punct) vocative marked off
    **Apply:** `Matt.23.25` la: `vōbīs` → `vōbīs,`

250. **23:26** (punct) no comma before et joining two genitives
    **Apply:** `Matt.23.26` la: `pōculī,` → `pōculī`

251. **23:27** (punct) vocative marked off; no comma before et joining two ablatives
    **Apply:** `Matt.23.27` la: `vōbīs` → `vōbīs,`
    **Apply:** `Matt.23.27` la: `mortuōrum,` → `mortuōrum`

252. **23:28** (punct) no comma before -que joining two genitives of plēnī
    **Apply:** `Matt.23.28` la: `estis,` → `estis`

253. **23:29** (punct) vocative marked off
    **Apply:** `Matt.23.29` la: `vōbīs` → `vōbīs,`

254. **23:31** (punct) no comma before an accusative and infinitive
    **Apply:** `Matt.23.31` la: `testāminī,` → `testāminī`

255. **23:34** (punct) no comma in an et … et list
    **Apply:** `Matt.23.34` la: `vātēs,` → `vātēs`

256. **24:3** (punct) indirect question marked off; no comma before -que joining two genitives
    **Apply:** `Matt.24.3` la: `nōbīs` → `nōbīs,`
    **Apply:** `Matt.24.3` la: `tuī,` → `tuī`

257. **24:4** (punct) nē clause marked off
    **Apply:** `Matt.24.4` la: `“Vidēte` → `“Vidēte,`

258. **24:6** (punct) ut clause completing futūrum est and nē clause marked off
    **Apply:** `Matt.24.6` la: `autem` → `autem,`
    **Apply:** `Matt.24.6` la: `Vidēte` → `Vidēte,`

259. **24:7** (punct) no comma before et joining subjects of erunt
    **Apply:** `Matt.24.7` la: `pestēs],` → `pestēs]`

260. **24:15** (punct) relative clause inside the parenthesis marked off; the parenthesis kept (a true aside, NRSVue has it too)
    **Apply:** `Matt.24.15` la: `legit` → `legit,`

261. **24:38** (punct) relative clause marked off
    **Apply:** `Matt.24.38` la: `diem` → `diem,`

262. **24:42** (punct) indirect question marked off
    **Apply:** `Matt.24.42` la: `nescītis` → `nescītis,`

263. **24:43** (punct) indirect question marked off
    **Apply:** `Matt.24.43` la: `paterfamiliās` → `paterfamiliās,`

264. **24:45** (punct) no comma before atque joining two adjectives
    **Apply:** `Matt.24.45` la: `servus,` → `servus`

265. **24:46** (punct) relative clause and cum clause marked off
    **Apply:** `Matt.24.46` la: `servus quem` → `servus, quem,`

266. **24:50** (punct) no comma before -que joining two ablatives
    **Apply:** `Matt.24.50` la: `diē,` → `diē`

267. **25:1** (punct) 2.4 ablative absolute marked off (as in 25:3)
    **Apply:** `Matt.25.1` la: `quæ` → `quæ,`
    **Apply:** `Matt.25.1` la: `lucernīs` → `lucernīs,`

268. **25:2** (punct) no comma before et joining words that share erant
    **Apply:** `Matt.25.2` la: `stultæ,` → `stultæ`

269. **25:4** (punct) no comma between subject and verb
    **Apply:** `Matt.25.4` la: `prūdentēs,` → `prūdentēs`

270. **25:6** (punct) ! only where the Latin exclaims: none here, and none after a command
    **Apply:** `Matt.25.6` la: `spōnsus!` → `spōnsus.`
    **Apply:** `Matt.25.6` la: `obviam!’` → `obviam.’`

271. **25:14** (punct) 2.4 participle with words of its own marked off; no comma between subject and verb
    **Apply:** `Matt.25.14` la: `quīdam` → `quīdam,`

272. **25:21** (punct) no ! after a vocative: ! → .
    **Apply:** `Matt.25.21` la: `fidēlis!` → `fidēlis.`

273. **25:23** (punct) no ! after a vocative: ! → .
    **Apply:** `Matt.25.23` la: `fidēlis!` → `fidēlis.`

274. **25:24** (punct) ubi clauses marked off both sides
    **Apply:** `Matt.25.24` la: `metās` → `metās,`
    **Apply:** `Matt.25.24` la: `colligās` → `colligās,`

275. **25:28** (punct) relative clause marked off
    **Apply:** `Matt.25.28` la: `date` → `date,`

276. **25:29** (punct) relative clause quī nōn habet marked off both sides
    **Apply:** `Matt.25.29` la: `vērō` → `vērō,`

277. **25:33** (punct) stray comma between hædōs and autem
    **Apply:** `Matt.25.33` la: `hædōs,` → `hædōs`

278. **25:34** (punct) relative clause marked off; vocative marked off
    **Apply:** `Matt.25.34` la: `iīs` → `iīs,`
    **Apply:** `Matt.25.34` la: `‘Adeste` → `‘Adeste,`

279. **25:37** (punct) no capital after ? before an alternative (aut)
    **Apply:** `Matt.25.37` la: `Aut` → `aut`

280. **25:38** (punct) no capital after ? before an alternative (aut)
    **Apply:** `Matt.25.38` la: `Aut` → `aut`

281. **25:44** (punct) no comma before aut joining words that share vīdimus
    **Apply:** `Matt.25.44` la: `ēsurientem,` → `ēsurientem`
    **Apply:** `Matt.25.44` la: `sitientem,` → `sitientem`
    **Apply:** `Matt.25.44` la: `hospitem,` → `hospitem`
    **Apply:** `Matt.25.44` la: `nūdum,` → `nūdum`
    **Apply:** `Matt.25.44` la: `ægrum,` → `ægrum`

282. **25:45** (punct) inquam marked off as a parenthesis
    **Apply:** `Matt.25.45` la: `‘Profectō` → `‘Profectō,`

283. **26:4** (punct) no comma before ac joining two gerundives
    **Apply:** `Matt.26.4` la: `capiendō,` → `capiendō`

284. **26:13** (punct) no comma before the infinitive; fore, ut (as Mark 14:30 in the audit); ubicumque clause marked off
    **Apply:** `Matt.26.13` la: `habētōte, fore ut` → `habētōte fore, ut,`

285. **26:17** (punct) indirect question marked off; ut completing vellet
    **Apply:** `Matt.26.17` la: `quærentēs` → `quærentēs,`
    **Apply:** `Matt.26.17` la: `vellet` → `vellet,`

286. **26:19** (punct) ut (as) clause marked off
    **Apply:** `Matt.26.19` la: `discipulī` → `discipulī,`

287. **26:21** (punct) no comma before the infinitive; fore, ut
    **Apply:** `Matt.26.21` la: `scītōte, fore` → `scītōte fore,`

288. **26:24** (punct) no comma before an infinitive
    **Apply:** `Matt.26.24` la: `illī, nōn` → `illī nōn`

289. **26:29** (punct) no comma before acc. + inf.
    **Apply:** `Matt.26.29` la: `habētōte,` → `habētōte`

290. **26:34** (punct) fore, ut; the full stop inside the closing quotation mark (was negēs”.)
    **Apply:** `Matt.26.34` la: `“fore` → `“fore,`
    **Apply:** `Matt.26.34` la: `negēs”.` → `negēs.”`

291. **26:37** (punct) no comma before et inside the ablative absolute
    **Apply:** `Matt.26.37` la: `Petrō,` → `Petrō`

292. **26:39** (punct) ut completing fac
    **Apply:** `Matt.26.39` la: `fac` → `fac,`

293. **26:41** (punct) capital after . (flag; 1573 prints spiritus lowercase after its period)
    **Apply:** `Matt.26.41` la: `spīritus` → `Spīritus`

294. **26:46** (punct) no ! after commands
    **Apply:** `Matt.26.46` la: `Surgite! Eāmus!` → `Surgite, eāmus.`

295. **26:47** (punct) no comma before et joining two nouns
    **Apply:** `Matt.26.47` la: `gladiīs,` → `gladiīs`

296. **26:49** (punct) vocative marked off
    **Apply:** `Matt.26.49` la: `“Avē` → `“Avē,`

297. **26:52** (punct) relative clause marked off both sides
    **Apply:** `Matt.26.52` la: `enim` → `enim,`

298. **26:61** (punct) no comma before acc. + inf.; none before et joining infinitives under posse
    **Apply:** `Matt.26.61` la: `dīxisse,` → `dīxisse`
    **Apply:** `Matt.26.61` la: `dīruere,` → `dīruere`

299. **26:64** (punct) ut clause marked off; stray comma between dextram and its genitive; no comma before et joining the two participles
    **Apply:** `Matt.26.64` la: `“Est` → `“Est,`
    **Apply:** `Matt.26.64` la: `dextram, potestātis,` → `dextram potestātis`

300. **26:66** (punct) no comma before the verb governing the acc. + inf.
    **Apply:** `Matt.26.66` la: `esse,` → `esse`

301. **26:68** (punct) relative clause marked off
    **Apply:** `Matt.26.68` la: `sit quī` → `sit, quī`

302. **26:69** (punct) participle with words of its own marked off both sides
    **Apply:** `Matt.26.69` la: `Petrum` → `Petrum,`

303. **26:70** (punct) indirect question marked off
    **Apply:** `Matt.26.70` la: `sē` → `sē,`

304. **26:71** (punct) relative clause marked off
    **Apply:** `Matt.26.71` la: `iīs` → `iīs,`

305. **26:72** (punct) no comma before acc. + inf.
    **Apply:** `Matt.26.72` la: `negāvit,` → `negāvit`

306. **26:74** (punct) no comma before et joining infinitives under cœpit; none before acc. + inf.
    **Apply:** `Matt.26.74` la: `agere,` → `agere`
    **Apply:** `Matt.26.74` la: `cœpit,` → `cœpit`

307. **26:75** (punct) participle phrase marked off; no comma before fore; fore, ut; priusquam clause marked off (as Mark 14:72)
    **Apply:** `Matt.26.75` la: `Petrus` → `Petrus,`
    **Apply:** `Matt.26.75` la: `dīxisset, fore ut` → `dīxisset fore, ut,`

308. **27:3** (punct) 2.4 detached apposition opened (comma after prōditor already closes it)
    **Apply:** `Matt.27.3` la: `Jūdās` → `Jūdās,`

309. **27:9** (punct) 2.4 relative clause completing accidit marked off
    **Apply:** `Matt.27.9` la: `accidit` → `accidit,`

310. **27:13** (punct) 2.4 indirect question (subjunctive) marked off
    **Apply:** `Matt.27.13` la: `audīs` → `audīs,`

311. **27:15** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.27.15` la: `remittere` → `remittere,`

312. **27:17** (punct) no comma before an
    **Apply:** `Matt.27.17` la: `Barabbam,` → `Barabbam`

313. **27:21** (punct) 2.4 ut clause marked off both sides
    **Apply:** `Matt.27.21` la: `vellent` → `vellent,`

314. **27:29** (punct) vocative marked off
    **Apply:** `Matt.27.29` la: `“Salvē` → `“Salvē,`

315. **27:34** (punct) 2.4 cum clause marked off both sides
    **Apply:** `Matt.27.34` la: `ille` → `ille,`

316. **27:42** (punct) main clauses with their own subjects: comma before et
    **Apply:** `Matt.27.42` la: `cruce` → `cruce,`

317. **27:54** (punct) no comma before et joining subjects / ablatives sharing a verb; relative clause marked off
    **Apply:** `Matt.27.54` la: `vērō,` → `vērō`
    **Apply:** `Matt.27.54` la: `mōtū,` → `mōtū`
    **Apply:** `Matt.27.54` la: `iīs` → `iīs,`

318. **27:58** (punct) 2.4 participle with its own words marked off
    **Apply:** `Matt.27.58` la: `Is` → `Is,`

319. **27:61** (punct) no comma before et joining subjects
    **Apply:** `Matt.27.61` la: `Magdalēna,` → `Magdalēna`

320. **27:64** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.27.64` la: `populō,` → `populō`

321. **28:1** (punct) no comma before et joining subjects; none before the supine
    **Apply:** `Matt.28.1` la: `Magdalēna,` → `Magdalēna`
    **Apply:** `Matt.28.1` la: `Marīa,` → `Marīa`

322. **28:2** (punct) 2.4 participle with its own words marked off
    **Apply:** `Matt.28.2` la: `Dominī` → `Dominī,`

323. **28:6** (punct) 2.4 ubi clause marked off
    **Apply:** `Matt.28.6` la: `locum` → `locum,`

324. **28:7** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.28.7` la: `discipulīs,` → `discipulīs`

325. **28:8** (punct) 2.4 participle with its own words marked off both sides
    **Apply:** `Matt.28.8` la: `illæ` → `illæ,`

326. **28:13** (punct) no comma before accusative and infinitive
    **Apply:** `Matt.28.13` la: `“Dīcite,` → `“Dīcite`

327. **28:15** (punct) 2.4 ut clause marked off
    **Apply:** `Matt.28.15` la: `fēcērunt` → `fēcērunt,`

328. **28:18** (punct) 2.4 participle with its own words marked off
    **Apply:** `Matt.28.18` la: `Jēsūs` → `Jēsūs,`

329. **28:19** (punct) no comma in an et … et list
    **Apply:** `Matt.28.19` la: `Patris,` → `Patris`
    **Apply:** `Matt.28.19` la: `Fīliī,` → `Fīliī`

330. **28:20** (punct) 2.4 relative clause marked off
    **Apply:** `Matt.28.20` la: `exsequī` → `exsequī,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

331. **3:15** (para) an answer in a running exchange (13–15): no break; NRSVue none
    **Apply:** `Matt.3.15` la: `\p \v 15` → `\v 15`

332. **8:3** (para) para: answer in a running exchange (NRSVue 1–4 one paragraph)
    **Apply:** `Matt.8.3` la: `\p \v 3` → `\v 3`

333. **8:7** (para) para: answer in a running exchange (NRSVue 5–13 one)
    **Apply:** `Matt.8.7` la: `\p \v 7` → `\v 7`

334. **8:8** (para) para: answer in a running exchange
    **Apply:** `Matt.8.8` la: `\p \v 8` → `\v 8`

335. **8:22** (para) para: answer in a running exchange
    **Apply:** `Matt.8.22` la: `\p \v 22` → `\v 22`

336. **8:26** (para) para: answer in the exchange; no \p inside a verse (NRSVue 23–27 one)
    **Apply:** `Matt.8.26` la: `\p \v 26` → `\v 26`
    **Apply:** `Matt.8.26` la: `\p Deinde` → `Deinde`

337. **9:4** (para) para: answer within the exchange
    **Apply:** `Matt.9.4` la: `\p \v 4` → `\v 4`

338. **9:29** (para) para: answer in the exchange (NRSVue 27–31 one)
    **Apply:** `Matt.9.29` la: `\p \v 29` → `\v 29`

339. **13:37** (para) \p off: answer to 36's request (NRSVue no break)
    **Apply:** `Matt.13.37` la: `\p \v 37` → `\v 37`

340. **13:52** (para) \p off: same exchange (NRSVue 51–52 one paragraph)
    **Apply:** `Matt.13.52` la: `\p \v 52` → `\v 52`

341. **13:57** (para) mid-verse \p off (\p stands before \v; same scene)
    **Apply:** `Matt.13.57` la: `\p At` → `At`

342. **13:58** (para) \p off: the scene's close (NRSVue no break)
    **Apply:** `Matt.13.58` la: `\p \v 58` → `\v 58`

## Edge cases, for Nathan

**Decision:** 

343. **1:24** (punct) no comma between subject and verb; comparative ut clause marked off both sides
    **Apply:** `Matt.1.24` la: `Jōsēphus, fēcit` → `Jōsēphus fēcit,`

344. **2:2** (punct) indirect question marked off before its verb
    **Apply:** `Matt.2.2` la: `rēx` → `rēx,`

345. **3:10** (punct) participle phrase marked off both sides (edge: it restricts arbor omnis; or drop the comma instead)
    **Apply:** `Matt.3.10` la: `omnis` → `omnis,`

346. **4:4** (para) answer in a running exchange (scene 1–4); NRSVue no break
    **Apply:** `Matt.4.4` la: `\p \v 4` → `\v 4`

347. **4:7** (para) answer in the exchange of 5–7; NRSVue breaks here, the Latin rule decides
    **Apply:** `Matt.4.7` la: `\p \v 7` → `\v 7`

348. **4:10** (para) answer in the exchange of 8–10; NRSVue no break
    **Apply:** `Matt.4.10` la: `\p \v 10` → `\v 10`

349. **4:17** (punct) no comma before et joining infinitives (high); comma → ; between main clauses (edge)
    **Apply:** `Matt.4.17` la: `prædicāre,` → `prædicāre`
    **Apply:** `Matt.4.17` la: `vōs,` → `vōs;`

350. **4:18** (punct) detached apposition ejus germānum marked off; no comma before et joining the two names
    **Apply:** `Matt.4.18` la: `Petrum,` → `Petrum`
    **Apply:** `Matt.4.18` la: `Andrēam` → `Andrēam,`

351. **4:21** (punct) detached appositions Zebedæī fīlium, ejus frātrem marked off (brief's own example)
    **Apply:** `Matt.4.21` la: `Jācōbum` → `Jācōbum,`
    **Apply:** `Matt.4.21` la: `Jōhannem` → `Jōhannem,`

352. **5:12** (punct) comma → ; between main clauses (Greek ·)
    **Apply:** `Matt.5.12` la: `est,` → `est;`

353. **5:21** (quote punct) the second part is reported (accusative and infinitive): close the quotation after occīditō; relative quī occīderit marked off
    **Apply:** `Matt.5.21` la: `occīditō,\qt* quod` → `occīditō,’\qt* quod,`
    **Apply:** `Matt.5.21` la: `jūdiciō.’` → `jūdiciō.`

354. **6:1** (punct) comma → ; before the main clause aliōquī … (Greek ·)
    **Apply:** `Matt.6.1` la: `ostentātiōnem,` → `ostentātiōnem;`

355. **6:15** (form) TR's τὰ παραπτώματα αὐτῶν, absent from SBLGNT (NRSVue footnote): bracketed, decision 52
    **Apply:** `Matt.6.15` la: `sua dēlicta,` → `[sua dēlicta],`

356. **6:23** (punct) quantæ = how great!: ? → ! (SBLGNT no question; NRSVue exclaims)
    **Apply:** `Matt.6.23` la: `tenebræ?` → `tenebræ!`

357. **6:24** (punct) comma → ; before aut enim (main clauses, Greek ·)
    **Apply:** `Matt.6.24` la: `dominīs,` → `dominīs;`

358. **6:25** (form punct) no comma before comparative quam (high); bibitūrīve bracketed, TR καὶ τί πίητε absent from SBLGNT (edge: NA brackets it)
    **Apply:** `Matt.6.25` la: `bibitūrīve,` → `[bibitūrīve],`
    **Apply:** `Matt.6.25` la: `sit,` → `sit`
    **Apply:** `Matt.6.25` la: `corpus,` → `corpus`

359. **7:9** (para,quote) para: 9–11 argue 7–8 (one unit, NRSVue no break); “ goes with the \p
    **Apply:** `Matt.7.9` la: `\p \v 9 “Jam` → `\v 9 Jam`

360. **7:12** (para,quote,punct) para: igitur sums up the teaching (NRSVue breaks here); 2.4 ut-clause completing vultis marked off
    **Apply:** `Matt.7.12` la: `\v 12 Quidquid` → `\p \v 12 “Quidquid`
    **Apply:** `Matt.7.12` la: `vultis` → `vultis,`

361. **8:9** (punct) 2.4 relative quibus præsum marked off (inside eōrum … mīlitum); ; between list items with commas of their own
    **Apply:** `Matt.8.9` la: `eōrum` → `eōrum,`
    **Apply:** `Matt.8.9` la: `præsum` → `præsum,`
    **Apply:** `Matt.8.9` la: `jubeō, it, sī` → `jubeō, it; sī`
    **Apply:** `Matt.8.9` la: `venit,` → `venit;`

362. **8:10** (punct) no comma between subject and verb (mīrātus alone); edge: no comma before acc.+inf., colon after proleptic hoc
    **Apply:** `Matt.8.10` la: `Jēsūs,` → `Jēsūs`
    **Apply:** `Matt.8.10` la: `cōnfirmō,` → `cōnfirmō:`

363. **8:11** (punct) edge: no comma before acc.+inf.; colon after sīc, which leads up to it
    **Apply:** `Matt.8.11` la: `habētōte,` → `habētōte:`

364. **9:16** (para,quote) para: the same answer goes on (NRSVue no break); “ goes with the \p
    **Apply:** `Matt.9.16` la: `\p \v 16 “Neque` → `\v 16 Neque`

365. **10:2** (punct) list after colon lower case; no comma before et joining the pair (as Philippus et Bartholomæus)
    **Apply:** `Matt.10.2` la: `Prīmus,` → `prīmus,`
    **Apply:** `Matt.10.2` la: `Petrus,` → `Petrus`
    **Apply:** `Matt.10.2` la: `fīlius,` → `fīlius`

366. **10:3** (slip,punct) S: stray soft hyphen (U+00AD) inside cognōminātus; no comma before et joining the pair (edge)
    **Apply:** `Matt.10.3` la: `Alphæī,` → `Alphæī`
    **Apply:** `Matt.10.3` la: `cognōmi­nātus]` → `cognōminātus]`

367. **10:4** (punct) no comma before et joining the pair; apposition is quī… kept
    **Apply:** `Matt.10.4` la: `Cananīta,` → `Cananīta`

368. **10:15** (punct) colon before the statement hoc leads up to (edge); no comma before comparative quam
    **Apply:** `Matt.10.15` la: `habēte,` → `habēte:`
    **Apply:** `Matt.10.15` la: `gente,` → `gente`
    **Apply:** `Matt.10.15` la: `jūdiciī,` → `jūdiciī`

369. **10:23** (punct) colon before the statement Hoc leads up to (edge, as 10:15)
    **Apply:** `Matt.10.23` la: `cōnfirmō,` → `cōnfirmō:`

370. **11:2** (note) note removed? TR δύο, older codices διὰ: a number, not the story (edge)
    **Apply:** `Matt.11.2` la: `duōs\f + \fr 11:2 \ft Cōdicēs antīquiōrēs habent διὰ τῶν μαθητῶν αὐτοῦ, ‘per discipulōs suōs’.\f*,` → `duōs,`

371. **11:3** (punct) relative clause marked off (comma before an only as its close; edge)
    **Apply:** `Matt.11.3` la: `es quī` → `es, quī`

372. **11:22** (punct) colon before what sīc leads up to (edge); no comma before comparative quam
    **Apply:** `Matt.11.22` la: `habētōte,` → `habētōte:`
    **Apply:** `Matt.11.22` la: `jūdiciī,` → `jūdiciī`

373. **12:6** (punct,note) no comma before acc. and inf. (high); note edge: TR μείζων (masc., a greater one), SBLGNT μεῖζον (something greater), said of Christ
    **Apply:** `Matt.12.6` la: `scītōte,` → `scītōte`
    **Apply:** `Matt.12.6` la: `majōrem` → `majōrem\f + \fr 12:6 \ft Cōdicēs antīquiōrēs habent μεῖζον, ‘majus’.\f*`

374. **12:10** (punct,quote) cum clause marked off (high); flag: direct question (indicative licet) in narrative takes “…”, capital An (edge)
    **Apply:** `Matt.12.10` la: `ubi` → `ubi,`
    **Apply:** `Matt.12.10` la: `‘an` → `“An`
    **Apply:** `Matt.12.10` la: `licet?’` → `licet?”`

375. **12:25** (punct) participle phrases marked off both sides, no lone comma between subject and verb (edge: or none, as attributive)
    **Apply:** `Matt.12.25` la: `intellegēns Jēsūs,` → `intellegēns, Jēsūs`
    **Apply:** `Matt.12.25` la: `rēgnum` → `rēgnum,`
    **Apply:** `Matt.12.25` la: `familia` → `familia,`

376. **12:44** (punct) Postquam … ubi … has no main clause; it runs into 12:45 vādit (edge)
    **Apply:** `Matt.12.44` la: `nancīscitur.` → `nancīscitur,`

377. **12:45** (punct) main clause of 12:44's Postquam (edge, with 12:44)
    **Apply:** `Matt.12.45` la: `Vādit` → `vādit`

378. **13:27** (para) para: the servants' exchange (27–30) stays in the parable's paragraph 24–30 (NRSVue one paragraph); “ reopening dropped
    **Apply:** `Matt.13.27` la: `\p \v 27 “Igitur` → `\v 27 Igitur`

379. **13:28** (para, punct) para: answers in one exchange, mid-verse \p off; “ dropped; comma before ut clause completing vīs
    **Apply:** `Matt.13.28` la: `\p \v 28 “Quibus` → `\v 28 Quibus`
    **Apply:** `Matt.13.28` la: `\p Et` → `Et`
    **Apply:** `Matt.13.28` la: `igitur` → `igitur,`

380. **13:29** (para) para: answer in the running exchange; “ dropped
    **Apply:** `Matt.13.29` la: `\p \v 29 “‘Nōn,’` → `\v 29 ‘Nōn,’`

381. **13:38** (punct) no comma between subject and verb (edge: Castellio's comma marks the resumption)
    **Apply:** `Matt.13.38` la: `sēmen,` → `sēmen`

382. **13:47** (punct) ēverriculō … colligentī is the dative after simile, not an ablative absolute: its commas off (edge)
    **Apply:** `Matt.13.47` la: `rēgnum,` → `rēgnum`

383. **14:13** (punct) comma closes the ablative absolute; new subject and action after seorsum: , → . (edge: ; possible)
    **Apply:** `Matt.14.13` la: `audītō Jēsūs` → `audītō, Jēsūs`
    **Apply:** `Matt.14.13` la: `seorsum, quō` → `seorsum. Quō`

384. **16:1** (punct) no comma between subject and verb (edge: or mark off the participle, Tum, eum adgressī, …)
    **Apply:** `Matt.16.1` la: `Saddūcæī,` → `Saddūcæī`

385. **16:20** (punct) decision 52: SBLGNT lacks Ἰησοῦς (TR has it); bracket (edge: one word)
    **Apply:** `Matt.16.20` la: `Jēsum` → `[Jēsum]`

386. **17:6** (punct) no comma between subject and verb (edge: participle phrase contains the subject)
    **Apply:** `Matt.17.6` la: `discipulī,` → `discipulī`

387. **17:17** (punct) exclamation with ō: . → ! (edge: also a vocative)
    **Apply:** `Matt.17.17` la: `nātiō.` → `nātiō!`

388. **17:19** (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.17.19` la: `seorsum,` → `seorsum`

389. **18:27** (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.18.27` la: `dominus,` → `dominus`

390. **18:31** (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.18.31` la: `cōnservī,` → `cōnservī`

391. **18:34** (punct) dōnec clause marked off (high); subject–verb comma dropped (edge, as 16.1)
    **Apply:** `Matt.18.34` la: `dominus,` → `dominus`
    **Apply:** `Matt.18.34` la: `tortōribus` → `tortōribus,`

392. **19:3** (punct) comma before the indirect question (an = whether, not an alternative)
    **Apply:** `Matt.19.3` la: `quærentēs` → `quærentēs,`

393. **19:5** (punct) the direct question begun 19:4 (Nōn lēgistis …) ends with ?, Greek ;
    **Apply:** `Matt.19.5` la: `carō.’\qt*` → `carō’\qt*?`

394. **19:18** (quote) quoted commandments in ‘…’ as at 19:5; Illa leads into them: inquit, not inquit.
    **Apply:** `Matt.19.18` la: `inquit.` → `inquit,`
    **Apply:** `Matt.19.18` la: `Nē occīditō.` → `‘Nē occīditō.`

395. **19:19** (quote) closes the ‘…’ opened at 19:18
    **Apply:** `Matt.19.19` la: `dīligitō.\qt*”` → `dīligitō.’\qt*”`

396. **20:1** (punct) no comma before comparative ac after perinde (as before comparative quam)
    **Apply:** `Matt.20.1` la: `rēgnō,` → `rēgnō`

397. **20:27** (punct) dash → comma before sīcut (20:28)
    **Apply:** `Matt.20.27` la: `vester—` → `vester,`

398. **21:12** (punct) 2.4 participle phrase marked off (high); edge: Deī is the TR's τοῦ Θεοῦ, which SBLGNT omits, bracketed under decision 52?
    **Apply:** `Matt.21.12` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Matt.21.12` la: `Deī` → `[Deī]`

399. **21:32** (punct) quod … nōn mūtāstis is a new main clause (connecting relative): comma → ;
    **Apply:** `Matt.21.32` la: `crēdiderint,` → `crēdiderint;`

400. **21:45** (para) the narrative turns after the parable's close at 21:44; NRSVue breaks
    **Apply:** `Matt.21.45` la: `\v 45` → `\p \v 45`

401. **22:4** (punct) the command veniant is a new main clause: comma → ;
    **Apply:** `Matt.22.4` la: `parāta,` → `parāta;`

402. **22:11** (para,quote) new scene (the king's inspection), NRSVue breaks here; speech reopens with “
    **Apply:** `Matt.22.11` la: `\v 11 Ingressus` → `\p \v 11 “Ingressus`

403. **22:17** (punct) indirect question marked off; no ? after an indirect question (Latin is indirect, Greek and NRSVue direct)
    **Apply:** `Matt.22.17` la: `nōbīs` → `nōbīs,`
    **Apply:** `Matt.22.17` la: `necne?”` → `necne.”`

404. **22:32** (punct) no comma between subject and predicate (God is not God of the dead)
    **Apply:** `Matt.22.32` la: `Deus, mortuōrum` → `Deus mortuōrum`

405. **23:37** (punct) quotiēns = how often!: . → ! (Greek and NRSVue ask or exclaim)
    **Apply:** `Matt.23.37` la: `nōluistis.` → `nōluistis!`

406. **23:39** (punct) no comma before the accusative and infinitive; colon before the quotation
    **Apply:** `Matt.23.39` la: `habētōte,` → `habētōte`
    **Apply:** `Matt.23.39` la: `dīcātis,` → `dīcātis:`

407. **24:2** (punct) hoc leads up to the accusative and infinitive: comma → colon; ut clause completing fore marked off
    **Apply:** `Matt.24.2` la: `cōnfirmō, fore` → `cōnfirmō: fore,`

408. **24:19** (punct) hei exclaims: . → !; no comma before et joining two datives
    **Apply:** `Matt.24.19` la: `ferentibus,` → `ferentibus`
    **Apply:** `Matt.24.19` la: `tempore.` → `tempore!`

409. **24:24** (punct) no comma before -que joining two subjects; parenthesis → commas (a sī clause inside the ut clause)
    **Apply:** `Matt.24.24` la: `Chrīstī,` → `Chrīstī`
    **Apply:** `Matt.24.24` la: `dēcipiantur (sī` → `dēcipiantur, sī`
    **Apply:** `Matt.24.24` la: `posset)` → `posset,`

410. **24:34** (punct) hoc leads up to the accusative and infinitive: comma → colon (as 24:2)
    **Apply:** `Matt.24.34` la: `cōnfirmō,` → `cōnfirmō:`

411. **24:48** (punct) participle phrase marked off from its subject; no comma before the accusative and infinitive
    **Apply:** `Matt.24.48` la: `servus` → `servus,`
    **Apply:** `Matt.24.48` la: `cōgitāns,` → `cōgitāns`

412. **25:10** (punct) relative quæ parātæ erant marked off both sides (edge: comma after the connecting cum quō)
    **Apply:** `Matt.25.10` la: `quō` → `quō,`

413. **25:26** (punct) no ! after a vocative (edge: ! → , since the cum clause runs into dēbuistī 25:27; or . with Cum); no comma before acc. + inf. after scīrēs; ubi clauses marked off
    **Apply:** `Matt.25.26` la: `serve! Cum scīrēs,` → `serve, cum scīrēs`
    **Apply:** `Matt.25.26` la: `metere` → `metere,`
    **Apply:** `Matt.25.26` la: `colligere` → `colligere,`

414. **26:3** (para punct) no comma before et joining subjects that share coiērunt (the comma after populī went with them); edge: \p, the scene turns from Jesus' words to the plot (NRSVue breaks here)
    **Apply:** `Matt.26.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Matt.26.3` la: `pontificēs,` → `pontificēs`
    **Apply:** `Matt.26.3` la: `scrībæ,]` → `scrībæ]`
    **Apply:** `Matt.26.3` la: `populī,` → `populī`

415. **26:73** (punct) edge: headless relative quī aderant (the subject) marked off, as 25:10
    **Apply:** `Matt.26.73` la: `post` → `post,`
    **Apply:** `Matt.26.73` la: `aderant` → `aderant,`

416. **27:22** (punct) colon before speech, as Cui Jēsūs: in 27:11 (comma → colon)
    **Apply:** `Matt.27.22` la: `omnēs,` → `omnēs:`

417. **27:55** (para) new subject (the women watching); NRSVue breaks here
    **Apply:** `Matt.27.55` la: `\v 55` → `\p \v 55`

418. **27:66** (punct) comma between object and verb removed
    **Apply:** `Matt.27.66` la: `custōdiam,` → `custōdiam`

419. **28:4** (punct) no comma between subject and verb (participle phrase is attributive before custōdēs)
    **Apply:** `Matt.28.4` la: `custōdēs,` → `custōdēs`
