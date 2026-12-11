# Luke: the final audit's changes

Built by `python -m pipeline audit Luke --proposals` from the readers' verses (`data/review/audit/Luke/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **12:15** (slip) S: soft hyphen (U+00AD) inside Deinde removed
    **Apply:** `Luke.12.15` la: `Dein­de` → `Deinde`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:35** (para,form) answer in the running exchange: no break; stray soft hyphen (U+00AD) removed from inumbrābit
    **Apply:** `Luke.1.35` la: `\p \v 35` → `\v 35`
    **Apply:** `Luke.1.35` la: `inum­brābit.` → `inumbrābit.`

3. **1:42** (form) stray soft hyphen (U+00AD) removed from exclāmāvit
    **Apply:** `Luke.1.42` la: `exclā­māvit` → `exclāmāvit`

4. **1:44** (form) stray soft hyphen (U+00AD) removed from salūtātiōnis
    **Apply:** `Luke.1.44` la: `salūtā­tiōnis` → `salūtātiōnis`

5. **1:59** (form) stray soft hyphen (U+00AD) removed from Zacharīam
    **Apply:** `Luke.1.59` la: `Zacha­rīam` → `Zacharīam`

6. **1:60** (form) stray soft hyphen (U+00AD) removed from Jōhannēs
    **Apply:** `Luke.1.60` la: `Jōhan­nēs.”` → `Jōhannēs.”`

7. **2:8** (form) stray soft hyphen (U+00AD) removed from custōdientēs
    **Apply:** `Luke.2.8` la: `custō­dientēs,` → `custōdientēs,`

8. **2:26** (form,punct) genitive Spīritūs (as 2:27); no comma before the acc.+inf.
    **Apply:** `Luke.2.26` la: `Spīritus` → `Spīritūs`
    **Apply:** `Luke.2.26` la: `dictum,` → `dictum`

9. **4:9** (form) jacē is jaceō's imperative; 'throw' is jaciō, jace (Greek βάλε; Matt 4:6 has jace tē)
    **Apply:** `Luke.4.9` la: `jacē` → `jace`

10. **6:40** (form) quoque (also) makes no sense after cum; quōque, ablative of quisque ('it goes well with each one')
    **Apply:** `Luke.6.40` la: `quoque` → `quōque`

11. **12:19** (form) dicam → dīcam (dīcō)
    **Apply:** `Luke.12.19` la: `dicam:` → `dīcam:`

12. **18:24** (form, punct) TR-only περίλυπον γενόμενον bracketed (decision 52; SBLGNT lacks, NRSVue footnote); Ō quam = how! → !
    **Apply:** `Luke.18.24` la: `trīstem factum` → `[trīstem factum]`
    **Apply:** `Luke.18.24` la: `intrābunt?` → `intrābunt!`

13. **19:44** (form punct) S/form: printed habita cura (nominative subject of fuerit), not abl. habitā cūrā; colon → , before quoniam
    **Apply:** `Luke.19.44` la: `relinquent:` → `relinquent,`
    **Apply:** `Luke.19.44` la: `habitā cūrā` → `habita cūra`

14. **21:19** (form punct) S/form: ablative of means (Greek ἐν τῇ ὑπομονῇ), printed Vestra patientia without accents; nominative makes no sense with cōnsulite; comma then drops
    **Apply:** `Luke.21.19` la: `Vestra patientia,` → `Vestrā patientiā`

15. **21:25** (form punct) S/form: lūna → lūnā, ablative after in (Greek σελήνῃ); no comma in the et … et list
    **Apply:** `Luke.21.25` la: `lūna,` → `lūnā`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

16. **6:10** (punct, note) TR alone adds ὑγιὴς ὡς ἡ ἄλλη: bracketed (decision 52); no comma before comparative quam
    **Apply:** `Luke.6.10` la: `tam sāna,` → `[tam sāna`
    **Apply:** `Luke.6.10` la: `altera.` → `altera].`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

17. **11:11** (quote) stray space after the opening “
    **Apply:** `Luke.11.11` la: `“ Quis` → `“Quis`

18. **11:15** (quote, punct) reported speech (accusative and infinitive) unmarked; no comma before it
    **Apply:** `Luke.11.15` la: `dīcēbant, ‘eum` → `dīcēbant eum`
    **Apply:** `Luke.11.15` la: `dæmonia.’` → `dæmonia.`

19. **13:8** (para,quote) the vinedresser's answer in a running exchange: no break (NRSVue none); reopening “ goes
    **Apply:** `Luke.13.8` la: `\p \v 8 “Cui` → `\v 8 Cui`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

20. **1:2** (punct) colon before the main clause of v3 (subordinate quandoquidem/quemadmodum clauses lead into it) → comma
    **Apply:** `Luke.1.2` la: `fuērunt:` → `fuērunt,`

21. **1:7** (punct) colon before a causal subordinate clause → comma
    **Apply:** `Luke.1.7` la: `līberī:` → `līberī,`

22. **1:11** (punct) participle with words of its own marked off
    **Apply:** `Luke.1.11` la: `angelus` → `angelus,`

23. **1:13** (punct) colon between main clauses (no speech, list or explanation) → ;
    **Apply:** `Luke.1.13` la: `precēs:` → `precēs;`

24. **1:15** (punct) no comma in a nec … nec list sharing one verb
    **Apply:** `Luke.1.15` la: `vīnum,` → `vīnum`

25. **1:19** (para,punct) answer in the running exchange: no break; comma before the ut clause
    **Apply:** `Luke.1.19` la: `\p \v 19` → `\v 19`
    **Apply:** `Luke.1.19` la: `sum ut` → `sum, ut`

26. **1:22** (punct) bare participle ēgressus: no comma between subject and verb; no comma before acc.+inf.
    **Apply:** `Luke.1.22` la: `ēgressus,` → `ēgressus`
    **Apply:** `Luke.1.22` la: `intellēxērunt,` → `intellēxērunt`

27. **1:28** (punct) participle phrase marked off; no comma between subject angelus and dīxit
    **Apply:** `Luke.1.28` la: `ingressus angelus,` → `ingressus, angelus`

28. **1:29** (para,punct) exchange 26–38 one paragraph (NRSVue too); comma before the indirect question
    **Apply:** `Luke.1.29` la: `\p \v 29` → `\v 29`
    **Apply:** `Luke.1.29` la: `cōgitābat` → `cōgitābat,`

29. **1:31** (punct) no comma before acc.+inf. nor before -que joining words with one verb; comma before relative quem
    **Apply:** `Luke.1.31` la: `scītō,` → `scītō`
    **Apply:** `Luke.1.31` la: `conceptūram,` → `conceptūram`
    **Apply:** `Luke.1.31` la: `fīlium` → `fīlium,`

30. **1:38** (para,punct) closing answer of the exchange: no break (NRSVue none); two main clauses → ;; comma before the ut (= as) clause
    **Apply:** `Luke.1.38` la: `\p \v 38` → `\v 38`
    **Apply:** `Luke.1.38` la: `servam,` → `servam;`
    **Apply:** `Luke.1.38` la: `ita` → `ita,`

31. **1:45** (punct) relative clause (quæ tibi …) marked off
    **Apply:** `Luke.1.45` la: `īrī` → `īrī,`

32. **1:51** (punct) comma before the relative clause
    **Apply:** `Luke.1.51` la: `eōs` → `eōs,`

33. **1:55** (punct) no comma before et joining two datives with one verb
    **Apply:** `Luke.1.55` la: `Abrāhāmō,` → `Abrāhāmō`

34. **1:58** (punct) indirect question marked off both sides
    **Apply:** `Luke.1.58` la: `audientēs` → `audientēs,`

35. **1:63** (punct) no comma before acc.+inf.
    **Apply:** `Luke.1.63` la: `scrīpsit,` → `scrīpsit`

36. **1:64** (punct) ablative absolutes marked off both sides
    **Apply:** `Luke.1.64` la: `ille` → `ille,`

37. **1:66** (punct) quīcumque clause marked off both sides
    **Apply:** `Luke.1.66` la: `quæ` → `quæ,`

38. **1:67** (punct) detached apposition marked off
    **Apply:** `Luke.1.67` la: `autem` → `autem,`

39. **1:71** (punct) comma before relative quī; ; before the dependent ut clause of v72 → ,
    **Apply:** `Luke.1.71` la: `manū` → `manū,`
    **Apply:** `Luke.1.71` la: `ōdēre;` → `ōdēre,`

40. **1:76** (punct) vocative marked off
    **Apply:** `Luke.1.76` la: `tū puer` → `tū, puer,`

41. **1:78** (punct) comma before relative quā
    **Apply:** `Luke.1.78` la: `misericordiam` → `misericordiam,`

42. **1:79** (punct) relative clause marked off
    **Apply:** `Luke.1.79` la: `iīs` → `iīs,`

43. **2:13** (punct) no comma before et joining two participles of one phrase
    **Apply:** `Luke.2.13` la: `laudantium,` → `laudantium`

44. **2:15** (punct) indirect question marked off
    **Apply:** `Luke.2.15` la: `vīserent` → `vīserent,`

45. **2:16** (para,punct) Itaque continues the scene (NRSVue 15–20 one paragraph): no break; no comma in an et … et list of objects
    **Apply:** `Luke.2.16` la: `\p \v 16` → `\v 16`
    **Apply:** `Luke.2.16` la: `Jōsēphum,` → `Jōsēphum`

46. **2:17** (punct) indirect question marked off
    **Apply:** `Luke.2.17` la: `prædicārunt` → `prædicārunt,`

47. **2:24** (punct) no comma before aut joining two objects
    **Apply:** `Luke.2.24` la: `turturum,` → `turturum`

48. **2:25** (punct) no comma before et joining two predicates of one verb
    **Apply:** `Luke.2.25` la: `erat,` → `erat`

49. **2:33** (punct) no comma between subject and object; relative quæ marked off
    **Apply:** `Luke.2.33` la: `māter, ea` → `māter ea,`

50. **2:34** (punct) participle phrase marked off, no comma between subject Simeōn and verb; relative cui marked off
    **Apply:** `Luke.2.34` la: `precātus Simeōn,` → `precātus, Simeōn`
    **Apply:** `Luke.2.34` la: `fore` → `fore,`

51. **2:36** (punct) participle phrase marked off both sides
    **Apply:** `Luke.2.36` la: `quæ` → `quæ,`

52. **2:38** (punct) no comma before -que joining two infinitives of one verb
    **Apply:** `Luke.2.38` la: `agere,` → `agere`

53. **2:39** (punct) ablative absolute marked off
    **Apply:** `Luke.2.39` la: `illī` → `illī,`
    **Apply:** `Luke.2.39` la: `perāctīs` → `perāctīs,`

54. **2:43** (punct) ablative absolute marked off
    **Apply:** `Luke.2.43` la: `revertentibus` → `revertentibus,`

55. **2:44** (punct) postquam clause marked off both sides
    **Apply:** `Luke.2.44` la: `fēcērunt` → `fēcērunt,`

56. **2:46** (punct) comma before the ut clause after Accidit
    **Apply:** `Luke.2.46` la: `autem` → `autem,`

57. **2:47** (punct) no comma before ac joining two objects
    **Apply:** `Luke.2.47` la: `acūmen,` → `acūmen`

58. **2:48** (punct) ablative absolute marked off (none after Atque)
    **Apply:** `Luke.2.48` la: `vīsō` → `vīsō,`

59. **2:52** (punct) no commas in an et … et … et list
    **Apply:** `Luke.2.52` la: `sapientiā,` → `sapientiā`
    **Apply:** `Luke.2.52` la: `ætāte,` → `ætāte`
    **Apply:** `Luke.2.52` la: `grātiā,` → `grātiā`

60. **3:2** (punct) detached apposition marked off
    **Apply:** `Luke.3.2` la: `Jōhannem` → `Jōhannem,`
    **Apply:** `Luke.3.2` la: `fīlium` → `fīlium,`

61. **3:7** (punct) comma before the ut clause
    **Apply:** `Luke.3.7` la: `proficīscēbantur` → `proficīscēbantur,`

62. **3:8** (punct) colon and capital before the quoted words; no comma before the acc.+inf.
    **Apply:** `Luke.3.8` la: `cōgitāre, ‘patrem` → `cōgitāre: ‘Patrem`
    **Apply:** `Luke.3.8` la: `vōbīs,` → `vōbīs`

63. **3:12** (punct) comma before the ut clause
    **Apply:** `Luke.3.12` la: `pūblicānī` → `pūblicānī,`

64. **3:13** (para,punct) answer in the exchange: no break; no comma before comparative quam
    **Apply:** `Luke.3.13` la: `\p \v 13` → `\v 13`
    **Apply:** `Luke.3.13` la: `“exigite,` → `“exigite`

65. **3:16** (punct) dignus …, quī: comma before the relative clause
    **Apply:** `Luke.3.16` la: `sim` → `sim,`

66. **3:19** (punct) relative clause marked off both sides
    **Apply:** `Luke.3.19` la: `tot` → `tot,`

67. **3:21** (punct) no comma before ac joining two participles of one ablative absolute
    **Apply:** `Luke.3.21` la: `baptīzātō,` → `baptīzātō`

68. **4:1** (punct) adjective phrase marked off both sides (no comma between subject and verb alone)
    **Apply:** `Luke.4.1` la: `vērō` → `vērō,`

69. **4:3** (punct) comma before ut completing jubē
    **Apply:** `Luke.4.3` la: `lapidī` → `lapidī,`

70. **4:4** (punct, para) comma before relative quod; \p off: answer in a running exchange (NRSVue no break)
    **Apply:** `Luke.4.4` la: `\p \v 4` → `\v 4`
    **Apply:** `Luke.4.4` la: `omnī` → `omnī,`

