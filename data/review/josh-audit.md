# Josh: the final audit's changes

Built by `python -m pipeline audit Josh --proposals` from the readers' verses (`data/review/audit/Josh/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **11:20** (slip,punct) S: Jōvā → Jōva, subject of præcēperat (1738 Ioua; as 11:23 Mōsī Jōva præcēperat); no ; before the dependent quō clause → ,
    **Apply:** `Josh.11.20` la: `occurrerent;` → `occurrerent,`
    **Apply:** `Josh.11.20` la: `Jōvā præcēperat.` → `Jōva præcēperat.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:1** (punct) colon after the postquam clause → comma
    **Apply:** `Josh.1.1` la: `est:` → `est,`

3. **1:2** (punct) colon after the quandoquidem clause → comma
    **Apply:** `Josh.1.2` la: `est:` → `est,`

4. **1:3** (punct) colon before the sīcut clause → comma
    **Apply:** `Josh.1.3` la: `dō:` → `dō,`

5. **1:5** (punct) colon between main clauses → ;
    **Apply:** `Josh.1.5` la: `vīvēs:` → `vīvēs;`

6. **1:6** (punct) colon before nam → ;; no commas round the acc. and inf. mē … datūrum esse
    **Apply:** `Josh.1.6` la: `cōnfirmā:` → `cōnfirmā;`
    **Apply:** `Josh.1.6` la: `ego,` → `ego`
    **Apply:** `Josh.1.6` la: `esse,` → `esse`

7. **1:7** (punct) neque … neque short phrases, no comma; colon before the quō clause → comma
    **Apply:** `Josh.1.7` la: `dextram,` → `dextram`
    **Apply:** `Josh.1.7` la: `dēflectās:` → `dēflectās,`

8. **1:8** (punct) et … et short phrases, no comma
    **Apply:** `Josh.1.8` la: `cadent,` → `cadent`

9. **1:9** (punct) colon before the quoniam clause → comma
    **Apply:** `Josh.1.9` la: `vacuō:` → `vacuō,`

10. **1:11** (punct) ; before a participle phrase (no main clause) → comma
    **Apply:** `Josh.1.11` la: `invāsūrōs;` → `invāsūrōs,`

11. **1:13** (punct) no comma after ut before the nested quoniam clause; no comma before et joining two objects
    **Apply:** `Josh.1.13` la: `ut,` → `ut`
    **Apply:** `Josh.1.13` la: `quiētem,` → `quiētem`

12. **1:16** (punct) colon between two reported clauses joined by et → comma
    **Apply:** `Josh.1.16` la: `factūrōs:` → `factūrōs,`

13. **1:17** (punct) colon between clauses → ;
    **Apply:** `Josh.1.17` la: `obtemperātūrōs:` → `obtemperātūrōs;`

14. **1:18** (punct) colon between clauses → ;
    **Apply:** `Josh.1.18` la: `moritūrum:` → `moritūrum;`

15. **2:2** (punct) no comma before the acc. and inf.; verse-final colon closing the cum clause → comma (mīsit in 2:3)
    **Apply:** `Josh.2.2` la: `nūntiātum,` → `nūntiātum`
    **Apply:** `Josh.2.2` la: `regiōnem:` → `regiōnem,`

16. **2:4** (punct) colon after the cum clause → comma; no comma before the acc. and inf.
    **Apply:** `Josh.2.4` la: `occuluisset: respondet,` → `occuluisset, respondet`

17. **2:9** (punct) no comma before the acc. and inf.
    **Apply:** `Josh.2.9` la: `ego,` → `ego`

18. **2:10** (punct) apposition Sēhōnem et Ōgum closed by a comma
    **Apply:** `Josh.2.10` la: `Ōgum` → `Ōgum,`

19. **2:11** (punct) et … et short phrases, no comma
    **Apply:** `Josh.2.11` la: `cælō,` → `cælō`

20. **2:14** (punct) brackets round a sī clause the sentence needs → commas
    **Apply:** `Josh.2.14` la: `offerimus (sī` → `offerimus, sī`
    **Apply:** `Josh.2.14` la: `indicābitis)` → `indicābitis,`

21. **2:15** (punct) no comma before the bracketed aside
    **Apply:** `Josh.2.15` la: `fenestram,` → `fenestram`

22. **2:18** (punct) no comma before et joining nouns of one ablative absolute
    **Apply:** `Josh.2.18` la: `frātribusque,` → `frātribusque`

23. **2:20** (punct) colon after the sī clause → comma
    **Apply:** `Josh.2.20` la: `fēceris:` → `fēceris,`

24. **2:21** (punct) colon → ;; no comma after et before the ablative absolute
    **Apply:** `Josh.2.21` la: `dīmīsit: et,` → `dīmīsit; et`

25. **2:23** (punct) colon after the cum clause → comma
    **Apply:** `Josh.2.23` la: `revertissent:` → `revertissent,`

26. **3:3** (punct) no comma after ut before the nested cum clause; verse-final colon before sed (3:4) → comma
    **Apply:** `Josh.3.3` la: `ut,` → `ut`
    **Apply:** `Josh.3.3` la: `sequantur:` → `sequantur,`

27. **3:4** (punct) no comma before comparative quam
    **Apply:** `Josh.3.4` la: `propius,` → `propius`

28. **3:5** (punct) colon before the quoniam clause → comma
    **Apply:** `Josh.3.5` la: `indīxit:` → `indīxit,`

29. **3:7** (punct) no comma before the acc. and inf.
    **Apply:** `Josh.3.7` la: `intellegant,` → `intellegant`

30. **3:8** (punct) no comma after ut before the nested cum clause
    **Apply:** `Josh.3.8` la: `ut,` → `ut`

31. **3:10** (punct) no comma before the acc. and inf.
    **Apply:** `Josh.3.10` la: `sciētis,` → `sciētis`

32. **3:13** (punct) colon after the simul atque clause → comma
    **Apply:** `Josh.3.13` la: `posuerint:` → `posuerint,`

33. **3:15** (punct) colon before the bracketed aside dropped; comma after it closes the simul ac clause before restitit (3:16)
    **Apply:** `Josh.3.15` la: `sunt:` → `sunt`
    **Apply:** `Josh.3.15` la: `rīpās)` → `rīpās),`

34. **4:4** (punct) ablative absolute with words of its own marked off
    **Apply:** `Josh.4.4` la: `Jōsua` → `Jōsua,`

35. **4:6** (punct) verse-final colon closing the sī clause before respondeātis (4:7) → comma
    **Apply:** `Josh.4.6` la: `lapidēs:` → `lapidēs,`

36. **4:15-17** (punct) verse-final colon → . (4:18 can begin a sentence with Quī)
    **Apply:** `Josh.4.15-17` la: `exīrent:` → `exīrent.`

37. **4:18** (punct) capital after the . of 4:15-17; colon after the simul ac clause → comma
    **Apply:** `Josh.4.18` la: `quī` → `Quī`
    **Apply:** `Josh.4.18` la: `pressērunt:` → `pressērunt,`

38. **4:21** (punct) ? after an indirect question → comma; no comma after ut before the nested sī clause
    **Apply:** `Josh.4.21` la: `ut,` → `ut`
    **Apply:** `Josh.4.21` la: `lapidēs?` → `lapidēs,`

39. **4:22** (punct) no commas before the acc. and inf.
    **Apply:** `Josh.4.22` la: `iīs, Isrāēlītās,` → `iīs Isrāēlītās`

40. **4:23** (punct) verse-final colon before the ut clause (4:24) → comma
    **Apply:** `Josh.4.23` la: `siccāverat:` → `siccāverat,`

41. **5:1** (punct) colon after the postquam clause → comma
    **Apply:** `Josh.5.1` la: `siccāvisset:` → `siccāvisset,`

42. **5:6** (punct) no comma before the accusative and infinitive (twice)
    **Apply:** `Josh.5.6` la: `jūrāverat, nōn` → `jūrāverat nōn`
    **Apply:** `Josh.5.6` la: `esse,` → `esse`

43. **5:7** (punct) colon before the utpote phrase → comma
    **Apply:** `Josh.5.7` la: `præpūtiātī:` → `præpūtiātī,`

44. **5:9** (punct) no comma before the accusative and infinitive; colon before unde (consequence) → ;
    **Apply:** `Josh.5.9` la: `Jōsuæ,` → `Jōsuæ`
    **Apply:** `Josh.5.9` la: `Ægyptiō:` → `Ægyptiō;`

45. **5:10** (punct) participle phrase marked off
    **Apply:** `Josh.5.10` la: `Igitur` → `Igitur,`
    **Apply:** `Josh.5.10` la: `habentēs` → `habentēs,`

46. **5:11** (punct) no comma before et joining two objects of one verb
    **Apply:** `Josh.5.11` la: `pānēs,` → `pānēs`

47. **5:12** (punct) colon between main clauses → ;
    **Apply:** `Josh.5.12` la: `Isrāēlītæ:` → `Isrāēlītæ;`

48. **5:13** (punct,para) colon after the cum clause → comma; no comma before an; new paragraph at the change of speaker (Cui ille)
    **Apply:** `Josh.5.13` la: `Jōsua:` → `Jōsua,`
    **Apply:** `Josh.5.13` la: `es,` → `es`
    **Apply:** `Josh.5.13` la: `hostium?”` → `hostium?” \p`

49. **6:1** (punct) vel … vel of single words: no commas
    **Apply:** `Josh.6.1` la: `nēmō,` → `nēmō`
    **Apply:** `Josh.6.1` la: `exīret,` → `exīret`

50. **6:2** (punct) no comma before the accusative and infinitive; et … et list without commas
    **Apply:** `Josh.6.2` la: `“Scītō,` → `“Scītō`
    **Apply:** `Josh.6.2` la: `Hierichūntem,` → `Hierichūntem`
    **Apply:** `Josh.6.2` la: `rēgem,` → `rēgem`

51. **6:5** (punct) colon after the cum clause → comma; colon before the -que clause → comma
    **Apply:** `Josh.6.5` la: `audiētis:` → `audiētis,`
    **Apply:** `Josh.6.5` la: `vestīgiō:` → `vestīgiō,`

52. **6:10** (punct) aut … aut list of short phrases: no commas; colon before enim → ;
    **Apply:** `Josh.6.10` la: `ovārent,` → `ovārent`
    **Apply:** `Josh.6.10` la: `ēmitterent,` → `ēmitterent`
    **Apply:** `Josh.6.10` la: `imperāret:` → `imperāret;`

53. **6:11** (punct) colon after the postquam clause → comma
    **Apply:** `Josh.6.11` la: `circumīvit:` → `circumīvit,`

54. **6:12** (para,punct) new day: paragraph (NRSVue too); ubi clause marked off both sides, colon → comma
    **Apply:** `Josh.6.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Josh.6.12` la: `quoque` → `quoque,`
    **Apply:** `Josh.6.12` la: `surrēxit:` → `surrēxit,`

55. **6:16** (punct) comma before nam → ;
    **Apply:** `Josh.6.16` la: `“Ovāte,` → `“Ovāte;`

56. **6:17** (punct) et … et list: no comma after ipsa (the relative closed only); colon before the quoniam clause → comma
    **Apply:** `Josh.6.17` la: `ipsa,` → `ipsa`
    **Apply:** `Josh.6.17` la: `cōnservātīs:` → `cōnservātīs,`

57. **6:18** (punct) colon before the nē clause → comma; no comma between nē and the nested sī clause
    **Apply:** `Josh.6.18` la: `abstinēte: nē,` → `abstinēte, nē`

58. **6:19** (punct) no comma before -que joining two adjectives of one noun
    **Apply:** `Josh.6.19` la: `aēnea,` → `aēnea`

59. **6:24** (punct) no comma before et joining two objects; the nested relative after et closed, not opened
    **Apply:** `Josh.6.24` la: `autem, et,` → `autem et`

60. **7:1** (punct) detached apposition opened with a comma (as 7:18); colon before unde → ;
    **Apply:** `Josh.7.1` la: `Āchān` → `Āchān,`
    **Apply:** `Josh.7.1` la: `dēvōtīs:` → `dēvōtīs;`

61. **7:2** (punct) no comma before the accusative and infinitive; verse-final colon → comma (7:3 sed continues the report)
    **Apply:** `Josh.7.2` la: `referunt,` → `referunt`
    **Apply:** `Josh.7.2` la: `proficīscantur:` → `proficīscantur,`

62. **7:3** (punct) colon before enim → ;
    **Apply:** `Josh.7.3` la: `fatīget:` → `fatīget;`

63. **7:7** (punct) flag: capital after ? (a new sentence, a wish)
    **Apply:** `Josh.7.7` la: `quī` → `Quī`

64. **7:11** (punct) verse-final colon → . (7:12 Ideōque can begin a sentence)
    **Apply:** `Josh.7.11` la: `convāsārunt:` → `convāsārunt.`

65. **7:12** (punct) participle phrase after the conjunction closed by a comma; colon between main clauses → ;; no ; before the nisi clause → comma. Ideōque capital: 7:11 ends with .
    **Apply:** `Josh.7.12` la: `ideōque` → `Ideōque`
    **Apply:** `Josh.7.12` la: `sustinentēs` → `sustinentēs,`
    **Apply:** `Josh.7.12` la: `sacrātī:` → `sacrātī;`
    **Apply:** `Josh.7.12` la: `sum;` → `sum,`

66. **7:13** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.7.13` la: `dīcere,` → `dīcere`

