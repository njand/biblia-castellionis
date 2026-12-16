# Prov: the final audit's changes

Built by `python -m pipeline audit Prov --proposals` from the readers' verses (`data/review/audit/Prov/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **7:22** (slip) S: cœrcētur → coercētur (co-erceō, no œ; 1738 coercetur per the review's Apply; pipeline: coercētur MW; every other occurrence in text/ coerc-)
    **Apply:** `Prov.7.22` la: `cœrcētur` → `coercētur`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **15:19** (form,punct) spelling: *sēpēs* → *sæpēs*, Gaffiot's headword (decision 18; orthography.tsv sepe → saepe, circumsept → circumsaept); with r3's ; between the halves
    **Apply:** `Prov.15.19` la: `sēpēs:` → `sæpēs;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:7** (punct) 2.2 colon between two halves of one saying → ;
    **Apply:** `Prov.1.7` la: `scientiæ:` → `scientiæ;`

4. **1:8** (punct) 2.2 ; before nam (1:9)
    **Apply:** `Prov.1.8` la: `dēsere:` → `dēsere;`

5. **1:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.1.10` la: `obsequere:` → `obsequere;`

6. **1:11** (punct) 2.2 colons between the sinners' clauses → ; (the colon before the speech stays)
    **Apply:** `Prov.1.11` la: `nōs:` → `nōs;`
    **Apply:** `Prov.1.11` la: `sanguinī:` → `sanguinī;`
    **Apply:** `Prov.1.11` la: `causā:` → `causā;`

7. **1:12** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.1.12` la: `humātōs:` → `humātōs;`

8. **1:13** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.1.13` la: `spoliīs:` → `spoliīs;`

9. **1:14** (punct) 2.3 the sī dīcent clause (1:11–14) is closed by a comma before its main clause in 1:15, not a colon
    **Apply:** `Prov.1.14` la: `habēbimus”:` → `habēbimus”,`

10. **1:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.1.15` la: `iter:` → `iter;`

11. **1:20** (punct) 2.2 colon leading into nothing (the speech is announced in 1:21) → ;
    **Apply:** `Prov.1.20` la: `turbās:` → `turbās;`

12. **2:13** (punct) 2.3 colon before the next relative clause (2:14 quī) → comma
    **Apply:** `Prov.2.13` la: `viās:` → `viās,`

13. **2:14** (punct) 2.3 colon before the next relative clause (2:15 quī) → comma
    **Apply:** `Prov.2.14` la: `malā:` → `malā,`

14. **3:1** (punct) 2.2 ; before nam (3:2)
    **Apply:** `Prov.3.1` la: `retinē:` → `retinē;`

15. **3:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.3` la: `dēstituī:` → `dēstituī;`

16. **3:4** (punct) ruling 4B: no comma in a short tum … tum list
    **Apply:** `Prov.3.4` la: `Deum,` → `Deum`

17. **3:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.5` la: `innītere:` → `innītere;`

18. **3:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.7` la: `dēclīnā:` → `dēclīnā;`

19. **3:11** (punct) 2.2 ; before nam (3:12)
    **Apply:** `Prov.3.11` la: `fastīdī:` → `fastīdī;`

20. **3:12** (punct) 2.4 no comma after a conjunction before a nested clause (nam quem)
    **Apply:** `Prov.3.12` la: `nam,` → `nam`

21. **3:13** (punct) 2.2 ; before nam (3:14)
    **Apply:** `Prov.3.13` la: `obtinuit:` → `obtinuit;`

22. **3:14** (punct) 2.4 no comma before comparative quam (no verb follows) nor before aut joining two nouns
    **Apply:** `Prov.3.14` la: `prōventūs,` → `prōventūs`
    **Apply:** `Prov.3.14` la: `argentum,` → `argentum`

23. **3:18** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.18` la: `tenentibus:` → `tenentibus;`

24. **3:23** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.23` la: `impinget:` → `impinget;`

25. **3:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.3.27` la: `facere:` → `facere;`

26. **3:28** (punct) 2.2 ; before an enim clause; note checked and kept
    **Apply:** `Prov.3.28` la: `tē:` → `tē;`

27. **3:31** (punct) 2.2 ; before nam (3:32)
    **Apply:** `Prov.3.31` la: `ēligitō:` → `ēligitō;`

28. **4:3** (punct) 2.4 no comma after a conjunction before a nested clause (Nam cum)
    **Apply:** `Prov.4.3` la: `Nam,` → `Nam`

29. **4:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.4.6` la: `cōnservābit:` → `cōnservābit;`

30. **4:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.4.8` la: `ēvehet:` → `ēvehet;`

31. **4:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.4.9` la: `grātiæ:` → `grātiæ;`

32. **4:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.4.11` la: `trāmitēs:` → `trāmitēs;`

33. **4:12** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.4.12` la: `vestīgia:` → `vestīgia;`

34. **4:13** (punct) 2.2 colon → ;; ; before nam, never a comma
    **Apply:** `Prov.4.13` la: `remittās:` → `remittās;`
    **Apply:** `Prov.4.13` la: `eam,` → `eam;`

35. **4:15** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Prov.4.15` la: `ēvītātō:` → `ēvītātō;`
    **Apply:** `Prov.4.15` la: `trānsītō:` → `trānsītō;`

36. **4:16** (punct) 2.2 colon → ;; verse-final ; before the enim clause of 4:17
    **Apply:** `Prov.4.16` la: `malefēcerint:` → `malefēcerint;`
    **Apply:** `Prov.4.16` la: `dederint:` → `dederint;`

37. **4:23** (punct) 2.2 ; before nam, never a comma
    **Apply:** `Prov.4.23` la: `tuam,` → `tuam;`

38. **4:27** (punct) ruling 4B: no comma in a short nec … nec pair; note checked and kept
    **Apply:** `Prov.4.27` la: `dēflecte,` → `dēflecte`

39. **5:3** (punct) 2.2 colon before sed (5:4) → ;
    **Apply:** `Prov.5.3` la: `molliōrēs:` → `molliōrēs;`

40. **5:4** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Prov.5.4` la: `amārus,` → `amārus`
    **Apply:** `Prov.5.4` la: `acūtus,` → `acūtus`

41. **5:11** (punct) 2.4 no comma before -que joining two nouns inside the ablative absolute
    **Apply:** `Prov.5.11` la: `corpore,` → `corpore`

42. **5:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Prov.5.15` la: `puteō:` → `puteō;`

43. **5:19** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Prov.5.19` la: `cervā,` → `cervā`

44. **5:20** (punct) flag after ?: a new question, capital Cūr (2.5)
    **Apply:** `Prov.5.20` la: `cūr` → `Cūr`

45. **6:3** (punct) 2.4 vocative mī fīlī marked off
    **Apply:** `Prov.6.3` la: `effice` → `effice,`