71. **4:6** (punct) no comma before -que joining objects of one verb; relative cuicumque velim marked off
    **Apply:** `Luke.4.6` la: `potestātem,` → `potestātem`
    **Apply:** `Luke.4.6` la: `ut` → `ut,`

72. **4:21** (punct) no comma before accusative and infinitive
    **Apply:** `Luke.4.21` la: `dīcere,` → `dīcere`

73. **4:34** (punct) indirect question quis sīs marked off
    **Apply:** `Luke.4.34` la: `tē` → `tē,`

74. **4:36** (punct) no comma between subject and verb
    **Apply:** `Luke.4.36` la: `omnēs,` → `omnēs`

75. **4:39** (punct) participle phrase marked off both sides
    **Apply:** `Luke.4.39` la: `ille` → `ille,`

76. **4:40** (punct) relative quīcumque clause marked off
    **Apply:** `Luke.4.40` la: `omnēs` → `omnēs,`

77. **4:41** (punct) no comma between subject and verb; none before accusative and infinitive
    **Apply:** `Luke.4.41` la: `ille,` → `ille`
    **Apply:** `Luke.4.41` la: `dīcere,` → `dīcere`

78. **4:42** (punct) no comma between subject and verb; nē-clause marked off
    **Apply:** `Luke.4.42` la: `hominēs,` → `hominēs`
    **Apply:** `Luke.4.42` la: `eumque nē` → `eumque, nē`
    **Apply:** `Luke.4.42` la: `discēderet` → `discēderet,`

79. **4:43** (punct) no comma before accusative and infinitive
    **Apply:** `Luke.4.43` la: `dīxit,` → `dīxit`

80. **5:3** (punct) comma before ut completing monuit
    **Apply:** `Luke.5.3` la: `monuit` → `monuit,`

81. **5:11** (punct) ablative absolute with words of its own marked off both sides
    **Apply:** `Luke.5.11` la: `illī` → `illī,`

82. **5:13** (punct, para) no ! after a command; inquit set off by commas; \p off: answer to the leper (NRSVue no break)
    **Apply:** `Luke.5.13` la: `\p \v 13` → `\v 13`
    **Apply:** `Luke.5.13` la: `inquit; “pūrgātor!”` → `inquit, “pūrgātor.”`

83. **5:14** (punct) nē-clause and relative quod marked off
    **Apply:** `Luke.5.14` la: `præcēpit nē` → `præcēpit, nē`
    **Apply:** `Luke.5.14` la: `lībātō` → `lībātō,`

84. **5:17** (punct) cum-clause marked off; no comma before ac/et joining words that share a verb
    **Apply:** `Luke.5.17` la: `diē` → `diē,`
    **Apply:** `Luke.5.17` la: `Pharisæīs,` → `Pharisæīs`
    **Apply:** `Luke.5.17` la: `vīcīs,` → `vīcīs`

85. **5:19** (punct) indirect question marked off
    **Apply:** `Luke.5.19` la: `invenīrent` → `invenīrent,`

86. **5:23** (punct) no comma before an
    **Apply:** `Luke.5.23` la: `tua,’` → `tua’`

87. **5:33** (punct) comma before ut completing Quī fit
    **Apply:** `Luke.5.33` la: `fit` → `fit,`

88. **6:2** (punct) relative quod marked off
    **Apply:** `Luke.6.2` la: `facitis` → `facitis,`

89. **6:8** (punct) participle phrase marked off both sides
    **Apply:** `Luke.6.8` la: `ille eōrum` → `ille, eōrum`

90. **6:9** (punct) no ? after an indirect question
    **Apply:** `Luke.6.9` la: `perdere?”` → `perdere.”`

91. **6:11** (punct) adjective phrase marked off both sides (no lone comma between subject and verb)
    **Apply:** `Luke.6.11` la: `illī` → `illī,`

92. **6:16** (punct) relative clause marked off
    **Apply:** `Luke.6.16` la: `eum` → `eum,`

93. **6:17** (punct) no commas in an et … et list; ut-clause marked off
    **Apply:** `Luke.6.17` la: `Jūdæā,` → `Jūdæā`
    **Apply:** `Luke.6.17` la: `Hierosolymā,` → `Hierosolymā`
    **Apply:** `Luke.6.17` la: `vēnerant` → `vēnerant,`

94. **6:20** (punct) ablative absolute with words of its own marked off both sides
    **Apply:** `Luke.6.20` la: `ille` → `ille,`

95. **6:23** (punct) no comma before accusative and infinitive
    **Apply:** `Luke.6.23` la: `enim,` → `enim`

96. **6:26** (punct) cum-clause marked off
    **Apply:** `Luke.6.26` la: `vōbīs cum` → `vōbīs, cum`

97. **6:27** (punct) relative clause marked off
    **Apply:** `Luke.6.27` la: `iīs` → `iīs,`

98. **6:28** (punct) relative clauses marked off
    **Apply:** `Luke.6.28` la: `iīs quī` → `iīs, quī`
    **Apply:** `Luke.6.28` la: `ōrāte` → `ōrāte,`

99. **6:31** (punct) ut-clause completing vultis marked off
    **Apply:** `Luke.6.31` la: `vultis` → `vultis,`

100. **6:32** (punct) after-? flag: the cum-clause belongs to the question; ? at its end (as 6:33)
    **Apply:** `Luke.6.32` la: `grātia?` → `grātia,`
    **Apply:** `Luke.6.32` la: `ament.` → `ament?`

101. **6:33** (punct) direct question needs ?; relative clause marked off
    **Apply:** `Luke.6.33` la: `facitis` → `facitis,`
    **Apply:** `Luke.6.33` la: `faciant.` → `faciant?`

102. **6:34** (punct) after-? flag: the cum-clause belongs to the question; ? at its end
    **Apply:** `Luke.6.34` la: `grātia?` → `grātia,`
    **Apply:** `Luke.6.34` la: `recipiant.` → `recipiant?`

103. **6:37** (punct) main clauses with their own subjects, comma as in the two before
    **Apply:** `Luke.6.37` la: `Remittite` → `Remittite,`

104. **6:38** (punct) relative clause marked off
    **Apply:** `Luke.6.38` la: `mēnsūrā` → `mēnsūrā,`

105. **6:42** (punct) ut-clauses completing sine, cernēs and relative quæ marked off
    **Apply:** `Luke.6.42` la: `sine` → `sine,`
    **Apply:** `Luke.6.42` la: `festūcam quæ` → `festūcam, quæ`
    **Apply:** `Luke.6.42` la: `cernēs` → `cernēs,`

106. **6:46** (punct) relative clause marked off
    **Apply:** `Luke.6.46` la: `cum` → `cum,`
    **Apply:** `Luke.6.46` la: `dīcō` → `dīcō,`

107. **6:47** (punct) indirect question marked off
    **Apply:** `Luke.6.47` la: `vōbīs` → `vōbīs,`

108. **6:49** (punct) relative clause marked off
    **Apply:** `Luke.6.49` la: `hominī` → `hominī,`

109. **7:4** (punct) 2.4 comma before the relative after dignus
    **Apply:** `Luke.7.4` la: `est` → `est,`

110. **7:6** (punct) 2.4 comma before the relative after dignus
    **Apply:** `Luke.7.6` la: `dignus` → `dignus,`

111. **7:9** (punct) 2.4 ablative absolute marked off
    **Apply:** `Luke.7.9` la: `audītīs` → `audītīs,`

112. **7:11** (punct) 2.4 comma before ut after Accidit; no comma before et joining two ablatives
    **Apply:** `Luke.7.11` la: `postrīdiē` → `postrīdiē,`
    **Apply:** `Luke.7.11` la: `discipulīs,` → `discipulīs`

113. **7:12** (punct) 2.4 ablative absolute marked off
    **Apply:** `Luke.7.12` la: `viduæ` → `viduæ,`

114. **7:16** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `Luke.7.16` la: `omnēs` → `omnēs,`
    **Apply:** `Luke.7.16` la: `dīcentēs,` → `dīcentēs`

115. **7:20** (punct) 2.4 relative marked off
    **Apply:** `Luke.7.20` la: `es quī` → `es, quī`

116. **7:22** (punct) 2.4 relative clause marked off
    **Apply:** `Luke.7.22` la: `Jōhannī` → `Jōhannī,`

117. **7:23** (punct) 2.4 relative marked off
    **Apply:** `Luke.7.23` la: `est` → `est,`

118. **7:27** (punct) 2.4 relative marked off
    **Apply:** `Luke.7.27` la: `est dē` → `est, dē`

119. **7:28** (punct) no comma inside the subject phrase
    **Apply:** `Luke.7.28` la: `prōgeniē,` → `prōgeniē`

120. **7:30** (punct) no comma between subject and object
    **Apply:** `Luke.7.30` la: `perītī,` → `perītī`

121. **7:34** (punct) colon not before speech/explanation; no comma before -que/et joining words
    **Apply:** `Luke.7.34` la: `bibit:` → `bibit,`
    **Apply:** `Luke.7.34` la: `edācem, vīnōsumque,` → `edācem vīnōsumque`

122. **7:36** (punct) ; before itaque (consequence, new main clause); participle phrase marked off
    **Apply:** `Luke.7.36` la: `epulārētur,` → `epulārētur;`
    **Apply:** `Luke.7.36` la: `ille` → `ille,`
    **Apply:** `Luke.7.36` la: `ingressus` → `ingressus,`

123. **7:44** (punct) 2.4 participle phrase marked off; no comma in et … et
    **Apply:** `Luke.7.44` la: `mihi` → `mihi,`
    **Apply:** `Luke.7.44` la: `rigāvit,` → `rigāvit`

124. **8:1** (punct) no comma before -que joining two participles of vādēbat
    **Apply:** `Luke.8.1` la: `prædicāns,` → `prædicāns`

125. **8:4** (punct) no comma before et joining two ablatives absolute
    **Apply:** `Luke.8.4` la: `multitūdine,` → `multitūdine`

126. **8:5** (punct) no comma before et joining two participles of est
    **Apply:** `Luke.8.5` la: `est,` → `est`

127. **8:12** (punct) 2.4 relative marked off
    **Apply:** `Luke.8.12` la: `sunt` → `sunt,`

128. **8:13** (punct) 2.4 dum clause marked off both sides
    **Apply:** `Luke.8.13` la: `quī` → `quī,`

129. **8:14** (punct) 2.4 ubi and ut clauses marked off
    **Apply:** `Luke.8.14` la: `quī` → `quī,`
    **Apply:** `Luke.8.14` la: `veniunt` → `veniunt,`

130. **8:17** (punct) no comma before et joining two gerundives of sit
    **Apply:** `Luke.8.17` la: `cognōscendum,` → `cognōscendum`

131. **8:18** (punct) 2.4 indirect question and relative marked off; ; between contrasted main clauses
    **Apply:** `Luke.8.18` la: `igitur` → `igitur,`
    **Apply:** `Luke.8.18` la: `dabitur,` → `dabitur;`
    **Apply:** `Luke.8.18` la: `etiam` → `etiam,`

132. **8:19** (punct) 2.4 cum clause marked off
    **Apply:** `Luke.8.19` la: `quī` → `quī,`

133. **8:20** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.8.20` la: `esset,` → `esset`

134. **8:22** (punct) 2.4 ut clause marked off
    **Apply:** `Luke.8.22` la: `jussit` → `jussit,`

135. **8:23** (punct) 2.4 ablative absolute marked off
    **Apply:** `Luke.8.23` la: `iīs` → `iīs,`

136. **8:25** (punct) no comma between subject (with bare participle) and verb
    **Apply:** `Luke.8.25` la: `territī,` → `territī`

137. **8:28** (punct) 2.4 ablative absolute marked off
    **Apply:** `Luke.8.28` la: `Is` → `Is,`

138. **8:29** (punct) 2.4 licet clause marked off both sides
    **Apply:** `Luke.8.29` la: `ut licet` → `ut, licet`

139. **8:31** (punct) 2.4 ut clause marked off
    **Apply:** `Luke.8.31` la: `imperāret` → `imperāret,`

140. **8:32** (punct) ; before itaque (new main clause); ut clause marked off
    **Apply:** `Luke.8.32` la: `pāscentium,` → `pāscentium;`
    **Apply:** `Luke.8.32` la: `ōrābant` → `ōrābant,`

141. **8:33** (punct) no comma between subject and verb; participle phrase dēlātus marked off both sides
    **Apply:** `Luke.8.33` la: `dæmonia,` → `dæmonia`
    **Apply:** `Luke.8.33` la: `grex` → `grex,`

142. **8:35** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Luke.8.35` la: `hominēs` → `hominēs,`

143. **8:36** (punct) 2.4 relative and indirect question marked off
    **Apply:** `Luke.8.36` la: `exposuissent` → `exposuissent,`
    **Apply:** `Luke.8.36` la: `vīderant` → `vīderant,`

144. **8:41** (punct) 2.4 ut clause marked off
    **Apply:** `Luke.8.41` la: `rogāvit` → `rogāvit,`

145. **8:43** (punct) no comma before et joining two ablatives absolute; ablative absolute marked off inside the parenthesis
    **Apply:** `Luke.8.43` la: `vādente,` → `vādente`
    **Apply:** `Luke.8.43` la: `quidem` → `quidem,`

146. **8:51** (punct) no comma in an et … et list
    **Apply:** `Luke.8.51` la: `Petrum,` → `Petrum`
    **Apply:** `Luke.8.51` la: `Jācōbum,` → `Jācōbum`
    **Apply:** `Luke.8.51` la: `Jōhannem,` → `Jōhannem`

147. **8:56** (punct) 2.4 nē clause marked off
    **Apply:** `Luke.8.56` la: `iīs` → `iīs,`

148. **9:2** (punct) no comma before et joining two gerundives of ad
    **Apply:** `Luke.9.2` la: `pūblicandum,` → `pūblicandum`

