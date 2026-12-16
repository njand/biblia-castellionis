# Ps: the final audit's changes

Built by `python -m pipeline audit Ps --proposals` from the readers' verses (`data/review/audit/Ps/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **20:9** (slip,punct) S: ablative absolute needs Jōvā (as 22:28 Jōvā rēgnum tenente; 1738 Ioua); 2.4 no comma before et joining the two participles
    **Apply:** `Ps.20.9` la: `Jōva` → `Jōvā`
    **Apply:** `Ps.20.9` la: `dēfendente,` → `dēfendente`

2. **44:3** (slip,punct) slip: 1738 *suis eis lacerti* (leaf 666) a misprint: *suī* agrees with *lacertī*; 1573 prints *suí eis lacerti* (canvas 388, MDZ OCR), 1750 *sui eis*. With r6 row (colon before sed → ;)
    **Apply:** `Ps.44.3` la: `suīs iīs` → `suī iīs`
    **Apply:** `Ps.44.3` la: `victōriam:` → `victōriam;`

3. **50:15** (slip,punct) S: stray backslash (text/PSA.usfm line 2095 reads \q1, a doubled backslash) dropped; 2.2 colon → ;; speech ends: ; → .
    **Apply:** `Ps.50.15` la: `invocātō:` → `invocātō;`
    **Apply:** `Ps.50.15` la: `honōrēs;” \b \` → `honōrēs.” \b`

4. **107:43** (slip) slip: *intelliget* → *intelleget*, the approved intelleg- spelling (decision 37; edition 255 intelleg- : 3 intellig-)
    **Apply:** `Ps.107.43` la: `intelliget` → `intelleget`

5. **145:16** (slip) S: ablative (absolute) apertā manū needs long ā; Hebrew 'opening your hand'
    **Apply:** `Ps.145.16` la: `Apertaque` → `Apertāque`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

6. **119:100** (form) S: spelling intelleg- by the approved orthography rows (decision 37; intelligentia → intellegentia, 2026-12-09); the only intelli- in the Psalms
    **Apply:** `Ps.119.100` la: `intelligentiā` → `intellegentiā`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **66:3** (punct,quote) speech without inquit takes a colon; Ō quam exclaims: ? → !; after-? flag: capital Tibi
    **Apply:** `Ps.66.3` la: `Deō,` → `Deō:`
    **Apply:** `Ps.66.3` la: `facta?` → `facta!`
    **Apply:** `Ps.66.3` la: `tibi,` → `Tibi,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

8. **2:1** (punct) 2.5 capital after ? (a new question; flag)
    **Apply:** `Ps.2.1` la: `populī` → `Populī`

9. **2:2** (punct) 2.5 capital after ? (a new question; flag)
    **Apply:** `Ps.2.2` la: `coeunt` → `Coeunt`

10. **2:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.2.3` la: `nexūs:` → `nexūs;`

11. **2:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.2.4` la: `cælicola:` → `cælicola;`

12. **2:5** (punct) 2.2 the LORD's speech (2:6) has no inquit: colon before it
    **Apply:** `Ps.2.5` la: `perturbābit.` → `perturbābit:`

13. **2:7** (punct) comma splice before the new imperative sentence of 2:8 → ;
    **Apply:** `Ps.2.7` la: `genuī,` → `genuī;`

14. **2:8** (punct) 2.2 colon before the relative clause of 2:9 → comma
    **Apply:** `Ps.2.8` la: `dabō:` → `dabō,`

15. **2:9** (punct) 2.4 participle phrase marked off (opening comma)
    **Apply:** `Ps.2.9` la: `tū` → `tū,`

16. **3:3** (punct) 2.4 no comma before et joining two nouns
    **Apply:** `Ps.3.3` la: `clipeus,` → `clipeus`

17. **3:4** (punct) 2.4 participle phrase marked off; 2.2 colon leading into nothing → ;
    **Apply:** `Ps.3.4` la: `Quī` → `Quī,`
    **Apply:** `Ps.3.4` la: `exaudīs:` → `exaudīs;`

18. **4:1** (punct) 2.1 ! after a relative clause, not an exclamation → .
    **Apply:** `Ps.4.1` la: `explicās!` → `explicās.`

19. **4:2** (punct) 2.5 capital after ? (new question; flag); 2.4 participle phrase marked off
    **Apply:** `Ps.4.2` la: `quousque falsa` → `Quousque, falsa`

20. **4:6** (punct) 2.4 vocative marked off
    **Apply:** `Ps.4.6` la: `vultūs` → `vultūs,`

21. **4:7** (punct) 2.4 no comma before atque joining two nouns; 2.2 colon before the parallel relative of 4:8 → comma
    **Apply:** `Ps.4.7` la: `frūmentī,` → `frūmentī`
    **Apply:** `Ps.4.7` la: `abundant:` → `abundant,`

22. **5:1** (punct) 2.2 colons between parallel imperatives → ;
    **Apply:** `Ps.5.1` la: `Jōva:` → `Jōva;`
    **Apply:** `Ps.5.1` la: `meam:` → `meam;`

23. **5:2** (punct) 2.2 ; before a short enim reason
    **Apply:** `Ps.5.2` la: `Deus.` → `Deus;`
    **Apply:** `Ps.5.2` la: `Tē` → `tē`

24. **5:5** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ps.5.5` la: `īnsānī:` → `īnsānī;`
    **Apply:** `Ps.5.5` la: `omnēs:` → `omnēs;`

25. **5:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.5.6` la: `perdis:` → `perdis;`

26. **5:8** (punct) 2.2 colon before a participle phrase → comma
    **Apply:** `Ps.5.8` la: `meōs:` → `meōs,`

27. **5:9** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.5.9` la: `est: \q2` → `est; \q2`
    **Apply:** `Ps.5.9` la: `est: \q1` → `est; \q1`
    **Apply:** `Ps.5.9` la: `patēns:` → `patēns;`

28. **5:10** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.5.10` la: `Deus:` → `Deus;`
    **Apply:** `Ps.5.10` la: `cōnsiliīs:` → `cōnsiliīs;`

29. **5:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.5.11` la: `cōnfīdunt:` → `cōnfīdunt;`

30. **6:1** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.6.1` la: `animadvertere:` → `animadvertere;`

31. **6:2** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ps.6.2` la: `Jōva:` → `Jōva;`
    **Apply:** `Ps.6.2` la: `perturbātum:` → `perturbātum;`

32. **6:4** (punct) 2.2 colons between parallel imperatives → ;
    **Apply:** `Ps.6.4` la: `Jōva:` → `Jōva;`
    **Apply:** `Ps.6.4` la: `animam:` → `animam;`

33. **6:5** (punct) 2.5 capital after ? (new question; flag)
    **Apply:** `Ps.6.5` la: `apud` → `Apud`

34. **6:6** (punct) 2.2 colons before participle phrases → commas
    **Apply:** `Ps.6.6` la: `gemendō:` → `gemendō,`
    **Apply:** `Ps.6.6` la: `madefaciēns:` → `madefaciēns,`

35. **6:8** (punct) 2.4 vocative marked off; 2.2 ; before nam
    **Apply:** `Ps.6.8` la: `mē` → `mē,`
    **Apply:** `Ps.6.8` la: `maleficī:` → `maleficī;`

36. **6:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.6.9` la: `supplicātiōnem:` → `supplicātiōnem;`

37. **7:3** (punct) 2.2 colons between parallel sī clauses → commas
    **Apply:** `Ps.7.3` la: `fēcī:` → `fēcī,`
    **Apply:** `Ps.7.3` la: `habeō:` → `habeō,`

38. **7:4** (punct) 2.2 colon closing the sī clauses before the apodosis (7:5) → comma
    **Apply:** `Ps.7.4` la: `spoliāvī:` → `spoliāvī,`

39. **7:5** (punct) 2.2 colon before -que joining a second verb of the same subject → comma
    **Apply:** `Ps.7.5` la: `animam:` → `animam,`

40. **7:6** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma after et before the nested relative
    **Apply:** `Ps.7.6` la: `īram:` → `īram;`
    **Apply:** `Ps.7.6` la: `et,` → `et`

41. **7:9** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `Ps.7.9` la: `ut,` → `ut`

42. **7:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.7.11` la: `est:` → `est;`

43. **7:12** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.7.12` la: `acuit:` → `acuit;`

44. **7:13** (punct) the sentence ends; 7:14 Ēn begins a new one (and keeps its stanza break)
    **Apply:** `Ps.7.13` la: `sagittīs;` → `sagittīs.`

45. **7:14** (punct) 2.5 capital for the new sentence; 2.2 colon before et + same subject → comma; 2.4 phrase facinore gravidus closed by a comma, none after et
    **Apply:** `Ps.7.14` la: `ēn` → `Ēn`
    **Apply:** `Ps.7.14` la: `inīquitātem:` → `inīquitātem,`
    **Apply:** `Ps.7.14` la: `gravidus` → `gravidus,`

46. **8:7** (punct) 2.4 no comma before the correlative quam (tam … quam)
    **Apply:** `Ps.8.7` la: `majōra,` → `majōra`

47. **9:1** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.9.1` la: `mīrācula:` → `mīrācula;`

48. **9:2** (punct) 2.2 colon before the dependent cum clause (9:3) → comma
    **Apply:** `Ps.9.2` la: `nōmen:` → `nōmen,`

49. **9:4** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Ps.9.4` la: `causam,` → `causam`

50. **9:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.9.5` la: `prōtēlās:` → `prōtēlās;`

51. **9:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.9.6` la: `vāstātiōnēs:` → `vāstātiōnēs;`

52. **9:7** (punct) 2.2 colon before et + a second verb of the same subject (9:8) → comma
    **Apply:** `Ps.9.7` la: `perpetuum:` → `perpetuum,`

53. **9:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.9.8` la: `dīcet:` → `dīcet;`

54. **9:11** (punct) 2.2 colon before the relative clause of 9:12 → comma
    **Apply:** `Ps.9.11` la: `nātūram:` → `nātūram,`

55. **9:13** (punct) 2.2 colons between parallel imperatives → ;; colon before the ut clause of 9:14 → comma
    **Apply:** `Ps.9.13` la: `Jōva:` → `Jōva;`
    **Apply:** `Ps.9.13` la: `ōsōribus:` → `ōsōribus;`
    **Apply:** `Ps.9.13` la: `lētī:` → `lētī,`

56. **9:14** (punct) the sentence ends (1738 begins 9:15 with a capital, Demerguntur)
    **Apply:** `Ps.9.14` la: `ēnarrem:` → `ēnarrem.`

57. **9:15** (punct) 2.5 capital for the new sentence (1738 Demerguntur); 2.2 colons → ;
    **Apply:** `Ps.9.15` la: `dēmerguntur` → `Dēmerguntur`
    **Apply:** `Ps.9.15` la: `gentēs:` → `gentēs;`
    **Apply:** `Ps.9.15` la: `rētī:` → `rētī;`

58. **9:19** (punct) comma splice before the jussive main clause → ;
    **Apply:** `Ps.9.19` la: `hominēs,` → `hominēs;`

59. **9:20** (punct) 2.4 no commas round the accusative and infinitive
    **Apply:** `Ps.9.20` la: `quō,` → `quō`
    **Apply:** `Ps.9.20` la: `esse,` → `esse`

60. **10:1** (punct) 2.5 capital after ? (a new question; flag)
    **Apply:** `Ps.10.1` la: `cūr` → `Cūr`

61. **10:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.10.5` la: `sunt:` → `sunt;`

62. **10:7** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.10.7` la: `perfidiā:` → `perfidiā;`

63. **10:9** (punct) 2.2 colon between clauses → ;; colon before the participle phrase → comma
    **Apply:** `Ps.10.9` la: `lustrīs:` → `lustrīs;`
    **Apply:** `Ps.10.9` la: `invādendōs:` → `invādendōs,`

64. **10:10** (punct) 2.2 colon before the participle phrase of 10:11 → comma
    **Apply:** `Ps.10.10` la: `dērelictī:` → `dērelictī,`

65. **10:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.10.11` la: `cōgitāns,` → `cōgitāns`

66. **10:13** (punct) 2.4 no comma between the accusative and infinitive and its participle (phrase opened by the comma after impius)
    **Apply:** `Ps.10.13` la: `animadversūrum,` → `animadversūrum`

67. **10:14** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma before et joining two nouns
    **Apply:** `Ps.10.14` la: `redigās:` → `redigās;`
    **Apply:** `Ps.10.14` la: `tūtor,` → `tūtor`

68. **10:18** (punct) 2.4 no comma before -que joining two words
    **Apply:** `Ps.10.18` la: `pūpillīs,` → `pūpillīs`

69. **11:1** (punct) 2.4 vocative volucris marked off (vocative per ps1-151-ch11.md)
    **Apply:** `Ps.11.1` la: `montem` → `montem,`

70. **11:5** (punct) 2.4 no comma between the object and its participle
    **Apply:** `Ps.11.5` la: `amantēs,` → `amantēs`

71. **11:6** (punct) 2.4 no comma before -que closing a series; comma splice between main clauses → ;
    **Apply:** `Ps.11.6` la: `sulphur,` → `sulphur`
    **Apply:** `Ps.11.6` la: `dēpluet,` → `dēpluet;`

72. **12:1** (punct) 2.2 ; before nam
    **Apply:** `Ps.12.1` la: `Jōva:` → `Jōva;`

73. **12:4** (punct) 2.2 colons leading into nothing → ; and . (the question its own sentence)
    **Apply:** `Ps.12.4` la: `pollēbimus:` → `pollēbimus;`
    **Apply:** `Ps.12.4` la: `sunt: quis` → `sunt. Quis`

74. **13:1** (punct) 2.4 vocative marked off; 2.5 capital after ? (new question; flag)
    **Apply:** `Ps.13.1` la: `tandem` → `tandem,`
    **Apply:** `Ps.13.1` la: `quousque` → `Quousque`

75. **13:2** (punct) 2.5 capital after ? (new question; flag)
    **Apply:** `Ps.13.2` la: `quousque` → `Quousque`

76. **13:3** (punct) 2.2 colon before the parallel nē clause of 13:4 → comma
    **Apply:** `Ps.13.3` la: `dormiam:` → `dormiam,`

77. **13:4** (punct) 2.2/2.3 colon before a dependent clause → comma; no comma after nē before the ablative absolute
    **Apply:** `Ps.13.4` la: `jactet:` → `jactet,`
    **Apply:** `Ps.13.4` la: `nē,` → `nē`

78. **13:5** (punct) 2.4 participle phrase marked off
    **Apply:** `Ps.13.5` la: `vērō` → `vērō,`

79. **14:1** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon leading into nothing → ;
    **Apply:** `Ps.14.1` la: `īnsānī,` → `īnsānī`
    **Apply:** `Ps.14.1` la: `Deum:` → `Deum;`

80. **15:1** (punct) 2.5 capital after ? (new question; flag)
    **Apply:** `Ps.15.1` la: `quis in` → `Quis in`

81. **15:3** (punct) 2.2 colons leading into nothing inside one relative clause → commas
    **Apply:** `Ps.15.3` la: `dētrectat:` → `dētrectat,`
    **Apply:** `Ps.15.3` la: `alterī:` → `alterī,`

82. **15:4** (punct) 2.4 participle phrase marked off; 2.2 colon inside the relative clause → comma
    **Apply:** `Ps.15.4` la: `Quī` → `Quī,`
    **Apply:** `Ps.15.4` la: `honōrat:` → `honōrat,`

83. **16:2** (punct) 2.2 colon after the cum clause before its main clause (16:3) → comma
    **Apply:** `Ps.16.2` la: `indigus:` → `indigus,`

84. **16:5** (punct) 2.4 vocative marked off
    **Apply:** `Ps.16.5` la: `Tū` → `Tū,`

85. **16:6** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.16.6` la: `regiō:` → `regiō;`

86. **16:9** (punct) 2.2 colon before the quoniam clause of 16:10 → comma
    **Apply:** `Ps.16.9` la: `dēgit:` → `dēgit,`

87. **17:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.17.1` la: `querimōniæ:` → `querimōniæ;`

88. **17:2** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.17.2` la: `proficīscātur:` → `proficīscātur;`

89. **17:3** (punct) 2.2 colon after the concessive clause before its main clause → comma; 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.17.3` la: `explōrēs:` → `explōrēs,`
    **Apply:** `Ps.17.3` la: `dēprehendēs,` → `dēprehendēs`

90. **17:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.17.6` la: `Deus:` → `Deus;`

91. **17:9** (punct) 2.3 colon between parallel phrases with commas of their own → ;; colon before the relative's second verb (17:10 et … loquuntur) → comma
    **Apply:** `Ps.17.9` la: `īnfestant:` → `īnfestant;`
    **Apply:** `Ps.17.9` la: `circumvāllant:` → `circumvāllant,`

92. **17:11** (punct) 2.2 colon before the apposition similēs (17:12) → comma
    **Apply:** `Ps.17.11` la: `conquinīscant:` → `conquinīscant,`

93. **17:12** (punct) 2.1 the sentence ends here; 17:13's imperative begins a new one
    **Apply:** `Ps.17.12` la: `leunculō,` → `leunculō.`

94. **17:13** (punct) 2.5 capital at the new sentence; 2.2 colons leading into nothing → ;; verse-final colon before the continuing phrase of 17:14 → comma
    **Apply:** `Ps.17.13` la: `exsurge, Jōva:` → `Exsurge, Jōva;`
    **Apply:** `Ps.17.13` la: `illōs:` → `illōs;`
    **Apply:** `Ps.17.13` la: `tuō:` → `tuō,`

95. **18:5** (punct) 2.2 colon closing the cum clauses before their main clause (18:6) → comma
    **Apply:** `Ps.18.5` la: `præpedīrent:` → `præpedīrent,`

96. **18:7** (punct) 2.2 ; before namque
    **Apply:** `Ps.18.7` la: `cohorrēscere:` → `cohorrēscere;`

97. **18:9** (punct) 2.4 no comma after ac before the ablative absolute
    **Apply:** `Ps.18.9` la: `ac,` → `ac`

98. **18:11** (punct) 2.4 no comma before -que joining two genitives
    **Apply:** `Ps.18.11` la: `tenebrārum,` → `tenebrārum`

99. **18:14** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Ps.18.14` la: `jaculāns` → `jaculāns,`

100. **18:16** (punct) 2.4 no comma before et joining two gerundives of one verb
    **Apply:** `Ps.18.16` la: `recipiendum,` → `recipiendum`

101. **18:18** (punct) 2.2 colon before sed → ;; 2.4 participle phrase marked off
    **Apply:** `Ps.18.18` la: `invāserant:` → `invāserant;`
    **Apply:** `Ps.18.18` la: `Jōva` → `Jōva,`

102. **18:22** (punct) 2.2 colon before sed (18:23) → ;
    **Apply:** `Ps.18.22` la: `rejēceram:` → `rejēceram;`

103. **18:28** (punct) 2.4 vocative marked off
    **Apply:** `Ps.18.28` la: `tū Jōva` → `tū, Jōva`

104. **18:29** (punct) 2.2 colon before the relative of 18:30 → comma
    **Apply:** `Ps.18.29` la: `mūrōs:` → `mūrōs,`

105. **18:30** (punct) 2.2 colon before a parallel relative → comma
    **Apply:** `Ps.18.30` la: `sunt:` → `sunt,`

106. **18:31** (punct) 2.5 capital after ? (new question; flag)
    **Apply:** `Ps.18.31` la: `quod` → `Quod`

107. **18:32** (punct) 2.2 colon before the parallel relative of 18:33 → comma
    **Apply:** `Ps.18.32` la: `integrōs:` → `integrōs,`

108. **18:33** (punct) 2.4 participle phrase marked off; 2.2 colon before the parallel relative → comma
    **Apply:** `Ps.18.33` la: `quī` → `quī,`
    **Apply:** `Ps.18.33` la: `sistit:` → `sistit,`

109. **18:37** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.18.37` la: `revertor:` → `revertor;`

110. **18:39** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.18.39` la: `subjicis:` → `subjicis;`

111. **18:45** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.18.45` la: `perdomātur:` → `perdomātur;`

112. **18:47** (punct) 2.2 colon before the parallel relative of 18:48 → comma
    **Apply:** `Ps.18.47` la: `domās:` → `domās,`

113. **18:50** (punct) 2.4 no comma before -que joining two phrases of one participle
    **Apply:** `Ps.18.50` la: `Dāvīdem,` → `Dāvīdem`

114. **19:2** (punct) 2.2 colon leading into nothing (idque ita …) → ;
    **Apply:** `Ps.19.2` la: `ōrātiōnem:` → `ōrātiōnem;`

115. **19:3** (punct) 2.2 colon before the relative quōrum (19:4) → comma
    **Apply:** `Ps.19.3` la: `vōx:` → `vōx,`

116. **19:7** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.19.7` la: `recreat:` → `recreat;`

117. **19:8** (punct) 2.2 colon between parallel clauses → ;; verse-end comma splice before 19:9's parallel clause → ;
    **Apply:** `Ps.19.8` la: `exhilarant:` → `exhilarant;`
    **Apply:** `Ps.19.8` la: `oculōs,` → `oculōs;`

118. **19:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.19.9` la: `manet:` → `manet;`

119. **19:10** (punct) 2.4 no comma before et joining two predicate phrases of one verb (line ends in nothing)
    **Apply:** `Ps.19.10` la: `jūcundiōrēs,` → `jūcundiōrēs`

120. **19:13** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.19.13` la: `mē:` → `mē;`

121. **19:14** (punct) 2.4 no comma in a short et … et list (4B); none before atque joining two nouns
    **Apply:** `Ps.19.14` la: `ōrātiōne,` → `ōrātiōne`
    **Apply:** `Ps.19.14` la: `nūmen,` → `nūmen`

122. **20:1** (punct) 2.2 colon between parallel wishes → ;
    **Apply:** `Ps.20.1` la: `adversīs:` → `adversīs;`

123. **20:6** (punct) 2.4 no comma before the accusative and infinitive; participle phrase marked off
    **Apply:** `Ps.20.6` la: `intellegimus,` → `intellegimus`

124. **20:7** (punct) 2.2 colon before a contrast (at) → ;
    **Apply:** `Ps.20.7` la: `equōs:` → `equōs;`

125. **20:8** (punct) 2.2 colon before a contrast (at) → ;
    **Apply:** `Ps.20.8` la: `cadent:` → `cadent;`

126. **21:1** (punct) 2.2 colon before the dependent ut clause (21:2) → comma
    **Apply:** `Ps.21.1` la: `modum:` → `modum,`

127. **21:3** (punct) 2.2 colon before the third coordinated clause (21:4 et … dedistī) → comma
    **Apply:** `Ps.21.3` la: `corōnam:` → `corōnam,`