46. **6:4** (punct) 2.2 verse-final colon leading into no speech or explanation (6:5 another command) → ;
    **Apply:** `Prov.6.4` la: `sopōrem:` → `sopōrem;`

47. **6:7** (punct) 2.4 no serial comma before aut
    **Apply:** `Prov.6.7` la: `præfectum,` → `præfectum`

48. **6:8** (punct) 2.2 colon between clauses → ;
    **Apply:** `Prov.6.8` la: `inlūstris:` → `inlūstris;`

49. **6:9** (punct) 2.4 vocative piger; 2.5 capital after ? (two questions, two interrogatives)
    **Apply:** `Prov.6.9` la: `Quousque piger` → `Quousque, piger,`
    **Apply:** `Prov.6.9` la: `quandō` → `Quandō`

50. **6:28** (punct) 2.5 alternative aut after ? stays lowercase (as Job 6:5)
    **Apply:** `Prov.6.28` la: `Aut` → `aut`

51. **6:35** (punct) 2.2 colon → ;
    **Apply:** `Prov.6.35` la: `ratiōnem:` → `ratiōnem;`

52. **7:3** (punct) 4B et … et with short phrases: no comma
    **Apply:** `Prov.7.3` la: `adligāta,` → `adligāta`

53. **7:11** (punct) 2.2 colon leading into no explanation (7:12 historical infinitive) → ;
    **Apply:** `Prov.7.11` la: `habitārent:` → `habitārent;`

54. **7:13** (punct) 2.4 participle phrase marked off
    **Apply:** `Prov.7.13` la: `hæc` → `hæc,`
    **Apply:** `Prov.7.13` la: `suāviāta` → `suāviāta,`

55. **7:15** (punct) 2.2 colon → ; before itaque
    **Apply:** `Prov.7.15` la: `mātūrāns:` → `mātūrāns;`

56. **7:21** (punct) 2.4 no comma before -que joining two ablatives, none between them and the verb
    **Apply:** `Prov.7.21` la: `cōpiā,` → `cōpiā`
    **Apply:** `Prov.7.21` la: `blandīmentīs,` → `blandīmentīs`

57. **7:23** (punct) 2.4 no comma before an accusative and infinitive
    **Apply:** `Prov.7.23` la: `nesciēns,` → `nesciēns`

58. **8:1** (punct) 2.2 colon leading into no speech (8:2–3 the places, then vōciferātur) → ;
    **Apply:** `Prov.8.1` la: `ēmittit:` → `ēmittit;`

59. **8:3** (punct) 2.2 speech (8:4) with no inquit takes a colon
    **Apply:** `Prov.8.3` la: `vōciferātur.` → `vōciferātur:`

60. **8:6** (punct) 2.2 ; before nam
    **Apply:** `Prov.8.6` la: `Audīte:` → `Audīte;`

61. **8:10** (punct) 2.4 no comma before comparative quam
    **Apply:** `Prov.8.10` la: `scientiam,` → `scientiam`

62. **8:14** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Prov.8.14` la: `ratiō:` → `ratiō;`
    **Apply:** `Prov.8.14` la: `sum:` → `sum;`

63. **8:17** (punct) 2.2 colon → ;
    **Apply:** `Prov.8.17` la: `amō:` → `amō;`

64. **8:31** (punct) 2.2 colon → ;; 2.4 no comma before the infinitive subject
    **Apply:** `Prov.8.31` la: `terræ:` → `terræ;`
    **Apply:** `Prov.8.31` la: `est,` → `est`

65. **8:35** (punct) 2.4 no comma after the conjunction before a nested clause
    **Apply:** `Prov.8.35` la: `Nam,` → `Nam`

66. **8:36** (punct) 2.2 colon → ;
    **Apply:** `Prov.8.36` la: `injūriam:` → `injūriam;`

67. **9:1** (punct) 2.2 verse-final colon leading into no explanation (9:2 the next actions) → ;
    **Apply:** `Prov.9.1` la: `columnīs:` → `columnīs;`

68. **9:3** (punct) 2.4 ablative absolute closed by a comma (none after et)
    **Apply:** `Prov.9.3` la: `suīs` → `suīs,`

69. **9:4** (punct) 2.2 colon → ;; 2.4 vocative āmentēs
    **Apply:** `Prov.9.4` la: `dīvertat:` → `dīvertat;`
    **Apply:** `Prov.9.4` la: `āmentēs` → `āmentēs,`

70. **9:8** (punct) 2.2 colon → ;
    **Apply:** `Prov.9.8` la: `ōderit:` → `ōderit;`

71. **9:9** (punct) 2.2 colon → ;
    **Apply:** `Prov.9.9` la: `magis:` → `magis;`

72. **9:12** (punct) 2.2 colon → ;
    **Apply:** `Prov.9.12` la: `tibi:` → `tibi;`

73. **9:18** (punct) 2.4 no comma before an accusative and infinitive
    **Apply:** `Prov.9.18` la: `nescit,` → `nescit`

74. **10:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.1` la: `exhilarat:` → `exhilarat;`

75. **10:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.2` la: `parta:` → `parta;`

76. **10:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.5` la: `industrius:` → `industrius;`

77. **10:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.6` la: `jūstī:` → `jūstī;`

78. **10:7** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.7` la: `est:` → `est;`

79. **10:8** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.8` la: `præcepta:` → `præcepta;`

80. **10:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.9` la: `graditur:` → `graditur;`

81. **10:11** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.11` la: `jūstī:` → `jūstī;`

82. **10:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.12` la: `excitat:` → `excitat;`

83. **10:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.13` la: `sapientia:` → `sapientia;`

84. **10:14** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.14` la: `sciunt:` → `sciunt;`

85. **10:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.15` la: `potentiæ:` → `potentiæ;`

86. **10:17** (punct) 2.2 colon between the two halves of one saying → ;; no comma after sed before the nested relative
    **Apply:** `Prov.10.17` la: `custōdit:` → `custōdit;`
    **Apply:** `Prov.10.17` la: `sed,` → `sed`

87. **10:18** (punct) no comma after et before the nested relative
    **Apply:** `Prov.10.18` la: `et,` → `et`

88. **10:19** (punct) 2.2 colon between the two halves of one saying → ;; no comma after et before the nested relative
    **Apply:** `Prov.10.19` la: `peccātum:` → `peccātum;`
    **Apply:** `Prov.10.19` la: `et, quī` → `et quī`

89. **10:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.20` la: `jūstī:` → `jūstī;`

90. **10:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.21` la: `pāscunt:` → `pāscunt;`

91. **10:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.23` la: `facere:` → `facere;`

92. **10:24** (punct) 2.2 colon between the two halves of one saying → ;; no comma after et before the nested relative
    **Apply:** `Prov.10.24` la: `accidet:` → `accidet;`
    **Apply:** `Prov.10.24` la: `et,` → `et`

93. **10:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.25` la: `impius:` → `impius;`

94. **10:27** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.27` la: `conciliat:` → `conciliat;`