149. **9:6** (punct) no comma before et joining two participles
    **Apply:** `Luke.9.6` la: `docentēs,` → `docentēs`

150. **9:7** (punct) 2.4 quod clause marked off; no comma before the accusative and infinitive
    **Apply:** `Luke.9.7` la: `dubitābat` → `dubitābat,`
    **Apply:** `Luke.9.7` la: `quibusdam,` → `quibusdam`

151. **9:8** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.9.8` la: `autem,` → `autem`

152. **9:9** (punct) capital after ? (a new sentence, not a tag)
    **Apply:** `Luke.9.9` la: `eumque` → `Eumque`

153. **9:10** (punct) no comma between subject and verb; relative marked off; ablative absolute marked off
    **Apply:** `Luke.9.10` la: `Apostolī,` → `Apostolī`
    **Apply:** `Luke.9.10` la: `eī` → `eī,`
    **Apply:** `Luke.9.10` la: `ille` → `ille,`

154. **9:16** (punct) 2.4 ablative absolute marked off; no comma inside it before et
    **Apply:** `Luke.9.16` la: `ille` → `ille,`
    **Apply:** `Luke.9.16` la: `pānibus,` → `pānibus`

155. **9:17** (punct) 2.4 relative marked off
    **Apply:** `Luke.9.17` la: `est` → `est,`

156. **9:21** (punct) 2.4 nē clause marked off
    **Apply:** `Luke.9.21` la: `præcēpitque` → `præcēpitque,`

157. **9:22** (punct) no comma before et/ac joining infinitives of oportēre
    **Apply:** `Luke.9.22` la: `patī,` → `patī`
    **Apply:** `Luke.9.22` la: `improbārī,` → `improbārī`
    **Apply:** `Luke.9.22` la: `interficī,` → `interficī`

158. **9:24** (punct) ; between contrasted main clauses
    **Apply:** `Luke.9.24` la: `eam,` → `eam;`

159. **9:25** (punct) no comma before the infinitive
    **Apply:** `Luke.9.25` la: `hominī,` → `hominī`

160. **9:28** (punct) no comma in an et … et list
    **Apply:** `Luke.9.28` la: `Petrō,` → `Petrō`
    **Apply:** `Luke.9.28` la: `Jōhanne,` → `Jōhanne`

161. **9:31** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Luke.9.31` la: `quī` → `quī,`

162. **9:32** (punct) 2.4 participle phrase and relative marked off
    **Apply:** `Luke.9.32` la: `comitēs` → `comitēs,`
    **Apply:** `Luke.9.32` la: `duōsque` → `duōsque,`
    **Apply:** `Luke.9.32` la: `aderant` → `aderant,`

163. **9:34** (punct) 2.4 relative marked off
    **Apply:** `Luke.9.34` la: `nūbēs` → `nūbēs,`

164. **9:36** (punct) 2.4 dum clause and relative marked off
    **Apply:** `Luke.9.36` la: `Intereā` → `Intereā,`
    **Apply:** `Luke.9.36` la: `eōrum` → `eōrum,`

165. **9:38** (punct) parenthesis quæsō tē marked off
    **Apply:** `Luke.9.38` la: `tē` → `tē,`

166. **9:40** (punct) 2.4 ut clause marked off
    **Apply:** `Luke.9.40` la: `ōrāvī` → `ōrāvī,`

167. **9:47** (punct) 2.4 participle phrase marked off; no comma before et joining two ablatives absolute
    **Apply:** `Luke.9.47` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Luke.9.47` la: `puerō,` → `puerō`

168. **9:48** (punct) 2.4 relative marked off; no comma between subject and verb
    **Apply:** `Luke.9.48` la: `accipit quī` → `accipit, quī`
    **Apply:** `Luke.9.48` la: `quisque,` → `quisque`

169. **9:51** (punct) 2.4 ablative absolute (with its ut clause) marked off both sides
    **Apply:** `Luke.9.51` la: `ipse` → `ipse,`

170. **9:55** (punct) no comma between subject (with bare participle) and verb
    **Apply:** `Luke.9.55` la: `conversus,` → `conversus`

171. **9:57** (punct) 2.4 relative marked off
    **Apply:** `Luke.9.57` la: `tē` → `tē,`

172. **9:62** (punct) 2.4 relative and ablative absolute marked off
    **Apply:** `Luke.9.62` la: `“Nēmō quī` → `“Nēmō, quī,`
    **Apply:** `Luke.9.62` la: `manū` → `manū,`

173. **10:1** (punct) 2.4 comma before the relative quō
    **Apply:** `Luke.10.1` la: `loca` → `loca,`

174. **10:3** (punct) ! never after a command
    **Apply:** `Luke.10.3` la: `Vādite!` → `Vādite.`

175. **10:8** (punct) 2.4 comma before the relative quæ
    **Apply:** `Luke.10.8` la: `iīs` → `iīs,`

176. **10:11** (punct) no comma before an accusative and infinitive
    **Apply:** `Luke.10.11` la: `scītōte,` → `scītōte`

177. **10:12** (punct) no comma before an accusative and infinitive, nor before comparative quam
    **Apply:** `Luke.10.12` la: `habētōte,` → `habētōte`
    **Apply:** `Luke.10.12` la: `īrī,` → `īrī`

178. **10:13** (punct) vocatives marked off; participle phrase marked off
    **Apply:** `Luke.10.13` la: `tibi Chōrazin!` → `tibi, Chōrazin!`
    **Apply:** `Luke.10.13` la: `tibi Bēthsaida!` → `tibi, Bēthsaida!`
    **Apply:** `Luke.10.13` la: `prīdem` → `prīdem,`
    **Apply:** `Luke.10.13` la: `dēgentēs` → `dēgentēs,`

179. **10:14** (punct) no comma before comparative quam
    **Apply:** `Luke.10.14` la: `jūdiciō,` → `jūdiciō`

180. **10:15** (punct) vocative marked off
    **Apply:** `Luke.10.15` la: `tū` → `tū,`

181. **10:16** (punct) 2.4 comma before the relative quī
    **Apply:** `Luke.10.16` la: `repudiat quī` → `repudiat, quī`

182. **10:22** (punct) indirect question marked off
    **Apply:** `Luke.10.22` la: `nōvit` → `nōvit,`

183. **10:23** (punct) 2.4 comma before the relative quī
    **Apply:** `Luke.10.23` la: `“oculī` → `“oculī,`

184. **10:29** (punct) participle phrase marked off
    **Apply:** `Luke.10.29` la: `ille` → `ille,`

185. **10:30** (punct) participle phrase marked off
    **Apply:** `Luke.10.30` la: `quīdam` → `quīdam,`

186. **10:32** (punct) participle phrase marked off
    **Apply:** `Luke.10.32` la: `Lēvīta` → `Lēvīta,`

187. **10:33** (punct) participle phrase marked off
    **Apply:** `Luke.10.33` la: `quīdam` → `quīdam,`

188. **10:35** (punct) ut clause and quidquid clause marked off
    **Apply:** `Luke.10.35` la: `mandāvit` → `mandāvit,`
    **Apply:** `Luke.10.35` la: `sēsē` → `sēsē,`

189. **10:38** (punct) ablative absolute closed; colon → . (new subject, no explanation)
    **Apply:** `Luke.10.38` la: `facientibus` → `facientibus,`
    **Apply:** `Luke.10.38` la: `vīcum: et` → `vīcum. Et`

190. **10:39** (punct) participle phrase marked off
    **Apply:** `Luke.10.39` la: `quæ` → `quæ,`

191. **10:40** (punct) ut clause marked off
    **Apply:** `Luke.10.40` la: `eī` → `eī,`

192. **11:4** (punct) 2.4 comma before the relative quī
    **Apply:** `Luke.11.4` la: `omnibus` → `omnibus,`

193. **11:22** (punct) 2.4 relative quibus marked off
    **Apply:** `Luke.11.22` la: `arma` → `arma,`

194. **11:26** (punct) participle phrase marked off
    **Apply:** `Luke.11.26` la: `quī` → `quī,`

195. **11:27** (punct) ablative absolute closed; relatives marked off
    **Apply:** `Luke.11.27` la: `vōce` → `vōce,`
    **Apply:** `Luke.11.27` la: `venter` → `venter,`
    **Apply:** `Luke.11.27` la: `ūbera` → `ūbera,`

196. **11:28** (punct) 2.4 comma before the relative quī
    **Apply:** `Luke.11.28` la: `“beātī` → `“beātī,`

197. **11:40** (punct) 2.4 relative quī marked off
    **Apply:** `Luke.11.40` la: `īdem` → `īdem,`

198. **11:41** (punct) relative and ut clause marked off; consequence , → ;
    **Apply:** `Luke.11.41` la: `iīs` → `iīs,`
    **Apply:** `Luke.11.41` la: `suppetunt,` → `suppetunt;`
    **Apply:** `Luke.11.41` la: `fīet` → `fīet,`

199. **11:42** (punct) no comma before -que joining objects; none in et … et
    **Apply:** `Luke.11.42` la: `æquitātem,` → `æquitātem`
    **Apply:** `Luke.11.42` la: `fierī,` → `fierī`

200. **11:43** (punct) no comma before et joining objects of one verb
    **Apply:** `Luke.11.43` la: `collēgiīs,` → `collēgiīs`

201. **12:1** (punct) ; → , before an apposition (no clause follows)
    **Apply:** `Luke.12.1` la: `fermentō;` → `fermentō,`

202. **12:5** (punct) indirect question and postquam clause marked off
    **Apply:** `Luke.12.5` la: `dēmōnstrābō` → `dēmōnstrābō,`
    **Apply:** `Luke.12.5` la: `quī` → `quī,`

203. **12:10** (punct) 2.4 relative quī marked off
    **Apply:** `Luke.12.10` la: `eī quī` → `eī, quī`

204. **12:11** (punct) no comma before et/aut joining words of one verb
    **Apply:** `Luke.12.11` la: `collēgia,` → `collēgia`
    **Apply:** `Luke.12.11` la: `quōmodo,` → `quōmodo`
    **Apply:** `Luke.12.11` la: `respondeātis,` → `respondeātis`

205. **12:12** (punct) indirect question marked off
    **Apply:** `Luke.12.12` la: `hōrā` → `hōrā,`

206. **12:14** (punct) no comma before aut joining words
    **Apply:** `Luke.12.14` la: `jūdicem,` → `jūdicem`

207. **12:17** (punct) cum clause marked off
    **Apply:** `Luke.12.17` la: `agam` → `agam,`

208. **12:18** (punct) no comma before et joining objects
    **Apply:** `Luke.12.18` la: `prōventūs,` → `prōventūs`

209. **12:27** (punct) indirect question marked off; no comma inside the accusative and infinitive
    **Apply:** `Luke.12.27` la: `līlia` → `līlia,`
    **Apply:** `Luke.12.27` la: `splendōre,` → `splendōre`

210. **12:29** (punct) indirect question marked off; no comma before -ve
    **Apply:** `Luke.12.29` la: `requīrite` → `requīrite,`
    **Apply:** `Luke.12.29` la: `ēsūrī,` → `ēsūrī`

211. **12:35** (punct) no comma before et joining subjects of one verb
    **Apply:** `Luke.12.35` la: `succīncta,` → `succīncta`

212. **12:37** (punct) cum clause marked off
    **Apply:** `Luke.12.37` la: `quōs` → `quōs,`

213. **12:38** (punct) no commas in seu … seu
    **Apply:** `Luke.12.38` la: `sī,` → `sī`
    **Apply:** `Luke.12.38` la: `secunda,` → `secunda`

214. **12:42** (punct) no comma before et joining adjectives
    **Apply:** `Luke.12.42` la: `dispēnsātor,` → `dispēnsātor`

215. **12:43** (punct) cum clause marked off
    **Apply:** `Luke.12.43` la: `quem` → `quem,`

216. **12:46** (punct) continues 45's sentence: lower case; no comma before -que
    **Apply:** `Luke.12.46` la: `Veniet` → `veniet`
    **Apply:** `Luke.12.46` la: `diē,` → `diē`

217. **12:47** (punct) relative and cum clause marked off
    **Apply:** `Luke.12.47` la: `servus quī` → `servus, quī,`

218. **12:56** (punct) no ! after a vocative; ut clause marked off
    **Apply:** `Luke.12.56` la: `hominēs! Terræ` → `hominēs, terræ`
    **Apply:** `Luke.12.56` la: `fit` → `fit,`

219. **12:58** (punct) ut clause marked off
    **Apply:** `Luke.12.58` la: `viā` → `viā,`

220. **13:3** (punct) nisi clause marked off both sides
    **Apply:** `Luke.13.3` la: `vōs` → `vōs,`

221. **13:4** (punct) no comma between subject and verb inside the relative clause
    **Apply:** `Luke.13.4` la: `Siloā,` → `Siloā`

222. **13:5** (punct) nisi clause marked off both sides (as 13:3)
    **Apply:** `Luke.13.5` la: `vōs` → `vōs,`

223. **13:13** (punct) participle phrase marked off; no lone comma between subject and verb
    **Apply:** `Luke.13.13` la: `illa` → `illa,`

224. **13:18** (punct) alternative question after ?: lower-case aut
    **Apply:** `Luke.13.18` la: `\p \v 18` → `\v 18`
    **Apply:** `Luke.13.18` la: `Aut` → `aut`

225. **13:25** (punct) no comma before et joining infinitives sharing cœperitis; indirect question marked off
    **Apply:** `Luke.13.25` la: `stāre,` → `stāre`
    **Apply:** `Luke.13.25` la: `vōs unde` → `vōs, unde`

226. **13:28** (punct) no comma before et in the list
    **Apply:** `Luke.13.28` la: `Isaacum,` → `Isaacum`

227. **13:29** (punct) et … et list: no commas
    **Apply:** `Luke.13.29` la: `oriente,` → `oriente`
    **Apply:** `Luke.13.29` la: `occidente,` → `occidente`
    **Apply:** `Luke.13.29` la: `boreā,` → `boreā`

228. **13:33** (punct) et … et list: no comma
    **Apply:** `Luke.13.33` la: `crās,` → `crās`

229. **14:3** (punct) participle phrase marked off; no comma before et joining two objects
    **Apply:** `Luke.14.3` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Luke.14.3` la: `perītōs,` → `perītōs`
    **Apply:** `Luke.14.3` la: `adloquēns` → `adloquēns,`