128. **21:4** (punct) 2.4 no comma after a conjunction before a participle phrase; the dative participle phrase is the verb's object, so no closing comma (line ends in nothing)
    **Apply:** `Ps.21.4` la: `et,` → `et`
    **Apply:** `Ps.21.4` la: `rogantī,` → `rogantī`

129. **21:7** (punct) 2.4 no comma before -que joining two nouns; none between subject and verb (line ends in nothing)
    **Apply:** `Ps.21.7` la: `Jōvā,` → `Jōvā`
    **Apply:** `Ps.21.7` la: `rēx,` → `rēx`

130. **21:8** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.21.8` la: `manus:` → `manus;`

131. **21:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.21.9` la: `cōnsūmēs:` → `cōnsūmēs;`

132. **21:13** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.21.13` la: `potentiā:` → `potentiā;`

133. **22:1** (punct) 2.5 capital after ? (a new question; flag)
    **Apply:** `Ps.22.1` la: `cūr ā` → `Cūr ā`

134. **22:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.22.2` la: `exaudīs:` → `exaudīs;`

135. **22:5** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.22.5` la: `sunt:` → `sunt;`

136. **22:6** (punct) 2.4 no comma before et joining two nouns (the explaining colon kept)
    **Apply:** `Ps.22.6` la: `opprobrium,` → `opprobrium`

137. **22:14** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.22.14` la: `aqua:` → `aqua;`
    **Apply:** `Ps.22.14` la: `meī:` → `meī;`

138. **22:15** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.22.15` la: `meæ:` → `meæ;`
    **Apply:** `Ps.22.15` la: `adhæret:` → `adhæret;`

139. **22:17** (punct) comma splice → ;; 2.2 colon leading into nothing → ;
    **Apply:** `Ps.22.17` la: `mea,` → `mea;`
    **Apply:** `Ps.22.17` la: `aspiciunt:` → `aspiciunt;`

140. **22:19** (punct) 2.2 colons between parallel imperatives → ;
    **Apply:** `Ps.22.19` la: `nōlī:` → `nōlī;`
    **Apply:** `Ps.22.19` la: `festīnā:` → `festīnā;`

141. **22:21** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.22.21` la: `leōnis:` → `leōnis;`

142. **22:23** (punct) 2.4 vocatives marked off; 2.2 colons between parallel imperatives → ;; colon before the relative quī (22:24) → comma
    **Apply:** `Ps.22.23` la: `eum:` → `eum; \q2 hunc, omnēs Jācōbī posterī, honōrāte;`
    **Apply:** `Ps.22.23` la: `omnēs Jācōbī posterī honōrāte, \q2 hunc formīdā` → `formīdā,`
    **Apply:** `Ps.22.23` la: `prōgeniēs:` → `prōgeniēs,`

143. **22:24** (punct) 2.2 colon inside the relative clause → comma (; never before a dependent clause)
    **Apply:** `Ps.22.24` la: `abhorreat:` → `abhorreat,`

144. **22:26** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.22.26` la: `satietātem:` → `satietātem;`

145. **22:27** (punct) 2.2 colon before the ablative absolute of 22:28 → comma
    **Apply:** `Ps.22.27` la: `adōrābunt:` → `adōrābunt,`

146. **22:28** (punct) 2.4 no comma before et joining the two participles of one ablative absolute
    **Apply:** `Ps.22.28` la: `tenente,` → `tenente`

147. **22:29** (punct) comma splice → ;; 2.2 colon leading into nothing → ; (two verbs, one subject: comma kept)
    **Apply:** `Ps.22.29` la: `opulentī,` → `opulentī;`
    **Apply:** `Ps.22.29` la: `rediguntur:` → `rediguntur;`

148. **22:30** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.22.30` la: `mentiō:` → `mentiō;`

149. **23:1** (punct) comma splice → ;; 2.2 verse-final colon where the next verse begins a sentence → .
    **Apply:** `Ps.23.1` la: `Jōva,` → `Jōva;`
    **Apply:** `Ps.23.1` la: `deest:` → `deest.`

150. **23:2** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.23.2` la: `stabulat:` → `stabulat;`

151. **23:6** (punct) 2.4 no comma after the conjunction before the subject (the quamdiū clause marked off)
    **Apply:** `Ps.23.6` la: `etiam,` → `etiam`

152. **24:1** (punct) 2.2 colon between parallel clauses → ;; 2.4 no comma before et joining two nouns
    **Apply:** `Ps.24.1` la: `continētur:` → `continētur;`
    **Apply:** `Ps.24.1` la: `orbis,` → `orbis`

153. **24:3** (punct) 2.5 capital after ? (a new question; flag)
    **Apply:** `Ps.24.3` la: `quis` → `Quis`

154. **24:4** (punct) 2.4 no comma in a short et … et list (4B); 2.2 colon between parallel relative clauses → comma
    **Apply:** `Ps.24.4` la: `manibus,` → `manibus`
    **Apply:** `Ps.24.4` la: `est:` → `est,`

155. **24:7** (punct) 2.4 vocatives marked off; 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.24.7` la: `Attollite portæ` → `Attollite, portæ,`
    **Apply:** `Ps.24.7` la: `vestra:` → `vestra;`
    **Apply:** `Ps.24.7` la: `vōs` → `vōs,`

156. **24:8** (punct) 2.4 no comma before et joining two adjectives
    **Apply:** `Ps.24.8` la: `potēns,` → `potēns`

157. **24:9** (punct) 2.4 vocatives marked off; comma splice between the imperatives → ; (as 24:7)
    **Apply:** `Ps.24.9` la: `Attollite portæ` → `Attollite, portæ,`
    **Apply:** `Ps.24.9` la: `vestra,` → `vestra;`
    **Apply:** `Ps.24.9` la: `vōs` → `vōs,`

158. **25:2** (punct) comma splice before the new imperative → ;
    **Apply:** `Ps.25.2` la: `cōnfīdō,` → `cōnfīdō;`

159. **25:3** (punct) 2.4 no comma after the opening Et sānē before the nested clause; 2.2 colon between contrasting clauses → ;
    **Apply:** `Ps.25.3` la: `sānē,` → `sānē`
    **Apply:** `Ps.25.3` la: `frūstrantur:` → `frūstrantur;`

160. **25:5** (punct) 2.2 ; before nam
    **Apply:** `Ps.25.5` la: `docēns:` → `docēns;`

161. **25:7** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.25.7` la: `clēmentia:` → `clēmentia;`

162. **25:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.25.8` la: `docet:` → `docet;`

163. **25:10** (punct) 2.4 no comma before et joining two nouns of one verb
    **Apply:** `Ps.25.10` la: `sunt,` → `sunt`

164. **25:14** (punct) 2.4 no comma before atque joining two nouns (line ends in nothing)
    **Apply:** `Ps.25.14` la: `arcānum,` → `arcānum`

165. **25:15** (punct) 2.2 ; before nam
    **Apply:** `Ps.25.15` la: `habeō:` → `habeō;`

166. **25:17** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ps.25.17` la: `angōribus:` → `angōribus;`
    **Apply:** `Ps.25.17` la: `perīculīs:` → `perīculīs;`

167. **26:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.26.4` la: `nēquam:` → `nēquam;`

168. **26:9** (punct) 2.2 colon before the relative clause of 26:10 → comma
    **Apply:** `Ps.26.9` la: `aggregāre:` → `aggregāre,`

169. **26:11** (punct) comma splice between statement and imperative → ;
    **Apply:** `Ps.26.11` la: `innocenter,` → `innocenter;`

170. **27:3** (punct) 2.2 colon between parallel periods → ;
    **Apply:** `Ps.27.3` la: `animō:` → `animō;`

171. **27:4** (punct) 2.3 ; before the dependent participle phrases → comma; no comma before et joining two phrases with one verb
    **Apply:** `Ps.27.4` la: `habitem;` → `habitem,`
    **Apply:** `Ps.27.4` la: `amœnitātem,` → `amœnitātem`

172. **27:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.27.9` la: `præsidium:` → `præsidium;`

173. **27:10** (punct) 2.4 no comma before -que joining two subjects
    **Apply:** `Ps.27.10` la: `pater,` → `pater`

174. **27:12** (punct) 2.2 ; before nam
    **Apply:** `Ps.27.12` la: `dēditō:` → `dēditō;`

175. **27:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.27.13` la: `cōnfīdō,` → `cōnfīdō`

176. **28:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.28.1` la: `nūmen:` → `nūmen;`

177. **28:3** (punct) 2.4 participle phrase marked off (opening comma), as Ps 3:4 Quī, … invocātus,
    **Apply:** `Ps.28.3` la: `quī` → `quī,`

178. **28:4** (punct) 2.4 no comma before et joining two ablatives; 2.2 colons between parallel imperatives → ;, before the relative of 28:5 → comma
    **Apply:** `Ps.28.4` la: `factīs,` → `factīs`
    **Apply:** `Ps.28.4` la: `repende:` → `repende;`
    **Apply:** `Ps.28.4` la: `remūnerāre:` → `remūnerāre;`
    **Apply:** `Ps.28.4` la: `mercēdem:` → `mercēdem,`

179. **28:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.28.7` la: `cōnfīdō:` → `cōnfīdō;`

180. **29:5** (punct) 2.2 colon before efficitque (same subject, clause joined by -que) → comma
    **Apply:** `Ps.29.5` la: `Libanī:` → `Libanī,`

181. **30:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.30.2` la: `sānāstī:` → `sānāstī;`

182. **30:3** (punct) 2.4 vocative marked off on both sides
    **Apply:** `Ps.30.3` la: `tū` → `tū,`

183. **30:4** (punct) 2.4 vocative marked off; 2.2 colon before the relative of 30:5 → comma
    **Apply:** `Ps.30.4` la: `Jōvam` → `Jōvam,`
    **Apply:** `Ps.30.4` la: `memoriam:` → `memoriam,`

184. **30:5** (punct) 4B no comma in a short et … et pair; no comma after ut before the nested sī clause
    **Apply:** `Ps.30.5` la: `brevitās,` → `brevitās`
    **Apply:** `Ps.30.5` la: `ut,` → `ut`

185. **30:9** (punct) 2.5 capitals after ? (new questions; flags)
    **Apply:** `Ps.30.9` la: `num quid` → `Num quid`
    **Apply:** `Ps.30.9` la: `numquid` → `Numquid`

186. **30:11** (punct) 2.4 participle phrase marked off (opening comma)
    **Apply:** `Ps.30.11` la: `mēque` → `mēque,`

187. **31:1** (punct) comma splice before the new imperative sentence → ;
    **Apply:** `Ps.31.1` la: `pudeat,` → `pudeat;`

188. **31:2** (punct) 2.4 no comma before the complementary infinitive; 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.31.2` la: `properā,` → `properā`
    **Apply:** `Ps.31.2` la: `ēripere:` → `ēripere;`

189. **31:3** (punct) 2.2 colon before the parallel relative of 31:4 → comma
    **Apply:** `Ps.31.3` la: `perdūcās:` → `perdūcās,`

190. **31:4** (punct) 2.2 colon before a dependent clause (quandoquidem) → comma
    **Apply:** `Ps.31.4` la: `occultātur:` → `occultātur,`

191. **31:7** (punct) 2.2 colon before the continuing relative of 31:8 (neque … impēgerīs) → comma
    **Apply:** `Ps.31.7` la: `angōribus:` → `angōribus,`

192. **31:9** (punct) 4B no commas in an et … et list of single words
    **Apply:** `Ps.31.9` la: `oculī,` → `oculī`
    **Apply:** `Ps.31.9` la: `animus,` → `animus`

193. **31:10** (punct) 2.4 no comma before et joining two subjects of one verb; 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.31.10` la: `dēficit,` → `dēficit`
    **Apply:** `Ps.31.10` la: `ætās:` → `ætās;`

194. **31:11** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.31.11` la: `vīcīnīs:` → `vīcīnīs;`
    **Apply:** `Ps.31.11` la: `familiārēs:` → `familiārēs;`

195. **31:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.31.15` la: `mea:` → `mea;`

196. **31:17** (punct) 2.2 colon between contrasting wishes → ;
    **Apply:** `Ps.31.17` la: `invocō:` → `invocō;`

197. **31:21** (punct) 2.2 colon before the relative of 31:22 → comma
    **Apply:** `Ps.31.21` la: `mūnītā:` → `mūnītā,`

198. **31:22** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.31.22` la: `putārem,` → `putārem`

199. **31:23** (punct) 2.4 vocative marked off
    **Apply:** `Ps.31.23` la: `Jōvam` → `Jōvam,`

200. **31:24** (punct) 2.4 no comma before et joining two predicates of one verb
    **Apply:** `Ps.31.24` la: `fortēs,` → `fortēs`

201. **32:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.32.3` la: `mea:` → `mea;`

202. **32:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.32.6` la: `precābuntur:` → `precābuntur;`

203. **32:8** (punct) no comma after et before the nested indirect question (ruling 5A)
    **Apply:** `Ps.32.8` la: `et,` → `et`

204. **32:10** (punct) 2.2 colon before a contrast → ;
    **Apply:** `Ps.32.10` la: `impiī:` → `impiī;`

205. **32:11** (punct) 2.4 vocatives marked off; 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.32.11` la: `exsultāte jūstī:` → `exsultāte, jūstī;`
    **Apply:** `Ps.32.11` la: `ovāte` → `ovāte,`

206. **33:1** (punct) comma splice between imperative and statement → ; (as r4 26:11)
    **Apply:** `Ps.33.1` la: `Jōvā,` → `Jōvā;`

207. **33:2** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.33.2` la: `citharā:` → `citharā;`

208. **33:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.33.5` la: `jūs:` → `jūs;`

209. **33:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.33.9` la: `fit:` → `fit;`

210. **33:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.33.11` la: `sempiternum:` → `sempiternum;`

211. **33:12** (punct) 2.2 colon between parallel members → ;
    **Apply:** `Ps.33.12` la: `est:` → `est;`

212. **33:18** (punct) 2.2 colon before the dependent ut-clause of 33:19 → comma
    **Apply:** `Ps.33.18` la: `clēmentiam:` → `clēmentiam,`

213. **33:20** (punct) 2.2 colon before the relative in quō of 33:21 → comma
    **Apply:** `Ps.33.20` la: `nostrum:` → `nostrum,`

214. **34:9** (punct) 2.4 vocative marked off; ; before nam
    **Apply:** `Ps.34.9` la: `Jōvam` → `Jōvam,`
    **Apply:** `Ps.34.9` la: `sānctī,` → `sānctī;`

215. **34:10** (punct) 2.2 colon before the contrast (at) → ;
    **Apply:** `Ps.34.10` la: `labōrant:` → `labōrant;`

216. **34:12** (punct) 2.2 colon after the sī-clause before its main clause (34:13) → comma
    **Apply:** `Ps.34.12` la: `bonīs:` → `bonīs,`

217. **34:14** (punct) 2.2 colon between parallel commands → ;
    **Apply:** `Ps.34.14` la: `bene:` → `bene;`

218. **34:15** (punct) 2.4 no mark before et joining two objects of habet (colon removed)
    **Apply:** `Ps.34.15` la: `jūstōs:` → `jūstōs`

219. **35:1** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.35.1` la: `mēcum:` → `mēcum;`

220. **35:3** (punct) 2.4 no comma before the accusative and infinitive (reported, so no quotation marks)
    **Apply:** `Ps.35.3` la: `prōnūntiāns,` → `prōnūntiāns`

221. **35:4** (punct) 2.2 colon between parallel wishes → ;
    **Apply:** `Ps.35.4` la: `student:` → `student;`

222. **35:6** (punct) 2.4 no comma before atque joining two predicate adjectives
    **Apply:** `Ps.35.6` la: `tenebricōsa,` → `tenebricōsa`

223. **35:7** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.35.7` la: `abdunt:` → `abdunt;`

224. **35:8** (punct) 2.2 colon between parallel wishes → ;
    **Apply:** `Ps.35.8` la: `perniciēs:` → `perniciēs;`

225. **35:13** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.35.13` la: `centō:` → `centō;`

226. **35:14** (punct) 2.2 colon → ;; 2.4 no comma before atque joining two participles
    **Apply:** `Ps.35.14` la: `gerēbam:` → `gerēbam;`
    **Apply:** `Ps.35.14` la: `pullātus,` → `pullātus`

227. **35:15** (punct) 2.2 colon before the repeated coeunt (no explanation) → ;
    **Apply:** `Ps.35.15` la: `coeunt:` → `coeunt;`

228. **35:17** (punct) 2.1 direct question takes ?; 2.5 capital after it
    **Apply:** `Ps.35.17` la: `aspiciēs:` → `aspiciēs?`
    **Apply:** `Ps.35.17` la: `retrahe` → `Retrahe`

229. **35:19** (punct) 2.2 colon before the second nē-clause depending on Effice → comma
    **Apply:** `Ps.35.19` la: `hostēs:` → `hostēs,`

230. **35:20** (punct) 2.2 colon before 35:21's et … dictitent (same ut-clause) → comma
    **Apply:** `Ps.35.20` la: `excōgitent:` → `excōgitent,`

231. **35:21** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Ps.35.21` la: `et,` → `et`

232. **35:22** (punct) comma splices between statement and commands → ; (Domine with its line, as the line division has it)
    **Apply:** `Ps.35.22` la: `Jōva,` → `Jōva;`
    **Apply:** `Ps.35.22` la: `connīvētō,` → `connīvētō;`

233. **35:24** (punct) 2.2 colon before the second nē-clause (35:25) → comma
    **Apply:** `Ps.35.24` la: `lætentur:` → `lætentur,`

234. **35:25** (punct) 2.4 no comma before the accusative and infinitive (reported, no quotation marks)
    **Apply:** `Ps.35.25` la: `cōgitent,` → `cōgitent`

235. **35:26** (punct) 2.2 colon between parallel wishes → ;
    **Apply:** `Ps.35.26` la: `gaudent:` → `gaudent;`

236. **35:27** (punct) 2.4 no comma before the accusative and infinitive (reported speech)
    **Apply:** `Ps.35.27` la: `dictitantēs,` → `dictitantēs`

237. **36:1** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.36.1` la: `loquitur,` → `loquitur`

238. **36:3** (punct) 2.4 no comma before et joining two predicates; 4B vel … vel; 2.2 colon → ;
    **Apply:** `Ps.36.3` la: `sunt,` → `sunt`
    **Apply:** `Ps.36.3` la: `fraudulenta:` → `fraudulenta;`
    **Apply:** `Ps.36.3` la: `sententiā,` → `sententiā`

239. **36:5** (punct) 2.2 colon inside the list of clauses that runs on into 36:6 → comma
    **Apply:** `Ps.36.5` la: `fidēs:` → `fidēs,`

240. **36:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.36.6` la: `profundiōra:` → `profundiōra;`

241. **36:7** (punct) 2.4 vocative Deus marked off
    **Apply:** `Ps.36.7` la: `clēmentiā` → `clēmentiā,`

242. **37:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.37.3` la: `benefac:` → `benefac;`

243. **37:9** (punct) 2.2 colon before the contrast (vērō) → ;
    **Apply:** `Ps.37.9` la: `exscindentur:` → `exscindentur;`

244. **37:16** (punct) 2.4 no comma before comparative quam
    **Apply:** `Ps.37.16` la: `jūstōrum,` → `jūstōrum`

245. **37:17** (punct) 2.2 colon before the contrast (at) → ;
    **Apply:** `Ps.37.17` la: `frangentur:` → `frangentur;`

246. **37:21** (punct) 2.2 colon before the contrast → ;
    **Apply:** `Ps.37.21` la: `reddit:` → `reddit;`

247. **37:22** (punct) 2.2 colon before the contrast → ;
    **Apply:** `Ps.37.22` la: `possidēbunt:` → `possidēbunt;`

248. **37:33** (punct) 2.2 colon → comma (same subject, neque joins); 2.4 comma before the cum-clause
    **Apply:** `Ps.37.33` la: `manū:` → `manū,`
    **Apply:** `Ps.37.33` la: `damnābit` → `damnābit,`

249. **37:35** (punct) 2.2 colon before the relative quī of 37:36 → comma
    **Apply:** `Ps.37.35` la: `virentem:` → `virentem,`

250. **37:37** (punct) 2.2 colon before the dependent cum-clause of 37:38 → comma
    **Apply:** `Ps.37.37` la: `fēlīcem:` → `fēlīcem,`

251. **37:40** (punct) 2.2 colon before the repeated līberat (no explanation) → ;
    **Apply:** `Ps.37.40` la: `līberat:` → `līberat;`

252. **38:1** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.38.1` la: `animadvertere:` → `animadvertere;`

253. **38:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.38.3` la: `sævitia:` → `sævitia;`

254. **38:4** (punct) 2.4 participle phrase marked off on both sides (no lone comma between subject and verb)
    **Apply:** `Ps.38.4` la: `dēlicta` → `dēlicta,`

255. **38:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.38.9` la: `est:` → `est;`

256. **38:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.38.11` la: `absistunt:` → `absistunt;`

257. **39:1** (punct) 2.2 colon after the ut-clause before the second infinitive of Statueram → comma
    **Apply:** `Ps.39.1` la: `peccārem:` → `peccārem,`

258. **39:2** (punct) 2.2 verse-final colon → comma: 39:3 adeōque … incalēsceret continues the ut-clause
    **Apply:** `Ps.39.2` la: `crūdēsceret:` → `crūdēsceret,`

259. **39:5** (punct) 2.2 colon before a consequence → ;
    **Apply:** `Ps.39.5` la: `tē:` → `tē;`

260. **39:6** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.39.6` la: `homō:` → `homō;`

261. **39:7** (punct) 2.2 colon inside one question before nisi → comma (vocative marked off)
    **Apply:** `Ps.39.7` la: `Domine:` → `Domine,`

262. **39:8** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.39.8` la: `mē:` → `mē;`

263. **39:11** (punct) comma splice between main clauses → ; (as 39:5)
    **Apply:** `Ps.39.11` la: `sīderās,` → `sīderās;`