95. **10:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.28` la: `est:` → `est;`

96. **10:30** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.30` la: `commovēbitur:` → `commovēbitur;`

97. **10:31** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.10.31` la: `prōpāgat:` → `prōpāgat;`

98. **11:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.1` la: `Jōva:` → `Jōva;`

99. **11:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.2` la: `dēspectiō:` → `dēspectiō;`

100. **11:3** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.3` la: `integritās:` → `integritās;`

101. **11:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.4` la: `suppliciī:` → `suppliciī;`

102. **11:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.5` la: `dīrigit:` → `dīrigit;`

103. **11:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.6` la: `dēfendit:` → `dēfendit;`

104. **11:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.9` la: `aliōs:` → `aliōs;`

105. **11:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.12` la: `āmēns:` → `āmēns;`

106. **11:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.13` la: `arcānum:` → `arcānum;`

107. **11:14** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.14` la: `populus:` → `populus;`

108. **11:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.15` la: `fidejubet:` → `fidejubet;`

109. **11:17** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.17` la: `benignus:` → `benignus;`

110. **11:18** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.18` la: `fallāx:` → `fallāx;`

111. **11:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.21` la: `malī:` → `malī;`

112. **11:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.23` la: `bonum:` → `bonum;`

113. **11:24** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.24` la: `cōpiōsior:` → `cōpiōsior;`

114. **11:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.25` la: `ūnctior:` → `ūnctior;`

115. **11:26** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.26` la: `exsecrantur:` → `exsecrantur;`

116. **11:27** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.27` la: `favōrem:` → `favōrem;`

117. **11:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.11.28` la: `cadet:` → `cadet;`

118. **12:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.1` la: `amat:` → `amat;`

119. **12:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.2` la: `impetrābit:` → `impetrābit;`

120. **12:3** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.3` la: `impietāte:` → `impietāte;`

121. **12:4** (punct) 2.2 colon between the two halves of one saying → ;; 2.4 no comma between subject pudenda and verb est
    **Apply:** `Prov.12.4` la: `est:` → `est;`
    **Apply:** `Prov.12.4` la: `pudenda,` → `pudenda`

122. **12:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.6` la: `sanguinī:` → `sanguinī;`

123. **12:7** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.7` la: `impiī:` → `impiī;`

124. **12:8** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.8` la: `homō:` → `homō;`

125. **12:10** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.10` la: `suī:` → `suī;`

126. **12:11** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.11` la: `vīctū:` → `vīctū;`

127. **12:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.12` la: `malī:` → `malī;`

128. **12:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.13` la: `malus:` → `malus;`

129. **12:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.15` la: `videntur:` → `videntur;`

130. **12:16** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.16` la: `interim:` → `interim;`

131. **12:17** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.17` la: `indicat:` → `indicat;`

132. **12:18** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.18` la: `cuspidēs:` → `cuspidēs;`

133. **12:19** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.19` la: `est:` → `est;`

134. **12:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.20` la: `malum:` → `malum;`

135. **12:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.21` la: `incommodum:` → `incommodum;`

136. **12:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.23` la: `scit:` → `scit;`

137. **12:24** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.24` la: `imperat:` → `imperat;`

138. **12:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.25` la: `adflīgit:` → `adflīgit;`

139. **12:26** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.26` la: `jūstus:` → `jūstus;`

140. **12:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.12.28` la: `vīta:` → `vīta;`

141. **13:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.1` la: `audit:` → `audit;`

142. **13:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.2` la: `bonō:` → `bonō;`

143. **13:3** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.3` la: `servat:` → `servat;`

144. **13:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.4` la: `appetītus:` → `appetītus;`

145. **13:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.5` la: `jūstus:` → `jūstus;`

146. **13:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.6` la: `tuētur:` → `tuētur;`

147. **13:7** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.7` la: `habeant:` → `habeant;`

148. **13:8** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.8` la: `dīvitiæ:` → `dīvitiæ;`

149. **13:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.9` la: `exhilarat:` → `exhilarat;`

150. **13:10** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.10` la: `dat:` → `dat;`

151. **13:11** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.11` la: `minuentur:` → `minuentur;`

152. **13:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.12` la: `cruciat:` → `cruciat;`

153. **13:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.13` la: `capiet:` → `capiet;`

154. **13:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.15` la: `conciliat:` → `conciliat;`

155. **13:16** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.16` la: `agit:` → `agit;`

156. **13:17** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.17` la: `malum:` → `malum;`

157. **13:18** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.18` la: `dēspicātiō:` → `dēspicātiō;`

158. **13:19** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.19` la: `animum:` → `animum;`

159. **13:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.20` la: `sapiēns:` → `sapiēns;`

160. **13:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.21` la: `malum:` → `malum;`

161. **13:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.23` la: `pauperum:` → `pauperum;`

162. **13:24** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.24` la: `ōdit:` → `ōdit;`

163. **13:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.13.25` la: `comedit:` → `comedit;`

164. **14:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.1` la: `īnstruit:` → `īnstruit;`

165. **14:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.2` la: `metuit:` → `metuit;`

166. **14:3** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.3` la: `superbiæ:` → `superbiæ;`

167. **14:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.5` la: `mentītur:` → `mentītur;`

168. **14:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.6` la: `adipīscitur:` → `adipīscitur;`

169. **14:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.9` la: `loquuntur:` → `loquuntur;`

170. **14:11** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.11` la: `ēvertētur:` → `ēvertētur;`

171. **14:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.15` la: `crēdit:` → `crēdit;`

172. **14:16** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.16` la: `dēclīnat:` → `dēclīnat;`

173. **14:18** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.18` la: `stultitiam:` → `stultitiam;`

174. **14:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.20` la: `pauper:` → `pauper;`

175. **14:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.21` la: `improbus:` → `improbus;`

176. **14:22** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.22` la: `mōliuntur:` → `mōliuntur;`

177. **14:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.23` la: `abundantia:` → `abundantia;`

178. **14:24** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.24` la: `ōrnāmentō:` → `ōrnāmentō;`

179. **14:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.25` la: `testis:` → `testis;`

180. **14:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.28` la: `majestās:` → `majestās;`

181. **14:29** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.29` la: `prūdentiæ:` → `prūdentiæ;`

182. **14:30** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.30` la: `mēns:` → `mēns;`

183. **14:32** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.32` la: `impius:` → `impius;`

184. **14:33** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.33` la: `sapientia:` → `sapientia;`

185. **14:35** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.14.35` la: `sōlers:` → `sōlers;`

186. **15:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.1` la: `compescit:` → `compescit;`

187. **15:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.4` la: `est:` → `est;`

188. **15:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.5` la: `respuit:` → `respuit;`

189. **15:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.6` la: `facultātēs:` → `facultātēs;`

190. **15:10** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.10` la: `dēserit:` → `dēserit;`

191. **15:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.12` la: `castīgātur:` → `castīgātur;`