230. **14:5** (punct) sī clause marked off inside the relative; note kept
    **Apply:** `Luke.14.5` la: `quī` → `quī,`

231. **14:7** (punct) paren flag: parenthesis by commas, indirect question marked off
    **Apply:** `Luke.14.7` la: `exemplum (animadvertēns` → `exemplum, animadvertēns,`
    **Apply:** `Luke.14.7` la: `dēligerent)` → `dēligerent,`

232. **14:8** (punct) sī clause marked off both sides
    **Apply:** `Luke.14.8` la: `nē` → `nē,`

233. **14:9** (punct) relative and ut clauses marked off
    **Apply:** `Luke.14.9` la: `is` → `is,`
    **Apply:** `Luke.14.9` la: `tibique` → `tibique,`

234. **14:13** (punct) verse-final colon → . (14 begins a sentence)
    **Apply:** `Luke.14.13` la: `cæcōs:` → `cæcōs.`

235. **14:16** (punct) verse-final colon → . (17 begins a sentence)
    **Apply:** `Luke.14.16` la: `invītāvit:` → `invītāvit.`

236. **14:18** (punct) comma between main clauses → ; ; rogō tē parenthesis marked off
    **Apply:** `Luke.14.18` la: `habeō,` → `habeō;`
    **Apply:** `Luke.14.18` la: `tē` → `tē,`

237. **14:19** (punct) colon → ; (as 14:18); rogō tē marked off
    **Apply:** `Luke.14.19` la: `eō:` → `eō;`
    **Apply:** `Luke.14.19` la: `tē` → `tē,`

238. **14:21** (punct) no comma between subject and verb; colon → ; ; et … et list without commas
    **Apply:** `Luke.14.21` la: `paterfamiliās,` → `paterfamiliās`
    **Apply:** `Luke.14.21` la: `vīcōs:` → `vīcōs;`
    **Apply:** `Luke.14.21` la: `pauperēs, mutilōsque,` → `pauperēs mutilōsque`
    **Apply:** `Luke.14.21` la: `claudōs,` → `claudōs`

239. **14:22** (punct) ut clause marked off; colon before sed → ;
    **Apply:** `Luke.14.22` la: `est ut imperāstī:` → `est, ut imperāstī;`

240. **14:26** (punct) et … et list without commas
    **Apply:** `Luke.14.26` la: `patrem,` → `patrem`
    **Apply:** `Luke.14.26` la: `mātrem,` → `mātrem`
    **Apply:** `Luke.14.26` la: `uxōrem,` → `uxōrem`
    **Apply:** `Luke.14.26` la: `līberōs,` → `līberōs`
    **Apply:** `Luke.14.26` la: `frātrēs,` → `frātrēs`

241. **14:28** (punct) participle phrase and relative clause marked off
    **Apply:** `Luke.14.28` la: `vestrum` → `vestrum,`
    **Apply:** `Luke.14.28` la: `habeat` → `habeat,`

242. **14:29** (punct) sī and relative clauses marked off both sides
    **Apply:** `Luke.14.29` la: `Nē` → `Nē,`
    **Apply:** `Luke.14.29` la: `omnēs` → `omnēs,`