67. **7:15** (punct) colon after the relative clause → comma
    **Apply:** `Josh.7.15` la: `fuerit:` → `fuerit,`

68. **7:16** (punct) verse-final colon → comma (7:17 captāque cannot begin a sentence)
    **Apply:** `Josh.7.16` la: `jēcit:` → `jēcit,`

69. **7:17** (punct) colon between main clauses → ;
    **Apply:** `Josh.7.17` la: `cognātiōnēs:` → `cognātiōnēs;`

70. **7:18** (punct) colon before the -que clause → comma
    **Apply:** `Josh.7.18` la: `virītim:` → `virītim,`

71. **7:19** (punct) colon between the two ut verbs → comma; indirect question marked off
    **Apply:** `Josh.7.19` la: `vērum:` → `vērum,`
    **Apply:** `Josh.7.19` la: `mihi` → `mihi,`
    **Apply:** `Josh.7.19` la: `fēcerīs` → `fēcerīs,`

72. **7:20** (punct) no commas round the accusative and infinitive
    **Apply:** `Josh.7.20` la: `Jōsuam,` → `Jōsuam`
    **Apply:** `Josh.7.20` la: `peccāsse,` → `peccāsse`

73. **7:22** (punct) verse-final colon → comma (the ablatives absolute lead into 7:23 capiunt)
    **Apply:** `Josh.7.22` la: `positō:` → `positō,`

74. **7:25** (punct) colon closing the cum clause after the quotation → comma
    **Apply:** `Josh.7.25` la: `perturbābit”:` → `perturbābit,”`

75. **8:1** (punct) colon before enim → ;
    **Apply:** `Josh.8.1` la: `adoriātur:` → `adoriātur;`

76. **8:2** (punct) colon → ; (new clause, not speech/explanation)
    **Apply:** `Josh.8.2` la: `dīriperent:` → `dīriperent;`

77. **8:3** (punct) first colon → ;
    **Apply:** `Josh.8.3` la: `adgredī:` → `adgredī;`

78. **8:5** (punct) colon → ;
    **Apply:** `Josh.8.5` la: `accēdam:` → `accēdam;`

79. **8:6** (punct) no comma before et joining the two participles; comma after the bracket closes the ablative absolute before 8:7; brackets kept (an aside)
    **Apply:** `Josh.8.6` la: `ēgressīs,` → `ēgressīs`
    **Apply:** `Josh.8.6` la: `ante)` → `ante),`

80. **8:9** (punct) participle phrase marked off
    **Apply:** `Josh.8.9` la: `Illī` → `Illī,`

81. **8:12** (punct) ; → , (the cum clause runs on into 8:13: no ; before a dependent clause)
    **Apply:** `Josh.8.12` la: `disposuisset;` → `disposuisset,`

