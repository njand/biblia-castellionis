# Deut: the final audit's changes

Built by `python -m pipeline audit Deut --proposals` from the readers' verses (`data/review/audit/Deut/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **5:8** (para,quote) Ten Commandments one each (NRSVue 6–7, 8–10); speech reopens “
    **Apply:** `Deut.5.8` la: `\v 8 Nē` → `\p \v 8 “Nē`

2. **5:11** (para,quote,punct) commandment, own paragraph, reopens “; colon → ; before enim
    **Apply:** `Deut.5.11` la: `\v 11 Jōvæ` → `\p \v 11 “Jōvæ`
    **Apply:** `Deut.5.11` la: `adhibētō:` → `adhibētō;`

3. **5:12** (para,quote,punct) commandment, own paragraph (12–15), reopens “; colon → , before quemadmodum clause
    **Apply:** `Deut.5.12` la: `\v 12 Diem` → `\p \v 12 “Diem`
    **Apply:** `Deut.5.12` la: `mementō:` → `mementō,`

4. **5:16** (para,quote,punct) commandment, own paragraph, reopens “; colon → , before ut; no comma after ut; et … et of short phrases
    **Apply:** `Deut.5.16` la: `\v 16 Patrem` → `\p \v 16 “Patrem`
    **Apply:** `Deut.5.16` la: `tuus: ut,` → `tuus, ut`
    **Apply:** `Deut.5.16` la: `vīvās,` → `vīvās`

5. **5:17** (para,quote) commandment, own paragraph (NRSVue), reopens “
    **Apply:** `Deut.5.17` la: `\v 17 Nē` → `\p \v 17 “Nē`

6. **5:18** (para,quote) commandment, own paragraph (NRSVue), reopens “
    **Apply:** `Deut.5.18` la: `\v 18 Nēve` → `\p \v 18 “Nēve`

7. **5:19** (para,quote) commandment, own paragraph (NRSVue), reopens “
    **Apply:** `Deut.5.19` la: `\v 19 Nēve` → `\p \v 19 “Nēve`

8. **5:20** (para,quote) commandment, own paragraph (NRSVue), reopens “
    **Apply:** `Deut.5.20` la: `\v 20 Nēve` → `\p \v 20 “Nēve`

9. **5:21** (para,quote) commandment(s) own paragraph; inner break at the second Nēve (Hebrew ס, NRSVue break), each reopening “
    **Apply:** `Deut.5.21` la: `\v 21 Nēve alterīus` → `\p \v 21 “Nēve alterīus`
    **Apply:** `Deut.5.21` la: `concupīscitō. Nēve alterīus` → `concupīscitō. \p “Nēve alterīus`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

10. **1:6** (punct) no comma before the accusative and infinitive; verse-final colon (no speech) → , before jussitque (1:7)
    **Apply:** `Deut.1.6` la: `Hōrēbō,` → `Hōrēbō`
    **Apply:** `Deut.1.6` la: `mānsisse:` → `mānsisse,`

11. **1:7** (punct) no comma in a tum … tum list of single words, nor before et joining two places
    **Apply:** `Deut.1.7` la: `campestria,` → `campestria`
    **Apply:** `Deut.1.7` la: `montāna,` → `montāna`
    **Apply:** `Deut.1.7` la: `convallium,` → `convallium`
    **Apply:** `Deut.1.7` la: `merīdiāna,` → `merīdiāna`
    **Apply:** `Deut.1.7` la: `Chananæam,` → `Chananæam`

12. **1:8** (punct) colon (consequence, no explanation) → ;; no comma before the accusative and infinitive nor inside et … et
    **Apply:** `Deut.1.8` la: `concēdere:` → `concēdere;`
    **Apply:** `Deut.1.8` la: `jūrāsset,` → `jūrāsset`
    **Apply:** `Deut.1.8` la: `ipsīs,` → `ipsīs`

13. **1:9** (punct) no comma before the accusative and infinitive
    **Apply:** `Deut.1.9` la: `vōbīs,` → `vōbīs`

14. **1:10** (punct) verse-final colon (no explanation) → ; before optāre quidem (1:11)
    **Apply:** `Deut.1.10` la: `æquārētis:` → `æquārētis;`

15. **1:11** (punct) verse-final colon → ; before mē certē (1:12)
    **Apply:** `Deut.1.11` la: `prōmīsisset:` → `prōmīsisset;`

16. **1:14** (punct) no comma before the infinitive clause; the cum clause closed by a comma, not a colon, before dēlēgī (1:15)
    **Apply:** `Deut.1.14` la: `respondissētis,` → `respondissētis`
    **Apply:** `Deut.1.14` la: `placēre:` → `placēre,`

17. **1:15** (punct) verse-final colon (no explanation) → ; before præcēpīque (1:16)
    **Apply:** `Deut.1.15` la: `tribūnōs:` → `tribūnōs;`

18. **1:16** (punct) no semicolon before the dependent nēve clause (1:17) continuing the ut clause
    **Apply:** `Deut.1.16` la: `jūdicārent;` → `jūdicārent,`

19. **1:17** (punct) colon (new instruction, no explanation) → ;; no comma before comparative quam
    **Apply:** `Deut.1.17` la: `esse:` → `esse;`
    **Apply:** `Deut.1.17` la: `difficiliōrēs,` → `difficiliōrēs`
    **Apply:** `Deut.1.17` la: `sē,` → `sē`

20. **1:19** (punct) colon (no explanation) → ;
    **Apply:** `Deut.1.19` la: `præcēperat:` → `præcēperat;`

21. **1:20** (punct) no comma before the accusative and infinitive
    **Apply:** `Deut.1.20` la: `dēmōnstrāvī,` → `dēmōnstrāvī`

22. **1:21** (punct) no comma before the accusative and infinitive; colon (consequence) → ;
    **Apply:** `Deut.1.21` la: `ostendīque,` → `ostendīque`
    **Apply:** `Deut.1.21` la: `illam:` → `illam;`

23. **1:25** (punct) colon → ;; no comma before the accusative and infinitive
    **Apply:** `Deut.1.25` la: `terræ:` → `terræ;`
    **Apply:** `Deut.1.25` la: `retulērunt,` → `retulērunt`

24. **1:26** (punct) participle phrase marked off both sides; verse-final colon → ; before et (1:27)
    **Apply:** `Deut.1.26` la: `vōs` → `vōs,`
    **Apply:** `Deut.1.26` la: `inrītāstis:` → `inrītāstis;`

25. **1:27** (punct) no comma before the accusative and infinitive; verse-final colon → ; before nunc nescīre (1:28)
    **Apply:** `Deut.1.27` la: `dictitābātis,` → `dictitābātis`
    **Apply:** `Deut.1.27` la: `addīceret:` → `addīceret;`

26. **1:28** (punct) colons (no explanation) → ;; no comma before the accusative and infinitive nor before et joining two adjectives
    **Apply:** `Deut.1.28` la: `verterētis:` → `verterētis;`
    **Apply:** `Deut.1.28` la: `retulissent,` → `retulissent`
    **Apply:** `Deut.1.28` la: `potentiōrem:` → `potentiōrem;`
    **Apply:** `Deut.1.28` la: `maximās,` → `maximās`
    **Apply:** `Deut.1.28` la: `mūnītās:` → `mūnītās;`

27. **1:31** (punct) colon before the dependent dōnec clause → ,
    **Apply:** `Deut.1.31` la: `fēcissētis:` → `fēcissētis,`

28. **1:33** (punct) colon (contrast, no explanation) → ;; brackets kept (purpose clause the sentence can lose; flag)
    **Apply:** `Deut.1.33` la: `vidērētis:` → `vidērētis;`

29. **1:38** (punct) colon (no explanation) → ;
    **Apply:** `Deut.1.38` la: `veniet:` → `veniet;`

30. **1:39** (punct) indirect question marked off; no comma between subject iī and verb; colon → ;
    **Apply:** `Deut.1.39` la: `hodiē` → `hodiē,`
    **Apply:** `Deut.1.39` la: `iī,` → `iī`
    **Apply:** `Deut.1.39` la: `pervenient:` → `pervenient;`

31. **1:41** (punct) reported speech: no colon or comma before the accusative and infinitive, none before et sharing esse
    **Apply:** `Deut.1.41` la: `respondistis:` → `respondistis`
    **Apply:** `Deut.1.41` la: `vōs,` → `vōs`

32. **1:42** (punct) colon before the dependent nē clause → ,; no comma after nē before the nested cum clause
    **Apply:** `Deut.1.42` la: `dehortārer: nē,` → `dehortārer, nē`

33. **1:45** (punct) colon (contrast, no explanation) → ;
    **Apply:** `Deut.1.45` la: `Jōvam:` → `Jōvam;`

34. **1:46** (para,punct) para: NRSVue 1:46 (the desert years; new time, the sentence runs into 2:1); the cum clause closed by a comma, not a colon
    **Apply:** `Deut.1.46` la: `\v 46` → `\p \v 46`
    **Apply:** `Deut.1.46` la: `Cadem:` → `Cadem,`

35. **2:3** (punct) verse-final colon (no explanation) → ; before mihique (2:4)
    **Apply:** `Deut.2.3` la: `aquilōnem:` → `aquilōnem;`

36. **2:4** (punct) no comma after ut before the nested cum clause; the cum clause closed by a comma, not a colon
    **Apply:** `Deut.2.4` la: `ut,` → `ut`
    **Apply:** `Deut.2.4` la: `metuerent:` → `metuerent,`

37. **2:5** (punct) colon before the dependent quippe cum clause → ,
    **Apply:** `Deut.2.5` la: `datūrum:` → `datūrum,`

38. **2:7** (punct) colon inside the relative clause (quī … cūrāvisset … adfuisset) → ,
    **Apply:** `Deut.2.7` la: `annōs:` → `annōs,`

39. **2:9** (punct) before enim giving a reason: ;; no semicolon before the dependent ut quī clause
    **Apply:** `Deut.2.9` la: `oppugnārēmus:` → `oppugnārēmus;`
    **Apply:** `Deut.2.9` la: `datūrum;` → `datūrum,`

40. **2:10** (punct) no comma in a tum … tum list of single words
    **Apply:** `Deut.2.10` la: `magnitūdine,` → `magnitūdine`
    **Apply:** `Deut.2.10` la: `multitūdine,` → `multitūdine`

41. **2:12** (punct) colon (contrast) → ;
    **Apply:** `Deut.2.12` la: `Hōriōs:` → `Hōriōs;`

42. **2:14** (punct) verse-final colon → , before the relative cujus (2:15)
    **Apply:** `Deut.2.14` la: `Jōva:` → `Jōva,`

43. **2:27** (punct) verse-final colon → ; between the two requests (items with commas of their own)
    **Apply:** `Deut.2.27` la: `dēflexūrīs:` → `dēflexūrīs;`

44. **2:29** (punct) colon before the dependent dōnec clause → ,
    **Apply:** `Deut.2.29` la: `incolæ:` → `incolæ,`

45. **2:30** (punct) colon before the ablative absolute and before the dependent quemadmodum clause → ,; no comma before atque joining two participles
    **Apply:** `Deut.2.30` la: `dare:` → `dare,`
    **Apply:** `Deut.2.30` la: `dūrante,` → `dūrante`
    **Apply:** `Deut.2.30` la: `daret:` → `daret,`

46. **2:31** (punct) no comma before the accusative and infinitive; colon (consequence) → ;
    **Apply:** `Deut.2.31` la: `ostendit,` → `ostendit`
    **Apply:** `Deut.2.31` la: `fīnibus:` → `fīnibus;`

47. **2:32** (punct) the cum clause closed by a comma, not a colon, before eum … dēbellāvit (2:33)
    **Apply:** `Deut.2.32` la: `committendum:` → `committendum,`

48. **3:1** (punct) the cum clause closed by a comma, not a colon
    **Apply:** `Deut.3.1` la: `convertissēmus:` → `convertissēmus,`

49. **3:2** (punct) before nam giving a reason: ;
    **Apply:** `Deut.3.2` la: `timērēmus:` → `timērēmus;`

50. **3:7** (punct) no comma before -que joining two objects of one verb
    **Apply:** `Deut.3.7` la: `omnia,` → `omnia`

51. **3:14** (punct) no comma before et joining two names that share cōnfīnium
    **Apply:** `Deut.3.14` la: `Gessūris,` → `Gessūris`

52. **3:16** (punct) verse-final colon inside the list of what was given (3:17 plānitiem etiam …) → ,
    **Apply:** `Deut.3.16` la: `cōnfīniō:` → `cōnfīniō,`

53. **3:18** (punct) no comma before the accusative and infinitive; verse-final ; → , before the ablative absolute tantum fēminīs … remanentibus (3:19)
    **Apply:** `Deut.3.18` la: `dēmōnstrāvī,` → `dēmōnstrāvī`
    **Apply:** `Deut.3.18` la: `præcēderētis;` → `præcēderētis,`

54. **3:19** (punct) parenthesis (flag) → commas round the relative clause, as Acts 24:15
    **Apply:** `Deut.3.19` la: `pecore (quod` → `pecore, quod`
    **Apply:** `Deut.3.19` la: `sciēbam)` → `sciēbam,`

55. **3:21** (punct) colon (consequence) → ;
    **Apply:** `Deut.3.21` la: `essētis:` → `essētis;`

56. **3:24** (punct) no comma in a neque … neque pair of short phrases; brackets kept (flag: the postquam clause is an aside the sentence can lose)
    **Apply:** `Deut.3.24` la: `cælō,` → `cælō`

57. **3:27** (punct) before enim giving a reason: ;
    **Apply:** `Deut.3.27` la: `oculīs:` → `oculīs;`

58. **3:28** (punct) before enim giving a reason: ;
    **Apply:** `Deut.3.28` la: `cōnfirmārem:` → `cōnfirmārem;`

