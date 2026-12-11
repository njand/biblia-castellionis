# 2Cor: the final audit's changes

Built by `python -m pipeline audit 2Cor --proposals` from the readers' verses (`data/review/audit/2Cor/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **5:18** (note) TR-only Ἰησοῦ bracketed (decision 52)
    **Apply:** `2Cor.5.18` la: `Jēsum` → `[Jēsum]`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

2. **10:7** (punct,note) no comma before acc.+inf.; colon after sī-clause → comma; final Chrīstī = TR-only Χριστοῦ, bracketed
    **Apply:** `2Cor.10.7` la: `persuāsit,` → `persuāsit`
    **Apply:** `2Cor.10.7` la: `Chrīstī:` → `Chrīstī,`
    **Apply:** `2Cor.10.7` la: `Chrīstī.` → `[Chrīstī].`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

3. **11:31** (note) nostrī, Chrīstī = TR-only ἡμῶν, Χριστοῦ, bracketed
    **Apply:** `2Cor.11.31` la: `nostrī` → `[nostrī]`
    **Apply:** `2Cor.11.31` la: `Chrīstī,` → `[Chrīstī],`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

4. **12:9** (punct,note) colon before nam → ;; second mea = TR-only μου (NRSVue fn 'my power'), bracketed
    **Apply:** `2Cor.12.9` la: `grātia:` → `grātia;`
    **Apply:** `2Cor.12.9` la: `mea fortitūdō` → `[mea] fortitūdō`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

5. **13:2** (punct,note) no comma in et … et; no comma before acc.+inf.; scrībō = TR-only γράφω, bracketed; final ; → comma (13.3 quandoquidem depends)
    **Apply:** `2Cor.13.2` la: `prædīxī,` → `prædīxī`
    **Apply:** `2Cor.13.2` la: `scrībō,` → `[scrībō],`
    **Apply:** `2Cor.13.2` la: `omnibus,` → `omnibus`
    **Apply:** `2Cor.13.2` la: `parsūrum;` → `parsūrum,`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

6. **1:2** (punct) no comma before et joining two nouns under one ā
    **Apply:** `2Cor.1.2` la: `nostrō,` → `nostrō`

7. **1:3** (punct) no comma before et inside the one apposition
    **Apply:** `2Cor.1.3` la: `Pater,` → `Pater`

8. **1:6** (punct) colon between sīve … sīve clauses → ;; verse-final colon → . (7 Ac firmam … begins a sentence)
    **Apply:** `2Cor.1.6` la: `patimur:` → `patimur;`
    **Apply:** `2Cor.1.6` la: `salūte:` → `salūte.`

9. **1:8** (punct) no comma before et joining two ablatives sharing pressī fuerīmus
    **Apply:** `2Cor.1.8` la: `adflīctiōne,` → `adflīctiōne`

10. **1:10** (punct) no comma in an et … et … pair
    **Apply:** `2Cor.1.10` la: `dēfenderit,` → `dēfenderit`

11. **1:16** (punct) Et → et: the infinitives continue 15's sentence
    **Apply:** `2Cor.1.16` la: `Et` → `et`

12. **1:17** (punct) colon before et joining the two quoted words → none
    **Apply:** `2Cor.1.17` la: `etiam”:` → `etiam”`

13. **1:18** (punct) no comma before et joining words that share fuit
    **Apply:** `2Cor.1.18` la: `“etiam,”` → `“etiam”`

14. **1:19** (punct) no commas in the et … et list nor before et joining the quoted words; colon before sed → ,
    **Apply:** `2Cor.1.19` la: `mē,` → `mē`
    **Apply:** `2Cor.1.19` la: `Silvānum,` → `Silvānum`
    **Apply:** `2Cor.1.19` la: `“etiam,”` → `“etiam”`
    **Apply:** `2Cor.1.19` la: `“nōn”:` → `“nōn,”`

15. **1:22** (punct) relative clause marked off after is; Castellio's comma between the two verbs kept
    **Apply:** `2Cor.1.22` la: `is` → `is,`

16. **1:24** (punct) colon before a nam clause → ;
    **Apply:** `2Cor.1.24` la: `gaudiō:` → `gaudiō;`

17. **2:1** (punct) no comma before the infinitive
    **Apply:** `2Cor.2.1` la: `dēcrēvī,` → `dēcrēvī`

18. **2:3** (punct) colon before the participle phrase → ,; no comma before the accusative and infinitive
    **Apply:** `2Cor.2.3` la: `dēbeō:` → `dēbeō,`
    **Apply:** `2Cor.2.3` la: `omnibus,` → `omnibus`