82. **8:13** (punct) colon closing the cum clause before the main verb → ,
    **Apply:** `Josh.8.13` la: `conlocātīs:` → `conlocātīs,`

83. **8:14** (punct) ; before the adjective phrase nescius … (no main clause) → ,
    **Apply:** `Josh.8.14` la: `campum;` → `campum,`

84. **8:15** (punct) colon closing the cum clause → ,
    **Apply:** `Josh.8.15` la: `fugerent:` → `fugerent,`

85. **8:18** (punct) no comma before et joining the two participles of one ablative absolute
    **Apply:** `Josh.8.18` la: `Jōvā,` → `Jōvā`

86. **8:19** (punct) ablative absolute marked off both sides
    **Apply:** `Josh.8.19` la: `īnsidiæ` → `īnsidiæ,`

87. **8:20** (punct) colon after the ablative absolute → ,
    **Apply:** `Josh.8.20` la: `ēvectō:` → `ēvectō,`

88. **8:21** (punct) colon → ;; no comma before the accusative and infinitive
    **Apply:** `Josh.8.21` la: `persequentēs:` → `persequentēs;`
    **Apply:** `Josh.8.21` la: `intellegentēs,` → `intellegentēs`

89. **8:22** (punct) verse-final colon → . (8:23 begins a sentence)
    **Apply:** `Josh.8.22` la: `ēvāserit:` → `ēvāserit.`

90. **8:23** (punct) capital after 8:22's full stop
    **Apply:** `Josh.8.23` la: `rēgem` → `Rēgem`

91. **8:24** (punct) colon closing the postquam clause → ,; participle phrase closed
    **Apply:** `Josh.8.24` la: `trucīdātīs:` → `trucīdātīs,`
    **Apply:** `Josh.8.24` la: `conversī` → `conversī,`

92. **8:25** (punct) verse-final colon → . (8:26 begins a sentence); 12,000 = Hebrew
    **Apply:** `Josh.8.25` la: `fēminārum:` → `fēminārum.`

93. **8:26** (punct) capital after 8:25's full stop
    **Apply:** `Josh.8.26` la: `nec` → `Nec`

94. **8:27** (punct) ; before the dependent quemadmodum clause → ,
    **Apply:** `Josh.8.27` la: `Isrāēlītæ;` → `Isrāēlītæ,`

95. **8:28** (punct) verse-final colon → . (8:29 begins a sentence)
    **Apply:** `Josh.8.28` la: `manet:` → `manet.`

96. **8:29** (punct) capital after 8:28's full stop; colon → ;
    **Apply:** `Josh.8.29` la: `rēgem` → `Rēgem`
    **Apply:** `Josh.8.29` la: `vespertīnum:` → `vespertīnum;`

97. **8:33** (punct) no commas in the et … et and tum … tum lists of single words; verse-final colon → , (the ablative absolute runs on to perlēgit in 8:34)
    **Apply:** `Josh.8.33` la: `Isrāēlītīs,` → `Isrāēlītīs`
    **Apply:** `Josh.8.33` la: `senātōribus,` → `senātōribus`
    **Apply:** `Josh.8.33` la: `magistrātibus,` → `magistrātibus`
    **Apply:** `Josh.8.33` la: `peregrīnīs,` → `peregrīnīs`
    **Apply:** `Josh.8.33` la: `Ēbālī:` → `Ēbālī,`

98. **9:6** (punct) colon → ;; no comma before the accusative and infinitive, participle phrase marked off
    **Apply:** `Josh.9.6` la: `cōnferunt:` → `cōnferunt;`
    **Apply:** `Josh.9.6` la: `nūntiant, sēsē` → `nūntiant sēsē,`

99. **9:7** (punct) no comma before the accusative and infinitive; colon closing the cum clause before dīxērunt (9:8) → ,
    **Apply:** `Josh.9.7` la: `dīcerent,` → `dīcerent`
    **Apply:** `Josh.9.7` la: `percutere:` → `percutere,`

100. **9:8** (punct) no comma before the accusative and infinitive; first colon → ;
    **Apply:** `Josh.9.8` la: `Jōsuæ,` → `Jōsuæ`
    **Apply:** `Josh.9.8` la: `potestāte:` → `potestāte;`

101. **9:9** (punct) colon before nam → ;
    **Apply:** `Josh.9.9` la: `vēnimus:` → `vēnimus;`

102. **9:13** (punct) first colon → ; (second, an explanation, kept)
    **Apply:** `Josh.9.13` la: `sunt:` → `sunt;`

103. **9:16** (punct) no comma before et joining two infinitives of one verb
    **Apply:** `Josh.9.16` la: `esse,` → `esse`

104. **9:17** (punct) paren flag: brackets kept (an aside); the comma moves after the bracket to close the cum clause before 9:18
    **Apply:** `Josh.9.17` la: `pervēnissent,` → `pervēnissent`
    **Apply:** `Josh.9.17` la: `Cariathjārīmum)` → `Cariathjārīmum),`

105. **9:18** (punct) ; before the dependent quod clause → ,
    **Apply:** `Josh.9.18` la: `occīdērunt;` → `occīdērunt,`

106. **9:19** (punct) colon closing the cum clause → ,; no comma before the accusative and infinitive
    **Apply:** `Josh.9.19` la: `murmurāret:` → `murmurāret,`
    **Apply:** `Josh.9.19` la: `prīmōrēs,` → `prīmōrēs`

107. **9:21** (punct) colon before sed (contrast) → ;
    **Apply:** `Josh.9.21` la: `Vīvant:` → `Vīvant;`

108. **9:22** (punct) ablative absolute marked off; no comma before the accusative and infinitive
    **Apply:** `Josh.9.22` la: `Jōsua` → `Jōsua,`
    **Apply:** `Josh.9.22` la: `illīs` → `illīs,`
    **Apply:** `Josh.9.22` la: `dīcendō,` → `dīcendō`