243. **14:30** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.14.30` la: `dīcentēs,` → `dīcentēs`

244. **14:31** (punct) participle phrase and relative clause marked off
    **Apply:** `Luke.14.31` la: `rēx` → `rēx,`
    **Apply:** `Luke.14.31` la: `illī` → `illī,`

245. **14:34** (punct) colon before vērum (contrast) → ;
    **Apply:** `Luke.14.34` la: `sāl:` → `sāl;`

246. **14:35** (punct) colon (consequence, not explanation) → ;
    **Apply:** `Luke.14.35` la: `accommodātum:` → `accommodātum;`

247. **15:1** (punct) no comma before et joining two subjects
    **Apply:** `Luke.15.1` la: `pūblicānī,` → `pūblicānī`

248. **15:2** (punct) no comma before the accusative and infinitive; verse-final colon → . (15:3 begins a sentence)
    **Apply:** `Luke.15.2` la: `dīcentēs,` → `dīcentēs`
    **Apply:** `Luke.15.2` la: `capere:` → `capere.`

249. **15:4** (punct) sī clause marked off inside the relative
    **Apply:** `Luke.15.4` la: `quī` → `quī,`

250. **15:5** (punct) verse-final colon → . (15:6 begins a sentence)
    **Apply:** `Luke.15.5` la: `gaudēns:` → `gaudēns.`

251. **15:8** (punct) sī and dōnec clauses marked off
    **Apply:** `Luke.15.8` la: `quæ sī` → `quæ, sī`
    **Apply:** `Luke.15.8` la: `conquīrat` → `conquīrat,`

252. **15:9** (punct) no comma before et joining two objects; ut and relative clauses marked off
    **Apply:** `Luke.15.9` la: `amīcās,` → `amīcās`
    **Apply:** `Luke.15.9` la: `eāsque` → `eāsque,`
    **Apply:** `Luke.15.9` la: `congrātulentur` → `congrātulentur,`
    **Apply:** `Luke.15.9` la: `enim` → `enim,`
    **Apply:** `Luke.15.9` la: `perdiderat` → `perdiderat,`

253. **15:15** (punct) verse-final colon → . (15:16 begins a sentence)
    **Apply:** `Luke.15.15` la: `porcōs:` → `porcōs.`

254. **15:21** (punct) et … et without comma; dignus, quī
    **Apply:** `Luke.15.21` la: `cælum,` → `cælum`
    **Apply:** `Luke.15.21` la: `dignus` → `dignus,`

255. **15:23** (punct) verse-final colon → . (15:24 begins with Nam)
    **Apply:** `Luke.15.23` la: `epulēmur:` → `epulēmur.`

256. **15:24** (punct) colon between two joined main clauses → ;
    **Apply:** `Luke.15.24` la: `revīxit:` → `revīxit;`

257. **15:25** (punct) cum clause marked off both sides
    **Apply:** `Luke.15.25` la: `Is` → `Is,`

258. **15:27** (punct) colon after inquit → , (parenthesis)
    **Apply:** `Luke.15.27` la: `inquit:` → `inquit,`

259. **15:28** (punct) no comma between subject and object inside the cum clause
    **Apply:** `Luke.15.28` la: `ēgressus,` → `ēgressus`

260. **15:32** (punct) cum clause marked off; colon between parallel clauses → ;
    **Apply:** `Luke.15.32` la: `quod` → `quod,`
    **Apply:** `Luke.15.32` la: `revīxit:` → `revīxit;`

261. **16:1** (punct) 2.4 tamquam quī clause marked off; verse-final colon → . (v2 begins a sentence)
    **Apply:** `Luke.16.1` la: `eum` → `eum,`
    **Apply:** `Luke.16.1` la: `est:` → `est.`

262. **16:2** (punct) capital after ?; colon → ; (reason clause, not explanation led up to)
    **Apply:** `Luke.16.2` la: `redde` → `Redde`
    **Apply:** `Luke.16.2` la: `ratiōnem:` → `ratiōnem;`

263. **16:3** (punct) cum clause belongs to the question: ? → , ; verse-final colon → . (v4 Sciō begins a sentence)
    **Apply:** `Luke.16.3` la: `agam?` → `agam,`
    **Apply:** `Luke.16.3` la: `ērubēscō:` → `ērubēscō.`

264. **16:8** (punct) no comma before comparative quam
    **Apply:** `Luke.16.8` la: `prūdentiōrēs,` → `prūdentiōrēs`

265. **16:10** (punct) colon → ; (parallel clauses)
    **Apply:** `Luke.16.10` la: `est:` → `est;`

266. **16:13** (punct) second colon → ; between alternatives with inner commas; no comma in et … et
    **Apply:** `Luke.16.13` la: `amābit:` → `amābit;`
    **Apply:** `Luke.16.13` la: `servīre,` → `servīre`

267. **16:15** (punct) colon before sed → ;
    **Apply:** `Luke.16.15` la: `probētis:` → `probētis;`

268. **16:16** (punct) colon → ; (contrast)
    **Apply:** `Luke.16.16` la: `Jōhannem:` → `Jōhannem;`

269. **16:17** (punct) no comma before comparative quam
    **Apply:** `Luke.16.17` la: `interīre,` → `interīre`

270. **16:18** (punct) colon → ; (parallel clauses)
    **Apply:** `Luke.16.18` la: `adulterat:` → `adulterat;`

271. **16:22** (punct) comma before ut completing Accidit
    **Apply:** `Luke.16.22` la: `autem` → `autem,`

272. **16:25** (punct) colon before capital Nunc (new sentence) → .
    **Apply:** `Luke.16.25` la: `dēfūnctum:` → `dēfūnctum.`

273. **17:1** (punct) colon before sed → ; relative marked off; verse-final colon → . (v2 begins a sentence)
    **Apply:** `Luke.17.1` la: `offēnsiōnēs:` → `offēnsiōnēs;`
    **Apply:** `Luke.17.1` la: `eī` → `eī,`
    **Apply:** `Luke.17.1` la: `ēveniunt:` → `ēveniunt.`

274. **17:2** (punct) no comma before comparative quam
    **Apply:** `Luke.17.2` la: `dējicī,` → `dējicī`

275. **17:3** (punct) colon → ; (parallel clauses)
    **Apply:** `Luke.17.3` la: `eum:` → `eum;`

276. **17:6** (punct) comma before ut completing jubērētis
    **Apply:** `Luke.17.6` la: `jubērētis` → `jubērētis,`

277. **17:10** (punct) inner relative quod … facere marked off both sides
    **Apply:** `Luke.17.10` la: `quī` → `quī,`

278. **17:13** (punct) comma after the vocative
    **Apply:** `Luke.17.13` la: `præceptor` → `præceptor,`

279. **17:15** (punct) verse-final colon → . (v16 Et ad … begins a sentence)
    **Apply:** `Luke.17.15` la: `conlaudāns:` → `conlaudāns.`

280. **17:17** (punct) capital after ?
    **Apply:** `Luke.17.17` la: `ubi` → `Ubi`

281. **17:18** (punct) relative clause marked off
    **Apply:** `Luke.17.18` la: `esse` → `esse,`

282. **17:21** (punct) no comma before an accusative and infinitive
    **Apply:** `Luke.17.21` la: `enim,` → `enim`

283. **17:23** (punct) colon → ; (consequence, not explanation)
    **Apply:** `Luke.17.23` la: `dīcētur:` → `dīcētur;`

284. **17:25** (punct) verse-final comma → . (v26 Ac quemadmodum begins a sentence)
    **Apply:** `Luke.17.25` la: `nātiōne,` → `nātiōne.`

285. **17:28** (punct) verse-final colon → . (v29 Quō vērō begins a sentence)
    **Apply:** `Luke.17.28` la: `ædificābant:` → `ædificābant.`

286. **17:33** (punct) colon → ; (parallel clauses)
    **Apply:** `Luke.17.33` la: `perdet:` → `perdet;`

287. **17:36** (punct) relative clause marked off, as v35
    **Apply:** `Luke.17.36` la: `[Duōrum` → `[Duōrum,`

288. **17:37** (punct) comma before the vocative
    **Apply:** `Luke.17.37` la: `“Ubi Domine?”` → `“Ubi, Domine?”`

289. **18:4** (punct) verse-final colon → , (the Etsī clause runs on to Tamen in v5)
    **Apply:** `Luke.18.4` la: `revereor:` → `revereor,`

290. **18:5** (punct) participle phrase marked off both sides
    **Apply:** `Luke.18.5` la: `mē` → `mē,`

291. **18:7** (punct) capital after ?
    **Apply:** `Luke.18.7` la: `et` → `Et`

292. **18:8** (punct) cum clause marked off
    **Apply:** `Luke.18.8` la: `Hominis` → `Hominis,`

293. **18:12** (punct) colon → ; relative marked off
    **Apply:** `Luke.18.12` la: `Sabbata:` → `Sabbata;`
    **Apply:** `Luke.18.12` la: `omnium` → `omnium,`

294. **18:13** (punct) participle phrase marked off; comma after the vocative
    **Apply:** `Luke.18.13` la: `pūblicānus` → `pūblicānus,`
    **Apply:** `Luke.18.13` la: `‘Deus` → `‘Deus,`

295. **18:14** (punct) no comma before an accusative and infinitive; colons → ; (contrast, parallel clauses)
    **Apply:** `Luke.18.14` la: `Scītōte,` → `Scītōte`
    **Apply:** `Luke.18.14` la: `suam:` → `suam;`
    **Apply:** `Luke.18.14` la: `dēprimētur:` → `dēprimētur;`

296. **18:16** (punct) ablative absolute marked off
    **Apply:** `Luke.18.16` la: `Jēsūs` → `Jēsūs,`

297. **18:17** (punct) comma → colon before the statement Hoc leads up to (as 17:34 Hoc vōbīs dīcō:)
    **Apply:** `Luke.18.17` la: `cōnfirmō,` → `cōnfirmō:`

298. **18:18** (punct) relative clause marked off
    **Apply:** `Luke.18.18` la: `quīdam` → `quīdam,`

299. **18:20** (punct) colons inside a list → commas (as Mark 10:19)
    **Apply:** `Luke.18.20` la: `adulterātō:` → `adulterātō,`
    **Apply:** `Luke.18.20` la: `occīditō:` → `occīditō,`
    **Apply:** `Luke.18.20` la: `fūrātor:` → `fūrātor,`
    **Apply:** `Luke.18.20` la: `dīcitō:` → `dīcitō,`

300. **18:22** (punct) relative clause marked off; second colon → ;
    **Apply:** `Luke.18.22` la: `habēs` → `habēs,`
    **Apply:** `Luke.18.22` la: `thēsaurum:` → `thēsaurum;`

301. **18:23** (punct) colon → , before a dependent clause (quippe quī)
    **Apply:** `Luke.18.23` la: `factus:` → `factus,`

302. **18:25** (punct) no comma before comparative quam
    **Apply:** `Luke.18.25` la: `trājicī,` → `trājicī`

303. **18:29** (punct) relative clause marked off
    **Apply:** `Luke.18.29` la: `esse` → `esse,`

304. **18:30** (punct) no comma in et … et
    **Apply:** `Luke.18.30` la: `conduplicāta,` → `conduplicāta`

305. **18:31** (punct) relative clause marked off
    **Apply:** `Luke.18.31` la: `omnia` → `omnia,`

306. **18:36** (punct) participle phrase and indirect question marked off
    **Apply:** `Luke.18.36` la: `Is` → `Is,`
    **Apply:** `Luke.18.36` la: `est` → `est,`

307. **18:37** (punct) no comma before an accusative and infinitive
    **Apply:** `Luke.18.37` la: `esset,` → `esset`

308. **18:40** (punct) colon → . (a new action)
    **Apply:** `Luke.18.40` la: `imperāvit: ac` → `imperāvit. Ac`

309. **19:3** (punct) 2.4 cum clause and indirect question marked off
    **Apply:** `Luke.19.3` la: `Is` → `Is,`
    **Apply:** `Luke.19.3` la: `vidēre` → `vidēre,`

310. **19:8** (punct) colon → ; two joined clauses
    **Apply:** `Luke.19.8` la: `pauperibus:` → `pauperibus;`

311. **19:9** (punct) no comma before acc. + inf.; verse-final colon → . (19:10 begins a sentence)
    **Apply:** `Luke.19.9` la: `dīcit,` → `dīcit`
    **Apply:** `Luke.19.9` la: `esset:` → `esset.`

312. **19:10** (punct) no comma before atque joining two gerundives
    **Apply:** `Luke.19.10` la: `quærenda,` → `quærenda`

313. **19:12** (punct) participle phrase marked off both sides
    **Apply:** `Luke.19.12` la: `nōbilis` → `nōbilis,`

314. **19:13** (punct) comma before ut clause
    **Apply:** `Luke.19.13` la: `mandāvit` → `mandāvit,`

315. **19:14** (punct) colon → ; (consequence); comma before ut clause
    **Apply:** `Luke.19.14` la: `ōderant:` → `ōderant;`
    **Apply:** `Luke.19.14` la: `velle` → `velle,`

316. **19:15** (punct) indirect question marked off
    **Apply:** `Luke.19.15` la: `scīret` → `scīret,`

317. **19:20** (punct) verse-final colon → . (19:21 Metuēbam enim begins a sentence)
    **Apply:** `Luke.19.20` la: `habuī:` → `habuī.`

318. **19:24** (punct) relative clauses marked off
    **Apply:** `Luke.19.24` la: `iīs` → `iīs,`
    **Apply:** `Luke.19.24` la: `date` → `date,`

319. **19:25** (punct) vocative comma
    **Apply:** `Luke.19.25` la: `‘Domine` → `‘Domine,`

320. **19:30** (punct) relative marked off; colon → . (new command)
    **Apply:** `Luke.19.30` la: `vīcum` → `vīcum,`
    **Apply:** `Luke.19.30` la: `īnsēdit: eum` → `īnsēdit. Eum`

321. **19:31** (punct) indirect question marked off; no colon before acc. + inf.
    **Apply:** `Luke.19.31` la: `vōs` → `vōs,`
    **Apply:** `Luke.19.31` la: `solvātis` → `solvātis,`
    **Apply:** `Luke.19.31` la: `dīcētis:` → `dīcētis`

322. **19:32** (punct) relative clauses marked off
    **Apply:** `Luke.19.32` la: `profectī` → `profectī,`
    **Apply:** `Luke.19.32` la: `invēnērunt` → `invēnērunt,`

323. **19:35** (punct) colon → . (new action)
    **Apply:** `Luke.19.35` la: `addūxērunt: et` → `addūxērunt. Et`

324. **19:39** (punct) vocative comma
    **Apply:** `Luke.19.39` la: `“Magister` → `“Magister,`

325. **19:41** (punct) ut clause marked off both sides
    **Apply:** `Luke.19.41` la: `Deinde` → `Deinde,`

326. **19:45** (punct) participle phrase marked off
    **Apply:** `Luke.19.45` la: `Deinde` → `Deinde,`

327. **19:46** (punct) no comma between subject and predicate; colon → ; before at
    **Apply:** `Luke.19.46` la: `domus,` → `domus`
    **Apply:** `Luke.19.46` la: `est’:\qt*` → `est’;\qt*`

328. **20:1** (punct) 2.4 ablative absolute with words of its own marked off
    **Apply:** `Luke.20.1` la: `diērum` → `diērum,`
    **Apply:** `Luke.20.1` la: `īnstituente` → `īnstituente,`

329. **20:2** (punct) indirect questions after Dīc: ? → .
    **Apply:** `Luke.20.2` la: `dederit?”` → `dederit.”`

330. **20:4** (punct) no comma before an
    **Apply:** `Luke.20.4` la: `erat,` → `erat`

331. **20:7** (punct) no comma before acc. + inf.
    **Apply:** `Luke.20.7` la: `respondērunt,` → `respondērunt`

332. **20:11** (punct) participle phrase marked off; no comma before et joining the participles
    **Apply:** `Luke.20.11` la: `quoque verberātum,` → `quoque, verberātum`

333. **20:13** (punct) new sentence after the question and its inquit: . and capital; colon → ;
    **Apply:** `Luke.20.13` la: `inquit, ‘mittam` → `inquit. ‘Mittam`
    **Apply:** `Luke.20.13` la: `cārissimum:` → `cārissimum;`

334. **20:19** (punct) no comma before acc. + inf.; colon → ; before sed
    **Apply:** `Luke.20.19` la: `enim,` → `enim`
    **Apply:** `Luke.20.19` la: `dīxisse:` → `dīxisse;`

335. **20:21** (punct) no comma before ac joining two infinitives
    **Apply:** `Luke.20.21` la: `dīcere,` → `dīcere`

336. **20:22** (punct) no comma before an
    **Apply:** `Luke.20.22` la: `pendere,` → `pendere`

337. **20:24** (punct) no comma before et joining two objects
    **Apply:** `Luke.20.24` la: `imāginem,` → `imāginem`

338. **20:33** (punct) flag: the cum clause belongs to the question; ? moved to its end
    **Apply:** `Luke.20.33` la: `uxor?` → `uxor,`
    **Apply:** `Luke.20.33` la: `habuerint.”` → `habuerint?”`

339. **20:34** (punct) verse-final colon → . (20:35 At quibus begins a sentence)
    **Apply:** `Luke.20.34` la: `nūbunt:` → `nūbunt.`

340. **20:35** (punct) no comma before et joining infinitives; none in a nec … nec pair
    **Apply:** `Luke.20.35` la: `adsequī,` → `adsequī`
    **Apply:** `Luke.20.35` la: `uxōrēs,` → `uxōrēs`

341. **20:37** (punct) no comma between the acc. + inf. object and its verb; none in an et … et list
    **Apply:** `Luke.20.37` la: `resurgere,` → `resurgere`
    **Apply:** `Luke.20.37` la: `Abrāhāmī Deum, et Isaacī Deum, et` → `Abrāhāmī Deum et Isaacī Deum et`

342. **20:41** (punct) comma before ut clause; none before acc. + inf.
    **Apply:** `Luke.20.41` la: `fit` → `fit,`
    **Apply:** `Luke.20.41` la: `dīcant,` → `dīcant`

343. **20:44** (punct) comma before ut clause
    **Apply:** `Luke.20.44` la: `fit` → `fit,`

344. **21:4** (punct) relative marked off; colon → ; before at
    **Apply:** `Luke.21.4` la: `eō` → `eō,`
    **Apply:** `Luke.21.4` la: `dōnāria:` → `dōnāria;`

345. **21:5** (punct) no comma before acc. + inf.
    **Apply:** `Luke.21.5` la: `dīcentibus,` → `dīcentibus`

346. **21:6** (punct) flag: capital after ?
    **Apply:** `Luke.21.6` la: `veniet` → `Veniet`

347. **21:7** (punct) flag: capital after ? (et is not an alternative)
    **Apply:** `Luke.21.7` la: `et` → `Et`

348. **21:14** (punct) no comma before the infinitive
    **Apply:** `Luke.21.14` la: `indūcite,` → `indūcite`

349. **21:16** (punct) no commas in an et … et list
    **Apply:** `Luke.21.16` la: `parentibus,` → `parentibus`
    **Apply:** `Luke.21.16` la: `frātribus,` → `frātribus`
    **Apply:** `Luke.21.16` la: `cognātīs,` → `cognātīs`

350. **21:20** (punct) no comma before acc. + inf.
    **Apply:** `Luke.21.20` la: `scītōte,` → `scītōte`

351. **21:21** (punct) colons → ; between three parallel commands
    **Apply:** `Luke.21.21` la: `montēs:` → `montēs;`
    **Apply:** `Luke.21.21` la: `discēdant:` → `discēdant;`

352. **21:22** (punct) relative marked off
    **Apply:** `Luke.21.22` la: `omnia` → `omnia,`

353. **21:23** (punct) hei exclaims: . → !
    **Apply:** `Luke.21.23` la: `tempora.` → `tempora!`

354. **21:28** (punct) ablative absolute with words of its own marked off
    **Apply:** `Luke.21.28` la: `incipientibus` → `incipientibus,`

355. **21:29** (punct) no comma before et joining two objects
    **Apply:** `Luke.21.29` la: `fīcum,` → `fīcum`

356. **21:34** (punct) comma before nē clause; no comma in the et … et list; colon → , (opprimat still depends on nē)
    **Apply:** `Luke.21.34` la: `cavēte` → `cavēte,`
    **Apply:** `Luke.21.34` la: `ēbrietāte,` → `ēbrietāte`
    **Apply:** `Luke.21.34` la: `cūrīs:` → `cūrīs,`

357. **21:36** (punct) no comma before et joining two infinitives
    **Apply:** `Luke.21.36` la: `liceat,` → `liceat`

358. **22:2** (punct) colon before a causal enim clause → ;
    **Apply:** `Luke.22.2` la: `modum:` → `modum;`

359. **22:4** (punct) participle phrase marked off on both sides
    **Apply:** `Luke.22.4` la: `is pontificēs` → `is, pontificēs`

360. **22:5** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.22.5` la: `sunt,` → `sunt`

361. **22:10** (punct) colon → ; (no explanation); relative quō clause marked off
    **Apply:** `Luke.22.10` la: `ferentem:` → `ferentem;`
    **Apply:** `Luke.22.10` la: `domum` → `domum,`

362. **22:12** (punct) colon → ;
    **Apply:** `Luke.22.12` la: `ostendet:` → `ostendet;`

363. **22:18** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.22.18` la: `enim,` → `enim`

364. **22:19** (punct) colon → ;
    **Apply:** `Luke.22.19` la: `dandum:` → `dandum;`

365. **22:20** (punct) no comma between subject and verb
    **Apply:** `Luke.22.20` la: `pōculum, est` → `pōculum est`

366. **22:21** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.22.21` la: `scītōte,` → `scītōte`

367. **22:22** (punct) colon before vērum (contrast) → ;
    **Apply:** `Luke.22.22` la: `dēfīnītum:` → `dēfīnītum;`

368. **22:25** (punct) colon → ;
    **Apply:** `Luke.22.25` la: `dominantur:` → `dominantur;`

369. **22:26** (punct) second colon → ; (first kept: the explanation)
    **Apply:** `Luke.22.26` la: `minimus:` → `minimus;`

370. **22:28** (punct) relative clause marked off; verse-final colon → . (v29 Et ego begins a sentence)
    **Apply:** `Luke.22.28` la: `estis` → `estis,`
    **Apply:** `Luke.22.28` la: `adversīs:` → `adversīs.`

371. **22:32** (punct) participle phrase marked off
    **Apply:** `Luke.22.32` la: `vicissim` → `vicissim,`

372. **22:34** (punct) vocative marked off; no comma between the acc. + inf. object and its verb
    **Apply:** `Luke.22.34` la: `habētō` → `habētō,`
    **Apply:** `Luke.22.34` la: `esse,` → `esse`

373. **22:36** (punct) colon → ;
    **Apply:** `Luke.22.36` la: `pēram:` → `pēram;`

374. **22:37** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.22.37` la: `enim,` → `enim`

375. **22:44** (punct) cum clause marked off
    **Apply:** `Luke.22.44` la: `ille` → `ille,`

376. **22:46** (punct) capital after ?
    **Apply:** `Luke.22.46` la: `surgite,` → `Surgite,`

377. **22:47** (punct) relative clause marked off; no comma between the gerundive phrase and its verb
    **Apply:** `Luke.22.47` la: `is` → `is,`
    **Apply:** `Luke.22.47` la: `ōsculandum,` → `ōsculandum`

378. **22:49** (punct) indirect question marked off
    **Apply:** `Luke.22.49` la: `suī` → `suī,`

379. **22:51** (punct) colon after inquit → . (a new action)
    **Apply:** `Luke.22.51` la: `inquit: et` → `inquit. Et`

380. **22:52** (punct) relative clause marked off; no comma before et/ac in the list; verse-final colon → . (v53 Cum begins a sentence)
    **Apply:** `Luke.22.52` la: `iīs quī` → `iīs, quī`
    **Apply:** `Luke.22.52` la: `pontificibus,` → `pontificibus`
    **Apply:** `Luke.22.52` la: `antistitibus,` → `antistitibus`
    **Apply:** `Luke.22.52` la: `fūstibus:` → `fūstibus.`

381. **22:61** (punct) priusquam clause marked off on both sides
    **Apply:** `Luke.22.61` la: `ut` → `ut,`

382. **22:63** (punct) verse-final colon → . (v64 Eōque begins a sentence)
    **Apply:** `Luke.22.63` la: `verberantēs:` → `verberantēs.`

383. **22:67** (punct) verse-final colon → . (v68 Quod sī begins a sentence)
    **Apply:** `Luke.22.67` la: `crēdētis:` → `crēdētis.`

384. **22:70** (punct) relative clause marked off
    **Apply:** `Luke.22.70` la: `“Sum` → `“Sum,`

385. **23:2** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.23.2` la: `dīcentēs,` → `dīcentēs`

386. **23:4** (punct) no comma before et (shared verb) nor before the acc. + inf.; verse-final colon → . (v5 At illī begins a sentence)
    **Apply:** `Luke.23.4` la: `Pontificibus,` → `Pontificibus`
    **Apply:** `Luke.23.4` la: `negāvit,` → `negāvit`
    **Apply:** `Luke.23.4` la: `dēprehendere:` → `dēprehendere.`

387. **23:6** (punct) ablative absolute and indirect question marked off
    **Apply:** `Luke.23.6` la: `Pīlātus` → `Pīlātus,`
    **Apply:** `Luke.23.6` la: `quæsīvit` → `quæsīvit,`

388. **23:9** (punct) verse-final colon → comma: v10 Quamvīs is a dependent clause of this sentence
    **Apply:** `Luke.23.9` la: `respondit:` → `respondit,`

389. **23:10** (punct) Quamvīs → quamvīs (continues v9's sentence); relative clause marked off
    **Apply:** `Luke.23.10` la: `Quamvīs` → `quamvīs`
    **Apply:** `Luke.23.10` la: `Scrībæ` → `Scrībæ,`

390. **23:12** (punct) colon before a causal nam clause → ;
    **Apply:** `Luke.23.12` la: `diē:` → `diē;`

391. **23:14** (punct) colon → ;; participle phrase marked off
    **Apply:** `Luke.23.14` la: `āvertat:` → `āvertat;`
    **Apply:** `Luke.23.14` la: `ego` → `ego,`

392. **23:18** (punct) ut clause marked off
    **Apply:** `Luke.23.18` la: `exclāmārunt` → `exclāmārunt,`

393. **23:19** (punct) no comma before et joining sēditiōnem/cædem, none inside fuerat … conjectus
    **Apply:** `Luke.23.19` la: `factam,` → `factam`
    **Apply:** `Luke.23.19` la: `cædem,` → `cædem`

394. **23:20** (punct) participle phrase marked off on both sides
    **Apply:** `Luke.23.20` la: `Pīlātus` → `Pīlātus,`

395. **23:23** (punct) ut clause marked off
    **Apply:** `Luke.23.23` la: `flāgitantēs` → `flāgitantēs,`

396. **23:24** (punct) verse-final colon → . (v25 Iīsque begins a sentence)
    **Apply:** `Luke.23.24` la: `dēcrēvit:` → `dēcrēvit.`

397. **23:25** (punct) relative clause marked off
    **Apply:** `Luke.23.25` la: `eum` → `eum,`

398. **23:27** (punct) no comma before et joining hominum/mulierum
    **Apply:** `Luke.23.27` la: `multitūdō,` → `multitūdō`

399. **23:29** (punct) relative clauses marked off
    **Apply:** `Luke.23.29` la: `uterī` → `uterī,`
    **Apply:** `Luke.23.29` la: `ūbera` → `ūbera,`

400. **23:33** (punct) no comma before et joining the objects
    **Apply:** `Luke.23.33` la: `ibi,` → `ibi`

401. **23:34** (punct) colon before enim → ;; indirect question marked off
    **Apply:** `Luke.23.34` la: `iīs:` → `iīs;`
    **Apply:** `Luke.23.34` la: `enim` → `enim,`

402. **23:36** (punct) verse-final comma → . (v37 begins Et: with a capital)
    **Apply:** `Luke.23.36` la: `offerēbant,` → `offerēbant.`

403. **23:38** (punct) no comma before et in the list
    **Apply:** `Luke.23.38` la: `Rōmānīs,` → `Rōmānīs`

404. **23:41** (punct) colon before at → ;
    **Apply:** `Luke.23.41` la: `accipimus:` → `accipimus;`

405. **23:44** (punct) verse-final colon → . (v45 Et sōl begins a sentence)
    **Apply:** `Luke.23.44` la: `nōnam:` → `nōnam.`

406. **23:46** (punct) participle phrase marked off on both sides
    **Apply:** `Luke.23.46` la: `Jēsūs` → `Jēsūs,`

407. **23:52** (punct) inquam marked off
    **Apply:** `Luke.23.52` la: `Is inquam` → `Is, inquam,`

408. **23:55** (punct) verse-final colon → . (v56 Reversæque begins a sentence)
    **Apply:** `Luke.23.55` la: `sit:` → `sit.`

409. **24:1** (punct) verse-final colon → . (v2 Saxumque begins a sentence)
    **Apply:** `Luke.24.1` la: `comitantibus]:` → `comitantibus].`

410. **24:2** (punct) verse-final colon → . (v3 Et ingressæ begins a sentence)
    **Apply:** `Luke.24.2` la: `āvolūtum:` → `āvolūtum.`

411. **24:4** (punct) cum clause marked off
    **Apply:** `Luke.24.4` la: `hīc` → `hīc,`

412. **24:6** (punct) indirect question marked off
    **Apply:** `Luke.24.6` la: `Mementōte` → `Mementōte,`

413. **24:7** (punct) Dīcēns → dīcēns: the sentence runs on from v6's comma
    **Apply:** `Luke.24.7` la: `Dīcēns` → `dīcēns`

414. **24:10** (punct) no commas in the et … et list
    **Apply:** `Luke.24.10` la: `Marīa,` → `Marīa`
    **Apply:** `Luke.24.10` la: `Jōhanna,` → `Jōhanna`
    **Apply:** `Luke.24.10` la: `māter,` → `māter`

415. **24:12** (punct) colon → ;
    **Apply:** `Luke.24.12` la: `currit:` → `currit;`

416. **24:14** (punct) relative clause marked off
    **Apply:** `Luke.24.14` la: `rēbus` → `rēbus,`
    **Apply:** `Luke.24.14` la: `acciderant` → `acciderant,`

417. **24:18** (punct) relative clause marked off
    **Apply:** `Luke.24.18` la: `nesciās` → `nesciās,`

418. **24:19** (punct) verse-final . → comma: v20 Utque … is a second object of Dē, dependent
    **Apply:** `Luke.24.19` la: `cōnspectū.` → `cōnspectū,`

419. **24:20** (punct) Utque → utque (continues v19's sentence)
    **Apply:** `Luke.24.20` la: `Utque` → `utque`

420. **24:24** (punct) colon (contrast) → ;
    **Apply:** `Luke.24.24` la: `fēminæ:` → `fēminæ;`

421. **24:26** (punct) no comma before et joining the infinitives
    **Apply:** `Luke.24.26` la: `Chrīstum,` → `Chrīstum`

422. **24:31** (punct) ablative absolute marked off; colon → ;
    **Apply:** `Luke.24.31` la: `illī` → `illī,`
    **Apply:** `Luke.24.31` la: `agnōvērunt:` → `agnōvērunt;`

423. **24:35** (punct) relative clause marked off
    **Apply:** `Luke.24.35` la: `ipsī` → `ipsī,`

424. **24:37** (punct) no comma before the accusative and infinitive
    **Apply:** `Luke.24.37` la: `perterritī,` → `perterritī`

425. **24:39** (punct) colon before nam → ;
    **Apply:** `Luke.24.39` la: `aspicite:` → `aspicite;`

426. **24:43** (punct) verse-final comma → . (v44 begins Et with a capital)
    **Apply:** `Luke.24.43` la: `comēdit,` → `comēdit.`

427. **24:47** (punct) no comma before et joining the two subjects
    **Apply:** `Luke.24.47` la: `corrēctiōnem,` → `corrēctiōnem`

428. **24:50** (punct) verse-final colon → . (v51 Et begins a sentence)
    **Apply:** `Luke.24.50` la: `est:` → `est.`

429. **24:52** (punct) participle phrase marked off; verse-final colon → . (v53 Et erant begins a sentence)
    **Apply:** `Luke.24.52` la: `illī` → `illī,`
    **Apply:** `Luke.24.52` la: `rediērunt:` → `rediērunt.`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

430. **1:18** (para) answer in the running exchange (11–20): one paragraph; NRSVue 8–20 one paragraph
    **Apply:** `Luke.1.18` la: `\p \v 18` → `\v 18`

431. **1:34** (para) answer in the running exchange 26–38: no break (NRSVue none)
    **Apply:** `Luke.1.34` la: `\p \v 34` → `\v 34`

432. **1:61** (para) answer in the running exchange 59–66: no break (NRSVue 59–66 one paragraph)
    **Apply:** `Luke.1.61` la: `\p \v 61` → `\v 61`

433. **1:62** (para) same exchange and scene: no break (NRSVue none)
    **Apply:** `Luke.1.62` la: `\p \v 62` → `\v 62`

434. **3:11** (para) answer in the running exchange: no break (NRSVue 10–14 one paragraph)
    **Apply:** `Luke.3.11` la: `\p \v 11` → `\v 11`

435. **3:14** (para) mid-verse \p before the answer removed (answer in the exchange; \p only before \v)
    **Apply:** `Luke.3.14` la: `\p Quibus` → `Quibus`

436. **4:8** (para) \p off: answer in a running exchange (NRSVue no break)
    **Apply:** `Luke.4.8` la: `\p \v 8` → `\v 8`

437. **5:5** (para) \p off: answer in a running exchange (NRSVue no break)
    **Apply:** `Luke.5.5` la: `\p \v 5` → `\v 5`

438. **5:31** (para) \p off: answer in a running exchange (NRSVue no break, 29–32)
    **Apply:** `Luke.5.31` la: `\p \v 31` → `\v 31`

439. **5:34** (para) \p off: answer in a running exchange (NRSVue no break, 33–39)
    **Apply:** `Luke.5.34` la: `\p \v 34` → `\v 34`

440. **14:12** (para) new speech to a new hearer (the host), not an answer; NRSVue breaks
    **Apply:** `Luke.14.12` la: `\v 12` → `\p \v 12`

441. **17:22** (para) new speech to a new audience (disciples, after the Pharisees); NRSVue breaks
    **Apply:** `Luke.17.22` la: `\v 22` → `\p \v 22`

## Edge cases, for Nathan

**Decision:** accept 553, 554 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

442. **1:20** (punct) edge: hoc anticipates the acc.+inf. → colon (explanation); no comma before et joining mūtum/impotem (one fore); comma before dōnec
    **Apply:** `Luke.1.20` la: `habētō,` → `habētō:`
    **Apply:** `Luke.1.20` la: `mūtum,` → `mūtum`
    **Apply:** `Luke.1.20` la: `impotem` → `impotem,`

443. **1:23** (para) edge: break moved to 24 (Post id tempus = new time); NRSVue 21–23 one paragraph, new at 24
    **Apply:** `Luke.1.23` la: `\p \v 23` → `\v 23`

444. **1:24** (para) edge: new time (Post id tempus); NRSVue breaks here
    **Apply:** `Luke.1.24` la: `\v 24` → `\p \v 24`

445. **1:70** (punct) edge: paren flag; the quemadmodum clause is an ordinary subordinate clause, marked off by commas, no brackets
    **Apply:** `Luke.1.70` la: `(quemadmodum` → `quemadmodum`
    **Apply:** `Luke.1.70` la: `vātum),` → `vātum,`

446. **2:6** (punct) edge: dum clause marked off both sides inside the ut clause (ut, dum …,); ablative absolute marked off (illa,)
    **Apply:** `Luke.2.6` la: `ut dum` → `ut, dum`
    **Apply:** `Luke.2.6` la: `illa` → `illa,`

447. **2:20** (punct) edge: participle phrase (with its propter phrase) marked off; relative quæ marked off; et … et without comma; quemadmodum clause marked off
    **Apply:** `Luke.2.20` la: `pāstōrēs` → `pāstōrēs,`
    **Apply:** `Luke.2.20` la: `conlaudantēs,` → `conlaudantēs`
    **Apply:** `Luke.2.20` la: `omnia` → `omnia,`
    **Apply:** `Luke.2.20` la: `audierant, et` → `audierant et,`

448. **2:29** (punct) edge: v30's Quandoquidem clause has no main clause of its own (Greek ὅτι): . → , and lower case in v30
    **Apply:** `Luke.2.29` la: `placidē.` → `placidē,`

449. **2:30** (punct) edge: see 2:29 (Quandoquidem → quandoquidem)
    **Apply:** `Luke.2.30` la: `Quandoquidem` → `quandoquidem`

450. **2:40** (note) edge: spīritū = TR πνεύματι, absent from SBLGNT and NRSVue; bracket under decision 52 (single words are bracketed elsewhere, e.g. [Pontificumque])?
    **Apply:** `Luke.2.40` la: `spīritū` → `[spīritū]`

451. **2:49** (para,punct) answer in the running exchange: no break (NRSVue none); no comma before the acc.+inf.; edge: an continues the question as its alternative after the tag (, “an) rather than . “An
    **Apply:** `Luke.2.49` la: `\p \v 49` → `\v 49`
    **Apply:** `Luke.2.49` la: `iīs. “An nesciēbātis,` → `iīs, “an nesciēbātis`

452. **3:3** (punct) edge: v4's Quemadmodum clause has no main clause of its own (Greek ὡς continues v3): . → ,
    **Apply:** `Luke.3.3` la: `veniam.` → `veniam,`

453. **3:4** (punct) edge: see 3:3 (Quemadmodum → quemadmodum)
    **Apply:** `Luke.3.4` la: `Quemadmodum` → `quemadmodum`

454. **3:9** (punct) edge: the participle phrase is restrictive (every tree that does not bear), so no comma between it and the verb rather than marking it off
    **Apply:** `Luke.3.9` la: `ēdēns,` → `ēdēns`

455. **4:12** (para) \p off: answer in a running exchange; NRSVue breaks here
    **Apply:** `Luke.4.12` la: `\p \v 12` → `\v 12`

456. **4:16** (punct) paren flag: ut-clause in commas, not parentheses
    **Apply:** `Luke.4.16` la: `ingressus (ut` → `ingressus, ut`
    **Apply:** `Luke.4.16` la: `mōs)` → `mōs,`

457. **4:23** (punct, para) vocative Medice marked off (high); \p off: his answer in the exchange, NRSVue no break (edge)
    **Apply:** `Luke.4.23` la: `\p \v 23` → `\v 23`
    **Apply:** `Luke.4.23` la: `‘Medice` → `‘Medice,`

458. **4:28** (punct) īrā plēnī marked off both sides, as 4:1 (no lone comma between subject and verb)
    **Apply:** `Luke.4.28` la: `plēnī` → `plēnī,`

459. **4:29** (punct) paren flag: relative clause in commas, not parentheses
    **Apply:** `Luke.4.29` la: `cacūmen (in` → `cacūmen, in`
    **Apply:** `Luke.4.29` la: `oppidum)` → `oppidum,`

460. **4:35** (para) \p off: rebuke answers the spirit in the same exchange; NRSVue no break (31–37)
    **Apply:** `Luke.4.35` la: `\p \v 35` → `\v 35`

461. **5:2** (punct) paren flag: relative clause in commas, not parentheses
    **Apply:** `Luke.5.2` la: `stantia (dē` → `stantia, dē`
    **Apply:** `Luke.5.2` la: `lavābant)` → `lavābant,`

462. **5:10** (para) inner \p off: Jesus answers Peter's words of 5:8; NRSVue no break (1–11)
    **Apply:** `Luke.5.10` la: `\p At` → `At`

463. **5:22** (para) \p off: Jesus answers their thoughts (5:21); NRSVue no break (17–26)
    **Apply:** `Luke.5.22` la: `\p \v 22` → `\v 22`

464. **6:1** (punct) cum-clause marked off both sides
    **Apply:** `Luke.6.1` la: `ut cum` → `ut, cum`

465. **6:3** (punct, para) \p off: answer in a running exchange, NRSVue no break (high); question runs on into 6:4's ut-clause (Greek ends it at 6:4), ? moved there (edge)
    **Apply:** `Luke.6.3` la: `\p \v 3` → `\v 3`
    **Apply:** `Luke.6.3` la: `comitēs?` → `comitēs,`

466. **6:4** (punct) ut-clause (how) belongs to 6:3's question: lowercase, ? at its end
    **Apply:** `Luke.6.4` la: `Ut` → `ut`
    **Apply:** `Luke.6.4` la: `sacerdōtibus.` → `sacerdōtibus?`

467. **6:21** (punct) relative clauses marked off (in the Beatitudes' lines)
    **Apply:** `Luke.6.21` la: `21 Beātī quī` → `21 Beātī, quī`
    **Apply:** `Luke.6.21` la: `\q1 Beātī quī` → `\q1 Beātī, quī`

468. **6:25** (punct) relative clauses marked off (in the woes' lines)
    **Apply:** `Luke.6.25` la: `Væ vōbīs quī plēnī` → `Væ vōbīs, quī plēnī`
    **Apply:** `Luke.6.25` la: `Væ vōbīs quī nunc` → `Væ vōbīs, quī nunc`

469. **6:45** (note) TR alone has θησαυροῦ τῆς καρδίας αὐτοῦ for the evil man: suī cordis bracketed (cellā kept, the noun implied in the Greek)
    **Apply:** `Luke.6.45` la: `malā suī cordis` → `malā [suī cordis]`

470. **7:19** (punct) edge: comma off between subject/object participle phrase and verb; 2.4 relative marked off
    **Apply:** `Luke.7.19` la: `discipulōrum,` → `discipulōrum`
    **Apply:** `Luke.7.19` la: `es quī` → `es, quī`

471. **7:38** (punct) edge: no comma before et/ac joining infinitives of cœpit; verse-final comma → . (37–39 one sentence of 80 words; 39 a new subject)
    **Apply:** `Luke.7.38` la: `rigāre,` → `rigāre`
    **Apply:** `Luke.7.38` la: `abstergēre,` → `abstergēre`
    **Apply:** `Luke.7.38` la: `deōsculārī,` → `deōsculārī`
    **Apply:** `Luke.7.38` la: `ungere,` → `ungere.`

472. **7:39** (punct) edge: new sentence after 38 (capital), ablative absolute marked off; 2.4 indirect question marked off
    **Apply:** `Luke.7.39` la: `quō vīsō` → `Quō vīsō,`
    **Apply:** `Luke.7.39` la: `cognōsceret` → `cognōsceret,`

473. **7:40** (para) edge: Simon's answer stays in the exchange's paragraph
    **Apply:** `Luke.7.40` la: `\p Cui` → `Cui`

474. **7:41** (para) edge: the parable continues the running exchange of 40 (NRSVue no break)
    **Apply:** `Luke.7.41` la: `\p \v 41` → `\v 41`

475. **7:43** (para,punct) edge: answers in the exchange stay in one paragraph; opīnor parenthesis marked off
    **Apply:** `Luke.7.43` la: `\p \v 43` → `\v 43`
    **Apply:** `Luke.7.43` la: `“Is` → `“Is,`
    **Apply:** `Luke.7.43` la: `\p Et` → `Et`

476. **7:47** (punct) edge: no comma before the accusative and infinitive after habētō; 2.4 comma before quoniam
    **Apply:** `Luke.7.47` la: `habētō,` → `habētō`
    **Apply:** `Luke.7.47` la: `ignōscī` → `ignōscī,`

477. **8:8** (para) edge: same scene and speaker, no turn (NRSVue none)
    **Apply:** `Luke.8.8` la: `\p Hæc` → `Hæc`

478. **8:10** (para) edge: the answer to 9 stays in the exchange's paragraph (NRSVue none)
    **Apply:** `Luke.8.10` la: `\p \v 10` → `\v 10`

479. **8:30** (para) edge: the answer stays in the exchange's paragraph
    **Apply:** `Luke.8.30` la: `\p Cui` → `Cui`

480. **8:39** (punct) edge: 2.4 relative and indirect question marked off both sides (comma after et)
    **Apply:** `Luke.8.39` la: `et quæ` → `et, quæ`
    **Apply:** `Luke.8.39` la: `Deus` → `Deus,`
    **Apply:** `Luke.8.39` la: `oppidō` → `oppidō,`
    **Apply:** `Luke.8.39` la: `fēcisset` → `fēcisset,`

481. **8:45** (para,punct) edge: Peter's answer stays in the exchange's paragraph; 2.4 indirect question marked off
    **Apply:** `Luke.8.45` la: `\p Cum` → `Cum`
    **Apply:** `Luke.8.45` la: `quæris` → `quæris,`

482. **8:46** (para) edge: Jesus' reply to Peter stays in the exchange
    **Apply:** `Luke.8.46` la: `\p \v 46` → `\v 46`

483. **8:47** (punct) edge: 2.4 indirect question marked off both sides (comma after et)
    **Apply:** `Luke.8.47` la: `et quam` → `et, quam`

484. **8:49** (punct) relative clause marked off; edge: verse-final comma → . before 50's new subject (NRSVue ends the sentence)
    **Apply:** `Luke.8.49` la: `esse quod` → `esse, quod`
    **Apply:** `Luke.8.49` la: `facesseret,` → `facesseret.`

485. **8:50** (punct) edge: capital after 49's new full stop
    **Apply:** `Luke.8.50` la: `quō` → `Quō`

486. **9:13** (para,punct,form) edge: one running exchange (12–14), its \p dropped; no comma before et joining nouns; form: populus 'people' has short o (pōpulus = poplar; 7:29 populus)
    **Apply:** `Luke.9.13` la: `\p \v 13` → `\v 13`
    **Apply:** `Luke.9.13` la: `\p Cui` → `Cui`
    **Apply:** `Luke.9.13` la: `pānēs,` → `pānēs`
    **Apply:** `Luke.9.13` la: `pōpulum` → `populum`

487. **9:14** (para,punct) edge: Jesus' order continues the exchange; 2.4 ut clause marked off
    **Apply:** `Luke.9.14` la: `\p Tum` → `Tum`
    **Apply:** `Luke.9.14` la: `jussit` → `jussit,`

488. **9:19** (para) edge: the answer stays in the exchange's paragraph (NRSVue 18–20 one)
    **Apply:** `Luke.9.19` la: `\p \v 19` → `\v 19`

489. **9:20** (para) edge: question and answer of the running exchange in one paragraph
    **Apply:** `Luke.9.20` la: `\p \v 20` → `\v 20`
    **Apply:** `Luke.9.20` la: `\p Et` → `Et`

490. **9:27** (punct) edge: colon before the accusative and infinitive that Hoc leads up to (no comma before it); 2.4 relative marked off
    **Apply:** `Luke.9.27` la: `dīcō,` → `dīcō:`
    **Apply:** `Luke.9.27` la: `eōrum` → `eōrum,`

491. **9:41** (para) edge: Jesus' answer to the father stays in the exchange's paragraph
    **Apply:** `Luke.9.41` la: `\p \v 41` → `\v 41`

492. **9:50** (para) edge: Jesus' answer to John stays in the exchange's paragraph (NRSVue 49–50 one)
    **Apply:** `Luke.9.50` la: `\p \v 50` → `\v 50`

493. **9:58** (para,punct) edge: the answer stays in the exchange's paragraph (NRSVue 57–62 one); 2.4 relative marked off
    **Apply:** `Luke.9.58` la: `\p \v 58` → `\v 58`
    **Apply:** `Luke.9.58` la: `habet` → `habet,`

494. **9:59** (para,punct) edge: the answer stays in the exchange; 2.4 ut clause marked off
    **Apply:** `Luke.9.59` la: `\p Et` → `Et`
    **Apply:** `Luke.9.59` la: `mihi` → `mihi,`

495. **9:60** (para) edge: the reply stays in the exchange's paragraph
    **Apply:** `Luke.9.60` la: `\p \v 60` → `\v 60`

496. **10:37** (para) \p inside the verse removed: one exchange, and \p stands before \v
    **Apply:** `Luke.10.37` la: `\p Tum` → `Tum`

497. **11:35** (punct) relative quod marked off inside the nē clause (edge: comma straight after nē)
    **Apply:** `Luke.11.35` la: `nē` → `nē,`

498. **12:24** (punct) contrast after the relative clause: , → ; (edge)
    **Apply:** `Luke.12.24` la: `habent,` → `habent;`

499. **12:39** (punct, para) indirect question marked off (high); \p at a new illustration, NRSVue 39 (edge)
    **Apply:** `Luke.12.39` la: `\v 39` → `\p \v 39`
    **Apply:** `Luke.12.39` la: `paterfamiliās` → `paterfamiliās,`

500. **12:45** (punct) no comma before the accusative and infinitive or et/-que joining words; verse-final . → , (the apodosis is 46) (edge: pulsāre epulārīque now unbroken)
    **Apply:** `Luke.12.45` la: `suō,` → `suō`
    **Apply:** `Luke.12.45` la: `famulōs,` → `famulōs`
    **Apply:** `Luke.12.45` la: `pulsāre, epulārīque,` → `pulsāre epulārīque`
    **Apply:** `Luke.12.45` la: `pōtāre,` → `pōtāre`
    **Apply:** `Luke.12.45` la: `inēbriārī.` → `inēbriārī,`

501. **13:11** (punct) participle phrase with words of its own marked off (edge: attributive)
    **Apply:** `Luke.13.11` la: `mulier` → `mulier,`

502. **13:15** (para) edge para: Jesus' answer to the synagogue ruler, one exchange 14–16 (NRSVue none)
    **Apply:** `Luke.13.15` la: `\p \v 15` → `\v 15`

503. **13:24** (para,punct) edge para: answer to 13:23's question, no break (NRSVue none); parenthesis (paren flag) by commas, relative quī marked off
    **Apply:** `Luke.13.24` la: `\p \v 24` → `\v 24`
    **Apply:** `Luke.13.24` la: `multī (ut` → `multī, ut`
    **Apply:** `Luke.13.24` la: `sciātis)` → `sciātis,`

504. **13:26** (para,quote) edge para: one exchange 25–27 inside the speech (NRSVue none); reopening “ goes
    **Apply:** `Luke.13.26` la: `\p \v 26 “Tum` → `\v 26 Tum`

505. **13:27** (para,quote,punct) edge para: same exchange (NRSVue none), reopening “ goes; ! after a command and vocative → .
    **Apply:** `Luke.13.27` la: `\p \v 27 “Ait` → `\v 27 Ait`
    **Apply:** `Luke.13.27` la: `maleficī!’` → `maleficī.’`

506. **13:32** (para,punct) edge para: answer to the Pharisees, one exchange 31–33 (NRSVue none); no comma before the accusative and infinitive
    **Apply:** `Luke.13.32` la: `\p \v 32` → `\v 32`
    **Apply:** `Luke.13.32` la: `vulpī,` → `vulpī`

507. **13:34** (punct) edge: ! moved from the vocative to the exclamation quotiēns … voluistis (NRSVue exclaims there)
    **Apply:** `Luke.13.34` la: `lapidās! Quotiēns` → `lapidās, quotiēns`
    **Apply:** `Luke.13.34` la: `voluistis.` → `voluistis!`

508. **13:35** (form) edge: dēserta = TR ἔρημος, SBLGNT omits (NRSVue footnote); bracketed per decision 52
    **Apply:** `Luke.13.35` la: `dēserta` → `[dēserta]`

509. **14:10** (punct) edge: cum and relative clauses marked off (the relative is vēnerit's subject)
    **Apply:** `Luke.14.10` la: `ut` → `ut,`
    **Apply:** `Luke.14.10` la: `vēnerit` → `vēnerit,`
    **Apply:** `Luke.14.10` la: `eōs` → `eōs,`

510. **15:17** (punct) after-? flag: quam multī exclaims (how many!), ? → !, capital Et (edge: or one exclamation, circumfluunt, et ego famē pereō!)
    **Apply:** `Luke.15.17` la: `circumfluunt? et` → `circumfluunt! Et`

511. **15:18** (punct) et … et without comma; edge: verse-final colon → , since 15:19 ita, ut is its consequence (as 15:21)
    **Apply:** `Luke.15.18` la: `cælum,` → `cælum`
    **Apply:** `Luke.15.18` la: `peccāvī:` → `peccāvī,`

512. **15:19** (punct) edge: ita lower case after 15:18; dignus, quī; colon before a new command → .
    **Apply:** `Luke.15.19` la: `Ita,` → `ita,`
    **Apply:** `Luke.15.19` la: `dignus` → `dignus,`
    **Apply:** `Luke.15.19` la: `fīlius: ūtere` → `fīlius. Ūtere`

513. **16:4** (punct) indirect question and completing relative (sint, quī) marked off; edge: no comma after ut before the cum clause, by analogy with the ablative-absolute rule
    **Apply:** `Luke.16.4` la: `Sciō` → `Sciō,`
    **Apply:** `Luke.16.4` la: `sint` → `sint,`

514. **17:7** (para) edge: new parable (servant) after the mustard-seed saying, NRSVue breaks; v6 already left open, so “ reopens
    **Apply:** `Luke.17.7` la: `\v 7 Quis` → `\p \v 7 “Quis`

515. **17:8** (punct) relative marked off; colon → ; edge: Ac nōn potius … dīcat is a direct question (Greek ends ;), so ? after the closing quote
    **Apply:** `Luke.17.8` la: `‘Parā` → `‘Parā,`
    **Apply:** `Luke.17.8` la: `biberō:` → `biberō;`
    **Apply:** `Luke.17.8` la: `tū.’` → `tū’?`

516. **18:11** (punct) comma after the vocative; edge: colon before aut etiam quālis → , (no finite verb, not an explanation)
    **Apply:** `Luke.18.11` la: `‘Deus` → `‘Deus,`
    **Apply:** `Luke.18.11` la: `adulterī:` → `adulterī,`

517. **19:4** (punct) colon → ; before a nam reason (edge: colon of explanation?)
    **Apply:** `Luke.19.4` la: `vidēret:` → `vidēret;`

518. **19:5** (punct) colon → ; before the enim reason (edge, as 19:4)
    **Apply:** `Luke.19.5` la: `properē:` → `properē;`

519. **19:17** (punct) colon after the vocative → ; (edge: or .)
    **Apply:** `Luke.19.17` la: `serve:` → `serve;`

520. **19:26** (punct) colon after inquit → ; (contrast, not speech; edge)
    **Apply:** `Luke.19.26` la: `inquit:` → `inquit;`

521. **19:29** (para punct) new place: \p (NRSVue 29; edge, 19:28 left a one-sentence paragraph); relative marked off
    **Apply:** `Luke.19.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Luke.19.29` la: `montem` → `montem,`

522. **19:38** (punct) colon → ; between two acclamations (edge)
    **Apply:** `Luke.19.38` la: `Dominī:\qt*` → `Dominī;\qt*`

523. **19:42** (punct) ō exclaims: colon → ! and capital (edge)
    **Apply:** `Luke.19.42` la: `forent: sed` → `forent! Sed`

524. **19:47** (para punct) \p: summary turns (NRSVue 47; edge); verse-final colon → . (19:48 Sed begins a sentence)
    **Apply:** `Luke.19.47` la: `\v 47` → `\p \v 47`
    **Apply:** `Luke.19.47` la: `prīmāriī:` → `prīmāriī.`

525. **20:6** (punct) no comma before acc. + inf.; colon → ; before the enim reason (edge, as 19:4)
    **Apply:** `Luke.20.6` la: `lapidābit:` → `lapidābit;`
    **Apply:** `Luke.20.6` la: `eī,` → `eī`

526. **20:14** (punct) no comma between subject and verb (bare ablative absolute); colon → ; (consequence; edge)
    **Apply:** `Luke.20.14` la: `vīsō,` → `vīsō`
    **Apply:** `Luke.20.14` la: `hērēs:` → `hērēs;`

527. **20:20** (para) new episode (the tribute question): \p, NRSVue 20 (edge)
    **Apply:** `Luke.20.20` la: `\v 20` → `\p \v 20`

528. **20:23** (punct) participle phrase marked off; colon before the bracket removed so the verse reads without it (edge)
    **Apply:** `Luke.20.23` la: `ille` → `ille,`
    **Apply:** `Luke.20.23` la: `intellegēns:` → `intellegēns,`

529. **20:46** (punct) no commas in the et … et list; verse-final colon → . (20:47 Quī begins a sentence; edge)
    **Apply:** `Luke.20.46` la: `salūtātiōnēs,` → `salūtātiōnēs`
    **Apply:** `Luke.20.46` la: `sessiōnēs,` → `sessiōnēs`
    **Apply:** `Luke.20.46` la: `amant:` → `amant.`

530. **21:3** (punct) no comma before acc. + inf.; colon since Hoc leads up to it (edge: or no stop)
    **Apply:** `Luke.21.3` la: `dīcō,` → `dīcō:`

531. **21:8** (note punct) R: in the Greek the impostors say the time is near; the Latin reads as Jesus' own word (edge: needed?); colon → ;
    **Apply:** `Luke.21.8` la: `dīcant:` → `dīcant;`
    **Apply:** `Luke.21.8` la: `īnstat.` → `īnstat\f + \fr 21:8 \ft Græcē λέγοντες· Ἐγώ εἰμι καί· Ὁ καιρὸς ἤγγικεν, ‘dīcentēs: Ego sum, et: Tempus īnstat’.\f*.`

532. **21:9** (punct quote) colon → ; (enim; edge as 19:4); colon → , before sed; speech runs on into the new paragraph at 21:10 (its own inquiēbat): ” removed
    **Apply:** `Luke.21.9` la: `expavēscere:` → `expavēscere;`
    **Apply:** `Luke.21.9` la: `fierī:` → `fierī,`
    **Apply:** `Luke.21.9` la: `erit.”` → `erit.`

533. **21:12** (para quote) new section (persecutions before the end): \p reopened with “, NRSVue 12 (edge); verse-final colon → . (21:13 Id quod begins a sentence)
    **Apply:** `Luke.21.12` la: `\v 12 Sed` → `\p \v 12 “Sed`
    **Apply:** `Luke.21.12` la: `perdūcēminī:` → `perdūcēminī.`

534. **21:26** (punct) colon → ; before nam (edge, as 19:4)
    **Apply:** `Luke.21.26` la: `exanimentur:` → `exanimentur;`

535. **21:32** (punct) no comma before acc. + inf.; colon as in 21:3 (edge)
    **Apply:** `Luke.21.32` la: `cōnfirmō,` → `cōnfirmō:`

536. **21:37** (para punct) the discourse ends, narrative summary: \p (NRSVue 37; edge); colon → ; (contrast)
    **Apply:** `Luke.21.37` la: `\v 37` → `\p \v 37`
    **Apply:** `Luke.21.37` la: `fānō:` → `fānō;`

537. **22:8** (form) pascha → Pascha as in 22:1, 7, 11, 13 (edge: Castellio may print lowercase)
    **Apply:** `Luke.22.8` la: `pascha,` → `Pascha,`

538. **22:16** (punct) comma before acc. + inf. → colon, hoc anticipating it (edge: or no stop)
    **Apply:** `Luke.22.16` la: `habētōte,` → `habētōte:`

539. **22:27** (punct) capitals after ? (edge: Quī accumbit … could instead join the first question with a comma, as the Greek)
    **Apply:** `Luke.22.27` la: `quī accumbit,` → `Quī accumbit,`
    **Apply:** `Luke.22.27` la: `nōnne` → `Nōnne`

540. **22:31** (note) TR alone Εἶπε δὲ ὁ Κύριος; SBLGNT and NRSVue lack it → bracketed (decision 52) (edge: whether the speech-introduction is bracketed)
    **Apply:** `Luke.22.31` la: `Dīxit` → `[Dīxit`
    **Apply:** `Luke.22.31` la: `Dominus:` → `Dominus:]`

541. **22:35** (para) new turn (Cēterum, new topic after Peter's exchange); NRSVue breaks here (edge)
    **Apply:** `Luke.22.35` la: `\v 35` → `\p \v 35`

542. **22:64** (punct) indirect question marked off (edge: quis sit quī may read as one phrase)
    **Apply:** `Luke.22.64` la: `“Dīvīnā` → `“Dīvīnā,`
    **Apply:** `Luke.22.64` la: `sit quī` → `sit, quī`

543. **23:8** (punct) ablative absolute marked off; parentheses → commas round the quod clause (edge: the parentheses could stay)
    **Apply:** `Luke.23.8` la: `Hērōdēs` → `Hērōdēs,`
    **Apply:** `Luke.23.8` la: `cuperet (quod` → `cuperet, quod`
    **Apply:** `Luke.23.8` la: `audiēbat)` → `audiēbat,`

544. **23:30** (punct) colon before each quotation (edge: Castellio's commas may stay in so short a frame)
    **Apply:** `Luke.23.30` la: `montibus,` → `montibus:`
    **Apply:** `Luke.23.30` la: `collibus,` → `collibus:`

545. **23:35** (note) cum iīs = TR alone σὺν αὐτοῖς; SBLGNT and NRSVue lack it → bracketed (decision 52) (edge)
    **Apply:** `Luke.23.35` la: `cum iīs` → `[cum iīs]`

546. **23:39** (slip,para) S: subject ūnus and dīcēns singular, Greek ἐβλασφήμει; 1573 and Wikisource maledicebant (edge: 1573 prints it); new paragraph for the thieves' exchange, as the NRSVue (edge)
    **Apply:** `Luke.23.39` la: `\v 39` → `\p \v 39`
    **Apply:** `Luke.23.39` la: `maledīcēbant,` → `maledīcēbat,`

547. **23:42** (note) Κύριε TR alone; SBLGNT and NRSVue lack it → bracketed (decision 52) (edge)
    **Apply:** `Luke.23.42` la: `meī, Domine,”` → `meī[, Domine],”`

548. **23:48** (punct) relative clause and participle phrase marked off (edge: heavy; quæ facta forent is the object)
    **Apply:** `Luke.23.48` la: `videntēs` → `videntēs,`
    **Apply:** `Luke.23.48` la: `pectora` → `pectora,`

549. **24:3** (punct,note) verse-final colon → . (v4 Atque begins a sentence); Dominī Jēsū = TR τοῦ Κυρίου Ἰησοῦ, SBLGNT lacks it (NRSVue keeps "of the Lord Jesus", notes some manuscripts) → bracketed? (edge)
    **Apply:** `Luke.24.3` la: `Dominī Jēsū` → `[Dominī Jēsū]`
    **Apply:** `Luke.24.3` la: `invēnērunt:` → `invēnērunt.`

550. **24:5** (punct) no comma before et joining the two participles; capital after ? (edge: Castellio splits the one Greek question; could be one: Quid quæritis vīventem inter mortuōs?)
    **Apply:** `Luke.24.5` la: `perterritās,` → `perterritās`
    **Apply:** `Luke.24.5` la: `vīventem` → `Vīventem`

551. **24:22** (punct) colon → ; before the connecting relative (edge: or . Quæ)
    **Apply:** `Luke.24.22` la: `nōs:` → `nōs;`

552. **24:44** (punct,para) relative clause marked off; no commas before -que/et in the list; new paragraph (a new speech, NRSVue breaks here) (edge)
    **Apply:** `Luke.24.44` la: `\v 44` → `\p \v 44`
    **Apply:** `Luke.24.44` la: `sunt` → `sunt,`
    **Apply:** `Luke.24.44` la: `lēge, Vātibusque,` → `lēge Vātibusque`
    **Apply:** `Luke.24.44` la: `Psalmīs,` → `Psalmīs`

553. **24:48** (slip) versification: et ego … missūrus renders the Greek and KJV v49 (ἐγὼ ἐξαποστέλλω), here in v48 → moved to v49
    **Apply:** `Luke.24.48` la: `estis, et ego sum vōbīs Patris meī prōmissum missūrus.` → `estis,`

554. **24:49** (slip) versification: et ego … missūrus moved from v48, where it stood; G and KJV have it in v49
    **Apply:** `Luke.24.49` la: `49` → `49 et ego sum vōbīs Patris meī prōmissum missūrus.`