192. **15:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.13` la: `exhilarat:` → `exhilarat;`

193. **15:14** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.14` la: `studet:` → `studet;`

194. **15:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.15` la: `est:` → `est;`

195. **15:16** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Prov.15.16` la: `metū,` → `metū`

196. **15:18** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.18` la: `excitat:` → `excitat;`

197. **15:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.20` la: `exhilarat:` → `exhilarat;`

198. **15:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.21` la: `est:` → `est;`

199. **15:27** (punct) 2.2 colon between the two halves of one saying → ;; no comma after sed before the nested relative
    **Apply:** `Prov.15.27` la: `avārus:` → `avārus;`
    **Apply:** `Prov.15.27` la: `sed,` → `sed`

200. **15:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.28` la: `sit:` → `sit;`

201. **15:30** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.30` la: `exhilarat:` → `exhilarat;`

202. **15:32** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.15.32` la: `repudiat:` → `repudiat;`

203. **16:1** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.1` la: `compositiō:` → `compositiō;`

204. **16:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.2` la: `videntur:` → `videntur;`

205. **16:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.5` la: `superbōs:` → `superbōs;`

206. **16:6** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.6` la: `impetrātur:` → `impetrātur;`

207. **16:8** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Prov.16.8` la: `tenuitās,` → `tenuitās`

208. **16:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.9` la: `dēlīberat:` → `dēlīberat;`

209. **16:12** (punct) 2.4 no comma between the infinitive subject and its verb; ; before nam
    **Apply:** `Prov.16.12` la: `agere,` → `agere`
    **Apply:** `Prov.16.12` la: `invīsum:` → `invīsum;`

210. **16:16** (punct) 2.4 no comma between the infinitive subjects and their verbs; 2.2 colon → ;
    **Apply:** `Prov.16.16` la: `sapientiam,` → `sapientiam`
    **Apply:** `Prov.16.16` la: `aurum:` → `aurum;`
    **Apply:** `Prov.16.16` la: `habēre,` → `habēre`

211. **16:17** (punct) 2.4 no comma between verb and its infinitive complement; 2.2 colon → ;
    **Apply:** `Prov.16.17` la: `est,` → `est`
    **Apply:** `Prov.16.17` la: `malum:` → `malum;`

212. **16:19** (punct) 2.4 no comma before comparative quam (no finite verb follows)
    **Apply:** `Prov.16.19` la: `modestīs,` → `modestīs`

213. **16:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.20` la: `bonum:` → `bonum;`

214. **16:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.21` la: `prūdēns:` → `prūdēns;`

215. **16:22** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.22` la: `fōns:` → `fōns;`

216. **16:24** (punct) 2.4 4B: no comma in a short et … et list
    **Apply:** `Prov.16.24` la: `dulcis,` → `dulcis`

217. **16:30** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.16.30` la: `comminīscitur:` → `comminīscitur;`

218. **16:32** (punct) 2.4 no comma before comparative quam (no verb); 2.2 colon → ; (the second quam keeps its comma, a clause follows)
    **Apply:** `Prov.16.32` la: `lentus,` → `lentus`
    **Apply:** `Prov.16.32` la: `fortis:` → `fortis;`

219. **17:1** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Prov.17.1` la: `sicca,` → `sicca`

220. **17:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.4` la: `attendit:` → `attendit;`

221. **17:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.5` la: `vituperat:` → `vituperat;`

222. **17:8** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.8` la: `suōrum:` → `suōrum;`

223. **17:9** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.9` la: `quærit:` → `quærit;`

224. **17:10** (punct) 2.4 no comma before comparative quam (verb gapped)
    **Apply:** `Prov.17.10` la: `objūrgātiō,` → `objūrgātiō`

225. **17:12** (punct) 2.4 no comma before comparative quam (verb gapped)
    **Apply:** `Prov.17.12` la: `ursæ,` → `ursæ`

226. **17:14** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.14` la: `sēditiōnis:` → `sēditiōnis;`

227. **17:16** (punct) 2.2 colon between the two halves → ; (note kept at mala, before the full stop)
    **Apply:** `Prov.17.16` la: `ruīnam:` → `ruīnam;`

228. **17:19** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.19` la: `amat:` → `amat;`

229. **17:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.20` la: `bonum:` → `bonum;`

230. **17:22** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.22` la: `habitūdinem:` → `habitūdinem;`

231. **17:24** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.24` la: `sapientia:` → `sapientia;`

232. **17:28** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.17.28` la: `habētur:` → `habētur;`

233. **18:3** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.18.3` la: `contemptus:` → `contemptus;`

234. **18:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.18.4` la: `verba:` → `verba;`

235. **18:15** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.18.15` la: `comparat:` → `comparat;`

236. **18:20** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.18.20` la: `venter:` → `venter;`

237. **18:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.18.23` la: `pauper:` → `pauper;`

238. **18:24** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Prov.18.24` la: `amīcus,` → `amīcus`

239. **19:4** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.4` la: `amīcōs:` → `amīcōs;`

240. **19:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.5` la: `feret:` → `feret;`

241. **19:8** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.8` la: `amat:` → `amat;`

242. **19:9** (punct) 2.2 colon → ;; no comma after et before the nested relative (rule near line 112)
    **Apply:** `Prov.19.9` la: `feret:` → `feret;`
    **Apply:** `Prov.19.9` la: `et,` → `et`

243. **19:12** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.12` la: `indignātiō:` → `indignātiō;`

244. **19:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.13` la: `fīlius:` → `fīlius;`

245. **19:14** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.14` la: `patria:` → `patria;`

246. **19:16** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.16` la: `servat:` → `servat;`

247. **19:19** (punct) 2.2 ; before nam
    **Apply:** `Prov.19.19` la: `faciet:` → `faciet;`

248. **19:21** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.21` la: `cōgitātiōnēs:` → `cōgitātiōnēs;`

249. **19:25** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.19.25` la: `incautō:` → `incautō;`

250. **20:1** (punct) 2.2 colon → ;; no comma after et before the nested relative (rule near line 112)
    **Apply:** `Prov.20.1` la: `tēmētum:` → `tēmētum;`
    **Apply:** `Prov.20.1` la: `et,` → `et`

251. **20:2** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.2` la: `terror:` → `terror;`

252. **20:8** (punct) 2.4 participle phrase marked off both sides (no lone comma between subject and verb)
    **Apply:** `Prov.20.8` la: `Rēx` → `Rēx,`

253. **20:10** (punct) 2.4 4B: no comma in a short et … et list
    **Apply:** `Prov.20.10` la: `pondus,` → `pondus`

254. **20:13** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.13` la: `egēns:` → `egēns;`

255. **20:17** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.17` la: `inīquus:` → `inīquus;`

256. **20:19** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.19` la: `præbet:` → `præbet;`

257. **20:22** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.22` la: `rependere:` → `rependere;`

258. **20:23** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.23` la: `pondera:` → `pondera;`