19. **2:4** (punct) colon before sed → ,
    **Apply:** `2Cor.2.4` la: `dolērētis:` → `dolērētis,`

20. **2:12** (punct) verse-final colon after the cum clause → , (13 is its main clause)
    **Apply:** `2Cor.2.12` la: `jānua:` → `jānua,`

21. **2:13** (punct) Nūllam → nūllam: main clause of 12's cum clause
    **Apply:** `2Cor.2.13` la: `Nūllam` → `nūllam`

22. **2:15** (punct) verse-final colon → . (16 Quōrum begins a sentence)
    **Apply:** `2Cor.2.15` la: `pereunt:` → `pereunt.`

23. **2:17** (punct) colon before sed → ,
    **Apply:** `2Cor.2.17` la: `caupōnantur:` → `caupōnantur,`

24. **3:2** (punct) verse-final colon → . (3 Estque begins a sentence)
    **Apply:** `2Cor.3.2` la: `hominibus:` → `hominibus.`

25. **3:3** (punct) no comma before the accusative and infinitive
    **Apply:** `2Cor.3.3` la: `perspicuum,` → `perspicuum`

26. **3:4** (punct) verse-final colon → . (5 Nōn quia begins a sentence)
    **Apply:** `2Cor.3.4` la: `Chrīstum:` → `Chrīstum.`

27. **3:5** (punct) colon before sed → ,
    **Apply:** `2Cor.3.5` la: `cōgitēmus:` → `cōgitēmus,`

28. **3:6** (punct) colon before a nam clause → ;
    **Apply:** `2Cor.3.6` la: `spīritūs:` → `spīritūs;`

29. **3:7** (punct) verse-final colon after the sī clause → , (8 is its main clause)
    **Apply:** `2Cor.3.7` la: `peritūrum:` → `peritūrum,`

30. **3:8** (punct) Nōnne → nōnne: main clause of 7's sī clause
    **Apply:** `2Cor.3.8` la: `Nōnne` → `nōnne`

31. **3:11** (punct) colon between protasis and apodosis → ,
    **Apply:** `2Cor.3.11` la: `est:` → `est,`

32. **3:13** (punct) Nōn → nōn: continues 12's sentence
    **Apply:** `2Cor.3.13` la: `Nōn` → `nōn`

33. **3:17** (punct) colon between two joined main clauses → ;
    **Apply:** `2Cor.3.17` la: `est:` → `est;`

34. **3:18** (punct) participle phrase marked off both sides
    **Apply:** `2Cor.3.18` la: `omnēs` → `omnēs,`

35. **4:3** (punct) verse-final colon → . (4 Quōrum begins a sentence)
    **Apply:** `2Cor.4.3` la: `pereuntibus:` → `pereuntibus.`

36. **4:5** (punct) colon between contrasted clauses → ;
    **Apply:** `2Cor.4.5` la: `Dominum:` → `Dominum;`

37. **4:7** (punct) colon before the ut clause → ,
    **Apply:** `2Cor.4.7` la: `vāsīs:` → `vāsīs,`

38. **4:8** (punct) list items with commas of their own: colons → ;
    **Apply:** `2Cor.4.8` la: `opprimimur:` → `opprimimur;`
    **Apply:** `2Cor.4.8` la: `exæstuāmus:` → `exæstuāmus;`

39. **4:10** (punct) Semper → semper: participle phrase without a verb continues 8–9
    **Apply:** `2Cor.4.10` la: `Semper` → `semper`

40. **4:13** (punct) colon after the quotation → , (closes the ut clause before the main clause)
    **Apply:** `2Cor.4.13` la: `sum”\qt*:` → `sum”\qt*,`

41. **4:16** (punct) etiamsī clause marked off both sides
    **Apply:** `2Cor.4.16` la: `quīn` → `quīn,`

42. **4:17** (punct) no comma before -que joining words that share pariat
    **Apply:** `2Cor.4.17` la: `sempiternam,` → `sempiternam`

43. **4:18** (punct) colon between contrasted clauses → ;
    **Apply:** `2Cor.4.18` la: `sunt:` → `sunt;`

44. **5:5** (punct) 2.4 relative clause marked off (is, quī)
    **Apply:** `2Cor.5.5` la: `is` → `is,`

45. **5:11** (punct) no comma before the acc. + inf. (twice); colon → ; (corrective quamquam, no explanation)
    **Apply:** `2Cor.5.11` la: `igitur,` → `igitur`
    **Apply:** `2Cor.5.11` la: `sumus:` → `sumus;`
    **Apply:** `2Cor.5.11` la: `spērō,` → `spērō`

