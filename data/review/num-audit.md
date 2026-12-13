# Num: the final audit's changes

Built by `python -m pipeline audit Num --proposals` from the readers' verses (`data/review/audit/Num/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **4:7** (form,punct) form: appositītiōrum, gen. pl., with the long ī of Exodus 25:30 appositītium (Exod.forms.tsv; W appositīcius; the macron tool knows no form of apposititius; the short-i forms in six settled books are proposed in apposititius-macron.md); colons between commands (no list after a colon's lead) → ;
    **Apply:** `Num.4.7` la: `apposititiorum` → `appositītiōrum`
    **Apply:** `Num.4.7` la: `sternuntō:` → `sternuntō;`
    **Apply:** `Num.4.7` la: `impōnuntō:` → `impōnuntō;`

2. **13:32** (form) consumptricem has no macrons: cōnsūmptrīcem as cōnsūmptum elsewhere, -trīx; the macron tool knows no form (printed consumtricem)
    **Apply:** `Num.13.32` la: `consumptricem,` → `cōnsūmptrīcem,`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **10:6** (punct,note) punct high: ; after cum clauses → , and colons → ; between the members. Note edge: third and fourth signals absent in H (and Vulgate), present in LXX; a law's content, but no G.…H. mark seen in the packet, so Claude to check 1738; 1738 prints G. L. … H. round these words (text/orig 10:6): high, house wording (Claude)
    **Apply:** `Num.10.6` la: `clangētis;` → `clangētis,`
    **Apply:** `Num.10.6` la: `moventō:` → `moventō;`
    **Apply:** `Num.10.6` la: `tertium;` → `tertium,`
    **Apply:** `Num.10.6` la: `occidentem:` → `occidentem;`
    **Apply:** `Num.10.6` la: `quārtum;` → `quārtum,`
    **Apply:** `Num.10.6` la: `septentriōnēs:` → `septentriōnēs\f + \fr 10:6 \ft ‘Cum tertium … septentriōnēs’ Castelliō ex Græcō addit; Hebraicē nōn est.\f*;`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **2:10** (para,quote) para: NRSVue 2:10, the second camp; speech reopens with “
    **Apply:** `Num.2.10` la: `\v 10 Ad` → `\p \v 10 “Ad`

5. **2:18** (para,quote) para: NRSVue 2:18, the third camp; speech reopens with “
    **Apply:** `Num.2.18` la: `\v 18 Ephrāimītārum` → `\p \v 18 “Ephrāimītārum`

6. **2:25** (para,quote,punct) para: NRSVue 2:25, the fourth camp; speech reopens with “; comma before the ablative absolute duce …, as in 2:5–29
    **Apply:** `Num.2.25` la: `\v 25 Ā` → `\p \v 25 “Ā`
    **Apply:** `Num.2.25` la: `distribūtārum` → `distribūtārum,`

7. **14:28** (quote,punct) the message to the people is direct speech (vōbīs, vestra) through 35: inner quotes, capital Ita, commas round inquit
    **Apply:** `Num.14.28` la: `ita vīvam,` → `‘Ita vīvam,’`
    **Apply:** `Num.14.28` la: `ut vōbīs,` → `‘ut vōbīs,`

8. **14:35** (quote) closes the inner quote opened at 28
    **Apply:** `Num.14.35` la: `moriātur.”` → `moriātur.’”`

9. **18:21** (para,quote) new paragraph: the Levites' portion (1738 ¶, NRSVue 21); the speech reopens with “ (20 left open)
    **Apply:** `Num.18.21` la: `\v 21 Lēvītīs` → `\p \v 21 “Lēvītīs`

10. **19:14** (para,quote) new paragraph: a new law, death in a tent (1738 ¶, NRSVue 14); the speech reopens with “
    **Apply:** `Num.19.14` la: `\v 14 Sequitur` → `\p \v 14 “Sequitur`

11. **29:20** (para,quote,punct) each feast day a paragraph as 29:17 and the NRSVue; speech reopens; missing comma before cum eōrum fertō (29:21), as 29:17, 23, 26
    **Apply:** `Num.29.20` la: `\v 20 Tertiō` → `\p \v 20 “Tertiō`
    **Apply:** `Num.29.20` la: `integrōs` → `integrōs,`

12. **29:23** (para,quote) fourth day: paragraph as 29:17 and the NRSVue; speech reopens
    **Apply:** `Num.29.23` la: `\v 23 Diē` → `\p \v 23 “Diē`

13. **29:26** (para,quote) fifth day: paragraph as 29:17 and the NRSVue; speech reopens
    **Apply:** `Num.29.26` la: `\v 26 Diē` → `\p \v 26 “Diē`

14. **29:29** (para,quote) sixth day: paragraph as 29:17 and the NRSVue; speech reopens
    **Apply:** `Num.29.29` la: `\v 29 Diē` → `\p \v 29 “Diē`

15. **29:32** (para,quote) seventh day: paragraph as 29:17 and the NRSVue; speech reopens
    **Apply:** `Num.29.32` la: `\v 32 Septimō` → `\p \v 32 “Septimō`

16. **29:39** (para,quote) the closing summary of the festal laws; NRSVue breaks; speech reopens
    **Apply:** `Num.29.39` la: `\v 39 Hæc` → `\p \v 39 “Hæc`