109. **9:23** (punct) relative clause marked off (Castellio's comma before et kept: two verbs, one subject)
    **Apply:** `Josh.9.23` la: `vōbīs` → `vōbīs,`

110. **9:24** (punct) participle phrase marked off
    **Apply:** `Josh.9.24` la: `nōs` → `nōs,`

111. **10:1** (punct) no comma before the accusative and infinitive or before et joining two infinitives; colon closing the postquam clause → ,
    **Apply:** `Josh.10.1` la: `Adōnīsedecus,` → `Adōnīsedecus`
    **Apply:** `Josh.10.1` la: `Hāim,` → `Hāim`
    **Apply:** `Josh.10.1` la: `agere:` → `agere,`

112. **10:5** (punct) colon → ;
    **Apply:** `Josh.10.5` la: `faciunt:` → `faciunt;`

113. **10:8** (punct) paren flag: brackets kept (an aside giving the reason); the comma moves after the bracket to close the participle phrase before 10:9
    **Apply:** `Josh.10.8` la: `metueret,` → `metueret`
    **Apply:** `Josh.10.8` la: `trādente)` → `trādente),`

114. **10:11** (punct) colon closing the cum clause → ,; no comma before comparative quam
    **Apply:** `Josh.10.11` la: `essent:` → `essent,`
    **Apply:** `Josh.10.11` la: `periērunt,` → `periērunt`

115. **10:12** (punct) participle phrase marked off; poetry kept as set
    **Apply:** `Josh.10.12` la: `Jōsua` → `Jōsua,`

116. **10:14** (punct) no comma between subject and verb, none in the neque … neque pair of single words
    **Apply:** `Josh.10.14` la: `diēs,` → `diēs`
    **Apply:** `Josh.10.14` la: `ante,` → `ante`

117. **10:16** (punct) participle phrase marked off
    **Apply:** `Josh.10.16` la: `illī` → `illī,`

118. **10:17** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.10.17` la: `nūntiātur,` → `nūntiātur`

119. **10:19** (punct) no comma before et joining two infinitives of one verb
    **Apply:** `Josh.10.19` la: `persequī,` → `persequī`

120. **10:20** (punct) verse-final colon after the ablative absolute → , (main verb revertuntur in 10:21)
    **Apply:** `Josh.10.20` la: `dīlāpsīs:` → `dīlāpsīs,`

121. **10:23** (punct) verse-final colon → , (10:24 et … jubet continues)
    **Apply:** `Josh.10.23` la: `Isrāēlītās:` → `Isrāēlītās,`

122. **10:25** (punct) the speech has its inquit: colon after the cum clause → ,; colons inside → ; (before nam too)
    **Apply:** `Josh.10.25` la: `fēcissent:` → `fēcissent,`
    **Apply:** `Josh.10.25` la: `perterrefierī:` → `perterrefierī;`
    **Apply:** `Josh.10.25` la: `īnfrāctī:` → `īnfrāctī;`

123. **10:27** (punct) colon closing the cum clause → ,; participle phrase marked off
    **Apply:** `Josh.10.27` la: `fuissent:` → `fuissent,`
    **Apply:** `Josh.10.27` la: `eōs` → `eōs,`

124. **10:29** (punct) participle phrase closed; verse-final colon → ; (10:30 eāque … continues)
    **Apply:** `Josh.10.29` la: `dīgressus` → `dīgressus,`
    **Apply:** `Josh.10.29` la: `intulit:` → `intulit;`

125. **10:30** (punct) colon → ;
    **Apply:** `Josh.10.30` la: `relictō:` → `relictō;`

126. **10:37** (punct) colon → ;; no commas in the et … et list of short phrases
    **Apply:** `Josh.10.37` la: `pervertunt:` → `pervertunt;`
    **Apply:** `Josh.10.37` la: `rēgem,` → `rēgem`
    **Apply:** `Josh.10.37` la: `omnia,` → `omnia`

127. **10:39** (punct) no comma before et joining objects of one verb
    **Apply:** `Josh.10.39` la: `rēgem,` → `rēgem`

128. **10:40** (punct) colon → ;
    **Apply:** `Josh.10.40` la: `clīvōsa:` → `clīvōsa;`

129. **10:42** (punct) ; before the ablative absolute (no main clause) → ,; verse-final colon → , (main verb reversus est in 10:43)
    **Apply:** `Josh.10.42` la: `terrīs;` → `terrīs,`
    **Apply:** `Josh.10.42` la: `prōpugnante:` → `prōpugnante,`

130. **11:4** (punct) verse-final colon (no speech, list or explanation follows) → ;
    **Apply:** `Josh.11.4` la: `sunt:` → `sunt;`

131. **11:5** (punct) no comma between subject and verb (rēgēs castra)
    **Apply:** `Josh.11.5` la: `rēgēs,` → `rēgēs`

132. **11:6** (punct) colon before enim giving a reason → ;
    **Apply:** `Josh.11.6` la: `formīdāret:` → `formīdāret;`

133. **11:7** (punct) verse-final colon before et … persecūtus (no explanation) → ;
    **Apply:** `Josh.11.7` la: `fundit:` → `fundit;`

134. **11:8** (punct) colon before nam (11:9) giving a reason → ;
    **Apply:** `Josh.11.8` la: `prædīxerat:` → `prædīxerat;`

135. **11:10** (para,punct) new time and action (Eōdem tempore reversus); NRSVue breaks; colon before a reason (Hebrew kî) → ;
    **Apply:** `Josh.11.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Josh.11.10` la: `interēmit:` → `interēmit;`

136. **11:11** (punct) no comma before et joining two participles of one ablative absolute; verse-final colon → ; (11:12 goes on with -que)
    **Apply:** `Josh.11.11` la: `trucīdātīs,` → `trucīdātīs`
    **Apply:** `Josh.11.11` la: `cremāvit:` → `cremāvit;`

137. **11:15** (punct) relative clause closed by a comma before its resumptive ea, not a colon
    **Apply:** `Josh.11.15` la: `præcēperat:` → `præcēperat,`

138. **11:17** (punct) colon not before speech/list/explanation → ;
    **Apply:** `Josh.11.17` la: `positum:` → `positum;`

139. **11:18** (punct) close the ablative absolute (bellō … gestō) with a comma
    **Apply:** `Josh.11.18` la: `gestō` → `gestō,`

140. **11:22** (punct) verse-final colon (11:23 goes on with -que, no explanation) → ;
    **Apply:** `Josh.11.22` la: `Azōtī:` → `Azōtī;`

141. **12:2** (punct) list items with commas of their own (tum … tum …): ; not a verse-final colon
    **Apply:** `Josh.12.2` la: `terminum:` → `terminum;`

142. **12:3** (punct) as 12:2: ; between list items, before tum fīnēs Ōgī
    **Apply:** `Josh.12.3` la: `prōtendit:` → `prōtendit;`

143. **13:3** (punct) list items with commas of their own: verse-final colon → ;
    **Apply:** `Josh.13.3` la: `Hevæēnsis:` → `Hevæēnsis;`

144. **13:4** (punct) as 13:3: colon → ; before tum terra Giblæa
    **Apply:** `Josh.13.4` la: `Amorræōrum:` → `Amorræōrum;`

145. **13:13** (punct) colon before a reason (quippe) → ;
    **Apply:** `Josh.13.13` la: `exterminātīs:` → `exterminātīs;`

146. **13:25** (punct) list items with commas of their own (tum … tum, 13:26): colon → ;
    **Apply:** `Josh.13.25` la: `Rabbam:` → `Rabbam;`

147. **13:28** (punct) no comma before -que joining two words of one ablative absolute (as 13:23 oppidīs eōrumque pāgīs)
    **Apply:** `Josh.13.28` la: `oppidīs,` → `oppidīs`

148. **13:33** (punct) no ; before the dependent cum clause → ,
    **Apply:** `Josh.13.33` la: `hērēditātem;` → `hērēditātem,`

149. **14:5** (punct) quemadmodum clause closed by a comma before ita, not a colon
    **Apply:** `Josh.14.5` la: `præcēperat:` → `præcēperat,`

150. **14:7** (punct) participle phrase (nātus annōs quadrāgintā) marked off both sides
    **Apply:** `Josh.14.7` la: `Ego` → `Ego,`

151. **14:9** (punct) no comma before the accusative and infinitive (jūrāvit eam terram … fore)
    **Apply:** `Josh.14.9` la: `jūrāvit,` → `jūrāvit`

152. **14:13** (punct) participle phrase marked off both sides
    **Apply:** `Josh.14.13` la: `Jōsua` → `Jōsua,`

153. **14:14** (punct) no colon before the dependent quoniam clause → ,
    **Apply:** `Josh.14.14` la: `diem:` → `diem,`

154. **15:3** (punct) colons (no speech, list or explanation) → ; mid-verse and verse-final (16:4 goes on with et)
    **Apply:** `Josh.15.3` la: `Cadēsbarnēam:` → `Cadēsbarnēam;`
    **Apply:** `Josh.15.3` la: `circuit:` → `circuit;`

155. **15:5** (punct) no comma between verb and its complement (est salsus lacus)
    **Apply:** `Josh.15.5` la: `est,` → `est`

156. **15:6** (punct) colon before inde (next stage of the boundary) → ;
    **Apply:** `Josh.15.6` la: `Bēthaglam:` → `Bēthaglam;`

157. **15:7** (punct) colon before inde → ;
    **Apply:** `Josh.15.7` la: `fluviī:` → `fluviī;`

158. **15:9** (punct) colon before inde → ;
    **Apply:** `Josh.15.9` la: `Ephrōnis:` → `Ephrōnis;`

159. **15:11** (punct) colon before prōductusque → ;
    **Apply:** `Josh.15.11` la: `Sechrōnem:` → `Sechrōnem;`

160. **15:13** (punct) colon before eademque (a further clause, not an explanation) → ;
    **Apply:** `Josh.15.13` la: `appellāta:` → `appellāta;`

161. **15:54** (punct) relative clause closed by a comma, as 15:60 (quæ eadem est Cariathjārīm, et Rabba)
    **Apply:** `Josh.15.54` la: `Hebrōn` → `Hebrōn,`

162. **15:63** (punct) ; between main clauses joined in consequence (itaque), not a comma
    **Apply:** `Josh.15.63` la: `expellere,` → `expellere;`

163. **16:1** (punct) verse-final colon (16:2 goes on lower-case, inde) → ;
    **Apply:** `Josh.16.1` la: `Bēthēl:` → `Bēthēl;`

164. **16:6** (punct) two colons between stages of the boundary → ;
    **Apply:** `Josh.16.6` la: `septentriōne:` → `septentriōne;`
    **Apply:** `Josh.16.6` la: `Tanathsīlūntem:` → `Tanathsīlūntem;`

165. **17:3** (punct) detached apposition opened by a comma after quidem (it is already closed after trinepōs)
    **Apply:** `Josh.17.3` la: `quidem` → `quidem,`

166. **17:4** (punct) no comma before the accusative and infinitive (dēmōnstrārunt Jōvam); verse-final colon (17:5 acciditque) → ;
    **Apply:** `Josh.17.4` la: `dēmōnstrārunt,` → `dēmōnstrārunt`
    **Apply:** `Josh.17.4` la: `est:` → `est;`

167. **17:7** (punct) no comma between subject and verb (fīnēs … patent)
    **Apply:** `Josh.17.7` la: `Sichemam,` → `Sichemam`

168. **17:9** (punct) colon before patentque (a further clause) → ;
    **Apply:** `Josh.17.9` la: `interjectōrum:` → `interjectōrum;`

169. **17:10** (punct) verse-final colon (17:11 goes on with et habent) → ;
    **Apply:** `Josh.17.10` la: `conjūnctī:` → `conjūnctī;`

170. **17:11** (punct) no comma before et joining the list's last word (Thanachēnsēs et Mageddōnēnsēs)
    **Apply:** `Josh.17.11` la: `Thanachēnsēs,` → `Thanachēnsēs`

171. **18:2** (punct) colon after the cum clauses before the main clause → comma
    **Apply:** `Josh.18.2` la: `erant:` → `erant,`

172. **18:4** (punct) colon (no speech, list or explanation) → ;
    **Apply:** `Josh.18.4` la: `terram:` → `terram;`

173. **18:6** (punct) colon between main clauses → ;
    **Apply:** `Josh.18.6` la: `referte:` → `referte;`

174. **18:7** (punct) colon before dependent quoniam → comma; no comma before -que joining subjects nor between subject and verb
    **Apply:** `Josh.18.7` la: `habent:` → `habent,`
    **Apply:** `Josh.18.7` la: `Rūbēnēnsēs,` → `Rūbēnēnsēs`
    **Apply:** `Josh.18.7` la: `Manassis,` → `Manassis`

175. **18:9** (punct) colon between main clauses → ;
    **Apply:** `Josh.18.9` la: `peragrāvērunt:` → `peragrāvērunt;`

176. **18:10** (punct) ablative absolute marked off both sides
    **Apply:** `Josh.18.10` la: `Jōsua` → `Jōsua,`

177. **18:13** (punct) relative clause marked off
    **Apply:** `Josh.18.13` la: `montem` → `montem,`

178. **18:14** (punct) relative clause marked off; colon → . before Atque hoc est (as 18:19)
    **Apply:** `Josh.18.14` la: `monte` → `monte,`
    **Apply:** `Josh.18.14` la: `Jūdaicum: atque` → `Jūdaicum. Atque`

179. **18:15** (punct) no comma between subject phrase and verb; none splitting fontem aquārum Nephtōæ (cf. 15:9 fontem aquæ Nephtōæ)
    **Apply:** `Josh.18.15` la: `Cariathjārīmī,` → `Cariathjārīmī`
    **Apply:** `Josh.18.15` la: `aquārum,` → `aquārum`

180. **18:17** (punct) participle phrase marked off; detached apposition Rūbēnis fīliī as in 15:6
    **Apply:** `Josh.18.17` la: `Gelīlōtha` → `Gelīlōtha,`
    **Apply:** `Josh.18.17` la: `Bōhenis` → `Bōhenis,`
    **Apply:** `Josh.18.17` la: `fīliī` → `fīliī,`

181. **18:21** (punct) colon before the list (as 19:1)
    **Apply:** `Josh.18.21` la: `oppida,` → `oppida:`

182. **19:7** (punct) verse-final colon; 19:8 adds a further member (omnēsque pāgī) → ;
    **Apply:** `Josh.19.7` la: `pāgīs:` → `pāgīs;`

183. **19:11** (punct) participle phrase closed by a comma; no comma before et joining two objects of pertinent
    **Apply:** `Josh.19.11` la: `ēvectī` → `ēvectī,`
    **Apply:** `Josh.19.11` la: `Debāseth,` → `Debāseth`

184. **19:12** (punct) verse-final colon: ēlātī runs on with indeque … prōductī to pertingunt (19:13) → comma
    **Apply:** `Josh.19.12` la: `ēlātī:` → `ēlātī,`

185. **19:13** (punct) verse-final colon before the next stage (atque … fīniuntur) → ;
    **Apply:** `Josh.19.13` la: `Nēam:` → `Nēam;`

186. **19:26** (punct) colon between stages → ;; no comma before et joining two objects of pertingunt
    **Apply:** `Josh.19.26` la: `Messāl:` → `Messāl;`
    **Apply:** `Josh.19.26` la: `occidentem,` → `occidentem`

187. **19:27** (punct) no comma before et joining objects of pertinent (ad Zabulōniōs et ad vallem; Bēthēmec et Nehīēl); comma before et … exeunt kept
    **Apply:** `Josh.19.27` la: `Zabulōniōs,` → `Zabulōniōs`
    **Apply:** `Josh.19.27` la: `Bēthēmec,` → `Bēthēmec`

188. **19:28** (punct) verse-final colon before the next stage (reductīque … reflectuntur) → ;
    **Apply:** `Josh.19.28` la: `majōrem:` → `majōrem;`

189. **19:30** (punct) colon before the total (a further clause) → ;
    **Apply:** `Josh.19.30` la: `complexī:` → `complexī;`

190. **19:33** (punct) colon between stages → ;
    **Apply:** `Josh.19.33` la: `Lecūm:` → `Lecūm;`

191. **19:47** (punct) no comma between object and predicate accusative (Lesemam Danem … vocārunt)
    **Apply:** `Josh.19.47` la: `Lesemam, Danem,` → `Lesemam Danem`

192. **20:2** (punct) semicolon before the dependent ut clause (20:3) → comma
    **Apply:** `Josh.20.2` la: `sum;` → `sum,`

193. **20:5** (punct) colon before dependent quoniam → comma
    **Apply:** `Josh.20.5` la: `eī:` → `eī,`

194. **20:7** (punct) apposition id est Hebrōnem closed by a comma
    **Apply:** `Josh.20.7` la: `Hebrōnem` → `Hebrōnem,`

195. **21:2** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.21.2` la: `dēmōnstrārunt,` → `dēmōnstrārunt`

196. **21:12** (punct) no comma between object and the rest of the clause; apposition Jephonis fīliō marked off (as 21:1 Jōsuam, Nūnis fīlium,)
    **Apply:** `Josh.21.12` la: `pāgōs, Cālēbō` → `pāgōs Cālēbō,`
    **Apply:** `Josh.21.12` la: `fīliō` → `fīliō,`

197. **21:29** (punct) colon before the tally → comma, as every other tally in the chapter
    **Apply:** `Josh.21.29` la: `Ēngannīm:` → `Ēngannīm,`

198. **21:30** (punct) no comma between tribe and first city, as 21:17, 23, 28, 36, 38
    **Apply:** `Josh.21.30` la: `Āsēris,` → `Āsēris`

199. **21:41** (punct) no comma between subject and verb
    **Apply:** `Josh.21.41` la: `sita,` → `sita`

200. **21:43** (punct) no comma before atque joining occupandam/incolendam
    **Apply:** `Josh.21.43` la: `dedit,` → `dedit`

201. **21:44** (punct) ; before the dependent ut clause → ,
    **Apply:** `Josh.21.44` la: `jūrāverat;` → `jūrāverat,`

202. **22:1** (punct) ablative absolute marked off both sides
    **Apply:** `Josh.22.1` la: `Jōsua` → `Jōsua,`

203. **22:2** (punct) participle phrase marked off both sides
    **Apply:** `Josh.22.2` la: `quidem` → `quidem,`

204. **22:4** (punct) postquam clause marked off; colon after it → comma
    **Apply:** `Josh.22.4` la: `Nunc` → `Nunc,`
    **Apply:** `Josh.22.4` la: `vindicāvit:` → `vindicāvit,`

205. **22:7** (punct) comma closing the relative clause moved after the parenthesis
    **Apply:** `Josh.22.7` la: `dederat,` → `dederat`
    **Apply:** `Josh.22.7` la: `dedit)` → `dedit),`

206. **22:9** (punct) no comma before et joining subjects; participle phrase (ab Isrāēlītīs … dīgressī) opened by a comma
    **Apply:** `Josh.22.9` la: `Gadīnī,` → `Gadīnī`
    **Apply:** `Josh.22.9` la: `Manassis` → `Manassis,`

207. **22:10** (punct) colon after the ubi clause → comma
    **Apply:** `Josh.22.10` la: `pervēnērunt:` → `pervēnērunt,`

208. **22:11** (punct) no comma before the accusative and infinitive; verse-final colon after the ut clause → comma (main clause in v12)
    **Apply:** `Josh.22.11` la: `Isrāēlītæ,` → `Isrāēlītæ`
    **Apply:** `Josh.22.11` la: `Isrāēlītīs:` → `Isrāēlītīs,`

209. **22:15** (punct) participle phrase marked off both sides
    **Apply:** `Josh.22.15` la: `quī` → `quī,`

210. **22:17** (punct) comma closing the relative clause moved after the parenthesis
    **Apply:** `Josh.22.17` la: `sumus,` → `sumus`
    **Apply:** `Josh.22.17` la: `accēpit)` → `accēpit),`

211. **22:19** (punct) colon after the sī clause → comma; colon between main clauses → ;; no comma in the nēve … nēve pair
    **Apply:** `Josh.22.19` la: `est:` → `est,`
    **Apply:** `Josh.22.19` la: `possidēte:` → `possidēte;`
    **Apply:** `Josh.22.19` la: `Jōvam,` → `Jōvam`

212. **22:22** (punct) comma before the dependent ut clause after the parenthesis; verse-final colon before the apodosis (tum, v23) → comma
    **Apply:** `Josh.22.22` la: `Isrāēlītæ)` → `Isrāēlītæ),`
    **Apply:** `Josh.22.22` la: `faciendam:` → `faciendam,`

213. **22:24** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.22.24` la: `negent,` → `negent`

214. **22:26** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.22.26` la: `statuimus,` → `statuimus`

215. **22:28** (punct) no comma before aut joining words that share the verb; colon after the sī clause → comma
    **Apply:** `Josh.22.28` la: `nōbīs,` → `nōbīs`
    **Apply:** `Josh.22.28` la: `objēcerint:` → `objēcerint,`

216. **22:29** (punct) aut … aut list of short phrases: no commas
    **Apply:** `Josh.22.29` la: `sacrificium, aut` → `sacrificium aut`
    **Apply:** `Josh.22.29` la: `fertum,` → `fertum`

217. **22:30** (punct) no commas before et and -que joining the subjects
    **Apply:** `Josh.22.30` la: `sacerdōs,` → `sacerdōs`
    **Apply:** `Josh.22.30` la: `prīmōrēs,` → `prīmōrēs`

218. **22:31** (punct) no comma before the accusative and infinitive; colon before the dependent postquam clause → comma
    **Apply:** `Josh.22.31` la: `vidēmus,` → `vidēmus`
    **Apply:** `Josh.22.31` la: `versārī:` → `versārī,`

219. **22:33** (punct) comma closes the participle phrase, not between subject and verb
    **Apply:** `Josh.22.33` la: `dēlectātī Isrāēlītæ,` → `dēlectātī, Isrāēlītæ`

220. **22:34** (punct) no comma before the accusative and infinitive
    **Apply:** `Josh.22.34` la: `eōs,` → `eōs`

221. **23:2** (punct) no commas in the et … et list of single words (ruling 4B)
    **Apply:** `Josh.23.2` la: `senātōrēs,` → `senātōrēs`
    **Apply:** `Josh.23.2` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `Josh.23.2` la: `jūdicēs,` → `jūdicēs`

222. **23:6** (punct) verse-final colon inside the ut clause, which runs on (nec … 23:7) → ,
    **Apply:** `Josh.23.6` la: `dēflectātis:` → `dēflectātis,`

223. **23:7** (punct) ; inside the ut clause (sed … adhæreātis, 23:8, still dependent) → ,
    **Apply:** `Josh.23.7` la: `adōrētis;` → `adōrētis,`

224. **23:9** (punct) colon after the cum clause before its main clause → ,
    **Apply:** `Josh.23.9` la: `fēcerītis:` → `fēcerītis,`

225. **23:10** (punct) ; between two ablative absolutes (no clause) → ,
    **Apply:** `Josh.23.10` la: `persequentibus;` → `persequentibus,`

226. **23:12** (punct) verse-final colon after the sī clauses before the main clause scītōte (23:13) → ,
    **Apply:** `Josh.23.12` la: `habueritis:` → `habueritis,`

227. **23:13** (punct) no comma before the accusative and infinitive; no commas in the et … et list of short phrases
    **Apply:** `Josh.23.13` la: `scītōte,` → `scītōte`
    **Apply:** `Josh.23.13` la: `quandam,` → `quandam`
    **Apply:** `Josh.23.13` la: `obicem,` → `obicem`
    **Apply:** `Josh.23.13` la: `stimulum,` → `stimulum`

228. **23:15** (punct) ; between the quemadmodum clause and its main sīc futūrum esse → ,; verse-final ; before the dependent sī clause (23:16) → ,
    **Apply:** `Josh.23.15` la: `sit;` → `sit,`
    **Apply:** `Josh.23.15` la: `auferat;` → `auferat,`

229. **23:16** (punct) no comma after sī and utque before an ablative absolute (5A); colon before utque (the ut clause going on) → ,
    **Apply:** `Josh.23.16` la: `sī,` → `sī`
    **Apply:** `Josh.23.16` la: `adōrāverītis: utque,` → `adōrāverītis, utque`

230. **24:1** (punct) no commas in the et … et list of single words (as 23:2)
    **Apply:** `Josh.24.1` la: `senātōrēs,` → `senātōrēs`
    **Apply:** `Josh.24.1` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `Josh.24.1` la: `jūdicēs,` → `jūdicēs`

231. **24:6** (punct) no comma after et before the ablative absolute; verse-final colon after the cum clause before its main clause (ego … obruī, 24:7) → ,
    **Apply:** `Josh.24.6` la: `et,` → `et`
    **Apply:** `Josh.24.6` la: `invocārent:` → `invocārent,`

232. **24:8** (punct) colon after the cum clause → ,; participle phrase marked off; colon before a new action → ;
    **Apply:** `Josh.24.8` la: `fuissētis:` → `fuissētis,`
    **Apply:** `Josh.24.8` la: `eōsque` → `eōsque,`
    **Apply:** `Josh.24.8` la: `dēdidī:` → `dēdidī;`

233. **24:11** (punct) colon after the cum clause before its main clause → ,
    **Apply:** `Josh.24.11` la: `Hierichūntem:` → `Hierichūntem,`

234. **24:12** (punct) verse-final colon before the next main clause vōbīsque … dedī (24:13), no speech or explanation → ;
    **Apply:** `Josh.24.12` la: `fugāvī:` → `fugāvī;`

235. **24:17** (punct) colon between main clauses, no explanation → ;
    **Apply:** `Josh.24.17` la: `ēripuit:` → `ēripuit;`

236. **24:18** (punct) no comma before -que joining two objects of one verb; colon (consequence) → ;
    **Apply:** `Josh.24.18` la: `populōs,` → `populōs`
    **Apply:** `Josh.24.18` la: `extermināvit:` → `extermināvit;`

237. **24:20** (punct) no comma after sī before the ablative absolute (5A); colon after the sī clause → ,; colon between main clauses → ;
    **Apply:** `Josh.24.20` la: `sī,` → `sī`
    **Apply:** `Josh.24.20` la: `colētis:` → `colētis,`
    **Apply:** `Josh.24.20` la: `vōbīs:` → `vōbīs;`

238. **24:22** (para,punct) no comma before the accusative and infinitive; \p at the change of speaker inside the verse (Et illī)
    **Apply:** `Josh.24.22` la: `testāminī,` → `testāminī`
    **Apply:** `Josh.24.22` la: `colendum?”` → `colendum?” \p`

239. **24:26** (punct) colon after the cum clause → ,; verse-final colon before et “Ecce …” inquit (24:27), the speech led by inquit, not the colon → ;
    **Apply:** `Josh.24.26` la: `īnscrīpsisset:` → `īnscrīpsisset,`
    **Apply:** `Josh.24.26` la: `ērēxit:` → `ērēxit;`

240. **24:27** (punct) paren flag: brackets kept (an aside the sentence can lose); the comma moves from before the bracket to after it (as 2:15, 9:17)
    **Apply:** `Josh.24.27` la: `erit, (etenim` → `erit (etenim`
    **Apply:** `Josh.24.27` la: `est)` → `est),`

241. **24:29** (punct) comma off the opening ablative absolute (as Gen, 2 Sam, 1 Kgs Hīs ita gestīs,); 110 years = Hebrew
    **Apply:** `Josh.24.29` la: `gestīs` → `gestīs,`

242. **24:33** (punct) detached apposition marked off (as Jōsua, Nūnis fīlius, 24:29)
    **Apply:** `Josh.24.33` la: `quoque` → `quoque,`
    **Apply:** `Josh.24.33` la: `fīlius` → `fīlius,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

243. **5:14** (para) new paragraph at the change of speaker (Tum Jōsua)
    **Apply:** `Josh.5.14` la: `inquit.` → `inquit. \p`

244. **5:15** (para) new paragraph at the change of speaker
    **Apply:** `Josh.5.15` la: `\v 15` → `\p \v 15`

245. **11:21** (para) new episode (the Anakim, Per ea tempora); NRSVue breaks
    **Apply:** `Josh.11.21` la: `\v 21` → `\p \v 21`

## Edge cases, for Nathan

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-13: "Accept them")

Claude's recommendation: accept all 40. The verse moves (18:18–19 *prōgressumque … latus*, 21:13–14 *Lebnam*, 21:21–22 *Gazer*) put the words in the verse where the Hebrew and the KJV have them, inside one of Castellio's sentences; each checked against the settled text: the same words in the same order. The joins (8:10–11, 13:10–11) change no word: 13:11–12 have no verb of their own and go on 13:8's list, and 8:11's *Quī* can begin a sentence. 7:8 *quid dīcam* is a direct question, so `?`, with 7:9 *Quod cum audierint* starting the next sentence. The new paragraphs (4:14, 6:8, 6:27, 10:28–38 for each city, 13:14) follow the NRSVue where 1738 has none; the *et … et* and *sīve … sīve* lists (7:24, 11:16, 22:27) follow style-rules ruling 4B (2:1's *cum … tum* keeps its commas: 4B does not name it, so only its colon changes); the colons and brackets (5:5, 9:27, 10:6, 12:6, 13:21, 14:11, 17:15, 18:8, 19:9, 19:16, 22:25, 23:14) follow the rule card. 23:5's note is worth having: Castellio turns the Hebrew's promise (*will push them back … you shall possess*) into a past, against 23:4 and 23:13's nations still left; 1738 prints *fugauit exterminauitque … occupastis*. 24:9's unfinished *quī, cum …* is Castellio's own and stays as printed. Checked and left: the ten trace flags (1738 misprints and 7:12–13 *sacrilegum*, all documented in `josh-orig.md`), and the existing notes at 6:23 and 16:10.

246. **2:1** (punct) colon after the cum clause → comma. The reader also took the *cum … tum* phrases as the *tum … tum* rule (no commas); Claude keeps their commas, since ruling 4B names *tum … tum*, not *cum … tum*, and the other readers kept them
    **Apply:** `Josh.2.1` la: `vēnissent:` → `vēnissent,`

247. **4:14** (para,punct) edge: \p as the NRSVue (the Latin turns to a summary; 1738 has no ¶); quamdiū clause marked off
    **Apply:** `Josh.4.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Josh.4.14` la: `eum` → `eum,`
    **Apply:** `Josh.4.14` la: `vīxit` → `vīxit,`

248. **5:5** (punct) flag: brackets kept round the aside (the sentence can lose it); comma before them dropped, comma inside moved after them. Edge: or commas instead, as a relative clause?
    **Apply:** `Josh.5.5` la: `possent,` → `possent`
    **Apply:** `Josh.5.5` la: `circumcīsī,)` → `circumcīsī),`

249. **6:8** (para,punct) edge: new paragraph as the NRSVue (the orders end, the march begins; 1738 none)? Verse-final colon → comma (6:9 has no main verb and cannot begin a sentence)
    **Apply:** `Josh.6.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Josh.6.8` la: `subsequente:` → `subsequente,`

250. **6:27** (para) edge: new paragraph as the NRSVue (closing summary after the curse; 1738 none)?
    **Apply:** `Josh.6.27` la: `\v 27` → `\p \v 27`

251. **7:8** (punct) edge: the direct question takes ?; 7:9 Quod (relative connective, object of audierint) then begins a sentence
    **Apply:** `Josh.7.8` la: `hostibus:` → `hostibus?`

252. **7:9** (punct) edge, with 7:8: Quod capital, inside the cum clause (no comma); colon before the -que clause, same subject → comma
    **Apply:** `Josh.7.9` la: `quod,` → `Quod`
    **Apply:** `Josh.7.9` la: `nōs:` → `nōs,`

253. **7:24** (punct) apposition marked off; et … et list of short items without commas (edge: a list this long?); ablative absolute closed
    **Apply:** `Josh.7.24` la: `Āchānem` → `Āchānem,`
    **Apply:** `Josh.7.24` la: `chlamydem,` → `chlamydem`
    **Apply:** `Josh.7.24` la: `fīliōs,` → `fīliōs`
    **Apply:** `Josh.7.24` la: `fīliās,` → `fīliās`
    **Apply:** `Josh.7.24` la: `bovēs,` → `bovēs`
    **Apply:** `Josh.7.24` la: `asinōs,` → `asinōs`
    **Apply:** `Josh.7.24` la: `pecus,` → `pecus`
    **Apply:** `Josh.7.24` la: `tabernāculum,` → `tabernāculum`
    **Apply:** `Josh.7.24` la: `Isrāēlītīs` → `Isrāēlītīs,`

254. **8:10** (punct) verse-final colon → . (8:11 a connecting relative that can begin a sentence); edge: or a comma
    **Apply:** `Josh.8.10` la: `exercitum:` → `exercitum.`

255. **8:11** (punct) capital after 8:10's new full stop; goes with 8:10
    **Apply:** `Josh.8.11` la: `quī` → `Quī`

256. **9:27** (punct) colon before the connecting relative quæ rēs → ;; edge: or . with Quæ
    **Apply:** `Josh.9.27` la: `dēlēgisset:` → `dēlēgisset;`

257. **10:6** (punct) colon before quīn → ;; edge: the NRSVue starts a paragraph here (no ¶ in 1738), not added
    **Apply:** `Josh.10.6` la: `habeat:` → `habeat;`

258. **10:28** (para,punct) colon → ; (high); edge: \p for the new city (NRSVue 28, Castellio's sentence begins; no ¶ in 1738)
    **Apply:** `Josh.10.28` la: `\v 28` → `\p \v 28`
    **Apply:** `Josh.10.28` la: `relictō:` → `relictō;`

259. **10:31** (para,punct) participle phrase closed, ablative absolute marked off, verse-final colon → ; (high); edge: \p for the new city (NRSVue 31; no ¶ in 1738)
    **Apply:** `Josh.10.31` la: `\v 31` → `\p \v 31`
    **Apply:** `Josh.10.31` la: `prōgressus eam` → `prōgressus, eam,`
    **Apply:** `Josh.10.31` la: `castrīs oppugnāvit:` → `castrīs, oppugnāvit;`

260. **10:33** (para,punct) paren flag: a relative clause takes commas, not brackets (high); edge: \p (NRSVue 33; no ¶ in 1738)
    **Apply:** `Josh.10.33` la: `\v 33` → `\p \v 33`
    **Apply:** `Josh.10.33` la: `rēgem (quī` → `rēgem, quī`
    **Apply:** `Josh.10.33` la: `vēnerat)` → `vēnerat,`

261. **10:34** (para,punct) ablative absolute marked off, verse-final colon → ; (high); edge: \p for the new city (NRSVue 34)
    **Apply:** `Josh.10.34` la: `\v 34` → `\p \v 34`
    **Apply:** `Josh.10.34` la: `eam` → `eam,`
    **Apply:** `Josh.10.34` la: `positīs oppugnant:` → `positīs, oppugnant;`

262. **10:36** (para) edge: \p for the new city (NRSVue 36; no ¶ in 1738)
    **Apply:** `Josh.10.36` la: `\v 36` → `\p \v 36`

263. **10:38** (para) edge: \p for the new city (NRSVue 38; no ¶ in 1738)
    **Apply:** `Josh.10.38` la: `\v 38` → `\p \v 38`

264. **11:16** (punct) et … et list of single words/short phrases: no commas (style-rules); the comma before Isrāēlisque kept as the list's second member
    **Apply:** `Josh.11.16` la: `montānam,` → `montānam`
    **Apply:** `Josh.11.16` la: `merīdiānam,` → `merīdiānam`
    **Apply:** `Josh.11.16` la: `Gōsenem,` → `Gōsenem`
    **Apply:** `Josh.11.16` la: `campestria, et` → `campestria et`
    **Apply:** `Josh.11.16` la: `montem,` → `montem`

265. **12:6** (punct) colon between two main clauses → ;; edge: commas round the datives and possidendam taken out (no comma between object and verb)
    **Apply:** `Josh.12.6` la: `dēbellārant:` → `dēbellārant;`
    **Apply:** `Josh.12.6` la: `terram,` → `terram`
    **Apply:** `Josh.12.6` la: `Manassis, possidendam,` → `Manassis possidendam`

266. **13:10** (punct) 13:11–12 are further objects of crēvērunt (13:8), with no verb: . → ; (1738 prints .)
    **Apply:** `Josh.13.10` la: `Ammonītārum.` → `Ammonītārum;`

267. **13:11** (punct) with 13:10: Tum → tum, the list goes on (accusatives without a verb of their own)
    **Apply:** `Josh.13.11` la: `Tum` → `tum`

268. **13:14** (para,punct) no ; before the dependent quod clause → ,; edge: \p at Cēterum (the Levites aside), as the NRSVue
    **Apply:** `Josh.13.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Josh.13.14` la: `dedit;` → `dedit,`

269. **13:21** (punct) colon not before speech/list/explanation; prīncipēsque goes on as object (of occīdit, Hebrew: whom Moses struck, with the leaders of Midian) → ,
    **Apply:** `Josh.13.21` la: `occīdit:` → `occīdit,`

270. **14:11** (punct) no comma before the accusative and infinitive (scītō mē); participle phrase marked off; no comma before comparative quam (tam … quam, aliās … quam); colon inside the reported statement → ;; edge: placement of the commas round annōs nātum … quīnque
    **Apply:** `Josh.14.11` la: `scītō,` → `scītō`
    **Apply:** `Josh.14.11` la: `hodiē` → `hodiē,`
    **Apply:** `Josh.14.11` la: `tamen,` → `tamen`
    **Apply:** `Josh.14.11` la: `Mōsēs:` → `Mōsēs;`
    **Apply:** `Josh.14.11` la: `vīrēs,` → `vīrēs`

271. **17:15** (punct) edge: ; → , before the dependent sīquidem clause (subjunctive, subordinate here); or keep ; if sīquidem is read as nam
    **Apply:** `Josh.17.15` la: `Gigantum;` → `Gigantum,`

272. **18:8** (punct) colon before cum clause → comma; no comma before -que inside the ablative absolute; edge: second colon → comma before the reported acc. and inf. (a second part of the mandate; or ;)
    **Apply:** `Josh.18.8` la: `sunt:` → `sunt,`
    **Apply:** `Josh.18.8` la: `terrā,` → `terrā`
    **Apply:** `Josh.18.8` la: `reverterentur:` → `reverterentur,`

273. **18:18** (slip,punct) edge: verse boundary: prōgressumque ad septentriōnāle Bēthaglæ latus = H 19:19 (Beth-hoglah), moved to v19 within the same sentence, no word changed; colon → ;
    **Apply:** `Josh.18.18` la: `campum: prōgressumque ad septentriōnāle Bēthaglæ latus,` → `campum;`

274. **18:19** (slip) edge: receives the Beth-hoglah phrase from v18 (H 18:19 opens with it); sentence unchanged
    **Apply:** `Josh.18.19` la: `19` → `19 prōgressumque ad septentriōnāle Bēthaglæ latus,`

275. **19:9** (punct) edge (paren flag): the relative clause gives the reason the Hebrew states (too large for them), not a loseable aside → commas for brackets; or keep Castellio's brackets
    **Apply:** `Josh.19.9` la: `possessiōnem (quam` → `possessiōnem, quam`
    **Apply:** `Josh.19.9` la: `erant)` → `erant,`

276. **19:16** (punct) edge: colon → comma, as the same summary in 19:23, 31, 39, 48 (colon defensible as explanation)
    **Apply:** `Josh.19.16` la: `possessiō:` → `possessiō,`

277. **21:13** (slip) edge: verse boundary: Lebnam = H 21:13 (Libnah), moved from v14 within the same sentence, no word or order changed
    **Apply:** `Josh.21.13` la: `pōmœriīs,` → `pōmœriīs, Lebnam,`

278. **21:14** (slip) edge: gives Lebnam to v13 (H 21:14 opens with Jattir)
    **Apply:** `Josh.21.14` la: `Lebnam, Jattīr,` → `Jattīr,`

279. **21:21** (slip) edge: verse boundary: Gazer = H 21:21 (Gezer), moved from v22 within the same sentence, no word or order changed
    **Apply:** `Josh.21.21` la: `Ephrāimīticō,` → `Ephrāimīticō, Gazer,`

280. **21:22** (slip) edge: gives Gazer to v21 (H 21:22 opens with Kibzaim)
    **Apply:** `Josh.21.22` la: `Gazer, Cibsaim` → `Cibsaim`

281. **22:25** (punct) edge: two colons leading into no speech, list or explanation → ;
    **Apply:** `Josh.22.25` la: `distermināverit:` → `distermināverit;`
    **Apply:** `Josh.22.25` la: `Jōvā:` → `Jōvā;`

282. **22:27** (punct) no comma before the accusative and infinitive; edge: sīve … sīve … sīve of short phrases made uniform without commas (it had one comma of two)
    **Apply:** `Josh.22.27` la: `sacrificia,` → `sacrificia`
    **Apply:** `Josh.22.27` la: `objiciant,` → `objiciant`

283. **23:5** (note) R: Castellio has past (has driven out, you have occupied); Hebrew, LXX and NRSVue future (will push them back, you shall possess): what God will yet do with the nations left (23:4, 23:13). Edge: note or not
    **Apply:** `Josh.23.5` la: `occupāstis,` → `occupāstis\f + \fr 23:5 \ft Hebraicē יֶהְדֳּפֵם … וִירִשְׁתֶּם, ‘expellet … possidēbitis’.\f*,`

284. **23:14** (punct) colon (no speech or explanation follows) → ;. Edge: verse-final ; → : since vidēlicet … (23:15) explains what they are to fix in memory
    **Apply:** `Josh.23.14` la: `hūmānum:` → `hūmānum;`
    **Apply:** `Josh.23.14` la: `īnfīgite;` → `īnfīgite:`

285. **24:9** (punct) colon (no speech, list or explanation) → ;; verse-final colon after the cum clause before the main clause ego … (24:10) → ,. Edge: Castellio's quī never gets its verb (anacoluthon into ego, 24:10); the comma leaves it as printed
    **Apply:** `Josh.24.9` la: `lacesseret:` → `lacesseret;`
    **Apply:** `Josh.24.9` la: `arcessīsset:` → `arcessīsset,`