259. **20:29** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.20.29` la: `sunt:` → `sunt;`

260. **20:30** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Prov.20.30` la: `vībicēs,` → `vībicēs`

261. **21:3** (punct) 2.4 no comma between the infinitive subject and its verb
    **Apply:** `Prov.21.3` la: `facere,` → `facere`

262. **21:4** (punct) 2.4 no comma before -que joining two subjects
    **Apply:** `Prov.21.4` la: `Supercilium,` → `Supercilium`

263. **21:5** (punct) 2.2 colon between the two halves of one saying → ;
    **Apply:** `Prov.21.5` la: `abundantiam:` → `abundantiam;`

264. **21:6** (punct) 2.4 no comma between the infinitive subject and its verb
    **Apply:** `Prov.21.6` la: `mendācī,` → `mendācī`

265. **21:8** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.21.8` la: `est:` → `est;`

266. **21:9** (punct) 2.4 no comma before comparative quam (no finite verb follows)
    **Apply:** `Prov.21.9` la: `dēgere,` → `dēgere`

267. **21:14** (punct) 2.2 colon → comma: the first member is gapped (shares restinguit)
    **Apply:** `Prov.21.14` la: `īram:` → `īram,`

268. **21:15** (punct) 2.4 no comma between the infinitive subject and its verb; 4B et … et
    **Apply:** `Prov.21.15` la: `facere,` → `facere`

269. **21:19** (punct) 2.4 no comma before comparative quam (no finite verb follows)
    **Apply:** `Prov.21.19` la: `dēgere,` → `dēgere`

270. **21:21** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Prov.21.21` la: `līberālitātem,` → `līberālitātem`

271. **21:26** (punct) 2.2 colon before at → ;
    **Apply:** `Prov.21.26` la: `cupidus:` → `cupidus;`

272. **21:28** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.21.28` la: `perībit:` → `perībit;`

273. **21:29** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.21.29` la: `homō:` → `homō;`

274. **22:3** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.22.3` la: `ēvītat:` → `ēvītat;`

275. **22:5** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.22.5` la: `viā:` → `viā;`

276. **22:9** (punct) 2.2 colon before sed (inside the Greek addition) → ;
    **Apply:** `Prov.22.9` la: `dat:` → `dat;`

277. **22:13** (punct) 2.2 speech without inquit takes a colon
    **Apply:** `Prov.22.13` la: `piger,` → `piger:`

278. **22:24** (punct) 2.4 no comma before aut joining two infinitives under one nōlī; verse ends with comma, 22:25 nē-clause depends on it
    **Apply:** `Prov.22.24` la: `īrācundō,` → `īrācundō`
    **Apply:** `Prov.22.24` la: `versārī.` → `versārī,`

279. **22:25** (punct) 2.5 the nē-clause depends on 22:24: lowercase
    **Apply:** `Prov.22.25` la: `Nē` → `nē`

280. **22:27** (punct) 2.4 no comma after the conjunction before the nested sī-clause
    **Apply:** `Prov.22.27` la: `nē,` → `nē`

281. **23:4** (punct) 2.2 colon between two commands → ;
    **Apply:** `Prov.23.4` la: `dītēscere:` → `dītēscere;`

282. **23:9** (punct) 2.2 ; before nam
    **Apply:** `Prov.23.9` la: `loquere:` → `loquere;`

283. **23:12** (punct) 2.4 no comma before et joining phrases under one verb (adhibē)
    **Apply:** `Prov.23.12` la: `disciplīnæ,` → `disciplīnæ`

284. **23:13** (punct) 2.2 verse-final colon; 23:14 goes on with a parallel command → ;
    **Apply:** `Prov.23.13` la: `moriētur:` → `moriētur;`

285. **23:15** (punct) 2.2 verse-final colon before the -que clause of 23:16 → comma
    **Apply:** `Prov.23.15` la: `gaudēbit:` → `gaudēbit,`

286. **23:20** (punct) 2.4 no comma before -que joining nouns under one verb
    **Apply:** `Prov.23.20` la: `pōtōribus,` → `pōtōribus`

287. **23:24** (punct) 2.2 verse-final colon; 23:25 begins a new sentence (jussive) → .
    **Apply:** `Prov.23.24` la: `eō:` → `eō.`

288. **23:25** (punct) 2.5 new sentence after 23:24 full stop
    **Apply:** `Prov.23.25` la: `gaudeat` → `Gaudeat`

289. **23:29** (punct) 2.5 after-? flags: separate questions, each a new sentence → capital
    **Apply:** `Prov.23.29` la: `cui hei?` → `Cui hei?`
    **Apply:** `Prov.23.29` la: `cui jūrgia? cui sollicitūdō?` → `Cui jūrgia? Cui sollicitūdō?`
    **Apply:** `Prov.23.29` la: `cui vulnera` → `Cui vulnera`
    **Apply:** `Prov.23.29` la: `cui oculōrum` → `Cui oculōrum`

290. **23:30** (punct) 2.5 the answer to 23:29 begins a sentence; 2.4 no comma between the prepositional phrase and its verb (in the addition)
    **Apply:** `Prov.23.30` la: `vīnī` → `Vīnī`
    **Apply:** `Prov.23.30` la: `gerentibus,` → `gerentibus`

291. **23:34** (punct) 2.4 no comma after quasi before its clause; none before aut joining two quasi-clauses sharing cubet
    **Apply:** `Prov.23.34` la: `quasi,` → `quasi`
    **Apply:** `Prov.23.34` la: `marī,` → `marī`

292. **24:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Prov.24.12` la: `negēs,` → `negēs`

293. **24:13** (punct) 2.4 the quod-clause marked off both sides
    **Apply:** `Prov.24.13` la: `mel` → `mel,`

294. **24:15** (punct) 2.4 vocative impie marked off
    **Apply:** `Prov.24.15` la: `īnsidiāre impie` → `īnsidiāre, impie,`

295. **24:16** (punct) 2.2 colon before the dependent cum-clause → comma
    **Apply:** `Prov.24.16` la: `resurgit:` → `resurgit,`

296. **24:18** (punct) 2.4 no comma between subject and verb; the participle phrase after nē closed by a comma, not opened
    **Apply:** `Prov.24.18` la: `vidēns Jōva,` → `vidēns, Jōva`

297. **24:19** (punct) 2.4 no comma before aut joining two infinitives under one nōlī
    **Apply:** `Prov.24.19` la: `indignārī,` → `indignārī`

298. **24:20** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.24.20` la: `posteritātem:` → `posteritātem;`

299. **24:21** (punct) 2.2 colon between two commands → ;
    **Apply:** `Prov.24.21` la: `rēgem:` → `rēgem;`

300. **24:22** (punct) 2.2 colon in the addition between two clauses → ;
    **Apply:** `Prov.24.22` la: `carnea:` → `carnea;`

301. **24:23** (punct) 2.4 no comma between the infinitive subject and its predicate
    **Apply:** `Prov.24.23` la: `ratiōnem,` → `ratiōnem`