46. **5:17** (punct) verse-final colon → . (v18 Omnia autem begins a sentence)
    **Apply:** `2Cor.5.17` la: `[omnia]:` → `[omnia].`

47. **6:1** (punct) detached apposition ad hanc rem adjūtōrēs marked off (no comma between subject and verb otherwise)
    **Apply:** `2Cor.6.1` la: `vērō` → `vērō,`

48. **6:3** (punct) verse-final colon → . (v4 Sed begins a sentence)
    **Apply:** `2Cor.6.3` la: `ministerium:` → `ministerium.`

49. **6:10** (punct) colons → ; between list items; quasi lowercase (the list runs on from v9)
    **Apply:** `2Cor.6.10` la: `Quasi` → `quasi`
    **Apply:** `2Cor.6.10` la: `gaudentēs:` → `gaudentēs;`
    **Apply:** `2Cor.6.10` la: `locuplētēmus:` → `locuplētēmus;`

50. **6:11** (punct) colon → ; (two parallel clauses, no explanation)
    **Apply:** `2Cor.6.11` la: `Corinthiī:` → `Corinthiī;`

51. **6:14** (punct) flag after ?: a new question, not an alternative (no aut; TR lacks ἢ) → capital Quæ
    **Apply:** `2Cor.6.14` la: `quæ` → `Quæ`

52. **6:17** (punct) colon → ; (consequence, no explanation)
    **Apply:** `2Cor.6.17` la: `tangite:\qt*` → `tangite;\qt*`

53. **7:1** (punct) vocative cārissimī marked off (closes the participle phrase too)
    **Apply:** `2Cor.7.1` la: `prōmissa` → `prōmissa,`

54. **7:3** (punct) no comma before the acc. + inf.; none in vel … vel
    **Apply:** `2Cor.7.3` la: `dīxerim,` → `dīxerim`
    **Apply:** `2Cor.7.3` la: `moriendum,` → `moriendum`

55. **7:4** (punct) colons → ; (parallel main clauses, no explanation)
    **Apply:** `2Cor.7.4` la: `est:` → `est;`
    **Apply:** `2Cor.7.4` la: `glōriātiō:` → `glōriātiō;`
    **Apply:** `2Cor.7.4` la: `cōnsōlātiōnis:` → `cōnsōlātiōnis;`

56. **7:5** (punct) verse-final colon → , : the cum clauses' main clause is v6 (tamen … cōnsōlātus est)
    **Apply:** `2Cor.7.5` la: `timōribus:` → `timōribus,`

57. **7:6** (punct) tamen lowercase: main clause of v5's cum clause
    **Apply:** `2Cor.7.6` la: `Tamen` → `tamen`

58. **7:7** (punct) verse-final colon → . (v8 Adeō, ut … begins a sentence)
    **Apply:** `2Cor.7.7` la: `sim:` → `sim.`

59. **7:12** (punct) colon → , before sed (no explanation)
    **Apply:** `2Cor.7.12` la: `est:` → `est,`

60. **7:13** (punct) colon → ; before sed (contrast, no explanation)
    **Apply:** `2Cor.7.13` la: `sumus:` → `sumus;`

61. **7:14** (punct) colon → ; (quīn, contrast)
    **Apply:** `2Cor.7.14` la: `puduit:` → `puduit;`

62. **7:16** (punct) no comma before the acc. + inf.
    **Apply:** `2Cor.7.16` la: `Gaudeō,` → `Gaudeō`

63. **8:2** (punct) no comma before -que joining two subjects of effēcit
    **Apply:** `2Cor.8.2` la: `alacritās,` → `alacritās`

64. **8:5** (punct) colon → ; (quīn, contrast, no explanation)
    **Apply:** `2Cor.8.5` la: `spērāverāmus:` → `spērāverāmus;`

65. **8:8** (punct) colon → , before sed (no explanation)
    **Apply:** `2Cor.8.8` la: `dīcō:` → `dīcō,`

66. **8:11** (punct) colon → , before the dependent ut clause
    **Apply:** `2Cor.8.11` la: `absolvite:` → `absolvite,`

67. **8:13** (punct) verse-final colon → , : v14 sed … subvenīrī completes the sentence under oportet
    **Apply:** `2Cor.8.13` la: `oportet:` → `oportet,`

68. **8:18** (punct) præterquam quod clause marked off both sides
    **Apply:** `2Cor.8.18` la: `quī` → `quī,`

69. **8:23** (punct) no comma before et joining words that share est; colon → ; between the parallel sīve clauses
    **Apply:** `2Cor.8.23` la: `est,` → `est`
    **Apply:** `2Cor.8.23` la: `collēga:` → `collēga;`

