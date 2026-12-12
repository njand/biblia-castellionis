# Exod: the final audit's changes

Built by `python -m pipeline audit Exod --proposals` from the readers' verses (`data/review/audit/Exod/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:23** (form) spacium → spatium, Gaffiot's form as the text has it elsewhere (spatium 5×)
    **Apply:** `Exod.2.23` la: `spacium` → `spatium`

2. **3:3** (form,punct) quā nam → quānam as the text has it elsewhere (5×); no comma before et joining infinitives of one verb
    **Apply:** `Exod.3.3` la: `accēdere,` → `accēdere`
    **Apply:** `Exod.3.3` la: `quā nam` → `quānam`

3. **6:12** (form) nē dum → nēdum (Gaffiot; the text's form elsewhere, e.g. 2 Sam 13, Dan 10:17)
    **Apply:** `Exod.6.12` la: `“nē dum` → `“nēdum`

4. **10:9** (para,form) para at change of speaker; maiōribusque → majōribusque (Gaffiot măjŏr; the text's majōr- elsewhere, 10:6)
    **Apply:** `Exod.10.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Exod.10.9` la: `maiōribusque` → `majōribusque`

5. **10:24** (para,punct,form) para: 1738 ¶, new scene; ablative absolute marked off; maiōribus → majōribus (as 10:6)
    **Apply:** `Exod.10.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Exod.10.24` la: `Pharaō` → `Pharaō,`
    **Apply:** `Exod.10.24` la: `maiōribus` → `majōribus`

6. **31:6** (punct,form) detached apposition marked off (1738 38:23 "Oholiabo, Achisamachi filio,"); colon → ; ; final colon kept before the list; Daniā capitalized as 35:34, 38:23 and the text elsewhere (Claude)
    **Apply:** `Exod.31.6` la: `Oholīābum` → `Oholīābum,`
    **Apply:** `Exod.31.6` la: `daniā tribū:` → `Daniā tribū;`

7. **35:34** (form,punct) the tribe's adjective capitalized as elsewhere (Daniā, Dania in the settled books; print dania); apposition Achīsāmāchī fīliō marked off
    **Apply:** `Exod.35.34` la: `Oholīābō` → `Oholīābō,`
    **Apply:** `Exod.35.34` la: `fīliō` → `fīliō,`
    **Apply:** `Exod.35.34` la: `daniā,` → `Daniā,`

8. **36:23** (form) print asserum; the noun is asser (asserēs ×10, asseribus in the settled text); adserum confuses it with adserō
    **Apply:** `Exod.36.23` la: `adserum` → `asserum`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

9. **12:17** (para,quote) para: 1738 ¶, a new section of the law; God's speech reopens with “
    **Apply:** `Exod.12.17` la: `\v 17 Pānēs` → `\p \v 17 “Pānēs`

10. **20:4** (para,quote,punct) new section of the law (images; NRSVue break), speech reopens; no comma before aut joining phrases that share exstet
    **Apply:** `Exod.20.4` la: `\v 4 Simulācrum` → `\p \v 4 “Simulācrum`
    **Apply:** `Exod.20.4` la: `cælō,` → `cælō`
    **Apply:** `Exod.20.4` la: `terrā, aut` → `terrā aut`

11. **20:7** (para,quote,punct) new commandment (NRSVue break), speech reopens; colon before enim → ;
    **Apply:** `Exod.20.7` la: `\v 7 Jōvæ` → `\p \v 7 “Jōvæ`
    **Apply:** `Exod.20.7` la: `adhibētō:` → `adhibētō;`

12. **20:8** (para,quote) new commandment (NRSVue break), speech reopens
    **Apply:** `Exod.20.8` la: `\v 8 Diem` → `\p \v 8 “Diem`

13. **20:12** (para,quote) new commandment (NRSVue break), speech reopens
    **Apply:** `Exod.20.12` la: `\v 12 Parentem` → `\p \v 12 “Parentem`

14. **20:17** (para,quote,punct) new commandment (NRSVue break), speech reopens; colon → ;; no comma before aut; relative clause marked off
    **Apply:** `Exod.20.17` la: `\v 17 Alterīus` → `\p \v 17 “Alterīus`
    **Apply:** `Exod.20.17` la: `concupīscitō:` → `concupīscitō;`
    **Apply:** `Exod.20.17` la: `servum,` → `servum`
    **Apply:** `Exod.20.17` la: `dēnique` → `dēnique,`

15. **29:44** (para,quote,punct) 1738 "id quod" lowercase inside Castellio's sentence from 42: no paragraph, no reopened “, lowercase id
    **Apply:** `Exod.29.44` la: `\p \v 44 “Id` → `\v 44 id`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

16. **1:4** (punct) verse-final colon → . (1:5 can begin a sentence)
    **Apply:** `Exod.1.4` la: `Āsēr:` → `Āsēr.`

17. **1:5** (punct) capital after 1:4's new stop
    **Apply:** `Exod.1.5` la: `fuitque` → `Fuitque`

18. **1:10** (punct) no comma after nē before the nested sī clause
    **Apply:** `Exod.1.10` la: `nē,` → `nē`

19. **1:11** (punct) colon → ; (no speech, explanation or list)
    **Apply:** `Exod.1.11` la: `opprimerent:` → `opprimerent;`

20. **1:16** (punct) no comma after ut before the nested phrase
    **Apply:** `Exod.1.16` la: `ut,` → `ut`

21. **1:19** (punct) no comma before the acc.+inf.; colon before enim → ;
    **Apply:** `Exod.1.19` la: `respondērunt,` → `respondērunt`
    **Apply:** `Exod.1.19` la: `Ægyptiās:` → `Ægyptiās;`

22. **2:6** (punct) colon → ;
    **Apply:** `Exod.2.6` la: `vāgientem:` → `vāgientem;`

23. **2:9** (punct) verse-final colon → . (2:10 can begin a sentence)
    **Apply:** `Exod.2.9` la: `nūtrīvit:` → `nūtrīvit.`

24. **2:10** (punct) capital after 2:9's new stop
    **Apply:** `Exod.2.10` la: `jamque` → `Jamque`

25. **2:11** (punct) colon → ;
    **Apply:** `Exod.2.11` la: `invīserat:` → `invīserat;`

26. **2:19** (punct) no comma before the acc.+inf.; comma before relative quī
    **Apply:** `Exod.2.19` la: `respondent,` → `respondent`
    **Apply:** `Exod.2.19` la: `dēfēnsās` → `dēfēnsās,`

27. **2:20** (punct) commas off the indirect questions and the ut clause
    **Apply:** `Exod.2.20` la: `fīliābus` → `fīliābus,`
    **Apply:** `Exod.2.20` la: `jubetque` → `jubetque,`

28. **2:21** (punct) verse-final colon → . (2:22 can begin a sentence)
    **Apply:** `Exod.2.21` la: `ēlocāvit:` → `ēlocāvit.`

29. **2:24** (punct) colon → ;
    **Apply:** `Exod.2.24` la: `exaudīvit:` → `exaudīvit;`

30. **3:2** (punct) colon → . (new subject, relative connective)
    **Apply:** `Exod.3.2` la: `rubō: quem` → `rubō. Quem`

31. **3:12** (para,punct) change of speaker; no comma before the acc.+inf.; none after quod before the nested clause
    **Apply:** `Exod.3.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Exod.3.12` la: `signī,` → `signī`
    **Apply:** `Exod.3.12` la: `quod,` → `quod`

32. **3:13** (punct) colon → ; (no speech or explanation)
    **Apply:** `Exod.3.13` la: `mittī:` → `mittī;`

33. **3:16** (punct) no comma before the acc.+inf. (twice)
    **Apply:** `Exod.3.16` la: `dīcitō,` → `dīcitō`
    **Apply:** `Exod.3.16` la: `dēmōnstrāvisse,` → `dēmōnstrāvisse`

34. **3:19** (punct) no comma before the acc.+inf.
    **Apply:** `Exod.3.19` la: `ego,` → `ego`

35. **4:4** (punct) the sentence ends with the speech; new action → . and capital
    **Apply:** `Exod.4.4` la: `ejus,” quod` → `ejus.” Quod`

36. **4:5** (punct) verse-final colon → . (4:6 begins a sentence with a capital)
    **Apply:** `Exod.4.5` la: `appāruisse:` → `appāruisse.`

37. **4:10** (punct) vocative marked off; colon before nam → ;
    **Apply:** `Exod.4.10` la: `fuī` → `fuī,`
    **Apply:** `Exod.4.10` la: `es:` → `es;`

38. **4:11** (para,punct) change of speaker; capital after ? before a new question (aut, annōn alternatives stay lower case)
    **Apply:** `Exod.4.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Exod.4.11` la: `quis perspicācem` → `Quis perspicācem`

39. **4:12** (punct) colon → ;
    **Apply:** `Exod.4.12` la: `modo:` → `modo;`

40. **4:13** (para,punct) change of speaker; vocative marked off
    **Apply:** `Exod.4.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Exod.4.13` la: `tē` → `tē,`

41. **4:14** (para,punct) change of speaker; colon → ;
    **Apply:** `Exod.4.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Exod.4.14` la: `perītum:` → `perītum;`

42. **4:15** (punct) colon → ;
    **Apply:** `Exod.4.15` la: `īnstruēs:` → `īnstruēs;`

43. **4:18** (punct) colon → . (new subject, relative connective)
    **Apply:** `Exod.4.18` la: `vīverent: quem` → `vīverent. Quem`

44. **4:19** (punct) comma closes the participle phrase before the main verb in 4:20
    **Apply:** `Exod.4.19` la: `petēbant)` → `petēbant),`

45. **4:20** (punct) no comma before et joining objects of one verb
    **Apply:** `Exod.4.20` la: `adhibet,` → `adhibet`

46. **4:21** (punct) colon → ;
    **Apply:** `Exod.4.21` la: `ēdās:` → `ēdās;`

47. **4:24** (para,punct) ¶ 1738 and NRSVue: new episode; verse-final colon → . (4:25 begins Sed)
    **Apply:** `Exod.4.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Exod.4.24` la: `necem:` → `necem.`

48. **4:25** (punct) colon → ;
    **Apply:** `Exod.4.25` la: `circumcīdit:` → `circumcīdit;`

49. **4:27** (punct) no comma between subject and verb
    **Apply:** `Exod.4.27` la: `monitū,` → `monitū`

50. **4:29** (punct) comma before the second main clause (own subject, 4:30) opening with the ablative absolute
    **Apply:** `Exod.4.29` la: `ambō` → `ambō,`

51. **4:31** (punct) no comma before the acc.+inf.
    **Apply:** `Exod.4.31` la: `fēcit,` → `fēcit`

52. **5:6** (punct) no comma between subject and its verb/object (Pharaō, eō ipsō diē)
    **Apply:** `Exod.5.6` la: `Pharaō,` → `Pharaō`

53. **5:7** (punct) verse-final colon → . (5:8 begins its own sentence, Et tamen …)
    **Apply:** `Exod.5.7` la: `jubērent:` → `jubērent.`

54. **5:8** (punct) colon before enim → ;
    **Apply:** `Exod.5.8` la: `deonerārent:` → `deonerārent;`

55. **5:11** (punct) colon → ; (contrast, tamen)
    **Apply:** `Exod.5.11` la: `possent:` → `possent;`

56. **5:13** (punct) ablative absolute continues 5:12's sentence: lower case
    **Apply:** `Exod.5.13` la: `Urgentibus` → `urgentibus`

57. **5:14** (punct) participle with words of its own marked off both sides
    **Apply:** `Exod.5.14` la: `præfectī` → `præfectī,`

58. **5:16** (punct) colon → ; (consequence, ita)
    **Apply:** `Exod.5.16` la: `exigī:` → `exigī;`

59. **5:18** (punct) colon → ; (no explanation, list or speech follows)
    **Apply:** `Exod.5.18` la: `operandum:` → `operandum;`

60. **5:21** (punct) colon → , (two acc.+inf. joined by -que)
    **Apply:** `Exod.5.21` la: `vocātōs:` → `vocātōs,`

61. **6:1** (punct) participle phrase after ut closed by a comma (vī coāctus,)
    **Apply:** `Exod.6.1` la: `coāctus` → `coāctus,`

62. **6:7** (punct) no comma before acc.+inf. after intellegant
    **Apply:** `Exod.6.7` la: `intellegant,` → `intellegant`

63. **6:9** (para,punct) God's speech ends, Moses reports: Castellio's ¶; colon before sed → ;
    **Apply:** `Exod.6.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Exod.6.9` la: `dētulit:` → `dētulit;`

64. **6:15** (punct) ; → , inside a simple list of names
    **Apply:** `Exod.6.15` la: `Jāmīn;` → `Jāmīn,`

65. **6:23** (punct) colon → , before the relative clause ex quā
    **Apply:** `Exod.6.23` la: `sorōrem:` → `sorōrem,`

66. **6:25** (punct) detached apposition Aharōnis fīlius marked off
    **Apply:** `Exod.6.25` la: `autem` → `autem,`
    **Apply:** `Exod.6.25` la: `fīlius` → `fīlius,`

67. **7:6** (para,punct) God's speech ends, action begins: Castellio's ¶; verse-final colon → , (7:7's participle phrase continues the sentence)
    **Apply:** `Exod.7.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Exod.7.6` la: `sunt:` → `sunt,`

68. **7:14** (punct) verse-final colon → . (7:15 begins a sentence, Convenītō)
    **Apply:** `Exod.7.14` la: `persevērat:` → `persevērat.`

69. **7:16** (punct) no comma before acc.+inf. after dīcitō
    **Apply:** `Exod.7.16` la: `dīcitō,` → `dīcitō`

70. **7:20** (para,punct) speech → action: new paragraph (the Latin, the NRSVue); verse-final colon → . (7:21 Mortuīsque begins a sentence)
    **Apply:** `Exod.7.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Exod.7.20` la: `sanguinem:` → `sanguinem.`

71. **7:22** (punct) verse-final colon → . (7:23 Sed … begins a sentence)
    **Apply:** `Exod.7.22` la: `dīxerat:` → `dīxerat.`

72. **8:2** (punct) no comma before acc.+inf.; verse-final colon → . (8:3 Quārum begins a sentence)
    **Apply:** `Exod.8.2` la: `est,` → `est`
    **Apply:** `Exod.8.2` la: `rānīs:` → `rānīs.`

73. **8:4** (punct) no comma in an et … et list of short phrases
    **Apply:** `Exod.8.4` la: `populum,` → `populum`

74. **8:5** (punct) verse-final colon → . (8:6 Quō factō begins a sentence)
    **Apply:** `Exod.8.5` la: `rānæ:` → `rānæ.`

75. **8:10** (para,punct) dialogue: Pharaoh, then Moses (inline \p before Et Mōsēs); no comma before acc.+inf. after intellegās
    **Apply:** `Exod.8.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Exod.8.10` la: `inquit.` → `inquit. \p`
    **Apply:** `Exod.8.10` la: `intellegās,` → `intellegās`

76. **8:16** (punct) ablative absolute (with its relative clause) marked off both sides
    **Apply:** `Exod.8.16` la: `Aharōn` → `Aharōn,`

77. **8:17** (punct) no comma in a tum … tum pair of single words (as 8:18)
    **Apply:** `Exod.8.17` la: `bipedēs,` → `bipedēs`

78. **8:18** (punct) magī → Magī, as the text has it at 7:11 (old 7:10), 7:22, 8:7
    **Apply:** `Exod.8.18` la: `magī` → `Magī`

79. **8:19** (punct) no comma before acc.+inf.; colon before sed → ;
    **Apply:** `Exod.8.19` la: `sunt,` → `sunt`
    **Apply:** `Exod.8.19` la: `Deī:` → `Deī;`

80. **8:20** (punct) ubi-clause after the subject marked off both sides
    **Apply:** `Exod.8.20` la: `Mōsēs` → `Mōsēs,`

81. **8:21** (punct) no commas in an et … et list of short phrases
    **Apply:** `Exod.8.21` la: `eum,` → `eum`
    **Apply:** `Exod.8.21` la: `adseculās,` → `adseculās`
    **Apply:** `Exod.8.21` la: `populum,` → `populum`
    **Apply:** `Exod.8.21` la: `domōs,` → `domōs`

82. **8:22** (punct) colon before the ut-clause → ,
    **Apply:** `Exod.8.22` la: `factūrum:` → `factūrum,`

83. **8:24** (punct) no comma before et/-que joining words that share the verb
    **Apply:** `Exod.8.24` la: `Pharaōnis,` → `Pharaōnis`
    **Apply:** `Exod.8.24` la: `Pharaōniōrum,` → `Pharaōniōrum`

84. **8:29** (para,punct) dialogue: Moses answers Pharaoh's direct speech; colon before vērum → ;
    **Apply:** `Exod.8.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Exod.8.29` la: `abigat:` → `abigat;`

85. **9:3** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Exod.9.3` la: `scīret,` → `scīret`

86. **9:7** (punct) 2.4 ablative absolute marked off; no comma before the accusative and infinitive
    **Apply:** `Exod.9.7` la: `Pharaō` → `Pharaō,`
    **Apply:** `Exod.9.7` la: `nūntiīs comperisset,` → `nūntiīs, comperisset`

87. **9:8** (punct) 2.4 ablative absolute marked off; verse-final colon → . (9 begins a sentence)
    **Apply:** `Exod.9.8` la: `āerem` → `āerem,`
    **Apply:** `Exod.9.8` la: `Pharaōne spargeret:` → `Pharaōne, spargeret.`

88. **9:9** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Exod.9.9` la: `Quæ` → `Quæ,`

89. **9:12** (punct) 2.4 no comma after ut before the nested clause
    **Apply:** `Exod.9.12` la: `ut,` → `ut`

90. **9:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Exod.9.14` la: `intellegās,` → `intellegās`

91. **9:24** (punct) 2.4 no comma before et joining two participles of one ablative absolute; verse-final colon → . (25 begins a sentence)
    **Apply:** `Exod.9.24` la: `fulguribus,` → `fulguribus`
    **Apply:** `Exod.9.24` la: `extiterat:` → `extiterat.`

92. **9:28** (punct) 2.3 comma between main clauses → ;
    **Apply:** `Exod.9.28` la: `dēsinat,` → `dēsinat;`

93. **9:29** (para,punct) para at change of speaker; colon before speech
    **Apply:** `Exod.9.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Exod.9.29` la: `Mōsēs,` → `Mōsēs:`

94. **9:30** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Exod.9.30` la: `habeō,` → `habeō`

95. **9:31** (punct) verse-final colon → . (32 begins a sentence with At)
    **Apply:** `Exod.9.31` la: `siliquābātur:` → `siliquābātur.`

96. **9:33** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Exod.9.33` la: `ēgressus` → `ēgressus,`

97. **10:1** (punct) 2.2 before nam ; not ,; verse-final colon → , (2 continues the purpose clause with utque)
    **Apply:** `Exod.10.1` la: `“Pharaōnem,` → `“Pharaōnem;`
    **Apply:** `Exod.10.1` la: `ēdam:` → `ēdam,`

98. **10:5** (punct) 2.2 colon (no speech, list or explanation) → ;
    **Apply:** `Exod.10.5` la: `possit:` → `possit;`

99. **10:6** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Exod.10.6` la: `conversus` → `conversus,`

100. **10:7** (para,punct) para: 1738 ¶, NRSVue; colon before speech; colon before an → ;
    **Apply:** `Exod.10.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Exod.10.7` la: `adloquuntur,` → `adloquuntur:`
    **Apply:** `Exod.10.7` la: `colant:` → `colant;`

101. **10:13** (punct) 2.4 no comma after quī before the nested cum-clause; verse-final colon → . (14 begins a sentence)
    **Apply:** `Exod.10.13` la: `quī,` → `quī`
    **Apply:** `Exod.10.13` la: `invēxit:` → `invēxit.`

102. **10:15** (punct) 2.4 no comma before atque/-que joining words that share a verb
    **Apply:** `Exod.10.15` la: `coopertā,` → `coopertā`
    **Apply:** `Exod.10.15` la: `terrestrēs,` → `terrestrēs`

103. **10:17** (punct) 2.4 quæsō parenthesis marked off; colon → ;
    **Apply:** `Exod.10.17` la: `ignōsce quæsō` → `ignōsce, quæsō,`
    **Apply:** `Exod.10.17` la: `peccātum:` → `peccātum;`

104. **10:18** (punct) 2.4 participle phrase marked off both sides; verse-final colon → . (19 begins a sentence)
    **Apply:** `Exod.10.18` la: `Ille` → `Ille,`
    **Apply:** `Exod.10.18` la: `est:` → `est.`

105. **10:21** (punct) verse-final colon → . (22 begins a sentence)
    **Apply:** `Exod.10.21` la: `porrēxit:` → `porrēxit.`

106. **10:25** (para,punct) para at change of speaker; no comma before et joining two objects; verse-final colon → . (26 begins a sentence)
    **Apply:** `Exod.10.25` la: `\v 25` → `\p \v 25`
    **Apply:** `Exod.10.25` la: `victimās,` → `victimās`
    **Apply:** `Exod.10.25` la: `operēmur:` → `operēmur.`

107. **10:28** (punct) 2.2 colon before nam → ;
    **Apply:** `Exod.10.28` la: `subeās:` → `subeās;`

108. **11:1** (punct) 2.4 no comma before the accusative and infinitive; the ablative absolute inside it marked off both sides
    **Apply:** `Exod.11.1` la: `Jōva, Pharaōnem` → `Jōva Pharaōnem,`

109. **11:2** (punct) 2.4 no comma in a short et … et pair; verse-final colon → . (3 begins a sentence)
    **Apply:** `Exod.11.2` la: `vīcīnō,` → `vīcīnō`
    **Apply:** `Exod.11.2` la: `vāsa:` → `vāsa.`

110. **11:3** (punct) 2.2 colon (no speech or explanation) → ;
    **Apply:** `Exod.11.3` la: `conciliāvit:` → `conciliāvit;`

111. **11:5** (punct) colon before nec nōn (a genitive continuing the list, no clause) → ,
    **Apply:** `Exod.11.5` la: `trūderent:` → `trūderent,`

112. **11:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Exod.11.9` la: `didicerat,` → `didicerat`

113. **12:5** (punct) 2.4 no comma before an; verse-final colon → . (6 begins a sentence)
    **Apply:** `Exod.12.5` la: `sit,` → `sit`
    **Apply:** `Exod.12.5` la: `hædus:` → `hædus.`

114. **12:6** (punct) 2.4 no comma after quī before the nested clause (as 10:13)
    **Apply:** `Exod.12.6` la: `Quī,` → `Quī`

115. **12:7** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Exod.12.7` la: `ambō,` → `ambō`

116. **12:9** (punct) 2.2 colon before sed → ;
    **Apply:** `Exod.12.9` la: `comeditōte:` → `comeditōte;`

117. **12:10** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.10` la: `facitōte:` → `facitōte;`

118. **12:11** (punct) 2.2 colon before a dependent quoniam-clause → ,
    **Apply:** `Exod.12.11` la: `trepidanter:` → `trepidanter,`

119. **12:15** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.15` la: `tollētis:` → `tollētis;`

120. **12:16** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.16` la: `patrābitis:` → `patrābitis;`

121. **12:18** (punct) verse-final colon → . (19 begins a sentence)
    **Apply:** `Exod.12.18` la: `fermentātīs:` → `fermentātīs.`

122. **12:19** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.19` la: `habēbitis:` → `habēbitis;`

123. **12:20** (punct) 2.4 inquam marked off; colon before sed → ;
    **Apply:** `Exod.12.20` la: `Nihil inquam` → `Nihil, inquam,`
    **Apply:** `Exod.12.20` la: `comedētis:` → `comedētis;`

124. **12:22** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Exod.12.22` la: `superlīmināria,` → `superlīmināria`

125. **12:27** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Exod.12.27` la: `respondētōte,` → `respondētōte`

126. **12:28** (punct) 2.4 sīcutī-clause marked off
    **Apply:** `Exod.12.28` la: `fēcissent` → `fēcissent,`

127. **12:30** (punct) 2.2 colon → ;; verse-final colon → . (31 begins a sentence)
    **Apply:** `Exod.12.30` la: `Ægyptiī:` → `Ægyptiī;`
    **Apply:** `Exod.12.30` la: `experte:` → `experte.`

128. **12:31** (punct) 2.2 colon → ;; verse-final colon → . (32 begins a sentence)
    **Apply:** `Exod.12.31` la: `Isrāēlītæ:` → `Isrāēlītæ;`
    **Apply:** `Exod.12.31` la: `arbitriō:` → `arbitriō.`

129. **12:32** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.32` la: `postulātis:` → `postulātis;`

130. **12:35** (punct) 2.4 no commas in a list of single words joined by atque, et
    **Apply:** `Exod.12.35` la: `argenteīs,` → `argenteīs`
    **Apply:** `Exod.12.35` la: `aureīs,` → `aureīs`

131. **12:39** (punct) 2.2 colon before nam → ;
    **Apply:** `Exod.12.39` la: `fermentō:` → `fermentō;`

132. **12:46** (punct) 2.2 colon → ;
    **Apply:** `Exod.12.46` la: `efferrētur:` → `efferrētur;`

133. **12:48** (punct) 2.2 colon followed by a capital → . (a new stipulation, as 45)
    **Apply:** `Exod.12.48` la: `indigenæ:` → `indigenæ.`

134. **13:2** (punct) colon before nam → ;
    **Apply:** `Exod.13.2` la: `cōnsecrāret:` → `cōnsecrāret;`

135. **13:3** (punct) colon before unde (no explanation/list) → ;
    **Apply:** `Exod.13.3` la: `ēmersistis:` → `ēmersistis;`

136. **13:13** (punct) colon before sīn (contrast) → ;
    **Apply:** `Exod.13.13` la: `redimitōte:` → `redimitōte;`

137. **13:14** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.13.14` la: `respondētōte,` → `respondētōte`

138. **13:15** (punct) colon before sed → , ; verse-final colon → . (16 begins Quārē)
    **Apply:** `Exod.13.15` la: `aperuerit:` → `aperuerit,`
    **Apply:** `Exod.13.15` la: `redimere:` → `redimere.`

139. **13:19** (punct) colon before the quoniam clause → ,
    **Apply:** `Exod.13.19` la: `Jōsēphī:` → `Jōsēphī,`

140. **13:21** (punct) colon between members with their own commas → ; ; verse-final colon → . (22 Neque begins a sentence)
    **Apply:** `Exod.13.21` la: `grātiā:` → `grātiā;`
    **Apply:** `Exod.13.21` la: `facerent:` → `facerent.`

141. **14:3** (punct) participle phrase with words of its own marked off on both sides
    **Apply:** `Exod.14.3` la: `Pharaō` → `Pharaō,`

142. **14:4** (punct) colon before et (no explanation/list) → ;
    **Apply:** `Exod.14.4` la: `sit:` → `sit;`

143. **14:5** (para,punct) new scene (Egypt), NRSVue ¶; no comma before the accusative and infinitive illōs fugere
    **Apply:** `Exod.14.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Exod.14.5` la: `est,` → `est`

144. **14:9** (punct) no comma before et/atque joining subjects of one verb
    **Apply:** `Exod.14.9` la: `equitēs,` → `equitēs`
    **Apply:** `Exod.14.9` la: `quadrīgāriī,` → `quadrīgāriī`

145. **14:12** (punct) no comma before comparative quam
    **Apply:** `Exod.14.12` la: `servīre,` → `servīre`

146. **14:13** (para,punct) new speaker → ¶; colon before nam → ; ; verse-final colon → . (14 begins a sentence)
    **Apply:** `Exod.14.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Exod.14.13` la: `spectāte:` → `spectāte;`
    **Apply:** `Exod.14.13` la: `estis:` → `estis.`

147. **14:15** (punct) verse-final colon → . (16 Tū begins a sentence)
    **Apply:** `Exod.14.15` la: `proficīscī:` → `proficīscī.`

148. **14:17** (punct) no comma before -que/et joining words that share a verb
    **Apply:** `Exod.14.17` la: `Pharaōne,` → `Pharaōne`
    **Apply:** `Exod.14.17` la: `exercitū,` → `exercitū`

149. **14:21** (punct) colon before a new clause → ;
    **Apply:** `Exod.14.21` la: `perflāvit:` → `perflāvit;`

150. **14:22** (punct) verse-final colon → . (23 Quōs begins a sentence)
    **Apply:** `Exod.14.22` la: `præbente:` → `præbente.`

151. **14:23** (punct) no comma before -que joining subjects
    **Apply:** `Exod.14.23` la: `equitēs,` → `equitēs`

152. **14:24** (punct) participle phrase marked off on both sides
    **Apply:** `Exod.14.24` la: `Jōva` → `Jōva,`

153. **14:25** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.14.25` la: `dīcerent,` → `dīcerent`

154. **14:27** (punct) colon → ; ; no comma between object and subject
    **Apply:** `Exod.14.27` la: `redībat:` → `redībat;`
    **Apply:** `Exod.14.27` la: `Ægyptiōs,` → `Ægyptiōs`

155. **15:2** (punct) no comma before -que joining predicates of one verb; colon between parallel clauses → ;
    **Apply:** `Exod.15.2` la: `meæ,` → `meæ`
    **Apply:** `Exod.15.2` la: `celebrō:` → `celebrō;`

156. **15:4** (punct) participle phrase (4–5) marked off: comma opened after lēctissimī, none before the et joining the two participles
    **Apply:** `Exod.15.4` la: `lēctissimī` → `lēctissimī,`
    **Apply:** `Exod.15.4` la: `dēmersī,` → `dēmersī`

157. **15:6** (punct) verse-final colon → . (7 Istā begins a sentence)
    **Apply:** `Exod.15.6` la: `peperistī:` → `peperistī.`

158. **15:8** (punct) colon between coordinate clauses → ;
    **Apply:** `Exod.15.8` la: `aquæ:` → `aquæ;`

159. **15:11** (punct) capital after ? (new questions, new exclamation)
    **Apply:** `Exod.15.11` la: `quis` → `Quis`
    **Apply:** `Exod.15.11` la: `ō terribilis,` → `Ō terribilis,`

160. **15:16** (punct) colon before the dum clause → , ; verse-final colon → . (17 Quem, relative connective, begins a sentence)
    **Apply:** `Exod.15.16` la: `obmūtēscant:` → `obmūtēscant,`
    **Apply:** `Exod.15.16` la: `comparāstī:` → `comparāstī.`

161. **15:17** (punct) colon before the relative quam clause → ,
    **Apply:** `Exod.15.17` la: `plantēs:` → `plantēs,`

162. **15:20** (para,punct) 1738 ¶ and NRSVue ¶ (Miriam) → \p for \m; no comma before et joining the participles of one ablative absolute
    **Apply:** `Exod.15.20` la: `\m \v 20` → `\p \v 20`
    **Apply:** `Exod.15.20` la: `mulieribus,` → `mulieribus`

163. **15:24** (punct) comma before the indirect question
    **Apply:** `Exod.15.24` la: `requīrentēs` → `requīrentēs,`

164. **15:26** (punct) sī clause closed by a comma after servārent; colon before enim → ;
    **Apply:** `Exod.15.26` la: `servārent` → `servārent,`
    **Apply:** `Exod.15.26` la: `inlātūrum:` → `inlātūrum;`

165. **16:5** (punct) no comma before comparative quam
    **Apply:** `Exod.16.5` la: `esset,` → `esset`

166. **16:6** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.16.6` la: `faciunt,` → `faciunt`

167. **16:9** (punct) relative clause marked off (1738 has the comma)
    **Apply:** `Exod.16.9` la: `accēdere` → `accēdere,`

168. **16:12** (punct) colon (no explanation) → ; ; no comma before the accusative and infinitive
    **Apply:** `Exod.16.12` la: `Isrāēlītārum:` → `Isrāēlītārum;`
    **Apply:** `Exod.16.12` la: `iīs,` → `iīs`

169. **16:15** (para,punct) capital after ?; comma before the indirect question (1738 too); new speaker → \p before Quibus Mōsēs
    **Apply:** `Exod.16.15` la: `quid hoc?”` → `Quid hoc?”`
    **Apply:** `Exod.16.15` la: `sciēbant` → `sciēbant,`
    **Apply:** `Exod.16.15` la: `esset.` → `esset. \p`

170. **16:19** (punct) verse-final colon → . (20 Cujus begins a sentence)
    **Apply:** `Exod.16.19` la: `crāstinum:` → `crāstinum.`

171. **16:21** (punct) colon between main clauses → ;
    **Apply:** `Exod.16.21` la: `esset:` → `esset;`

172. **16:23** (punct) no comma before the accusative and infinitive; before enim , → ;
    **Apply:** `Exod.16.23` la: `respondit,` → `respondit`
    **Apply:** `Exod.16.23` la: `Jōvā,` → `Jōvā;`

173. **16:26** (punct) colon (contrast) → ;
    **Apply:** `Exod.16.26` la: `dēbēre:` → `dēbēre;`

174. **16:29** (punct) no comma before the accusative and infinitive; colon (consequence) → ;
    **Apply:** `Exod.16.29` la: `esse,` → `esse`
    **Apply:** `Exod.16.29` la: `bīduī:` → `bīduī;`

175. **16:31** (punct) 1738's comma before album restored (album is not part of sēminis coriandrī)
    **Apply:** `Exod.16.31` la: `coriandrī` → `coriandrī,`

176. **16:32** (punct) verse-final colon → . (33 Mandāvitque begins a sentence)
    **Apply:** `Exod.16.32` la: `Ægyptō:` → `Ægyptō.`

177. **16:36** (punct) no comma between subject and predicate
    **Apply:** `Exod.16.36` la: `gōmer,` → `gōmer`

178. **17:1** (punct) colon → comma: participle phrases marked off (no colon outside speech/explanation)
    **Apply:** `Exod.17.1` la: `profectī:` → `profectī,`

179. **17:5** (para,punct) new speaker; colon before perge → comma (participle phrase closed)
    **Apply:** `Exod.17.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Exod.17.5` la: `ferēns:` → `ferēns,`

180. **17:8** (punct) verse-final colon → . (17.9 Et Mōsēs begins a sentence)
    **Apply:** `Exod.17.8` la: `vēnit:` → `vēnit.`

181. **17:10** (punct) colon → ; (two clauses, contrast); no comma before et in a list sharing a verb
    **Apply:** `Exod.17.10` la: `commīsit:` → `commīsit;`
    **Apply:** `Exod.17.10` la: `Aharōn,` → `Aharōn`

182. **17:11** (punct) colon → ; (contrast)
    **Apply:** `Exod.17.11` la: `Isrāēlītæ:` → `Isrāēlītæ;`

183. **17:14** (para,punct) ¶ 1738 and NRSVue break here; colon before enim → ;
    **Apply:** `Exod.17.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Exod.17.14` la: `inculcāret:` → `inculcāret;`

184. **18:1** (punct) detached apposition marked off; comma before the indirect question
    **Apply:** `Exod.18.1` la: `autem` → `autem,`
    **Apply:** `Exod.18.1` la: `intellēxit` → `intellēxit,`

185. **18:7** (punct) colon → ; (no speech or explanation)
    **Apply:** `Exod.18.7` la: `est:` → `est;`

186. **18:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.18.11` la: `intellegō,` → `intellegō`

187. **18:12** (punct) no comma before et joining subjects of one verb
    **Apply:** `Exod.18.12` la: `Aharōn,` → `Aharōn`

188. **18:16** (punct) colon → ;
    **Apply:** `Exod.18.16` la: `venītur:` → `venītur;`

189. **18:17** (para,punct) new speaker; verse-final colon before Nam (long reason, capital) → .
    **Apply:** `Exod.18.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Exod.18.17` la: `est:` → `est.`

190. **18:19** (punct) comma before the indirect question
    **Apply:** `Exod.18.19` la: `audī` → `audī,`

191. **18:22** (punct) colons → ; (no speech or explanation)
    **Apply:** `Exod.18.22` la: `tempore:` → `tempore;`
    **Apply:** `Exod.18.22` la: `dēferant:` → `dēferant;`

192. **18:26** (punct) colon → ;
    **Apply:** `Exod.18.26` la: `redderent:` → `redderent;`

193. **19:2** (punct) colon → . (new action and subject); ablative absolute marked off
    **Apply:** `Exod.19.2` la: `fēcērunt: castrīs conlocātīs` → `fēcērunt. Castrīs conlocātīs,`

194. **19:6** (punct) relative clause marked off
    **Apply:** `Exod.19.6` la: `sunt` → `sunt,`

195. **19:7** (punct) ablative absolute marked off
    **Apply:** `Exod.19.7` la: `Mōsēs` → `Mōsēs,`
    **Apply:** `Exod.19.7` la: `senātōribus` → `senātōribus,`

196. **19:8** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.19.8` la: `respondit,` → `respondit`

197. **19:12** (punct) nē clause marked off; colon → . (new law)
    **Apply:** `Exod.19.12` la: `caveant` → `caveant,`
    **Apply:** `Exod.19.12` la: `attingant: sī` → `attingant. Sī`

198. **19:13** (punct) no comma in a short vel … vel pair; colon → ;
    **Apply:** `Exod.19.13` la: `obruātur,` → `obruātur`
    **Apply:** `Exod.19.13` la: `cōnfīgātur:` → `cōnfīgātur;`

199. **19:16** (punct) ubi clause marked off both sides; no commas in an et … et list sharing a verb
    **Apply:** `Exod.19.16` la: `tertiō` → `tertiō,`
    **Apply:** `Exod.19.16` la: `fragōrēs,` → `fragōrēs`
    **Apply:** `Exod.19.16` la: `fulgura,` → `fulgura`

200. **19:20** (punct) colon → ;
    **Apply:** `Exod.19.20` la: `ēvocāvit:` → `ēvocāvit;`

201. **20:5** (punct) verse-final colon → . (20:6 Clēmentiāque begins a sentence)
    **Apply:** `Exod.20.5` la: `meī:` → `meī.`

202. **20:6** (punct) no comma before -que joining two objects of ergā
    **Apply:** `Exod.20.6` la: `amantēs,` → `amantēs`

203. **20:10** (punct) no comma before aut joining words that share the verb
    **Apply:** `Exod.20.10` la: `fīlius,` → `fīlius`
    **Apply:** `Exod.20.10` la: `servus,` → `servus`

204. **20:11** (punct) colon → ; (consequence)
    **Apply:** `Exod.20.11` la: `septimō:` → `septimō;`

205. **20:18** (punct) ablative absolute marked off both sides
    **Apply:** `Exod.20.18` la: `populus` → `populus,`

206. **20:23** (punct) verse-final colon → . (20:24 Sed begins a sentence)
    **Apply:** `Exod.20.23` la: `fabricentur:` → `fabricentur.`

207. **20:24** (punct) no comma before -ve joining words; colon → . (new statement, the promise)
    **Apply:** `Exod.20.24` la: `bālantibus,` → `bālantibus`
    **Apply:** `Exod.20.24` la: `faciātis: quōcumque` → `faciātis. Quōcumque`

208. **20:25** (punct) colon before nam → ;
    **Apply:** `Exod.20.25` la: `excitātōte:` → `excitātōte;`

209. **21:3** (punct) colon → ; (contrast); no comma between subject and verb
    **Apply:** `Exod.21.3` la: `manūmittitor:` → `manūmittitor;`
    **Apply:** `Exod.21.3` la: `uxor,` → `uxor`

210. **21:4** (punct) colon → ; (contrast)
    **Apply:** `Exod.21.4` la: `suntō:` → `suntō;`

211. **21:5** (punct) participle phrase with words of its own marked off
    **Apply:** `Exod.21.5` la: `servus` → `servus,`
    **Apply:** `Exod.21.5` la: `fīliōrum` → `fīliōrum,`

212. **21:8** (punct) colon → ; (two main clauses joined in sense)
    **Apply:** `Exod.21.8` la: `redhibētō:` → `redhibētō;`

213. **21:20** (punct) no comma before aut joining words sharing a verb
    **Apply:** `Exod.21.20` la: `suum,` → `suum`

214. **21:26** (punct) no comma before aut joining words
    **Apply:** `Exod.21.26` la: `suī,` → `suī`

215. **21:27** (punct) no comma before aut joining words
    **Apply:** `Exod.21.27` la: `suī,` → `suī`

216. **21:28** (para,punct) new section (the goring ox; NRSVue heading); colon → ;
    **Apply:** `Exod.21.28` la: `\v 28 Sī` → `\p \v 28 “Sī`
    **Apply:** `Exod.21.28` la: `comēstor:` → `comēstor;`

217. **21:30** (punct) verse-final colon → . (31 begins a sentence)
    **Apply:** `Exod.21.30` la: `impositum:` → `impositum.`

218. **21:32** (punct) colon → ;
    **Apply:** `Exod.21.32` la: `solvuntor:` → `solvuntor;`

219. **21:33** (punct) no comma in a vel … vel pair of single words
    **Apply:** `Exod.21.33` la: `aperuerit,` → `aperuerit`

220. **21:34** (punct) colon → ;
    **Apply:** `Exod.21.34` la: `solvitō:` → `solvitō;`

221. **21:36** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.21.36` la: `fuerit,` → `fuerit`

222. **22:1** (punct) no comma before et joining phrases that share redditō
    **Apply:** `Exod.22.1` la: `redditō,` → `redditō`

223. **22:2** (punct) participle phrase with words of its own marked off
    **Apply:** `Exod.22.2` la: `fūr` → `fūr,`
    **Apply:** `Exod.22.2` la: `dēprehēnsus` → `dēprehēnsus,`

224. **22:3** (punct) two colons → ; (clauses joined in sense: consequence, contrast)
    **Apply:** `Exod.22.3` la: `sōle:` → `sōle;`
    **Apply:** `Exod.22.3` la: `redditō:` → `redditō;`

225. **22:5** (punct) ablative absolute marked off
    **Apply:** `Exod.22.5` la: `quis` → `quis,`
    **Apply:** `Exod.22.5` la: `pecore` → `pecore,`

226. **22:6** (para,punct) new law (fire), NRSVue breaks; no comma between subject and object, none in an aut list of single words
    **Apply:** `Exod.22.6` la: `\v 6 Sī` → `\p \v 6 “Sī`
    **Apply:** `Exod.22.6` la: `ignis,` → `ignis`
    **Apply:** `Exod.22.6` la: `segetem,` → `segetem`

227. **22:7** (para,punct) new law (goods deposited), NRSVue breaks; no comma before -ve joining words; verse-final colon → . (8 begins a sentence)
    **Apply:** `Exod.22.7` la: `\v 7 Sī` → `\p \v 7 “Sī`
    **Apply:** `Exod.22.7` la: `argentum,` → `argentum`
    **Apply:** `Exod.22.7` la: `redditō:` → `redditō.`

228. **22:9** (punct) colon → ; (consequence)
    **Apply:** `Exod.22.9` la: `dēfertor:` → `dēfertor;`

229. **22:10** (punct) no commas in an aut … aut list of single words
    **Apply:** `Exod.22.10` la: `mortuum,` → `mortuum`
    **Apply:** `Exod.22.10` la: `frāctum,` → `frāctum`

230. **22:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Exod.22.11` la: `interpōnitor,` → `interpōnitor`

231. **22:21** (para,punct) new section (stranger, widow, orphan, 21–24), NRSVue breaks; colon before nam → ;
    **Apply:** `Exod.22.21` la: `\v 21 Peregrīnum` → `\p \v 21 “Peregrīnum`
    **Apply:** `Exod.22.21` la: `angitō:` → `angitō;`

232. **22:25** (para,punct) new law (lending, 25–27), NRSVue breaks; colon → ;
    **Apply:** `Exod.22.25` la: `\v 25 Sī` → `\p \v 25 “Sī`
    **Apply:** `Exod.22.25` la: `præbētō:` → `præbētō;`

233. **22:26** (punct) verse-final colon → . (27's long reason begins with Nam)
    **Apply:** `Exod.22.26` la: `redditō:` → `redditō.`

234. **22:27** (punct) colon → . (new sentence, relative connective)
    **Apply:** `Exod.22.27` la: `recubet: quī` → `recubet. Quī`

235. **23:7** (punct) colon before nam → ;
    **Apply:** `Exod.23.7` la: `interficitō:` → `interficitō;`

236. **23:8** (punct) colon before nam → ;
    **Apply:** `Exod.23.8` la: `accipitō:` → `accipitō;`

237. **23:9** (punct) colon before enim → ;; second colon → , (causal ut quī clause)
    **Apply:** `Exod.23.9` la: `vexātō:` → `vexātō;`
    **Apply:** `Exod.23.9` la: `peregrīnōrum:` → `peregrīnōrum,`

238. **23:12** (para,punct) new law (weekly rest after the seventh year), NRSVue breaks; colon before at → ;, colon before ut → ,
    **Apply:** `Exod.23.12` la: `\v 12 Sex` → `\p \v 12 “Sex`
    **Apply:** `Exod.23.12` la: `patrātō:` → `patrātō;`
    **Apply:** `Exod.23.12` la: `fēriātor:` → `fēriātor,`

239. **23:13** (punct) relative clause marked off both sides
    **Apply:** `Exod.23.13` la: `Omnia` → `Omnia,`

240. **23:21** (punct) asyndetic commands: colons → commas; before enim → ;
    **Apply:** `Exod.23.21` la: `cavētō:` → `cavētō,`
    **Apply:** `Exod.23.21` la: `pārētō:` → `pārētō,`
    **Apply:** `Exod.23.21` la: `inrītātō:` → `inrītātō;`

241. **23:22** (punct) relative clause marked off
    **Apply:** `Exod.23.22` la: `fueris` → `fueris,`

242. **23:23** (punct) colon → ;
    **Apply:** `Exod.23.23` la: `præībit:` → `præībit;`

243. **23:24** (punct) colon → ; (contrast, at)
    **Apply:** `Exod.23.24` la: `imitātor:` → `imitātor;`

244. **23:26** (punct) relative clause marked off both sides (completes nūlla)
    **Apply:** `Exod.23.26` la: `Nūlla` → `Nūlla,`

245. **23:27** (punct) verse-final colon → . (28 begins a sentence)
    **Apply:** `Exod.23.27` la: `subdam:` → `subdam.`

246. **23:28** (punct) verse-final colon → . (29 begins a sentence)
    **Apply:** `Exod.23.28` la: `expellant:` → `expellant.`

247. **23:29** (punct) ablative absolute after nē closed by a comma
    **Apply:** `Exod.23.29` la: `terrā` → `terrā,`

248. **23:30** (punct) verse-final colon → . (31 begins a sentence, Cujus)
    **Apply:** `Exod.23.30` la: `occupēs:` → `occupēs.`

249. **24:2** (punct) ut clause marked off both sides (its sentence ends in 3); brackets kept
    **Apply:** `Exod.24.2` la: `igitur` → `igitur,`
    **Apply:** `Exod.24.2` la: `ascenderat)` → `ascenderat),`

250. **24:3** (punct) no comma before -que joining objects; none before the accusative and infinitive
    **Apply:** `Exod.24.3` la: `verba,` → `verba`
    **Apply:** `Exod.24.3` la: `respondit,` → `respondit`

251. **24:4** (punct) colon → . (new action); no comma before et joining objects; verse-final colon → . (5 begins a sentence)
    **Apply:** `Exod.24.4` la: `perscrīpsit: et` → `perscrīpsit. Et`
    **Apply:** `Exod.24.4` la: `exstrūxit,` → `exstrūxit`
    **Apply:** `Exod.24.4` la: `Isrāēlītārum:` → `Isrāēlītārum.`

252. **24:6** (punct) verse-final colon → . (7 begins a sentence)
    **Apply:** `Exod.24.6` la: `perfūdit:` → `perfūdit.`

253. **24:11** (punct) ablative absolute closed by a comma
    **Apply:** `Exod.24.11` la: `Deō` → `Deō,`

254. **24:14** (punct) colon → ;
    **Apply:** `Exod.24.14` la: `præstōlārentur:` → `præstōlārentur;`

255. **25:7** (punct) verse-final colon, v8 begins a new sentence (Mihique): → .
    **Apply:** `Exod.25.7` la: `monīle:` → `monīle.`

256. **25:8** (punct) verse-final colon, v9 begins a sentence (Ac sīcut): → .
    **Apply:** `Exod.25.8` la: `habitem:` → `habitem.`

257. **25:12** (punct) verse-final colon, v13 a new command (Vectēsque): → .
    **Apply:** `Exod.25.12` la: `applicābis:` → `applicābis.`

258. **25:34** (punct) verse-final colon, v35 begins Et with capital, no explanation: → .
    **Apply:** `Exod.25.34` la: `līlia:` → `līlia.`

259. **25:39** (punct) verse-final colon, v40 begins Ac vidētō: → .
    **Apply:** `Exod.25.39` la: `fīant:` → `fīant.`

260. **26:1** (punct) no comma before et closing the list (as 26:31); verse-final colon, v2 Quōrum begins a sentence: → .
    **Apply:** `Exod.26.1` la: `purpurā,` → `purpurā`
    **Apply:** `Exod.26.1` la: `phrygiōnis:` → `phrygiōnis.`

261. **26:8** (punct) verse-final colon, v9 Quōrum begins a sentence: → .
    **Apply:** `Exod.26.8` la: `mēnsūra:` → `mēnsūra.`

262. **26:9** (punct) no comma before et joining phrases that share conjungēs
    **Apply:** `Exod.26.9` la: `seorsum,` → `seorsum`

263. **26:13** (punct) participle phrase with words of its own marked off on both sides
    **Apply:** `Exod.26.13` la: `cubitī` → `cubitī,`

264. **26:20** (punct) verse-final colon, v21 Totidemque begins a sentence: → .
    **Apply:** `Exod.26.20` la: `cardinum:` → `cardinum.`

265. **26:28** (punct) participle phrase with words of its own marked off on both sides
    **Apply:** `Exod.26.28` la: `mediānum` → `mediānum,`

266. **26:31** (punct) verse-final colon, v32 Quod begins a sentence: → .
    **Apply:** `Exod.26.31` la: `variegātum:` → `variegātum.`

267. **26:33** (punct) verse-final colon, v34 Impōnitō begins a sentence: → .
    **Apply:** `Exod.26.33` la: `dīvidat:` → `dīvidat.`

268. **26:35** (punct) contrast clause, not an explanation: colon → ;
    **Apply:** `Exod.26.35` la: `latus:` → `latus;`

269. **26:36** (punct) verse-final colon, v37 Et ad aulæum begins a sentence: → .
    **Apply:** `Exod.26.36` la: `polymitō:` → `polymitō.`

270. **27:1** (punct) colon inside the description, no speech/list/explanation: comma closes the ut clause
    **Apply:** `Exod.27.1` la: `quadrāta:` → `quadrāta,`

271. **27:3** (punct) no commas in an et … et list of single words sharing facitō
    **Apply:** `Exod.27.3` la: `cinerēs,` → `cinerēs`
    **Apply:** `Exod.27.3` la: `scōpulās,` → `scōpulās`
    **Apply:** `Exod.27.3` la: `pollūbra,` → `pollūbra`
    **Apply:** `Exod.27.3` la: `fuscinās,` → `fuscinās`

272. **27:4** (punct) colon between two commands → ;; verse-final colon, v5 Eumque begins a sentence → .
    **Apply:** `Exod.27.4` la: `facitō:` → `facitō;`
    **Apply:** `Exod.27.4` la: `additō:` → `additō.`

273. **27:9** (punct) verse-final colon, v10 Columnæ autem begins a sentence → .
    **Apply:** `Exod.27.9` la: `cubitōrum:` → `cubitōrum.`

274. **27:16** (punct) no comma before et closing the list (as 26:31); new clause columnæ autem: comma → ;
    **Apply:** `Exod.27.16` la: `iterātō,` → `iterātō`
    **Apply:** `Exod.27.16` la: `polymitō,` → `polymitō;`

275. **27:17** (punct) ita, ut as at 25:15, 25:27; no comma before et joining objects of habeant
    **Apply:** `Exod.27.17` la: `ita` → `ita,`
    **Apply:** `Exod.27.17` la: `præcīnctiōnēs,` → `præcīnctiōnēs`

276. **28:1** (punct) verse-final colon, v2 Ipsīque begins a sentence → .
    **Apply:** `Exod.28.1` la: `fungantur:` → `fungantur.`

277. **28:2** (punct) verse-final colon, v3 Et cum begins a sentence → .
    **Apply:** `Exod.28.2` la: `exōrnētur:` → `exōrnētur.`

278. **28:4** (punct) no capital after the colon introducing a list (Monīle → monīle)
    **Apply:** `Exod.28.4` la: `Monīle,` → `monīle,`

279. **28:6** (punct) verse-final colon, v7 Quod begins a sentence → .
    **Apply:** `Exod.28.6` la: `faciant:` → `faciant.`

280. **28:10** (punct) verse-final colon, v11 Eāsque begins a sentence → .
    **Apply:** `Exod.28.10` la: `eōrum:` → `eōrum.`

281. **28:16** (punct) verse-final colon, v17 Idque begins a sentence → .
    **Apply:** `Exod.28.16` la: `palmī:` → `palmī.`

282. **28:17** (punct) list items (the four rows) with commas of their own: colon → ;
    **Apply:** `Exod.28.17` la: `suntō:` → `suntō;`

283. **28:18** (punct) list item after ; : lowercase in, colon → ;
    **Apply:** `Exod.28.18` la: `In` → `in`
    **Apply:** `Exod.28.18` la: `adamās:` → `adamās;`

284. **28:19** (punct) list item after ; : lowercase in, colon → ;
    **Apply:** `Exod.28.19` la: `In` → `in`
    **Apply:** `Exod.28.19` la: `amethystus:` → `amethystus;`

285. **28:20** (punct) last list item after ; : lowercase in
    **Apply:** `Exod.28.20` la: `In` → `in`

286. **28:21** (punct) colon between joined main clauses → ;
    **Apply:** `Exod.28.21` la: `duodecim:` → `duodecim;`

287. **28:27** (punct) verse-final colon, v28 Et monīle begins a sentence → .
    **Apply:** `Exod.28.27` la: `textūram:` → `textūram.`

288. **28:28** (punct) ita, ut as at 25:15, 25:27
    **Apply:** `Exod.28.28` la: `ita` → `ita,`

289. **28:30** (punct) colon between joined main clauses → ;
    **Apply:** `Exod.28.30` la: `veniet:` → `veniet;`

290. **28:31** (punct) verse-final colon, v32 Cujus begins a sentence → .
    **Apply:** `Exod.28.31` la: `hyacinthinam:` → `hyacinthinam.`

291. **28:34** (punct) no comma before et joining the materials (shared facitō); the comma before et iīs … interpōnitō stays
    **Apply:** `Exod.28.34` la: `iterātō,` → `iterātō`

292. **28:35** (punct) colon between joined main clauses (consequence) → ;
    **Apply:** `Exod.28.35` la: `ūtētur:` → `ūtētur;`

293. **28:39** (punct) no comma in an et … et pair of objects sharing facitō
    **Apply:** `Exod.28.39` la: `byssinam,` → `byssinam`

294. **28:40** (punct) no comma before -que joining objects that share facitō
    **Apply:** `Exod.28.40` la: `facitō,` → `facitō`

295. **28:41** (punct) colon between main clauses, no speech/list/explanation → ;
    **Apply:** `Exod.28.41` la: `ungitō:` → `ungitō;`

296. **28:43** (punct) no comma in tam … quam (as 27:19)
    **Apply:** `Exod.28.43` la: `Aharōn,` → `Aharōn`

297. **29:4** (punct) participle phrase marked off
    **Apply:** `Exod.29.4` la: `fīliōs` → `fīliōs,`
    **Apply:** `Exod.29.4` la: `adductōs` → `adductōs,`

298. **29:5** (punct) ablative absolute marked off
    **Apply:** `Exod.29.5` la: `“Tum` → `“Tum,`
    **Apply:** `Exod.29.5` la: `vestīmentīs` → `vestīmentīs,`

299. **29:9** (punct) colon → ; (no speech or explanation)
    **Apply:** `Exod.29.9` la: `obtineant:` → `obtineant;`

300. **29:15** (punct) colon → ; ; verse-final colon → . (16 begins a sentence)
    **Apply:** `Exod.29.15` la: `adhibētō:` → `adhibētō;`
    **Apply:** `Exod.29.15` la: `immolātō:` → `immolātō.`

301. **29:16** (punct) verse-final colon → . (17 begins a sentence)
    **Apply:** `Exod.29.16` la: `circumfunditō:` → `circumfunditō.`

302. **29:17** (punct) colon → ;
    **Apply:** `Exod.29.17` la: `discinditō:` → `discinditō;`

303. **29:20** (punct) two colons → ;
    **Apply:** `Exod.29.20` la: `mactātō:` → `mactātō;`
    **Apply:** `Exod.29.20` la: `intingitō:` → `intingitō;`

304. **29:23** (punct) 1738 "panemque" lowercase, continuing 22's sentence (appositō agrees with canistrō; no verb of its own)
    **Apply:** `Exod.29.23` la: `Pānemque` → `pānemque`

305. **29:24** (punct) participle phrase marked off both sides; verse-final colon → . (25 begins a sentence)
    **Apply:** `Exod.29.24` la: `omnia` → `omnia,`
    **Apply:** `Exod.29.24` la: `porricitō:` → `porricitō.`

306. **29:25** (punct) participle phrase marked off both sides
    **Apply:** `Exod.29.25` la: `Tum` → `Tum,`

307. **29:27** (punct) no comma before et joining objects of one verb, nor between the relatives sharing fuerit
    **Apply:** `Exod.29.27` la: `porrectītium,` → `porrectītium`
    **Apply:** `Exod.29.27` la: `porrectum,` → `porrectum`

308. **29:34** (punct) colon → ;
    **Apply:** `Exod.29.34` la: `cremātō:` → `cremātō;`

309. **29:39** (punct) verse-final colon → . (40 begins Et …)
    **Apply:** `Exod.29.39` la: `vespere:` → `vespere.`

310. **29:40** (punct) no comma between verb and object
    **Apply:** `Exod.29.40` la: `additō,` → `additō`

311. **29:41** (punct) no comma before -que joining objects of one verb
    **Apply:** `Exod.29.41` la: `fertum,` → `fertum`

312. **29:45** (punct) verse-final colon → , before 46's purpose clause (1738 lowercase vt)
    **Apply:** `Exod.29.45` la: `exhibēbō:` → `exhibēbō,`

313. **29:46** (punct) 1738 "vt" lowercase; ablative absolute after the conjunction closed by a comma; no comma before acc. + inf.
    **Apply:** `Exod.29.46` la: `Ut` → `ut`
    **Apply:** `Exod.29.46` la: `mē intellegant,` → `mē, intellegant`

314. **30:7** (punct) verse-final colon → . (8 begins Similiterque)
    **Apply:** `Exod.30.7` la: `facitō:` → `facitō.`

315. **30:10** (punct) colon → ; (contrast)
    **Apply:** `Exod.30.10` la: `supplicātō:` → `supplicātō;`

316. **30:16** (punct) ablative absolute after ut closed by a comma; participle phrase marked off
    **Apply:** `Exod.30.16` la: `monumentō Jōva` → `monumentō, Jōva,`

317. **30:19** (punct) verse-final colon → . (20 begins Idque)
    **Apply:** `Exod.30.19` la: `abluant:` → `abluant.`

318. **30:20** (punct) verse-final colon → , before 21's purpose clause (1738 lowercase vt)
    **Apply:** `Exod.30.20` la: `cremātūrī:` → `cremātūrī,`

319. **30:21** (punct) 1738 "vt" lowercase, purpose clause of 20
    **Apply:** `Exod.30.21` la: `Ut` → `ut`

320. **30:23** (punct) list items with commas of their own: ; (colons → ;)
    **Apply:** `Exod.30.23` la: `quīngentōs,` → `quīngentōs;`
    **Apply:** `Exod.30.23` la: `quīnquāgintā: calamī arōmaticī ducentōs quīnquāgintā:` → `quīnquāgintā; calamī arōmaticī ducentōs quīnquāgintā;`

321. **30:24** (punct) 1738 "iris" lowercase, list goes on from 23; colon → ;
    **Apply:** `Exod.30.24` la: `Īris` → `īris`
    **Apply:** `Exod.30.24` la: `ponderis:` → `ponderis;`

322. **30:33** (punct) flag paren: parenthesis (ut est) marked off by commas
    **Apply:** `Exod.30.33` la: `sacrō (ut est)` → `sacrō, ut est,`

323. **30:36** (punct) colon → ;
    **Apply:** `Exod.30.36` la: `ēditūrus:` → `ēditūrus;`

324. **31:2** (punct) detached apposition marked off
    **Apply:** `Exod.31.2` la: `Beselēlem` → `Beselēlem,`

325. **31:4** (punct) verse-final colon → , (5 quīque continues the relative clauses)
    **Apply:** `Exod.31.4` la: `fabrēfaciat:` → `fabrēfaciat,`

326. **31:7** (punct) colon between list groups with commas of their own → ;
    **Apply:** `Exod.31.7` la: `impōnendum:` → `impōnendum;`

327. **31:9** (punct) list group: colon → ;
    **Apply:** `Exod.31.9` la: `scāpō:` → `scāpō;`

328. **31:13** (punct) ; before enim; no comma before acc. + inf.
    **Apply:** `Exod.31.13` la: `observent:` → `observent;`
    **Apply:** `Exod.31.13` la: `intellegātur,` → `intellegātur`

329. **31:14** (punct) colon → ;
    **Apply:** `Exod.31.14` la: `estō:` → `estō;`

330. **31:15** (punct) colon → ;
    **Apply:** `Exod.31.15` la: `est:` → `est;`

331. **31:16** (punct) verse-final colon → ; (17 hoc lowercase in 1738)
    **Apply:** `Exod.31.16` la: `colant:` → `colant;`

332. **31:17** (punct) colon → , before the quia clause (no comma after quia before the nested cum)
    **Apply:** `Exod.31.17` la: `sempiternum:` → `sempiternum,`

333. **32:1** (punct) colon → ; before nam
    **Apply:** `Exod.32.1` la: `faceret:` → `faceret;`

334. **32:2** (punct) verse-final colon → , closing the cum clause (3 pāruerant is its main verb)
    **Apply:** `Exod.32.2` la: `adferrent:` → `adferrent,`

335. **32:4** (punct) participle phrase marked off
    **Apply:** `Exod.32.4` la: `aurum` → `aurum,`
    **Apply:** `Exod.32.4` la: `acceptum` → `acceptum,`

336. **32:6** (punct) no comma before et joining objects of one verb
    **Apply:** `Exod.32.6` la: `sacrificia,` → `sacrificia`

337. **32:7** (punct) ; before nam (never ,)
    **Apply:** `Exod.32.7` la: `“dēscende,` → `“dēscende;`

338. **32:8** (punct) colon → ;
    **Apply:** `Exod.32.8` la: `trādideram:` → `trādideram;`

339. **32:12** (punct) no comma before acc. + inf. (ēductōs)
    **Apply:** `Exod.32.12` la: `Ægyptiī,` → `Ægyptiī`

340. **32:13** (punct) no comma before et joining names; none before acc. + inf.
    **Apply:** `Exod.32.13` la: `Isaacī,` → `Isaacī`
    **Apply:** `Exod.32.13` la: `prōmīsistī,` → `prōmīsistī`

341. **32:17** (punct) participle phrase marked off both sides
    **Apply:** `Exod.32.17` la: `Jōsua` → `Jōsua,`

342. **32:22** (para,punct) change of speaker (Aaron); colon → ;
    **Apply:** `Exod.32.22` la: `\v 22` → `\p \v 22`
    **Apply:** `Exod.32.22` la: `domine:` → `domine;`

343. **32:23** (punct) verse-final colon → , closing the cum clause (24 jussī its main verb)
    **Apply:** `Exod.32.23` la: `accidisset:` → `accidisset,`

344. **32:24** (punct) no comma after ut before the nested relative clause
    **Apply:** `Exod.32.24` la: `ut,` → `ut`

345. **32:30** (punct) colon → ;
    **Apply:** `Exod.32.30` la: `ostendit:` → `ostendit;`

346. **32:31** (punct) verse-final colon → ; before 32's sed
    **Apply:** `Exod.32.31` la: `fēcit:` → `fēcit;`

347. **33:5** (punct) colon → ; (consequence, eamque ob causam)
    **Apply:** `Exod.33.5` la: `cōnsūmeret:` → `cōnsūmeret;`

348. **33:11** (punct) colon → . before a new action (Deinde)
    **Apply:** `Exod.33.11` la: `sēsē: deinde` → `sēsē. Deinde`

349. **33:12** (punct) colon → ; (contrast); no comma before et joining two infinitives of ais
    **Apply:** `Exod.33.12` la: `missūrus:` → `missūrus;`
    **Apply:** `Exod.33.12` la: `nōtum,` → `nōtum`

350. **33:13** (punct) colon → ; ; no comma before the acc. + inf. after cōnsīderā
    **Apply:** `Exod.33.13` la: `grātiā:` → `grātiā;`
    **Apply:** `Exod.33.13` la: `cōnsīderā,` → `cōnsīderā`

351. **33:16** (punct) no comma before the acc. + inf. after cognōscētur
    **Apply:** `Exod.33.16` la: `cognōscētur,` → `cognōscētur`

352. **34:1** (punct) verse-final colon → , (the relative clause closes; v. 2 et estō goes on)
    **Apply:** `Exod.34.1` la: `frēgistī:` → `frēgistī,`

353. **34:3** (punct) colons → ; (no speech, list or explanation)
    **Apply:** `Exod.34.3` la: `ascendat:` → `ascendat;`
    **Apply:** `Exod.34.3` la: `cōnspiciātur:` → `cōnspiciātur;`

354. **34:4** (para,punct) ¶ 1738 (speech ends, Moses acts); comma closes the participle phrase sēcum … habēns
    **Apply:** `Exod.34.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Exod.34.4` la: `habēns` → `habēns,`

355. **34:6** (punct) verse-final colon → , before the relative QUĪ of v. 7
    **Apply:** `Exod.34.6` la: `PRŌPĒNSUS:` → `PRŌPĒNSUS,`

356. **34:7** (punct) colon → ; (contrast, AUTEM)
    **Apply:** `Exod.34.7` la: `CONDŌNĀNS:` → `CONDŌNĀNS;`

357. **34:9** (punct) no comma after ut before the nested quoniam clause
    **Apply:** `Exod.34.9` la: `ut,` → `ut`

358. **34:10** (punct) colons → ; (joined clauses of one sentence; v. 11 et vōs … observētis goes on)
    **Apply:** `Exod.34.10` la: `sunt:` → `sunt;`
    **Apply:** `Exod.34.10` la: `factūrus:` → `factūrus;`

359. **34:12** (punct) colon → , before the dependent nē clause
    **Apply:** `Exod.34.12` la: `estis:` → `estis,`

360. **34:15** (punct) participle phrase impudīca … facientēs marked off
    **Apply:** `Exod.34.15` la: `illī` → `illī,`

361. **34:16** (punct) colon → , before the relative quōs (still inside the nē clause)
    **Apply:** `Exod.34.16` la: `adscīscātis:` → `adscīscātis,`

362. **34:18** (punct) colon before nam → ;
    **Apply:** `Exod.34.18` la: `vernī:` → `vernī;`

363. **34:19** (punct) no commas in a tum … tum list of single words
    **Apply:** `Exod.34.19` la: `bovillī,` → `bovillī`
    **Apply:** `Exod.34.19` la: `ovillī, et` → `ovillī et`

364. **34:20** (punct) colon → ; (the alternative)
    **Apply:** `Exod.34.20` la: `redimitō:` → `redimitō;`

365. **34:21** (punct) colon → ; (contrast); no comma in seu … seu of single words
    **Apply:** `Exod.34.21` la: `operātor:` → `operātor;`
    **Apply:** `Exod.34.21` la: `arātiō,` → `arātiō`

366. **34:27** (punct) comma before nam → ;
    **Apply:** `Exod.34.27` la: `“perscrībitō,` → `“perscrībitō;`

367. **34:28** (punct) no comma in neque … neque of short members; colon → ;
    **Apply:** `Exod.34.28` la: `ūsus,` → `ūsus`
    **Apply:** `Exod.34.28` la: `pōtiōne:` → `pōtiōne;`

368. **35:2** (punct) colon → ; (contrast, autem)
    **Apply:** `Exod.35.2` la: `patrantō:` → `patrantō;`

369. **35:8** (punct) no comma before et joining two short phrases of one item
    **Apply:** `Exod.35.8` la: `ūnctōrium,` → `ūnctōrium`

370. **35:9** (punct) no comma before et joining two short objects
    **Apply:** `Exod.35.9` la: `onychinās,` → `onychinās`

371. **35:12** (punct) no commas in an -que … et … et list of short phrases
    **Apply:** `Exod.35.12` la: `arcam,` → `arcam`
    **Apply:** `Exod.35.12` la: `vectēs,` → `vectēs`
    **Apply:** `Exod.35.12` la: `propitiātōrium,` → `propitiātōrium`

372. **35:13** (punct) no commas in an et … et list of short phrases
    **Apply:** `Exod.35.13` la: `vectibus,` → `vectibus`
    **Apply:** `Exod.35.13` la: `īnstrūmentō,` → `īnstrūmentō`

373. **35:14** (punct) no comma before -que joining short phrases
    **Apply:** `Exod.35.14` la: `dōte,` → `dōte`

374. **35:16** (punct) no commas in an et … et list of short phrases; colon → ; (no list, speech or explanation)
    **Apply:** `Exod.35.16` la: `victimāriam,` → `victimāriam`
    **Apply:** `Exod.35.16` la: `æreum,` → `æreum`
    **Apply:** `Exod.35.16` la: `vectēs,` → `vectēs`
    **Apply:** `Exod.35.16` la: `armāmenta:` → `armāmenta;`

375. **35:17** (punct) colon → , (the list goes on with nec nōn)
    **Apply:** `Exod.35.17` la: `basibus:` → `basibus,`

376. **35:21** (punct) verse-final colon → ; (v. 22 vulgōque, a joined main clause)
    **Apply:** `Exod.35.21` la: `opus:` → `opus;`

377. **35:22** (punct) verse-final colon → ; between the partim … partim members, which have commas of their own
    **Apply:** `Exod.35.22` la: `mūnerābantur:` → `mūnerābantur;`

378. **35:26** (punct) verse-final comma → ; (v. 27 a new subject in contrast, prīmātēs autem)
    **Apply:** `Exod.35.26` la: `nēbant,` → `nēbant;`

379. **35:28** (punct) no commas in a tum … tum … et list of short phrases
    **Apply:** `Exod.35.28` la: `lucernārium,` → `lucernārium`
    **Apply:** `Exod.35.28` la: `unguentum,` → `unguentum`

380. **35:30** (punct) detached apposition Ūris fīlium, Hūris nepōtem marked off
    **Apply:** `Exod.35.30` la: `Beselēlem` → `Beselēlem,`

381. **35:33** (punct) verse-final colon → , (v. 34 utque continues the dependent clauses)
    **Apply:** `Exod.35.33` la: `opus:` → `opus,`

382. **36:8** (punct) colon → , (eaque cherūbāta describes the curtains; no verb)
    **Apply:** `Exod.36.8` la: `iterātō:` → `iterātō,`

383. **36:15** (punct) verse-final colon → , before the relative quōrum
    **Apply:** `Exod.36.15` la: `mēnsūra:` → `mēnsūra,`

384. **36:16** (punct) no comma before et joining words that share a verb
    **Apply:** `Exod.36.16` la: `seorsum,` → `seorsum`

385. **36:24** (punct) verse-final colon → ; (v. 25 a further member, totidemque)
    **Apply:** `Exod.36.24` la: `cardinēs:` → `cardinēs;`

386. **37:20** (punct) colon → ; (no speech, list or explanation; next main clause joined by et)
    **Apply:** `Exod.37.20` la: `līlia:` → `līlia;`

387. **37:25** (punct) colon → , (eamque … incrustābat follows, as at 37:10)
    **Apply:** `Exod.37.25` la: `cornua:` → `cornua,`

388. **37:26** (punct) colon → ; (clauses joined, the first with a comma list)
    **Apply:** `Exod.37.26` la: `cornua:` → `cornua;`

389. **38:3** (punct) no comma before et closing the list
    **Apply:** `Exod.38.3` la: `fuscinās,` → `fuscinās`

390. **38:15** (punct) colon → ; (erantque … follows)
    **Apply:** `Exod.38.15` la: `inductīs:` → `inductīs;`

391. **38:19** (punct) ablatives marked off as at 38:10; colon → ,
    **Apply:** `Exod.38.19` la: `quattuor` → `quattuor,`
    **Apply:** `Exod.38.19` la: `æreīs:` → `æreīs,`

392. **38:21** (punct) detached apposition Aharōnis fīliī sacerdōtis marked off
    **Apply:** `Exod.38.21` la: `Īthāmārī` → `Īthāmārī,`

393. **38:22** (punct) detached appositions after Beselēl marked off both sides
    **Apply:** `Exod.38.22` la: `Beselēl` → `Beselēl,`
    **Apply:** `Exod.38.22` la: `Hūris` → `Hūris,`
    **Apply:** `Exod.38.22` la: `Jūdæ` → `Jūdæ,`

394. **38:24** (para,punct) ¶ 1738 and NRSVue: the account of metals begins; no comma before et joining subjects of one verb
    **Apply:** `Exod.38.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Exod.38.24` la: `ūndētrīgintā,` → `ūndētrīgintā`

395. **38:25** (punct) no comma before et joining two amounts
    **Apply:** `Exod.38.25` la: `centum,` → `centum`

396. **38:29** (punct) no comma before et joining two subjects of fuēre
    **Apply:** `Exod.38.29` la: `septuāgintā,` → `septuāgintā`

397. **38:30** (punct) verse-final colon → ; (the list of fēcit goes on in 38:31, items with commas)
    **Apply:** `Exod.38.30` la: `īnstrūmentum:` → `īnstrūmentum;`

398. **38:31** (punct) no comma in tam … quam
    **Apply:** `Exod.38.31` la: `ambientium,` → `ambientium`

399. **39:1** (punct) et … et list of single words: no commas
    **Apply:** `Exod.39.1` la: `autem,` → `autem`
    **Apply:** `Exod.39.1` la: `purpurā,` → `purpurā`

400. **39:2** (punct) verse-final colon → ; (ductaque … intertexēbant follows, a second main clause)
    **Apply:** `Exod.39.2` la: `faciēbant:` → `faciēbant;`

401. **39:8** (punct) verse-final colon → ; (idque … follows)
    **Apply:** `Exod.39.8` la: `bilīce:` → `bilīce;`

402. **39:13** (punct) verse-final colon → ; (et … erant follows)
    **Apply:** `Exod.39.13` la: `circulīs:` → `circulīs;`

403. **39:20** (punct) verse-final colon → ; (et monīle … adligābant follows)
    **Apply:** `Exod.39.20` la: `textūrā:` → `textūrā;`

404. **39:24** (punct) verse-final colon → ; (deinde … tintinnābula follows)
    **Apply:** `Exod.39.24` la: `bilīce:` → `bilīce;`

405. **39:28** (punct) et … et list of short phrases: no commas
    **Apply:** `Exod.39.28` la: `byssinam,` → `byssinam`
    **Apply:** `Exod.39.28` la: `redimiendum,` → `redimiendum`

406. **39:32** (punct) colon → ; (two main clauses, no explanation)
    **Apply:** `Exod.39.32` la: `ōrāculāris:` → `ōrāculāris;`

407. **40:15** (punct) no comma before et joining two attributes of sacerdōtium
    **Apply:** `Exod.40.15` la: `æternum,` → `æternum`

408. **40:34** (punct) colon → ; (two main clauses)
    **Apply:** `Exod.40.34` la: `obdūxit:` → `obdūxit;`

409. **40:37** (punct) colon → , before sed
    **Apply:** `Exod.40.37` la: `movēbant:` → `movēbant,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

410. **1:15** (para) ¶ 1738 and NRSVue: the midwives' episode begins
    **Apply:** `Exod.1.15` la: `\v 15` → `\p \v 15`

411. **3:4** (para) change of speaker inside the verse
    **Apply:** `Exod.3.4` la: `Mōsēs.”` → `Mōsēs.” \p`

412. **3:5** (para) change of speaker (God answers)
    **Apply:** `Exod.3.5` la: `\v 5` → `\p \v 5`

413. **3:11** (para) change of speaker; ¶ 1738
    **Apply:** `Exod.3.11` la: `\v 11` → `\p \v 11`

414. **3:14** (para) change of speaker
    **Apply:** `Exod.3.14` la: `\v 14` → `\p \v 14`

415. **4:2** (para) change of speaker at the verse and inside it
    **Apply:** `Exod.4.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Exod.4.2` la: `manū?”` → `manū?” \p`

416. **4:3** (para) change of speaker (God)
    **Apply:** `Exod.4.3` la: `\v 3` → `\p \v 3`

417. **5:2** (para) dialogue: Pharaoh answers, new speaker
    **Apply:** `Exod.5.2` la: `\v 2` → `\p \v 2`

418. **5:3** (para) dialogue: Moses and Aaron reply, new speaker
    **Apply:** `Exod.5.3` la: `\v 3` → `\p \v 3`

419. **5:4** (para) dialogue: the king replies, new speaker
    **Apply:** `Exod.5.4` la: `\v 4` → `\p \v 4`

420. **5:22** (para) new scene: Castellio's ¶ and the NRSVue
    **Apply:** `Exod.5.22` la: `\v 22` → `\p \v 22`

421. **8:8** (para) new scene: Castellio's ¶ and the NRSVue
    **Apply:** `Exod.8.8` la: `\v 8` → `\p \v 8`

422. **8:30** (para) speech → action (Moses leaves and prays): the Latin turns, the NRSVue's break
    **Apply:** `Exod.8.30` la: `\v 30` → `\p \v 30`

423. **9:27** (para) para: new scene; 1738 ¶ and NRSVue
    **Apply:** `Exod.9.27` la: `\v 27` → `\p \v 27`

424. **10:8** (para) para at change of speaker
    **Apply:** `Exod.10.8` la: `\v 8` → `\p \v 8`

425. **10:10** (para) para at change of speaker
    **Apply:** `Exod.10.10` la: `\v 10` → `\p \v 10`

426. **10:16** (para) para: 1738 ¶; new scene
    **Apply:** `Exod.10.16` la: `\v 16` → `\p \v 16`

427. **10:27** (para) para at change of speaker
    **Apply:** `Exod.10.27` la: `\v 27` → `\p \v 27`

428. **10:29** (para) para at change of speaker
    **Apply:** `Exod.10.29` la: `\v 29` → `\p \v 29`

429. **12:40** (para) para: 1738 ¶, NRSVue
    **Apply:** `Exod.12.40` la: `\v 40` → `\p \v 40`

430. **16:10** (para) 1738 ¶; the glory appears (new event)
    **Apply:** `Exod.16.10` la: `\v 10` → `\p \v 10`

431. **18:15** (para) new speaker
    **Apply:** `Exod.18.15` la: `\v 15` → `\p \v 15`

432. **19:14** (para) ¶ 1738; the narrative turns after Jova's speech
    **Apply:** `Exod.19.14` la: `\v 14` → `\p \v 14`

433. **19:23** (para) new speaker
    **Apply:** `Exod.19.23` la: `\v 23` → `\p \v 23`

434. **19:24** (para) new speaker
    **Apply:** `Exod.19.24` la: `\v 24` → `\p \v 24`

435. **21:22** (para) new law (men fighting strike a pregnant woman) after the slave laws; NRSVue breaks
    **Apply:** `Exod.21.22` la: `\v 22 Sī` → `\p \v 22 “Sī`

436. **21:35** (para) new law (ox gores ox) after the pit law; NRSVue breaks
    **Apply:** `Exod.21.35` la: `\v 35 Sī` → `\p \v 35 “Sī`

437. **22:14** (para) new law (borrowing), NRSVue breaks
    **Apply:** `Exod.22.14` la: `\v 14 Sī` → `\p \v 14 “Sī`

438. **22:18** (para) new section (apodictic laws after the seduction law), NRSVue breaks
    **Apply:** `Exod.22.18` la: `\v 18 Sāgās` → `\p \v 18 “Sāgās`

439. **24:9** (para) new scene (the ascent and the vision of God), NRSVue breaks and heads it
    **Apply:** `Exod.24.9` la: `\v 9` → `\p \v 9`

440. **28:36** (para) new item (the gold plate): Castellio's ¶ and the NRSVue break here; speech reopens with “
    **Apply:** `Exod.28.36` la: `\v 36 Item` → `\p \v 36 “Item`

441. **32:11** (para) change of speaker (Moses); NRSVue breaks here
    **Apply:** `Exod.32.11` la: `\v 11` → `\p \v 11`

442. **32:15** (para) 1738 ¶ and NRSVue: new scene
    **Apply:** `Exod.32.15` la: `\v 15` → `\p \v 15`

443. **32:18** (para) change of speaker (Moses)
    **Apply:** `Exod.32.18` la: `\v 18` → `\p \v 18`

444. **32:19** (para) narrative resumes after the exchange, new scene; NRSVue breaks here
    **Apply:** `Exod.32.19` la: `\v 19` → `\p \v 19`

445. **32:33** (para) change of speaker (Jova)
    **Apply:** `Exod.32.33` la: `\v 33` → `\p \v 33`

446. **32:35** (para) narrative after the speech; NRSVue breaks here
    **Apply:** `Exod.32.35` la: `\v 35` → `\p \v 35`

447. **33:14** (para) new speaker (God)
    **Apply:** `Exod.33.14` la: `\v 14` → `\p \v 14`

448. **33:15** (para) new speaker (Moses)
    **Apply:** `Exod.33.15` la: `\v 15` → `\p \v 15`

449. **33:17** (para) new speaker (God); NRSVue breaks here
    **Apply:** `Exod.33.17` la: `\v 17` → `\p \v 17`

450. **33:18** (para) new speaker (Moses)
    **Apply:** `Exod.33.18` la: `\v 18` → `\p \v 18`

451. **33:19** (para) new speaker (God)
    **Apply:** `Exod.33.19` la: `\v 19` → `\p \v 19`

452. **34:8** (para) new speaker (Moses answers God's proclamation); NRSVue breaks here
    **Apply:** `Exod.34.8` la: `\v 8` → `\p \v 8`

453. **40:17** (para) ¶ 1738: new time, the command carried out
    **Apply:** `Exod.40.17` la: `\v 17` → `\p \v 17`

## Edge cases, for Nathan

*Claude's recommendation (2026-12-12), each item read with its verse:* accept all 119. Four are new notes where Castellio's sense touches what is said of God or a law (21:13 *forte fortūnā* for God's delivering, 22:28 *Magistrātuī* for אֱלֹהִים, 32:25 *spoliātum ōrnāmentīs* with the Vulgate, 32:29 *Expiāte* for the Levites' ordination). Items 466–470 (7:8–12) and 546–559 (36:3–6, 36:25–34) move words to the Hebrew/KJV verses, word order checked unchanged (ruling 7C); 36:25–26 becomes the range `\v 25-26`, Castellio's *totidemque et eōdem modō* covering both verses (as Jer 39:1–2), tried on a scratch copy. The rest are single calls on paragraphs (law sections, the commandments 20:13–16, 1738's ¶), colons before connective relatives, *Cum* clauses joined to the verse before, and Castellio's parentheses turned into commas where the flag found them.

**Decision:** accept all (Nathan, 2026-12-12: "Accept them", on Claude's recommendations)

454. **1:6** (punct) no comma before -que/et joining the nouns of one ablative absolute
    **Apply:** `Exod.1.6` la: `Jōsēphō,` → `Jōsēphō`
    **Apply:** `Exod.1.6` la: `frātribus,` → `frātribus`

455. **2:5** (para) new scene (Pharaoh's daughter), NRSVue 2:5; no ¶ in 1738
    **Apply:** `Exod.2.5` la: `\v 5` → `\p \v 5`

456. **2:15** (para) new scene at the well; NRSVue breaks earlier in the verse, inside Castellio's sentence
    **Apply:** `Exod.2.15` la: `cōnsēdit.` → `cōnsēdit. \p`

457. **2:22** (punct,note) capital after 2:21's stop; note: the LXX (Brenton) lacks the words, the Vulgate has them — note wording kept (Claude): ex Græcō is Castellio's own G.…H. mark (1738, 1750), as Gen 32:29
    **Apply:** `Exod.2.22` la: `ex quā` → `Ex quā`

458. **4:7** (punct) no comma before et joining participles of one verb
    **Apply:** `Exod.4.7` la: `sinum,` → `sinum`

459. **4:22** (punct) no comma before the acc.+inf.; colon as it explains hoc (or no stop at all?)
    **Apply:** `Exod.4.22` la: `referēs,` → `referēs:`

460. **5:12** (para,punct) para: Castellio's ¶ (the people scatter; NRSVue breaks at 10 instead); colon → , since 5:13 is an ablative absolute with no verb of its own
    **Apply:** `Exod.5.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Exod.5.12` la: `colligendās:` → `colligendās,`

461. **5:17** (para,punct) para (edge): Pharaoh answers the foremen, whose complaint is reported; comma → ; between main clauses (consequence, proptereā)
    **Apply:** `Exod.5.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Exod.5.17` la: `“ōtiōsī,` → `“ōtiōsī;`

462. **5:19** (para,punct) no comma before acc.+inf.; para (edge): inline \p before Atque, the foremen leave Pharaoh and a new speaker (they, to Moses) follows
    **Apply:** `Exod.5.19` la: `renūntiāvērunt,` → `renūntiāvērunt`
    **Apply:** `Exod.5.19` la: `dētrahī.` → `dētrahī. \p`

463. **6:6** (punct) edge: comma → colon before the acc.+inf. that explains hæc; verse-final colon → ; (list of acc.+inf. items with commas of their own continues in 6:7)
    **Apply:** `Exod.6.6` la: `renūntiātō,` → `renūntiātō:`
    **Apply:** `Exod.6.6` la: `adsertūrum:` → `adsertūrum;`

464. **6:13** (para) edge: Castellio makes 13 the heading of the genealogy (sīc sē habent:), his ¶ here; the break moves from 14 to 13
    **Apply:** `Exod.6.13` la: `\v 13` → `\p \v 13`

465. **6:14** (para,punct) edge: \p removed (moved to 13, whose colon leads into this list); colon → ; before hinc
    **Apply:** `Exod.6.14` la: `\p \v 14` → `\v 14`
    **Apply:** `Exod.6.14` la: `Carmis:` → `Carmis;`

466. **7:8** (slip) S: verses 8–12 sit one verse early against the Hebrew/KJV: Latin 8 = H 8–9 (the command), 9 = H 10, 10 = H 11, 11–12 = H 12; split 8 after mandātum, (H 8 the introduction)
    **Apply:** `Exod.7.8` la: `mandātum, ut, sī poposcisset Pharaō mīrāculum, Aharōn Mōsis jussū virgam suam ante illum abjiceret, quæ dracō fieret.` → `mandātum,`

467. **7:9** (slip,punct) S: the command itself = H 9 (moved from 8); no comma after ut before the nested sī-clause
    **Apply:** `Exod.7.9` la: `Igitur Pharaōnem adiērunt Mōsēs et Aharōn, Jōvæque præceptum exsecūtī sunt, virgamque suam prōjēcit Aharōn` → `ut sī poposcisset Pharaō mīrāculum, Aharōn Mōsis jussū virgam suam`
    **Apply:** `Exod.7.9` la: `Pharaōnem et Pharaōniōs,` → `illum abjiceret,`
    **Apply:** `Exod.7.9` la: `mūtāta est in dracōnem.` → `dracō fieret.`

468. **7:10** (slip) S: = H 10 (moved from 9)
    **Apply:** `Exod.7.10` la: `Tum Pharaō sapientēs etiam` → `Igitur Pharaōnem adiērunt Mōsēs`
    **Apply:** `Exod.7.10` la: `præstīgiātōrēs ēvocāvit, quī Ægyptiī Magī suīs carminibus idem etiam fēcērunt,` → `Aharōn, Jōvæque præceptum exsecūtī sunt, virgamque suam prōjēcit Aharōn ante Pharaōnem et Pharaōniōs, quæ mūtāta est in dracōnem.`

469. **7:11** (slip) S: = H 11 (moved from 10)
    **Apply:** `Exod.7.11` la: `abjectæque ā singulīs virgæ, in totidem dracōnēs ēvāsērunt:` → `Tum Pharaō sapientēs etiam et præstīgiātōrēs ēvocāvit, quī Ægyptiī Magī suīs carminibus idem etiam fēcērunt,`

470. **7:12** (slip,punct) S: = H 12, rods thrown and swallowed (old 11 + 12); no comma between subject and verb; colon → . before the relative connective Quās
    **Apply:** `Exod.7.12` la: `12` → `12 abjectæque ā singulīs virgæ in totidem dracōnēs ēvāsērunt.`

471. **8:9** (para) edge: Moses answers in direct speech after Pharaoh's reported request; new speaker
    **Apply:** `Exod.8.9` la: `\v 9` → `\p \v 9`

472. **8:15** (para,punct) ubi-clause after the subject marked off both sides; para (edge): Castellio's ¶, the NRSVue none (frogs episode's close)
    **Apply:** `Exod.8.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Exod.8.15` la: `Pharaō` → `Pharaō,`

473. **8:25** (para) edge: new scene (Pharaoh summons them), the NRSVue's break; the break moves here from 26
    **Apply:** `Exod.8.25` la: `\v 25` → `\p \v 25`

474. **8:26** (para,punct) edge: \p removed (Moses' reported answer to a reported permission; break moved to 25); no comma before acc.+inf.; , before enim → ;; colon → ;
    **Apply:** `Exod.8.26` la: `\p \v 26` → `\v 26`
    **Apply:** `Exod.8.26` la: `respondit,` → `respondit`
    **Apply:** `Exod.8.26` la: `posse, ea` → `posse; ea`
    **Apply:** `Exod.8.26` la: `Ægyptiī:` → `Ægyptiī;`

475. **8:28** (para,punct) para (edge): Pharaoh in direct speech after Moses' reported answer; colon → . before a new command
    **Apply:** `Exod.8.28` la: `\v 28` → `\p \v 28`
    **Apply:** `Exod.8.28` la: `prōcēdātis:` → `prōcēdātis.`

476. **9:17** (punct) 2.4 verse-final comma before the acc. and inf. of 18 → colon (sīc announces it); edge: colon or nothing
    **Apply:** `Exod.9.17` la: `habētō,` → `habētō:`

477. **9:22** (para) para: new command, NRSVue breaks at 22; moved from 23 (the execution)
    **Apply:** `Exod.9.22` la: `\v 22` → `\p \v 22`

478. **9:23** (para) para moved to 22
    **Apply:** `Exod.9.23` la: `\p \v 23` → `\v 23`

479. **9:25** (punct) 2.2 verse-final colon → comma: 26 is a cum-clause that cannot stand alone
    **Apply:** `Exod.9.25` la: `perfrēgit:` → `perfrēgit,`

480. **9:26** (punct) cum-clause joined to 25, lower case; edge: or keep Castellio's free-standing Cum
    **Apply:** `Exod.9.26` la: `Cum` → `cum`

481. **10:3** (para) para: new scene (they go to Pharaoh), NRSVue breaks at 3; 1738 has none
    **Apply:** `Exod.10.3` la: `\v 3` → `\p \v 3`

482. **10:19** (punct) 2.4 no comma between subject lōcustæ and its verb; edge: Castellio may mean sublātæ as a participle phrase
    **Apply:** `Exod.10.19` la: `lōcustæ,` → `lōcustæ`

483. **11:4** (para,punct) para: 1738 ¶, NRSVue; comma before the reported message → colon (hōc modō leads up to it); edge: or no stop
    **Apply:** `Exod.11.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Exod.11.4` la: `exposuit,` → `exposuit:`

484. **11:6** (punct) 2.4 no comma before comparative quam; verse-final colon → , (7 is a cum-clause that cannot stand alone)
    **Apply:** `Exod.11.6` la: `tumultum,` → `tumultum`
    **Apply:** `Exod.11.6` la: `esset:` → `esset,`

485. **11:7** (punct) cum-clause joined to 6, lower case; colon before ut → ,; edge as 9:26
    **Apply:** `Exod.11.7` la: `Cum` → `cum`
    **Apply:** `Exod.11.7` la: `movērētur:` → `movērētur,`

486. **12:34** (para,punct) para: 1738 ¶ (NRSVue breaks at 33; 33 hangs on 32 by quoque); participle phrase marked off both sides; verse-final colon → . (35 begins a sentence)
    **Apply:** `Exod.12.34` la: `\v 34` → `\p \v 34`
    **Apply:** `Exod.12.34` la: `massam` → `massam,`
    **Apply:** `Exod.12.34` la: `mactrīs:` → `mactrīs.`

487. **12:43** (punct) 2.2 ; before a dependent nē-clause → : (the ratiō it explains); verse-final colon → . (44–47 are Castellio's free-standing stipulations); edge
    **Apply:** `Exod.12.43` la: `Jōva;` → `Jōva:`
    **Apply:** `Exod.12.43` la: `extrāneus:` → `extrāneus.`

488. **12:50** (para) para: the narrative turns from the law to its keeping; NRSVue breaks at 50; 1738 none; edge (51's break kept)
    **Apply:** `Exod.12.50` la: `\v 50` → `\p \v 50`

489. **13:8** (para) 1738 ¶: new instruction (telling the children) within Moses' speech; speech reopens
    **Apply:** `Exod.13.8` la: `\v 8 Tum` → `\p \v 8 “Tum`

490. **13:17** (punct) colon before idque → ; ; verse-final colon → . (18 Sed longiōre circuitū… stands as an elliptic sentence; edge)
    **Apply:** `Exod.13.17` la: `expedītissima:` → `expedītissima;`
    **Apply:** `Exod.13.17` la: `repeterent:` → `repeterent.`

491. **13:20** (para,punct) 1738 ¶ and new place; final . → , since 21 is an ablative absolute with no main verb of its own (edge: the comma)
    **Apply:** `Exod.13.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Exod.13.20` la: `extrēmō.` → `extrēmō,`

492. **14:10** (para,punct) participle phrase closed by a comma (high); ¶ with NRSVue as the Israelites' outcry begins (edge)
    **Apply:** `Exod.14.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Exod.14.10` la: `Ægyptiōs` → `Ægyptiōs,`

493. **14:19** (para) NRSVue ¶; the angel and cloud move (new movement)
    **Apply:** `Exod.14.19` la: `\v 19` → `\p \v 19`

494. **14:20** (punct) colon before sīc, ut (not an explanation or list; no ; before a dependent clause) → , (edge); ablative absolute after ut closed by a comma
    **Apply:** `Exod.14.20` la: `intercessit:` → `intercessit,`
    **Apply:** `Exod.14.20` la: `interpositā` → `interpositā,`

495. **14:28** (punct) no comma between subject and object (high); verse-final colon → , since 29 is a cum clause with no main verb (edge, with 29)
    **Apply:** `Exod.14.28` la: `exercitūs,` → `exercitūs`
    **Apply:** `Exod.14.28` la: `ēvāderet:` → `ēvāderet,`

496. **14:29** (punct) cum inversum continuing 28's sentence: lower case (edge)
    **Apply:** `Exod.14.29` la: `Cum` → `cum`

497. **14:30** (para) NRSVue ¶; the day's summary
    **Apply:** `Exod.14.30` la: `\v 30` → `\p \v 30`

498. **15:25** (para,punct) participle phrase marked off; 1738's comma after injectō restored; colon before the rules 26 gives (hīs points ahead) (high); \p before Ibi with the NRSVue (edge)
    **Apply:** `Exod.15.25` la: `Jōva` → `Jōva,`
    **Apply:** `Exod.15.25` la: `injectō` → `injectō,`
    **Apply:** `Exod.15.25` la: `est.` → `est. \p`
    **Apply:** `Exod.15.25` la: `īnstrūxit.` → `īnstrūxit:`

499. **15:27** (para,punct) no comma before et joining subjects of erant; comma between two main clauses with no conjunction → ; (high); ¶ for the new place with the NRSVue (edge)
    **Apply:** `Exod.15.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Exod.15.27` la: `erant,` → `erant`
    **Apply:** `Exod.15.27` la: `palmæ,` → `palmæ;`

500. **16:4** (para,punct) no comma before the accusative and infinitive; colon before the purpose clause → , (high); ¶ with the NRSVue at the LORD's answer (edge)
    **Apply:** `Exod.16.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Exod.16.4` la: `dēnūntiāvit,` → `dēnūntiāvit`
    **Apply:** `Exod.16.4` la: `colligerent:` → `colligerent,`

501. **16:27** (para) NRSVue ¶; a new incident (some go out on the seventh day)
    **Apply:** `Exod.16.27` la: `\v 27` → `\p \v 27`

502. **17:4** (para) new speech opening the exchange with Jova (the people's speech before is reported)
    **Apply:** `Exod.17.4` la: `\v 4` → `\p \v 4`

503. **17:7** (punct) colon → comma before the quod clause (edge: could be read as explanation); no comma before an
    **Apply:** `Exod.17.7` la: `nōmināvit:` → `nōmināvit,`
    **Apply:** `Exod.17.7` la: `Jōva,` → `Jōva`

504. **18:9** (para) Jethro's speech (NRSVue breaks at 10) opens a paragraph at the words introducing him; Moses' account before is reported
    **Apply:** `Exod.18.9` la: `\v 9` → `\p \v 9`

505. **18:24** (para,punct) NRSVue break, narrative resumes after the speech; comma moved off subject–verb to close the participle phrase
    **Apply:** `Exod.18.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Exod.18.24` la: `secūtus Mōsēs,` → `secūtus, Mōsēs`

506. **18:27** (punct) no comma between subject and verb
    **Apply:** `Exod.18.27` la: `socer,` → `socer`

507. **19:9** (para) NRSVue begins the consecration paragraph with this clause; new section of the instructions
    **Apply:** `Exod.19.9` la: `perpetuum.”` → `perpetuum.” \p`

508. **19:21** (punct) verse-final colon → ; (19:22 Utque still depends on jussit)
    **Apply:** `Exod.19.21` la: `caderent:` → `caderent;`

509. **19:22** (punct) lower case: continues the sentence of 19:21
    **Apply:** `Exod.19.22` la: `Utque` → `utque`

510. **20:13** (para,quote) new commandment (NRSVue break; edge: one-line commandments 13–16 could stay one paragraph), speech reopens
    **Apply:** `Exod.20.13` la: `\v 13 Nē` → `\p \v 13 “Nē`

511. **20:14** (para,quote) as 20:13
    **Apply:** `Exod.20.14` la: `\v 14 Nē` → `\p \v 14 “Nē`

512. **20:15** (para,quote) as 20:13
    **Apply:** `Exod.20.15` la: `\v 15 Nē` → `\p \v 15 “Nē`

513. **20:16** (para,quote) as 20:13
    **Apply:** `Exod.20.16` la: `\v 16 Falsum` → `\p \v 16 “Falsum`

514. **20:21** (para) ¶ 1738; Moses' approach is a new action (NRSVue no break)
    **Apply:** `Exod.20.21` la: `\v 21` → `\p \v 21`

515. **21:2** (para) new paragraph: the laws begin after the heading's colon (NRSVue); edge, 1738 none
    **Apply:** `Exod.21.2` la: `\v 2 Sī` → `\p \v 2 “Sī`

516. **21:13** (note) R: Castellio "by chance" where the Hebrew (and LXX, NRSVue) say God delivered him into his hand: said of God; edge whether it matters enough
    **Apply:** `Exod.21.13` la: `incurrerit,` → `incurrerit\f + \fr 21:13 \ft Hebraicē וְהָאֱלֹהִים אִנָּה לְיָדוֹ, ‘sed Deus in manum ejus obtulerit’.\f*,`

517. **21:16** (para) new law (kidnapping): NRSVue breaks; edge, 15–17 a series of capital laws, 1738 none
    **Apply:** `Exod.21.16` la: `\v 16 Quī` → `\p \v 16 “Quī`

518. **21:17** (para) new law (cursing parents): NRSVue breaks; edge, as 21:16
    **Apply:** `Exod.21.17` la: `\v 17 Quī` → `\p \v 17 “Quī`

519. **21:18** (punct) ablative absolute marked off; no comma before aut joining words; verse-final colon → , (the sentence runs on into 19's apodosis; edge: comma vs keeping a stop)
    **Apply:** `Exod.21.18` la: `alterum` → `alterum,`
    **Apply:** `Exod.21.18` la: `contentiōne` → `contentiōne,`
    **Apply:** `Exod.21.18` la: `lapide,` → `lapide`
    **Apply:** `Exod.21.18` la: `dēcubuerit:` → `dēcubuerit,`

520. **22:28** (para,note) R: Castellio "magistrate" where the Hebrew (NRSVue) has God, LXX gods: what the law forbids and of God; edge note; new law, NRSVue breaks (edge)
    **Apply:** `Exod.22.28` la: `\v 28 Magistrātuī` → `\p \v 28 “Magistrātuī\f + \fr 22:28 \ft Hebraicē אֱלֹהִים, ‘Deō’.\f*`

521. **23:4** (para) new law (the enemy's animal, 4–5) inside the court laws; NRSVue breaks; edge, 1738 none
    **Apply:** `Exod.23.4` la: `\v 4 Sī` → `\p \v 4 “Sī`

522. **23:6** (para) back to the court laws (6–9); NRSVue breaks; edge, as 23:4
    **Apply:** `Exod.23.6` la: `\v 6 Inimīcī` → `\p \v 6 “Inimīcī`

523. **23:11** (punct) paren flag: brackets → commas, none after et before the nested sī clause; edge, whether Castellio's brackets stay
    **Apply:** `Exod.23.11` la: `(sī` → `sī`
    **Apply:** `Exod.23.11` la: `superfuerit)` → `superfuerit,`

524. **23:15** (punct) paren flag: brackets → commas (edge, as 23:11); colon → ; (consequence, ergō)
    **Apply:** `Exod.23.15` la: `vēscēris (ut` → `vēscēris, ut`
    **Apply:** `Exod.23.15` la: `tibi)` → `tibi,`
    **Apply:** `Exod.23.15` la: `Ægyptō:` → `Ægyptō;`

525. **24:10** (punct) paren flag: brackets → commas round the relative clause; edge, whether Castellio's brackets stay
    **Apply:** `Exod.24.10` la: `vīdērunt (cujus` → `vīdērunt, cujus`
    **Apply:** `Exod.24.10` la: `serēnī)` → `serēnī,`

526. **24:12** (punct) participle phrase opened after Mōsēs (it runs to 13's end); no comma before the infinitive; edge, the long phrase's commas
    **Apply:** `Exod.24.12` la: `Mōsēs` → `Mōsēs,`
    **Apply:** `Exod.24.12` la: `jussus,` → `jussus`

527. **24:15** (para,punct) new paragraph at the ascent into the cloud (NRSVue; edge, 1738 none); ablative absolute marked off
    **Apply:** `Exod.24.15` la: `\v 15 Deinde` → `\p \v 15 Deinde,`

528. **25:1** (punct) colon before speech (comma → :); if the book keeps Castellio's comma in this formula, no change
    **Apply:** `Exod.25.1` la: `est,` → `est:`

529. **26:26** (punct) colon not before speech/list/explanation; v27 totidemque joins a short phrase sharing facitō: no stop (or a comma?)
    **Apply:** `Exod.26.26` la: `latera:` → `latera`

530. **29:22** (punct) flag paren: 1738 "armum (, quia … est)" then 23 "panemque" lowercase: one sentence; parentheses → commas, final . → ,
    **Apply:** `Exod.29.22` la: `(quia` → `quia`
    **Apply:** `Exod.29.22` la: `est.)` → `est,`

531. **29:43** (punct) verse-final colon → ; since 44 continues the sentence (1738 "id quod" lowercase); ; or keep : ?
    **Apply:** `Exod.29.43` la: `tabernāculum:` → `tabernāculum;`

532. **31:11** (punct) verse-final colon → , before 12's resumed relative quī (of 6); , or keep : ?
    **Apply:** `Exod.31.11` la: `sacrārium:` → `sacrārium,`

533. **32:25** (punct,note) participle phrase marked off (flag paren: parentheses kept, a parenthesis with its own enim clause inside the phrase); note edge: Hebrew "let loose", NRSVue "running wild", Vulgate nudatus
    **Apply:** `Exod.32.25` la: `Mōsēs` → `Mōsēs,`
    **Apply:** `Exod.32.25` la: `ōrnāmentīs` → `ōrnāmentīs\f + \fr 32:25 \ft Hebraicē פָּרֻעַ, ‘effrēnātum’; Castelliō ut Vulgāta.\f*`

534. **32:29** (note) Hebrew "fill your hands" = ordain (NRSVue: ordained for the LORD's service); Castellio "expiate"; the Levites' consecration
    **Apply:** `Exod.32.29` la: `“Expiāte` → `“Expiāte\f + \fr 32:29 \ft Hebraicē מִלְאוּ יֶדְכֶם, ‘initiāte manūs vestrās’.\f*`

535. **33:1** (punct) no comma before the acc. + inf. mē … datūrum; verse-final colon → . (v. 2's ex quā a connecting relative that can begin a sentence)
    **Apply:** `Exod.33.1` la: `cōnfirmāvī,` → `cōnfirmāvī`
    **Apply:** `Exod.33.1` la: `adfluentem:` → `adfluentem.`

536. **33:2** (punct) capital after 33:1's new full stop
    **Apply:** `Exod.33.2` la: `ex quā` → `Ex quā`

537. **33:4** (para,punct) para (edge): speech ends, the people's reaction; NRSVue breaks here; comma closes the participle phrase ad lūctum conversī
    **Apply:** `Exod.33.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Exod.33.4` la: `conversī` → `conversī,`

538. **33:9** (punct) verse-final colon (no speech follows) → . ; v. 10 begins with connecting relative Quam
    **Apply:** `Exod.33.9` la: `adloquente:` → `adloquente.`

539. **33:10** (punct) capital after 33:9's new full stop
    **Apply:** `Exod.33.10` la: `quam` → `Quam`

540. **34:29** (punct) verse-final colon → . (v. 30 Quō a connecting relative)
    **Apply:** `Exod.34.29` la: `conloquiō:` → `conloquiō.`

541. **34:30** (punct) capital after 34:29's stop; comma closes the participle phrase, not between subject and verb
    **Apply:** `Exod.34.30` la: `quō` → `Quō`
    **Apply:** `Exod.34.30` la: `perstrictī` → `perstrictī,`
    **Apply:** `Exod.34.30` la: `Isrāēlītæ,` → `Isrāēlītæ`

542. **34:31** (punct) colon → . before the connecting relative Cum quibus (new action)
    **Apply:** `Exod.34.31` la: `prīncipēs: cum` → `prīncipēs. Cum`

543. **34:32** (punct) colon → . before the connecting relative Quibus
    **Apply:** `Exod.34.32` la: `Isrāēlītæ: quibus` → `Isrāēlītæ. Quibus`

544. **35:27** (punct) verse-final colon → , (v. 28 itemque adds objects to suppeditābant)
    **Apply:** `Exod.35.27` la: `suppeditābant:` → `suppeditābant,`

545. **35:35** (punct) colon → , before the relative cujus; second colon → ; between members with commas of their own (edge)
    **Apply:** `Exod.35.35` la: `ōrnāvisset:` → `ōrnāvisset,`
    **Apply:** `Exod.35.35` la: `facerent:` → `facerent;`

546. **36:3** (slip) versification: artificēs … adeunt is H/KJV v. 4 (the craftsmen leave their work and come), moved to v. 4
    **Apply:** `Exod.36.3` la: `cōnferrentur, artificēs illī omnēs, omissīs, quibus fungēbantur, operibus, Mōsem adeunt,` → `cōnferrentur,`

547. **36:4** (slip) versification: = H v. 4 (from 36:3); old v. 4's words move to v. 5
    **Apply:** `Exod.36.4` la: `dēmōnstrantque plūs ā populō cōnferrī, quam quantum postulet operis ā Jōvā imperātī cōnfectiō.` → `artificēs illī omnēs, omissīs, quibus fungēbantur, operibus, Mōsem adeunt,`

548. **36:5** (slip,punct) versification: = H v. 5 (they tell Moses the people bring too much), from old v. 4; no comma before comparative quam
    **Apply:** `Exod.36.5` la: `Quārē Mōsēs prōclāmārī per castra jussit,` → `dēmōnstrantque plūs ā populō cōnferrī quam quantum postulet operis ā Jōvā imperātī cōnfectiō.`

549. **36:6** (slip) versification: H v. 6 is Moses' order and the proclamation; old v. 5 joins old v. 6
    **Apply:** `Exod.36.6` la: `6` → `6 Quārē Mōsēs prōclāmārī per castra jussit,`

550. **36:19** (punct) colon → , (itemque adds a second object to faciēbat)
    **Apply:** `Exod.36.19` la: `tīnctīs:` → `tīnctīs,`

551. **36:25** (slip) versification: totidem (20 boards, H v. 25) et eōdem modō (their 40 bases, H v. 26) cover both verses; old \v 26's words are H vv. 27–28 and move there (delete the old \v 26 marker)
    **Apply:** `Exod.36.25` la: `25` → `25-26`
    **Apply:** `Exod.36.26` la: `\v 26 Ad partem autem tabernāculī occidentālem sex asserēs faciēbat, et duōs in angulāribus tabernāculī versūrīs,` → ``

552. **36:27** (slip) versification: = H v. 27 (six boards at the west), from old v. 26
    **Apply:** `Exod.36.27` la: `quī et in īmō et in summō ūnō ānulō inter sē cōpulābantur.` → `Ad partem autem tabernāculī occidentālem sex asserēs faciēbat,`

553. **36:28** (slip) versification: = H v. 28 (two corner boards), from old v. 26
    **Apply:** `Exod.36.28` la: `Ita octō asserēs erant,` → `et duōs in angulāribus tabernāculī versūrīs,`

554. **36:29** (slip) versification: = H v. 29 (joined at bottom and top), from old v. 27
    **Apply:** `Exod.36.29` la: `29` → `29 quī`
    **Apply:** `Exod.36.29` la: `eōrum spīræ argenteæ sēdecim, singulōrum bīnæ:` → `in īmō et in summō ūnō ānulō inter sē cōpulābantur.`

555. **36:30** (slip,punct) versification: = H v. 30 (eight boards, sixteen bases), old vv. 28–29 joined; colon → . before Deinde (new action)
    **Apply:** `Exod.36.30` la: `deinde cedrina repāgula faciēbat, utrīque tabernāculī laterī quīna,` → `Ita octō asserēs erant, et eōrum spīræ argenteæ sēdecim, singulōrum bīnæ.`

556. **36:31** (slip,punct) versification: = H vv. 31–32a (bars), from old v. 30; capital after the new stop
    **Apply:** `Exod.36.31` la: `totidemque partī occidentālī,` → `Deinde cedrina repāgula faciēbat, utrīque tabernāculī laterī quīna,`

557. **36:32** (slip) versification: = H v. 32b (five bars at the west), from old v. 31
    **Apply:** `Exod.36.32` la: `quōrum repāgulōrum mediānum per mediōs asserēs trājectum ab alterō extrēmō ad alterum pertinēbat.` → `totidemque partī occidentālī,`

558. **36:33** (slip) versification: = H v. 33 (the middle bar), from old v. 32
    **Apply:** `Exod.36.33` la: `Et` → `quōrum repāgulōrum mediānum per mediōs`
    **Apply:** `Exod.36.33` la: `autem faciēbat aurātōs, et eōrum ānulōs aureōs,` → `trājectum ab alterō extrēmō ad alterum pertinēbat.`

559. **36:34** (slip) versification: = H v. 34 (boards, rings and bars gilded), old vv. 33–34 joined
    **Apply:** `Exod.36.34` la: `34` → `34 Et asserēs autem faciēbat aurātōs, et eōrum ānulōs aureōs,`

560. **36:35** (punct) verse-final colon → . (v. 36 Cui sīpariō a connecting relative)
    **Apply:** `Exod.36.35` la: `cherūbātum:` → `cherūbātum.`

561. **36:36** (punct) capital after 36:35's stop
    **Apply:** `Exod.36.36` la: `cui` → `Cui`

562. **37:14** (punct) verse-final colon → . (next verse opens with connective relative Quōs vectēs, a sentence start)
    **Apply:** `Exod.37.14` la: `acciperent:` → `acciperent.`

563. **37:15** (punct) capital after the new full stop in 37:14
    **Apply:** `Exod.37.15` la: `quōs` → `Quōs`

564. **37:18** (punct) verse-final colon → . (next verse opens with connective relative Quī sex scāpī)
    **Apply:** `Exod.37.18` la: `trīnīs:` → `trīnīs.`

565. **37:19** (punct) capital after the new full stop in 37:18
    **Apply:** `Exod.37.19` la: `quī` → `Quī`

566. **37:29** (para) new item (oil and incense, not furniture); NRSVue section starts here; 1738 none
    **Apply:** `Exod.37.29` la: `\v 29` → `\p \v 29`

567. **38:13** (punct) verse-final colon → . (next verse opens with connective relative Quæ omnia)
    **Apply:** `Exod.38.13` la: `basibus:` → `basibus.`

568. **38:14** (punct) capital after the new full stop in 38:13
    **Apply:** `Exod.38.14` la: `quæ` → `Quæ`

569. **38:23** (punct,form) et … et list of single words: no commas; daniā → Daniā as the text has it elsewhere (Num 1:12, Judg 18:11, 1 Kgs 7:14); edge: the capital
    **Apply:** `Exod.38.23` la: `daniā, fabrō,` → `Daniā, fabrō`
    **Apply:** `Exod.38.23` la: `plūmāriō,` → `plūmāriō`

570. **39:14** (punct) the parenthesis id est duodecim closed by a comma; erant goes with cælātæ (were engraved with twelve names); edge: the construal
    **Apply:** `Exod.39.14` la: `duodecim erant,` → `duodecim, erant`

571. **39:15** (para) ¶ 1738: the chains and fastenings begin (Deinde); NRSVue none
    **Apply:** `Exod.39.15` la: `\v 15` → `\p \v 15`

572. **40:12** (para,quote) ¶ 1738: a new section of the command (the priests after the furnishings); the speech reopens with “; edge: one speaker's speech split
    **Apply:** `Exod.40.12` la: `\v 12 Tum` → `\p \v 12 “Tum`