302. **24:29** (punct) 2.4 no comma before et joining two infinitives under one cōgitā
    **Apply:** `Prov.24.29` la: `referre,` → `referre`

303. **25:2** (punct) 2.2 colon between the two halves → ;
    **Apply:** `Prov.25.2` la: `est:` → `est;`

304. **25:9** (punct) 2.2 verse-final colon before the dependent nē-clause (25:10) → comma
    **Apply:** `Prov.25.9` la: `patefaciās:` → `patefaciās,`

305. **25:12** (punct) 2.4 no comma before aut joining two subjects
    **Apply:** `Prov.25.12` la: `aurea,` → `aurea`

306. **25:19** (punct) 2.4 no comma before et joining two subjects
    **Apply:** `Prov.25.19` la: `vitiātus,` → `vitiātus`

307. **25:21** (punct) 2.2 colon between two parallel conditionals → ;
    **Apply:** `Prov.25.21` la: `cibum:` → `cibum;`

308. **25:24** (punct) 2.4 no comma before comparative quam (no finite verb follows)
    **Apply:** `Prov.25.24` la: `habitāre,` → `habitāre`

309. **26:10** (punct) 2.2 colon between the halves of one saying → ; (vērō)
    **Apply:** `Prov.26.10` la: `omnia:` → `omnia;`

310. **26:12** (punct) 2.4 no comma before comparative quam without a verb
    **Apply:** `Prov.26.12` la: `spēs,` → `spēs`

311. **26:18** (punct) 2.4 participle phrase marked off; quālis … tālis one sentence: ; → , (2.3, not before the correlative clause)
    **Apply:** `Prov.26.18` la: `quī` → `quī,`
    **Apply:** `Prov.26.18` la: `simulāns` → `simulāns,`
    **Apply:** `Prov.26.18` la: `necem;` → `necem,`

312. **26:20** (punct) 2.2 colon → ; (itidem)
    **Apply:** `Prov.26.20` la: `ignis:` → `ignis;`

313. **26:25** (punct) 2.2 colon before nam → ;
    **Apply:** `Prov.26.25` la: `eī:` → `eī;`

314. **26:28** (punct) 2.4 relative clause marked off both sides
    **Apply:** `Prov.26.28` la: `mendāx` → `mendāx,`

315. **27:1** (punct) 2.2 colon before enim → ;
    **Apply:** `Prov.27.1` la: `crāstinum:` → `crāstinum;`

316. **27:2** (punct) 2.2 colon between parallel halves → ;
    **Apply:** `Prov.27.2` la: `ōs:` → `ōs;`

317. **27:3** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.27.3` la: `ponderōsa:` → `ponderōsa;`

318. **27:5** (punct) 2.4 no comma before comparative quam without a verb
    **Apply:** `Prov.27.5` la: `reprehēnsiō,` → `reprehēnsiō`

319. **27:7** (punct) 2.2 colon → ;
    **Apply:** `Prov.27.7` la: `fastīdit:` → `fastīdit;`

320. **27:10** (punct) 2.4 no comma before comparative quam without a verb
    **Apply:** `Prov.27.10` la: `vīcīnus,` → `vīcīnus`

321. **27:12** (punct) 2.2 colon → ;
    **Apply:** `Prov.27.12` la: `ēvādit:` → `ēvādit;`

322. **27:15** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Prov.27.15` la: `perfluēns,` → `perfluēns`

323. **27:18** (punct) 2.2 colon → ;
    **Apply:** `Prov.27.18` la: `frūctū:` → `frūctū;`

324. **27:23** (punct) 2.2 colon between two commands → ;
    **Apply:** `Prov.27.23` la: `faciem:` → `faciem;`

325. **27:27** (punct) 2.4 no comma before et joining two datives of one verb
    **Apply:** `Prov.27.27` la: `lac,` → `lac`

326. **28:3** (punct) 2.4 no comma before et inside the subject
    **Apply:** `Prov.28.3` la: `pauper,` → `pauper`

327. **28:6** (punct) 2.4 no comma before comparative quam without a verb
    **Apply:** `Prov.28.6` la: `gerēns,` → `gerēns`

328. **28:7** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.7` la: `prūdēns:` → `prūdēns;`

329. **28:11** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.28.11` la: `est:` → `est;`

330. **28:12** (punct) 2.4 (5A) no comma after sed before the ablative absolute
    **Apply:** `Prov.28.12` la: `sed,` → `sed`

331. **28:13** (punct) 2.2 colon → ;; 2.4 (5A) no comma after sed before the nested relative
    **Apply:** `Prov.28.13` la: `sospitābitur:` → `sospitābitur;`
    **Apply:** `Prov.28.13` la: `sed,` → `sed`

332. **28:14** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.28.14` la: `pavet:` → `pavet;`

333. **28:15** (punct) 2.4 no comma before aut joining two words; none before the verb
    **Apply:** `Prov.28.15` la: `leō,` → `leō`
    **Apply:** `Prov.28.15` la: `ursus,` → `ursus`

334. **28:18** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.18` la: `servābitur:` → `servābitur;`

335. **28:19** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.19` la: `satiābitur:` → `satiābitur;`

336. **28:20** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.20` la: `opulentiæ:` → `opulentiæ;`

337. **28:25** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.25` la: `excitat:` → `excitat;`

338. **28:26** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.26` la: `est:` → `est;`

339. **28:27** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.27` la: `egēbit:` → `egēbit;`

340. **28:28** (punct) 2.2 colon → ;
    **Apply:** `Prov.28.28` la: `hominēs:` → `hominēs;`

341. **29:2** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.2` la: `populus:` → `populus;`

342. **29:3** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.3` la: `exhilarābit:` → `exhilarābit;`

343. **29:4** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.29.4` la: `stabilit:` → `stabilit;`

344. **29:6** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.6` la: `est:` → `est;`

345. **29:7** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.7` la: `causam:` → `causam;`

346. **29:8** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.8` la: `labefactant:` → `labefactant;`

347. **29:10** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.10` la: `sanguināriī:` → `sanguināriī;`

348. **29:11** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.11` la: `stultus:` → `stultus;`

349. **29:15** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.15` la: `conciliat:` → `conciliat;`

350. **29:16** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.29.16` la: `scelera:` → `scelera;`

351. **29:18** (punct) 2.2 colon → ;
    **Apply:** `Prov.29.18` la: `populus:` → `populus;`

352. **29:20** (punct) 2.4 no comma before comparative quam without a verb (the colon kept: it leads to the verdict)
    **Apply:** `Prov.29.20` la: `spēs,` → `spēs`

353. **29:21** (punct) 2.4 no comma between the subject and its verb
    **Apply:** `Prov.29.21` la: `servus,` → `servus`

354. **29:25** (punct) 2.4 no comma between the infinitive subject and its verb; 2.2 colon → ;
    **Apply:** `Prov.29.25` la: `formīdāre,` → `formīdāre`
    **Apply:** `Prov.29.25` la: `est:` → `est;`

355. **29:26** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.29.26` la: `multī:` → `multī;`