70. **8:24** (punct) no comma in the et … et list, nor before et joining two adverbials of datōte
    **Apply:** `2Cor.8.24` la: `vestrī,` → `vestrī`
    **Apply:** `2Cor.8.24` la: `eōs,` → `eōs`

71. **9:2** (punct) colon → ; (no explanation or list follows)
    **Apply:** `2Cor.9.2` la: `esse:` → `esse;`

72. **9:3** (punct) colon before second ut-clause → comma; verse-final colon → comma (9.4 nē-clause depends on it)
    **Apply:** `2Cor.9.3` la: `parte:` → `parte,`
    **Apply:** `2Cor.9.3` la: `parātī:` → `parātī,`

73. **9:6** (punct) colon between parallel clauses → ;; verse-final colon → . (9.7 can begin a sentence)
    **Apply:** `2Cor.9.6` la: `metet: et` → `metet; et`
    **Apply:** `2Cor.9.6` la: `largē etiam metet:` → `largē etiam metet.`

74. **9:7** (punct) no comma before aut joining words; colon before enim-clause → ;
    **Apply:** `2Cor.9.7` la: `ægrē,` → `ægrē`
    **Apply:** `2Cor.9.7` la: `invītus:` → `invītus;`

75. **9:8** (punct) verse-final colon → comma: 9.9 quemadmodum-clause depends on it
    **Apply:** `2Cor.9.8` la: `facta:` → `facta,`

76. **9:9** (punct) Quemadmodum → quemadmodum (subordinate, continues 9.8)
    **Apply:** `2Cor.9.9` la: `Quemadmodum` → `quemadmodum`

77. **9:13** (punct) no comma before et joining objects of ob; verse-final colon → comma (tum … tum continues)
    **Apply:** `2Cor.9.13` la: `obœdientiam,` → `obœdientiam`
    **Apply:** `2Cor.9.13` la: `largitātem:` → `largitātem,`

78. **9:14** (punct) Tum → tum (second member of tum … tum); comma between phrase and verb inside relative clause off
    **Apply:** `2Cor.9.14` la: `Tum` → `tum`
    **Apply:** `2Cor.9.14` la: `favōrem,` → `favōrem`

79. **10:4** (punct) verse-final colon → . (10.5 Quibus armīs can begin a sentence)
    **Apply:** `2Cor.10.4` la: `dēmōlītiōnem:` → `dēmōlītiōnem.`

80. **10:5** (punct) no comma before et joining two objects of dēturbāmus; verse-final colon → . (10.6 Et … can begin a sentence)
    **Apply:** `2Cor.10.5` la: `dēturbāmus,` → `dēturbāmus`
    **Apply:** `2Cor.10.5` la: `cōgimus:` → `cōgimus.`

81. **10:14** (punct) colon before nam → ;; verse-final colon → comma (10.15 participle continues)
    **Apply:** `2Cor.10.14` la: `extendimus:` → `extendimus;`
    **Apply:** `2Cor.10.14` la: `labōribus:` → `labōribus,`

82. **10:15** (punct) Spem → spem (continues 10.14); no comma before infinitive fore
    **Apply:** `2Cor.10.15` la: `Spem habentēs,` → `spem habentēs`

83. **10:16** (punct) colon before gerund phrase → comma
    **Apply:** `2Cor.10.16` la: `euangelium:` → `euangelium,`

84. **11:1** (punct) colon → ;; verse-final colon → . (11.2 Vōbīs enim begins a sentence)
    **Apply:** `2Cor.11.1` la: `ferrētis:` → `ferrētis;`
    **Apply:** `2Cor.11.1` la: `mē:` → `mē.`

85. **11:6** (punct) colon → ;
    **Apply:** `2Cor.11.6` la: `scientiā:` → `scientiā;`

86. **11:8** (punct) verse-final colon → . (11.9 Et præsēns begins a sentence)
    **Apply:** `2Cor.11.8` la: `stīpendiō:` → `stīpendiō.`

87. **11:9** (punct) no comma in et … et lists (twice); colon before itaque → ;
    **Apply:** `2Cor.11.9` la: `vōs,` → `vōs`
    **Apply:** `2Cor.11.9` la: `vēnerant:` → `vēnerant;`
    **Apply:** `2Cor.11.9` la: `cāvī,` → `cāvī`

88. **11:15** (punct) colon → ;
    **Apply:** `2Cor.11.15` la: `videantur:` → `videantur;`

89. **11:18** (punct) verse-final colon → comma: 11.19 quoniam-clause depends on it
    **Apply:** `2Cor.11.18` la: `jactābō:` → `jactābō,`