264. **39:12** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.39.12` la: `querēlam:` → `querēlam;`

265. **40:2** (punct) 2.2 verse-final colon → comma: 40:3 et … suppeditāvit continues the sentence
    **Apply:** `Ps.40.2` la: `cōnfirmāns:` → `cōnfirmāns,`

266. **40:5** (punct) 2.4 vocative marked off (as 38:21); no comma before atque joining two subjects; colon before the dependent adeō ut-clause → comma
    **Apply:** `Ps.40.5` la: `Jōva` → `Jōva,`
    **Apply:** `Ps.40.5` la: `mīrācula,` → `mīrācula`
    **Apply:** `Ps.40.5` la: `inæstimābilia:` → `inæstimābilia,`

267. **40:11** (punct) 2.4 vocative marked off
    **Apply:** `Ps.40.11` la: `Tū` → `Tū,`

268. **40:12** (punct) 2.2 colons between main clauses → ;
    **Apply:** `Ps.40.12` la: `circumclūdunt:` → `circumclūdunt;`
    **Apply:** `Ps.40.12` la: `nequeam:` → `nequeam;`

269. **40:13** (punct) 2.2 colon between parallel petitions → ;
    **Apply:** `Ps.40.13` la: `mē:` → `mē;`

270. **40:14** (punct) 2.2 colon between parallel wishes → ;
    **Apply:** `Ps.40.14` la: `cōnantur:` → `cōnantur;`

271. **40:17** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.40.17` la: `cūrātō:` → `cūrātō;`

272. **41:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.41.1` la: `ratiōnem:` → `ratiōnem;`

273. **41:2** (punct) 2.2 colon → ;; verse-final colon → . (41:3 Jōva … begins a sentence)
    **Apply:** `Ps.41.2` la: `fēlīx:` → `fēlīx;`
    **Apply:** `Ps.41.2` la: `inimīcōrum:` → `inimīcōrum.`

274. **41:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.41.11` la: `intellegō,` → `intellegō`

275. **42:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.42.7` la: `torrentibus:` → `torrentibus;`

276. **42:9** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.42.9` la: `cūr` → `Cūr`

277. **43:1** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.43.1` la: `age:` → `age;`

278. **43:2** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.43.2` la: `cūr pullātus` → `Cūr pullātus`

279. **43:3** (punct) 2.4 no comma before et joining two phrases with one verb
    **Apply:** `Ps.43.3` la: `montem,` → `montem`

280. **44:4** (punct) comma splice between statement and imperative → ;
    **Apply:** `Ps.44.4` la: `Deus,` → `Deus;`

281. **44:5** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.44.5` la: `hostēs:` → `hostēs;`

282. **44:15** (punct) verse-final . → , : 44:16 propter … continues the sentence
    **Apply:** `Ps.44.15` la: `vēlāmur.` → `vēlāmur,`

283. **44:16** (punct) 2.5 lowercase: the phrase continues 44:15's sentence
    **Apply:** `Ps.44.16` la: `Propter` → `propter`

284. **44:20** (punct) 2.2 verse-final colon before the main clause (44:21 esset) → comma
    **Apply:** `Ps.44.20` la: `porrigerēmus:` → `porrigerēmus,`

285. **44:23** (punct) 2.5 capital after ? (new sentence)
    **Apply:** `Ps.44.23` la: `expergīscere,` → `Expergīscere,`

286. **45:1** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.45.1` la: `ōrātiōnem:` → `ōrātiōnem;`

287. **45:2** (punct) 2.2 colon before a consequence (ergō) → ;
    **Apply:** `Ps.45.2` la: `perfūsa:` → `perfūsa;`

288. **45:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.45.4` la: `ergō:` → `ergō;`

289. **45:7** (punct) 2.4 participle phrase marked off; 2.2 colon before consequence → ;; no comma before comparative quam
    **Apply:** `Ps.45.7` la: `amās` → `amās,`
    **Apply:** `Ps.45.7` la: `impietātem:` → `impietātem;`
    **Apply:** `Ps.45.7` la: `inūnxit,` → `inūnxit`

290. **45:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.45.9` la: `dēliciīs:` → `dēliciīs;`

291. **45:10** (punct) 2.2 verse-final colon leading into nothing → ; (45:11 et … capiētur rēx)
    **Apply:** `Ps.45.10` la: `domum:` → `domum;`

292. **45:11** (punct) 2.2 ; before enim
    **Apply:** `Ps.45.11` la: `rēx:` → `rēx;`

293. **45:13** (punct) 2.2 verse-final colon leading into nothing → . (45:14 begins a sentence)
    **Apply:** `Ps.45.13` la: `segmentātā:` → `segmentātā.`

294. **45:14** (punct) 2.5 capital after 45:13's new full stop; apposition ejus amīcæ marked off (no lone comma between subject and verb)
    **Apply:** `Ps.45.14` la: `ea dūcitur` → `Ea dūcitur`
    **Apply:** `Ps.45.14` la: `virginēs` → `virginēs,`

295. **45:16** (punct) 2.4 comma before the relative clause
    **Apply:** `Ps.45.16` la: `līberī` → `līberī,`

296. **46:2** (punct) 2.2 verse-final colon → comma: 46:3 turbentur continues the licet clause
    **Apply:** `Ps.46.2` la: `trānsferantur:` → `trānsferantur,`

297. **47:7** (punct) comma splice between main clauses → ;
    **Apply:** `Ps.47.7` la: `Deus,` → `Deus;`

298. **48:8** (punct) comma splice between main clauses → ;
    **Apply:** `Ps.48.8` la: `nostrī,` → `nostrī;`

299. **48:12** (punct) 2.4 no comma before et joining two verbs with one object; 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.48.12` la: `Circuīte,` → `Circuīte`
    **Apply:** `Ps.48.12` la: `Sīōnem:` → `Sīōnem;`

300. **49:1** (punct) 2.2 colon between parallel imperatives → ;; verse-final colon → comma (49:2 continues the vocative)
    **Apply:** `Ps.49.1` la: `omnēs:` → `omnēs;`
    **Apply:** `Ps.49.1` la: `incolæ:` → `incolæ,`

301. **49:8** (punct) verse-final . → comma: 49:9 vīvat (subjunctive) continues the ut clause
    **Apply:** `Ps.49.8` la: `dūret.` → `dūret,`

302. **49:9** (punct) 2.5 lowercase: continues 49:8's ut clause
    **Apply:** `Ps.49.9` la: `Iterumque` → `iterumque`

303. **49:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.49.10` la: `enim,` → `enim`

304. **49:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.49.11` la: `æternum’.\f*,` → `æternum’.\f*`

305. **49:17** (punct) comma splice between main clauses → ;
    **Apply:** `Ps.49.17` la: `quidquam,` → `quidquam;`

306. **49:18** (punct) no comma after a conjunction before a nested clause
    **Apply:** `Ps.49.18` la: `et,` → `et`

307. **50:2** (punct) 2.2 verse-final colon leading into a parallel clause → ;
    **Apply:** `Ps.50.2` la: `exsistet:` → `exsistet;`

308. **50:4** (punct) 2.2 speech with no inquit (50:5) takes a colon
    **Apply:** `Ps.50.4` la: `jūdicandōs.` → `jūdicandōs:`

309. **50:12** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Ps.50.12` la: `mundus,` → `mundus`

310. **50:18** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.50.18` la: `eō:` → `eō;`

311. **50:21** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before a contrast → ;
    **Apply:** `Ps.50.21` la: `arbitrāris,` → `arbitrāris`
    **Apply:** `Ps.50.21` la: `similem:` → `similem;`

312. **50:23** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.50.23` la: `honōrat:` → `honōrat;`

313. **51:4** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `Ps.51.4` la: `æquitās,` → `æquitās`

314. **51:7** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.51.7` la: `erō:` → `erō;`

315. **51:8** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.51.8` la: `voluptātem:` → `voluptātem;`

316. **51:11** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.51.11` la: `rejice:` → `rejice;`

317. **51:14** (punct) 2.2 colon before a consequence → ;
    **Apply:** `Ps.51.14` la: `salūtis:` → `salūtis;`

318. **51:16** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.51.16` la: `exhibeam:` → `exhibeam;`

319. **51:17** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.51.17` la: `spīritus:` → `spīritus;`

320. **51:18** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.51.18` la: `Sīōnī:` → `Sīōnī;`

321. **51:19** (punct) 2.4 no comma before et ending a list; 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.51.19` la: `victimīs,` → `victimīs`
    **Apply:** `Ps.51.19` la: `dēlectābere:` → `dēlectābere;`

322. **52:0** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.52.0` la: `īvisset,` → `īvisset`

323. **52:7** (punct) colon inside the relative clause before sed → comma
    **Apply:** `Ps.52.7` la: `conlocābat:` → `conlocābat,`

324. **53:1** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon → ;
    **Apply:** `Ps.53.1` la: `animīs,` → `animīs`
    **Apply:** `Ps.53.1` la: `Deum:` → `Deum;`

325. **54:0** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.54.0` la: `īvissent,` → `īvissent`

326. **54:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.54.5` la: `disperde:` → `disperde;`

327. **54:6** (punct) 2.2 colon before the relative clause of 54:7 → comma
    **Apply:** `Ps.54.6` la: `celebrāns:` → `celebrāns,`

328. **55:4** (punct) 2.2 verse-final colon, the sentence goes on in 55:5 → ;
    **Apply:** `Ps.55.4` la: `incessunt:` → `incessunt;`

329. **55:8** (punct) 2.4 no comma before aut joining two words with one verb
    **Apply:** `Ps.55.8` la: `ventus,` → `ventus`

330. **55:9** (punct) 2.2 ; before nam
    **Apply:** `Ps.55.9` la: `eōrum:` → `eōrum;`

331. **55:10** (punct) 2.2 colons between clauses → ;
    **Apply:** `Ps.55.10` la: `circumdant:` → `circumdant;`
    **Apply:** `Ps.55.10` la: `facinora:` → `facinora;`

332. **55:12** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.55.12` la: `feram:` → `feram;`

333. **55:15** (punct) 2.2 colon → ;; colon before the dependent quandoquidem clause → comma
    **Apply:** `Ps.55.15` la: `mors:` → `mors;`
    **Apply:** `Ps.55.15` la: `tartara:` → `tartara,`

334. **55:17** (punct) ruling 4B: no commas in a short et … et list
    **Apply:** `Ps.55.17` la: `vespere,` → `vespere`
    **Apply:** `Ps.55.17` la: `māne,` → `māne`

335. **55:21** (punct) 2.3 two main clauses without a conjunction → ;
    **Apply:** `Ps.55.21` la: `gerit,` → `gerit;`

336. **55:22** (punct) colon before a participle phrase → comma
    **Apply:** `Ps.55.22` la: `fovēbit:` → `fovēbit,`

337. **55:23** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.55.23` la: `dētrūdēs:` → `dētrūdēs;`

338. **56:1** (punct) 2.2 ; before nam
    **Apply:** `Ps.56.1` la: `Deus:` → `Deus;`

339. **56:2** (punct) 2.2 ; before nam, never a comma
    **Apply:** `Ps.56.2` la: `adsiduē,` → `adsiduē;`

340. **56:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.56.4` la: `laudābō:` → `laudābō;`

341. **56:10** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.56.10` la: `laudābō:` → `laudābō;`

342. **56:11** (punct) 2.4 participle phrase marked off (as in 56:4)
    **Apply:** `Ps.56.11` la: `habēns` → `habēns,`

343. **57:2** (punct) verse-final colon before the relative clause of 57:3 → comma
    **Apply:** `Ps.57.2` la: `rērum:` → `rērum,`

344. **57:4** (punct) 2.2 colon between clauses → ;
    **Apply:** `Ps.57.4` la: `mea:` → `mea;`

345. **57:6** (punct) 2.2 colon → ;; 2.4 comma before the relative in quam
    **Apply:** `Ps.57.6` la: `ruīnam:` → `ruīnam;`
    **Apply:** `Ps.57.6` la: `scrobem` → `scrobem,`

346. **57:8** (punct) 2.4 vocatives marked off; 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.57.8` la: `Expergīscere` → `Expergīscere,`
    **Apply:** `Ps.57.8` la: `glōria:` → `glōria;`
    **Apply:** `Ps.57.8` la: `expergīscere` → `expergīscere,`
    **Apply:** `Ps.57.8` la: `cithara:` → `cithara;`

347. **57:9** (punct) verse-final colon before the relative clause of 57:10 → comma
    **Apply:** `Ps.57.9` la: `cantābō:` → `cantābō,`

348. **58:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.58.3` la: `uterō:` → `uterō;`

349. **58:4** (punct) colon between parallel quāle clauses → comma
    **Apply:** `Ps.58.4` la: `est:` → `est,`

350. **58:7** (punct) 2.2 colon → ;; verse-final colon in the run of quod clauses → comma
    **Apply:** `Ps.58.7` la: `aqua:` → `aqua;`
    **Apply:** `Ps.58.7` la: `jaculantī:` → `jaculantī,`

351. **58:8** (punct) colon in the run of parallel quod clauses → comma
    **Apply:** `Ps.58.8` la: `abeuntī:` → `abeuntī,`

352. **58:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.58.11` la: `hominēs,` → `hominēs`

353. **59:1** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.59.1` la: `Deus:` → `Deus;`

354. **59:11** (punct) 2.2 colon between clauses → ;
    **Apply:** `Ps.59.11` la: `oblīvīscantur:` → `oblīvīscantur;`

355. **59:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.59.13` la: `intellegātur,` → `intellegātur`

356. **59:16** (punct) colon before the relative clause → comma
    **Apply:** `Ps.59.16` la: `resonābō:` → `resonābō,`

357. **60:0** (punct) 2.3 ; before the dependent cum clause → ,; 2.4 no comma before -que joining two nouns
    **Apply:** `Ps.60.0` la: `docendum;` → `docendum,`
    **Apply:** `Ps.60.0` la: `Mesopotamiānīs,` → `Mesopotamiānīs`

358. **60:2** (punct) comma splice between main clauses → ;; ; before enim
    **Apply:** `Ps.60.2` la: `concussistī,` → `concussistī;`
    **Apply:** `Ps.60.2` la: `calamitātibus:` → `calamitātibus;`

359. **60:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.60.5` la: `dīlēctī:` → `dīlēctī;`

360. **60:7** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.60.7` la: `firmāmentum:` → `firmāmentum;`
    **Apply:** `Ps.60.7` la: `imperium:` → `imperium;`

361. **60:8** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.60.8` la: `ēluācrum:` → `ēluācrum;`
    **Apply:** `Ps.60.8` la: `calceāmentum:` → `calceāmentum;`

362. **60:11** (punct) 2.3 colon before the dependent quandō clause → ,
    **Apply:** `Ps.60.11` la: `perīculum:` → `perīculum,`

363. **61:1** (punct) verse-final colon before 61:2's relative quī → ,
    **Apply:** `Ps.61.1` la: `precibus:` → `precibus,`

364. **61:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.61.2` la: `ægrimōniā:` → `ægrimōniā;`

365. **62:2** (punct) 2.4 no comma before et joining complements of one verb
    **Apply:** `Ps.62.2` la: `est,` → `est`

366. **62:3** (punct) 2.4 participle phrase marked off
    **Apply:** `Ps.62.3` la: `ūniversī` → `ūniversī,`

367. **62:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.62.4` la: `cōnsultant:` → `cōnsultant;`

368. **62:5** (punct) ; before nam
    **Apply:** `Ps.62.5` la: `mī:` → `mī;`

369. **62:6** (punct) 2.4 no comma before et joining complements of one verb (as 62:2)
    **Apply:** `Ps.62.6` la: `est,` → `est`

370. **62:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.62.7` la: `glōria:` → `glōria;`

371. **62:8** (punct) vocative marked off; colon → ;; the sentence ends before Sēla, as elsewhere
    **Apply:** `Ps.62.8` la: `tempore mortālēs:` → `tempore, mortālēs;`
    **Apply:** `Ps.62.8` la: `fīdūcia,` → `fīdūcia.`

372. **62:11** (punct) the sentence runs on into 62:12 (tuamque … esse): full stop → ,
    **Apply:** `Ps.62.11` la: `potentiam.` → `potentiam,`

373. **62:12** (punct) continues 62:11's sentence: lower case
    **Apply:** `Ps.62.12` la: `Tuamque,` → `tuamque,`

374. **63:1** (punct) colon inside an asyndetic series of three clauses → ,
    **Apply:** `Ps.63.1` la: `sitiō:` → `sitiō,`

375. **63:3** (punct) verse-final colon before 63:4's atque clause → ,
    **Apply:** `Ps.63.3` la: `commendō:` → `commendō,`

376. **63:5** (punct) 2.4 no comma before et joining two ablatives
    **Apply:** `Ps.63.5` la: `quōdammodo,` → `quōdammodo`

377. **63:9** (punct) verse-final colon before 63:10's -que clause → ,
    **Apply:** `Ps.63.9` la: `dēvenient:` → `dēvenient,`

378. **64:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.64.1` la: `vōcem:` → `vōcem;`

379. **64:8** (punct) 2.4 ablative absolute closed by a comma (none after ut)
    **Apply:** `Ps.64.8` la: `linguīs` → `linguīs,`

380. **65:5** (punct) 2.4 no comma before et joining two genitives of one noun
    **Apply:** `Ps.65.5` la: `fīnium,` → `fīnium`

381. **65:8** (punct) 2.2 colon → ;; ruling 4B, no comma in a short et … et pair
    **Apply:** `Ps.65.8` la: `habitant:` → `habitant;`
    **Apply:** `Ps.65.8` la: `ortum,` → `ortum`

382. **65:9** (punct) 2.4 no comma before -que joining two words
    **Apply:** `Ps.65.9` la: `cūrandō,` → `cūrandō`

383. **65:13** (punct) 2.4 no comma before et joining two subjects, none between subject and verb
    **Apply:** `Ps.65.13` la: `pecudibus,` → `pecudibus`
    **Apply:** `Ps.65.13` la: `obductæ,` → `obductæ`

384. **66:1** (punct) vocative marked off; verse-final colon leading into nothing → . (66:2 begins Cantāte)
    **Apply:** `Ps.66.1` la: `Deum` → `Deum,`
    **Apply:** `Ps.66.1` la: `orbis:` → `orbis.`

385. **66:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.66.6` la: `siccum:` → `siccum;`

386. **66:10** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.66.10` la: `Deus:` → `Deus;`

387. **66:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.66.11` la: `ēgistī:` → `ēgistī;`

388. **66:12** (punct) comma splice → ;; colon before a coordinated et clause → ,
    **Apply:** `Ps.66.12` la: `nostrīs,` → `nostrīs;`
    **Apply:** `Ps.66.12` la: `aquās:` → `aquās,`

389. **66:15** (punct) 2.4 no comma before the verb's prepositional phrase; colon → ;
    **Apply:** `Ps.66.15` la: `immolābō,` → `immolābō`
    **Apply:** `Ps.66.15` la: `suffītū:` → `suffītū;`

390. **67:4** (punct) the sentence ends before Sēla, as 67:1
    **Apply:** `Ps.67.4` la: `terrās,` → `terrās.`

391. **68:2** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.68.2` la: `disjiciet:` → `disjiciet;`

392. **68:4** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Ps.68.4` la: `ejus:` → `ejus;`
    **Apply:** `Ps.68.4` la: `Jōvā:` → `Jōvā;`

393. **68:6** (punct) 2.3 colon before the dependent cum clause → ,
    **Apply:** `Ps.68.6` la: `ēdūcit:` → `ēdūcit,`

394. **68:14** (punct) 2.4 ablative absolute marked off
    **Apply:** `Ps.68.14` la: `rēgibus` → `rēgibus,`

395. **68:18** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.68.18` la: `altum:` → `altum;`
    **Apply:** `Ps.68.18` la: `abdūcis:` → `abdūcis;`

396. **68:22** (punct) verse-final colon before 68:23's dependent ut clause → ,
    **Apply:** `Ps.68.22` la: `gurgitibus:` → `gurgitibus,`

397. **68:28** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.68.28` la: `tuæ’.\f*:` → `tuæ’.\f*;`

398. **68:32** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.68.32` la: `Deum:` → `Deum;`

399. **69:1** (punct) comma splice before 69:2's main clause → ;
    **Apply:** `Ps.69.1` la: `perīclitantem,` → `perīclitantem;`

400. **69:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.69.2` la: `fundum:` → `fundum;`

401. **69:4** (punct) 2.2 colon → ;
    **Apply:** `Ps.69.4` la: `immeritō:` → `immeritō;`

402. **69:14** (punct) 2.2 colon → ;
    **Apply:** `Ps.69.14` la: `summergar:` → `summergar;`

403. **69:15** (punct) 2.2 colon inside a series of parallel nē clauses → ,
    **Apply:** `Ps.69.15` la: `aquæ:` → `aquæ,`

404. **69:16** (punct) 2.2 colon → ;
    **Apply:** `Ps.69.16` la: `clēmentiā:` → `clēmentiā;`

405. **69:17** (punct) 2.2 colon → ;
    **Apply:** `Ps.69.17` la: `perīculō:` → `perīculō;`

406. **69:18** (punct) comma splice between imperatives → ;
    **Apply:** `Ps.69.18` la: `vindicandam,` → `vindicandam;`

407. **69:19** (punct) 2.4 no comma before et in A, B et C; comma splice → ;
    **Apply:** `Ps.69.19` la: `pudōrem,` → `pudōrem`
    **Apply:** `Ps.69.19` la: `nōvistī,` → `nōvistī;`

408. **69:20** (punct) 2.2 colons → ; (the second between objects with commas of their own, 2.3)
    **Apply:** `Ps.69.20` la: `rumpitur:` → `rumpitur;`
    **Apply:** `Ps.69.20` la: `est:` → `est;`

409. **69:31** (punct) 2.4 no comma before comparative quam
    **Apply:** `Ps.69.31` la: `grātius,` → `grātius`

410. **69:32** (punct) comma splice (two subjects, no conjunction) → ;
    **Apply:** `Ps.69.32` la: `inopēs,` → `inopēs;`

411. **70:2** (punct) 2.2 colon → ;
    **Apply:** `Ps.70.2` la: `student:` → `student;`

412. **70:3** (punct) speech without inquit takes a colon
    **Apply:** `Ps.70.3` la: `dictitant` → `dictitant:`

413. **70:4** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.70.4` la: `dictitent,` → `dictitent`

414. **70:5** (punct) 2.4 no comma before atque joining two nouns
    **Apply:** `Ps.70.5` la: `prōpugnātor,` → `prōpugnātor`

415. **71:1** (punct) 2.4 vocative marked off
    **Apply:** `Ps.71.1` la: `Tibi Jōva` → `Tibi, Jōva,`

416. **71:2** (punct) 2.2 colon → ;
    **Apply:** `Ps.71.2` la: `mē:` → `mē;`

417. **71:3** (punct) 2.2 colon → ;; 2.4 relative clause marked off after tū
    **Apply:** `Ps.71.3` la: `recipiam:` → `recipiam;`
    **Apply:** `Ps.71.3` la: `tū` → `tū,`

418. **71:6** (punct) 2.2 colons → ;
    **Apply:** `Ps.71.6` la: `uterō:` → `uterō;`
    **Apply:** `Ps.71.6` la: `extrāxistī:` → `extrāxistī;`