356. **30:8** (punct) 2.4 (4B) no comma in a short neque … neque pair; 2.2 colon → ;
    **Apply:** `Prov.30.8` la: `mihi,` → `mihi`
    **Apply:** `Prov.30.8` la: `dederīs:` → `dederīs;`

357. **30:9** (punct) 2.2 colon between the aut alternatives → ;
    **Apply:** `Prov.30.9` la: `agnōscam:` → `agnōscam;`

358. **30:10** (punct) 2.4 (5A) no comma after nē before the ablative absolute
    **Apply:** `Prov.30.10` la: `nē,` → `nē`

359. **30:19** (punct) 2.2 colons inside the list → commas; no comma before et (2.4)
    **Apply:** `Prov.30.19` la: `āere:` → `āere,`
    **Apply:** `Prov.30.19` la: `saxō:` → `saxō,`
    **Apply:** `Prov.30.19` la: `marī:` → `marī`

360. **30:20** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Prov.30.20` la: `negat,` → `negat`

361. **30:23** (punct) 2.4 no comma before et ending the list
    **Apply:** `Prov.30.23` la: `nuptam,` → `nuptam`

362. **30:30** (punct) 2.3 list item with a comma of its own: colon → ;
    **Apply:** `Prov.30.30` la: `vītat:` → `vītat;`

363. **30:31** (punct) 2.2 colon inside the list → comma; no comma before et
    **Apply:** `Prov.30.31` la: `ēlumbis:` → `ēlumbis,`
    **Apply:** `Prov.30.31` la: `hircus,` → `hircus`

364. **30:33** (punct) 2.2 colons between parallel gapped clauses → ;
    **Apply:** `Prov.30.33` la: `būtȳrum:` → `būtȳrum;`
    **Apply:** `Prov.30.33` la: `sanguinem:` → `sanguinem;`

365. **31:2** (punct) 2.5 capitals after ? (separate questions); 2.4 vocatives marked off as in the first
    **Apply:** `Prov.31.2` la: `quid uterī` → `Quid, uterī`
    **Apply:** `Prov.31.2` la: `quid exoptāte` → `Quid, exoptāte`

366. **31:15** (punct) 2.4 no comma before -que
    **Apply:** `Prov.31.15` la: `cibum,` → `cibum`

367. **31:22** (punct) 2.2 colon → ;
    **Apply:** `Prov.31.22` la: `facit:` → `facit;`

368. **31:28** (punct) 2.2 colon → ; between the clauses; colon before the husband's speech (31:29), which no inquit introduces
    **Apply:** `Prov.31.28` la: `ferant:` → `ferant;`
    **Apply:** `Prov.31.28` la: `laudat.` → `laudat:`

369. **31:29** (punct) 2.2 colon before sed → ;
    **Apply:** `Prov.31.29` la: `fēcērunt:` → `fēcērunt;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

370. **6:25** (para) 2.7 \b removed: inside Castellio's sentence (nēve continues 6:24's ut … caveās); NRSVue no break
    **Apply:** `Prov.6.25` la: `\b \q1 \v 25` → `\q1 \v 25`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