90. **11:19** (punct) Quoniam → quoniam (subordinate to 11.18)
    **Apply:** `2Cor.11.19` la: `Quoniam` → `quoniam`

91. **11:21** (punct) comma closing the sī/relative clause before the main verb ausim
    **Apply:** `2Cor.11.21` la: `dīcam)` → `dīcam),`

92. **11:22** (punct) colons between parallel clauses → ;; verse-final colon → .
    **Apply:** `2Cor.11.22` la: `ego: Isrāēlītæ` → `ego; Isrāēlītæ`
    **Apply:** `2Cor.11.22` la: `ego: Abrāhāmī prōgeniēs sunt, et ego:` → `ego; Abrāhāmī prōgeniēs sunt, et ego.`

93. **11:23** (punct) comma between main clauses with own subjects; colon inside the list → comma
    **Apply:** `2Cor.11.23` la: `dīcam)` → `dīcam),`
    **Apply:** `2Cor.11.23` la: `plūs:` → `plūs,`

94. **11:26** (punct) verse-final colon → . (11.27 can begin a sentence)
    **Apply:** `2Cor.11.26` la: `frātribus:` → `frātribus.`

95. **11:27** (punct) verse-final colon → .
    **Apply:** `2Cor.11.27` la: `nūditāte:` → `nūditāte.`

96. **11:29** (punct) capital after ? (a new question, not an alternative)
    **Apply:** `2Cor.11.29` la: `quis` → `Quis`

97. **11:33** (punct) colon → ;
    **Apply:** `2Cor.11.33` la: `mūrum:` → `mūrum;`

98. **12:1** (punct) colon before enim-clause → ;
    **Apply:** `2Cor.12.1` la: `expedit:` → `expedit;`

99. **12:2** (punct) no comma before an
    **Apply:** `2Cor.12.2` la: `corpore,` → `corpore`

100. **12:3** (punct) no comma before acc.+inf.; no comma before an
    **Apply:** `2Cor.12.3` la: `sciō, eum` → `sciō eum`
    **Apply:** `2Cor.12.3` la: `corpore,` → `corpore`

101. **12:6** (punct) no comma before comparative quam
    **Apply:** `2Cor.12.6` la: `suprā,` → `suprā`

102. **12:8** (punct) colon before sed → ;
    **Apply:** `2Cor.12.8` la: `facesseret:` → `facesseret;`

103. **12:12** (punct) no comma before et/ac joining words
    **Apply:** `2Cor.12.12` la: `prōdigiīs,` → `prōdigiīs`
    **Apply:** `2Cor.12.12` la: `mīrāculīs,` → `mīrāculīs`

104. **12:18** (punct) colon before a direct question → ., Numquid
    **Apply:** `2Cor.12.18` la: `frātrem: numquid` → `frātrem. Numquid`

105. **12:19** (punct) no comma before acc.+inf.
    **Apply:** `2Cor.12.19` la: `putātis,` → `putātis`

106. **12:21** (punct) Nē → nē (third clause dependent on vereor, 12.20)
    **Apply:** `2Cor.12.21` la: `Nē` → `nē`

107. **13:3** (punct) colon before relative clause → comma
    **Apply:** `2Cor.13.3` la: `Chrīstī:` → `Chrīstī,`

108. **13:7** (punct) colon before dependent ut-clauses → comma
    **Apply:** `2Cor.13.7` la: `faciātis:` → `faciātis,`

## Edge cases, for Nathan

**Decision:** accept 125, 126, 127, 128, 143, 144 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

109. **1:13** (punct) edge: no comma before comparative quam after alia; colon → ;; ut spērō marked off
    **Apply:** `2Cor.1.13` la: `scrībimus,` → `scrībimus`
    **Apply:** `2Cor.1.13` la: `recognōscitis: et` → `recognōscitis; et,`