59. **4:3** (punct) colon → ; before nam; verse-final colon → , (4:4's cum clause completes the sentence)
    **Apply:** `Deut.4.3` la: `Baalphegōrem:` → `Baalphegōrem;`
    **Apply:** `Deut.4.3` la: `vester:` → `vester,`

60. **4:5** (punct) no comma before acc. + inf.; ; → , before the ut clause
    **Apply:** `Deut.4.5` la: `Scītōte,` → `Scītōte`
    **Apply:** `Deut.4.5` la: `præcēpit;` → `præcēpit,`

61. **4:6** (punct) no comma after ut before its ablative absolute; none before acc. + inf.
    **Apply:** `Deut.4.6` la: `ut,` → `ut`
    **Apply:** `Deut.4.6` la: `fateantur,` → `fateantur`

62. **4:8** (punct) no comma before comparative quam (tam … quam)
    **Apply:** `Deut.4.8` la: `habeat,` → `habeat`

63. **4:11** (punct) verse-final colon → ; (4:12 vōsque … adlocūtus est is a coordinated main clause)
    **Apply:** `Deut.4.11` la: `ārdēret:` → `ārdēret;`

64. **4:15** (punct) no comma after nē before its nested cum clause
    **Apply:** `Deut.4.15` la: `nē,` → `nē`

65. **4:19** (punct) no comma after Nēve before nested cum clause; none before atque joining two gerundives; verse-final colon → . (4:20 can begin a sentence)
    **Apply:** `Deut.4.19` la: `Nēve,` → `Nēve`
    **Apply:** `Deut.4.19` la: `adōranda,` → `adōranda`
    **Apply:** `Deut.4.19` la: `impertīvit:` → `impertīvit.`

66. **4:20** (punct) capital after 4:19's new full stop (connecting relative)
    **Apply:** `Deut.4.20` la: `quī` → `Quī`

67. **4:22** (punct) colon → ; before at (contrast of main clauses)
    **Apply:** `Deut.4.22` la: `trānsībō:` → `trānsībō;`

68. **4:25** (punct) verse-final colon → , (sī clause before its main clause in 4:26)
    **Apply:** `Deut.4.25` la: `inrītāveritis:` → `inrītāveritis,`

69. **4:26** (punct) no comma before acc. + inf.
    **Apply:** `Deut.4.26` la: `testor,` → `testor`

70. **4:28** (punct) neque … neque list of single words: no commas
    **Apply:** `Deut.4.28` la: `vidēbunt,` → `vidēbunt`
    **Apply:** `Deut.4.28` la: `audient,` → `audient`
    **Apply:** `Deut.4.28` la: `comedent,` → `comedent`

71. **4:29** (punct) colon → , before the sī clause; no comma before -que joining two ablatives
    **Apply:** `Deut.4.29` la: `inveniētis:` → `inveniētis,`
    **Apply:** `Deut.4.29` la: `pectore,` → `pectore`

72. **4:32** (punct) colon → ; between two main clauses
    **Apply:** `Deut.4.32` la: `terrīs:` → `terrīs;`

73. **4:35** (punct) no comma before acc. + inf.
    **Apply:** `Deut.4.35` la: `intellegātis,` → `intellegātis`

74. **4:36** (punct) colon → ; between main clauses
    **Apply:** `Deut.4.36` la: `grātiā:` → `grātiā;`

75. **4:37** (punct) colon → , closing the quoniam clause before its main verb
    **Apply:** `Deut.4.37` la: `ēlēgerit:` → `ēlēgerit,`

76. **4:38** (punct) no comma before comparative quam (nor after its short clause); ; → , (vōsque … dōnāret continues the ut clause)
    **Apply:** `Deut.4.38` la: `potentiōrēs,` → `potentiōrēs`
    **Apply:** `Deut.4.38` la: `estis,` → `estis`
    **Apply:** `Deut.4.38` la: `exigeret;` → `exigeret,`

77. **4:39** (punct) no comma before acc. + inf.; et … et of short phrases without comma
    **Apply:** `Deut.4.39` la: `revocāte,` → `revocāte`
    **Apply:** `Deut.4.39` la: `cælō,` → `cælō`

78. **5:1** (punct) ablative absolute marked off both sides; no comma before et joining two gerundives
    **Apply:** `Deut.5.1` la: `ergō` → `ergō,`
    **Apply:** `Deut.5.1` la: `vōbīs,` → `vōbīs`

79. **5:3** (punct) colon → , before sed
    **Apply:** `Deut.5.3` la: `hoc:` → `hoc,`

80. **5:5** (punct) participle phrase marked off both sides
    **Apply:** `Deut.5.5` la: `vōs igne` → `vōs, igne`

81. **5:9** (punct) verse-final colon → ; (5:10 benignē autem faciō, contrast)
    **Apply:** `Deut.5.9` la: `meī:` → `meī;`

82. **5:10** (punct) no comma before -que joining two participles
    **Apply:** `Deut.5.10` la: `amantibus,` → `amantibus`

83. **5:15** (punct) no comma before acc. + inf.; colon → , inside the acc. + inf. chain
    **Apply:** `Deut.5.15` la: `meminerīs,` → `meminerīs`
    **Apply:** `Deut.5.15` la: `esse:` → `esse,`

84. **5:24** (punct) colon → ; between main clauses
    **Apply:** `Deut.5.24` la: `audīvimus:` → `audīvimus;`

85. **5:26** (punct) ablative absolute closed by comma; brackets kept (aside the sentence can lose)
    **Apply:** `Deut.5.26` la: `vītā` → `vītā,`

86. **6:7** (punct) colons → ; between main clauses
    **Apply:** `Deut.6.7` la: `inculcātōte:` → `inculcātōte;`
    **Apply:** `Deut.6.7` la: `loquiminī:` → `loquiminī;`

87. **6:8** (punct) colons → ; between main clauses
    **Apply:** `Deut.6.8` la: `adligātōte:` → `adligātōte;`
    **Apply:** `Deut.6.8` la: `habētōte:` → `habētōte;`

88. **6:9** (punct) no comma before et joining two datives
    **Apply:** `Deut.6.9` la: `postibus,` → `postibus`

89. **6:10** (punct) detached apposition marked off; verse-final colon → , (the list runs on into 6:11)
    **Apply:** `Deut.6.10` la: `vestrīs` → `vestrīs,`
    **Apply:** `Deut.6.10` la: `Jācōbō` → `Jācōbō,`
    **Apply:** `Deut.6.10` la: `ædificāstis:` → `ædificāstis,`

90. **6:11** (punct) ; between list items with their own commas; colon → , before cumque; final colon → , (cum clause before its main verb in 6:12)
    **Apply:** `Deut.6.11` la: `excīdistis:` → `excīdistis;`
    **Apply:** `Deut.6.11` la: `cōnsēvistis:` → `cōnsēvistis,`
    **Apply:** `Deut.6.11` la: `comēderitis:` → `comēderitis,`

91. **6:14** (punct) verse-final colon → , before 6:15's nē clause
    **Apply:** `Deut.6.14` la: `nātiōnum:` → `nātiōnum,`

92. **6:16** (punct) ; → , before the dependent quemadmodum clause
    **Apply:** `Deut.6.16` la: `temptātōte;` → `temptātōte,`

93. **6:18** (punct) relative clause closed by comma before facitōte
    **Apply:** `Deut.6.18` la: `placet` → `placet,`

94. **6:21** (punct) verse-final colon → ; (6:22 quī Jōva … is a connecting relative continuing the reported answer)
    **Apply:** `Deut.6.21` la: `manū:` → `manū;`

95. **6:25** (punct) colon → , between two acc. + inf. members joined by ac
    **Apply:** `Deut.6.25` la: `indicārī:` → `indicārī,`

96. **7:2** (punct) the cum clause (7:1–2) closed by a comma, not a colon, before the main clause
    **Apply:** `Deut.7.2` la: `dederit:` → `dederit,`

97. **7:4** (punct) colon (consequence, no explanation) → ;
    **Apply:** `Deut.7.4` la: `abdūcent:` → `abdūcent;`

98. **7:5** (punct) first colon introduces the list; colons between the asyndetic list items → ,
    **Apply:** `Deut.7.5` la: `dīruitōte:` → `dīruitōte,`
    **Apply:** `Deut.7.5` la: `perfringitōte:` → `perfringitōte,`
    **Apply:** `Deut.7.5` la: `succīditōte:` → `succīditōte,`

99. **7:7** (punct) colon before the dependent cum clause → ,
    **Apply:** `Deut.7.7` la: `Jōva:` → `Jōva,`

100. **7:9** (punct) verse-final colon → ; before rūrsumque (7:10), members with commas of their own
    **Apply:** `Deut.7.9` la: `stirpēs:` → `stirpēs;`

101. **7:12** (punct) the sī clause closed by a comma, not a colon
    **Apply:** `Deut.7.12` la: `tenueritis:` → `tenueritis,`

102. **7:13** (punct) colon (no explanation) → ; between members with commas of their own
    **Apply:** `Deut.7.13` la: `augeat:` → `augeat;`

103. **7:15** (punct) no comma before et joining two objects of one verb; Castellio's brackets stay (aside)
    **Apply:** `Deut.7.15` la: `morbōs,` → `morbōs`

104. **7:16** (punct) colon before nam → ;
    **Apply:** `Deut.7.16` la: `colitōte:` → `colitōte;`

105. **7:17** (punct) no comma before the acc. + inf. nor before comparative quam; the sī clause closed by a comma, not a colon, before nē timuerītis (7:18)
    **Apply:** `Deut.7.17` la: `vēnerit,` → `vēnerit`
    **Apply:** `Deut.7.17` la: `illās,` → `illās`
    **Apply:** `Deut.7.17` la: `dēbellārī:` → `dēbellārī,`

106. **7:18** (punct) colon (no explanation) → ;; no comma before atque joining two phrases of one verb; verse-final colon → , before the apposition mīrācula (7:19)
    **Apply:** `Deut.7.18` la: `eās:` → `eās;`
    **Apply:** `Deut.7.18` la: `Pharaōnem,` → `Pharaōnem`
    **Apply:** `Deut.7.18` la: `vestrīs:` → `vestrīs,`

107. **7:19** (punct) no commas in an et … et list of short phrases
    **Apply:** `Deut.7.19` la: `mōnstra,` → `mōnstra`
    **Apply:** `Deut.7.19` la: `validam,` → `validam`

108. **7:20** (punct) no comma before et joining two genitives; verse-final colon → ; before nē illōs formīdāverītis (7:21)
    **Apply:** `Deut.7.20` la: `reliquōrum,` → `reliquōrum`
    **Apply:** `Deut.7.20` la: `latuerint:` → `latuerint;`

109. **7:21** (punct) no comma before et joining two adjectives
    **Apply:** `Deut.7.21` la: `magnus,` → `magnus`

110. **7:22** (punct) no semicolon before the dependent nē clause → ,
    **Apply:** `Deut.7.22` la: `cōnficere;` → `cōnficere,`

111. **7:25** (punct) colon before nam → ;
    **Apply:** `Deut.7.25` la: `offendātis:` → `offendātis;`

112. **7:26** (punct) colon (contrast, no explanation) → ; before sed
    **Apply:** `Deut.7.26` la: `est:` → `est;`

113. **8:1** (punct) no semicolon before the dependent ut clauses → ,
    **Apply:** `Deut.8.1` la: `exsequendam;` → `exsequendam,`
    **Apply:** `Deut.8.1` la: `crēscātis;` → `crēscātis,`

114. **8:2** (punct) no semicolon before the dependent ut clause → ,; no comma before an
    **Apply:** `Deut.8.2` la: `ductāvit;` → `ductāvit,`
    **Apply:** `Deut.8.2` la: `habērētis,` → `habērētis`

115. **8:3** (punct) colon before the dependent ut clause → ,
    **Apply:** `Deut.8.3` la: `ignōtā:` → `ignōtā,`

116. **8:7** (punct) no comma in a tum … tum pair of short phrases
    **Apply:** `Deut.8.7` la: `vallēs,` → `vallēs`

117. **8:8** (punct) colons between the terram … members (commas of their own) → ;, as 8:7 ends
    **Apply:** `Deut.8.8` la: `pūnicīs:` → `pūnicīs;`
    **Apply:** `Deut.8.8` la: `abundantem:` → `abundantem;`

118. **8:9** (punct) colon between the terram … members → ;
    **Apply:** `Deut.8.9` la: `indigēbitis:` → `indigēbitis;`

119. **8:10** (punct) the cum clause closed by a comma, not a colon
    **Apply:** `Deut.8.10` la: `fueritis:` → `fueritis,`

120. **8:11** (punct) verse-final colon → , before the dependent nē clause (8:12)
    **Apply:** `Deut.8.11` la: `præcipiō:` → `præcipiō,`

121. **8:15** (punct) colons between the relative clauses (8:14–16) → ,
    **Apply:** `Deut.8.15` la: `perdūxit:` → `perdūxit,`
    **Apply:** `Deut.8.15` la: `ēlicuit:` → `ēlicuit,`

122. **8:18** (punct) no comma before the acc. + inf.; none after ut opening the nested quod clause
    **Apply:** `Deut.8.18` la: `meminerītis,` → `meminerītis`
    **Apply:** `Deut.8.18` la: `ut,` → `ut`

123. **8:19** (punct) the sī clause closed by a comma, not a colon, before the main clause (8:20)
    **Apply:** `Deut.8.19` la: `adōrābitis:` → `adōrābitis,`

124. **8:20** (punct) comma kept after testor (acc. + inf. explains hoc); colon before the dependent quoniam clause → ,; no comma before comparative nōn minus quam
    **Apply:** `Deut.8.20` la: `peritūrōs,` → `peritūrōs`
    **Apply:** `Deut.8.20` la: `perdet:` → `perdet,`

125. **9:1** (punct) no comma in et … et of two words, nor before et joining two adjectives; colons before the appositions (oppida, 9:2 populum) → ,
    **Apply:** `Deut.9.1` la: `majōrēs,` → `majōrēs`
    **Apply:** `Deut.9.1` la: `potentiōrēs:` → `potentiōrēs,`
    **Apply:** `Deut.9.1` la: `maxima,` → `maxima`
    **Apply:** `Deut.9.1` la: `mūnīta:` → `mūnīta,`

126. **9:3** (punct) relative quī marked off on both sides; colon before the dependent quemadmodum clause → ,
    **Apply:** `Deut.9.3` la: `eō quī` → `eō, quī`
    **Apply:** `Deut.9.3` la: `perdātis:` → `perdātis,`

127. **9:4** (punct) colon (contrast, no explanation) → ;
    **Apply:** `Deut.9.4` la: `terram:` → `terram;`

128. **9:5** (punct) colon (contrast) → ; before sed
    **Apply:** `Deut.9.5` la: `invāditis:` → `invāditis;`

129. **9:6** (punct) no comma before the acc. + inf.; colon before enim → ;
    **Apply:** `Deut.9.6` la: `igitur,` → `igitur`
    **Apply:** `Deut.9.6` la: `darī:` → `darī;`

130. **9:9** (punct) no semicolon before the dependent cumque clause (9:10) → ,
    **Apply:** `Deut.9.9` la: `sūmpsissem;` → `sūmpsissem,`

131. **9:10** (punct) verse-final colon inside the cum period (9:9–12) → ,
    **Apply:** `Deut.9.10` la: `erat:` → `erat,`

132. **9:11** (punct) verse-final colon: the cum clause closed by a comma before the main verb īnstituit (9:12)
    **Apply:** `Deut.9.11` la: `trādidisset:` → `trādidisset,`

133. **9:12** (punct) colon before nam → ;; colon (no explanation) → ;; the speech colon stays
    **Apply:** `Deut.9.12` la: `celeriter:` → `celeriter;`
    **Apply:** `Deut.9.12` la: `ēdūxistī:` → `ēdūxistī;`

134. **9:19** (punct) no comma before et joining two objects
    **Apply:** `Deut.9.19` la: `illam,` → `illam`

135. **9:21** (punct) colon (new action, no explanation) → ;
    **Apply:** `Deut.9.21` la: `cremāvī:` → `cremāvī;`

136. **9:23** (punct) the cum clause closed by a comma, not a colon
    **Apply:** `Deut.9.23` la: `datam:` → `datam,`

137. **9:27** (punct) no comma before atque ending the list; verse-final colon → , before the dependent nē clause (9:28)
    **Apply:** `Deut.9.27` la: `impietātem,` → `impietātem`
    **Apply:** `Deut.9.27` la: `scelus:` → `scelus,`

138. **10:1** (punct) colon between the two ut clauses → ,
    **Apply:** `Deut.10.1` la: `secārem:` → `secārem,`

139. **10:5** (punct) colon (no explanation) → ;
    **Apply:** `Deut.10.5` la: `fēceram:` → `fēceram;`

140. **10:6** (punct) colon before the relative ubi clause → ,
    **Apply:** `Deut.10.6` la: `Mōsēram:` → `Mōsēram,`

141. **10:9** (punct) no semicolon before the dependent quod clause → ,
    **Apply:** `Deut.10.9` la: `cognātīs;` → `cognātīs,`

142. **10:10** (punct) colon (no explanation) → ;
    **Apply:** `Deut.10.10` la: `noctēs:` → `noctēs;`

143. **10:12** (punct) verse-final colon → , before the next ut clause (10:13)
    **Apply:** `Deut.10.12` la: `serviātis:` → `serviātis,`

144. **10:14** (punct) the concessive cum clause closed by a comma, not a colon, before tamen (10:15)
    **Apply:** `Deut.10.14` la: `eā:` → `eā,`

145. **10:18** (punct) colon (no explanation) inside the relative clause → ,
    **Apply:** `Deut.10.18` la: `reddit:` → `reddit,`

146. **10:20** (punct) colons between asyndetic commands → ,
    **Apply:** `Deut.10.20` la: `metuitōte:` → `metuitōte,`
    **Apply:** `Deut.10.20` la: `colitōte:` → `colitōte,`
    **Apply:** `Deut.10.20` la: `hærētōte:` → `hærētōte,`

147. **10:22** (punct) colon (contrast) → ; before at
    **Apply:** `Deut.10.22` la: `Ægyptum:` → `Ægyptum;`

148. **11:2** (punct) neque … neque of single words: no comma
    **Apply:** `Deut.11.2` la: `nōvērunt,` → `nōvērunt`

149. **11:3** (punct) list items with commas of their own (11:2–6): colon → ;
    **Apply:** `Deut.11.3` la: `ēdidit:` → `ēdidit;`

150. **11:8** (punct) no semicolon before the dependent ut clauses (here and 11:9 utque): ; → , twice
    **Apply:** `Deut.11.8` la: `trādō;` → `trādō,`
    **Apply:** `Deut.11.8` la: `pergitis;` → `pergitis,`

151. **11:9** (punct) no comma before the accusative and infinitive (jūrāvit sē)
    **Apply:** `Deut.11.9` la: `jūrāvit,` → `jūrāvit`

152. **11:11** (punct) relative clause follows (cui terræ, 11:12): colon → ,
    **Apply:** `Deut.11.11` la: `pōtat:` → `pōtat,`

153. **11:14** (punct) tum … tum of single words: no comma
    **Apply:** `Deut.11.14` la: `prīmōre,` → `prīmōre`

154. **11:17** (punct) no comma between subject and object; colon → ; before the consequence; ablative absolute after ut closed, not opened
    **Apply:** `Deut.11.17` la: `Jōva,` → `Jōva`
    **Apply:** `Deut.11.17` la: `āvertet:` → `āvertet;`
    **Apply:** `Deut.11.17` la: `ut,` → `ut`

155. **11:20** (punct) no semicolon before the dependent ut clause (11:21)
    **Apply:** `Deut.11.20` la: `īnscrībitōte;` → `īnscrībitōte,`

156. **11:21** (punct) tum … tum of short phrases: no comma
    **Apply:** `Deut.11.21` la: `vōs,` → `vōs`

157. **11:22** (punct) verse-final colon between the sī clause and its main clause (fīet, 11:23) → ,
    **Apply:** `Deut.11.22` la: `hæreātis:` → `hæreātis,`

158. **11:27** (punct) the two members (īnfēlīcitātem autem, 11:28): colon → ;
    **Apply:** `Deut.11.27` la: `obtemperābitis:` → `obtemperābitis;`

159. **11:29** (para,punct) 1738 ¶ and NRSVue break; colon between the cum clause and its main clause → ,
    **Apply:** `Deut.11.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Deut.11.29` la: `vāditis:` → `vāditis,`

160. **12:10** (punct) verse-final colon between the cum clause and its main clause (eō fertōte, 12:11) → ,
    **Apply:** `Deut.12.10` la: `agētis:` → `agētis,`

161. **12:15** (punct) colon → ; (a further clause, not an explanation)
    **Apply:** `Deut.12.15` la: `fuerit:` → `fuerit;`

162. **12:21** (punct) colon between the sī clause and its main clause → ,
    **Apply:** `Deut.12.21` la: `ēlēgerit:` → `ēlēgerit,`

163. **12:22** (punct) colon → ; (a further rule, not an explanation)
    **Apply:** `Deut.12.22` la: `ēstur:` → `ēstur;`

164. **12:28** (punct) no semicolon before the dependent ut clause
    **Apply:** `Deut.12.28` la: `obtemperētis;` → `obtemperētis,`

165. **12:29** (punct) verse-final colon between the cum clause and its main clause (cavētōte, 12:30) → ,
    **Apply:** `Deut.12.29` la: `cōnsēderitis:` → `cōnsēderitis,`

166. **12:32** (punct) colon → ;; vel … vel of single words: no comma
    **Apply:** `Deut.12.32` la: `faciātis:` → `faciātis;`
    **Apply:** `Deut.12.32` la: `addātis,` → `addātis`

167. **13:2** (punct) no comma between subject and verb (prædictum ēvēnerit); verse-final colon between the sī clause and its main clause (nōlītōte, 13:3) → ,
    **Apply:** `Deut.13.2` la: `prædictum,` → `prædictum`
    **Apply:** `Deut.13.2` la: `colendōsque:` → `colendōsque,`

168. **13:4** (punct) colons between main clauses (no explanation or list): → ;
    **Apply:** `Deut.13.4` la: `sequiminī:` → `sequiminī;`
    **Apply:** `Deut.13.4` la: `verēminī:` → `verēminī;`
    **Apply:** `Deut.13.4` la: `servātōte:` → `servātōte;`
    **Apply:** `Deut.13.4` la: `audītōte:` → `audītōte;`

169. **13:6** (punct) no comma before comparative atque (æquē cārus atque)
    **Apply:** `Deut.13.6` la: `cārus,` → `cārus`

170. **13:7** (punct) verse-final colon between the sī clause and its main clause (nē eī obsecundātō, 13:8) → ,
    **Apply:** `Deut.13.7` la: `remōtārum:` → `remōtārum,`

171. **13:8** (punct) colon before sed (13:9) → ;
    **Apply:** `Deut.13.8` la: `cēlātō:` → `cēlātō;`

172. **13:13** (punct) colon between the sī clause and its main clause → ,
    **Apply:** `Deut.13.13` la: `ignōtōs:` → `ignōtōs,`

173. **13:14** (punct) colon between the sī clause and its main clause → ,; verse-final colon before the next command (13:15) → ;
    **Apply:** `Deut.13.14` la: `dēprehenderitis:` → `dēprehenderitis,`
    **Apply:** `Deut.13.14` la: `trucīdātōte:` → `trucīdātōte;`

174. **13:15** (punct) et … et of short phrases: no comma
    **Apply:** `Deut.13.15` la: `oppidum,` → `oppidum`

175. **13:17** (punct) no semicolon before the dependent ut clause
    **Apply:** `Deut.13.17` la: `inhærētō;` → `inhærētō,`

176. **14:7** (punct) before nam: ; not a colon; the next clause a consequence: colon → ;
    **Apply:** `Deut.14.7` la: `cunīculō:` → `cunīculō;`
    **Apply:** `Deut.14.7` la: `sunt:` → `sunt;`

177. **14:21** (punct) colon before sed → ,; before enim → ;
    **Apply:** `Deut.14.21` la: `vēscēminī:` → `vēscēminī,`
    **Apply:** `Deut.14.21` la: `vēnditōte:` → `vēnditōte;`

178. **14:23** (punct) colon before the ut clause → ,
    **Apply:** `Deut.14.23` la: `tuārum:` → `tuārum,`

179. **14:24** (punct) no comma before comparative quam; verse-final colon between the sī clause and its main clause (addīcitō, 14:25) → ,
    **Apply:** `Deut.14.24` la: `via,` → `via`
    **Apply:** `Deut.14.24` la: `remōtiōre:` → `remōtiōre,`

180. **14:29** (punct) colon before the ut clause → ,
    **Apply:** `Deut.14.29` la: `epulantor:` → `epulantor,`

181. **15:3** (punct) colon → ; before sed (contrast); no comma after sed before the nested quod clause
    **Apply:** `Deut.15.3` la: `licēbit: sed,` → `licēbit; sed`

182. **15:4** (punct) colon → ; before reason (sīquidem); verse-final colon → , (v5 sī clause depends on it)
    **Apply:** `Deut.15.4` la: `pauperēs:` → `pauperēs;`
    **Apply:** `Deut.15.4` la: `dat:` → `dat,`

183. **15:9** (punct) verse-final colon → ; (v10 sed goes on)
    **Apply:** `Deut.15.9` la: `pœnās:` → `pœnās;`

184. **15:11** (punct) colon → ; (consequence)
    **Apply:** `Deut.15.11` la: `pauperēs:` → `pauperēs;`

185. **15:14** (punct) verse-final colon → ; (v15 ac mementō goes on)
    **Apply:** `Deut.15.14` la: `dōnātum:` → `dōnātum;`

186. **15:15** (punct) no comma before acc. + inf.; colon → ; (consequence)
    **Apply:** `Deut.15.15` la: `mementō,` → `mementō`
    **Apply:** `Deut.15.15` la: `redēmptum:` → `redēmptum;`

187. **15:16** (punct) no comma before acc. + inf.; ; never before a dependent clause → ,; verse-final colon → , (protasis, apodosis in v17)
    **Apply:** `Deut.15.16` la: `negābit,` → `negābit`
    **Apply:** `Deut.15.16` la: `amābit;` → `amābit,`
    **Apply:** `Deut.15.16` la: `sit:` → `sit,`

188. **15:18** (punct) colon → ; (consequence)
    **Apply:** `Deut.15.18` la: `annīs:` → `annīs;`

189. **15:19** (punct) colon → ; (new command)
    **Apply:** `Deut.15.19` la: `cōnsecrātō:` → `cōnsecrātō;`

190. **15:21** (punct) ; between sī clause and its apodosis → ,
    **Apply:** `Deut.15.21` la: `præditum;` → `præditum,`

191. **15:22** (punct) colon before dependent perinde ac sī clause → ,
    **Apply:** `Deut.15.22` la: `sit:` → `sit,`

192. **16:3** (punct) colon → ; between commands; colon before dependent quoniam clause → ,
    **Apply:** `Deut.16.3` la: `vēscitor: septem` → `vēscitor; septem`
    **Apply:** `Deut.16.3` la: `vēscitor: quoniam` → `vēscitor, quoniam`

193. **16:8** (punct) colons → ; (no speech, list or explanation)
    **Apply:** `Deut.16.8` la: `vēscitor:` → `vēscitor;`
    **Apply:** `Deut.16.8` la: `tuī:` → `tuī;`

194. **16:9** (punct) verse-final colon → . (v10 can begin a sentence)
    **Apply:** `Deut.16.9` la: `segetem:` → `segetem.`

195. **16:10** (punct) capital after v9's new full stop
    **Apply:** `Deut.16.10` la: `deinde` → `Deinde`

196. **16:12** (punct) no comma before acc. + inf.
    **Apply:** `Deut.16.12` la: `mementō,` → `mementō`

197. **16:15** (punct) colon → ; before nam
    **Apply:** `Deut.16.15` la: `ēlēctō:` → `ēlēctō;`

198. **16:19** (punct) colons → ; (separate commands; before nam)
    **Apply:** `Deut.16.19` la: `corrumpitō:` → `corrumpitō;`
    **Apply:** `Deut.16.19` la: `accipitō:` → `accipitō;`

199. **16:21** (punct) verse-final colon → ; (v22 nēve goes on)
    **Apply:** `Deut.16.21` la: `factam:` → `factam;`

200. **17:1** (punct) no comma before aut/-ve joining words sharing a verb, nor before the attributive participle; colon → ; before nam
    **Apply:** `Deut.17.1` la: `bovem,` → `bovem`
    **Apply:** `Deut.17.1` la: `ovem, capramve,` → `ovem capramve`
    **Apply:** `Deut.17.1` la: `præditam:` → `præditam;`

201. **17:4** (punct) verse-final colon → , (end of protasis, apodosis ēdūcitōte in v5)
    **Apply:** `Deut.17.4` la: `compereritis:` → `compereritis,`

202. **17:7** (punct) colon → ; (consequence)
    **Apply:** `Deut.17.7` la: `posterior:` → `posterior;`

203. **17:8** (punct) no comma before comparative quam; no comma between verb erunt and its subject; colon before apodosis → ,
    **Apply:** `Deut.17.8` la: `erit,` → `erit`
    **Apply:** `Deut.17.8` la: `erunt,` → `erunt`
    **Apply:** `Deut.17.8` la: `contrōversiæ:` → `contrōversiæ,`

204. **17:12** (punct) colon before apodosis → ,
    **Apply:** `Deut.17.12` la: `pāreat:` → `pāreat,`

205. **17:14** (punct) ; never before a dependent (sī) clause → ,; verse-final colon before apodosis (v15) → ,
    **Apply:** `Deut.17.14` la: `cōnsēderitis;` → `cōnsēderitis,`
    **Apply:** `Deut.17.14` la: `gentium:` → `gentium,`

206. **17:15** (punct) colon → ;; no comma before the infinitive
    **Apply:** `Deut.17.15` la: `cōnsanguinitāte:` → `cōnsanguinitāte;`
    **Apply:** `Deut.17.15` la: `licēbit,` → `licēbit`

207. **17:16** (punct) verse-final colon → ; (v17 nēve goes on)
    **Apply:** `Deut.17.16` la: `vetuerit:` → `vetuerit;`

208. **17:17** (punct) colon → ; (next command)
    **Apply:** `Deut.17.17` la: `dēflectat:` → `dēflectat;`

209. **17:18** (punct) no comma before acc. + inf.; colon between cum clause and main clause → ,
    **Apply:** `Deut.17.18` la: `acciderit,` → `acciderit`
    **Apply:** `Deut.17.18` la: `sedēre:` → `sedēre,`

210. **17:19** (punct) ; before dependent ut clause → ,; verse-final colon → , (v20 nē clause depends on it)
    **Apply:** `Deut.17.19` la: `suam;` → `suam,`
    **Apply:** `Deut.17.19` la: `pāreat:` → `pāreat,`

211. **18:1** (punct) verse-final colon → ; (v2 goes on, lowercase)
    **Apply:** `Deut.18.1` la: `vīvuntō:` → `vīvuntō;`

212. **18:2** (punct) colon → ; (contrast)
    **Apply:** `Deut.18.2` la: `habentō:` → `habentō;`

213. **18:5** (punct) ; before dependent ut clause → ,; tum … tum list of short phrases: no comma
    **Apply:** `Deut.18.5` la: `tribubus;` → `tribubus,`
    **Apply:** `Deut.18.5` la: `ipsī,` → `ipsī`

214. **18:6** (para,punct) \p: new case (the country Levite); 1738 ¶ and NRSVue agree; verse-final colon before apodosis (v7) → ,
    **Apply:** `Deut.18.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Deut.18.6` la: `ēlēctum:` → `ēlēctum,`

215. **18:9** (punct) colon between cum clause and main clause → ,
    **Apply:** `Deut.18.9` la: `datam:` → `datam,`

216. **18:11** (punct) verse-final colon → ; before v12 nam
    **Apply:** `Deut.18.11` la: `necromantis:` → `necromantis;`

217. **18:14** (punct) colon → ; before at (contrast)
    **Apply:** `Deut.18.14` la: `obtemperant:` → `obtemperant;`

218. **18:15** (punct) verse-final colon → , (v16 quemadmodum clause depends on it)
    **Apply:** `Deut.18.15` la: `obtemperētis:` → `obtemperētis,`

219. **18:19** (punct) no comma before acc. + inf.; colon before apodosis → ,
    **Apply:** `Deut.18.19` la: `contigerit,` → `contigerit`
    **Apply:** `Deut.18.19` la: `obtemperāre:` → `obtemperāre,`

220. **18:20** (punct) colon before apodosis → ,
    **Apply:** `Deut.18.20` la: `loquātur:` → `loquātur,`

221. **18:22** (punct) colon before apodosis → ,; second colon → ; (consequence)
    **Apply:** `Deut.18.22` la: `ēvēnerit:` → `ēvēnerit,`
    **Apply:** `Deut.18.22` la: `arroganter:` → `arroganter;`

222. **19:1** (punct) verse-final colon between cum clause and main clause (v2) → ,
    **Apply:** `Deut.19.1` la: `cōnsēderitis:` → `cōnsēderitis,`

223. **19:4** (para,punct) \p: new section (the law of the manslayer); 1738 ¶ and NRSVue agree; ; → , (the Quī clause is resumed by is in v5)
    **Apply:** `Deut.19.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Deut.19.4` la: `ōderit;` → `ōderit,`

224. **19:5** (punct) colon before the main clause is → ,; verse-final ; → , (v6 nē clause depends on it)
    **Apply:** `Deut.19.5` la: `necāverit:` → `necāverit,`
    **Apply:** `Deut.19.5` la: `prōspicitō;` → `prōspicitō,`

225. **19:6** (punct) colon before dependent cum clause → ,
    **Apply:** `Deut.19.6` la: `prīvet:` → `prīvet,`

226. **19:9** (punct) paren flag: a sī clause takes commas, not brackets; verse-final colon → , (v10 nē clause depends on it)
    **Apply:** `Deut.19.9` la: `(sī` → `sī`
    **Apply:** `Deut.19.9` la: `gradiāminī)` → `gradiāminī,`
    **Apply:** `Deut.19.9` la: `tria:` → `tria,`

227. **19:11** (punct) no comma after At before the nested sī clause; verse-final colon before apodosis (v12) → ,
    **Apply:** `Deut.19.11` la: `At,` → `At`
    **Apply:** `Deut.19.11` la: `cōnfūgerit:` → `cōnfūgerit,`

228. **19:15** (punct) no comma before aut joining phrases that share a verb
    **Apply:** `Deut.19.15` la: `duōrum,` → `duōrum`

229. **19:16** (punct) verse-final colon before apodosis (v17) → ,
    **Apply:** `Deut.19.16` la: `prōtulerit:` → `prōtulerit,`

230. **20:1** (punct) colon → ; before nam
    **Apply:** `Deut.20.1` la: `timēre:` → `timēre;`

231. **20:5** (punct) ; between the sī clause and its main clause → ,; colon before the dependent nē clause → ,
    **Apply:** `Deut.20.5` la: `dēdicāvit;` → `dēdicāvit,`
    **Apply:** `Deut.20.5` la: `repedātō:` → `repedātō,`

232. **20:6** (punct) ; after the sī clause → ,; colon before the dependent nē clause → ,
    **Apply:** `Deut.20.6` la: `profānāvit;` → `profānāvit,`
    **Apply:** `Deut.20.6` la: `repedātō:` → `repedātō,`

233. **20:7** (punct) ; after the sī clause → ,; ; before the dependent nē clause → ,
    **Apply:** `Deut.20.7` la: `dūxit;` → `dūxit,`
    **Apply:** `Deut.20.7` la: `repedātō;` → `repedātō,`

234. **20:8** (punct) no comma before et joining predicates sharing est; ; after the sī clause → ,; colon before nē clause → ,
    **Apply:** `Deut.20.8` la: `est,` → `est`
    **Apply:** `Deut.20.8` la: `animō;` → `animō,`
    **Apply:** `Deut.20.8` la: `repedātō:` → `repedātō,`

235. **20:10** (punct) colon after the cum clause → ,
    **Apply:** `Deut.20.10` la: `adoriēminī:` → `adoriēminī,`

236. **20:11** (punct) colon before the apodosis → ,
    **Apply:** `Deut.20.11` la: `aperuerit:` → `aperuerit,`

237. **20:12** (punct) colon before the apodosis → ,
    **Apply:** `Deut.20.12` la: `dēcertābit:` → `dēcertābit,`

238. **20:14** (punct) et … et list of single words: no commas; the quidquid clause closed, not opened, after et
    **Apply:** `Deut.20.14` la: `autem,` → `autem`
    **Apply:** `Deut.20.14` la: `parvulōs,` → `parvulōs`
    **Apply:** `Deut.20.14` la: `pecus,` → `pecus`

239. **20:19** (punct) colon after the sī clause → ,
    **Apply:** `Deut.20.19` la: `oppugnābitis:` → `oppugnābitis,`

240. **21:1** (punct) verse-final colon → , (protasis; apodosis prōdeuntō in v2)
    **Apply:** `Deut.21.1` la: `occīsus:` → `occīsus,`

241. **21:10** (punct) verse-final ; inside the protasis → , (v11 et goes on)
    **Apply:** `Deut.21.10` la: `abēgeritis;` → `abēgeritis,`

242. **21:11** (punct) verse-final ; before the apodosis (v12) → ,
    **Apply:** `Deut.21.11` la: `dūcās;` → `dūcās,`

243. **21:12** (punct) colon (new subject, no explanation) → ;
    **Apply:** `Deut.21.12` la: `intrōdūcitō:` → `intrōdūcitō;`

244. **21:14** (punct) no comma before acc. + inf.; colon before the apodosis → ,; ; before the dependent quoniam clause → ,
    **Apply:** `Deut.21.14` la: `acciderit,` → `acciderit`
    **Apply:** `Deut.21.14` la: `placēre:` → `placēre,`
    **Apply:** `Deut.21.14` la: `vertitō;` → `vertitō,`

245. **21:15** (punct) ; inside the protasis → ,; verse-final colon → , (apodosis in v16)
    **Apply:** `Deut.21.15` la: `invīsam;` → `invīsam,`
    **Apply:** `Deut.21.15` la: `prīmōgenitus:` → `prīmōgenitus,`

246. **21:18** (punct) verse-final colon → , (apodosis in v19)
    **Apply:** `Deut.21.18` la: `obtemperet:` → `obtemperet,`

247. **21:21** (punct) colon → ; (consequence)
    **Apply:** `Deut.21.21` la: `tollitōte:` → `tollitōte;`

248. **22:1** (punct) no comma before aut joining objects sharing a verb; colon after the sī clause → ,
    **Apply:** `Deut.22.1` la: `bovem,` → `bovem`
    **Apply:** `Deut.22.1` la: `vīderis:` → `vīderis,`

249. **22:2** (punct) vel … vel of short phrases: no comma; colon before the apodosis → ,
    **Apply:** `Deut.22.2` la: `vīcīnus,` → `vīcīnus`
    **Apply:** `Deut.22.2` la: `est:` → `est,`

250. **22:3** (punct) no comma before et joining two participles of one noun
    **Apply:** `Deut.22.3` la: `āmissā,` → `āmissā`

251. **22:4** (punct) colon after the sī clause → ,
    **Apply:** `Deut.22.4` la: `vīderis:` → `vīderis,`

252. **22:8** (punct) colon after the sī clause → ,; colon before the dependent nē clause → ,
    **Apply:** `Deut.22.8` la: `ædificābis:` → `ædificābis,`
    **Apply:** `Deut.22.8` la: `mūnītō:` → `mūnītō,`

253. **22:14** (punct) no comma before acc. + inf.; participle phrase marked off; verse-final colon → , (apodosis tum in v15)
    **Apply:** `Deut.22.14` la: `dīxeritque, sē` → `dīxeritque sē,`
    **Apply:** `Deut.22.14` la: `invēnisse:` → `invēnisse,`

254. **22:17** (punct) no comma before acc. + inf.; colon (new action) → ;
    **Apply:** `Deut.22.17` la: `negāns,` → `negāns`
    **Apply:** `Deut.22.17` la: `invēnisse:` → `invēnisse;`

255. **22:20** (punct) verse-final colon → , (apodosis in v21)
    **Apply:** `Deut.22.20` la: `exstiterint:` → `exstiterint,`

256. **22:21** (punct) colon before the dependent quoniam clause → ,; second colon → ;
    **Apply:** `Deut.22.21` la: `necantō:` → `necantō,`
    **Apply:** `Deut.22.21` la: `cōnstuprārit:` → `cōnstuprārit;`

257. **22:22** (punct) colon before the apodosis → ,
    **Apply:** `Deut.22.22` la: `habente:` → `habente,`

258. **22:24** (punct) list items with commas of their own: colon between them → ;
    **Apply:** `Deut.22.24` la: `clāmāverit:` → `clāmāverit;`

259. **22:25** (punct) ; between the protasis and its main clause → ,
    **Apply:** `Deut.22.25` la: `compresserit; moritor` → `compresserit, moritor`

260. **22:26** (punct) colon before enim → ;
    **Apply:** `Deut.22.26` la: `est:` → `est;`

261. **23:2** (para,punct) \p: 1738 ¶ and NRSVue agree; colon before sed → ;
    **Apply:** `Deut.23.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Deut.23.2` la: `admittitor:` → `admittitor;`

262. **23:9** (punct) colon after the cum clause → ,
    **Apply:** `Deut.23.9` la: `faciētis:` → `faciētis,`

263. **23:10** (punct) colon after the sī clause → ,
    **Apply:** `Deut.23.10` la: `cāsum:` → `cāsum,`

264. **23:12** (punct) verse-final colon → ; (v13 ac goes on with new commands)
    **Apply:** `Deut.23.12` la: `exeātis:` → `exeātis;`

265. **23:18** (punct) no comma before aut joining objects of one verb; colon before nam → ;
    **Apply:** `Deut.23.18` la: `mercēdem,` → `mercēdem`
    **Apply:** `Deut.23.18` la: `īnfertō:` → `īnfertō;`

266. **23:20** (punct) colon before at → ;; ; before the dependent ut clause → ,
    **Apply:** `Deut.23.20` la: `fēnerātō:` → `fēnerātō;`
    **Apply:** `Deut.23.20` la: `nē fēnerātō;` → `nē fēnerātō,`

267. **23:25** (punct) colon after the sī clause → ,; colon before at → ;
    **Apply:** `Deut.23.25` la: `introieris:` → `introieris,`
    **Apply:** `Deut.23.25` la: `licēbit:` → `licēbit;`

268. **24:1** (punct) colons inside the protasis and before the apodosis → ,; no comma before acc. + inf.
    **Apply:** `Deut.24.1` la: `fēcerit:` → `fēcerit,`
    **Apply:** `Deut.24.1` la: `contigerit,` → `contigerit`
    **Apply:** `Deut.24.1` la: `inhonestum:` → `inhonestum,`

269. **24:2** (punct) verse-final ; inside the protasis → , (v3 goes on)
    **Apply:** `Deut.24.2` la: `contigerit;` → `contigerit,`

270. **24:12** (punct) colon after the sī clause → ,
    **Apply:** `Deut.24.12` la: `est:` → `est,`

271. **24:15** (punct) colon before the dependent nē clause → ,; brackets kept (an aside)
    **Apply:** `Deut.24.15` la: `occidat:` → `occidat,`

272. **24:18** (punct) no comma before acc. + inf.; the note checked and kept
    **Apply:** `Deut.24.18` la: `mementō,` → `mementō`

273. **24:20** (punct) colon (no explanation) → ;
    **Apply:** `Deut.24.20` la: `relegitō:` → `relegitō;`

274. **24:21** (punct) colon → ;
    **Apply:** `Deut.24.21` la: `racēmātō:` → `racēmātō;`

275. **24:22** (punct) no comma before acc. + inf.; colon → ; (consequence)
    **Apply:** `Deut.24.22` la: `meminerīs,` → `meminerīs`
    **Apply:** `Deut.24.22` la: `Ægyptō:` → `Ægyptō;`

276. **25:1** (punct) colon before the apodosis → ,
    **Apply:** `Deut.25.1` la: `contentiō:` → `contentiō,`

277. **25:2** (punct) colon before the apodosis → ,
    **Apply:** `Deut.25.2` la: `meruerit:` → `meruerit,`

278. **25:3** (punct) ; before the dependent nē clause → ,
    **Apply:** `Deut.25.3` la: `ferītō;` → `ferītō,`

279. **25:5** (punct) colon before the apodosis → ,; verse-final colon → ; (v6 cumque … concēditō is a new main clause)
    **Apply:** `Deut.25.5` la: `līberīs:` → `līberīs,`
    **Apply:** `Deut.25.5` la: `dūcitō:` → `dūcitō;`

280. **25:7** (punct) colon before the apodosis → ,; no comma before acc. + inf.
    **Apply:** `Deut.25.7` la: `dūcere:` → `dūcere,`
    **Apply:** `Deut.25.7` la: `dēmōnstrātō,` → `dēmōnstrātō`

281. **25:9** (punct) no comma before acc. + inf.; colon before the apodosis → ,; colon between commands of one subject → ,
    **Apply:** `Deut.25.9` la: `negāverit,` → `negāverit`
    **Apply:** `Deut.25.9` la: `dūcere:` → `dūcere,`
    **Apply:** `Deut.25.9` la: `dētrahitō:` → `dētrahitō,`

282. **25:11** (punct) verse-final ; inside the protasis → , (apodosis in v12)
    **Apply:** `Deut.25.11` la: `prehenderit;` → `prehenderit,`

283. **25:13** (punct) detached apposition closed by a comma, as in v14
    **Apply:** `Deut.25.13` la: `minōra` → `minōra,`

284. **25:14** (punct) verse-final colon → ; (v15 et … habētō, a new command)
    **Apply:** `Deut.25.14` la: `habētō:` → `habētō;`

285. **25:19** (punct) colon after the cum clause → ,
    **Apply:** `Deut.25.19` la: `est:` → `est,`

286. **26:1** (punct) verse-final colon after the cum clause → , (main clause sūmitō in v2)
    **Apply:** `Deut.26.1` la: `cōnsēderitis:` → `cōnsēderitis,`

287. **26:2** (punct) verse-final colon → , (v3 et … adītō goes on)
    **Apply:** `Deut.26.2` la: `dēstināverit:` → `dēstināverit,`

288. **26:3** (punct) no comma before acc. + inf. (twice)
    **Apply:** `Deut.26.3` la: `tuō,` → `tuō`
    **Apply:** `Deut.26.3` la: `nostrīs,` → `nostrīs`

289. **26:6** (punct) verse-final colon after the cum clause → , (main clause in v7)
    **Apply:** `Deut.26.6` la: `impōnerent:` → `impōnerent,`

290. **26:15** (punct) capital after v14's new full stop
    **Apply:** `Deut.26.15` la: `aspice` → `Aspice`

291. **26:16** (punct) colon (no explanation, a new command) → ;
    **Apply:** `Deut.26.16` la: `exsequāminī:` → `exsequāminī;`

292. **26:18** (punct) no comma before acc. + inf.; brackets kept round the aside
    **Apply:** `Deut.26.18` la: `prōnūntiat,` → `prōnūntiat`

293. **27:2** (punct) colon after the subordinate clause → ,
    **Apply:** `Deut.27.2` la: `datam:` → `datam,`

294. **27:4** (punct) colon after the cum clause → ,
    **Apply:** `Deut.27.4` la: `Jordānem:` → `Jordānem,`

295. **27:6** (punct) verse-final colon → , (v7 et … agitōte goes on)
    **Apply:** `Deut.27.6` la: `facitōte:` → `facitōte,`

296. **27:15** (punct) vel … vel list of single words: no comma; speech without inquit: colon
    **Apply:** `Deut.27.15` la: `sculptile,` → `sculptile`
    **Apply:** `Deut.27.15` la: `dīcitō,` → `dīcitō:`

297. **27:16** (punct) speech without inquit: colon (Et ille: “…”)
    **Apply:** `Deut.27.16` la: `populus,` → `populus:`

298. **27:17** (punct) speech without inquit: colon
    **Apply:** `Deut.27.17` la: `populus,` → `populus:`

299. **27:18** (punct) speech without inquit: colon
    **Apply:** `Deut.27.18` la: `populus,` → `populus:`

300. **27:19** (punct) speech without inquit: colon
    **Apply:** `Deut.27.19` la: `populus,` → `populus:`

301. **27:20** (punct) ; before the dependent (second relative) clause → ,; speech without inquit: colon
    **Apply:** `Deut.27.20` la: `concubuerit;` → `concubuerit,`
    **Apply:** `Deut.27.20` la: `populus,` → `populus:`

302. **27:21** (punct) speech without inquit: colon
    **Apply:** `Deut.27.21` la: `populus,` → `populus:`

303. **27:22** (punct) speech without inquit: colon
    **Apply:** `Deut.27.22` la: `populus,` → `populus:`

304. **27:23** (punct) speech without inquit: colon
    **Apply:** `Deut.27.23` la: `populus,` → `populus:`

305. **27:24** (punct) speech without inquit: colon
    **Apply:** `Deut.27.24` la: `populus,` → `populus:`

306. **27:25** (punct) speech without inquit: colon
    **Apply:** `Deut.27.25` la: `populus,` → `populus:`

307. **27:26** (punct) speech without inquit: colon
    **Apply:** `Deut.27.26` la: `populus,` → `populus:`

308. **28:1** (punct) colon before the apodosis → ,
    **Apply:** `Deut.28.1` la: `cūrāveritis:` → `cūrāveritis,`

309. **28:2** (punct) colon before the dependent modo clause → ,
    **Apply:** `Deut.28.2` la: `fēlīcitātēs:` → `fēlīcitātēs,`

310. **28:3** (punct) colon between list items (no explanation) → ;
    **Apply:** `Deut.28.3` la: `rūrī:` → `rūrī;`

311. **28:4** (punct) tum … tum of short phrases: no comma; colon between list items → ;
    **Apply:** `Deut.28.4` la: `armentōrum,` → `armentōrum`
    **Apply:** `Deut.28.4` la: `fētūra:` → `fētūra;`

312. **28:5** (punct) colon between list items → ;
    **Apply:** `Deut.28.5` la: `mactræ:` → `mactræ;`

313. **28:8** (punct) no comma before atque joining objects of one verb
    **Apply:** `Deut.28.8` la: `vestrum,` → `vestrum`

314. **28:9** (punct) colon before the dependent sī clause → ,
    **Apply:** `Deut.28.9` la: `jūrāvit:` → `jūrāvit,`

315. **28:10** (punct) no comma after ut before the participle phrase; no comma before acc. + inf.
    **Apply:** `Deut.28.10` la: `ut,` → `ut`
    **Apply:** `Deut.28.10` la: `nātiōnēs,` → `nātiōnēs`

316. **28:12** (punct) verse-final colon → ; (v13 efficietque, a new main clause)
    **Apply:** `Deut.28.12` la: `mūtuābiminī:` → `mūtuābiminī;`

317. **28:13** (punct) colon (no explanation) → ;; ; before the relative clause → ,
    **Apply:** `Deut.28.13` la: `caudam:` → `caudam;`
    **Apply:** `Deut.28.13` la: `præceptiōnī;` → `præceptiōnī,`

318. **28:15** (punct) colon before the apodosis → ,
    **Apply:** `Deut.28.15` la: `cūrābitis:` → `cūrābitis,`

319. **28:16** (punct) colon between list items → ; (as v3)
    **Apply:** `Deut.28.16` la: `rūrī:` → `rūrī;`

320. **28:17** (punct) colon between list items → ;
    **Apply:** `Deut.28.17` la: `mactræ:` → `mactræ;`

321. **28:18** (punct) colon inside the item → , (as v4); tum … tum: no comma; final . → ; (the list ends at v19)
    **Apply:** `Deut.28.18` la: `frūctūs:` → `frūctūs,`
    **Apply:** `Deut.28.18` la: `armentōrum,` → `armentōrum`
    **Apply:** `Deut.28.18` la: `fētūra.` → `fētūra;`

322. **28:19** (punct) lower case: the list goes on from v18 (as v6)
    **Apply:** `Deut.28.19` la: `Īnfēlīcēs` → `īnfēlīcēs`

323. **28:20** (punct) comma before the ut clause completing eō usque
    **Apply:** `Deut.28.20` la: `usque` → `usque,`

324. **28:23** (punct) colon between two objects of one verb (no explanation) → ,
    **Apply:** `Deut.28.23` la: `æreō:` → `æreō,`

325. **28:25** (punct) ; between dependent ut clauses → , (twice; v26 still the ut clause)
    **Apply:** `Deut.28.25` la: `fugiātis;` → `fugiātis,`
    **Apply:** `Deut.28.25` la: `dispergāminī;` → `dispergāminī,`

326. **28:30** (punct) colons between parallel clauses (no explanation) → ;
    **Apply:** `Deut.28.30` la: `potientur:` → `potientur;`
    **Apply:** `Deut.28.30` la: `habitābitis:` → `habitābitis;`

327. **28:31** (punct) colon (no explanation) → ;
    **Apply:** `Deut.28.31` la: `vēscēminī:` → `vēscēminī;`

328. **28:33** (punct) no comma before comparative quam
    **Apply:** `Deut.28.33` la: `aliud,` → `aliud`

329. **28:35** (punct) no comma before et joining two adjectives of one noun
    **Apply:** `Deut.28.35` la: `dīrīs,` → `dīrīs`

330. **28:39** (punct) colon before sed → ,; neque … neque of single words: no comma
    **Apply:** `Deut.28.39` la: `colētisque:` → `colētisque,`
    **Apply:** `Deut.28.39` la: `bibētis,` → `bibētis`

331. **28:40** (punct) ; before the dependent quoniam clause → ,
    **Apply:** `Deut.28.40` la: `ungēminī;` → `ungēminī,`

332. **28:41** (punct) ; before the dependent quoniam clause → ,
    **Apply:** `Deut.28.41` la: `fruēminī;` → `fruēminī,`

333. **28:43** (punct) verse-final colon (no explanation) → ;
    **Apply:** `Deut.28.43` la: `dēscendētis:` → `dēscendētis;`

334. **28:44** (punct) colon (no explanation) → ;
    **Apply:** `Deut.28.44` la: `item:` → `item;`

335. **28:45** (punct) colon before the dependent quoniam clause → ,
    **Apply:** `Deut.28.45` la: `īnfestābunt:` → `īnfestābunt,`

336. **28:46** (punct) verse-final colon before v47's dependent quoniam clause → ,
    **Apply:** `Deut.28.46` la: `æternum:` → `æternum,`

337. **28:50** (punct) verse-final ; before v51's relative clause → ,
    **Apply:** `Deut.28.50` la: `miserēscat;` → `miserēscat,`

338. **28:51** (punct) neque … neque list of single words and short phrases: no commas; verse-final colon → ; (v52 a new main clause)
    **Apply:** `Deut.28.51` la: `frūmentum,` → `frūmentum`
    **Apply:** `Deut.28.51` la: `vīnum,` → `vīnum`
    **Apply:** `Deut.28.51` la: `oleum,` → `oleum`
    **Apply:** `Deut.28.51` la: `fētūram,` → `fētūram`
    **Apply:** `Deut.28.51` la: `faciat:` → `faciat;`

339. **28:55** (punct) colon before the dependent quod clause → ,
    **Apply:** `Deut.28.55` la: `comedet:` → `comedet,`

340. **28:56** (punct) colon before the main clause → ,; et … et list of short phrases: no commas
    **Apply:** `Deut.28.56` la: `sustineat:` → `sustineat,`
    **Apply:** `Deut.28.56` la: `virō,` → `virō`
    **Apply:** `Deut.28.56` la: `fīliō,` → `fīliō`

341. **28:57** (punct) no comma after et before the nested relative clause
    **Apply:** `Deut.28.57` la: `et, quōs` → `et quōs`

342. **28:58** (punct) detached apposition closed by a comma; verse-final colon before the apodosis → ,
    **Apply:** `Deut.28.58` la: `vestrum metuātis:` → `vestrum, metuātis,`

343. **28:61** (punct) ; after the sī clauses → ,
    **Apply:** `Deut.28.61` la: `scrīpta;` → `scrīpta,`

344. **28:62** (punct) colon before the dependent quoniam clause → ,
    **Apply:** `Deut.28.62` la: `superētis:` → `superētis,`

345. **29:3** (punct) colon before 29.4 et tamen (contrast) → ;
    **Apply:** `Deut.29.3` la: `spectāvistis:` → `spectāvistis;`

346. **29:5** (punct) colon inside the neque chain running into 29.6 → ;
    **Apply:** `Deut.29.5` la: `sunt:` → `sunt;`

347. **29:6** (punct) no ; before dependent ut clause
    **Apply:** `Deut.29.6` la: `bibistis;` → `bibistis,`

348. **29:7** (punct) ubi clause closed by comma, not colon
    **Apply:** `Deut.29.7` la: `vēnistis:` → `vēnistis,`

349. **29:9** (punct) colon before purpose ut → ,; no comma after ut before nested clause
    **Apply:** `Deut.29.9` la: `stētis: ut,` → `stētis, ut`

350. **29:12** (punct) no ; before dependent ut clause (29.13)
    **Apply:** `Deut.29.12` la: `sancit;` → `sancit,`

351. **29:14** (punct) sed clause shares ineō: comma before sed
    **Apply:** `Deut.29.14` la: `ineō;` → `ineō,`

352. **29:16** (punct) colon before coordinated main clause eārumque … vīdistis → ;
    **Apply:** `Deut.29.16` la: `trānsierīmus:` → `trānsierīmus;`

353. **29:21** (punct) verse-final colon, 29.22 Dīcetque can begin a sentence → .
    **Apply:** `Deut.29.21` la: `sēcernat:` → `sēcernat.`

354. **29:22** (punct) capital after 29.21 .
    **Apply:** `Deut.29.22` la: `dīcetque` → `Dīcetque`

355. **30:1** (punct) participle phrase marked off
    **Apply:** `Deut.30.1` la: `vōs` → `vōs,`
    **Apply:** `Deut.30.1` la: `dispersī` → `dispersī,`

356. **30:2** (punct) colon between protasis and apodosis (30.3 tum) → ,
    **Apply:** `Deut.30.2` la: `pārēbitis:` → `pārēbitis,`

357. **30:3** (punct) no comma before ac joining two participles
    **Apply:** `Deut.30.3` la: `miseritus,` → `miseritus`

358. **30:11** (punct) no comma before comparative quam; comma splice before 30.12 nōn est → ;
    **Apply:** `Deut.30.11` la: `est,` → `est`
    **Apply:** `Deut.30.11` la: `posita,` → `posita;`

359. **30:12** (punct) speech without inquit takes a colon
    **Apply:** `Deut.30.12` la: `dīcātis,` → `dīcātis:`

360. **30:13** (punct) speech without inquit takes a colon
    **Apply:** `Deut.30.13` la: `dīcātis,` → `dīcātis:`

361. **30:15** (punct) tum … tum list of short phrases: no comma
    **Apply:** `Deut.30.15` la: `bonum,` → `bonum`

362. **30:17** (punct) sīn clause closed by comma before the apodosis 30.18
    **Apply:** `Deut.30.17` la: `colētis:` → `colētis,`

363. **30:19** (punct) no comma before accusative and infinitive
    **Apply:** `Deut.30.19` la: `testor,` → `testor`

364. **31:1** (punct) participle phrase marked off both sides
    **Apply:** `Deut.31.1` la: `Mōsēs` → `Mōsēs,`

365. **31:3** (punct) colon before connecting relative quī quidem (31.4) → ;
    **Apply:** `Deut.31.3` la: `Jōva:` → `Jōva;`

366. **31:6** (punct) ; before nam
    **Apply:** `Deut.31.6` la: `formīdāre:` → `formīdāre;`

367. **31:7** (punct) ; before enim
    **Apply:** `Deut.31.7` la: `cōnstāns:` → `cōnstāns;`

368. **31:8** (punct) colon before a consequence (command) → ;
    **Apply:** `Deut.31.8` la: `dēseret:` → `dēseret;`

369. **31:10** (punct) no ; before dependent cum clause (31.11)
    **Apply:** `Deut.31.10` la: `umbrāculōrum;` → `umbrāculōrum,`

370. **31:11** (punct) cum clause closed by comma before main verb; no ; before the ablative absolute congregātō populō
    **Apply:** `Deut.31.11` la: `locō:` → `locō,`
    **Apply:** `Deut.31.11` la: `Isrāēlītārum;` → `Isrāēlītārum,`

371. **31:12** (punct) no ; before dependent ut clauses
    **Apply:** `Deut.31.12` la: `peregrīnīs;` → `peregrīnīs,`

372. **31:17** (punct) colon before consequence → ;; colon before dependent cum clause (31.18) → ,
    **Apply:** `Deut.31.17` la: `abdam:` → `abdam;`
    **Apply:** `Deut.31.17` la: `ēvēnisse:` → `ēvēnisse,`

373. **31:20** (punct) relative clause the sentence needs takes commas, not brackets; second bracket (ablative absolutes, an aside) kept
    **Apply:** `Deut.31.20` la: `terram (quam` → `terram, quam`
    **Apply:** `Deut.31.20` la: `jūrāvī)` → `jūrāvī,`

374. **31:21** (punct) cum clause closed by comma, not colon
    **Apply:** `Deut.31.21` la: `ēvēnerint:` → `ēvēnerint,`

375. **31:23** (punct) ; before enim; existing note checked: at its words, accurate (Hebrew first person, God swearing and being with Joshua; Castellio, with the LXX, Deus / ipsum Deum), house form as in 1CH, 1KI, 2CH, PSA; kept
    **Apply:** `Deut.31.23` la: `præbēret:` → `præbēret;`

376. **31:24** (punct) postquam clause closed by comma before 31.25 main clause
    **Apply:** `Deut.31.24` la: `absolvit:` → `absolvit,`

377. **31:27** (punct) cum clause closed by comma before the main question
    **Apply:** `Deut.31.27` la: `Jōvam:` → `Jōvam,`

378. **31:29** (punct) no comma before accusative and infinitive; quoniam clause takes a comma, not a colon
    **Apply:** `Deut.31.29` la: `enim,` → `enim`
    **Apply:** `Deut.31.29` la: `ēventūrum:` → `ēventūrum,`

379. **31:30** (punct) no comma between verb and object
    **Apply:** `Deut.31.30` la: `conventus,` → `conventus`

380. **32:6** (punct) capital after ? twice (new direct questions, no alternative)
    **Apply:** `Deut.32.6` la: `nōnne is` → `Nōnne is`
    **Apply:** `Deut.32.6` la: `nōnne tuus` → `Nōnne tuus`

381. **32:15** (punct) verse-final colon (no speech, explanation or list) → . : 32:16 begins a sentence (Eum)
    **Apply:** `Deut.32.15` la: `sunt:` → `sunt.`

382. **32:17** (punct) verse-final colon → , : 32:18 goes on with the subject's participles (immemorēs, oblītī)
    **Apply:** `Deut.32.17` la: `formīdātī:` → `formīdātī,`

383. **32:19** (punct) participle with its object marked off; no comma between subject and object
    **Apply:** `Deut.32.19` la: `vidēns Jōva,` → `vidēns, Jōva`

384. **32:22** (punct) no comma between subject (ignis) and verb
    **Apply:** `Deut.32.22` la: `ignis,` → `ignis`

385. **32:24** (punct) colon before vērum (contrast, no explanation) → ;
    **Apply:** `Deut.32.24` la: `exitiō:` → `exitiō;`

386. **32:26** (punct) verse-final colon before the dependent nisi clause (32:27) → ,
    **Apply:** `Deut.32.26` la: `tollerem:` → `tollerem,`

387. **32:27** (punct) verse-final colon before quippe giving the reason (32:28) → ; (as before nam/enim); the brackets kept, an aside the sentence could lose
    **Apply:** `Deut.32.27` la: `tribuerent:` → `tribuerent;`

388. **32:35** (punct) colon before nam → ;
    **Apply:** `Deut.32.35` la: `pēs:` → `pēs;`

389. **32:36** (punct) colon between joined main clauses → ;; verse-final colon → . : 32:37's speech has its own inquiet and begins a sentence
    **Apply:** `Deut.32.36` la: `populō:` → `populō;`
    **Apply:** `Deut.32.36` la: `dēstitūtōs:` → `dēstitūtōs.`

390. **32:38** (punct) capital after ?
    **Apply:** `Deut.32.38` la: `surgant,` → `Surgant,`

391. **32:39** (punct) verse-final colon before the relative quī (32:40) → ,
    **Apply:** `Deut.32.39` la: `ēripiente:` → `ēripiente,`

392. **32:43** (punct) colon between main clauses (no explanation) → ;; existing note checked: at its words, accurate (LXX and Q ms add the line; NRSVue fn), kept
    **Apply:** `Deut.32.43` la: `ulcīscētur:` → `ulcīscētur;`

393. **32:44** (punct) detached apposition Nūnis fīliō marked off (as Joshua's Jōsuam, Nūnis fīlium,)
    **Apply:** `Deut.32.44` la: `Jōsuā` → `Jōsuā,`
    **Apply:** `Deut.32.44` la: `fīliō` → `fīliō,`

394. **32:46** (punct) colon before the dependent ut clause → ,
    **Apply:** `Deut.32.46` la: `præcipiātis:` → `præcipiātis,`

395. **32:47** (punct) colon before nam → ;
    **Apply:** `Deut.32.47` la: `pertinet:` → `pertinet;`

396. **32:49** (punct) paren flag: a relative clause takes commas, not brackets; the sentence runs on into 32:50
    **Apply:** `Deut.32.49` la: `Chananæam (quam` → `Chananæam, quam`
    **Apply:** `Deut.32.49` la: `trādō)` → `trādō,`

397. **32:50** (punct) colon before the dependent ut clause → ,; detached apposition frāter tuus marked off; verse-final colon before quoniam (32:51) → ,
    **Apply:** `Deut.32.50` la: `aggregandus:` → `aggregandus,`
    **Apply:** `Deut.32.50` la: `Aharōn` → `Aharōn,`
    **Apply:** `Deut.32.50` la: `tuus in` → `tuus, in`
    **Apply:** `Deut.32.50` la: `allēctus:` → `allēctus,`

398. **32:51** (punct) no ; before the dependent quātenus clause → ,
    **Apply:** `Deut.32.51` la: `sōlitūdine;` → `sōlitūdine,`

399. **33:4** (punct) verse-final colon (no explanation) → ; before et fuit (33:5)
    **Apply:** `Deut.33.4` la: `possidendam:` → `possidendam;`

400. **33:7** (punct) colon between main clauses (no explanation) → ;
    **Apply:** `Deut.33.7` la: `dēdūc:` → `dēdūc;`

401. **33:9** (punct) colon before sed (contrast) → ;
    **Apply:** `Deut.33.9` la: `nōvit:` → `nōvit;`

402. **33:10** (punct) colon between main clauses (no explanation) → ;
    **Apply:** `Deut.33.10` la: `docēbunt:` → `docēbunt;`

403. **33:11** (punct) colon between main clauses (no explanation) → ;
    **Apply:** `Deut.33.11` la: `favē:` → `favē;`

404. **33:24** (punct) verse-final colon (no explanation) → ; before 33:25
    **Apply:** `Deut.33.24` la: `intinget:` → `intinget;`

405. **34:2** (punct) verse-final colon inside the list of regions running on into 34:3 (tum austrālem) → ; (items with commas of their own)
    **Apply:** `Deut.34.2` la: `mare:` → `mare;`

406. **34:4** (punct) no comma before et joining names, nor before the accusative and infinitive
    **Apply:** `Deut.34.4` la: `Isaacō,` → `Isaacō`
    **Apply:** `Deut.34.4` la: `jūrāvī,` → `jūrāvī`

407. **34:8** (punct) colon (no explanation) → . : a new action (Quō … fīnītō, … pāruērunt, 34:9)
    **Apply:** `Deut.34.8` la: `diēs: quō` → `diēs. Quō`

408. **34:9** (punct) detached apposition and the participle phrase (adflātō) marked off; the bracketed aside kept (a reason the sentence could lose)
    **Apply:** `Deut.34.9` la: `Jōsuæ` → `Jōsuæ,`
    **Apply:** `Deut.34.9` la: `fīliō` → `fīliō,`
    **Apply:** `Deut.34.9` la: `imposuerat)` → `imposuerat),`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

409. **1:22** (para) para: NRSVue 1:22, the people ask for spies (At vōs …)
    **Apply:** `Deut.1.22` la: `\v 22` → `\p \v 22`

410. **2:16** (para) para: 1738 ¶ and NRSVue 2:16; the generation dead, the Lord speaks again
    **Apply:** `Deut.2.16` la: `\v 16` → `\p \v 16`

411. **18:3** (para) \p: new section (the priests' dues); 1738 ¶ and NRSVue agree
    **Apply:** `Deut.18.3` la: `\v 3` → `\p \v 3`

412. **19:8** (para) \p: new case (three more cities); 1738 ¶ and NRSVue agree
    **Apply:** `Deut.19.8` la: `\v 8` → `\p \v 8`

## Edge cases, for Nathan

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-13: "Accept them")

*Claude's recommendation (2026-12-13):* accept all. Items 1–412 were applied under the standing order.
- **Verse moves** (414–415, 417, 420–423, 430–434, 448–449, 451–458, 460–465, 469–470, 481–482, 490–495, 498–501, 505–512): each pair checked word for word against the gold (SAME ORDER); none separates a speech from its *inquit* (21:6–7 moves the introduction into 7 with its speech).
- **2:19–20**: God's speech stays open over 2:20–23 and reopens at the new paragraph, so 2:24's “Agite no longer opens a speech nobody introduces. The Hebrew and the NRSVue keep 2:20–23 inside the speech, and Castellio himself puts the matching note on Moab (2:10–12) inside God's reported words.
- **Sentences joined over a verse with no main verb** (425–426, 436–439, 458–459, 496–497, 514–515) and **over 1738's full stop** (441–442, 11:4–5; 514–515, 34:10–11): the second verse is a fragment or a list item; no word changes.
- **Paragraphs** on 1738's ¶ alone (427, 444, 446, 447) or the NRSVue alone (440, 443, 445, 466–467, 471–474, 476–480, 483–489, 514): the laws of 22–24 a paragraph each, as the NRSVue sets them.
- **Punctuation** (413, 416, 424, 428, 429, 435, 450, 468, 475, 502–504, 513): each follows `docs/style-rules.md`.

Checked and left: the eight 1738 misprints in the printed text (4:14, 8:2, 9:6, 16:11, 18:18, 22:16, 23:7, 23:18), each read on the page (`sources/archive/crops/1738-deut*.jpg`) and kept (decision 58), the edited text right; 9:15 *dēscendere* after *revertī* (1738 and 1573 both print it); 3:25 *suō veniam* (1738 and 1750 print it; 1573's OCR has no hit); 24:1 *scrībitō* (the Vulgate and KJV read it so); 18:8 no note. The notes at 24:18, 26:5, 31:23, 32:8, 32:43 and 33:8 checked and kept.

413. **1:24** (punct) colon (no explanation) → ;; edge: the participle phrase usque … profectī marked off after the relative subject quī
    **Apply:** `Deut.1.24` la: `contendērunt: quī` → `contendērunt; quī,`

414. **1:35** (slip,punct) edge: verse boundary: exceptō Cālēbō, Jephonis fīliō to 1:36, where the Hebrew and KJV have Caleb; no word changed
    **Apply:** `Deut.1.35` la: `jūrāvisset, exceptō Cālēbō, Jephonis fīliō.` → `jūrāvisset,`

415. **1:36** (slip,punct) edge: verse boundary, exceptō Cālēbō … fīliō from 1:35 (Hebrew 1:36 זוּלָתִי כָּלֵב); colon → ;; no comma in tum … tum of short phrases; no semicolon before the dependent quoniam clause
    **Apply:** `Deut.1.36` la: `36` → `36 exceptō Cālēbō, Jephonis fīliō.`
    **Apply:** `Deut.1.36` la: `vīsūrum:` → `vīsūrum;`
    **Apply:** `Deut.1.36` la: `eī,` → `eī`
    **Apply:** `Deut.1.36` la: `peragrāverat;` → `peragrāverat,`

416. **1:37** (punct) no comma between subject and verb (edge: the participle phrase contrā mē … īrātus stands before its subject and cannot be marked off without splitting it)
    **Apply:** `Deut.1.37` la: `Jōva,` → `Jōva`

417. **2:18** (slip) edge: verse boundary: et propius ad Ammonītās accessūrus to 2:19, as the Hebrew and KJV (וְקָרַבְתָּ opens 2:19); no word changed
    **Apply:** `Deut.2.18` la: `Ār, et propius ad Ammonītās accessūrus:` → `Ār,`

418. **2:19** (slip,quote) edge: verse boundary, words from 2:18; edge: God's speech left open, as the Hebrew and NRSVue keep 2:20–23 inside it, so that 2:24 does not reopen a speech nobody introduces (see 2:20)
    **Apply:** `Deut.2.19` la: `19` → `19 et propius ad Ammonītās accessūrus:`
    **Apply:** `Deut.2.19` la: `possidendam.”` → `possidendam.`

419. **2:20** (quote) edge: God's speech reopens at the new paragraph (2:19 left open); else 2:24 opens “Agite with no speaker named
    **Apply:** `Deut.2.20` la: `Ea` → `“Ea`

420. **2:21** (slip) edge: verse boundary: the destruction and settling of the Zamzummim (Hebrew 2:21 וַיַּשְׁמִידֵם … תַחְתָּם) from 2:22; colon before quemadmodum → ,
    **Apply:** `Deut.2.21` la: `cōnferendus.` → `cōnferendus. Sed iīs Jōvæ præsidiō dēlētīs atque exāctīs, Ammonītæ in eōrum sēdibus cōnsēdērunt,`

421. **2:22** (slip,punct) edge: verse boundary, first clause to 2:21 (Hebrew 2:22 begins כַּאֲשֶׁר = quemadmodum)
    **Apply:** `Deut.2.22` la: `22 Sed iīs Jōvæ præsidiō dēlētīs atque exāctīs, Ammonītæ in eōrum sēdibus cōnsēdērunt:` → `22`

422. **2:24** (slip) edge: verse boundary: Incipe … īnferre from 2:25 (Hebrew 2:24 ends הָחֵל רָשׁ וְהִתְגָּר בּוֹ מִלְחָמָה)
    **Apply:** `Deut.2.24` la: `terram.` → `terram. Incipe jam ejus invādere possessiōnem, et illī bellum īnferre.`

423. **2:25** (slip) edge: verse boundary, first sentence to 2:24 (Hebrew 2:25 begins הַיּוֹם הַזֶּה אָחֵל)
    **Apply:** `Deut.2.25` la: `Incipe jam ejus invādere possessiōnem, et illī bellum īnferre. Ego` → `Ego`

424. **3:26** (punct) no comma before the accusative and infinitive; before enim: ;; edge: comma between subject Jōva and verb removed, as 1:37
    **Apply:** `Deut.3.26` la: `vōs,` → `vōs`
    **Apply:** `Deut.3.26` la: `vetuit,` → `vetuit`
    **Apply:** `Deut.3.26` la: `facere:` → `facere;`

425. **4:9** (punct) edge: inner colon → , (nēve continues the nē clause); final . → : since 4:10 (vidēlicet quō diē …) has no main verb and explains ea quæ vīdistis
    **Apply:** `Deut.4.9` la: `vīdistis:` → `vīdistis,`
    **Apply:** `Deut.4.9` la: `doceātis.` → `doceātis:`

426. **4:10** (punct) edge: lower-case vidēlicet, continuing 4:9 (the verse is a fragment; Hebrew 4:10 continues 4:9)
    **Apply:** `Deut.4.10` la: `Vidēlicet` → `vidēlicet`

427. **4:23** (para) edge: 1738 ¶ here; the warning resumes after Moses' aside on his own fate (NRSVue breaks at 21 instead; present text none)
    **Apply:** `Deut.4.23` la: `\v 23` → `\p \v 23`

428. **4:34** (punct) edge: . → ? (direct question Aut temptāvit …, continuing 4:33's An audīvit …?; the relative clause belongs to it)
    **Apply:** `Deut.4.34` la: `fēcit.` → `fēcit?`

429. **4:41** (punct) edge: verse-final colon → , (4:42 is, inquam, … cōnfugeret resumes the relative clause)
    **Apply:** `Deut.4.41` la: `ōdisset:` → `ōdisset,`

430. **4:45** (slip) edge: verse boundary; cis Jordānem, in valle, ē regiōne domūs Phegōris is Hebrew 4:46 (בְּעֵבֶר הַיַּרְדֵּן בַּגַּיְא מוּל בֵּית פְּעוֹר); no word or order changed
    **Apply:** `Deut.4.45` la: `est cis Jordānem, in valle, ē regiōne domūs Phegōris,` → `est`

431. **4:46** (slip) edge: verse boundary, the words moved from 4:45 (Hebrew 4:46)
    **Apply:** `Deut.4.46` la: `46` → `46 cis Jordānem, in valle, ē regiōne domūs Phegōris,`

432. **4:47** (slip) edge: verse boundary; quī duo rēgēs … ad ortum sōlis is Hebrew 4:47 (שְׁנֵי מַלְכֵי הָאֱמֹרִי … מִזְרַח שָׁמֶשׁ), moved from 4:48
    **Apply:** `Deut.4.47` la: `rēgis,` → `rēgis, quī duo rēgēs fuērunt Amorræī Cisjordānīnī ad ortum sōlis,`

433. **4:48** (slip) edge: verse boundary; 4:47's words moved out, quī idem Hermōn dīcitur in from 4:49 (Hebrew 4:48 הוּא חֶרְמוֹן)
    **Apply:** `Deut.4.48` la: `quī duo rēgēs fuērunt Amorræī Cisjordānīnī ad ortum sōlis, ab` → `ab`
    **Apply:** `Deut.4.48` la: `Sēōnem,` → `Sēōnem, quī idem Hermōn dīcitur,`

434. **4:49** (slip) edge: verse boundary, quī idem Hermōn dīcitur moved to 4:48
    **Apply:** `Deut.4.49` la: `49 quī idem Hermōn dīcitur,` → `49`

435. **5:14** (punct) edge: comma splice → ;; the colons inside the neque list → , (members with aut kept with commas); , before aut ūllum removed; final colon → ; (5:15 et meminerīs)
    **Apply:** `Deut.5.14` la: `tuī,` → `tuī;`
    **Apply:** `Deut.5.14` la: `fīlia:` → `fīlia,`
    **Apply:** `Deut.5.14` la: `asinus,` → `asinus`
    **Apply:** `Deut.5.14` la: `jūmentum:` → `jūmentum,`
    **Apply:** `Deut.5.14` la: `peregrīnus:` → `peregrīnus,`
    **Apply:** `Deut.5.14` la: `tū:` → `tū;`

436. **5:32** (punct) edge: nec … nec short phrases, no comma; final . → , since 5:33 Utque … is a dependent clause with no main verb
    **Apply:** `Deut.5.32` la: `dextram,` → `dextram`
    **Apply:** `Deut.5.32` la: `dēflectātis.` → `dēflectātis,`

437. **5:33** (punct) edge: lower-case utque, continuing 5:32's sentence
    **Apply:** `Deut.5.33` la: `Utque` → `utque`

438. **6:1** (punct) edge: final . → , since 6:2 Ut … cōnservētis is a purpose clause with no main verb
    **Apply:** `Deut.6.1` la: `estis.` → `estis,`

439. **6:2** (punct) edge: lower-case ut, continuing 6:1
    **Apply:** `Deut.6.2` la: `Ut` → `ut`

440. **9:22** (para) new paragraph: the turn from Horeb to the other rebellions; NRSVue breaks here; 1738 does not
    **Apply:** `Deut.9.22` la: `\v 22` → `\p \v 22`

441. **11:4** (punct) the list of 11:2–6 runs on (tum … tum quæ): . → ; (1738 has the stop and Tum)
    **Apply:** `Deut.11.4` la: `est.` → `est;`

442. **11:5** (punct) with 11:4: Tum → tum, a list item not a sentence; colon → ;
    **Apply:** `Deut.11.5` la: `Tum` → `tum`
    **Apply:** `Deut.11.5` la: `vēnistis:` → `vēnistis;`

443. **11:13** (para) new section (the conditional promise); NRSVue breaks here
    **Apply:** `Deut.11.13` la: `\v 13` → `\p \v 13`

444. **11:16** (para,punct) 1738 ¶ here (the warning); colon before nam (11:17) → ;
    **Apply:** `Deut.11.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Deut.11.16` la: `adōrētis:` → `adōrētis;`

445. **12:13** (para) new law (the one place of sacrifice); NRSVue breaks here
    **Apply:** `Deut.12.13` la: `\v 13` → `\p \v 13`

446. **12:17** (para) 1738 ¶ here; new subject (tithes and offerings eaten only at the chosen place)
    **Apply:** `Deut.12.17` la: `\v 17` → `\p \v 17`

447. **14:19** (para,punct) 1738 ¶ here (winged swarming things after the birds); colon → ;
    **Apply:** `Deut.14.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Deut.14.19` la: `habētōte:` → `habētōte;`

448. **15:1** (slip) verse boundary: H 15:2 begins 'this is the manner of the remission'; cujus clause moved to v2, no word changed
    **Apply:** `Deut.15.1` la: `facitōte, cujus remissiōnis hæc erit ratiō.` → `facitōte,`

449. **15:2** (slip) verse boundary: receives v1's cujus clause (H 15:2)
    **Apply:** `Deut.15.2` la: `2` → `2 cujus remissiōnis hæc erit ratiō.`

450. **15:7** (punct) aut … aut of two short phrases sharing a verb: no comma
    **Apply:** `Deut.15.7` la: `dūrior,` → `dūrior`

451. **16:16** (slip,para,punct) verse boundary: H 16:16 ends 'not appear empty-handed', so Neque … compārentō moves from v17; et … et list of single words: no commas; \p: new section (the three pilgrim feasts), NRSVue breaks here
    **Apply:** `Deut.16.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Deut.16.16` la: `azȳmōrum,` → `azȳmōrum`
    **Apply:** `Deut.16.16` la: `septimānārum,` → `septimānārum`
    **Apply:** `Deut.16.16` la: `umbrāculōrum.` → `umbrāculōrum. Neque apud Jōvam vacuī compārentō,`

452. **16:17** (slip) verse boundary: Neque … compārentō moved to v16 (H)
    **Apply:** `Deut.16.17` la: `Neque apud Jōvam vacuī compārentō, prō` → `prō`

453. **19:17** (slip) verse boundary: H 19:18 begins 'the judges shall inquire diligently'; that sentence moves to v18
    **Apply:** `Deut.19.17` la: `erunt. Jūdicēs autem sēdulō inquīruntō.` → `erunt.`

454. **19:18** (slip,punct) verse boundary: receives Jūdicēs … inquīruntō from v17 (H); verse-final colon before apodosis (v19) → ,
    **Apply:** `Deut.19.18` la: `18` → `18 Jūdicēs autem sēdulō inquīruntō.`
    **Apply:** `Deut.19.18` la: `dīxisse:` → `dīxisse,`

455. **19:20** (slip,punct) colon between cum clause and main clause → ,; verse boundary: nēve miserēscitōte moves to v21, where H puts 'show no pity'
    **Apply:** `Deut.19.20` la: `audierint:` → `audierint,`
    **Apply:** `Deut.19.20` la: `suscipere, nēve miserēscitōte.` → `suscipere,`

456. **19:21** (slip) verse boundary: receives nēve miserēscitōte from v20 (H 19:21)
    **Apply:** `Deut.19.21` la: `21` → `21 nēve miserēscitōte.`

457. **20:16** (slip) verse boundary: H 20:17 begins 'you shall utterly destroy them'; sed illōs pervertitōte moves to v17, no word changed
    **Apply:** `Deut.20.16` la: `cōnservātōte, sed illōs pervertitōte,` → `cōnservātōte,`

458. **20:17** (slip,punct) verse boundary: receives sed illōs pervertitōte (H 20:17); final . → , since v18's nē clause depends on the command
    **Apply:** `Deut.20.17` la: `17` → `17 sed illōs pervertitōte,`
    **Apply:** `Deut.20.17` la: `præcipit.` → `præcipit,`

459. **20:18** (punct) the purpose clause depends on v17's command: lower-case nē (with v17 ending in ,)
    **Apply:** `Deut.20.18` la: `Nē` → `nē`

460. **21:3** (slip,punct) verse boundary: H 21:3 includes the elders' taking the heifer never worked or yoked, so ejus … vēxerit moves from v4, no word changed; no comma after ac before the nested quod clause
    **Apply:** `Deut.21.3` la: `ac,` → `ac`
    **Apply:** `Deut.21.3` la: `contigerit,` → `contigerit, ejus oppidī senātōrēs juvencam sūmuntō, quæ numquam agricolātiōnī adhibita fuerit, neque jugum vēxerit,`

461. **21:4** (slip) verse boundary: ejus … vēxerit moved to v3 (H 21:4 begins 'bring the heifer down')
    **Apply:** `Deut.21.4` la: `ejus oppidī senātōrēs juvencam sūmuntō, quæ numquam agricolātiōnī adhibita fuerit, neque jugum vēxerit, eamque` → `eamque`

462. **21:6** (slip) verse boundary: H 21:7 begins 'they shall answer and say'; et hæc verba prōnūntiantō: moves to v7 with its speech
    **Apply:** `Deut.21.6` la: `lavantō, et hæc verba prōnūntiantō:` → `lavantō,`

463. **21:7** (slip) verse boundary: receives the speech's introduction from v6 (H 21:7)
    **Apply:** `Deut.21.7` la: `7` → `7 et hæc verba prōnūntiantō:`

464. **21:22** (slip,punct) verse boundary: H 21:23 begins 'his corpse shall not remain'; ejus cadāver … sepelītōte moves to v23, no word changed; colon before the apodosis → ,
    **Apply:** `Deut.21.22` la: `ēgeritis: ejus cadāver in cruce nē pernoctātō, sed id eōdem diē sepelītōte:` → `ēgeritis,`

465. **21:23** (slip,punct) verse boundary: receives ejus … sepelītōte from v22 (H 21:23); colon before nam → ;
    **Apply:** `Deut.21.23` la: `23` → `23 ejus cadāver in cruce nē pernoctātō, sed id eōdem diē sepelītōte;`

466. **22:6** (para,punct) edge \p: new law (the bird's nest), NRSVue breaks; 1738 none; colon before the apodosis → ,
    **Apply:** `Deut.22.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Deut.22.6` la: `incubet:` → `incubet,`

467. **22:9** (para,punct) edge \p: the mixtures (9–11), NRSVue breaks; ; before the dependent nē clause → ,
    **Apply:** `Deut.22.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Deut.22.9` la: `cōnseritō;` → `cōnseritō,`

468. **22:15** (punct) no comma before the acc. + inf. that begins v16 (sēsē … dedisse)
    **Apply:** `Deut.22.15` la: `dēmōnstrātō,` → `dēmōnstrātō`

469. **22:18** (slip) verse boundary: H 22:19 begins 'they shall fine him a hundred shekels'; et centum … dētrāxerit moves to v19, no word changed
    **Apply:** `Deut.22.18` la: `castīgantō, et centum argenteīs multantō, eōsque patrī puellæ dantō, quoniam Isrāēlīticæ virginis nōminī dētrāxerit:` → `castīgantō,`

470. **22:19** (slip,punct) verse boundary: receives the fine and its reason from v18 (H 22:19); colon → ;
    **Apply:** `Deut.22.19` la: `19` → `19 et centum argenteīs multantō, eōsque patrī puellæ dantō, quoniam Isrāēlīticæ virginis nōminī dētrāxerit;`

471. **22:23** (para,punct) edge \p: new case (the betrothed virgin), NRSVue breaks; verse-final colon → , (apodosis in v24)
    **Apply:** `Deut.22.23` la: `\v 23` → `\p \v 23`
    **Apply:** `Deut.22.23` la: `compresserit:` → `compresserit,`

472. **22:28** (para,punct) edge \p: new case (the unbetrothed virgin), NRSVue breaks; verse-final colon → , (apodosis in v29)
    **Apply:** `Deut.22.28` la: `\v 28` → `\p \v 28`
    **Apply:** `Deut.22.28` la: `fuerint:` → `fuerint,`

473. **22:30** (para) edge \p: separate law (H 23:1), NRSVue breaks
    **Apply:** `Deut.22.30` la: `\v 30` → `\p \v 30`

474. **23:3** (para,punct) edge \p: Ammon and Moab (3–6), NRSVue breaks; colon before sed → ;; verse-final colon before the dependent quia clauses (v4) → ,
    **Apply:** `Deut.23.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Deut.23.3` la: `admittitor:` → `admittitor;`
    **Apply:** `Deut.23.3` la: `dōnātor:` → `dōnātor,`

475. **23:4** (punct) colon between coordinated quia clauses → ,; edge: detached apposition Beōris fīlium marked off
    **Apply:** `Deut.23.4` la: `ēgressīs:` → `ēgressīs,`
    **Apply:** `Deut.23.4` la: `Balaamum` → `Balaamum,`
    **Apply:** `Deut.23.4` la: `fīlium` → `fīlium,`

476. **23:7** (para,punct) ; before dependent quia clauses → , (high); edge \p: Edom and Egypt (7–8), NRSVue breaks
    **Apply:** `Deut.23.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Deut.23.7` la: `nē abhorrētōte; quia frāter` → `nē abhorrētōte, quia frāter`
    **Apply:** `Deut.23.7` la: `nē abhorrētōte; quia fuistis` → `nē abhorrētōte, quia fuistis`

477. **23:17** (para,punct) edge \p: new law, NRSVue breaks; neque … neque of short phrases sharing estō: no comma
    **Apply:** `Deut.23.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Deut.23.17` la: `quæquam,` → `quæquam`

478. **23:19** (para) edge \p: interest (19–20), NRSVue breaks
    **Apply:** `Deut.23.19` la: `\v 19` → `\p \v 19`

479. **23:21** (para,punct) edge \p: vows (21–23), NRSVue breaks; colon after the sī clause → ,; verse-final colon before the dependent cum clause (v22) → ,
    **Apply:** `Deut.23.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Deut.23.21` la: `nuncupāveris:` → `nuncupāveris,`
    **Apply:** `Deut.23.21` la: `commīseris:` → `commīseris,`

480. **23:24** (para,punct) edge \p: the neighbour's crops (24–25), NRSVue breaks; colon after the sī clause → ,
    **Apply:** `Deut.23.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Deut.23.24` la: `intrāveris:` → `intrāveris,`

481. **24:3** (slip,punct) verse boundary: H 24:3 ends 'or if the latter husband dies', so Aut sī … dūxerit moves from v4, no word changed; colon before the apodosis → ,; colon after dūxerit → ,
    **Apply:** `Deut.24.3` la: `habēbit:` → `habēbit,`
    **Apply:** `Deut.24.3` la: `dīmittitō.` → `dīmittitō. Aut sī dēcesserit vir ille, quī secundus eam dūxerit,`

482. **24:4** (slip,punct) verse boundary: Aut sī … dūxerit moved to v3 (H 24:4 begins 'her first husband may not'); brackets kept round the aside, comma after them before the nē clause
    **Apply:** `Deut.24.4` la: `Aut sī dēcesserit vir ille, quī secundus eam dūxerit: nē` → `nē`
    **Apply:** `Deut.24.4` la: `nefārium)` → `nefārium),`

483. **24:5** (para) edge \p: new law (the newly married man), NRSVue heading here
    **Apply:** `Deut.24.5` la: `\v 5` → `\p \v 5`

484. **24:7** (para,punct) ; between the protasis and its main clause → , (high); edge \p: new law (kidnapping), NRSVue breaks
    **Apply:** `Deut.24.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Deut.24.7` la: `vēndidisse;` → `vēndidisse,`

485. **24:8** (para) edge \p: leprosy with Miriam (8–9), NRSVue breaks at 8; 1738's ¶ is at 9
    **Apply:** `Deut.24.8` la: `\v 8` → `\p \v 8`

486. **24:10** (para) edge \p: pledges (10–13), NRSVue breaks
    **Apply:** `Deut.24.10` la: `\v 10` → `\p \v 10`

487. **24:16** (para) edge \p: separate law (each dies for his own sin), NRSVue breaks
    **Apply:** `Deut.24.16` la: `\v 16` → `\p \v 16`

488. **24:17** (para,punct) no comma before aut joining words of one noun (high); edge \p: justice for stranger, orphan, widow (17–18), NRSVue breaks
    **Apply:** `Deut.24.17` la: `\v 17 Peregrīnī,` → `\p \v 17 Peregrīnī`

489. **24:19** (para,punct) ; after the sī clause and colon before sed → , (high); edge \p: gleanings (19–22), NRSVue breaks
    **Apply:** `Deut.24.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Deut.24.19` la: `agrō;` → `agrō,`
    **Apply:** `Deut.24.19` la: `repetitō:` → `repetitō,`

490. **26:10** (slip) verse boundary: H 26:10 ends 'set it down before the LORD and bow down'; Tum illās … adōrātō, moves from v11, no word changed
    **Apply:** `Deut.26.10` la: `dedit.”` → `dedit.” Tum illās apud Jōvam Deum vestrum repōnitō, et eum cōram adōrātō,`

491. **26:11** (slip) verse boundary: Tum illās … adōrātō moved to v10 (H 26:11 begins 'you shall celebrate')
    **Apply:** `Deut.26.11` la: `Tum illās apud Jōvam Deum vestrum repōnitō, et eum cōram adōrātō, ac` → `ac`

492. **26:13** (slip,punct) verse boundary: H 26:13 ends 'I have not transgressed … nor forgotten'; nōn fēcī … oblītus: moves from v14, no word changed; colon between main clauses → ;
    **Apply:** `Deut.26.13` la: `īnstrūxistī:` → `īnstrūxistī; nōn fēcī contrā præcepta tua, neque ea sum oblītus:`

493. **26:14** (slip,punct) verse boundary: nōn fēcī … oblītus moved to v13 (H 26:14 begins 'I have not eaten'); verse-final colon → . (v15 begins a sentence)
    **Apply:** `Deut.26.14` la: `nōn fēcī contrā præcepta tua, neque ea sum oblītus: nihil` → `nihil`
    **Apply:** `Deut.26.14` la: `præcēpistī:` → `præcēpistī.`

494. **27:9** (slip) verse boundary: H 27:9 ends 'this day you have become the people of the LORD'; Tū hodiernō … tuī. moves from v10, no word changed
    **Apply:** `Deut.27.9` la: `Isrāēlīta.` → `Isrāēlīta. Tū hodiernō diē populus sīs Jōvæ Deī tuī.`

495. **27:10** (slip) verse boundary: Tū hodiernō … tuī moved to v9 (H 27:10 begins 'obey the LORD')
    **Apply:** `Deut.27.10` la: `10 Tū hodiernō diē populus sīs Jōvæ Deī tuī.` → `10`

496. **28:28** (punct) edge: v29's ut clause is the result of adficiet; final . → ,
    **Apply:** `Deut.28.28` la: `cordis.` → `cordis,`

497. **28:29** (punct) edge: lower-case ut, the result clause of v28
    **Apply:** `Deut.28.29` la: `Ut` → `ut`

498. **28:63** (slip,punct) verse boundary: H 28:63 ends 'you shall be plucked off the land'; Itaque … ītis; moves from v64, no word changed; colon between quemadmodum … ita → ,
    **Apply:** `Deut.28.63` la: `augendīs:` → `augendīs,`
    **Apply:** `Deut.28.63` la: `ēvertendīs.` → `ēvertendīs. Itaque exterminābiminī ex terrā, quam occupātum ītis;`

499. **28:64** (slip) verse boundary: Itaque … ītis moved to v63 (H 28:64 begins 'the LORD will scatter you')
    **Apply:** `Deut.28.64` la: `Itaque exterminābiminī ex terrā, quam occupātum ītis; vōsque` → `vōsque`

500. **28:65** (slip,punct) verse boundary: H 28:65 ends 'a trembling heart, failing eyes, a languishing spirit'; Tantāque … adficiet, moves from v66, no word changed; no comma after neque before the nested ubi clause; et … et of short phrases: no commas
    **Apply:** `Deut.28.65` la: `neque,` → `neque`
    **Apply:** `Deut.28.65` la: `habēbitis.` → `habēbitis. Tantāque vōs illīc et cordis trepidātiōne et oculōrum tābe et animī æstū adficiet,`

501. **28:66** (slip,para,punct) verse boundary: Tantāque … adficiet moved to v65 (H 28:66 begins 'your life shall hang in doubt'); its \p goes (it would fall inside a sentence; the NRSVue has none); verse-final colon → , (v67 goes on with the ut clause)
    **Apply:** `Deut.28.66` la: `\p \v 66 Tantāque vōs illīc et cordis trepidātiōne, et oculōrum tābe, et animī æstū adficiet, ut` → `\v 66 ut`
    **Apply:** `Deut.28.66` la: `habeātis:` → `habeātis,`

502. **29:17** (punct) colon → . so that 29.18 Nē quis … begins a sentence (independent warning)
    **Apply:** `Deut.29.17` la: `habentur:` → `habentur.`

503. **29:18** (punct) edge: capital Nē after 29.17 . ; aut … aut list of single words without commas (as vel lists); participle phrase hodiē … āversa marked off; colon between parallel nē clauses → ;
    **Apply:** `Deut.29.18` la: `nē quis` → `Nē quis`
    **Apply:** `Deut.29.18` la: `fēmina,` → `fēmina`
    **Apply:** `Deut.29.18` la: `familia,` → `familia`
    **Apply:** `Deut.29.18` la: `mēns` → `mēns,`
    **Apply:** `Deut.29.18` la: `impellātur:` → `impellātur;`

504. **29:23** (punct) colon before quærent, inquam (resumption, new main clause) → ;; flag Seboimōrum is the edited name form, no change
    **Apply:** `Deut.29.23` la: `ēvertit:` → `ēvertit;`

505. **30:9** (slip,punct) verse boundary: Heb/KJV 30:9 ends with the Lord again delighting in you as in your fathers; Castellio (and 1738) begin 30:10 with it; no word or order changed; colon → , before the sī clauses
    **Apply:** `Deut.30.9` la: `fētibus.` → `fētibus. Reconciliātus enim Jōva tam vestrō bonō dēlectābitur, quam majōrum vestrōrum dēlectātus fuerit,`

506. **30:10** (slip,punct) words moved to 30.9 (Heb 30:10 = if you obey … if you turn); no ; before the second sī clause
    **Apply:** `Deut.30.10` la: `10 Reconciliātus enim Jōva tam vestrō bonō dēlectābitur, quam majōrum vestrōrum dēlectātus fuerit:` → `10`
    **Apply:** `Deut.30.10` la: `cōnservābitis;` → `cōnservābitis,`

507. **31:14** (slip,punct,para) verse boundary: Heb/KJV 31:14 ends with Moses and Joshua going and presenting themselves at the tent; Castellio (and 1738) put it in 31:15; moved with its paragraph, no word or order changed; colon before command → ;
    **Apply:** `Deut.31.14` la: `moriendum:` → `moriendum;`
    **Apply:** `Deut.31.14` la: `præcipiam.”` → `præcipiam.” \p Ergō Mōsēs et Jōsua īvērunt, et in ōrāculārī tabernāculō adfuērunt,`

508. **31:15** (slip,para) words and \p moved into 31.14 (Heb 31:15 = the Lord appeared in the pillar of cloud)
    **Apply:** `Deut.31.15` la: `\p \v 15 Ergō Mōsēs et Jōsua īvērunt, et in ōrāculārī tabernāculō adfuērunt,` → `\v 15`

509. **32:20** (slip,punct) verse boundary: Sunt enim … perfidī is Hebrew/KJV 32:20b (כִּי דוֹר תַּהְפֻּכֹת … בָּנִים לֹא־אֵמֻן), moved from 32:21, no word or order changed, lines kept; comma before the indirect question
    **Apply:** `Deut.32.20` la: `vidēbō` → `vidēbō,`
    **Apply:** `Deut.32.20` la: `exitum.` → `exitum. \q1 Sunt enim perversa nātiō, \q2 fīliī perfidī,`

510. **32:21** (slip,punct) verse boundary (see 32:20): 21 begins at Hebrew הֵם קִנְאוּנִי = quī mē … inrītārunt; colon (no explanation) → ;
    **Apply:** `Deut.32.21` la: `21 Sunt enim perversa nātiō, \q2 fīliī perfidī, \q1` → `21`
    **Apply:** `Deut.32.21` la: `incendērunt:` → `incendērunt;`

511. **32:32** (slip,punct) verse boundary: quibus ūvæ … racēmī is Hebrew/KJV 32:32b (עֲנָבֵמוֹ עִנְּבֵי־רוֹשׁ אַשְׁכְּלֹת מְרֹרֹת), moved from 32:33, no word or order changed, lines kept; colon before the relative → ,
    **Apply:** `Deut.32.32` la: `agrīs:` → `agrīs, \q1 quibus ūvæ felleæ, \q2 quibus acerbī sunt racēmī,`

512. **32:33** (slip) verse boundary (see 32:32): 33 begins at Hebrew חֲמַת תַּנִּינִם יֵינָם = quārum vīnum vīrus est dracōnum
    **Apply:** `Deut.32.33` la: `quibus ūvæ felleæ, \q2 quibus acerbī sunt racēmī, \q1 quārum` → `quārum`

513. **33:29** (punct) edge: clipeum (acc.) is in apposition to Jōvam and quīque est … gladius a relative on Jōvam (Hebrew מָגֵן עֶזְרֶךָ וַאֲשֶׁר־חֶרֶב גַּאֲוָתֶךָ, both the Lord), so one question ending at gladius (1738 prints ? after clipeum); the statement Beātus es, ō Isrāēl ends before the direct question
    **Apply:** `Deut.33.29` la: `Isrāēl,` → `Isrāēl.`
    **Apply:** `Deut.33.29` la: `quis` → `Quis`
    **Apply:** `Deut.33.29` la: `clipeum?` → `clipeum,`

514. **34:10** (para,punct) edge: paragraph at the epilogue (NRSVue 10); the ablatives of 34:11–12 (tot ostentīs … tantā illā potestāte) depend on pār, so . → , (1738 prints a full stop and Tot)
    **Apply:** `Deut.34.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Deut.34.10` la: `nōtō.` → `nōtō,`

515. **34:11** (punct) edge (see 34:10): lower-case tot, the sentence running on from 34:10; verse-final colon before tum … (34:12), items in a list → ,
    **Apply:** `Deut.34.11` la: `Tot` → `tot`
    **Apply:** `Deut.34.11` la: `Ægyptum:` → `Ægyptum,`