**Recommendation (Claude, 2026-12-16):** accept all 39. They apply the rules settled in Job and the Psalms: a clause that cannot stand alone joined to its sentence (1:3–4's *ad*-phrases, 5:9–10's *nē* clauses, 8:25–26's *cum* clause); one question with one ? where one interrogative governs it (1:22, 5:12–13); a capital after ? for a new sentence (5:21, 30:4, 31:10); ruling 4B in short *et … et* / *nec … nec* pairs, the \q line break kept where the members sit on two lines (10:29, 17:7, 17:25, 17:26, 19:10, 20:12); brackets kept where they hold a speech or commas would blur the sense (6:23, 9:16), made commas elsewhere (23:7); vocatives marked off (8:4–5); Agur's numbered lists after their colon in lowercase, as 30:18, 21, 24 and 29 already stand (30:15–16, 30:25–28).

Words checked and kept (no rows): 1:23 *quæ vōs adflābō* (1573 the same, `prov1-31-draft-fixes.md`); 19:19 *Tardus ad bīlem* (weighed in `prov1-31-edition.md`); 31:8 *pertunduntur*.


371. **1:3** (punct) 2.5 1:2–4 are one string of ad-phrases hanging on 1:1 (the Hebrew's infinitives); full stop → comma so 1:4 is not a verbless sentence (with 1:4)
    **Apply:** `Prov.1.3` la: `probitātem.` → `probitātem,`

372. **1:4** (punct) 2.5 Ad → ad, continuing 1:3's series (with 1:3)
    **Apply:** `Prov.1.4` la: `Ad` → `ad`

373. **1:22** (punct) flag after ?: Quousque governs all three members (one question in the Hebrew and NRSVue); colon and first ? → commas, one ? at the end. Alternative (high by 2.5): keep both ? and capitalize Et
    **Apply:** `Prov.1.22` la: `imperītiam:` → `imperītiam,`
    **Apply:** `Prov.1.22` la: `cupidī?` → `cupidī,`

374. **5:9** (punct) 2.5 the nē clauses run on through 5:10–14 (Hebrew pen … pen); full stop → comma so 5:10 is not a verbless sentence (with 5:10)
    **Apply:** `Prov.5.9` la: `crūdēlibus.` → `crūdēlibus,`

375. **5:10** (punct) 2.5 Nē → nē, continuing 5:9 (with 5:9)
    **Apply:** `Prov.5.10` la: `Nē` → `nē`

376. **5:12** (punct) Cūr governs 5:12–13 (Hebrew: how I hated … and did not listen): ? → comma, the question ends in 5:13 (with 5:13)
    **Apply:** `Prov.5.12` la: `fastīdīvī?` → `fastīdīvī,`

377. **5:13** (punct) colon → comma inside the one question (with 5:12)
    **Apply:** `Prov.5.13` la: `obtemperāvī:` → `obtemperāvī,`

378. **5:21** (punct) 2.5 after 5:20's ? a new sentence takes a capital (Cum). Alternative: 5:20 hæreās? → hæreās, and 5:21 omnēs. → omnēs?, the cum clause inside the question
    **Apply:** `Prov.5.21` la: `cum` → `Cum`

379. **6:11** (punct) 2.4 no comma between the verb (with its comparison ut fōns) and its subject messis tua
    **Apply:** `Prov.6.11` la: `fōns,` → `fōns`

380. **6:22** (punct) 2.2 colon → ; (no explanation); comma moved after 6:23's bracket (with 6:23)
    **Apply:** `Prov.6.22` la: `custōdiant:` → `custōdiant;`
    **Apply:** `Prov.6.22` la: `versāre,` → `versāre`

381. **6:23** (punct) bracket kept (6:24's ut hangs on versāre; commas would blur it); comma out of the bracket after it (with 6:22)
    **Apply:** `Prov.6.23` la: `castīgātiō,)` → `castīgātiō),`

382. **8:4** (punct) 2.4 vocative hominēs (Hebrew vocative); edge: could be read as apposition to vōs
    **Apply:** `Prov.8.4` la: `vōs hominēs` → `vōs, hominēs,`

383. **8:5** (punct) 2.4 vocatives imperītī, stultī marked off; edge: the second (et, stultī,) reads heavily
    **Apply:** `Prov.8.5` la: `Discite imperītī` → `Discite, imperītī,`
    **Apply:** `Prov.8.5` la: `et stultī` → `et, stultī,`

384. **8:13** (punct) 2.2 colon → ; (edge: the second half could be read as explaining malum)
    **Apply:** `Prov.8.13` la: `malum:` → `malum;`

385. **8:25** (punct) 2.5 8:26's cum clause depends on genita fuī: . → , (with 8:26)
    **Apply:** `Prov.8.25` la: `fuī.` → `fuī,`

386. **8:26** (punct) 2.5 Cum → cum, continuing 8:25 (a cum clause is not a sentence) (with 8:25)
    **Apply:** `Prov.8.26` la: `Cum` → `cum`

387. **9:15** (punct) comma moved after 9:16's bracket (with 9:16)
    **Apply:** `Prov.9.15` la: `eunt,` → `eunt`

388. **9:16** (punct) 2.1 ! → . after a jussive (no exclamation; cf. Wisdom's same call 9:4); bracket kept (it holds a whole speech); comma after the bracket (with 9:15)
    **Apply:** `Prov.9.16` la: `hūc!”)` → `hūc.”),`

389. **10:29** (punct) 4B no comma in a short et … et list
    **Apply:** `Prov.10.29` la: `firmāmentō,` → `firmāmentō`

390. **14:8** (punct) 2.4 no comma before the infinitive phrase; the two gapped members (sapientiæ … āctiōnēs / stultitiæ fraudēs) split by one comma
    **Apply:** `Prov.14.8` la: `est,` → `est`
    **Apply:** `Prov.14.8` la: `stultitiæ,` → `stultitiæ`

391. **15:2** (punct) 2.2 colon between the two halves of one saying → ;; 2.4 relative quod scit marked off both sides
    **Apply:** `Prov.15.2` la: `lingua` → `lingua,`
    **Apply:** `Prov.15.2` la: `ūtitur:` → `ūtitur;`

392. **17:7** (punct) 2.4 4B: nec … nec short gapped members, no comma (line break stays); edge as 10:29
    **Apply:** `Prov.17.7` la: `præstābilis,` → `præstābilis`

393. **17:25** (punct) 2.4 4B: et … et short members sharing est, no comma (line break stays)
    **Apply:** `Prov.17.25` la: `molestiæ,` → `molestiæ`

394. **17:26** (punct) 2.4 4B: nec … nec short infinitive phrases sharing convenit, no comma (line break stays)
    **Apply:** `Prov.17.26` la: `premere,` → `premere`

395. **19:10** (punct) 2.4 4B: nec … nec short gapped members, no comma (line break stays)
    **Apply:** `Prov.19.10` la: `dēliciæ,` → `dēliciæ`

396. **20:12** (punct) 2.4 4B: et … et short members, no comma (line break stays)
    **Apply:** `Prov.20.12` la: `audientem,` → `audientem`

397. **22:18** (punct) 2.2/2.3 verse-final colon before the relative quæ (22:19) → comma; edge: connecting relative, ; possible
    **Apply:** `Prov.22.18` la: `composita:` → `composita,`

398. **23:7** (punct) paren flag: brackets round the ut-clause → comma (closed, not opened after nam); edge
    **Apply:** `Prov.23.7` la: `Nam, (ut` → `Nam ut`
    **Apply:** `Prov.23.7` la: `sordēs,)` → `sordēs,`

399. **24:31** (punct) 2.2 verse-final colon; 24:32 can begin a sentence → . (edge: ; possible)
    **Apply:** `Prov.24.31` la: `māceriā:` → `māceriā.`

400. **24:32** (punct) 2.5 new sentence after 24:31; 2.2 colon between the two parallel clauses → ; (edge with 24:31)
    **Apply:** `Prov.24.32` la: `id` → `Id`
    **Apply:** `Prov.24.32` la: `dēmīsī:` → `dēmīsī;`

401. **25:7** (punct) 2.2 speech without inquit takes a colon; the colon before comparative quam (a clause follows) → comma; edge: the colon inside the comparison
    **Apply:** `Prov.25.7` la: `dīcātur,` → `dīcātur:`
    **Apply:** `Prov.25.7` la: `ascende”:` → `ascende,”`

402. **30:4** (punct) 2.5 capitals after ? for separate questions (aut stays lowercase); edge: Sī nōstī as its own sentence
    **Apply:** `Prov.30.4` la: `quis ventum` → `Quis ventum`
    **Apply:** `Prov.30.4` la: `quis aquās` → `Quis aquās`
    **Apply:** `Prov.30.4` la: `quis cōnstituit` → `Quis cōnstituit`
    **Apply:** `Prov.30.4` la: `quod est` → `Quod est`
    **Apply:** `Prov.30.4` la: `sī` → `Sī`

403. **30:15** (punct) 2.2 the list of 30:16 follows: colon, as 30:18, 30:21, 30:24, 30:29 (with 30:16 lowercase orcus)
    **Apply:** `Prov.30.15` la: `satis.` → `satis:`

404. **30:16** (punct) 2.5 the list after 30:15's colon begins lowercase (orcus lowercase as 27:20)
    **Apply:** `Prov.30.16` la: `Orcus,` → `orcus,`

405. **30:25** (punct) 2.3 the list after 30:24's colon: items with commas of their own joined by ;
    **Apply:** `Prov.30.25` la: `comparant.` → `comparant;`

406. **30:26** (punct) 2.3 list item continued: lowercase, ;
    **Apply:** `Prov.30.26` la: `Cunīculī,` → `cunīculī,`
    **Apply:** `Prov.30.26` la: `conlocant.` → `conlocant;`

407. **30:27** (punct) 2.3 list item continued: lowercase, ;
    **Apply:** `Prov.30.27` la: `Lōcustæ,` → `lōcustæ,`
    **Apply:** `Prov.30.27` la: `proficīscuntur.` → `proficīscuntur;`

408. **30:28** (punct) 2.3 last list item: lowercase
    **Apply:** `Prov.30.28` la: `Arānea,` → `arānea,`

409. **31:10** (punct) 2.1 quis inveniat is a direct question: ? and a capital for the connecting relative (edge)
    **Apply:** `Prov.31.10` la: `inveniat:` → `inveniat?`
    **Apply:** `Prov.31.10` la: `cujus` → `Cujus`