110. **1:15** (para,punct) edge para: the travel plan begins (NRSVue breaks here); colon → , (16's infinitives depend on volēbam)
    **Apply:** `2Cor.1.15` la: `\v 15` → `\p \v 15`
    **Apply:** `2Cor.1.15` la: `acciperētis:` → `acciperētis,`

111. **1:23** (para,punct) edge para: the reason for not coming (NRSVue breaks here, through 2:4); no comma before the accusative and infinitive; verse-final colon → .
    **Apply:** `2Cor.1.23` la: `\v 23` → `\p \v 23`
    **Apply:** `2Cor.1.23` la: `Deum,` → `Deum`
    **Apply:** `2Cor.1.23` la: `vēnisse:` → `vēnisse.`

112. **2:10** (punct) edge: 11's nē clause depends on fēcī, so . → ,
    **Apply:** `2Cor.2.10` la: `Chrīstī.` → `Chrīstī,`

113. **2:11** (punct) edge: Nē → nē (continues 10); colon before nec enim → ;
    **Apply:** `2Cor.2.11` la: `Nē` → `nē`
    **Apply:** `2Cor.2.11` la: `Satanā:` → `Satanā;`

114. **3:1** (punct) edge: parentheses (ut quīdam) → commas; no comma before vel joining phrases that share epistulīs
    **Apply:** `2Cor.3.1` la: `egēmus (ut quīdam)` → `egēmus, ut quīdam,`
    **Apply:** `2Cor.3.1` la: `vōs,` → `vōs`

115. **3:12** (para,punct) edge para: igitur opens the veil section (NRSVue breaks here); colon → , (13 Nōn ut … completes ūtimur)
    **Apply:** `2Cor.3.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Cor.3.12` la: `ūtimur:` → `ūtimur,`

116. **4:1** (punct) edge: parentheses round the relative clause → commas; participle phrase marked off; verse-final colon → . (2 Quīn begins a sentence)
    **Apply:** `2Cor.4.1` la: `Proptereā` → `Proptereā,`
    **Apply:** `2Cor.4.1` la: `administrātiōnem (quæ` → `administrātiōnem, quæ`
    **Apply:** `2Cor.4.1` la: `clēmentiā)` → `clēmentiā,`
    **Apply:** `2Cor.4.1` la: `dēfetīscimur:` → `dēfetīscimur.`

117. **4:6** (note) edge: SBLGNT lacks Ἰησοῦ (TR has it); bracket as 4:10 [Dominī]
    **Apply:** `2Cor.4.6` la: `Jēsū` → `[Jēsū]`

118. **4:9** (punct) Vexāmur → vexāmur (the list goes on); colon → ;; edge: final colon → , before 10's participle phrase, which belongs to the whole list
    **Apply:** `2Cor.4.9` la: `Vexāmur,` → `vexāmur,`
    **Apply:** `2Cor.4.9` la: `dēserimur:` → `dēserimur;`
    **Apply:** `2Cor.4.9` la: `perīmus:` → `perīmus,`

119. **4:14** (note,punct) edge: SBLGNT lacks κύριον (TR has it; NRSVue footnote) → [Dominum]; no comma before futūrum esse; relative clause marked off after ut
    **Apply:** `2Cor.4.14` la: `scientēs,` → `scientēs`
    **Apply:** `2Cor.4.14` la: `ut quī Dominum` → `ut, quī [Dominum]`

120. **5:6** (punct) no comma before the acc. + inf.; participle phrase marked off; edge: colon → ; (no speech or explanation follows)
    **Apply:** `2Cor.5.6` la: `cōnfīdimus:` → `cōnfīdimus;`
    **Apply:** `2Cor.5.6` la: `sciāmus, nōs` → `sciāmus nōs,`

121. **5:7** (punct) flag paren: the parenthesis stands inside the sentence 6–8, so nam lowercase (edge)
    **Apply:** `2Cor.5.7` la: `(Nam` → `(nam`

122. **5:8** (punct) edge: colon → , (resumed cōnfīdimus, no explanation follows); no comma before et joining infinitives that share māllēmus
    **Apply:** `2Cor.5.8` la: `cōnfīdimus:` → `cōnfīdimus,`
    **Apply:** `2Cor.5.8` la: `abesse,` → `abesse`

123. **5:14** (note,punct) TR-only εἰ bracketed (decision 52, as [omnia] 5:17); edge: verse-final colon → ; since v15 continues the acc. + inf. under jūdicantēs
    **Apply:** `2Cor.5.14` la: `sī` → `[sī]`
    **Apply:** `2Cor.5.14` la: `mortuōs:` → `mortuōs;`

124. **5:15** (punct) edge: lowercase ideōque, the infinitive still depends on jūdicantēs (14); no comma in et … et
    **Apply:** `2Cor.5.15` la: `Ideōque` → `ideōque`
    **Apply:** `2Cor.5.15` la: `est,` → `est`

125. **6:5** (slip) S: in vigiliīs, in jejūniīs moved from v6 (Greek and KJV 6:5 end ἐν ἀγρυπνίαις, ἐν νηστείαις)
    **Apply:** `2Cor.6.5` la: `labōribus,` → `labōribus, in vigiliīs, in jejūniīs,`

126. **6:6** (slip) S: in vigiliīs, in jejūniīs moved to v5 (Greek 6:6 begins ἐν ἁγνότητι)
    **Apply:** `2Cor.6.6` la: `6 in vigiliīs, in jejūniīs,` → `6`

127. **6:8** (slip,punct) S: quasi fallācēs, et tamen vērācēs moved from v9 (Greek and KJV 6:8 end ὡς πλάνοι καὶ ἀληθεῖς); its colon → ; between list items with commas of their own
    **Apply:** `2Cor.6.8` la: `benedicta,` → `benedicta, quasi fallācēs, et tamen vērācēs;`

128. **6:9** (slip,punct) S: first item moved to v8; colons → ; between list items with commas of their own
    **Apply:** `2Cor.6.9` la: `quasi fallācēs, et tamen vērācēs: quasi` → `quasi`
    **Apply:** `2Cor.6.9` la: `nōtī:` → `nōtī;`
    **Apply:** `2Cor.6.9` la: `vīvāmus:` → `vīvāmus;`
    **Apply:** `2Cor.6.9` la: `necēmur:` → `necēmur;`

129. **7:11** (punct) flags after ?: Ecce … quantam exclaims (how great!), not a question: one exclamation, the immō items in commas, ! then capital Quibus (edge: alternatively keep ? and capitalize each Immō)
    **Apply:** `2Cor.7.11` la: `dēfēnsiōnem?` → `dēfēnsiōnem,`
    **Apply:** `2Cor.7.11` la: `indignātiōnem?` → `indignātiōnem,`
    **Apply:** `2Cor.7.11` la: `metum?` → `metum,`
    **Apply:** `2Cor.7.11` la: `dēsīderium?` → `dēsīderium,`
    **Apply:** `2Cor.7.11` la: `studium?` → `studium,`
    **Apply:** `2Cor.7.11` la: `vindictam? quibus` → `vindictam! Quibus`

130. **8:6** (punct) quemadmodum clause marked off both sides; edge: verse-final colon → ; with v7 utque lowercase (its ut-clause hangs on hortātī sumus)
    **Apply:** `2Cor.8.6` la: `ille` → `ille,`
    **Apply:** `2Cor.8.6` la: `beneficium:` → `beneficium;`

131. **8:7** (punct) no commas in the et … et list; edge: utque lowercase (see v6)
    **Apply:** `2Cor.8.7` la: `Utque` → `utque`
    **Apply:** `2Cor.8.7` la: `fidē,` → `fidē`
    **Apply:** `2Cor.8.7` la: `ōrātiōne,` → `ōrātiōne`
    **Apply:** `2Cor.8.7` la: `scientiā,` → `scientiā`
    **Apply:** `2Cor.8.7` la: `studiō,` → `studiō`

132. **8:14** (punct) sed lowercase (one sentence with 13); colon → , before the dependent ut clause; edge: verse-final colon → , as v15 quemadmodum hangs on this sentence
    **Apply:** `2Cor.8.14` la: `Sed` → `sed`
    **Apply:** `2Cor.8.14` la: `subvenīrī:` → `subvenīrī,`
    **Apply:** `2Cor.8.14` la: `æquālitās:` → `æquālitās,`

133. **8:15** (punct) colon → ; between the parallel lines; edge: quemadmodum lowercase (a dependent clause, no main clause of its own)
    **Apply:** `2Cor.8.15` la: `Quemadmodum` → `quemadmodum`
    **Apply:** `2Cor.8.15` la: `habēbat:\qt*` → `habēbat;\qt*`

134. **8:19** (punct) no comma before -que joining two objects of ad; edge: verse-final colon → , : v20–21's participles (caventēs, prōspicientēs, TR προνοούμενοι) hang on Mīsimus (18)
    **Apply:** `2Cor.8.19` la: `glōriam,` → `glōriam`
    **Apply:** `2Cor.8.19` la: `vestram:` → `vestram,`

135. **8:20** (punct) edge: lowercase hoc and final colon → , (participle phrase continuing 18–19)
    **Apply:** `2Cor.8.20` la: `Hoc` → `hoc`
    **Apply:** `2Cor.8.20` la: `carpat:` → `carpat,`

136. **8:21** (punct) edge: lowercase prōspicientēs (participle continuing 18–20)
    **Apply:** `2Cor.8.21` la: `Prōspicientēs,` → `prōspicientēs,`

137. **9:4** (punct,note) Nē → nē (continues 9.3); glōriātiōnis = TR-only τῆς καυχήσεως (NRSVue fn), bracketed (dec. 52); edge: bracket
    **Apply:** `2Cor.9.4` la: `Nē,` → `nē,`
    **Apply:** `2Cor.9.4` la: `glōriātiōnis` → `[glōriātiōnis]`

138. **9:5** (punct) no comma before infinitive hortārī; colon before verbless sīc tamen phrase → comma (edge)
    **Apply:** `2Cor.9.5` la: `putāvī,` → `putāvī`
    **Apply:** `2Cor.9.5` la: `foret:` → `foret,`

139. **10:8** (note) nōbīs = TR-only ἡμῖν, bracketed; edge: a bare pronoun
    **Apply:** `2Cor.10.8` la: `nōbīs` → `[nōbīs]`

140. **10:12** (para,punct) NRSVue breaks here (comparison with rivals begins); no comma before -que joining infinitives; edge: para
    **Apply:** `2Cor.10.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Cor.10.12` la: `mētīrī,` → `mētīrī`

141. **11:4** (punct) no comma before comparative quam (alium … quam); edge: quam introduces a relative clause
    **Apply:** `2Cor.11.4` la: `prædicāret,` → `prædicāret`
    **Apply:** `2Cor.11.4` la: `acciperētis,` → `acciperētis`
    **Apply:** `2Cor.11.4` la: `euangelium,` → `euangelium`

142. **11:10** (punct) comma before acc.+inf.; hoc announces it → colon (edge: or no stop)
    **Apply:** `2Cor.11.10` la: `cōnfirmō,` → `cōnfirmō:`

143. **11:24** (slip,punct) S: ter verberātus, semel lapidātus = Greek/KJV v. 25 (τρὶς ἐραβδίσθην, ἅπαξ ἐλιθάσθην), moved to 25; edge: verse division may be the printing's own
    **Apply:** `2Cor.11.24` la: `sum: ter verberātus, semel lapidātus.` → `sum.`

144. **11:25** (slip,punct) words from 11.24 moved here (Greek v. 25); colons → ; / .
    **Apply:** `2Cor.11.25` la: `Ter` → `Ter verberātus, semel lapidātus; ter`
    **Apply:** `2Cor.11.25` la: `fēcī:` → `fēcī;`
    **Apply:** `2Cor.11.25` la: `ēgī:` → `ēgī.`

145. **11:32** (punct,note) no comma between subject and verb; volēns = TR-only θέλων (NRSVue fn), bracketed; edge: bracket
    **Apply:** `2Cor.11.32` la: `Aretæ,` → `Aretæ`
    **Apply:** `2Cor.11.32` la: `volēns.` → `[volēns].`

146. **12:5** (para,note) no turn: NRSVue runs 12:1–10 as one paragraph; meīs = TR-only μου, bracketed; edge: para and pronoun bracket
    **Apply:** `2Cor.12.5` la: `\p \v 5` → `\v 5`
    **Apply:** `2Cor.12.5` la: `meīs` → `[meīs]`

147. **12:11** (punct,note) quī glōriātus sim = TR-only καυχώμενος, bracketed; colon → ;; edge: bracket
    **Apply:** `2Cor.12.11` la: `quī` → `[quī`
    **Apply:** `2Cor.12.11` la: `sim:` → `sim];`

148. **12:20** (punct) colons between parallel nē-clauses (items with commas of their own) → ;; edge: ; vs , before a dependent clause
    **Apply:** `2Cor.12.20` la: `inveniar:` → `inveniar;`
    **Apply:** `2Cor.12.20` la: `incōnstantiæ:` → `incōnstantiæ;`

149. **13:4** (punct,note) sī = TR-only εἰ, bracketed; colon before sed → ;; edge: bracket
    **Apply:** `2Cor.13.4` la: `sī` → `[sī]`
    **Apply:** `2Cor.13.4` la: `sumus:` → `sumus;`

150. **13:5** (punct) colons → ; and . (direct question begins); ? moved past the nisi-tag instead of a lowercase after ?; edge: ? placement
    **Apply:** `2Cor.13.5` la: `præditī:` → `præditī;`
    **Apply:** `2Cor.13.5` la: `explōrāte: annōn` → `explōrāte. Annōn`
    **Apply:** `2Cor.13.5` la: `Chrīstus?` → `Chrīstus,`
    **Apply:** `2Cor.13.5` la: `estis.` → `estis?`

151. **13:9** (punct) no comma in et … et; hoc announces the acc.+inf. → colon (edge, as 11.10)
    **Apply:** `2Cor.13.9` la: `dēbilēs,` → `dēbilēs`
    **Apply:** `2Cor.13.9` la: `optāmus,` → `optāmus:`

152. **13:14** (para,punct) NRSVue sets the benediction as its own paragraph; no comma in et … et list of subjects; edge: para
    **Apply:** `2Cor.13.14` la: `\v 14` → `\p \v 14`
    **Apply:** `2Cor.13.14` la: `grātia,` → `grātia`
    **Apply:** `2Cor.13.14` la: `amor,` → `amor`