419. **71:7** (punct) 2.2 colon before sed → ;
    **Apply:** `Ps.71.7` la: `quoddam:` → `quoddam;`

420. **71:9** (punct) 2.2 colon → ;
    **Apply:** `Ps.71.9` la: `senectūtis:` → `senectūtis;`

421. **71:10** (punct) 2.2 colon before the -que clause → , (the final colon before 71:11's speech stays)
    **Apply:** `Ps.71.10` la: `meī:` → `meī,`

422. **71:11** (punct) 2.2 colon → ;; 2.4 no comma before et sharing est
    **Apply:** `Ps.71.11` la: `dēseruit:` → `dēseruit;`
    **Apply:** `Ps.71.11` la: `est,` → `est`

423. **71:12** (punct) comma splice between imperatives → ;
    **Apply:** `Ps.71.12` la: `abesse,` → `abesse;`

424. **71:13** (punct) 2.2 colon → ;
    **Apply:** `Ps.71.13` la: `adversāriī:` → `adversāriī;`

425. **71:18** (punct) 2.2 verse-final colon before 71:19's et arduam … jūstitiam, a further object of prædīcō → ,
    **Apply:** `Ps.71.18` la: `virtūtem:` → `virtūtem,`

426. **71:22** (punct) comma splice → ; after the vocative
    **Apply:** `Ps.71.22` la: `Deus,` → `Deus;`

427. **71:23** (punct) 2.4 no comma before atque joining two ablatives of one verb
    **Apply:** `Ps.71.23` la: `labrīs,` → `labrīs`

428. **72:4** (punct) 2.2 colon → ;
    **Apply:** `Ps.72.4` la: `inopibus:` → `inopibus;`

429. **72:5** (punct) 2.4 no comma before et sharing dūrābit, none before comparative quam
    **Apply:** `Ps.72.5` la: `sōl,` → `sōl`
    **Apply:** `Ps.72.5` la: `diūtius,` → `diūtius`

430. **72:10** (punct) 2.2 colon → ;
    **Apply:** `Ps.72.10` la: `pēnsitābunt:` → `pēnsitābunt;`

431. **72:12** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Ps.72.12` la: `pauperēs,` → `pauperēs`

432. **72:17** (punct) 2.2 colons → ;
    **Apply:** `Ps.72.17` la: `perpetuum:` → `perpetuum;`
    **Apply:** `Ps.72.17` la: `prōpāgābitur:` → `prōpāgābitur;`

433. **72:19** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.72.19` la: `terrārum:` → `terrārum;`

434. **73:4** (punct) 2.2 colon before sed → ;
    **Apply:** `Ps.73.4` la: `ēnecent:` → `ēnecent;`

435. **73:14** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.73.14` la: `calamitātēs,` → `calamitātēs`

436. **73:15** (punct) 2.2 colon closing the sī clause → ,
    **Apply:** `Ps.73.15` la: `cōgitō:` → `cōgitō,`

437. **73:16** (punct) sentence runs on into 73:17's dōnec clause: . → ,
    **Apply:** `Ps.73.16` la: `arduum.` → `arduum,`

438. **73:17** (punct) dōnec continues 73:16's sentence: lower case
    **Apply:** `Ps.73.17` la: `Dōnec` → `dōnec`

439. **73:23** (punct) 2.4 participle phrase marked off
    **Apply:** `Ps.73.23` la: `mē` → `mē,`

440. **73:26** (punct) 2.4 no comma before -que joining two subjects; none between complement, verb and subject (Deus subject, Hebrew)
    **Apply:** `Ps.73.26` la: `corpus,` → `corpus`
    **Apply:** `Ps.73.26` la: `est,` → `est`
    **Apply:** `Ps.73.26` la: `condiciō,` → `condiciō`

441. **73:27** (punct) 2.2 colon → ;
    **Apply:** `Ps.73.27` la: `recēdunt:` → `recēdunt;`

442. **74:2** (punct) 2.2 colons leading into nothing → ; (list items with commas of their own)
    **Apply:** `Ps.74.2` la: `comparāstī:` → `comparāstī;`
    **Apply:** `Ps.74.2` la: `vindicāstī:` → `vindicāstī;`

443. **74:3** (punct) no comma between the verb and its prepositional (gerundive) phrase
    **Apply:** `Ps.74.3` la: `sublīmis,` → `sublīmis`

444. **74:6** (punct) no comma before et joining two words sharing the participle (simul et)
    **Apply:** `Ps.74.6` la: `simul,` → `simul`

445. **74:9** (punct) 2.2 colon → ;; 2.4 comma before the indirect question
    **Apply:** `Ps.74.9` la: `vidēmus:` → `vidēmus;`
    **Apply:** `Ps.74.9` la: `sciat` → `sciat,`

446. **74:13** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Ps.74.13` la: `Tū` → `Tū,`

447. **74:14** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Ps.74.14` la: `Tū` → `Tū,`

448. **74:15** (punct) 2.2 colon → ;
    **Apply:** `Ps.74.15` la: `expressistī:` → `expressistī;`

449. **74:16** (punct) 2.2 colon → ;
    **Apply:** `Ps.74.16` la: `est:` → `est;`

450. **74:19** (punct) 2.2 colon → ;
    **Apply:** `Ps.74.19` la: `turturis:` → `turturis;`

451. **74:22** (punct) 2.2 colon → ;
    **Apply:** `Ps.74.22` la: `causam:` → `causam;`

452. **75:3** (punct) 4B no comma in a short et … et list
    **Apply:** `Ps.75.3` la: `tellūs,` → `tellūs`

453. **75:4** (punct) speech without inquit takes a colon (ruling 2026-12-12); colon leading into nothing → ;
    **Apply:** `Ps.75.4` la: `vēsānīs,` → `vēsānīs:`
    **Apply:** `Ps.75.4` la: `īnsānīte’:` → `īnsānīte’;`
    **Apply:** `Ps.75.4` la: `impiīs,` → `impiīs:`

454. **75:6** (punct) 4B no comma in a short nec … nec list
    **Apply:** `Ps.75.6` la: `occāsūve,` → `occāsūve`

455. **76:3** (punct) 4B no commas inside the et … et list of single words
    **Apply:** `Ps.76.3` la: `clipeōs,` → `clipeōs`
    **Apply:** `Ps.76.3` la: `ēnsēs,` → `ēnsēs`

456. **76:4** (punct) no comma before et joining two words sharing es; comma before quam kept (its own verb)
    **Apply:** `Ps.76.4` la: `es,` → `es`

457. **76:5** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Ps.76.5` la: `magnanimī` → `magnanimī,`

458. **76:8** (punct) colon before 76:9's ablative absolute (no speech, list or explanation) → ,
    **Apply:** `Ps.76.8` la: `silēscit:` → `silēscit,`

459. **76:10** (punct) 2.2 colon → ;
    **Apply:** `Ps.76.10` la: `est:` → `est;`

460. **76:11** (punct) 2.4 vocative marked off; 2.2 colon → ;
    **Apply:** `Ps.76.11` la: `vestrō` → `vestrō,`
    **Apply:** `Ps.76.11` la: `necessāriī:` → `necessāriī;`

461. **77:1** (punct) comma splice before 77:2's main clause (cum essem … ōrāvī) → ; (as 69:1)
    **Apply:** `Ps.77.1` la: `auscultāvit,` → `auscultāvit;`

462. **77:3** (punct) no comma before et joining two adjectives sharing eram
    **Apply:** `Ps.77.3` la: `turbidus,` → `turbidus`

463. **77:6** (punct) 2.2 colon before the speech opening 77:7 (hunc in modum announces it)
    **Apply:** `Ps.77.6` la: `scīscitante.` → `scīscitante:`

464. **77:17** (punct) colons inside an asyndetic run of cum clauses → ,
    **Apply:** `Ps.77.17` la: `mānārent:` → `mānārent,`
    **Apply:** `Ps.77.17` la: `ferrentur:` → `ferrentur,`

465. **77:19** (punct) 2.4 participle phrases opened after the subject Tū
    **Apply:** `Ps.77.19` la: `Tū` → `Tū,`

466. **78:1** (punct) comma splice before 78:2's main clause (aperiam) → ;
    **Apply:** `Ps.78.1` la: `meæ,` → `meæ;`

467. **78:7** (punct) colon leading into nothing → ; (coordinate clause neque sint, members with their own commas)
    **Apply:** `Ps.78.7` la: `tueantur:` → `tueantur;`

468. **78:8** (punct) colon inside the appositions → ,; no comma before et joining two attributes; verse-final colon → . (78:9 begins a new sentence and stanza)
    **Apply:** `Ps.78.8` la: `contumāx:` → `contumāx,`
    **Apply:** `Ps.78.8` la: `vēcors,` → `vēcors`
    **Apply:** `Ps.78.8` la: `īnfīdī:` → `īnfīdī.`

469. **78:11** (punct) no comma before et joining two genitives sharing immemorēs
    **Apply:** `Ps.78.11` la: `immemorēs,` → `immemorēs`

470. **78:14** (punct) no comma before -que joining phrases sharing dūxerat
    **Apply:** `Ps.78.14` la: `interdiū,` → `interdiū`

471. **78:20** (punct) 2.2 colon → ;
    **Apply:** `Ps.78.20` la: `flūmina:` → `flūmina;`

472. **78:21** (punct) colon before 78:22's relative clause → ,
    **Apply:** `Ps.78.21` la: `est:` → `est,`

473. **78:29** (punct) colon before the main clause in 78:30 → ,
    **Apply:** `Ps.78.29` la: `adeptī:` → `adeptī,`

474. **78:34** (punct) 5A no comma after the conjunction before the ablative absolute; colon inside the sī clause → ,
    **Apply:** `Ps.78.34` la: `quandō,` → `quandō`
    **Apply:** `Ps.78.34` la: `invigilābant:` → `invigilābant,`

475. **78:35** (punct) no comma before the accusative and infinitive; colon → , (the sentence runs to 78:38's main clause)
    **Apply:** `Ps.78.35` la: `recordantēs,` → `recordantēs`
    **Apply:** `Ps.78.35` la: `vindicem:` → `vindicem,`

476. **78:36** (punct) colon inside the sentence (quamvīs clause) → ,
    **Apply:** `Ps.78.36` la: `mentīrentur:` → `mentīrentur,`

477. **78:37** (punct) colon before the main clause (78:38 ipse tamen) → ,
    **Apply:** `Ps.78.37` la: `fidēlēs:` → `fidēlēs,`

478. **78:38** (punct) 2.2 colon → ;
    **Apply:** `Ps.78.38` la: `perdēbat:` → `perdēbat;`

479. **78:39** (punct) no comma before the accusative and infinitive; none before neque joining the two participles of one ablative absolute
    **Apply:** `Ps.78.39` la: `memor,` → `memor`
    **Apply:** `Ps.78.39` la: `abeunte,` → `abeunte`

480. **78:40** (punct) 2.5 capital after ? (a new question; after-? flag)
    **Apply:** `Ps.78.40` la: `quotiēns` → `Quotiēns`

481. **78:46** (punct) no comma before et joining phrases sharing addīxerat
    **Apply:** `Ps.78.46` la: `eōrum,` → `eōrum`

482. **78:47** (punct) no comma before et joining phrases sharing perēmerat
    **Apply:** `Ps.78.47` la: `vītēs,` → `vītēs`

483. **78:48** (punct) no comma before et joining phrases sharing exposuerat
    **Apply:** `Ps.78.48` la: `grandinī,` → `grandinī`

484. **78:49** (punct) no serial comma before et
    **Apply:** `Ps.78.49` la: `sevēritāte,` → `sevēritāte`

485. **78:57** (punct) colon before a participle phrase (no speech, list or explanation) → ,
    **Apply:** `Ps.78.57` la: `majōrēs:` → `majōrēs,`

486. **78:64** (punct) 2.2 colon → ;
    **Apply:** `Ps.78.64` la: `ferrō:` → `ferrō;`

487. **78:72** (punct) no comma before -que joining phrases sharing the verbs
    **Apply:** `Ps.78.72` la: `mente,` → `mente`

488. **79:1** (punct) 2.4 participle phrase with words of its own marked off
    **Apply:** `Ps.79.1` la: `gentēs tuum` → `gentēs, tuum`
    **Apply:** `Ps.79.1` la: `patrimōnium` → `patrimōnium,`

489. **79:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.79.6` la: `tuī:` → `tuī;`

490. **79:8** (punct) 2.2 colon → ; between commands; ; before nam
    **Apply:** `Ps.79.8` la: `commissa:` → `commissa;`
    **Apply:** `Ps.79.8` la: `misericordiā,` → `misericordiā;`

491. **79:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.79.9` la: `causā:` → `causā;`

492. **79:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.79.11` la: `vīnctōrum:` → `vīnctōrum;`

493. **79:13** (punct) 2.4 detached apposition marked off; no comma before et joining the apposition's two nouns
    **Apply:** `Ps.79.13` la: `vērō` → `vērō,`
    **Apply:** `Ps.79.13` la: `populus,` → `populus`

494. **80:1** (punct) 2.4 no comma before verbless ut ovēs; participle phrase marked off; 2.2 colon → ;
    **Apply:** `Ps.80.1` la: `agis,` → `agis`
    **Apply:** `Ps.80.1` la: `ovēs:` → `ovēs;`
    **Apply:** `Ps.80.1` la: `īnsidēns` → `īnsidēns,`

495. **80:2** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Ps.80.2` la: `Benjamītās,` → `Benjamītās`

496. **80:9** (punct) no comma after the conjunction before the ablative absolute; 2.2 verse-final colon → , (the ut clause runs on in 80:10–11)
    **Apply:** `Ps.80.9` la: `ut,` → `ut`
    **Apply:** `Ps.80.9` la: `terram:` → `terram,`

497. **80:10** (punct) 2.2 colon → , (the ut clause runs on into 80:11)
    **Apply:** `Ps.80.10` la: `cedrōs:` → `cedrōs,`

498. **80:18** (punct) no comma after sed before the participle phrase
    **Apply:** `Ps.80.18` la: `sed,` → `sed`

499. **81:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.81.1` la: `nostræ:` → `nostræ;`

500. **81:7** (punct) 2.4 participle phrase with words of its own marked off
    **Apply:** `Ps.81.7` la: `Vōsque` → `Vōsque,`
    **Apply:** `Ps.81.7` la: `invocantēs` → `invocantēs,`

501. **81:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.81.11` la: `fuit:` → `fuit;`

502. **81:13** (punct) colon after the sī clauses before the main clause (81:14) → ,
    **Apply:** `Ps.81.13` la: `viīs:` → `viīs,`

503. **82:8** (punct) 2.4 relative clause marked off
    **Apply:** `Ps.82.8` la: `tū quī` → `tū, quī`

504. **83:6** (punct) 2.2 colons in a list → commas; no comma before et joining two names
    **Apply:** `Ps.83.6` la: `Ismaēlītārumque:` → `Ismaēlītārumque,`
    **Apply:** `Ps.83.6` la: `Mōabītārum,` → `Mōabītārum`
    **Apply:** `Ps.83.6` la: `Hagārēnōrum:` → `Hagārēnōrum,`

505. **83:7** (punct) 2.2 colon in a list → ,; no comma before et joining names
    **Apply:** `Ps.83.7` la: `Gebālēnsēs,` → `Gebālēnsēs`
    **Apply:** `Ps.83.7` la: `Amālēchītæ:` → `Amālēchītæ,`

506. **83:14** (punct) colon after the ut clauses before the main clause sīc (83:15) → ,
    **Apply:** `Ps.83.14` la: `flamma:` → `flamma,`

507. **83:17** (punct) 2.2 colon before the dependent ut clause (83:18) → ,
    **Apply:** `Ps.83.17` la: `pereant:` → `pereant,`

508. **83:18** (punct) no comma before the accusative and infinitive
    **Apply:** `Ps.83.18` la: `intellegātur,` → `intellegātur`

509. **84:10** (punct) no comma before comparative quam (twice); 2.2 colon → ;
    **Apply:** `Ps.84.10` la: `ātriīs,` → `ātriīs`
    **Apply:** `Ps.84.10` la: `mīlle:` → `mīlle;`
    **Apply:** `Ps.84.10` la: `esse,` → `esse`

510. **84:11** (punct) 2.3 two main clauses, the second with its own verb: , → ;
    **Apply:** `Ps.84.11` la: `Deus,` → `Deus;`

511. **85:6** (punct) 2.5 a new question after ?: capital Nōnne
    **Apply:** `Ps.85.6` la: `nōnne` → `Nōnne`

512. **85:8** (punct) ;  before an enim clause; no comma before -que joining two datives
    **Apply:** `Ps.85.8` la: `Jōva:` → `Jōva;`
    **Apply:** `Ps.85.8` la: `populō,` → `populō`

513. **85:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.85.10` la: `occurrent:` → `occurrent;`

514. **86:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.86.2` la: `sum:` → `sum;`

515. **86:6** (punct) colon before the relative quī of 86:7 → ,
    **Apply:** `Ps.86.6` la: `supplicem:` → `supplicem,`

516. **86:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.86.8` la: `Domine:` → `Domine;`

517. **86:11** (punct) vocative marked off; 2.2 colon → ;
    **Apply:** `Ps.86.11` la: `mē Jōva` → `mē, Jōva,`
    **Apply:** `Ps.86.11` la: `gradiar:` → `gradiar;`

518. **86:12** (punct) colon before the relative quī of 86:13 → ,
    **Apply:** `Ps.86.12` la: `æternum:` → `æternum,`

519. **86:15** (punct) no comma before et joining two adjectives
    **Apply:** `Ps.86.15` la: `exōrābilis,` → `exōrābilis`

520. **86:16** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.86.16` la: `meī:` → `meī;`

521. **86:17** (punct) 2.2 colon → ; before the connective relative; vocative marked off
    **Apply:** `Ps.86.17` la: `ōmen:` → `ōmen;`
    **Apply:** `Ps.86.17` la: `mihi Jōva` → `mihi, Jōva,`

522. **87:5** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.87.5` la: `dīcētur,` → `dīcētur`

523. **88:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.88.8` la: `reddiderīs:` → `reddiderīs;`

524. **88:11** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.88.11` la: `scīlicet` → `Scīlicet`

525. **88:12** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.88.12` la: `scīlicet` → `Scīlicet`

526. **89:2** (punct) 2.2 speech with no inquit follows (hunc in modum): colon
    **Apply:** `Ps.89.2` la: `modum.` → `modum:`

527. **89:3** (punct) 2.2 sīc jūrāns leads into the oath quoted in 89:4: colon
    **Apply:** `Ps.89.3` la: `cultōrī.` → `cultōrī:`

528. **89:6** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.89.6` la: `quis Jōvæ` → `Quis Jōvæ`

529. **89:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.89.11` la: `tellūs:` → `tellūs;`

530. **89:12** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.89.12` la: `creāvistī:` → `creāvistī;`

531. **89:14** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.89.14` la: `est:` → `est;`

532. **89:24** (punct) 2.4 no comma before et joining two nouns under one verb
    **Apply:** `Ps.89.24` la: `prōsequar,` → `prōsequar`

533. **89:29** (punct) 2.2 verse-final colon leading into nothing; 89:30 Quod sī begins a sentence
    **Apply:** `Ps.89.29` la: `prōpāgābō:` → `prōpāgābō.`

534. **89:30** (punct) 2.5 capital Quod (new sentence, also keeps the \b at a sentence start); colon before the next sī clause → ,
    **Apply:** `Ps.89.30` la: `quod` → `Quod`
    **Apply:** `Ps.89.30` la: `postulant:` → `postulant,`

535. **89:31** (punct) no comma after sī before the ablative absolute; colon before the main clause (89:32) → ,
    **Apply:** `Ps.89.31` la: `sī,` → `sī`
    **Apply:** `Ps.89.31` la: `cōnservāverint:` → `cōnservāverint,`

536. **89:46** (punct) 2.4 vocative marked off
    **Apply:** `Ps.89.46` la: `tandem Jōva` → `tandem, Jōva,`

537. **90:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.90.9` la: `cēdit:` → `cēdit;`

538. **90:13** (punct) 2.5 capital after ? (a new command)
    **Apply:** `Ps.90.13` la: `et` → `Et`

539. **90:15** (punct) 2.2 colon leading into nothing → ; (members with commas of their own)
    **Apply:** `Ps.90.15` la: `adflīgis:` → `adflīgis;`

540. **91:2** (punct) 2.4 no comma before the accusative and infinitive, nor inside fīdūciam arcemque et Deum
    **Apply:** `Ps.91.2` la: `statue,` → `statue`
    **Apply:** `Ps.91.2` la: `fīdūciam, arcemque,` → `fīdūciam arcemque`

541. **91:11** (punct) 2.3 colon before the relative clause of 91:12 → ,
    **Apply:** `Ps.91.11` la: `tueantur:` → `tueantur,`

542. **91:13** (punct) 2.2 colon → ;; 2.4 no comma before et joining two objects
    **Apply:** `Ps.91.13` la: `aspidēs:` → `aspidēs;`
    **Apply:** `Ps.91.13` la: `conculcābis,` → `conculcābis`

543. **91:14** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.91.14` la: `līberābō:` → `līberābō;`

544. **91:15** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.91.15` la: `exōrābor:` → `exōrābor;`

545. **92:1** (punct) 2.4 no comma before -que joining two infinitives under one verb
    **Apply:** `Ps.92.1` la: `concelebrāre,` → `concelebrāre`

546. **92:11** (punct) 2.4 no comma before et joining two genitives on one noun
    **Apply:** `Ps.92.11` la: `meōrum,` → `meōrum`
    **Apply:** `Ps.92.11` la: `improbōrum,` → `improbōrum`

547. **93:3** (punct) 2.3 the licet clauses are concessive, dependent on 93:4: colons → commas
    **Apply:** `Ps.93.3` la: `Jōva:` → `Jōva,`
    **Apply:** `Ps.93.3` la: `strepitum:` → `strepitum,`

548. **93:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.93.5` la: `sunt:` → `sunt;`

549. **94:1** (punct) 2.4 vocatives marked off
    **Apply:** `Ps.94.1` la: `ultor Jōva,` → `ultor, Jōva,`
    **Apply:** `Ps.94.1` la: `ultor adfulgē.` → `ultor, adfulgē.`

550. **94:2** (punct) 2.4 vocative; 2.2 colon → ;
    **Apply:** `Ps.94.2` la: `Invehere` → `Invehere,`
    **Apply:** `Ps.94.2` la: `arbiter:` → `arbiter;`

551. **94:3** (punct) 2.1 direct question (Hebrew עַד־מָתַי) takes ?; colon → ?
    **Apply:** `Ps.94.3` la: `impiī:` → `impiī?`

552. **94:4** (punct) 2.5 capital after 94:3's ?
    **Apply:** `Ps.94.4` la: `intoleranda` → `Intoleranda`

553. **94:5** (punct) 2.2 colon → ;
    **Apply:** `Ps.94.5` la: `atterunt:` → `atterunt;`

554. **94:6** (punct) 2.2 colon leading into nothing (94:7 et … negant) → ;
    **Apply:** `Ps.94.6` la: `occīdunt:` → `occīdunt;`

555. **94:8** (punct) 2.4 no comma before et inside the vocative; 2.2 colon → ;
    **Apply:** `Ps.94.8` la: `stupidissimī,` → `stupidissimī`
    **Apply:** `Ps.94.8` la: `īnsānī:` → `īnsānī;`

556. **94:10** (punct) 2.5 capitals: Scīlicet a new question after 94:9's ?, Quī a new sentence (antecedent Jōva in 94:11)
    **Apply:** `Ps.94.10` la: `scīlicet` → `Scīlicet`
    **Apply:** `Ps.94.10` la: `quī` → `Quī`

557. **94:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.94.11` la: `scit,` → `scit`

558. **94:16** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.94.16` la: `quis` → `Quis`

559. **94:17** (punct) 2.5 capital after 94:16's ? (a new sentence)
    **Apply:** `Ps.94.17` la: `nisi` → `Nisi`

560. **94:18** (punct) 2.4 vocative marked off
    **Apply:** `Ps.94.18` la: `mihi Jōva` → `mihi, Jōva,`

561. **94:22** (punct) 2.2 colon → ;; colon before the relative quī (94:23) → ,
    **Apply:** `Ps.94.22` la: `est:` → `est;`
    **Apply:** `Ps.94.22` la: `cōnfīdam:` → `cōnfīdam,`

562. **95:2** (punct) 2.4 no comma before et joining two gerunds under one verb
    **Apply:** `Ps.95.2` la: `celebrandō,` → `celebrandō`

563. **95:10** (punct) 2.4 no comma before -que joining two predicates of one accusative and infinitive
    **Apply:** `Ps.95.10` la: `socordēs,` → `socordēs`

564. **95:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.95.11` la: `jūrāvī,` → `jūrāvī`

565. **96:1** (punct) 2.4 vocative marked off
    **Apply:** `Ps.96.1` la: `Jōvam tōtus` → `Jōvam, tōtus`

566. **96:4** (punct) 2.4 no comma before et/-que joining predicates of one verb
    **Apply:** `Ps.96.4` la: `Jōva,` → `Jōva`
    **Apply:** `Ps.96.4` la: `laudābilissimus,` → `laudābilissimus`

567. **96:5** (punct) 2.2 colon → ; (contrast with at)
    **Apply:** `Ps.96.5` la: `sunt:` → `sunt;`

568. **96:6** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Ps.96.6` la: `majestās,` → `majestās`

569. **96:9** (punct) 2.2 colon → ;; 2.4 vocative marked off
    **Apply:** `Ps.96.9` la: `sānctimōniā:` → `sānctimōniā;`
    **Apply:** `Ps.96.9` la: `contremīscite` → `contremīscite,`

570. **96:10** (punct) 2.2 speech without inquit takes a colon
    **Apply:** `Ps.96.10` la: `gentēs,` → `gentēs:`

571. **96:11** (punct) 2.2 colon → ;; 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Ps.96.11` la: `tellūs:` → `tellūs;`
    **Apply:** `Ps.96.11` la: `mare,` → `mare`

572. **96:13** (punct) 2.4 no comma before et joining two objects of one participle
    **Apply:** `Ps.96.13` la: `jūstē,` → `jūstē`

573. **97:6** (punct) 2.2 colon → ;
    **Apply:** `Ps.97.6` la: `cælī:` → `cælī;`

574. **97:7** (punct) 2.2 colon → ;; 2.4 vocative marked off
    **Apply:** `Ps.97.7` la: `glōriantēs:` → `glōriantēs;`
    **Apply:** `Ps.97.7` la: `venerāminī` → `venerāminī,`

575. **97:8** (punct) 2.3 colon before the relative quī (97:9) → ,
    **Apply:** `Ps.97.8` la: `jūdicia:` → `jūdicia,`

576. **97:12** (punct) 2.4 vocative marked off
    **Apply:** `Ps.97.12` la: `Gaudēte jūstī` → `Gaudēte, jūstī,`

577. **98:2** (punct) 2.2 colon before the adjective phrase memor … (98:3), no new clause → ,
    **Apply:** `Ps.98.2` la: `jūstitiam:` → `jūstitiam,`

578. **98:3** (punct) 2.4 no comma before atque joining two genitives
    **Apply:** `Ps.98.3` la: `mānsuētūdinis,` → `mānsuētūdinis`

579. **98:4** (punct) 2.4 vocative marked off; 2.2 colon → ;
    **Apply:** `Ps.98.4` la: `Jōvam` → `Jōvam,`
    **Apply:** `Ps.98.4` la: `orbis:` → `orbis;`

580. **98:7** (punct) 2.2 colon → ;; 2.4 no comma before et joining two subjects
    **Apply:** `Ps.98.7` la: `continētur:` → `continētur;`
    **Apply:** `Ps.98.7` la: `orbis,` → `orbis`

581. **98:9** (punct) 2.3 colon before the relative quī → ,; 2.4 no comma before et joining two objects (as 96:13)
    **Apply:** `Ps.98.9` la: `Jōvæ:` → `Jōvæ,`
    **Apply:** `Ps.98.9` la: `jūstē,` → `jūstē`

582. **99:1** (punct) 2.2 colon → ;
    **Apply:** `Ps.99.1` la: `populī:` → `populī;`

583. **99:4** (punct) 2.2 colon → ;
    **Apply:** `Ps.99.4` la: `amat:` → `amat;`

584. **99:8** (punct) 2.4 vocative marked off
    **Apply:** `Ps.99.8` la: `Tū` → `Tū,`

585. **99:9** (punct) 2.2 ; before nam
    **Apply:** `Ps.99.9` la: `venerāminī:` → `venerāminī;`

586. **100:1** (punct) 2.4 vocative marked off; 2.2 colon leading into nothing → ;
    **Apply:** `Ps.100.1` la: `Jōvam` → `Jōvam,`
    **Apply:** `Ps.100.1` la: `orbis:` → `orbis;`

587. **100:2** (punct) 2.2 colon → ;
    **Apply:** `Ps.100.2` la: `lætitiā:` → `lætitiā;`

588. **100:3** (punct) 2.4 the parenthesis nōn ā nōbīs ipsīs closed by a comma (after the note)
    **Apply:** `Ps.100.3` la: `sumus’.\f*` → `sumus’.\f*,`

589. **100:4** (punct) 2.2 colon before participle phrases (no clause, nothing announced) → ,
    **Apply:** `Ps.100.4` la: `laudibus:` → `laudibus,`

590. **100:5** (punct) 2.4 no comma before et joining two genitives of quality
    **Apply:** `Ps.100.5` la: `clēmentiæ,` → `clēmentiæ`

591. **101:2** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.101.2` la: `īnsistam:` → `īnsistam;`

592. **101:6** (punct) 2.2 colon → ;
    **Apply:** `Ps.101.6` la: `habēbō:` → `habēbō;`

593. **102:2** (punct) 2.2 colon between two commands → ;
    **Apply:** `Ps.102.2` la: `angustiīs:` → `angustiīs;`

594. **102:9** (punct) colon before 10's ob-phrase (no clause) → ,
    **Apply:** `Ps.102.9` la: `dīluam:` → `dīluam,`

595. **102:12** (punct) 2.4 vocative marked off
    **Apply:** `Ps.102.12` la: `tū` → `tū,`

596. **102:13** (punct) ; before nam
    **Apply:** `Ps.102.13` la: `Sīōnis:` → `Sīōnis;`

597. **102:15** (punct) colon before 16's quod clause → ,
    **Apply:** `Ps.102.15` la: `glōriam:` → `glōriam,`

598. **102:18** (punct) colon before 19's relative quī clause → ,
    **Apply:** `Ps.102.18` la: `conlaudābunt:` → `conlaudābunt,`

599. **102:22** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `Ps.102.22` la: `eōdem,` → `eōdem`

600. **103:8** (punct) colon before capital Nōn (9 a new sentence) → .
    **Apply:** `Ps.103.8` la: `multus:` → `multus.`

601. **103:14** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Ps.103.14` la: `memor,` → `memor`

602. **103:17** (punct) colon before 18's ergā phrase (no clause) → ,
    **Apply:** `Ps.103.17` la: `nātōrum:` → `nātōrum,`

603. **103:20** (punct) 2.4 vocative marked off
    **Apply:** `Ps.103.20` la: `Jōvam` → `Jōvam,`

604. **103:21** (punct) 2.4 vocative marked off
    **Apply:** `Ps.103.21` la: `Jōvam` → `Jōvam,`

605. **103:22** (punct) 2.4 vocative marked off; colon → ;
    **Apply:** `Ps.103.22` la: `Jōvam ūniversa` → `Jōvam, ūniversa`
    **Apply:** `Ps.103.22` la: `locīs:` → `locīs;`

606. **104:1** (punct) 2.4 vocative marked off; no comma before et joining two words under one participle
    **Apply:** `Ps.104.1` la: `Jōva mī` → `Jōva, mī`
    **Apply:** `Ps.104.1` la: `vestītus,` → `vestītus`

607. **104:13** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Ps.104.13` la: `Tū` → `Tū,`

608. **104:14** (punct) 2.4 no comma before et joining two objects of one verb; colon before 15's continuing objects → ,
    **Apply:** `Ps.104.14` la: `facis,` → `facis`
    **Apply:** `Ps.104.14` la: `vīctum:` → `vīctum,`

609. **104:19** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.104.19` la: `fēcistī,` → `fēcistī`

610. **104:21** (punct) 2.4 no comma before et joining two participle phrases of one subject
    **Apply:** `Ps.104.21` la: `frementēs,` → `frementēs`

611. **104:23** (punct) 2.4 no comma between the prepositional phrase and its verb
    **Apply:** `Ps.104.23` la: `suum,` → `suum`

612. **104:25** (punct) 2.4 no comma before -que joining two attributes
    **Apply:** `Ps.104.25` la: `illud,` → `illud`

613. **104:29** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.104.29` la: `conturbantur:` → `conturbantur;`

614. **104:31** (punct) colon before 32's relative cujus clause → ,
    **Apply:** `Ps.104.31` la: `factīs:` → `factīs,`

615. **104:33** (punct) 2.2 colon → ;
    **Apply:** `Ps.104.33` la: `vīvam:` → `vīvam;`

616. **105:4** (punct) 2.4 no comma before -que joining two datives
    **Apply:** `Ps.105.4` la: `Jōvæ,` → `Jōvæ`

617. **105:5** (punct) 2.4 A, B et C: no comma before et
    **Apply:** `Ps.105.5` la: `prōdigia,` → `prōdigia`

618. **105:6** (punct) 2.4 colon between two vocatives → , (final colon kept: 7 explains)
    **Apply:** `Ps.105.6` la: `cultōris:` → `cultōris,`

619. **105:7** (punct) colon before 8's predicate memor … → ,
    **Apply:** `Ps.105.7` la: `terrārum:` → `terrārum,`

620. **105:12** (punct) colon before the second cum clause (13) → ,
    **Apply:** `Ps.105.12` la: `peregrīnī:` → `peregrīnī,`

621. **105:13** (punct) colon between the cum clauses and their main clause (14) → ,
    **Apply:** `Ps.105.13` la: `nātiōnēs:` → `nātiōnēs,`

622. **105:19** (punct) 2.2 colon → ; (a new main clause, 19b–20)
    **Apply:** `Ps.105.19` la: `dēcrētum:` → `dēcrētum;`

623. **105:20** (punct) 2.2 colon → ;
    **Apply:** `Ps.105.20` la: `cūrāvit:` → `cūrāvit;`

624. **105:21** (punct) 2.4 no comma before -que joining two predicates; colon before 22's ut clause → ,
    **Apply:** `Ps.105.21` la: `dominum,` → `dominum`
    **Apply:** `Ps.105.21` la: `cōnstituit:` → `cōnstituit,`

625. **105:25** (punct) 2.4 no comma between the prepositional phrase and its verb
    **Apply:** `Ps.105.25` la: `circumveniendōs,` → `circumveniendōs`

626. **105:31** (punct) 2.4 short et … et list: no comma
    **Apply:** `Ps.105.31` la: `prōvenīre,` → `prōvenīre`

627. **105:32** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.105.32` la: `grandinem,` → `grandinem`

628. **105:35** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.105.35` la: `herbās,` → `herbās`

629. **105:39** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.105.39` la: `operīmentum,` → `operīmentum`

630. **105:43** (punct) 2.2 colon → ;
    **Apply:** `Ps.105.43` la: `ēdūxit:` → `ēdūxit;`

631. **105:44** (punct) colon before 45's ut clause → ,
    **Apply:** `Ps.105.44` la: `possidendum:` → `possidendum,`

632. **106:4** (punct) 2.2 colon before the ut-clauses of v. 5 → ,
    **Apply:** `Ps.106.4` la: `salūte:` → `salūte,`

633. **106:10** (punct) 2.2 colon before the cum-clause of v. 11 → ,
    **Apply:** `Ps.106.10` la: `vindicāvit:` → `vindicāvit,`

634. **106:14** (punct) 2.2 colon leads into nothing (v. 15 connecting relative) → ;
    **Apply:** `Ps.106.14` la: `temptārunt:` → `temptārunt;`

635. **106:16** (punct) 2.4 no comma before et joining two datives of one verb; detached apposition Jōvæ sacrō marked off
    **Apply:** `Ps.106.16` la: `castrīs,` → `castrīs`
    **Apply:** `Ps.106.16` la: `Aharōnī` → `Aharōnī,`

636. **106:17** (punct) 2.4 no comma between subject (tellūs hiāns) and verb; 2.2 colon → ;
    **Apply:** `Ps.106.17` la: `hiāns,` → `hiāns`
    **Apply:** `Ps.106.17` la: `obruit:` → `obruit;`

637. **106:18** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Ps.106.18` la: `et,` → `et`

638. **106:20** (punct) 2.2 colon inside a run of participle phrases (21 oblītī) → ,
    **Apply:** `Ps.106.20` la: `imāgine:` → `imāgine,`

639. **106:23** (punct) 2.4 no comma before the infinitive object
    **Apply:** `Ps.106.23` la: `statuerat,` → `statuerat`

640. **106:24** (punct) 2.2 colon → ;
    **Apply:** `Ps.106.24` la: `crēdentēs:` → `crēdentēs;`

641. **106:25** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Ps.106.25` la: `et,` → `et`

642. **106:26** (punct) 2.2 colon inside the run of gerunds (27) → ,
    **Apply:** `Ps.106.26` la: `sternendō:` → `sternendō,`

643. **106:27** (punct) 2.4 no comma before et joining two gerund phrases
    **Apply:** `Ps.106.27` la: `dējiciendō,` → `dējiciendō`

644. **106:28** (punct) 2.2 colon → ;
    **Apply:** `Ps.106.28` la: `victimās:` → `victimās;`

645. **106:34** (punct) 2.2 colon → ; (before sed)
    **Apply:** `Ps.106.34` la: `jusserat:` → `jusserat;`

646. **106:37** (punct) 2.2 colon → ;
    **Apply:** `Ps.106.37` la: `cacodæmonibus:` → `cacodæmonibus;`

647. **106:41** (punct) 2.2 colon → ; (42 connecting relative)
    **Apply:** `Ps.106.41` la: `subjēcerit:` → `subjēcerit;`

648. **106:43** (punct) 2.2 colon → ;
    **Apply:** `Ps.106.43` la: `attenuārentur:` → `attenuārentur;`

649. **106:45** (punct) 2.2 colon → ;
    **Apply:** `Ps.106.45` la: `clēmentiā:` → `clēmentiā;`

650. **107:2** (punct) 2.2 colon inside the relative clause running into 3 (et … colligit) → ,
    **Apply:** `Ps.107.2` la: `perīculīs:` → `perīculīs,`

651. **107:4** (punct) 2.2 colon inside the sentence (to 6 ille eōs līberat) → ,
    **Apply:** `Ps.107.4` la: `invenientēs:` → `invenientēs,`

652. **107:5** (punct) 2.2 colon before the sī-clause → ,
    **Apply:** `Ps.107.5` la: `ānxiī:` → `ānxiī,`

653. **107:6** (punct) 2.2 colon → ;
    **Apply:** `Ps.107.6` la: `perīculīs:` → `perīculīs;`

654. **107:11** (punct) 2.4 no comma before et joining two datives; 2.2 colon before the relative quōrum → ,
    **Apply:** `Ps.107.11` la: `dictīs,` → `dictīs`
    **Apply:** `Ps.107.11` la: `sint:` → `sint,`

655. **107:13** (punct) 2.2 colon → ;
    **Apply:** `Ps.107.13` la: `perīculīs:` → `perīculīs;`

656. **107:15** (punct) 2.4 no comma before et joining two objects (as 8, 31); colon before the relative quī → ,
    **Apply:** `Ps.107.15` la: `clēmentiam,` → `clēmentiam`
    **Apply:** `Ps.107.15` la: `genus:` → `genus,`

657. **107:17** (punct) 2.4 no comma before -que joining two phrases; 2.2 colon → , (sentence runs to 19)
    **Apply:** `Ps.107.17` la: `cōnsuētūdinem,` → `cōnsuētūdinem`
    **Apply:** `Ps.107.17` la: `torquentur:` → `torquentur,`

658. **107:18** (punct) 2.2 colon before the sī-clause → ,
    **Apply:** `Ps.107.18` la: `appellunt:` → `appellunt,`

659. **107:20** (punct) 2.4 no comma before et joining two gerundives of one verb
    **Apply:** `Ps.107.20` la: `cūrat,` → `cūrat`

660. **107:21** (punct) 2.4 no comma before et joining two objects (as 8, 31)
    **Apply:** `Ps.107.21` la: `clēmentiam,` → `clēmentiam`

661. **107:23** (punct) 2.2 colon before the resumptive iī (24) → ,
    **Apply:** `Ps.107.23` la: `aquīs:` → `aquīs,`

662. **107:29** (punct) 2.2 colon → ; (30 connecting relative)
    **Apply:** `Ps.107.29` la: `sēdāns:` → `sēdāns;`

663. **108:1** (punct) 2.4 no comma before atque joining two gerunds
    **Apply:** `Ps.108.1` la: `canendum,` → `canendum`

664. **108:2** (punct) 2.4 vocative nablum et cithara marked off; 2.2 colon → ;
    **Apply:** `Ps.108.2` la: `glōria: expergīscere` → `glōria; expergīscere,`
    **Apply:** `Ps.108.2` la: `cithara,` → `cithara;`

665. **108:8** (punct) 2.2 colon → ;
    **Apply:** `Ps.108.8` la: `imperium:` → `imperium;`

666. **108:9** (punct) 2.2 colons → ;
    **Apply:** `Ps.108.9` la: `lōtiōnis:` → `lōtiōnis;`
    **Apply:** `Ps.108.9` la: `calceāmentum:` → `calceāmentum;`

667. **109:2** (punct) 2.2 colons → ;
    **Apply:** `Ps.109.2` la: `aperītur:` → `aperītur;`
    **Apply:** `Ps.109.2` la: `mendāx:` → `mendāx;`

668. **109:4** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.4` la: `ūsus:` → `ūsus;`

669. **109:5** (punct) 2.4 no comma before et joining two phrases of one verb
    **Apply:** `Ps.109.5` la: `bonō,` → `bonō`

670. **109:8** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.8` la: `alius:` → `alius;`

671. **109:9** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.9` la: `vidua:` → `vidua;`

672. **109:14** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.14` la: `Jōvam:` → `Jōvam;`

673. **109:17** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.17` la: `eī:` → `eī;`

674. **109:18** (punct) 2.2 colon before the second relative quæ (19) → ,
    **Apply:** `Ps.109.18` la: `penetret:` → `penetret,`

675. **109:21** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.21` la: `nōmen:` → `nōmen;`

676. **109:26** (punct) 2.2 colon before the ut-clause (27) → ,
    **Apply:** `Ps.109.26` la: `clēmentiā:` → `clēmentiā,`

677. **109:27** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.109.27` la: `sciātur,` → `sciātur`

678. **109:28** (punct) 2.2 colon → ;
    **Apply:** `Ps.109.28` la: `faveās:` → `faveās;`

679. **109:30** (punct) 2.2 colon before the causal relative quī (31) → ,
    **Apply:** `Ps.109.30` la: `laudābō:` → `laudābō,`

680. **110:6** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.110.6` la: `corporum:` → `corporum;`

681. **111:1** (punct) 2.4 no comma before atque joining two nouns of one verb
    **Apply:** `Ps.111.1` la: `conciliō,` → `conciliō`

682. **111:9** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Ps.111.9` la: `suōs:` → `suōs;`

683. **111:10** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Ps.111.10` la: `metus:` → `metus;`

684. **112:2** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Ps.112.2` la: `prōgeniēs:` → `prōgeniēs;`

685. **113:4** (punct) 2.1 the statement ends; 113:5 begins a direct question
    **Apply:** `Ps.113.4` la: `cælestī,` → `cælestī.`

686. **113:5** (punct) 2.5 capital for the question's sentence; after ? the connecting relative begins a new sentence (as 113:7 Quī)
    **Apply:** `Ps.113.5` la: `quis` → `Quis`
    **Apply:** `Ps.113.5` la: `quī` → `Quī`

687. **113:7** (punct) 2.2 colon before the participle phrase of v. 8 → ,
    **Apply:** `Ps.113.7` la: `fimō:` → `fimō,`

688. **114:5** (punct) 2.5 after ? a second question, not an alternative: capital
    **Apply:** `Ps.114.5` la: `quid` → `Quid`

689. **114:6** (punct) 2.4 vocative collēs marked off
    **Apply:** `Ps.114.6` la: `vōbīs collēs,` → `vōbīs, collēs,`

690. **114:7** (punct) 2.4 vocative tellūs marked off; 2.2 colon before the relative of v. 8 → ,
    **Apply:** `Ps.114.7` la: `contremīsce` → `contremīsce,`
    **Apply:** `Ps.114.7` la: `præsentiam:` → `præsentiam,`

691. **115:2** (punct) 2.2 colon before the cum-clause of v. 3 → ,
    **Apply:** `Ps.115.2` la: `noster:` → `noster,`

692. **115:5** (punct) 2.2 colon between main clauses → ; (as 115:6)
    **Apply:** `Ps.115.5` la: `loquuntur:` → `loquuntur;`

693. **115:7** (punct) 2.2 colons between main clauses → ;
    **Apply:** `Ps.115.7` la: `tangunt:` → `tangunt;`
    **Apply:** `Ps.115.7` la: `ambulant:` → `ambulant;`

694. **115:14** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.115.14` la: `vōs, vestrōsque` → `vōs vestrōsque`

695. **115:15** (punct) 2.4 detached apposition marked off
    **Apply:** `Ps.115.15` la: `Jōvæ` → `Jōvæ,`

696. **116:1** (punct) 2.2 colon leads into nothing (v. 2 a new main clause with -que) → ;
    **Apply:** `Ps.116.1` la: `exaudīverit:` → `exaudīverit;`

697. **116:3** (punct) 2.2/2.3 the cum-clauses depend on 116:4's invocāvī: colon → , and the full stop → ,
    **Apply:** `Ps.116.3` la: `angustiæ:` → `angustiæ,`
    **Apply:** `Ps.116.3` la: `incidissem.` → `incidissem,`

698. **116:4** (punct) 2.4 vocative marked off
    **Apply:** `Ps.116.4` la: `“Obsecrō` → `“Obsecrō,`

699. **116:5** (punct) 2.4 no comma before -que joining two adjectives
    **Apply:** `Ps.116.5` la: `Exōrābilis,` → `Exōrābilis`

700. **116:7** (punct) 2.2 colon before the relative of v. 8 → ,
    **Apply:** `Ps.116.7` la: `benefēcit:` → `benefēcit,`

701. **116:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.116.11` la: `dīxī,` → `dīxī`

702. **116:14** (punct) 2.2 colon before the relative of v. 15 → ,
    **Apply:** `Ps.116.14` la: `præsente:` → `præsente,`

703. **116:16** (punct) 2.4 vocative marked off; 2.2 ; before nam
    **Apply:** `Ps.116.16` la: `Euge Jōva:` → `Euge, Jōva;`

704. **116:19** (punct) 2.4 vocative Hierosolyma marked off
    **Apply:** `Ps.116.19` la: `tuī` → `tuī,`

705. **117:1** (punct) 2.2 colon before the relative of v. 2 → ,
    **Apply:** `Ps.117.1` la: `omnēs:` → `omnēs,`

706. **118:8** (punct) 2.4 no comma before comparative quam
    **Apply:** `Ps.118.8` la: `fīdere,` → `fīdere`

707. **118:9** (punct) 2.4 no comma before comparative quam
    **Apply:** `Ps.118.9` la: `fīdere,` → `fīdere`

708. **118:25** (punct) 2.2 colon between parallel main clauses → ;
    **Apply:** `Ps.118.25` la: `age:` → `age;`

709. **118:26** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Ps.118.26` la: `nōmine:` → `nōmine;`

710. **118:27** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.118.27` la: `illūcet:` → `illūcet;`

711. **118:28** (punct) 2.2 colon between parallel main clauses → ;
    **Apply:** `Ps.118.28` la: `grātiās:` → `grātiās;`

712. **119:8** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.8` la: `servābō:` → `servābō;`

713. **119:9** (punct) 2.5 the answer after ? a new sentence: capital
    **Apply:** `Ps.119.9` la: `exsequendīs` → `Exsequendīs`

714. **119:19** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.19` la: `sum:` → `sum;`

715. **119:23** (punct) 2.4 no comma between verb and subject; 2.2 colon before the second tamen clause (24) → ;
    **Apply:** `Ps.119.23` la: `sedeant,` → `sedeant`
    **Apply:** `Ps.119.23` la: `meditor:` → `meditor;`

716. **119:25** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.25` la: `mea:` → `mea;`

717. **119:26** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.26` la: `mihi:` → `mihi;`

718. **119:28** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.28` la: `ānxietāte:` → `ānxietāte;`

719. **119:33** (punct) 2.2 colon before et-clause → , (coordinated main clause)
    **Apply:** `Ps.119.33` la: `dēcrētōrum:` → `dēcrētōrum,`

720. **119:34** (punct) 2.2 colon before et-clause → , (coordinated main clause)
    **Apply:** `Ps.119.34` la: `lēge:` → `lēge,`

721. **119:35** (punct) 2.2 ; before nam
    **Apply:** `Ps.119.35` la: `tuōrum:` → `tuōrum;`

722. **119:39** (punct) 2.2 ; before nam
    **Apply:** `Ps.119.39` la: `exhorreō:` → `exhorreō;`

723. **119:64** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.64` la: `terrārum:` → `terrārum;`

724. **119:67** (punct) 2.2 contrast, colon → ;
    **Apply:** `Ps.119.67` la: `errābam:` → `errābam;`

725. **119:72** (punct) 2.4 no comma before comparative quam (no verb of its own)
    **Apply:** `Ps.119.72` la: `disciplīna,` → `disciplīna`

726. **119:73** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.73` la: `condidērunt:` → `condidērunt;`

727. **119:75** (punct) 2.2 colon before the second acc. + inf. of sciō → ,
    **Apply:** `Ps.119.75` la: `sententiās:` → `sententiās,`

728. **119:77** (punct) 2.2 ; before nam (trace tua documented, no word change)
    **Apply:** `Ps.119.77` la: `vīvam:` → `vīvam;`

729. **119:78** (punct) 2.2 contrast, colon → ;
    **Apply:** `Ps.119.78` la: `māchinantur:` → `māchinantur;`

730. **119:79** (punct) 2.2 colon inside the relative clause (two verbs, one subject quī) → ,
    **Apply:** `Ps.119.79` la: `verentur:` → `verentur,`

731. **119:84** (punct) 2.5 a second question, not an alternative: capital
    **Apply:** `Ps.119.84` la: `ecquandō` → `Ecquandō`

732. **119:86** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.86` la: `sunt:` → `sunt;`

733. **119:89** (punct) 2.4 vocative Jōva marked off (H: forever, O YHWH)
    **Apply:** `Ps.119.89` la: `æternum Jōva` → `æternum, Jōva,`

734. **119:91** (punct) 2.2 ; before nam
    **Apply:** `Ps.119.91` la: `hodiē:` → `hodiē;`

735. **119:93** (punct) 2.2 ; before nam
    **Apply:** `Ps.119.93` la: `oblīvīscar:` → `oblīvīscar;`

736. **119:96** (punct) 2.2 contrast, colon → ;
    **Apply:** `Ps.119.96` la: `videō:` → `videō;`

737. **119:101** (punct) 2.2 verse-final colon, 102 can begin a sentence → .
    **Apply:** `Ps.119.101` la: `pāream:` → `pāream.`

738. **119:102** (punct) 2.5 new sentence after 101's full stop: capital
    **Apply:** `Ps.119.102` la: `dē tuīs` → `Dē tuīs`

739. **119:116** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.116` la: `vīvam:` → `vīvam;`

740. **119:127** (punct) 2.4 no comma before comparative quam (no verb of its own)
    **Apply:** `Ps.119.127` la: `plūs,` → `plūs`
    **Apply:** `Ps.119.127` la: `obrizum,` → `obrizum`

741. **119:129** (punct) 2.2 consequence, colon → ;
    **Apply:** `Ps.119.129` la: `tua:` → `tua;`

742. **119:136** (punct) 2.3 colon before a dependent quoniam clause → ,
    **Apply:** `Ps.119.136` la: `meī:` → `meī,`

743. **119:137** (punct) 2.4 vocative marked off
    **Apply:** `Ps.119.137` la: `es` → `es,`

744. **119:138** (punct) 2.4 no comma before atque joining two adjectives
    **Apply:** `Ps.119.138` la: `æquissima,` → `æquissima`

745. **119:142** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ps.119.142` la: `tua,` → `tua`

746. **119:144** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.144` la: `est:` → `est;`

747. **119:145** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.145` la: `invocō:` → `invocō;`

748. **119:146** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.146` la: `mē:` → `mē;`

749. **119:153** (punct) 2.3 colon before a dependent relative → ,
    **Apply:** `Ps.119.153` la: `līberā:` → `līberā,`

750. **119:157** (punct) 2.2 contrast, colon → ;
    **Apply:** `Ps.119.157` la: `adversantur:` → `adversantur;`

751. **119:158** (punct) 2.4 participle with its own object marked off
    **Apply:** `Ps.119.158` la: `perfidōs` → `perfidōs,`

752. **119:159** (punct) 2.4 no comma before the acc. + inf.; 2.2 colon → ;
    **Apply:** `Ps.119.159` la: `Cōnsīderā,` → `Cōnsīderā`
    **Apply:** `Ps.119.159` la: `Jōva:` → `Jōva;`

753. **119:168** (punct) 2.2 ; before nam
    **Apply:** `Ps.119.168` la: `ōrācula:` → `ōrācula;`

754. **119:169** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.169` la: `Jōva:` → `Jōva;`

755. **119:170** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.119.170` la: `supplicātiō:` → `supplicātiō;`

756. **120:4** (punct) 2.4 no comma before -que joining two appositive nouns
    **Apply:** `Ps.120.4` la: `acūtæ,` → `acūtæ`

757. **120:7** (punct) 2.4 rule 5A: the ablative absolute after the relative closed, not opened
    **Apply:** `Ps.120.7` la: `quī,` → `quī`

758. **121:4** (punct) 2.4 no comma before the acc. + inf.; none before neque joining two words (4B)
    **Apply:** `Ps.121.4` la: `Scītō,` → `Scītō`
    **Apply:** `Ps.121.4` la: `dormītātūrum,` → `dormītātūrum`

759. **121:6** (punct) 2.4 ruling 4B: neque … neque short phrases, no comma
    **Apply:** `Ps.121.6` la: `interdiū,` → `interdiū`

760. **123:2** (punct) 2.4 rule 5A: no comma opening the nested ut clause; 2.2 colon before the correlative sīc → ,
    **Apply:** `Ps.123.2` la: `quidem,` → `quidem`
    **Apply:** `Ps.123.2` la: `manum:` → `manum,`

761. **123:3** (punct) 2.3 colon before the relative quōrum (123:4) → ,
    **Apply:** `Ps.123.3` la: `saturī:` → `saturī,`

762. **124:2** (punct) 2.2 colon before the apodosis (124:3 jam prīdem …) → ,
    **Apply:** `Ps.124.2` la: `hominēs:` → `hominēs,`

763. **124:4** (punct) 2.2 colon leads into nothing (a parallel clause) → ;
    **Apply:** `Ps.124.4` la: `torrente:` → `torrente;`

764. **125:4** (punct) 2.4 no comma before et joining two datives
    **Apply:** `Ps.125.4` la: `bonīs,` → `bonīs`

765. **126:2** (punct) 2.4 4B et … et short phrases; 2.2 colon between parallel tunc clauses → ; (the colon before the speech stays)
    **Apply:** `Ps.126.2` la: `rīsū,` → `rīsū`
    **Apply:** `Ps.126.2` la: `erant:` → `erant;`

766. **127:1** (punct) 2.2 colon between parallel sentences → ;
    **Apply:** `Ps.127.1` la: `īnstruunt:` → `īnstruunt;`

767. **127:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.127.3` la: `est:` → `est;`

768. **127:5** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.127.5` la: `pharetrās:` → `pharetrās;`

769. **128:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.128.3` la: `tuæ:` → `tuæ;`

770. **129:5** (punct) 2.2 colon before the -que clause (129:6 suntque) → ,
    **Apply:** `Ps.129.5` la: `ōsōrēs:` → `ōsōrēs,`

771. **129:6** (punct) 2.4 rule 5A: nested priusquam clause closed, not opened; 2.3 colon before the relative quā (129:7) → ,
    **Apply:** `Ps.129.6` la: `quæ,` → `quæ`
    **Apply:** `Ps.129.6` la: `ārēscit:` → `ārēscit,`

772. **129:7** (punct) 2.4 4B neque … neque short members; colon before the third neque clause (129:8) → ,
    **Apply:** `Ps.129.7` la: `manum,` → `manum`
    **Apply:** `Ps.129.7` la: `implet:` → `implet,`

773. **129:8** (punct) 2.2 speech without inquit takes a colon; inner colon between two clauses → ;
    **Apply:** `Ps.129.8` la: `viātōrēs,` → `viātōrēs:`
    **Apply:** `Ps.129.8` la: `favor:` → `favor;`

774. **130:1** (punct) 2.1 the sentence ends (130:2 Domine, audī is a new imperative sentence)
    **Apply:** `Ps.130.1` la: `Jōva,` → `Jōva.`

775. **130:2** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.130.2` la: `meam:` → `meam;`

776. **130:7** (punct) 2.2 ; before nam
    **Apply:** `Ps.130.7` la: `Jōvam:` → `Jōvam;`

777. **131:1** (punct) 2.2 colon → ;; 2.4 no comma before aut joining two objects, none before comparative quam (no verb of its own)
    **Apply:** `Ps.131.1` la: `tollō:` → `tollō;`
    **Apply:** `Ps.131.1` la: `majōra,` → `majōra`
    **Apply:** `Ps.131.1` la: `ardua,` → `ardua`
    **Apply:** `Ps.131.1` la: `mē,` → `mē`

778. **132:2** (punct) 2.2 the oath's speech (132:3–5) follows with no inquit: colon
    **Apply:** `Ps.132.2` la: `vōvit.` → `vōvit:`

779. **132:3** (punct) 2.2 colon inside the neque series (132:4 neque …) → ,
    **Apply:** `Ps.132.3` la: `īnscendam:` → `īnscendam,`

780. **132:12** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Ps.132.12` la: `fœdus,` → `fœdus`

781. **132:13** (punct) 2.2 God's speech (132:14–18) follows with no inquit: colon
    **Apply:** `Ps.132.13` la: `optāns.` → `optāns:`

782. **132:15** (punct) 2.2 colon leads into nothing (132:16 et …) → ;
    **Apply:** `Ps.132.15` la: `vīctū:` → `vīctū;`

783. **133:2** (punct) 2.4 inquam marked off
    **Apply:** `Ps.133.2` la: `barbam inquam` → `barbam, inquam,`

784. **135:1** (punct) 2.4 vocative marked off
    **Apply:** `Ps.135.1` la: `laudāte` → `laudāte,`

785. **135:5** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Ps.135.5` la: `enim,` → `enim`

786. **135:7** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.135.7` la: `terrīs:` → `terrīs;`
    **Apply:** `Ps.135.7` la: `facit:` → `facit;`

787. **135:8** (punct) 2.4 4B tum … tum short members
    **Apply:** `Ps.135.8` la: `hominum,` → `hominum`

788. **135:9** (punct) 2.4 no comma before et / -que joining nouns in one phrase
    **Apply:** `Ps.135.9` la: `ostentīs,` → `ostentīs`
    **Apply:** `Ps.135.9` la: `Pharaōnem,` → `Pharaōnem`

789. **135:10** (punct) 2.2 colon before the list of kings (135:11, objects of interfēcit)
    **Apply:** `Ps.135.10` la: `interfēcit.` → `interfēcit:`

790. **135:14** (punct) 2.1 the sentence ends: 135:15 is a new main clause after the stanza break (1738 has the comma)
    **Apply:** `Ps.135.14` la: `reconciliātus,` → `reconciliātus.`

791. **135:15** (punct) 2.5 capital: a new sentence
    **Apply:** `Ps.135.15` la: `gentium` → `Gentium`

792. **135:16** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.135.16` la: `loquuntur:` → `loquuntur;`
    **Apply:** `Ps.135.16` la: `vident:` → `vident;`

793. **135:17** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.135.17` la: `audiunt:` → `audiunt;`

794. **135:19** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.135.19` la: `Jōvam: \q2` → `Jōvam; \q2`
    **Apply:** `Ps.135.19` la: `Aharōnis, commendāte Jōvam:` → `Aharōnis, commendāte Jōvam;`

795. **135:20** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Ps.135.20` la: `Jōvam:` → `Jōvam;`

796. **136:7** (punct) 2.2 colon before the dependent quia → , (as every other verse of the refrain)
    **Apply:** `Ps.136.7` la: `lūmināria:` → `lūmināria,`

797. **137:5** (punct) 2.4 vocative marked off
    **Apply:** `Ps.137.5` la: `oblītī` → `oblītī,`

798. **138:4** (punct) 2.4 vocative marked off; 2.2 colon leading into nothing (canentque) → ;
    **Apply:** `Ps.138.4` la: `Tē Jōva` → `Tē, Jōva,`
    **Apply:** `Ps.138.4` la: `prōmissa:` → `prōmissa;`

799. **138:8** (punct) 2.4 vocative marked off; participle phrase closed; 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.138.8` la: `Tū Jōva` → `Tū, Jōva,`
    **Apply:** `Ps.138.8` la: `peragēs:` → `peragēs;`
    **Apply:** `Ps.138.8` la: `præditus` → `præditus,`

800. **139:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.139.2` la: `perspiciēns:` → `perspiciēns;`

801. **139:3** (punct) 2.4 -que joining a clause takes a comma; 2.3 colon before the dependent result clause adeō, ut (139:4) → ,
    **Apply:** `Ps.139.3` la: `cingis:` → `cingis,`
    **Apply:** `Ps.139.3` la: `habēs:` → `habēs,`

802. **139:8** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.139.8` la: `es:` → `es;`

803. **139:12** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.139.12` la: `contenebrant:` → `contenebrant;`

804. **139:18** (punct) 2.4 ruling 5A: no comma after ut before the nested cum clause
    **Apply:** `Ps.139.18` la: `ut,` → `ut`

805. **139:21** (punct) 2.4 vocative marked off
    **Apply:** `Ps.139.21` la: `ōdī` → `ōdī,`

806. **139:23** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.139.23` la: `nōscitāns:` → `nōscitāns;`

807. **140:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.140.4` la: `manibus:` → `manibus;`

808. **140:5** (punct) 2.2 colon in a series of parallel clauses → ;
    **Apply:** `Ps.140.5` la: `rētia:` → `rētia;`

809. **140:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.140.11` la: `terrīs:` → `terrīs;`

810. **140:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ps.140.12` la: `Sciō,` → `Sciō`

811. **141:5** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Ps.141.5` la: `dūcam:` → `dūcam;`
    **Apply:** `Ps.141.5` la: `unguentō:` → `unguentō;`

812. **141:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.141.8` la: `habeō:` → `habeō;`

813. **142:3** (punct) 2.2 colon → ; (contrast, not an explanation)
    **Apply:** `Ps.142.3` la: `nōstī:` → `nōstī;`

814. **142:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.142.4` la: `agnōscat:` → `agnōscat;`

815. **142:5** (punct) 2.4 vocative marked off
    **Apply:** `Ps.142.5` la: `clāmō` → `clāmō,`

816. **142:6** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.142.6` la: `attenuātus:` → `attenuātus;`

817. **142:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.142.7` la: `nōmen:` → `nōmen;`

818. **143:0** (punct) 2.4 detached apposition marked off (note text unchanged)
    **Apply:** `Ps.143.0` la: `Absālōmus` → `Absālōmus,`

819. **143:1** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.143.1` la: `precēs:` → `precēs;`

820. **143:2** (punct) 2.2 ; before nam
    **Apply:** `Ps.143.2` la: `venītō:` → `venītō;`

821. **143:3** (punct) 2.4 participle phrase marked off both sides; 2.2 colon → ;
    **Apply:** `Ps.143.3` la: `enim` → `enim,`
    **Apply:** `Ps.143.3` la: `humī:` → `humī;`

822. **143:4** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.143.4` la: `animus:` → `animus;`

823. **143:5** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.143.5` la: `tempora:` → `tempora;`

824. **143:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ps.143.10` la: `Deus:` → `Deus;`

825. **143:11** (punct) 2.2 colon between parallel imperatives → ;
    **Apply:** `Ps.143.11` la: `vītam:` → `vītam;`

826. **144:1** (punct) 2.2 colon before 2's appositions to Jōvæ (no speech, list or explanation) → ,
    **Apply:** `Ps.144.1` la: `docet:` → `docet,`

827. **144:2** (punct) 2.3 colon before the relative quī clause → ,
    **Apply:** `Ps.144.2` la: `cōnfīdam:` → `cōnfīdam,`

828. **144:3** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Ps.144.3` la: `\q2 quid est` → `\q2 Quid est`

829. **144:5** (punct) 2.2 colon → ;
    **Apply:** `Ps.144.5` la: `dēscende:` → `dēscende;`

830. **144:6** (punct) 2.2 colon → ;
    **Apply:** `Ps.144.6` la: `dissipēs:` → `dissipēs;`

831. **144:7** (punct) 2.2 colon → ;; verse-final colon before 8's relative quī → ,
    **Apply:** `Ps.144.7` la: `altō:` → `altō;`
    **Apply:** `Ps.144.7` la: `aliēnōrum:` → `aliēnōrum,`

832. **144:8** (punct) ruling 4B: no comma in the short et … et pair
    **Apply:** `Ps.144.8` la: `falsiloquum,` → `falsiloquum`

833. **144:11** (punct) ruling 4B: no comma in the short et … et pair (as 8)
    **Apply:** `Ps.144.11` la: `falsiloquum,` → `falsiloquum`

834. **144:12** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.144.12` la: `pueritiā:` → `pueritiā;`

835. **144:13** (punct) 2.2 colon → ;
    **Apply:** `Ps.144.13` la: `aliam:` → `aliam;`

836. **144:14** (punct) 2.2 colon → ;
    **Apply:** `Ps.144.14` la: `ferentēs:` → `ferentēs;`

837. **144:15** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.144.15` la: `agitur:` → `agitur;`

838. **145:5** (punct) 2.4 no comma before -que joining two objects of one verb
    **Apply:** `Ps.145.5` la: `decorem,` → `decorem`

839. **145:8** (punct) 2.4 no comma before -que joining two predicates
    **Apply:** `Ps.145.8` la: `tardus,` → `tardus`

840. **145:9** (punct) 2.4 no comma before et joining two predicates of one est
    **Apply:** `Ps.145.9` la: `Jōva,` → `Jōva`

841. **145:10** (punct) 2.2 colon → ;; verse-final colon before 11's participle phrase → ,
    **Apply:** `Ps.145.10` la: `opera:` → `opera;`
    **Apply:** `Ps.145.10` la: `conlaudant:` → `conlaudant,`

842. **145:11** (punct) verse-final colon before 12's ad-phrase (no clause) → ,
    **Apply:** `Ps.145.11` la: `ēloquentēs:` → `ēloquentēs,`

843. **145:12** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Ps.145.12` la: `virtūtēs,` → `virtūtēs`

844. **145:13** (punct) 2.4 no comma between subject and verb; 2.2 colon → ;
    **Apply:** `Ps.145.13` la: `tuum,` → `tuum`
    **Apply:** `Ps.145.13` la: `sæculōrum:` → `sæculōrum;`

845. **146:2** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Ps.146.2` la: `vīvam:` → `vīvam;`

846. **146:3** (punct) verse-final colon before 4's relative quī → ,
    **Apply:** `Ps.146.3` la: `est:` → `est,`

847. **146:7** (punct) 2.2 colons in a series of clauses of one subject → ,
    **Apply:** `Ps.146.7` la: `injūriā:` → `injūriā,`
    **Apply:** `Ps.146.7` la: `famēlicīs:` → `famēlicīs,`

848. **146:8** (punct) 2.2 colon in an asyndetic series of clauses → ,
    **Apply:** `Ps.146.8` la: `attollit:` → `attollit,`

849. **146:9** (punct) 2.2 colon in a series of verbs of one subject → ,
    **Apply:** `Ps.146.9` la: `tuētur:` → `tuētur,`

850. **147:1** (punct) 2.2 colon before enim and nam → ;; 2.4 no comma before the infinitive
    **Apply:** `Ps.147.1` la: `Jōvam:` → `Jōvam;`
    **Apply:** `Ps.147.1` la: `enim,` → `enim`
    **Apply:** `Ps.147.1` la: `nostrum:` → `nostrum;`

851. **147:5** (punct) 2.4 no comma before -que and et joining predicates of one est
    **Apply:** `Ps.147.5` la: `noster,` → `noster`
    **Apply:** `Ps.147.5` la: `vīrium,` → `vīrium`

852. **147:6** (punct) 2.2 colon (contrast) → ;
    **Apply:** `Ps.147.6` la: `Jōva:` → `Jōva;`

853. **147:8** (punct) 2.2 colons in a series of relative clauses → ,
    **Apply:** `Ps.147.8` la: `obdūcit:` → `obdūcit,`
    **Apply:** `Ps.147.8` la: `pluviam:` → `pluviam,`

854. **147:12** (punct) 2.2 colon between parallel commands → ;
    **Apply:** `Ps.147.12` la: `Jōvam:` → `Jōvam;`

855. **147:16** (punct) 2.2 colon → ;
    **Apply:** `Ps.147.16` la: `lānam:` → `lānam;`

856. **148:5** (punct) verse-final colon before 6's relative quæque → ,
    **Apply:** `Ps.148.5` la: `sunt:` → `sunt,`

857. **148:7** (punct) 2.4 vocative marked off (as cælestia in 1)
    **Apply:** `Ps.148.7` la: `Jōvam` → `Jōvam,`

858. **148:9** (punct) 2.4 no comma before -que
    **Apply:** `Ps.148.9` la: `frūctiferæ,` → `frūctiferæ`

859. **148:13** (punct) 2.2 colon before a connecting relative opening a new clause (main verb ēvehit, 14) → ;
    **Apply:** `Ps.148.13` la: `nōmen:` → `nōmen;`

860. **149:2** (punct) verse-final colon before 3's participle phrases → ,
    **Apply:** `Ps.149.2` la: `rēge:` → `rēge,`

861. **149:6** (punct) 2.4 no comma before et joining two objects of habentēs; colon before 7's ad-phrase → ,
    **Apply:** `Ps.149.6` la: `gutture,` → `gutture`
    **Apply:** `Ps.149.6` la: `ancipitem:` → `ancipitem,`

862. **149:7** (punct) colon before 8's ad-phrase (no clause) → ,
    **Apply:** `Ps.149.7` la: `pœnās:` → `pœnās,`

863. **150:1** (punct) 2.2 colon between parallel commands → ;
    **Apply:** `Ps.150.1` la: `fānō:` → `fānō;`

864. **151:1** (punct) 2.4 no comma before et joining two appositions
    **Apply:** `Ps.151.1` la: `īnfimus,` → `īnfimus`

865. **151:3** (punct) 2.5 capital after ? (the answer is a new sentence; NRSVue the same); ipse ipse kept (1573, 1750 print it)
    **Apply:** `Ps.151.3` la: `ipse ipse` → `Ipse ipse`

866. **151:4** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Ps.151.4` la: `mē` → `mē,`

867. **151:6** (punct) 2.2 colon before a connecting relative (main clause ego … abscīdī, 7) → ;
    **Apply:** `Ps.151.6` la: `prōcessī:` → `prōcessī;`

868. **151:7** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Ps.151.7` la: `ego` → `ego,`

## Edge cases, for Nathan

**Decision:** accept all but item 893 (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16; 893 rejected, 22:16 keeps no note.

**Recommendation (Claude, 2026-12-16):** accept 153 of the 154. They follow the style rules already settled for Job and the books before it: ! for the exclamatory *quam*/*Ō quam* (3:1, 8:1, 31:19, 92:5, 133:1; the Hebrew מָה and the NRSVue exclaim); a *cum* or *ut* clause joined to the sentence it depends on (30:7–8, 44:18–19, 55:2–3, 88:16–18, 92:9–10 …); a question run on to the end of the clause that belongs to it (50:16–17, 52:1, 60:9, 74:11–12, 80:4–5, 108:10–11); brackets round a plain aside made commas, kept where they hold an exclamation or would pile commas round a vocative (14:3, 68:10, 102:27); stanza breaks moved out of Castellio's sentences to where the Latin turns and the NRSVue breaks; ruling 4B in short *et … et* lists. Two word-forms: 69:13 *exōrēris* (subjunctive after *ut*) and 139:4 *meā linguā* (the subject is *tū*; the ablative goes with *prōlātam*), both macrons phase 2 left unmarked (1738 has no accents there); 103:5 *maxillās* as Gaffiot 2016 and the edition's *maxillārēs*. **Reject 893** (22:16, a note at *perfōdērunt*): phase 2 weighed it and left it out on purpose (`ps1-151-phase2/notes-a.md`: the NRSVue calls the Hebrew uncertain, "Disputed: no note (§3)"), and Nathan accepted that list on 2026-12-03 (`ps1-151-edition.md` point 3).

Words checked and kept (no rows): 9:10 *Et ibi* (leaf 650 l.13 prints *Et ibi*, 1573 *Etibi*; 1750 and Wikisource *tibi*; kept as `ps1-151-draft-fixes.md` judged); 57:3 *ūtētur* (1573 the same, twice); 60:8 *Idūmum* (1573 the same, and at 108:9); 68:22 *Dominum (inquit)* (Castellio's 1573 annotation: *Retraham & liberabo Dominum, scilicet Christum, ex morte*); 28:3 *impiornm* (the printed text keeps the misprint, corrected in phase 2); 115:16, 114:2, 132:2/5 as printed.


869. **2:12** (punct) 2.4 no comma after nē before the nested sī clause (high); edge: colon before the relative-connective beatitude → . Cui (NRSVue sets the line apart)
    **Apply:** `Ps.2.12` la: `nē,` → `nē`
    **Apply:** `Ps.2.12` la: `incēnsā:` → `incēnsā.`
    **Apply:** `Ps.2.12` la: `cui` → `Cui`

870. **3:1** (punct) 2.5 capital after the stop (flag; high); edge: 2.1 quam multī = how many! → ! for ? (Hebrew exclaims, NRSVue !)
    **Apply:** `Ps.3.1` la: `īnfestant? \q2 quam multī` → `īnfestant! \q2 Quam multī`
    **Apply:** `Ps.3.1` la: `cōnsurgunt?` → `cōnsurgunt!`

871. **3:2** (punct) 2.4 no comma before the accusative and infinitive (high); capital after 3:1's stop; edge: ! for ? as 3:1
    **Apply:** `Ps.3.2` la: `quam` → `Quam`
    **Apply:** `Ps.3.2` la: `negant,` → `negant`
    **Apply:** `Ps.3.2` la: `positam?` → `positam!`

872. **8:1** (punct) 2.1 quam nōbile = how! → ! for ? (Hebrew מָה exclaims, NRSVue !), so Quī (relative connective) capital; phase 2 (ch08) kept the ? deliberately; flag answered
    **Apply:** `Ps.8.1` la: `terrārum?` → `terrārum!`
    **Apply:** `Ps.8.1` la: `quī` → `Quī`

873. **8:3** (punct) 2.2 colon closing the cum clause before its main clause (8:4) → comma
    **Apply:** `Ps.8.3` la: `videō:` → `videō,`

874. **8:4** (punct,para) 2.5 capital after ? (new question; flag; high); edge: stanza break removed inside Castellio's sentence (8:3's cum clause runs into it; NRSVue breaks after 8:4, not before)
    **Apply:** `Ps.8.4` la: `\b \q1 \v 4` → `\q1 \v 4`
    **Apply:** `Ps.8.4` la: `\q2 quid est` → `\q2 Quid est`

875. **8:5** (para) stanza break where the Latin turns (Atquī) and the NRSVue breaks (after 8:4)
    **Apply:** `Ps.8.5` la: `\q1 \v 5` → `\b \q1 \v 5`

876. **8:9** (punct) 2.1 quam nōbile = how! → ! for ?, as 8:1
    **Apply:** `Ps.8.9` la: `terrārum?` → `terrārum!`

877. **9:3** (para) stanza break removed: it falls inside Castellio's sentence (9:1–3), though the NRSVue breaks after 9:2
    **Apply:** `Ps.9.3` la: `\b \q1 \v 3` → `\q1 \v 3`

878. **9:10** (punct) 2.4 vocative Jōva marked off (phase 2 left it bare); 2.2 colon before the causal relative quī … dēserās → comma. See md: ibi may be 1738's misprint for tibi
    **Apply:** `Ps.9.10` la: `ibi Jōva` → `ibi, Jōva,`
    **Apply:** `Ps.9.10` la: `nōmen:` → `nōmen,`

879. **10:4** (punct) brackets round the relative aside → commas (paren flag; edge by convention)
    **Apply:** `Ps.10.4` la: `(quā` → `quā`
    **Apply:** `Ps.10.4` la: `arrogantiā,)` → `arrogantiā,`

880. **12:3** (para) 2.7 stanza break where the Latin turns to the wish and the NRSVue breaks (after v. 2)
    **Apply:** `Ps.12.3` la: `\q1 \v 3` → `\b \q1 \v 3`

881. **12:7** (punct,para) 2.4 vocative marked off (high); edge: stanza break at the prayer, where the NRSVue breaks (after v. 6)
    **Apply:** `Ps.12.7` la: `\q1 \v 7 Tū` → `\b \q1 \v 7 Tū,`

882. **14:3** (punct) no comma between subject and verb before the bracketed exclamation (brackets kept: they hold an exclamation); edge: ? after the consecutive ut clause, not a direct question → comma
    **Apply:** `Ps.14.3` la: `Ūniversī,` → `Ūniversī`
    **Apply:** `Ps.14.3` la: `faciat?` → `faciat,`

883. **14:5** (punct,para) 2.2 ; before nam (high); edge: stanza break at Sed, where the NRSVue breaks (after v. 4)
    **Apply:** `Ps.14.5` la: `\q1 \v 5` → `\b \q1 \v 5`
    **Apply:** `Ps.14.5` la: `corripientur:` → `corripientur;`

884. **14:7** (punct) 2.4 no comma after ut before the ablative absolute (high); edge: the ut clause depends on det, so the first ? → comma (flag)
    **Apply:** `Ps.14.7` la: `Isrāēlītīs?` → `Isrāēlītīs,`
    **Apply:** `Ps.14.7` la: `ut,` → `ut`

885. **17:8** (para) 2.7 stanza break at the new sentence where the NRSVue breaks (after v. 7), replacing 17:10's (inside Castellio's sentence)
    **Apply:** `Ps.17.8` la: `\q1 \v 8` → `\b \q1 \v 8`

886. **17:10** (punct,para) no comma after et before the ablative absolute, colon leading into nothing → ; (high); edge: stanza break removed, inside Castellio's sentence (moved to 17:8)
    **Apply:** `Ps.17.10` la: `\b \q1 \v 10 et,` → `\q1 \v 10 et`
    **Apply:** `Ps.17.10` la: `loquuntur:` → `loquuntur;`

887. **18:15** (punct) 2.4 no comma before et joining two objects of ad (high); edge: no comma between the long fronted prepositional phrase and its verb
    **Apply:** `Ps.18.15` la: `minās,` → `minās`
    **Apply:** `Ps.18.15` la: `ventum,` → `ventum`

888. **18:24** (punct) edge: 2.4 no comma before et joining two ablatives of dignum, none between dignum's phrase and its noun præmium
    **Apply:** `Ps.18.24` la: `meā,` → `meā`
    **Apply:** `Ps.18.24` la: `perspectā,` → `perspectā`

889. **18:40** (punct) edge: 18:41's invocantēs … exaudientem agrees with īnfestōs meōs (the sentence runs on) → comma for the full stop
    **Apply:** `Ps.18.40` la: `ēvertam.` → `ēvertam,`

890. **18:41** (punct) edge: lower case, the participle in apposition to 18:40's īnfestōs
    **Apply:** `Ps.18.41` la: `Invocantēs` → `invocantēs`

891. **18:46** (punct) 2.4 vocatives marked off (high); edge: ; between the three cries
    **Apply:** `Ps.18.46` la: `Vīve Jōva,` → `Vīve, Jōva;`
    **Apply:** `Ps.18.46` la: `grātēs` → `grātēs,`
    **Apply:** `Ps.18.46` la: `meum,` → `meum;`
    **Apply:** `Ps.18.46` la: `es` → `es,`

892. **19:4** (punct) edge: colon before a new main clause with a new subject (God sets the sun's tent; NRSVue stanza break) → . In (; would also do)
    **Apply:** `Ps.19.4` la: `orbem:` → `orbem.`
    **Apply:** `Ps.19.4` la: `in illīs` → `In illīs`

893. **22:16** (note) R edge: Hebrew 'like a lion (at my hands and feet)', LXX ὤρυξαν; Castellio follows the LXX on a verse read of Christ (candidate in ps-notes-candidates.md, no decision recorded); formula as 2:9
    **Apply:** `Ps.22.16` la: `perfōdērunt.` → `perfōdērunt\f + \fr 22:16 \ft Hebraicē כָּאֲרִי, ‘ut leō’; Castelliō Septuāgintā sequitur.\f*.`

894. **27:6** (punct) no comma before -que joining two participles (high); edge: comma → ; before the new main clause itaque (keeps it off the relative)
    **Apply:** `Ps.27.6` la: `circumsistunt,` → `circumsistunt;`
    **Apply:** `Ps.27.6` la: `canēns,` → `canēns`

895. **27:8** (punct) edge: comma before the acc.+inf. that explains sīc → colon (2.2 explanation); colon before the answering clause → ;
    **Apply:** `Ps.27.8` la: `cōgitō,` → `cōgitō:`
    **Apply:** `Ps.27.8` la: `cōnspectum:` → `cōnspectum;`

896. **30:7** (punct) edge: the cum clause of 30:6–7 has its main clause in 30:8 (Invocāvī); full stop → comma (1738 prints the stop)
    **Apply:** `Ps.30.7` la: `essem.` → `essem,`

897. **30:8** (punct) edge: lowercase, the main clause of 30:6–7's cum clause (with 30:7)
    **Apply:** `Ps.30.8` la: `Invocāvī` → `invocāvī`

898. **31:5** (punct) edge: colon before the relative quī (antecedent tibi, 2nd person) → comma
    **Apply:** `Ps.31.5` la: `meum:` → `meum,`

899. **31:19** (punct) edge: 2.1 Ō quam = how! exclaims → ! for ? (Hebrew מָה רַב exclaims; as Ps 3:1, 8:1 edge)
    **Apply:** `Ps.31.19` la: `genere?` → `genere!`

900. **33:8** (para) edge: stanza break at Ergō (the Latin turns to the consequence; NRSVue breaks here)
    **Apply:** `Ps.33.8` la: `\q1 \v 8` → `\b \q1 \v 8`

901. **33:13** (punct) edge: no comma between subject Jōva and cernit; the participle phrase marked off instead (line division kept)
    **Apply:** `Ps.33.13` la: `dēspectāns Jōva,` → `dēspectāns, Jōva`

902. **35:10** (punct) 2.5 after ?: Quī as connective relative opens a new sentence; edge: or keep quī lowercase and move ? to the end (est, … dēprædātōribus?)
    **Apply:** `Ps.35.10` la: `quī` → `Quī`

903. **40:6** (punct) edge: no comma before the accusative and infinitive after aurem vellis (= you remind me); colon kept as explanation
    **Apply:** `Ps.40.6` la: `vellis,` → `vellis`

904. **42:2** (punct) edge: statement and direct question joined by a comma → ; (or . and capital Ad)
    **Apply:** `Ps.42.2` la: `Deum,` → `Deum;`

905. **42:4** (punct) paren flag: brackets round a participle phrase → commas (edge); edge: comma before the acc.+inf. explaining hæc → colon
    **Apply:** `Ps.42.4` la: `hæc (animī` → `hæc, animī`
    **Apply:** `Ps.42.4` la: `effundēns) recordor,` → `effundēns, recordor:`

906. **44:1** (punct) 2.4 no comma before et joining two ablatives (high); edge: final . → , since 44:2 quī (= how) … cōnsēverīs is a second indirect question
    **Apply:** `Ps.44.1` la: `audītiōne,` → `audītiōne`
    **Apply:** `Ps.44.1` la: `patrāverīs.` → `patrāverīs,`

907. **44:2** (punct) paren flag: brackets round the ablative absolute → commas; edge: quī lowercase, continuing 44:1's indirect question
    **Apply:** `Ps.44.2` la: `Quī` → `quī`
    **Apply:** `Ps.44.2` la: `(expulsīs` → `expulsīs`
    **Apply:** `Ps.44.2` la: `gentibus,)` → `gentibus,`

908. **44:9** (para) edge: stanza break at Atquī (the Latin turns to the complaint; NRSVue breaks here)
    **Apply:** `Ps.44.9` la: `\q1 \v 9` → `\b \q1 \v 9`

909. **44:18** (punct) edge: verse-final . → , since 44:19 Cum tamen … operiās depends on it
    **Apply:** `Ps.44.18` la: `dēflectimus.` → `dēflectimus,`

910. **44:19** (punct) edge: lowercase cum (dependent on 44:18); 2.4 participle phrase marked off (no lone comma between object and verb)
    **Apply:** `Ps.44.19` la: `Cum` → `cum`
    **Apply:** `Ps.44.19` la: `nōs` → `nōs,`

911. **44:24** (punct) edge: one question runs to 44:25 terræ? (immemor and quī belong to it), ? → comma; colon before the relative quī → comma (high)
    **Apply:** `Ps.44.24` la: `abdis?` → `abdis,`
    **Apply:** `Ps.44.24` la: `calamitātis:` → `calamitātis,`

912. **45:5** (punct) paren flag: brackets round the ablative absolute → commas (edge)
    **Apply:** `Ps.45.5` la: `(populīs` → `populīs`
    **Apply:** `Ps.45.5` la: `succumbentibus,)` → `succumbentibus,`

913. **46:4** (para) edge: stanza break after Sēla, where the Latin turns to the city; NRSVue breaks here
    **Apply:** `Ps.46.4` la: `\q1 \v 4` → `\b \q1 \v 4`

914. **46:5** (punct) paren flag: brackets round the cum clause → commas (edge)
    **Apply:** `Ps.46.5` la: `(cum` → `cum`
    **Apply:** `Ps.46.5` la: `Deus,)` → `Deus,`

915. **46:8** (para) edge: stanza break after the Sēla refrain; NRSVue breaks here
    **Apply:** `Ps.46.8` la: `\q1 \v 8` → `\b \q1 \v 8`

916. **47:2** (para) edge: break removed: Nam gives the reason for 47:1, NRSVue has none
    **Apply:** `Ps.47.2` la: `\b \q1 \v 2` → `\q1 \v 2`

917. **47:5** (para) edge: stanza break after Sēla, where the Latin turns; NRSVue breaks here
    **Apply:** `Ps.47.5` la: `\q1 \v 5` → `\b \q1 \v 5`

918. **49:2** (punct) edge: verse-final comma → colon before 49:3, the hoc the address announces
    **Apply:** `Ps.49.2` la: `pauperēs,` → `pauperēs:`

919. **49:6** (punct) edge: the relative clause is the subject of 49:7 nōn rediment; full stop → comma
    **Apply:** `Ps.49.6` la: `glōriantur.` → `glōriantur,`

920. **49:7** (punct) edge: lowercase, continuing 49:6's sentence; colon kept (explanation in 49:8)
    **Apply:** `Ps.49.7` la: `Nōn` → `nōn`

921. **49:16** (para) edge: stanza break where the Latin turns to address the hearer; NRSVue breaks here
    **Apply:** `Ps.49.16` la: `\q1 \v 16` → `\b \q1 \v 16`

922. **50:7** (para) edge: stanza break where God's speech begins; NRSVue breaks here
    **Apply:** `Ps.50.7` la: `\q1 \v 7` → `\b \q1 \v 7`

923. **50:16** (punct) 2.5 capital: new sentence after the speech closes; edge: ? moved to 50:17, whose cum clause belongs to the question
    **Apply:** `Ps.50.16` la: `impium` → `Impium`
    **Apply:** `Ps.50.16` la: `habēs?` → `habēs,`

924. **50:17** (punct) edge: the question ends here (? from 50:16)
    **Apply:** `Ps.50.17` la: `rejiciās.` → `rejiciās?`

925. **52:1** (punct) after-? flag: the cum clause belongs to the question, so ? moves to its end (edge)
    **Apply:** `Ps.52.1` la: `ferōx?` → `ferōx,`
    **Apply:** `Ps.52.1` la: `clēmentia.` → `clēmentia?`

926. **52:5** (punct,para) 2.2 colon leading into nothing → ; (high); edge: stanza break after the Sēla where the Latin turns and the NRSVue breaks
    **Apply:** `Ps.52.5` la: `\q1 \v 5` → `\b \q1 \v 5`
    **Apply:** `Ps.52.5` la: `extrēmum:` → `extrēmum;`

927. **55:2** (punct) edge: 55:3 is a verbless phrase (propter … propter …) depending on 55:2's petō; full stop → comma, with 55:3 lower case
    **Apply:** `Ps.55.2` la: `petō.` → `petō,`

928. **55:3** (punct) edge: goes with 55:2 (Propter → propter; the phrase has no verb of its own)
    **Apply:** `Ps.55.3` la: `Propter` → `propter`

929. **58:1** (punct) after-? flags: a new question takes a capital (high); the vocative joined to its question, not left after the ? (edge)
    **Apply:** `Ps.58.1` la: `ex` → `Ex`
    **Apply:** `Ps.58.1` la: `jūdicātis?` → `jūdicātis,`
    **Apply:** `Ps.58.1` la: `hūmānum.` → `hūmānum?`

930. **59:7** (punct) edge: heu quālia exclaims (2.1) → !
    **Apply:** `Ps.59.7` la: `audiat.` → `audiat!`

931. **60:9** (punct) after-? flag: capital for the second question (high); edge: its ? → , since 60:10's cum clause belongs to it
    **Apply:** `Ps.60.9` la: `quis` → `Quis`
    **Apply:** `Ps.60.9` la: `Idūmæum?` → `Idūmæum,`

932. **64:3** (punct) edge: 64:4's Ut clause is its purpose, so the sentence runs on (with 64:4)
    **Apply:** `Ps.64.3` la: `jaculantēs.` → `jaculantēs,`

933. **64:4** (punct) edge: lower case, continuing 64:3 (with 64:3)
    **Apply:** `Ps.64.4` la: `Ut` → `ut`

934. **66:5** (para) edge: stanza break where the Latin turns to a new address and the NRSVue breaks
    **Apply:** `Ps.66.5` la: `\q1 \v 5` → `\b \q1 \v 5`

935. **66:8** (para) edge: stanza break at the new call to the peoples, as the NRSVue
    **Apply:** `Ps.66.8` la: `\q1 \v 8` → `\b \q1 \v 8`

936. **66:16** (para) edge: stanza break at the new address (Adeste), as the NRSVue
    **Apply:** `Ps.66.16` la: `\q1 \v 16` → `\b \q1 \v 16`

937. **68:10** (punct) paren flag: brackets kept (commas would pile up round the vocative), the comma inside them removed (edge)
    **Apply:** `Ps.68.10` la: `est,)` → `est)`

938. **68:15** (punct) edge: 68:16's lower-case mōns, in quō … continues this sentence past the bracketed question
    **Apply:** `Ps.68.15` la: `fertilis.` → `fertilis,`

939. **69:13** (slip,punct) S (high): exoreris → exōrēris, pres. subj. passive of exōrō after ut ('that you be won over'; macron tool; left as a homograph in phase 2); no comma before mihi (the prō phrase is not a clause); edge (flag paren): brackets round the relative → commas
    **Apply:** `Ps.69.13` la: `clēmentiā,` → `clēmentiā`
    **Apply:** `Ps.69.13` la: `(quæ` → `quæ`
    **Apply:** `Ps.69.13` la: `est,) exoreris.` → `est, exōrēris.`

940. **71:20** (punct) 2.4 no comma after the relative before the nested cum clause (high); colons between the parallel relative clauses → , (edge: the series runs on into 71:21)
    **Apply:** `Ps.71.20` la: `Quī,` → `Quī`
    **Apply:** `Ps.71.20` la: `dēfenderīs:` → `dēfenderīs,`
    **Apply:** `Ps.71.20` la: `extrāxerīs:` → `extrāxerīs,`

941. **71:21** (punct) colon between the parallel relative clauses → , (edge, with 71:20)
    **Apply:** `Ps.71.21` la: `magnitūdinem:` → `magnitūdinem,`

942. **73:24** (punct) the cum clause of 73:23–24 is no question (printed ?, leaf 680 col 1 line 81); it leads into 73:25's question: ? → , (edge)
    **Apply:** `Ps.73.24` la: `cooptēs?` → `cooptēs,`

943. **73:25** (punct) lower case after 73:24's comma (edge, with 73:24); ruling 4B no comma in the short vel … vel (high)
    **Apply:** `Ps.73.25` la: `Ecquem,` → `ecquem,`
    **Apply:** `Ps.73.25` la: `habeō,` → `habeō`

944. **74:4** (punct) edge: 74:5's ita ut result clause depends on this sentence: . → ,
    **Apply:** `Ps.74.4` la: `cūriīs.` → `cūriīs,`

945. **74:5** (punct) edge: Ita → ita, the result clause continuing 74:4 (with 74:4's . → ,)
    **Apply:** `Ps.74.5` la: `Ita` → `ita`

946. **74:11** (punct) high: capital after 74:10's ? (a new question); edge: ? → , so the question runs on into 74:12's cum clause
    **Apply:** `Ps.74.11` la: `cūr istam` → `Cūr istam`
    **Apply:** `Ps.74.11` la: `contrahis?` → `contrahis,`

947. **74:12** (punct) edge: the cum clause belongs to 74:11's question; . → ? (with 74:11 ? → ,); the  then stands inside the sentence
    **Apply:** `Ps.74.12` la: `auctor.` → `auctor?`

948. **75:7** (punct) edge: no comma between subject (Deus arbiter) and verb, unless arbiter is read as a detached apposition
    **Apply:** `Ps.75.7` la: `arbiter,` → `arbiter`

949. **77:12** (punct) edge: sīc announces 77:13ff (the reasoning addressed to God; NRSVue unquoted): . → :
    **Apply:** `Ps.77.12` la: `ingeniō.` → `ingeniō:`

950. **78:41** (punct) high: capital Et after 78:40's ?; edge: ? → , since 78:42's participle immemorēs runs on in the same question
    **Apply:** `Ps.78.41` la: `et` → `Et`
    **Apply:** `Ps.78.41` la: `præscrībentēs?` → `præscrībentēs,`

951. **78:42** (punct) edge: the question closes here (with 78:41 ? → ,)
    **Apply:** `Ps.78.42` la: `vindicārat.` → `vindicārat?`

952. **80:4** (punct) edge (after-?): 80:5 quōs … is a relative clause of the same question: ? → , here, ? at 80:5's end
    **Apply:** `Ps.80.4` la: `precantibus?` → `precantibus,`

953. **80:5** (punct) edge: the question of 80:4 closes here (. → ?)
    **Apply:** `Ps.80.5` la: `pāscis.` → `pāscis?`

954. **80:12** (punct) edge (after-?): 80:13 ut … ut … continues the same question: ? → ,
    **Apply:** `Ps.80.12` la: `viātōribus?` → `viātōribus,`

955. **80:14** (punct) quæsō parenthesis marked off; colon → ; between commands (high); edge: verse-final colon → , before the apposition vītiārium in 80:15
    **Apply:** `Ps.80.14` la: `reconciliāre quæsō:` → `reconciliāre, quæsō;`
    **Apply:** `Ps.80.14` la: `cūrā:` → `cūrā,`

956. **82:5** (punct) edge: new subject → ;; the sentence ends here (NRSVue stanza at 6), 82:6 Equidem begins a new one
    **Apply:** `Ps.82.5` la: `gradiuntur,` → `gradiuntur;`
    **Apply:** `Ps.82.5` la: `fundāmenta,` → `fundāmenta.`

957. **82:6** (punct) edge: capital Equidem (with 82:5's full stop); no comma before et joining two complements (high)
    **Apply:** `Ps.82.6` la: `equidem` → `Equidem`
    **Apply:** `Ps.82.6` la: `dīvōs,` → `dīvōs`

958. **83:11** (punct) edge: comma before omnēs eōrum gubernātōrēs, the second object (Hebrew: all their princes like Zebah and Zalmunna)
    **Apply:** `Ps.83.11` la: `Salmanam` → `Salmanam,`

959. **84:1** (punct) edge: ō with an exclamatory accusative: . → ! (2.1)
    **Apply:** `Ps.84.1` la: `armipotēns.` → `armipotēns!`

960. **87:4** (punct) 2.4 the cum clause takes a comma, not a full stop (adde lowercase); comma → : before the saying (edge)
    **Apply:** `Ps.87.4` la: `commemorō.` → `commemorō,`
    **Apply:** `Ps.87.4` la: `Adde` → `adde`
    **Apply:** `Ps.87.4` la: `Æthiopiā,` → `Æthiopiā:`

961. **88:16** (punct) 88:17's participles and 88:18's cum clause have no verb of their own: the sentence runs on (full stop → ,)
    **Apply:** `Ps.88.16` la: `formīdinēs.` → `formīdinēs,`

962. **88:17** (punct) runs on from 88:16 (lowercase); full stop → , before 88:18's cum clause
    **Apply:** `Ps.88.17` la: `Undātim` → `undātim`
    **Apply:** `Ps.88.17` la: `obsidentēs.` → `obsidentēs,`

963. **88:18** (punct) the cum clause hangs on 88:16–17 (lowercase)
    **Apply:** `Ps.88.18` la: `Cum` → `cum`

964. **89:15** (punct) vocative Jōva marked off (high); full stop → , as 89:16's quī clause continues the relative (edge)
    **Apply:** `Ps.89.15` la: `tē Jōva` → `tē, Jōva,`
    **Apply:** `Ps.89.15` la: `gradientēs.` → `gradientēs,`

965. **89:16** (punct) a second relative on populus (89:15): lowercase (edge)
    **Apply:** `Ps.89.16` la: `Quī` → `quī`

966. **89:48** (punct) the second quī + subjunctive is a relative on homō, the same question: ? → ,
    **Apply:** `Ps.89.48` la: `sēnsūrus?` → `sēnsūrus,`

967. **90:10** (punct) brackets round ut sit bona valētūdō → commas, none after aut (edge); colons → , (aut … octōgintā; before the relative quōrum) and ; ; no comma before et incommoda
    **Apply:** `Ps.90.10` la: `annīs:` → `annīs,`
    **Apply:** `Ps.90.10` la: `aut, (ut` → `aut ut`
    **Apply:** `Ps.90.10` la: `valētūdō,) octōgintā:` → `valētūdō, octōgintā,`
    **Apply:** `Ps.90.10` la: `sunt,` → `sunt`
    **Apply:** `Ps.90.10` la: `incommoda:` → `incommoda;`

968. **91:5** (punct) 91:6 continues formīdābis's objects: full stop → ,
    **Apply:** `Ps.91.5` la: `formīdābis.` → `formīdābis,`

969. **91:6** (punct) objects of 91:5's formīdābis: lowercase
    **Apply:** `Ps.91.6` la: `Nōn` → `nōn`

970. **92:5** (punct) edge: 2.1 ō quam = how! → ! for ? (Hebrew מַה exclaims; as Ps 8:1, 31:19)
    **Apply:** `Ps.92.5` la: `cōgitātiōnēs?` → `cōgitātiōnēs!`

971. **92:9** (punct) edge: . → , so the cum clause of 92:10 attaches (with 92:10)
    **Apply:** `Ps.92.9` la: `maleficī.` → `maleficī,`

972. **92:10** (punct) edge: the cum clause has no main clause of its own; joined to 92:9 (9's . → ,), cum lowercase
    **Apply:** `Ps.92.10` la: `Cum` → `cum`

973. **94:14** (punct) edge: 94:15 quīn + subjunctive read as dependent (but that…): colon → ,; alternative ; if quīn = nay rather
    **Apply:** `Ps.94.14` la: `patrimōnium:` → `patrimōnium,`

974. **95:7** (para) edge: stanza break inside the verse where the Latin turns to the warning and God's speech (NRSVue breaks there)
    **Apply:** `Ps.95.7` la: `ovēs.` → `ovēs. \b`

975. **98:0** (punct) edge: 1738's stop before its G. mark (Cantio. G. Dauidis. H.) left stranded once the mark became a note; one heading, as 99:0
    **Apply:** `Ps.98.0` la: `Cantiō.` → `Cantiō`

976. **100:0** (punct) edge: as 98:0, 1738's stop before its G. mark (Cantio agendis gratiis. G. Dauidis, H.) dropped
    **Apply:** `Ps.100.0` la: `grātiīs.` → `grātiīs`

977. **101:3** (punct) edge: colon → , (exōsus a participle phrase on the subject of prōpōnam; ; if read with sum understood)
    **Apply:** `Ps.101.3` la: `prōpōnam:` → `prōpōnam,`

978. **102:8** (punct) edge: final colon before 9's adeō ut (result clause) → ,
    **Apply:** `Ps.102.8` la: `conjūrant:` → `conjūrant,`

979. **102:27** (punct) paren flag, edge: brackets kept (with commas the 2nd-person quī clause would seem to hang on nātī); the comma before the bracket removed
    **Apply:** `Ps.102.27` la: `nātī,` → `nātī`

980. **103:5** (form) edge: māxillās → maxillās? Gaffiot (latin macron) has maxilla unmarked; the text's only other form is maxillārēs; Wiktionary māxilla
    **Apply:** `Ps.103.5` la: `māxillās,` → `maxillās,`

981. **103:18** (punct) edge: colon → . (19 quī Jōva … a connecting relative, its own sentence; NRSVue stanza at 19)
    **Apply:** `Ps.103.18` la: `memorēs:` → `memorēs.`

982. **103:19** (punct) edge: capital with 18's full stop
    **Apply:** `Ps.103.19` la: `quī` → `Quī`

983. **104:7** (punct) colon → ; (high); paren flag, edge: brackets round the ablative absolute → commas, the comma before -que and inside the bracket removed
    **Apply:** `Ps.104.7` la: `fūgērunt:` → `fūgērunt;`
    **Apply:** `Ps.104.7` la: `(ascendentibus montibus,` → `ascendentibus montibus`
    **Apply:** `Ps.104.7` la: `vallibus,)` → `vallibus,`

984. **104:24** (punct) after-? flag, edge: ō quam exclaims → !, moved to the sentence's end so the quī clauses stay with the vocative (alternative: ! after Jōva, Quī capital)
    **Apply:** `Ps.104.24` la: `Jōva?` → `Jōva,`
    **Apply:** `Ps.104.24` la: `est.` → `est!`

985. **104:27** (punct) edge: colon → ; (28 quem … colligunt read as a connecting relative; , if a plain relative on pāstum)
    **Apply:** `Ps.104.27` la: `suppeditēs:` → `suppeditēs;`

986. **104:34** (punct) edge, with 35: . → , so 35's cum intereā clause attaches (as reader 14 at 92:9–10)
    **Apply:** `Ps.104.34` la: `lætābor.` → `lætābor,`

987. **104:35** (punct) edge, with 34: cum lowercase; colon → . and Conlaudā capital (the refrain its own sentence)
    **Apply:** `Ps.104.35` la: `Cum` → `cum`
    **Apply:** `Ps.104.35` la: `erunt:` → `erunt.`
    **Apply:** `Ps.104.35` la: `conlaudā,` → `Conlaudā,`

988. **105:14** (punct) no comma before the acc. + inf., colon → ; before quīn (high); edge: final . → : before 15's speech, which no inquit introduces
    **Apply:** `Ps.105.14` la: `permīsit,` → `permīsit`
    **Apply:** `Ps.105.14` la: `fierī:` → `fierī;`
    **Apply:** `Ps.105.14` la: `rēgēs.` → `rēgēs:`

989. **105:28** (punct) edge, with 29: final , → . (29 a new main clause after a \b)
    **Apply:** `Ps.105.28` la: `‘nōn’.\f*,` → `‘nōn’.\f*.`

990. **105:29** (punct) edge, with 28: capital
    **Apply:** `Ps.105.29` la: `mūtāvit` → `Mūtāvit`

991. **106:29** (punct) edge: 30 Cum quidem (1738 Quum quidem) read as cum inversum, so . → , here
    **Apply:** `Ps.106.29` la: `est.` → `est,`

992. **106:30** (punct) edge: cum inversum, lowercase; colon before the apposition id quod (31) → ,
    **Apply:** `Ps.106.30` la: `Cum` → `cum`
    **Apply:** `Ps.106.30` la: `est:` → `est,`

993. **106:40** (punct) edge: no comma after ut; the phrase's closing comma would part subject Jōva from its verb, so none
    **Apply:** `Ps.106.40` la: `ut,` → `ut`
    **Apply:** `Ps.106.40` la: `Jōva,` → `Jōva`

994. **106:44** (para) edge: \b removed: inside the sentence begun at 43, no NRSVue break at 44
    **Apply:** `Ps.106.44` la: `\b \q1 \v 44` → `\q1 \v 44`

995. **108:10** (punct) after-? flag: capital for the second question (high); edge: ? → , since 108:11's cum-clause belongs to it (as r9 at 60:9)
    **Apply:** `Ps.108.10` la: `quis` → `Quis`
    **Apply:** `Ps.108.10` la: `Idūmæum?` → `Idūmæum,`

996. **108:11** (punct) edge: with 10, the cum-clause ends the question (lowercase, . → ?; 60:10 settled so; Hebrew asks)
    **Apply:** `Ps.108.11` la: `Cum` → `cum`
    **Apply:** `Ps.108.11` la: `cōpiīs.` → `cōpiīs?`

997. **115:9** (punct) 2.4 vocative (vōs + name) closed by a comma; edge: vōs could be read as the imperative's subject
    **Apply:** `Ps.115.9` la: `Isrāēlītæ` → `Isrāēlītæ,`

998. **115:10** (punct) 2.4 vocative closed by a comma, as 115:9 (edge)
    **Apply:** `Ps.115.10` la: `Aharōnis` → `Aharōnis,`

999. **115:11** (punct) 2.4 vocative closed by a comma, as 115:9 (edge)
    **Apply:** `Ps.115.11` la: `reverentēs` → `reverentēs,`

1000. **116:8** (punct) ruling 4B: et … et … et list of short phrases, commas out (edge: members of three or four words)
    **Apply:** `Ps.116.8` la: `morte,` → `morte`
    **Apply:** `Ps.116.8` la: `lacrimīs,` → `lacrimīs`

1001. **116:9** (para) \b removed: inside the sentence of 7–9 (an ut-clause), no NRSVue break at 9 (it breaks at 8)
    **Apply:** `Ps.116.9` la: `\b \q1 \v 9` → `\q1 \v 9`

1002. **116:15** (para) \b removed: inside the sentence of 13–15 (a relative clause), no NRSVue break at 15
    **Apply:** `Ps.116.15` la: `\b \q1 \v 15` → `\q1 \v 15`

1003. **118:22** (punct) 2.4 participle phrase marked off on both sides (edge: it is attributive, "the stone rejected"; alternative: no comma at all, as subject–verb)
    **Apply:** `Ps.118.22` la: `Lapis` → `Lapis,`

1004. **119:12** (punct) 2.4 vocative marked off (tū the imperative's subject); edge: tū may belong to the address
    **Apply:** `Ps.119.12` la: `Tū` → `Tū,`

1005. **119:99** (punct) 2.4 no comma before comparative quam, none inside the noun phrase (H: than all my teachers); edge: 1738 leaf 706 col 0 l.19 prints quam mei, (meī could be read as "my own", doctōrēs in apposition)
    **Apply:** `Ps.119.99` la: `sapiō,` → `sapiō`
    **Apply:** `Ps.119.99` la: `meī,` → `meī`

1006. **119:106** (punct) 2.3 no ; before the acc. + inf. object; brackets round the relative aside → commas (edge)
    **Apply:** `Ps.119.106` la: `Jūrāvī; (id` → `Jūrāvī, id`
    **Apply:** `Ps.119.106` la: `præstābō,)` → `præstābō,`

1007. **124:1** (punct) edge: brackets round the aside → commas (flag paren)
    **Apply:** `Ps.124.1` la: `(dīcant Isrāēlītæ,)` → `dīcant Isrāēlītæ,`

1008. **124:3** (punct) edge: ; between the parallel apodoses (3, 4, 5), each with commas of its own
    **Apply:** `Ps.124.3` la: `īrā,` → `īrā;`

1009. **124:7** (punct) edge: colon → ; (the second clause restates rather than explains)
    **Apply:** `Ps.124.7` la: `laqueum:` → `laqueum;`

1010. **125:2** (punct) edge: 4B et … et short members sharing circumdat, no comma
    **Apply:** `Ps.125.2` la: `Hierosolymam,` → `Hierosolymam`

1011. **127:2** (punct) edge: 4B et … et short members, no comma; ; before the asyndetic main clause adeō … conciliat
    **Apply:** `Ps.127.2` la: `surgitis,` → `surgitis`
    **Apply:** `Ps.127.2` la: `labōriōsō,` → `labōriōsō;`

1012. **129:1** (punct) edge: brackets round the aside → commas (flag paren); 129:2 begins its own sentence
    **Apply:** `Ps.129.1` la: `(dīcat Isrāēlīta.)` → `dīcat Isrāēlīta.`

1013. **130:6** (punct) edge: no comma inside the ā … ad phrase
    **Apply:** `Ps.130.6` la: `custōdiīs,` → `custōdiīs`

1014. **133:1** (punct) high: 2.4 no comma before -que, none before the subject infinitive; edge: 2.1 ! after Ō quam (how!)
    **Apply:** `Ps.133.1` la: `suāve,` → `suāve`
    **Apply:** `Ps.133.1` la: `est,` → `est`
    **Apply:** `Ps.133.1` la: `simul.` → `simul!`

1015. **139:4** (slip,punct) S (edge, macron): mea lingua cannot be the subject (tū is); the agent/instrument of prōlātam needs meā linguā (Hebrew 'on my tongue'); phase 2 settled it as a homograph without comment (ps1-151-ch139.md item 4). 2.4 vocative Jōva marked off both sides
    **Apply:** `Ps.139.4` la: `mea lingua` → `meā linguā`
    **Apply:** `Ps.139.4` la: `tū` → `tū,`

1016. **139:9** (punct) 2.2 colon before the apodosis of a paratactic condition (etiam illīc …) → , (edge: ; also possible)
    **Apply:** `Ps.139.9` la: `marī:` → `marī,`

1017. **139:17** (punct) 2.5 capital after Vah! (the interjection stands as a sentence); 2.4 vocative Deus marked off; edge: Quārum capitalized as a connecting relative opening a new sentence after !
    **Apply:** `Ps.139.17` la: `quantī` → `Quantī`
    **Apply:** `Ps.139.17` la: `ratiōnēs` → `ratiōnēs,`
    **Apply:** `Ps.139.17` la: `quārum` → `Quārum`

1018. **139:19** (punct) 2.1 the wish Ō sī … exclaims: ! and a capital; the colon led into nothing (the address turns to the men). Edge: ; also possible
    **Apply:** `Ps.139.19` la: `Deus:` → `Deus!`
    **Apply:** `Ps.139.19` la: `facessite` → `Facessite`

1019. **141:4** (punct) 2.2 colon leading into nothing → ; (edge: nēve may continue the ut clause, then ,)
    **Apply:** `Ps.141.4` la: `maleficīs:` → `maleficīs;`

1020. **143:7** (punct) 2.2 colon → ; (high); edge: comma before the relative quī after quālēs (2.4 relative marked off; quālēs quī may be read as one phrase)
    **Apply:** `Ps.143.7` la: `dēficientem:` → `dēficientem;`
    **Apply:** `Ps.143.7` la: `quālēs` → `quālēs,`

1021. **148:0** (punct) edge: comma after Hallēlūia as in the same title at 146:0 (1738 prints it at 146, not at 148)
    **Apply:** `Ps.148.0` la: `Hallēlūia` → `Hallēlūia,`

1022. **148:12** (punct) edge: 11–12's nominatives are the subject of 13's conlaudent; colon between subject and verb dropped (no comma)
    **Apply:** `Ps.148.12` la: `juvenēs:` → `juvenēs`