17. **30:3** (para,quote,punct) new case (a daughter's vow): 1738 ¶ and NRSVue; speech reopens; ; before the dependent sī clause (30:4) → ,
    **Apply:** `Num.30.3` la: `\v 3 Mulier` → `\p \v 3 “Mulier`
    **Apply:** `Num.30.3` la: `pueritiā;` → `pueritiā,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

18. **1:3** (punct) 2.4 comma before the relative clause
    **Apply:** `Num.1.3` la: `omnium` → `omnium,`

19. **1:17** (para,punct) para: 1738 ¶ and NRSVue 1:17, the census carried out; verse-final colon (no speech) → ; before convocātāque
    **Apply:** `Num.1.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Num.1.17` la: `appellātī:` → `appellātī;`

20. **1:18** (punct) verse-final colon (no speech) → ; before habuitque
    **Apply:** `Num.1.18` la: `cēnsuērunt:` → `cēnsuērunt;`

21. **1:49** (punct) colon before sed (1:50) → ;
    **Apply:** `Num.1.49` la: `facitō:` → `facitō;`

22. **1:51** (punct) colon between two joined clauses → ;; 2.4 relative clause marked off
    **Apply:** `Num.1.51` la: `dēmittant:` → `dēmittant;`
    **Apply:** `Num.1.51` la: `Aliēnus` → `Aliēnus,`

23. **3:8** (punct) verse-final colon (no explanation; tum etiam … cūram agant follows) → ;
    **Apply:** `Num.3.8` la: `cūrent:` → `cūrent;`

24. **3:10** (punct) no comma before -que joining objects; colon before the dependent ita ut clause → ,; no comma after ut before the nested quī clause
    **Apply:** `Num.3.10` la: `autem,` → `autem`
    **Apply:** `Num.3.10` la: `præficitō:` → `præficitō,`
    **Apply:** `Num.3.10` la: `ut,` → `ut`

25. **3:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.3.11` la: `enim,` → `enim`

26. **3:21** (punct) verse-final colon → , before the relative quōrum (3:22)
    **Apply:** `Num.3.21` la: `Simejāna:` → `Simejāna,`

27. **3:25** (punct) colon before the list after hæc; verse-final colon inside the list (3:26 tum ātriī lintea) → ,
    **Apply:** `Num.3.25` la: `pertinēbant,` → `pertinēbant:`
    **Apply:** `Num.3.25` la: `tabernāculī:` → `tabernāculī,`

28. **3:27** (punct) verse-final colon → , before the relative quōrum (3:28)
    **Apply:** `Num.3.27` la: `Ozīēlīna:` → `Ozīēlīna,`

29. **3:36** (punct) verse-final colon inside the list (3:37 tum columnārum) → ,
    **Apply:** `Num.3.36` la: `īnstrūmentī:` → `īnstrūmentī,`

30. **3:38** (punct) no comma before -que joining subjects of one verb; no comma after ut before the nested quī clause
    **Apply:** `Num.3.38` la: `Aharōn,` → `Aharōn`
    **Apply:** `Num.3.38` la: `ut,` → `ut`

31. **3:42** (punct) verse-final colon → , before the relative quōrum (3:43)
    **Apply:** `Num.3.42` la: `habuit:` → `habuit,`

32. **3:50** (punct) verse-final colon (no explanation) → ; before idque … dedit
    **Apply:** `Num.3.50` la: `sacrōs:` → `sacrōs;`

33. **4:5** (punct) colon between joined clauses → ;; verse-final colon → , before et super eō (4:6)
    **Apply:** `Num.4.5` la: `dēpōnuntō:` → `dēpōnuntō;`
    **Apply:** `Num.4.5` la: `teguntō:` → `teguntō,`

34. **4:19** (punct) no comma after ut before the nested cum clause; verse-final colon → , before nē (4:20)
    **Apply:** `Num.4.19` la: `ut,` → `ut`
    **Apply:** `Num.4.19` la: `impōnant:` → `impōnant,`

35. **4:20** (punct) no comma after nē before the nested sī clause
    **Apply:** `Num.4.20` la: `nē,` → `nē`

36. **4:22** (punct) semicolon before the dependent ut clause (4:23) → ,
    **Apply:** `Num.4.22` la: `sunt;` → `sunt,`

37. **4:29** (punct) semicolon before the dependent ut clause (4:30) → ,
    **Apply:** `Num.4.29` la: `sunt;` → `sunt,`

38. **4:34** (punct) no comma before -que joining subjects of one verb, nor between subject and object
    **Apply:** `Num.4.34` la: `Aharōn,` → `Aharōn`
    **Apply:** `Num.4.34` la: `cīvitātis,` → `cīvitātis`

39. **4:35** (punct) verse-final colon → , before the relative quōrum (4:36)
    **Apply:** `Num.4.35` la: `tabernāculō:` → `tabernāculō,`

40. **5:3** (punct) colon before a cum clause → comma (subordinate clause)
    **Apply:** `Num.5.3` la: `polluerent:` → `polluerent,`

41. **5:6** (punct) sī clause runs into the apodosis (5:7): ; → ,
    **Apply:** `Num.5.6` la: `commīserit;` → `commīserit,`

42. **5:8** (punct) protasis to apodosis : → ,; ; before a præter phrase (no clause) → ,
    **Apply:** `Num.5.8` la: `solvātur:` → `solvātur,`
    **Apply:** `Num.5.8` la: `sacerdōtis;` → `sacerdōtis,`

43. **5:19** (punct) protasis to apodosis : → ,
    **Apply:** `Num.5.19` la: `tuum:` → `tuum,`

44. **5:20** (punct) sīn clause runs into the apodosis Jōva … statuat (5:21): : → ,
    **Apply:** `Num.5.20` la: `tuus:` → `tuus,`

45. **5:21** (punct) colon not before speech/explanation; the wish goes on with veniatque: → ;
    **Apply:** `Num.5.21` la: `distendendō:` → `distendendō;`

46. **5:28** (punct) protasis to apodosis ; → ,
    **Apply:** `Num.5.28` la: `munda;` → `munda,`

47. **5:30** (punct) sīn clause runs into the apodosis tum … (5:31): ; → ,
    **Apply:** `Num.5.30` la: `lēx;` → `lēx,`

48. **6:2** (punct) sī clause runs into the apodosis (6:3): : → ,
    **Apply:** `Num.6.2` la: `dēvōverit:` → `dēvōverit,`

49. **6:3** (punct) no comma in a neque … neque pair of single words
    **Apply:** `Num.6.3` la: `recentēs,` → `recentēs`

50. **6:4** (punct) relative clause marked off both sides
    **Apply:** `Num.6.4` la: `nihil` → `nihil,`

51. **6:5** (punct) colon not before speech/explanation/list → ;
    **Apply:** `Num.6.5` la: `admovētor:` → `admovētor;`

52. **6:7** (punct) no comma before aut joining single words; ; before a quoniam clause → ,
    **Apply:** `Num.6.7` la: `quidem,` → `quidem`
    **Apply:** `Num.6.7` la: `frātris,` → `frātris`
    **Apply:** `Num.6.7` la: `fūnestētur;` → `fūnestētur,`

53. **6:9** (para,punct) NRSVue paragraph at 9 (new case), speech reopened; protasis to apodosis : → ,
    **Apply:** `Num.6.9` la: `\v 9 Quod` → `\p \v 9 “Quod`
    **Apply:** `Num.6.9` la: `fuerit:` → `fuerit,`

54. **6:12** (punct) colon not before speech/explanation → ;
    **Apply:** `Num.6.12` la: `addūcitō:` → `addūcitō;`

55. **7:1** (punct) no comma before atque joining two gerunds; the quō diē clause runs into obtulērunt (7:2): ; → ,
    **Apply:** `Num.7.1` la: `ungendī,` → `ungendī`
    **Apply:** `Num.7.1` la: `cōnsecrandī;` → `cōnsecrandī,`

56. **7:2** (punct) 7:3 lists the gifts: ; → :
    **Apply:** `Num.7.2` la: `Jōvam;` → `Jōvam:`

57. **7:7** (punct) list items (Gershonites, Merarites): : → ;
    **Apply:** `Num.7.7` la: `eōrum:` → `eōrum;`

58. **7:9** (punct) ; before a quoniam clause → ,
    **Apply:** `Num.7.9` la: `trādidit;` → `trādidit,`

59. **7:12-83** (punct) colon inside the list of gifts → ; ; detached appositions marked off as with Elīābus, Hēlōnis fīlius
    **Apply:** `Num.7.12-83` la: `fertum:` → `fertum;`
    **Apply:** `Num.7.12-83` la: `Nahasōn` → `Nahasōn,`
    **Apply:** `Num.7.12-83` la: `Nathanaēl` → `Nathanaēl,`

60. **7:84** (para,punct) 1738 ¶ and NRSVue paragraph at 84; colon before the list
    **Apply:** `Num.7.84` la: `\v 84` → `\p \v 84`
    **Apply:** `Num.7.84` la: `mūnera,` → `mūnera:`

61. **7:87** (punct) colon inside a list → ;
    **Apply:** `Num.7.87` la: `fertō:` → `fertō;`

62. **7:89** (punct) cum clause closed by a comma, not ;
    **Apply:** `Num.7.89` la: `illō;` → `illō,`

63. **8:4** (punct) no comma in a tum … tum pair of single words
    **Apply:** `Num.8.4` la: `crūs,` → `crūs`

64. **8:7** (punct) colon before the explanation sīc … facitō leads up to
    **Apply:** `Num.8.7` la: `facitō. Aquā` → `facitō: aquā`

65. **8:17** (punct) colon not before speech/explanation → ;
    **Apply:** `Num.8.17` la: `prīmōgenita:` → `prīmōgenita;`

66. **8:19** (punct) no comma before -que joining words that share a verb
    **Apply:** `Num.8.19` la: `Aharōnī,` → `Aharōnī`

67. **8:22** (punct) colon not before speech/explanation → ;
    **Apply:** `Num.8.22` la: `fīliīs:` → `fīliīs;`

68. **8:24** (punct) colon before the rule sīc habētō leads up to; verse-final colon → ; (8:25 goes on with autem)
    **Apply:** `Num.8.24` la: `habētō,` → `habētō:`
    **Apply:** `Num.8.24` la: `intrantō:` → `intrantō;`

69. **8:25** (punct) colon not before speech/explanation → ;
    **Apply:** `Num.8.25` la: `suntō:` → `suntō;`

70. **8:26** (punct) colon not before speech/explanation → ;
    **Apply:** `Num.8.26` la: `ministrantō:` → `ministrantō;`

71. **9:4** (punct) verse-final colon where narrative goes on → . (9:5 begins a sentence)
    **Apply:** `Num.9.4` la: `pascha:` → `pascha.`

72. **9:5** (punct) capital after 9:4's new full stop
    **Apply:** `Num.9.5` la: `itaque` → `Itaque`

73. **9:6** (punct) ; → , : the relative quī runs on to its verb convēnērunt in 9:7
    **Apply:** `Num.9.6` la: `pollūtī;` → `pollūtī,`

74. **9:7** (punct) no comma before acc. + inf.; participle phrase fūnere pollūtōs marked off
    **Apply:** `Num.9.7` la: `dēmōnstrāvērunt, sē` → `dēmōnstrāvērunt sē,`

75. **9:13** (punct) ; → , after the subordinate clauses before main is; colon → ;
    **Apply:** `Num.9.13` la: `supersēderit;` → `supersēderit,`
    **Apply:** `Num.9.13` la: `exscinditor:` → `exscinditor;`

76. **9:14** (punct) ; → , after the sī clause; colon → ;
    **Apply:** `Num.9.14` la: `Jōvæ;` → `Jōvæ,`
    **Apply:** `Num.9.14` la: `facitō:` → `facitō;`

77. **9:16** (punct) no comma before et joining subjects that share a verb
    **Apply:** `Num.9.16` la: `interdiū,` → `interdiū`

78. **9:18** (punct) no comma in a vel … vel pair of single words
    **Apply:** `Num.9.18` la: `movēbant,` → `movēbant`

79. **9:19** (punct) ; → , after the sī clause
    **Apply:** `Num.9.19` la: `cōnsīdēbat;` → `cōnsīdēbat,`

80. **9:20** (punct) ; → , after the sī/ut clauses; no comma in vel … vel
    **Apply:** `Num.9.20` la: `residēret;` → `residēret,`
    **Apply:** `Num.9.20` la: `habēbant,` → `habēbant`

81. **9:21** (punct) no comma between subject nūbēs and verb; colons → ; ; no comma in sīve … sīve pair
    **Apply:** `Num.9.21` la: `nūbēs,` → `nūbēs`
    **Apply:** `Num.9.21` la: `proficīscēbantur: et` → `proficīscēbantur; et`
    **Apply:** `Num.9.21` la: `interdiū,` → `interdiū`
    **Apply:** `Num.9.21` la: `efferēbat, proficīscēbantur:` → `efferēbat, proficīscēbantur;`

82. **9:22** (punct) ; → , after the sīve clause (dependent); sīve list of short phrases without commas; colon → ;
    **Apply:** `Num.9.22` la: `diem,` → `diem`
    **Apply:** `Num.9.22` la: `mēnsem,` → `mēnsem`
    **Apply:** `Num.9.22` la: `nūbēs;` → `nūbēs,`
    **Apply:** `Num.9.22` la: `proficīscēbantur:` → `proficīscēbantur;`

83. **9:23** (punct) no comma in vel … vel
    **Apply:** `Num.9.23` la: `pōnēbant,` → `pōnēbant`

84. **10:2** (punct) colon → , before relative quibus; no comma before et joining phrases with one verb
    **Apply:** `Num.10.2` la: `solidās:` → `solidās,`
    **Apply:** `Num.10.2` la: `cōntiōnem,` → `cōntiōnem`

85. **10:4** (punct) colon → , after the sī clause
    **Apply:** `Num.10.4` la: `clangētur:` → `clangētur,`

86. **10:5** (punct) ; → , after the cum clause
    **Apply:** `Num.10.5` la: `clangētis;` → `clangētis,`

87. **10:8** (punct) colon → ;
    **Apply:** `Num.10.8` la: `fīliī:` → `fīliī;`

88. **10:9** (punct) ; → , after the cum clause; colon → ; (consequence); no comma after ut before the ablative absolute
    **Apply:** `Num.10.9` la: `committētis;` → `committētis,`
    **Apply:** `Num.10.9` la: `istīs:` → `istīs;`
    **Apply:** `Num.10.9` la: `ut,` → `ut`

89. **10:12** (punct) ablative absolute marked off both sides
    **Apply:** `Num.10.12` la: `Isrāēlītæ` → `Isrāēlītæ,`

90. **10:14** (punct) detached apposition, as in 10:15–27
    **Apply:** `Num.10.14` la: `Nahasōn` → `Nahasōn,`

91. **10:15** (punct) colon → ; (no list, speech or explanation follows)
    **Apply:** `Num.10.15` la: `fīlius:` → `fīlius;`

92. **10:17** (punct) participle phrase marked off
    **Apply:** `Num.10.17` la: `Merārēnsēs` → `Merārēnsēs,`

93. **10:19** (punct) colon → ;
    **Apply:** `Num.10.19` la: `fīlius:` → `fīlius;`

94. **10:23** (punct) colon → ;
    **Apply:** `Num.10.23` la: `fīlius:` → `fīlius;`

95. **10:29** (punct) detached apposition marked off
    **Apply:** `Num.10.29` la: `Hōbābō` → `Hōbābō,`
    **Apply:** `Num.10.29` la: `fīliō` → `fīliō,`

96. **10:32** (punct) colon → , after the sī clause
    **Apply:** `Num.10.32` la: `comitābere:` → `comitābere,`

97. **10:33** (punct) participle phrase closed by a comma; verse-final colon → , before the cum clause of 10:34
    **Apply:** `Num.10.33` la: `profectī` → `profectī,`
    **Apply:** `Num.10.33` la: `præcēdente:` → `præcēdente,`

98. **10:35** (punct) vocative marked off, as in 10:36 Converte tē, Jōva
    **Apply:** `Num.10.35` la: `“Exsurge` → `“Exsurge,`

99. **11:1** (punct) no comma before acc. + inf.; verse-final colon → ;
    **Apply:** `Num.11.1` la: `accidit,` → `accidit`
    **Apply:** `Num.11.1` la: `illōs:` → `illōs;`

100. **11:2** (punct) verse-final colon (no speech follows) → . ; 11:3 begins with relative connective Quō
    **Apply:** `Num.11.2` la: `clāmāvit:` → `clāmāvit.`

101. **11:3** (punct) capital after 11:2's new full stop
    **Apply:** `Num.11.3` la: `quō` → `Quō`

102. **11:6** (punct) ; → , before the dependent dum clause
    **Apply:** `Num.11.6` la: `contābēscimus;` → `contābēscimus,`

103. **11:8** (punct) no comma before aut joining participles with one verb
    **Apply:** `Num.11.8` la: `contūsam,` → `contūsam`

104. **11:10** (punct) colon → ; before the relative connective; no comma in an et … et pair of short phrases
    **Apply:** `Num.11.10` la: `flentēs:` → `flentēs;`
    **Apply:** `Num.11.10` la: `īram,` → `īram`

105. **11:14** (punct) colon → ; before enim; no comma before comparative quam
    **Apply:** `Num.11.14` la: `ferre:` → `ferre;`
    **Apply:** `Num.11.14` la: `enim,` → `enim`
    **Apply:** `Num.11.14` la: `mē,` → `mē`

106. **11:16** (punct) verse-final colon → ;
    **Apply:** `Num.11.16` la: `habētō:` → `habētō;`

107. **11:17** (punct) colon → ; (consequence)
    **Apply:** `Num.11.17` la: `immittam:` → `immittam;`

108. **11:18** (punct) colon → , before dependent quoniam; relative quam comedant marked off (as 11:13); verse-final colon → ;
    **Apply:** `Num.11.18` la: `comēsūrī:` → `comēsūrī,`
    **Apply:** `Num.11.18` la: `carnem quam comedant:` → `carnem, quam comedant;`

109. **11:20** (punct) colon → , before dependent quoniam; no comma after quoniam before the ablative absolute; none before acc. + inf.
    **Apply:** `Num.11.20` la: `pariat: quoniam,` → `pariat, quoniam`
    **Apply:** `Num.11.20` la: `sunt,` → `sunt`

110. **11:21** (para,punct) change of speaker (Moses answers Jōva); colon → ; ; no comma before acc. + inf.
    **Apply:** `Num.11.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Num.11.21` la: `populus:` → `populus;`
    **Apply:** `Num.11.21` la: `dīcis,` → `dīcis`

111. **11:22** (punct) no commas in the -ne … et … et list of single words; the relative phrase marked off both sides as in the second half
    **Apply:** `Num.11.22` la: `Ovēsne,` → `Ovēsne`
    **Apply:** `Num.11.22` la: `capræ,` → `capræ`
    **Apply:** `Num.11.22` la: `bovēs` → `bovēs,`

112. **11:25** (punct) colons → ; ; note kept (accurate, at its word)
    **Apply:** `Num.11.25` la: `dēscendit:` → `dēscendit;`
    **Apply:** `Num.11.25` la: `immīsit:` → `immīsit;`

113. **11:28** (punct) detached apposition marked off
    **Apply:** `Num.11.28` la: `Jōsua` → `Jōsua,`

114. **11:30** (punct) verse-final colon → , : the cum clause runs into 11:31's main clause
    **Apply:** `Num.11.30` la: `recēpisset:` → `recēpisset,`

115. **11:31** (punct) no comma between subject ventus and its object and verb
    **Apply:** `Num.11.31` la: `ventus,` → `ventus`

116. **11:32** (punct) no comma after ut before the nested relative; colon → ; before the relative connective
    **Apply:** `Num.11.32` la: `ut,` → `ut`
    **Apply:** `Num.11.32` la: `congesserit:` → `congesserit;`

117. **11:33** (punct) no comma between subject Jōva and verb; verse-final colon → ;
    **Apply:** `Num.11.33` la: `Jōva,` → `Jōva`
    **Apply:** `Num.11.33` la: `adfēcit:` → `adfēcit;`

118. **12:1** (punct) dum clause marked off both sides (intereā is an adverb)
    **Apply:** `Num.12.1` la: `intereā` → `intereā,`

119. **12:4** (punct) no comma before et in a list of single words
    **Apply:** `Num.12.4` la: `Aharōnī,` → `Aharōnī`

120. **12:5** (punct) no comma after Quod (object inside the cum clause); colon → , after the cum clause; colon → ;
    **Apply:** `Num.12.5` la: `Quod,` → `Quod`
    **Apply:** `Num.12.5` la: `fēcissent:` → `fēcissent,`
    **Apply:** `Num.12.5` la: `ēvocāvit:` → `ēvocāvit;`

121. **12:6** (punct) ; → , after the sī clause
    **Apply:** `Num.12.6` la: `vātēs;` → `vātēs,`

122. **12:7** (punct) ; → , before the relative clause; verse-final colon → ;
    **Apply:** `Num.12.7` la: `item;` → `item,`
    **Apply:** `Num.12.7` la: `habētur:` → `habētur;`

123. **13:18** (punct) the indirect questions run on into 19–20: . → ;
    **Apply:** `Num.13.18` la: `multa.` → `multa;`

124. **13:19** (punct) list of indirect questions: colons → ;, Tum → tum; no comma before an
    **Apply:** `Num.13.19` la: `Tum` → `tum`
    **Apply:** `Num.13.19` la: `mala:` → `mala;`
    **Apply:** `Num.13.19` la: `castrīsne,` → `castrīsne`
    **Apply:** `Num.13.19` la: `dēgeret:` → `dēgeret;`

125. **13:20** (punct) list items: colons → ;
    **Apply:** `Num.13.20` la: `macrum:` → `macrum;`
    **Apply:** `Num.13.20` la: `contrā:` → `contrā;`

126. **13:21** (para,punct) new paragraph: the spies set out (NRSVue 21); verse-final colon, narrative goes on: → ;
    **Apply:** `Num.13.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Num.13.21` la: `Hemātham:` → `Hemātham;`

127. **13:28** (punct) no comma before et joining objects; colon → ; (no explanation)
    **Apply:** `Num.13.28` la: `fortēs,` → `fortēs`
    **Apply:** `Num.13.28` la: `urbēs:` → `urbēs;`

128. **13:29** (punct) parallel clauses: colon and . → ;; et … et list of single words, no commas; no comma before et joining objects
    **Apply:** `Num.13.29` la: `habitat:` → `habitat;`
    **Apply:** `Num.13.29` la: `autem,` → `autem`
    **Apply:** `Num.13.29` la: `Jebūsæus,` → `Jebūsæus`
    **Apply:** `Num.13.29` la: `Amorræus,` → `Amorræus`
    **Apply:** `Num.13.29` la: `montānīs.` → `montānīs;`
    **Apply:** `Num.13.29` la: `maritima,` → `maritima`

129. **13:31** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.13.31` la: `negābant,` → `negābant`

130. **13:33** (punct) colon → ; (no explanation)
    **Apply:** `Num.13.33` la: `gigantum:` → `gigantum;`

131. **14:1** (punct) ablative absolute marked off
    **Apply:** `Num.14.1` la: `multitūdō` → `multitūdō,`
    **Apply:** `Num.14.1` la: `clāmōre` → `clāmōre,`

132. **14:2** (punct) aut … aut short phrases, no comma; verse-final colon, the complaint goes on → ;
    **Apply:** `Num.14.2` la: `Ægyptō,` → `Ægyptō`
    **Apply:** `Num.14.2` la: `esse:` → `esse;`

133. **14:3** (punct) capital after ? (flag)
    **Apply:** `Num.14.3` la: `nōnne` → `Nōnne`

134. **14:7** (punct) relative clause marked off both sides; no comma before the accusative and infinitive
    **Apply:** `Num.14.7` la: `dēmōnstrāre, terram` → `dēmōnstrāre terram,`

135. **14:8** (punct) sī clause the sentence needs: brackets → commas (flag); verse-final colon → ;
    **Apply:** `Num.14.8` la: `eōs (sī` → `eōs, sī`
    **Apply:** `Num.14.8` la: `favēret)` → `favēret,`
    **Apply:** `Num.14.8` la: `adflueret:` → `adflueret;`

136. **14:9** (punct) participle phrase marked off; colon → ; (consequence)
    **Apply:** `Num.14.9` la: `enim` → `enim,`
    **Apply:** `Num.14.9` la: `Jōva:` → `Jōva;`

137. **14:11** (punct) capital after ? (flag)
    **Apply:** `Num.14.11` la: `quousque` → `Quousque`

138. **14:14** (punct) vocative marked off
    **Apply:** `Num.14.14` la: `tē Jōva,` → `tē, Jōva,`

139. **14:15** (punct) verse-final colon closes the cum clause before the main verb dictitābunt → ,
    **Apply:** `Num.14.15` la: `dēlēvisse:` → `dēlēvisse,`

140. **14:16** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.14.16` la: `dictitābunt,` → `dictitābunt`

141. **14:17** (punct) parenthesis quæsō marked off
    **Apply:** `Num.14.17` la: `exhibeātur` → `exhibeātur,`

142. **14:18** (punct) colon → ; (contrast, autem)
    **Apply:** `Num.14.18` la: `CONDŌNĀNS:` → `CONDŌNĀNS;`

143. **14:19** (punct) parenthesis quæsō marked off
    **Apply:** `Num.14.19` la: `Remitte quæsō` → `Remitte, quæsō,`

144. **14:22** (punct) no comma before et joining objects; tum … tum short phrases, no comma
    **Apply:** `Num.14.22` la: `meam,` → `meam`
    **Apply:** `Num.14.22` la: `Ægyptō,` → `Ægyptō`

145. **14:24** (punct) colon → ; (no explanation)
    **Apply:** `Num.14.24` la: `īvit:` → `īvit;`

146. **14:25** (punct) no comma between object and verb
    **Apply:** `Num.14.25` la: `incolās,` → `incolās`

147. **14:29** (punct) verse-final colon before the ablative absolute exceptīs → ,
    **Apply:** `Num.14.29` la: `prōmīsī:` → `prōmīsī,`

148. **14:31** (punct) verse-final colon before the cum clause of 32 → ,
    **Apply:** `Num.14.31` la: `ipsī:` → `ipsī,`

149. **14:39** (para,punct) 1738 ¶ and NRSVue 39; colon after the cum clause → ,
    **Apply:** `Num.14.39` la: `\v 39` → `\p \v 39`
    **Apply:** `Num.14.39` la: `renūntiāsset:` → `renūntiāsset,`

150. **14:41** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.14.41` la: `ostendere,` → `ostendere`

151. **14:43** (punct) colon before a dependent relative (utpote quibus) → ,
    **Apply:** `Num.14.43` la: `cāsūrōs:` → `cāsūrōs,`

152. **14:44** (punct) colon before the cum clause → ,
    **Apply:** `Num.14.44` la: `contendērunt:` → `contendērunt,`

153. **15:3** (punct) vel … vel short phrases, no comma
    **Apply:** `Num.15.3` la: `sacrificiō,` → `sacrificiō`

154. **15:5** (punct) no comma before aut joining phrases that share a verb
    **Apply:** `Num.15.5` la: `sacrificiō, aut` → `sacrificiō aut`

155. **15:8** (punct) no comma before aut; verse-final colon closes the sī clause before the main verb lībātō → ,
    **Apply:** `Num.15.8` la: `sacrificiō,` → `sacrificiō`
    **Apply:** `Num.15.8` la: `salūte:` → `salūte,`

156. **15:13** (punct) no ; before a dependent ut clause
    **Apply:** `Num.15.13` la: `facitō;` → `facitō,`

157. **15:14** (punct) colon after the sī clause → ,
    **Apply:** `Num.15.14` la: `dēlīniendum:` → `dēlīniendum,`

158. **15:18** (punct) verse-final colon closes the cum clauses before the main verb excipitōte → ,
    **Apply:** `Num.15.18` la: `vēscēminī:` → `vēscēminī,`

159. **15:23** (punct) relative clause marked off both sides
    **Apply:** `Num.15.23` la: `omnia` → `omnia,`

160. **15:24** (punct) colon after the sī clause → ,
    **Apply:** `Num.15.24` la: `fuerit:` → `fuerit,`

161. **15:25** (punct) no ; before quoniam → ,; colon before a new main clause → ;
    **Apply:** `Num.15.25` la: `exōrātō;` → `exōrātō,`
    **Apply:** `Num.15.25` la: `est:` → `est;`

162. **15:26** (punct) no ; before a dependent cum clause
    **Apply:** `Num.15.26` la: `ignōscātur;` → `ignōscātur,`

163. **15:27** (para,punct) new case, one person (NRSVue 27); colon after the sī clause → ,
    **Apply:** `Num.15.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Num.15.27` la: `peccāverit:` → `peccāverit,`

164. **15:30** (punct) colon closing the relative/sīve clauses → ,; then ; between the main clauses; no ; before quoniam (31)
    **Apply:** `Num.15.30` la: `peregrīnus:` → `peregrīnus,`
    **Apply:** `Num.15.30` la: `est,` → `est;`
    **Apply:** `Num.15.30` la: `exscinditor;` → `exscinditor,`

165. **15:31** (punct) colon → ; (new main clause, no explanation)
    **Apply:** `Num.15.31` la: `violāvit:` → `violāvit;`

166. **15:34** (punct) no ; before proptereā quod
    **Apply:** `Num.15.34` la: `dedērunt;` → `dedērunt,`

167. **15:36** (punct) no ; before sīcutī
    **Apply:** `Num.15.36` la: `necāvitque;` → `necāvitque,`

168. **15:39** (punct) relative clause the sentence needs: brackets → commas (flag); colon before ut → ,; verse-final ; before the ut clause of 40 → ,
    **Apply:** `Num.15.39` la: `hæreant:` → `hæreant,`
    **Apply:** `Num.15.39` la: `vestrīs (quōrum` → `vestrīs, quōrum`
    **Apply:** `Num.15.39` la: `solētis) obsequāminī;` → `solētis, obsequāminī,`

169. **16:3** (punct) colon → ; (no explanation)
    **Apply:** `Num.16.3` la: `dēbēre:` → `dēbēre;`

170. **16:9** (punct) no ; before the dependent quodque clause of 10
    **Apply:** `Num.16.9` la: `ministrārētis;` → `ministrārētis,`

171. **16:10** (punct) colon before the nisi clause → ,
    **Apply:** `Num.16.10` la: `cooptāvit:` → `cooptāvit,`

172. **16:11** (punct) capital after ? (flag); no comma between the subjects
    **Apply:** `Num.16.11` la: `tū,` → `tū`
    **Apply:** `Num.16.11` la: `nam` → `Nam`

173. **16:18** (punct) verse-final colon before the cum clause of 19 → ,
    **Apply:** `Num.16.18` la: `adfuērunt:` → `adfuērunt,`

174. **16:26** (punct) no ; before a dependent nē clause
    **Apply:** `Num.16.26` la: `attingerent;` → `attingerent,`

175. **16:27** (punct) colon → , (added subjects, no explanation)
    **Apply:** `Num.16.27` la: `suīs:` → `suīs,`

176. **16:30** (punct) colon after the sīn clause → ,
    **Apply:** `Num.16.30` la: `dēscenderint:` → `dēscenderint,`

177. **16:37** (punct) verse-final colon before the ut clause of 38 → ,
    **Apply:** `Num.16.37` la: `cōnsecrātæ:` → `cōnsecrātæ,`

178. **16:39** (punct) verse-final colon before the ut clause of 40 → ,
    **Apply:** `Num.16.39` la: `mandāverat:` → `mandāverat,`

179. **16:40** (punct) no comma between subject and verb; no ; before a dependent nē clause
    **Apply:** `Num.16.40` la: `Aharōnis,` → `Aharōnis`
    **Apply:** `Num.16.40` la: `audēret;` → `audēret,`

180. **16:41** (para,punct) the next day: break moved from 42 to 41 (NRSVue 41); no comma before the accusative and infinitive
    **Apply:** `Num.16.41` la: `\v 41` → `\p \v 41`
    **Apply:** `Num.16.41` la: `objicientēs,` → `objicientēs`

181. **16:43** (punct) verse-final colon closes the cum clause before the main clause of 44 → ,
    **Apply:** `Num.16.43` la: `vēnissent:` → `vēnissent,`

182. **16:46** (para,punct) change of speaker: Moses to Aaron after the Lord; colon before nam → ;
    **Apply:** `Num.16.46` la: `\v 46` → `\p \v 46`
    **Apply:** `Num.16.46` la: `supplicā:` → `supplicā;`

183. **16:48** (punct) colon → ; (14,700 = Hebrew)
    **Apply:** `Num.16.48` la: `est:` → `est;`

184. **17:3** (punct) no ; before an ablative absolute: ; → ,
    **Apply:** `Num.17.3` la: `Lēvīticā;` → `Lēvīticā,`

185. **17:6** (punct) colon after the cum clause → ,; verse end ; → , before the relative quās (17:7)
    **Apply:** `Num.17.6` la: `Isrāēlītīs:` → `Isrāēlītīs,`
    **Apply:** `Num.17.6` la: `Aharōnis;` → `Aharōnis,`

186. **17:8** (para,punct) new paragraph: next day (NRSVue 8); colon after the cum clause → ,
    **Apply:** `Num.17.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Num.17.8` la: `tabernāculum:` → `tabernāculum,`

187. **17:9** (punct) colon (no speech, list or explanation) → ;
    **Apply:** `Num.17.9` la: `prōtulit:` → `prōtulit;`

188. **17:10** (punct) verse-final colon before the relative id quod (17:11) → ,
    **Apply:** `Num.17.10` la: `morerentur:` → `morerentur,`

189. **18:3** (punct) no comma before aut joining phrases that share a verb
    **Apply:** `Num.18.3` la: `sacra,` → `sacra`

190. **18:15** (punct) colon before sed → ;
    **Apply:** `Num.18.15` la: `suntō:` → `suntō;`

191. **18:17** (punct) no comma before aut joining single words; verse-final colon → . (18 can begin a sentence)
    **Apply:** `Num.18.17` la: `bovis, aut ovis, aut` → `bovis aut ovis aut`
    **Apply:** `Num.18.17` la: `adolētō:` → `adolētō.`

192. **18:18** (punct) capital after the new full stop at the end of 17
    **Apply:** `Num.18.18` la: `carnem` → `Carnem`

193. **18:19** (punct) colon before atque (no speech, list or explanation) → ;
    **Apply:** `Num.18.19` la: `dō:` → `dō;`

194. **18:24** (punct) no ; between the quia clause and its main clause: ; → ,
    **Apply:** `Num.18.24` la: `dō;` → `dō,`

195. **18:26** (punct) colon closing the cum clause → ,
    **Apply:** `Num.18.26` la: `accipiētis:` → `accipiētis,`

196. **18:30** (punct) (inquiēs) → commas (an inquit, flag); no comma before aut or -que joining words that share a verb
    **Apply:** `Num.18.30` la: `opīma (inquiēs)` → `opīma, inquiēs,`
    **Apply:** `Num.18.30` la: `āreæ,` → `āreæ`
    **Apply:** `Num.18.30` la: `vōs,` → `vōs`

197. **18:32** (punct) no ; before the cum clause → ,; colon inside the ut clause (neque profānētis) → ,
    **Apply:** `Num.18.32` la: `plectāminī;` → `plectāminī,`
    **Apply:** `Num.18.32` la: `excēperitis:` → `excēperitis,`

198. **19:2** (punct) verse end ; → , before the relative quam (19:3)
    **Apply:** `Num.19.2` la: `subierit;` → `subierit,`

199. **19:5** (punct) verse-final colon (no speech, list or explanation) → ;
    **Apply:** `Num.19.5` la: `cremet:` → `cremet;`

200. **19:10** (punct) colon before the closing statute (new subject) → . (NRSVue breaks here)
    **Apply:** `Num.19.10` la: `estō: atque` → `estō. Atque`

201. **19:11** (punct) verse end ; → , : the quī/unde clauses lead to the main clause is … expiātor (12)
    **Apply:** `Num.19.11` la: `erit;` → `erit,`

202. **19:12** (punct) no ; after the nisi clause → ,
    **Apply:** `Num.19.12` la: `fuerit;` → `fuerit,`

203. **19:13** (punct) no ; after the quīcumque clause or before quoniam → ,
    **Apply:** `Num.19.13` la: `fuerit;` → `fuerit,`
    **Apply:** `Num.19.13` la: `exscinditor;` → `exscinditor,`

204. **19:16** (punct) no comma before aut joining objects of one verb
    **Apply:** `Num.19.16` la: `occīsum,` → `occīsum`
    **Apply:** `Num.19.16` la: `mortuum,` → `mortuum`
    **Apply:** `Num.19.16` la: `hūmāna,` → `hūmāna`

205. **19:18** (punct) no comma before aut joining objects of one verb
    **Apply:** `Num.19.18` la: `ossa,` → `ossa`
    **Apply:** `Num.19.18` la: `occīsum,` → `occīsum`
    **Apply:** `Num.19.18` la: `mortuum,` → `mortuum`

206. **19:20** (punct) no comma before neque joining words that share fuerit; ; after the relative clause → ,; colon before the reason → ;
    **Apply:** `Num.19.20` la: `pollūtus,` → `pollūtus`
    **Apply:** `Num.19.20` la: `fuerit;` → `fuerit,`
    **Apply:** `Num.19.20` la: `exscinditor:` → `exscinditor;`

207. **19:22** (punct) colon (no speech, list or explanation) → ;
    **Apply:** `Num.19.22` la: `estō:` → `estō;`

208. **20:2** (para,punct) new paragraph: no water, a new episode (NRSVue 2); colon after the cum clause → ,
    **Apply:** `Num.20.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Num.20.2` la: `multitūdō:` → `multitūdō,`

209. **20:9** (para,punct) new paragraph (1738 ¶, NRSVue 9); verse-final colon → , (10 runs on with -que)
    **Apply:** `Num.20.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Num.20.9` la: `est:` → `est,`

210. **20:10** (punct) vocative rebellēs marked off
    **Apply:** `Num.20.10` la: `sānē` → `sānē,`

211. **20:15** (punct) list items with commas of their own: colon → ;; verse end ; → , before the relative quī (16)
    **Apply:** `Num.20.15` la: `habitāverimus:` → `habitāverimus;`
    **Apply:** `Num.20.15` la: `invocāverimus;` → `invocāverimus,`

212. **20:16** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.20.16` la: `scītō,` → `scītō`

213. **20:17** (punct) no comma in a neque … neque pair of short phrases
    **Apply:** `Num.20.17` la: `dextram,` → `dextram`

214. **20:19** (punct) no comma before the accusative and infinitive; verse-final colon → , (the ablative absolute runs into dēnegāvit, 20)
    **Apply:** `Num.20.19` la: `Isrāēlītīs,` → `Isrāēlītīs`
    **Apply:** `Num.20.19` la: `factūrōs:` → `factūrōs,`

215. **20:24** (punct) before neque enim : → ;; before quoniam : → ,
    **Apply:** `Num.20.24` la: `populārēs:` → `populārēs;`
    **Apply:** `Num.20.24` la: `perveniet:` → `perveniet,`

216. **20:25** (punct) no comma before -que joining objects; colon → ;
    **Apply:** `Num.20.25` la: `Aharōnem,` → `Aharōnem`
    **Apply:** `Num.20.25` la: `Eleāzarum:` → `Eleāzarum;`

217. **20:26** (punct) detached apposition ejus fīliō closed by a comma
    **Apply:** `Num.20.26` la: `fīliō` → `fīliō,`

218. **20:28** (punct) ablative absolute marked off; ; after the cum clause → ,
    **Apply:** `Num.20.28` la: `Mōsēs Aharōne` → `Mōsēs, Aharōne`
    **Apply:** `Num.20.28` la: `vestīvisset;` → `vestīvisset,`

219. **21:1** (punct) colon after the cum clause → ,
    **Apply:** `Num.21.1` la: `venīre:` → `venīre,`

220. **21:3** (punct) ; after the ablatives absolute → ,
    **Apply:** `Num.21.3` la: `subāctīs;` → `subāctīs,`

221. **21:4** (punct) ; closing the cum/ut clauses before the main clause → ,
    **Apply:** `Num.21.4` la: `circumīrent;` → `circumīrent,`

222. **21:5** (punct) colon before nam → ;
    **Apply:** `Num.21.5` la: `esset:` → `esset;`

223. **21:17** (punct) vocative putee marked off
    **Apply:** `Num.21.17` la: `“Ascende` → `“Ascende,`

224. **21:23** (punct) colon before a new action (atque) → ;
    **Apply:** `Num.21.23` la: `dēserta:` → `dēserta;`

225. **21:29** (punct) vocatives Mōabīta and Chamōssī gēns marked off
    **Apply:** `Num.21.29` la: `tibi` → `tibi,`
    **Apply:** `Num.21.29` la: `periistī` → `periistī,`

226. **21:31** (punct) verse-final colon after the cum clause, sentence runs on into v32 → ,
    **Apply:** `Num.21.31` la: `cōnsēdissent:` → `cōnsēdissent,`

227. **22:6** (punct) no comma before et joining infinitives of one posset; contrast colon → ;
    **Apply:** `Num.22.6` la: `superāre,` → `superāre`
    **Apply:** `Num.22.6` la: `fortūnātum:` → `fortūnātum;`

228. **22:10** (para,punct) change of speaker (God → Balaam); no comma before the accusative and infinitive
    **Apply:** `Num.22.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Num.22.10` la: `mīsit,` → `mīsit`

229. **22:11** (punct) no comma before et joining infinitives of one possit
    **Apply:** `Num.22.11` la: `possit,` → `possit`

230. **22:13** (punct) colon before enim → ;
    **Apply:** `Num.22.13` la: `remittit:` → `remittit;`

231. **22:14** (punct) no comma between subject and verb (bare profectī); none before the accusative and infinitive
    **Apply:** `Num.22.14` la: `procerēs,` → `procerēs`
    **Apply:** `Num.22.14` la: `renūntiantque,` → `renūntiantque`

232. **22:15** (para,punct) NRSVue ¶ (second embassy); et … et of single words, no comma
    **Apply:** `Num.22.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Num.22.15` la: `plūrēs,` → `plūrēs`

233. **22:19** (punct) colon between two reported clauses (contrast, autem) → ;
    **Apply:** `Num.22.19` la: `manērent:` → `manērent;`

234. **22:25** (punct) ablative absolute marked off
    **Apply:** `Num.22.25` la: `asina` → `asina,`

235. **22:29** (para,punct) change of speaker; comma before nam → ;
    **Apply:** `Num.22.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Num.22.29` la: `habērem,` → `habērem;`

236. **22:30** (para,punct) change of speaker, twice (Balaam answers inside the verse); capital after ? (new question)
    **Apply:** `Num.22.30` la: `\v 30` → `\p \v 30`
    **Apply:** `Num.22.30` la: `num` → `Num`
    **Apply:** `Num.22.30` la: `solita?”` → `solita?” \p`

237. **22:32** (para,punct) change of speaker; capital after ?
    **Apply:** `Num.22.32` la: `\v 32` → `\p \v 32`
    **Apply:** `Num.22.32` la: `ēn ipse` → `Ēn ipse`

238. **22:33** (punct) participle phrase and ablative absolute marked off; colon → ;
    **Apply:** `Num.22.33` la: `vērō` → `vērō,`
    **Apply:** `Num.22.33` la: `dēclīnāvit:` → `dēclīnāvit;`
    **Apply:** `Num.22.33` la: `profectō` → `profectō,`
    **Apply:** `Num.22.33` la: `cōnservātā` → `cōnservātā,`

239. **22:36** (para,punct) 1738 ¶ and NRSVue ¶; ; after the ubi clause → ,; colon before a new main clause (cumque eō) → ;
    **Apply:** `Num.22.36` la: `\v 36` → `\p \v 36`
    **Apply:** `Num.22.36` la: `Balacus;` → `Balacus,`
    **Apply:** `Num.22.36` la: `fīnitimum:` → `fīnitimum;`

240. **22:37** (punct) relative clause marked off (an stays lower case, alternative)
    **Apply:** `Num.22.37` la: `mīserim` → `mīserim,`

241. **22:38** (para,punct) change of speaker; no comma before comparative quam
    **Apply:** `Num.22.38` la: `\v 38` → `\p \v 38`
    **Apply:** `Num.22.38` la: `dīcere,` → `dīcere`

242. **22:40** (punct) no comma before et joining phrases of one verb
    **Apply:** `Num.22.40` la: `Balaamum,` → `Balaamum`

243. **23:2** (punct) colon after the cum clause → ,
    **Apply:** `Num.23.2` la: `fēcisset:` → `fēcisset,`

244. **23:4** (punct) ; after the cum clause → ,; no comma before the accusative and infinitive
    **Apply:** `Num.23.4` la: `incidisset; dīcit,` → `incidisset, dīcit`

245. **23:8** (punct) capital after ? (new question)
    **Apply:** `Num.23.8` la: `quōmodo` → `Quōmodo`

246. **23:9** (punct) colon after the cum clauses → ,
    **Apply:** `Num.23.9` la: `contemplor:` → `contemplor,`

247. **23:10** (punct) capitals after ? (new question, new sentence)
    **Apply:** `Num.23.10` la: `quis` → `Quis`
    **Apply:** `Num.23.10` la: `utinam` → `Utinam`

248. **23:18** (para,punct) change of speaker (Balaam answers Balak); NRSVue ¶; vocative Balace marked off
    **Apply:** `Num.23.18` la: `\v 18` → `\p \v 18`
    **Apply:** `Num.23.18` la: `“Age` → `“Age,`

249. **23:19** (punct) capital after ? (new question)
    **Apply:** `Num.23.19` la: `ut prōmittat,` → `Ut prōmittat,`

250. **23:25** (para,punct) change of speaker: \m → \p (NRSVue ¶); neque … neque of short phrases, no comma
    **Apply:** `Num.23.25` la: `\m \v 25` → `\p \v 25`
    **Apply:** `Num.23.25` la: `eōs,` → `eōs`

251. **24:1** (punct) no comma before the accusative and infinitive; colon after the cum clause → ,
    **Apply:** `Num.24.1` la: `Balaamus,` → `Balaamus`
    **Apply:** `Num.24.1` la: `prōsequerētur:` → `prōsequerētur,`

252. **24:6** (punct) verse-final colon before the relative clauses of v7 (cujus …) → ,
    **Apply:** `Num.24.6` la: `cedrī:` → `cedrī,`

253. **24:8** (punct) ; inside an et … et pair → none
    **Apply:** `Num.24.8` la: `exossābit;` → `exossābit`

254. **24:9** (punct) no comma before aut joining two nouns; contrast colon → ;
    **Apply:** `Num.24.9` la: `leōnis,` → `leōnis`
    **Apply:** `Num.24.9` la: `fēlīx:` → `fēlīx;`

255. **24:10** (punct) ablative absolute closed by a comma
    **Apply:** `Num.24.10` la: `manibus` → `manibus,`

256. **24:11** (punct) unde clause marked off; colon before sed → ;
    **Apply:** `Num.24.11` la: `eō` → `eō,`
    **Apply:** `Num.24.11` la: `honōrāre:` → `honōrāre;`

257. **24:13** (punct) ; closing the etiamsī clause → ,
    **Apply:** `Num.24.13` la: `dedisset;` → `dedisset,`

258. **24:14** (punct) colon before sed → ;
    **Apply:** `Num.24.14` la: `concēdam:` → `concēdam;`

259. **24:17** (punct) colons between parallel clauses → ;
    **Apply:** `Num.24.17` la: `jam:` → `jam;`
    **Apply:** `Num.24.17` la: `mox:` → `mox;`

260. **24:18** (punct) verse-final colon before a coordinated clause (dominābiturque) → ;
    **Apply:** `Num.24.18` la: `patrantibus:` → `patrantibus;`

261. **24:21** (para,punct) new oracle: \m → \p (1738 ¶, NRSVue ¶, as 24:20); colon after the quamvīs clause → ,
    **Apply:** `Num.24.21` la: `\m \v 21` → `\p \v 21`
    **Apply:** `Num.24.21` la: `posuerīs:` → `posuerīs,`

262. **24:25** (punct) unde clause marked off; colon before a new subject → ;
    **Apply:** `Num.24.25` la: `eō` → `eō,`
    **Apply:** `Num.24.25` la: `contendit:` → `contendit;`

263. **25:7** (punct) detached apposition marked off; colon after the cum clause → ,
    **Apply:** `Num.25.7` la: `Phīnees` → `Phīnees,`
    **Apply:** `Num.25.7` la: `nepōs:` → `nepōs,`

264. **25:8** (punct) no comma in tam … quam of single words; verse-final colon before the ablative absolute of 25:9 → ,
    **Apply:** `Num.25.8` la: `Isrāēlītam,` → `Isrāēlītam`
    **Apply:** `Num.25.8` la: `Isrāēlītārum:` → `Isrāēlītārum,`

265. **25:11** (punct) detached apposition marked off, as 25:7
    **Apply:** `Num.25.11` la: `“Phīnees` → `“Phīnees,`

266. **25:12** (punct) no comma before the accusative and infinitive
    **Apply:** `Num.25.12` la: `dīc,` → `dīc`

267. **25:13** (punct) colon before dependent quoniam → ,
    **Apply:** `Num.25.13` la: `sacerdōtiī:` → `sacerdōtiī,`

268. **25:17** (punct) never ; before a dependent clause (quoniam, 25:18) → ,
    **Apply:** `Num.25.17` la: `occīderent;` → `occīderent,`

269. **26:2** (punct) relative clause marked off
    **Apply:** `Num.26.2` la: `eōrum` → `eōrum,`

270. **26:3** (punct) verse-final colon before the relative quī (26:4) → ,
    **Apply:** `Num.26.3` la: `Hierichūntium:` → `Hierichūntium,`

271. **26:9** (punct) colon before the connecting relative → . with capital; verse-final colon before the cum clause (26:10) → ,
    **Apply:** `Num.26.9` la: `Abīrāmus: quī` → `Abīrāmus. Quī`
    **Apply:** `Num.26.9` la: `sunt:` → `sunt,`

272. **26:13** (punct) verse-final colon before connecting relative Quārum → . (as 26:17/18)
    **Apply:** `Num.26.13` la: `Saūlīna:` → `Saūlīna.`

273. **26:14** (punct) capital after the new full stop (26:13)
    **Apply:** `Num.26.14` la: `quārum` → `Quārum`

274. **26:19** (punct) no comma between verb and subject (cf. 26:8); colon before sed → ;
    **Apply:** `Num.26.19` la: `fuērunt,` → `fuērunt`
    **Apply:** `Num.26.19` la: `Ōnān:` → `Ōnān;`

275. **26:20** (punct) colon before the list; items with commas of their own separated by ;
    **Apply:** `Num.26.20` la: `sunt.` → `sunt:`
    **Apply:** `Num.26.20` la: `Sēlāna:` → `Sēlāna;`
    **Apply:** `Num.26.20` la: `Phārēsia:` → `Phārēsia;`

276. **26:21** (punct) list items with commas of their own separated by ;
    **Apply:** `Num.26.21` la: `Hesrōnia:` → `Hesrōnia;`

277. **26:24** (punct) verse-final colon before connecting relative Quārum → . (as 26:13)
    **Apply:** `Num.26.24` la: `Simerōnia:` → `Simerōnia.`

278. **26:25** (punct) capital after the new full stop (26:24)
    **Apply:** `Num.26.25` la: `quārum` → `Quārum`

279. **26:29** (punct) colon before the list (as 26:21)
    **Apply:** `Num.26.29` la: `fīliī,` → `fīliī:`

280. **26:30** (punct) colon before the list, not comma between verb and subject; items with commas of their own separated by ;
    **Apply:** `Num.26.30` la: `fuērunt,` → `fuērunt:`
    **Apply:** `Num.26.30` la: `Jeserīna:` → `Jeserīna;`
    **Apply:** `Num.26.30` la: `Hēlecia:` → `Hēlecia;`

281. **26:31** (punct) list items separated by ; (with 26:30)
    **Apply:** `Num.26.31` la: `Asrīēlīna:` → `Asrīēlīna;`
    **Apply:** `Num.26.31` la: `Sechemia:` → `Sechemia;`

282. **26:32** (punct) list items separated by ; (with 26:30)
    **Apply:** `Num.26.32` la: `Semīdāna:` → `Semīdāna;`

283. **26:33** (punct) no comma between verb and subject (as 27:1)
    **Apply:** `Num.26.33` la: `sunt,` → `sunt`

284. **26:40** (punct) no comma between verb and subject (cf. 26:8)
    **Apply:** `Num.26.40` la: `fuērunt,` → `fuērunt`

285. **26:54** (punct) no comma in a vel … vel pair of short members
    **Apply:** `Num.26.54` la: `essent,` → `essent`

286. **26:59** (punct) colon before connecting relative (a main clause) → ;
    **Apply:** `Num.26.59` la: `nātam:` → `nātam;`

287. **26:62** (punct) relative clause marked off; colon before the dependent utpote quī clause → ,
    **Apply:** `Num.26.62` la: `marium` → `marium,`
    **Apply:** `Num.26.62` la: `Isrāēlītās:` → `Isrāēlītās,`

288. **26:64** (punct) verse-final colon before dependent quoniam (26:65) → ,
    **Apply:** `Num.26.64` la: `cēnsuērunt:` → `cēnsuērunt,`

289. **26:65** (punct) no comma before the accusative and infinitive; none before et joining two names
    **Apply:** `Num.26.65` la: `Jōva,` → `Jōva`
    **Apply:** `Num.26.65` la: `Jephonis,` → `Jephonis`

290. **27:1** (punct) no comma before et joining the last name (as 26:33)
    **Apply:** `Num.27.1` la: `Melca,` → `Melca`

291. **27:3** (punct) no comma before the accusative and infinitive; colon before sed → ,
    **Apply:** `Num.27.3` la: `ostendēruntque,` → `ostendēruntque`
    **Apply:** `Num.27.3` la: `coīvissent:` → `coīvissent,`

292. **27:4** (punct) colon closing the nē/quoniam clauses before the main verb → ,
    **Apply:** `Num.27.4` la: `habēret:` → `habēret,`

293. **27:5** (punct) verse-final colon closing a cum clause → ,
    **Apply:** `Num.27.5` la: `Mōsēs:` → `Mōsēs,`

294. **27:9** (punct) sī clause closed by comma, not ;
    **Apply:** `Num.27.9` la: `habeat;` → `habeat,`

295. **27:10** (punct) sī clause closed by comma, not ;
    **Apply:** `Num.27.10` la: `habeat;` → `habeat,`

296. **27:11** (punct) sī clause closed by comma, not ;
    **Apply:** `Num.27.11` la: `sint;` → `sint,`

297. **27:13** (punct) verse-final colon before dependent quātenus (27:14) → ,
    **Apply:** `Num.27.13` la: `tuus:` → `tuus,`

298. **27:17** (punct) colon before dependent nē clause → ,
    **Apply:** `Num.27.17` la: `redūcat:` → `redūcat,`

299. **27:21** (punct) no comma between subject ipse … and verb (et … et)
    **Apply:** `Num.27.21` la: `multitūdine,` → `multitūdine`

300. **27:22** (punct) no comma before -que joining two words sharing cōram
    **Apply:** `Num.27.22` la: `pontifice,` → `pontifice`

301. **28:2** (punct) verse-final colon before a second main clause (atque … dissere) → ;
    **Apply:** `Num.28.2` la: `dēlīniendum:` → `dēlīniendum;`

302. **28:3** (punct) verse-final colon before connecting relative quōrum (main clause, 28:4) → ;
    **Apply:** `Num.28.3` la: `sacrificiō:` → `sacrificiō;`

303. **28:6** (punct) verse-final colon where the list goes on (cumque …, 28:7) → ,
    **Apply:** `Num.28.6` la: `dēlectētur:` → `dēlectētur,`

304. **28:13** (punct) colon before a relative clause → , (as 28:6)
    **Apply:** `Num.28.13` la: `agnōs:` → `agnōs,`

305. **28:30** (punct) verse-final colon before connecting relative → . (Quæ, 28:31)
    **Apply:** `Num.28.30` la: `vōbīs:` → `vōbīs.`

306. **28:31** (punct) capital after the new full stop (28:30)
    **Apply:** `Num.28.31` la: `quæ` → `Quæ`

307. **29:1** (punct) colon between joined commands → ;
    **Apply:** `Num.29.1` la: `facitōte:` → `facitōte;`

308. **29:6** (punct) colon before a relative clause → , (as 28:13)
    **Apply:** `Num.29.6` la: `fīant:` → `fīant,`

309. **29:10** (punct) verse-final colon where the list goes on (29:11) → ; (items with commas of their own)
    **Apply:** `Num.29.10` la: `agnōs:` → `agnōs;`

310. **30:2** (punct) colon after the sī clause → ,
    **Apply:** `Num.30.2` la: `obstrīnxerit:` → `obstrīnxerit,`

311. **30:4** (punct) colon after the sī clause → ,
    **Apply:** `Num.30.4` la: `obstiterit:` → `obstiterit,`

312. **30:5** (punct) ablative absolute after the conjunction closed, not opened; colon after the sī clause → ,; two main clauses → ;; utpote phrase takes , not ;
    **Apply:** `Num.30.5` la: `autem,` → `autem`
    **Apply:** `Num.30.5` la: `audītō` → `audītō,`
    **Apply:** `Num.30.5` la: `prohibuerit:` → `prohibuerit,`
    **Apply:** `Num.30.5` la: `suntō,` → `suntō;`
    **Apply:** `Num.30.5` la: `ignōscet;` → `ignōscet,`

313. **30:6** (punct) verse-final colon inside the conditional (30:7 sī …) → ,
    **Apply:** `Num.30.6` la: `obstrīnxerit:` → `obstrīnxerit,`

314. **30:7** (punct) colon after the sī clause → ,
    **Apply:** `Num.30.7` la: `restiterit:` → `restiterit,`

315. **30:8** (punct) colon after the sīn clause → ,
    **Apply:** `Num.30.8` la: `prohibuerit:` → `prohibuerit,`

316. **30:10** (punct) ; before the dependent sī clause (30:11) → ,
    **Apply:** `Num.30.10` la: `obstrīnxerit;` → `obstrīnxerit,`

317. **30:11** (punct) colon after the sī clause → ,
    **Apply:** `Num.30.11` la: `prohibuerit:` → `prohibuerit,`

318. **30:12** (punct) colon after the sīn clause → ,; utpote phrase takes , not ;
    **Apply:** `Num.30.12` la: `dissolverit:` → `dissolverit,`
    **Apply:** `Num.30.12` la: `estō;` → `estō,`

319. **30:13** (punct) no comma before -que joining two objects, none between object and subject
    **Apply:** `Num.30.13` la: `vōtum,` → `vōtum`
    **Apply:** `Num.30.13` la: `religiōnem,` → `religiōnem`

320. **30:14** (punct) colon after the sī clause → ,; colon before quoniam → ,
    **Apply:** `Num.30.14` la: `contrādīxerit:` → `contrādīxerit,`
    **Apply:** `Num.30.14` la: `faciet:` → `faciet,`

321. **30:15** (punct) colon after the sīn clause → ,
    **Apply:** `Num.30.15` la: `audierit:` → `audierit,`

322. **31:13** (punct) verse-final colon closing the cum clause before the main verb (31:14) → ,
    **Apply:** `Num.31.13` la: `prōcessissent:` → `prōcessissent,`

323. **31:19** (punct) colon between joined commands → ;
    **Apply:** `Num.31.19` la: `manēte:` → `manēte;`

324. **31:36** (para,punct) the soldiers' half: NRSVue breaks; verse-final colon before the relative ex quibus (31:37) → ,
    **Apply:** `Num.31.36` la: `\v 36` → `\p \v 36`
    **Apply:** `Num.31.36` la: `quīngentæ:` → `quīngentæ,`

325. **31:43** (punct) colons inside the list → ; (as 7:87)
    **Apply:** `Num.31.43` la: `quīngentæ:` → `quīngentæ;`

326. **31:44** (punct) colon inside the list → ;
    **Apply:** `Num.31.44` la: `mīllia:` → `mīllia;`

327. **31:45** (punct) colon inside the list → ;
    **Apply:** `Num.31.45` la: `quīngentī:` → `quīngentī;`

328. **31:49** (punct) no comma before an accusative and infinitive; verse-final colon in running reported speech (31:50 quamobrem …) → ;
    **Apply:** `Num.31.49` la: `dēmōnstrārunt,` → `dēmōnstrārunt`
    **Apply:** `Num.31.49` la: `esse:` → `esse;`

329. **31:51** (punct) paren flag: a relative clause takes commas, not brackets (as 28:24); comma closes it before cujus (31:52)
    **Apply:** `Num.31.51` la: `(quæ` → `quæ`
    **Apply:** `Num.31.51` la: `facta)` → `facta,`

330. **32:1** (punct) verse-final colon closing the cum clause before the main verb (32:2) → ,
    **Apply:** `Num.32.1` la: `accommodum:` → `accommodum,`

331. **32:4** (punct) colon before a contrasting clause (autem) → ;
    **Apply:** `Num.32.4` la: `aptās:` → `aptās;`

332. **32:11** (punct) ; before the dependent quoniam clause → ,; verse-final colon before the ablative absolute exceptīs … (32:12) → ,
    **Apply:** `Num.32.11` la: `jūrāvisset;` → `jūrāvisset,`
    **Apply:** `Num.32.11` la: `præstitissent:` → `præstitissent,`

333. **32:12** (punct) detached apposition Nūnis fīliō marked off, as Jephonis fīliō beside it
    **Apply:** `Num.32.12` la: `Jōsuā` → `Jōsuā,`

334. **32:16** (punct) no comma in an et … et pair of short phrases; verse-final colon before the contrast ipsī autem (32:17) → ;
    **Apply:** `Num.32.16` la: `pecoribus,` → `pecoribus`
    **Apply:** `Num.32.16` la: `ædificābimus:` → `ædificābimus;`

335. **32:19** (punct) colon before a causal cum clause → ,
    **Apply:** `Num.32.19` la: `adībimus:` → `adībimus,`

336. **32:23** (punct) colon after the sīn clause → ,; no comma before an accusative and infinitive
    **Apply:** `Num.32.23` la: `fēceritis: scītōte,` → `fēceritis, scītōte`

337. **32:26** (punct) verse-final colon before the contrast nōs autem (32:27) → ;
    **Apply:** `Num.32.26` la: `Galaadīticīs:` → `Galaadīticīs;`

338. **32:28** (punct) detached apposition Nūnis fīliō marked off (as 32:12)
    **Apply:** `Num.32.28` la: `Jōsuæ` → `Jōsuæ,`

339. **32:29** (punct) colon after the sī clause → ,
    **Apply:** `Num.32.29` la: `illa:` → `illa,`

340. **32:30** (punct) colon after the sīn clause → ,
    **Apply:** `Num.32.30` la: `trājēcerint:` → `trājēcerint,`

341. **32:39** (punct) participle phrase ā Manasse prōgenitī marked off both sides
    **Apply:** `Num.32.39` la: `fīliī` → `fīliī,`

342. **32:40** (punct) participle phrase Manasse prōgnātō marked off both sides
    **Apply:** `Num.32.40` la: `Māchīrī` → `Māchīrī,`

343. **32:41** (punct) participle phrase Manasse nātus marked off both sides (as 32:39–40)
    **Apply:** `Num.32.41` la: `item` → `item,`

344. **33:4** (punct) colon before the relative quōs → comma
    **Apply:** `Num.33.4` la: `prīmōgenitōs:` → `prīmōgenitōs,`

345. **33:9** (punct) no comma before et joining two subjects of erant
    **Apply:** `Num.33.9` la: `fontēs,` → `fontēs`

346. **33:39** (punct) colon before cum quidem (dependent clause, same sentence) → comma
    **Apply:** `Num.33.39` la: `centum:` → `centum,`

347. **33:48** (punct) colon before atque … castra habuērunt (no explanation) → ;
    **Apply:** `Num.33.48` la: `Hierichūntium:` → `Hierichūntium;`

348. **33:52** (punct) no comma between ut and the nested cum clause
    **Apply:** `Num.33.52` la: `ut,` → `ut`

349. **33:53** (punct) ablative absolute after et closed by a comma
    **Apply:** `Num.33.53` la: `ductā` → `ductā,`

350. **33:54** (punct) colon before utque (dependent clause) → comma; no comma after utque before nested quem clause
    **Apply:** `Num.33.54` la: `possidendō: utque,` → `possidendō, utque`

351. **34:4** (punct) participle phrase circumductus marked off both sides
    **Apply:** `Num.34.4` la: `terminus` → `terminus,`

352. **34:6** (para,punct) para: western boundary (NRSVue 34:6), speech reopens “; no comma before et joining objects of habēbitis; comma splice before hic → ;
    **Apply:** `Num.34.6` la: `\v 6 Occidentālem` → `\p \v 6 “Occidentālem`
    **Apply:** `Num.34.6` la: `mare,` → `mare`
    **Apply:** `Num.34.6` la: `terminum,` → `terminum;`

353. **34:8** (punct) colon before et … dēsinat (same ut clause) → comma
    **Apply:** `Num.34.8` la: `exeat:` → `exeat,`

354. **34:9** (punct) participle phrase after et closed by a comma
    **Apply:** `Num.34.9` la: `perductus` → `perductus,`

355. **34:11** (punct) colon before hinc (new main clause) → ;; verse-final colon before et … terminābitur → comma
    **Apply:** `Num.34.11` la: `Ainis:` → `Ainis;`
    **Apply:** `Num.34.11` la: `orientem:` → `orientem,`

356. **34:16** (punct) participle phrase cum Mōse locūtus marked off both sides
    **Apply:** `Num.34.16` la: `Jōva` → `Jōva,`

357. **34:18** (punct) colon before the list of names
    **Apply:** `Num.34.18` la: `nōmina.` → `nōmina:`

358. **34:19** (punct) list after colon: lower case; colon between list items with commas → ;
    **Apply:** `Num.34.19` la: `Ex` → `ex`
    **Apply:** `Num.34.19` la: `fīlius:` → `fīlius;`

359. **34:20** (punct) colon between list items → ;
    **Apply:** `Num.34.20` la: `Ammīūdī:` → `Ammīūdī;`

360. **34:21** (punct) colon between list items → ;
    **Apply:** `Num.34.21` la: `Caselōnis:` → `Caselōnis;`

361. **34:22** (punct) colon between list items → ;
    **Apply:** `Num.34.22` la: `fīlius:` → `fīlius;`

362. **34:23** (punct) colon between list items → ; (inner heading colon kept)
    **Apply:** `Num.34.23` la: `Ēphōdī:` → `Ēphōdī;`

363. **34:24** (punct) colon between list items → ;
    **Apply:** `Num.34.24` la: `Sephthānis:` → `Sephthānis;`

364. **34:25** (punct) colon between list items → ;
    **Apply:** `Num.34.25` la: `Pharnacī:` → `Pharnacī;`

365. **34:26** (punct) colon between list items → ;
    **Apply:** `Num.34.26` la: `Azānis:` → `Azānis;`

366. **34:27** (punct) colon between list items → ;
    **Apply:** `Num.34.27` la: `Salōmis:` → `Salōmis;`

367. **35:6** (para,punct) para: the forty-eight cities (NRSVue 35:6), speech reopens “; ; before relative quō → comma; colon before et prætereā → ;
    **Apply:** `Num.35.6` la: `\v 6 Ac` → `\p \v 6 “Ac`
    **Apply:** `Num.35.6` la: `perfugiī;` → `perfugiī,`
    **Apply:** `Num.35.6` la: `percussōrēs:` → `percussōrēs;`

368. **35:16** (punct) colon between protasis and apodosis → comma
    **Apply:** `Num.35.16` la: `fuerit:` → `fuerit,`

369. **35:17** (punct) colon between protasis and apodosis → comma
    **Apply:** `Num.35.17` la: `fuerit:` → `fuerit,`

370. **35:18** (punct) colon between protasis and apodosis → comma
    **Apply:** `Num.35.18` la: `fuerit:` → `fuerit,`

371. **35:23** (punct) ; before the cum clause → comma; colon before the apodosis tum … jūdicātō → comma
    **Apply:** `Num.35.23` la: `fuerit;` → `fuerit,`
    **Apply:** `Num.35.23` la: `māchinārētur:` → `māchinārētur,`

372. **35:27** (punct) colon between protasis and apodosis → comma
    **Apply:** `Num.35.27` la: `occīderit:` → `occīderit,`

373. **35:30** (punct) verse-final colon before neque … accipitōte (new prohibition) → ;
    **Apply:** `Num.35.30` la: `audītor:` → `audītor;`

374. **36:2** (punct) colon before prætereā (new clause, no explanation) → ;
    **Apply:** `Num.36.2` la: `darēs:` → `darēs;`

375. **36:3** (punct) no commas round comparative quam (aliīs … quam); verse-final colon before cumque … → ;
    **Apply:** `Num.36.3` la: `Isrāēlītīs,` → `Isrāēlītīs`
    **Apply:** `Num.36.3` la: `tribūlibus,` → `tribūlibus`
    **Apply:** `Num.36.3` la: `dētrahētur:` → `dētrahētur;`

376. **36:4** (punct) participle phrase dētracta … patrimōniō closed by a comma
    **Apply:** `Num.36.4` la: `patrimōniō` → `patrimōniō,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

377. **1:44** (para) para: NRSVue 1:44, the grand total after the twelve counts
    **Apply:** `Num.1.44` la: `\v 44` → `\p \v 44`

378. **2:34** (para) para: NRSVue 2:34, the closing compliance (as 1:54)
    **Apply:** `Num.2.34` la: `\v 34` → `\p \v 34`

379. **3:44** (para) para: NRSVue 3:44, a new command (the exchange of Levites for firstborn)
    **Apply:** `Num.3.44` la: `\v 44` → `\p \v 44`

380. **4:38-41** (para) para: NRSVue 4:38, the Gershonite count (packet span ran on to 4:49; text/NUM.usfm has 38-41 as its own line, copied from there)
    **Apply:** `Num.4.38-41` la: `\v 38-41` → `\p \v 38-41`

381. **4:42** (para) para: NRSVue 4:42, the Merarite count
    **Apply:** `Num.4.42` la: `\v 42-44` → `\p \v 42-44`

382. **4:46** (para) para: NRSVue 4:46, the Levites' total
    **Apply:** `Num.4.46` la: `\v 46` → `\p \v 46`

383. **5:29** (para) NRSVue paragraph at 29 (summary of the law), speech reopened
    **Apply:** `Num.5.29` la: `\v 29 Hæc` → `\p \v 29 “Hæc`

384. **6:21** (para) 1738 ¶ and NRSVue paragraph at 21 (closing summary), speech reopened
    **Apply:** `Num.6.21` la: `\v 21 Hæc` → `\p \v 21 “Hæc`

385. **7:10** (para) NRSVue paragraph at 10 (dedication offerings)
    **Apply:** `Num.7.10` la: `\v 10` → `\p \v 10`

386. **10:21** (para) 1738 ¶ and NRSVue both begin a paragraph here
    **Apply:** `Num.10.21` la: `\v 21` → `\p \v 21`

387. **11:23** (para) change of speaker
    **Apply:** `Num.11.23` la: `\v 23` → `\p \v 23`

388. **11:29** (para) change of speaker (Moses answers Joshua)
    **Apply:** `Num.11.29` la: `\v 29` → `\p \v 29`

389. **12:13** (para) 1738 ¶; change of speaker
    **Apply:** `Num.12.13` la: `\v 13` → `\p \v 13`

390. **12:14** (para) change of speaker
    **Apply:** `Num.12.14` la: `\v 14` → `\p \v 14`

391. **13:17** (para) new paragraph: the list ends, the sending resumes (NRSVue 17)
    **Apply:** `Num.13.17` la: `\v 17` → `\p \v 17`

392. **13:24** (para) the naming belongs to 23's scene; break moved to 25 (NRSVue 25)
    **Apply:** `Num.13.24` la: `\p \v 24` → `\v 24`

393. **13:25** (para) new paragraph: forty days later, the report (NRSVue 25)
    **Apply:** `Num.13.25` la: `\v 25` → `\p \v 25`

394. **14:5** (para) new paragraph: Moses and Aaron's response, then Joshua and Caleb (NRSVue 5)
    **Apply:** `Num.14.5` la: `\v 5` → `\p \v 5`

395. **16:15** (para) Moses's reply to their refusal (NRSVue 15)
    **Apply:** `Num.16.15` la: `\v 15` → `\p \v 15`

396. **16:22** (para) change of speaker: Moses and Aaron answer the Lord
    **Apply:** `Num.16.22` la: `\v 22` → `\p \v 22`

397. **16:31** (para) the earth opens: new scene (NRSVue 31)
    **Apply:** `Num.16.31` la: `\v 31` → `\p \v 31`

398. **16:42** (para) break moved to 41
    **Apply:** `Num.16.42` la: `\p \v 42` → `\v 42`

399. **20:23** (para) new paragraph: Aaron's death (1738 ¶; NRSVue's 22 lies inside Castellio's sentence 21–22)
    **Apply:** `Num.20.23` la: `\v 23` → `\p \v 23`

400. **22:12** (para) change of speaker (Balaam → God)
    **Apply:** `Num.22.12` la: `\v 12` → `\p \v 12`

401. **22:34** (para) change of speaker
    **Apply:** `Num.22.34` la: `\v 34` → `\p \v 34`

402. **22:35** (para) change of speaker
    **Apply:** `Num.22.35` la: `\v 35` → `\p \v 35`

403. **22:41** (para) new day; NRSVue ¶
    **Apply:** `Num.22.41` la: `\v 41` → `\p \v 41`

404. **23:11** (para) change of speaker after the oracle: \m → \p (NRSVue ¶)
    **Apply:** `Num.23.11` la: `\m \v 11` → `\p \v 11`

405. **23:13** (para) change of speaker; NRSVue ¶
    **Apply:** `Num.23.13` la: `\v 13` → `\p \v 13`

406. **23:26** (para) change of speaker
    **Apply:** `Num.23.26` la: `\v 26` → `\p \v 26`

407. **23:27** (para) change of speaker; NRSVue ¶
    **Apply:** `Num.23.27` la: `\v 27` → `\p \v 27`

408. **24:12** (para) change of speaker
    **Apply:** `Num.24.12` la: `\v 12` → `\p \v 12`

409. **26:51** (para) the grand total turns from Naphtali's clans; NRSVue breaks here
    **Apply:** `Num.26.51` la: `\v 51` → `\p \v 51`

410. **27:15** (para) change of speaker: Moses answers the Lord's speech
    **Apply:** `Num.27.15` la: `\v 15` → `\p \v 15`

411. **31:42** (para) the people's half: NRSVue breaks
    **Apply:** `Num.31.42` la: `\v 42` → `\p \v 42`

412. **33:5** (para) para: the stations begin after the preamble (NRSVue 33:5)
    **Apply:** `Num.33.5` la: `\v 5` → `\p \v 5`

413. **34:7** (para) para: northern boundary (NRSVue 34:7), speech reopens “; septentriōnālis kept: 1573 prints it too (MDZ search: In ſeptentrionalis autem termino), Castellio's own (Claude)
    **Apply:** `Num.34.7` la: `\v 7 In` → `\p \v 7 “In`

414. **34:10** (para) para: eastern boundary (NRSVue 34:10), speech reopens “
    **Apply:** `Num.34.10` la: `\v 10 In` → `\p \v 10 “In`

415. **35:22** (para) para: the unintentional case (NRSVue 35:22), speech reopens “
    **Apply:** `Num.35.22` la: `\v 22 Sīn` → `\p \v 22 “Sīn`

## Edge cases, for Nathan

**Decision:** accept all except 459, as Claude recommended (Nathan, 2026-12-12: "Accept them")

*Claude's recommendation (2026-12-12):* accept all except 459. Items 1–415 were applied under the standing order.
- **Verse moves** (421–424, 431–432, 442–447, 449–450, 453–454, 467–468, 470–471): each checked word for word against the gold (SAME ORDER); none separates a speech from its *inquit*. At 35:32–33 Claude kept Castellio's `;` and a lower-case *nē*, so the clause reads as purpose or prohibition alike.
- **14:38** (435): the note *Hebraicē חָיוּ, ‘vīxērunt’*. 1573 also prints *erant ex illis*, so the reading is Castellio's own; the Hebrew's point (only Joshua and Caleb survived) is lost without the note.
- **459, 28:24**: keep the brackets. With commas, *cujus* would seem to refer to *diērum*; the brackets show it refers to the offering.
- **Paragraphs** on 1738's ¶ alone (420, 441, 451, 462, 463) or on the NRSVue alone (428–430, 434, 436, 440, 455, 460, 466, 469): accepted as in Leviticus.
- **Punctuation** (418, 419, 426, 427, 437, 439, 448, 452, 456–458, 461, 464, 465): each follows `docs/style-rules.md`; 437 (16:14) makes Castellio's ironic *quam præclārē* an exclamation, as the NRSVue's irony reads.

Checked and left: 34:7 *septentriōnālis* (1738 and 1573 both print it: Castellio's own); the colon in *Cui Mōsēs: “…,” inquit* (11:21, 11:23, 11:29, 12:13, 14:13, 16:28) kept, as in the books already audited.

416. **1:20** (para,punct) para: NRSVue 1:20, the tribal counts begin; edge: verse-final colon → . since 1:21 resumes with Rūbēnis, inquam
    **Apply:** `Num.1.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Num.1.20` la: `possent:` → `possent.`

417. **2:17** (para,quote) para: NRSVue 2:17, the tabernacle's place in the march; edge: one-verse paragraph; speech reopens with “; brackets kept (aside the sentence can lose)
    **Apply:** `Num.2.17` la: `\v 17 Tum` → `\p \v 17 “Tum`

418. **3:13** (punct) first colon kept (explanation); edge: pecorum: mea erunt: → ; and the refrain Jōva sum its own sentence
    **Apply:** `Num.3.13` la: `pecorum:` → `pecorum;`
    **Apply:** `Num.3.13` la: `erunt:` → `erunt.`

419. **3:18** (punct) edge: detached apposition totidem gentīlitātum auctōrēs marked off both sides
    **Apply:** `Num.3.18` la: `fīliī` → `fīliī,`

420. **4:15** (para,quote,punct) para edge: 1738 ¶ here, the Kohathites now carry (NRSVue breaks at 4:5 and 4:16 instead); speech reopens with “; colon closing the ubi clause → ,
    **Apply:** `Num.4.15` la: `\v 15 Ubi` → `\p \v 15 “Ubi`
    **Apply:** `Num.4.15` la: `profectiōnem:` → `profectiōnem,`

421. **5:16** (para,slip) NRSVue paragraph at 16 (priest's ritual), speech reopened; H 5:17 begins with the holy water in the earthen vessel: that clause moved to v17, no word changed (1738 numbers it in 16)
    **Apply:** `Num.5.16` la: `\v 16 Id` → `\p \v 16 “Id`
    **Apply:** `Num.5.16` la: `pōnitō, aquamque sacram in vāse fictilī sūmitō.` → `pōnitō,`

422. **5:17** (slip) clause moved from v16 to match H 5:17 (KJV boundary); words and order unchanged
    **Apply:** `Num.5.17` la: `17` → `17 aquamque sacram in vāse fictilī sūmitō.`

423. **8:20** (slip) H 8:21 begins with the Levites purifying themselves and washing their clothes: those words moved to v21, none changed
    **Apply:** `Num.8.20` la: `præcēperat; expiātīque sunt Lēvītæ, et vestīmenta lāvērunt;` → `præcēperat;`

424. **8:21** (slip) words moved from v20 to match H 8:21 (KJV boundary)
    **Apply:** `Num.8.21` la: `21` → `21 expiātīque sunt Lēvītæ, et vestīmenta lāvērunt;`

425. **10:30** (para,punct) punct high: ; → , after the cum clause. Para edge: Hobab's reported refusal and Moses' direct reply (change of speaker); the sentence begins at the verse
    **Apply:** `Num.10.30` la: `\v 30` → `\p \v 30`
    **Apply:** `Num.10.30` la: `repetītūrum;` → `repetītūrum,`

426. **11:12** (punct) flags: capital after ? (numquid is no alternative particle); ? → , before the ut clause that depends on the second question (edge)
    **Apply:** `Num.11.12` la: `numquid peperī?` → `Numquid peperī,`

427. **11:13** (punct) flag: ? → , the relative quī clause continues the one question (H: one question with kî clause) (edge)
    **Apply:** `Num.11.13` la: `dem?` → `dem,`

428. **11:24** (para,punct) punct high: colon → ;. Para edge: new scene after the exchange (Latin turn, NRSVue); 1738 has none
    **Apply:** `Num.11.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Num.11.24` la: `renūntiāvit:` → `renūntiāvit;`

429. **11:26** (para,punct) punct high: colon → ; ; ; → , after the cum clause; participle phrase marked off. Para edge: new episode (Eldad and Medad; NRSVue), 1738 none
    **Apply:** `Num.11.26` la: `\v 26` → `\p \v 26`
    **Apply:** `Num.11.26` la: `erat:` → `erat;`
    **Apply:** `Num.11.26` la: `concessissent;` → `concessissent,`
    **Apply:** `Num.11.26` la: `ipsī` → `ipsī,`
    **Apply:** `Num.11.26` la: `adflātī` → `adflātī,`

430. **11:27** (para,punct) punct high: no comma after Quod, object inside the cum clause; verse-final colon → , before main clause respondit. Para edge: new speaker (Joshua) introduced by this sentence
    **Apply:** `Num.11.27` la: `\v 27 Quod,` → `\p \v 27 Quod`
    **Apply:** `Num.11.27` la: `vāticinārī:` → `vāticinārī,`

431. **12:9** (slip) verse boundary: et nūbēs ā tabernāculō discessit is H 12:10a (KJV 12:10); move to 12:10, no word or order changed
    **Apply:** `Num.12.9` la: `abiit, et nūbēs ā tabernāculō discessit.` → `abiit.`

432. **12:10** (slip,para,punct) takes the clause from 12:9 (H 12:10); paragraph at the turn (NRSVue 12:10; Aaron speaks); colon → , after the cum clause
    **Apply:** `Num.12.10` la: `\v 10 Et` → `\p \v 10 Et nūbēs ā tabernāculō discessit, et`
    **Apply:** `Num.12.10` la: `animadvertisset:` → `animadvertisset,`

433. **13:30** (para,punct) para edge: Caleb's answer to the spies (NRSVue 30), reported speech; colon before enim → ;
    **Apply:** `Num.13.30` la: `\v 30` → `\p \v 30`
    **Apply:** `Num.13.30` la: `invāderent:` → `invāderent;`

434. **14:10** (para,punct) para edge: NRSVue breaks inside 10 at the glory, Castellio's one sentence, so at 10; colon after the cum clause → ,
    **Apply:** `Num.14.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Num.14.10` la: `dīceret:` → `dīceret,`

435. **14:38** (note) R: the Hebrew says they lived (survived) of those men; the Latin says only they were among the spies; the story's point (printed erant)
    **Apply:** `Num.14.38` la: `erant ex` → `erant\f + \fr 14:38 \ft Hebraicē חָיוּ, ‘vīxērunt’.\f* ex`

436. **15:11** (para,punct) para edge: the general rule after the cases, as NRSVue groups the laws (11); 1738's ¶ is at 8 instead; aut list of single words, no commas
    **Apply:** `Num.15.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Num.15.11` la: `būbus,` → `būbus`
    **Apply:** `Num.15.11` la: `arietibus,` → `arietibus`
    **Apply:** `Num.15.11` la: `agnīs,` → `agnīs`

437. **16:14** (punct) edge: quam = how (ironic) → !, and the -que member joined to it; capitals after ? (flags)
    **Apply:** `Num.16.14` la: `ēdūxisse?` → `ēdūxisse`
    **Apply:** `Num.16.14` la: `immīsisse? oculōsne` → `immīsisse! Oculōsne`
    **Apply:** `Num.16.14` la: `sē` → `Sē`

438. **17:12** (para,punct) new paragraph: the people's complaint (NRSVue 12); verse-final colon → ; (the reported complaint runs on into 13)
    **Apply:** `Num.17.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Num.17.12` la: `perīre:` → `perīre;`

439. **17:13** (punct) colon before ergōne (consequence, no speech) → ;; Castellio's ? on the reported rhetorical question kept: query
    **Apply:** `Num.17.13` la: `ēmorī:` → `ēmorī;`

440. **20:18** (para) new paragraph: Edom's refusal after the embassy's speech (NRSVue 18); reported reply, so arguable
    **Apply:** `Num.20.18` la: `\v 18` → `\p \v 18`

441. **20:27** (para,punct) new paragraph: the narrative resumes after the speech (1738 ¶; NRSVue none), the para is the edge; colon → ;
    **Apply:** `Num.20.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Num.20.27` la: `fēcit:` → `fēcit;`

442. **21:13** (slip) boundary: 'Est enim Arnōn … dīvidēns' is H 21:13b (for Arnon is the border of Moab), moved from v14
    **Apply:** `Num.21.13` la: `fīnibus.` → `fīnibus. Est enim Arnōn Mōabītārum terminus, eōs ab Amorræīs dīvidēns.`

443. **21:14** (slip) boundary: H 21:14 = 'therefore it is said … Waheb in Suphah and the wadis of the Arnon'; the poem's first two lines moved here from v15
    **Apply:** `Num.21.14` la: `Est enim Arnōn Mōabītārum terminus, eōs ab Amorræīs dīvidēns. Proptereā` → `Proptereā`
    **Apply:** `Num.21.14` la: `dīcitur:` → `dīcitur: \q1 “Rēs gestās in marī rubrō, \q2 et ad flūmina Arnōnis,`

444. **21:15** (slip) boundary: v15 = H 21:15 (the slope of the wadis toward Ar, border of Moab); 'Inde vēnērunt ad puteum' to v16
    **Apply:** `Num.21.15` la: `“Rēs gestās in marī rubrō, \q2 et ad flūmina Arnōnis, \q1 et` → `et`
    **Apply:** `Num.21.15` la: `vergit.” \m Inde vēnērunt ad puteum.` → `vergit.”`

445. **21:16** (slip,punct) boundary: H 21:16 begins 'from there to Beer', moved from v15; colon before enim → ;
    **Apply:** `Num.21.16` la: `\v 16` → `\m \v 16 Inde vēnērunt ad puteum.`
    **Apply:** `Num.21.16` la: `congregāret:` → `congregāret;`

446. **21:18** (slip) boundary: H 21:18 ends 'and from the wilderness to Mattanah'; moved from v19
    **Apply:** `Num.21.18` la: `scēptrīs.”` → `scēptrīs.” \m Ex dēsertīs autem in Mattānam;`

447. **21:19** (slip) boundary: v19 = H 21:19 (Mattanah → Nahaliel → Bamoth); first clause to v18
    **Apply:** `Num.21.19` la: `\m \v 19 Ex dēsertīs autem in Mattānam; ex` → `\v 19 ex`

448. **22:4** (punct) no comma before comparative quam; inquam marked off; colon before the resumed main clause → ; (edge: the long period of 22:2–6, could stay :)
    **Apply:** `Num.22.4` la: `attondēret,` → `attondēret`
    **Apply:** `Num.22.4` la: `grāmina: is inquam` → `grāmina; is, inquam,`

449. **22:23** (slip,punct) boundary: H 22:23 ends with Balaam striking the donkey to turn her back; 'Cumque … redigeret' moved from v24 (word order kept); participle phrase marked off; ; between the two cum clauses → ,
    **Apply:** `Num.22.23` la: `asina` → `asina,`
    **Apply:** `Num.22.23` la: `est.` → `est. Cumque eam Balaamus cæderet, ut in viam redigeret,`

450. **22:24** (slip,punct) boundary as 22:23; verse-final colon after the cum clause → ,
    **Apply:** `Num.22.24` la: `24 Cumque eam Balaamus cæderet, ut in viam redigeret;` → `24`
    **Apply:** `Num.22.24` la: `obstāret:` → `obstāret,`

451. **23:15** (para) 1738 ¶; second round of sacrifice (edge: NRSVue has no break here, reported speech)
    **Apply:** `Num.23.15` la: `\v 15` → `\p \v 15`

452. **23:23** (punct) colons: parallel clauses → ;, then a new statement → . (edge: could stay ; throughout)
    **Apply:** `Num.23.23` la: `dīvīnātiō:` → `dīvīnātiō;`
    **Apply:** `Num.23.23` la: `hariolātiō:` → `hariolātiō.`
    **Apply:** `Num.23.23` la: `suō` → `Suō`

453. **24:3** (slip) boundary: H 24:4 begins 'oracle of one who hears the words of God'; that line moved to v4 (as at 24:15–16)
    **Apply:** `Num.24.3` la: `oculīs, \q1 dīcit dīvīnōrum verbōrum audītor,` → `oculīs,`

454. **24:4** (slip) boundary as 24:3
    **Apply:** `Num.24.4` la: `\q2 \v 4` → `\q1 \v 4 dīcit dīvīnōrum verbōrum audītor, \q2`

455. **24:23** (para) new oracle: \m → \p, as 24:20–21 (NRSVue new block; edge: 1738 has no ¶)
    **Apply:** `Num.24.23` la: `\m \v 23` → `\p \v 23`

456. **25:3** (punct) no comma between subject Jōva and its verb jussit (25:4); edge: participle īrātus left unmarked
    **Apply:** `Num.25.3` la: `Jōva,` → `Jōva`

457. **26:5** (punct) colon before the list (not comma between verb and subject); apposition marked off; list items with commas of their own take ; (with 26:6)
    **Apply:** `Num.26.5` la: `fuērunt, Henōchus` → `fuērunt: Henōchus,`
    **Apply:** `Num.26.5` la: `Henōchiōrum,` → `Henōchiōrum;`
    **Apply:** `Num.26.5` la: `Phallujōrum,` → `Phallujōrum;`

458. **26:6** (punct) list continued from 26:5 in its form (name, clan; …); edge: could stay as is if 26:5 is left
    **Apply:** `Num.26.6` la: `Hesrōn Hesrōniōrum, Carmis` → `Hesrōn, Hesrōniōrum; Carmis,`

459. **28:24** (punct) paren flag: a relative clause takes commas, not brackets; edge: the brackets keep cujus off diērum
    **Apply:** `Num.28.24` la: `diērum (cujus` → `diērum, cujus`
    **Apply:** `Num.28.24` la: `dēlectētur)` → `dēlectētur,`

460. **31:32** (para) the tally of the booty begins; NRSVue breaks; edge: leaves 31:31 a one-sentence paragraph (1738 ¶ there)
    **Apply:** `Num.31.32` la: `\v 32` → `\p \v 32`

461. **32:17** (punct) paren flag: an ablative absolute aside, so the brackets stay; the comma moves after them to mark off the participle phrase nōn prius … reditūrī (32:18); edge: whether to keep brackets at all
    **Apply:** `Num.32.17` la: `perdūxerimus,` → `perdūxerimus`
    **Apply:** `Num.32.17` la: `incolīs)` → `incolīs),`

462. **33:8** (para,punct) para: 1738 ¶, the sea crossing (NRSVue none); colon before connecting per quam → ;
    **Apply:** `Num.33.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Num.33.8` la: `Ēthāmum:` → `Ēthāmum;`

463. **33:10** (para) para: 1738 ¶ (NRSVue none)
    **Apply:** `Num.33.10` la: `\v 10` → `\p \v 10`

464. **33:55** (punct) verse-final colon before futūrumque (parallel acc.+inf. member with commas of its own) → ; (comma also possible)
    **Apply:** `Num.33.55` la: `cōnsēderint:` → `cōnsēderint;`

465. **35:11** (punct) colon after the cum clause before the main verb → comma (high); verse-final colon before connecting quibus oppidīs ūtāminī → ; (edge)
    **Apply:** `Num.35.11` la: `cōnstrūxeritis:` → `cōnstrūxeritis,`
    **Apply:** `Num.35.11` la: `cōnfugiant:` → `cōnfugiant;`

466. **35:13** (para,punct) para: the six cities (NRSVue 35:13), speech reopens “ (edge); colon before relative quārum → comma
    **Apply:** `Num.35.13` la: `\v 13 Atque` → `\p \v 13 “Atque`
    **Apply:** `Num.35.13` la: `suntō:` → `suntō,`

467. **35:20** (slip,punct) boundary: aut eum hostīliter manū percusserit … is H 35:21 (KJV 21 'Or in enmity smite him'); moved to v21, no word changed
    **Apply:** `Num.35.20` la: `fuerit; aut eum hostīliter manū percusserit, atque ille mortuus fuerit: morte plectātur percussor:` → `fuerit;`

468. **35:21** (slip,punct) boundary: receives the clause from v20 (H 35:21); colon before apodosis → comma; colon before homicīda est → ;
    **Apply:** `Num.35.21` la: `21` → `21 aut eum hostīliter manū percusserit, atque ille mortuus fuerit, morte plectātur percussor;`

469. **35:29** (para) para: the closing statute (NRSVue 35:29), speech reopens “
    **Apply:** `Num.35.29` la: `\v 29 Atque` → `\p \v 29 “Atque`

470. **35:32** (slip,punct) boundary: nē terram … impiētis is H 35:33's first clause (KJV 33 'So ye shall not pollute the land'); moved; Castellio's ; and lower-case nē kept (purpose or prohibition, his one sentence either way; Claude)
    **Apply:** `Num.35.32` la: `pontificem; nē terram, in quā eritis, impiētis.` → `pontificem;`

471. **35:33** (slip,punct) boundary: receives nē … impiētis from v32 (lower case: the sentence runs on from 32); colon before neque → ;
    **Apply:** `Num.35.33` la: `33` → `33 nē terram, in quā eritis, impiētis.`
    **Apply:** `Num.35.33` la: `terra:` → `terra;`
