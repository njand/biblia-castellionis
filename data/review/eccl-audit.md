# Eccl: the final audit's changes

Built by `python -m pipeline audit Eccl --proposals` from the readers' verses (`data/review/audit/Eccl/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:2** (punct) 2.2 comma, not colon, after the inquit phrase inside the speech
    **Apply:** `Eccl.1.2` la: `cōntiōnātor:` → `cōntiōnātor,`

2. **1:5** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Eccl.1.5` la: `est:` → `est;`

3. **1:7** (punct) 2.2 colon → ;
    **Apply:** `Eccl.1.7` la: `mare:` → `mare;`

4. **1:9** (punct) 2.2 colon → ;
    **Apply:** `Eccl.1.9` la: `est:` → `est;`

5. **1:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.1.14` la: `dēprehendī,` → `dēprehendī`

6. **1:16** (punct) 2.4 no comma before the accusative and infinitive, none before comparative quam; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Eccl.1.16` la: `meō,` → `meō`
    **Apply:** `Eccl.1.16` la: `sapientiam,` → `sapientiam`
    **Apply:** `Eccl.1.16` la: `cognitiōnem:` → `cognitiōnem;`

7. **1:17** (punct) 2.4 no comma in a short tum … tum list (4B); none before the accusative and infinitive
    **Apply:** `Eccl.1.17` la: `sapientiæ,` → `sapientiæ`
    **Apply:** `Eccl.1.17` la: `intellēxī,` → `intellēxī`

8. **1:18** (punct) 2.2 colon → ;
    **Apply:** `Eccl.1.18` la: `tædium:` → `tædium;`

9. **2:1** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Eccl.2.1` la: `dēprehendēbam,` → `dēprehendēbam`
    **Apply:** `Eccl.2.1` la: `esse:` → `esse;`

10. **2:2** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Eccl.2.2` la: `appellābam,` → `appellābam`

11. **2:7** (punct) 2.4 no comma in a short tum … tum list (4B); none before comparative quam without its own verb
    **Apply:** `Eccl.2.7` la: `majōrum,` → `majōrum`
    **Apply:** `Eccl.2.7` la: `cōpiam,` → `cōpiam`

12. **2:9** (punct) 2.4 no comma before comparative quam without its own verb
    **Apply:** `Eccl.2.9` la: `habērem,` → `habērem`

13. **2:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.2.11` la: `inveniēbam,` → `inveniēbam`

14. **2:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.2.13` la: `animadvertī,` → `animadvertī`

15. **2:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.2.14` la: `ego,` → `ego`

16. **2:21** (punct) 2.3 colon before a dependent (relative) clause → comma
    **Apply:** `Eccl.2.21` la: `est:` → `est,`

17. **2:23** (punct) 2.5 capital after ? (new sentence; cf. 5:16 Id quod); 2.4 no comma before -que joining two predicates of one verb
    **Apply:** `Eccl.2.23` la: `labōriōsum,` → `labōriōsum`
    **Apply:** `Eccl.2.23` la: `id quod` → `Id quod`

18. **2:26** (punct) 2.4 no comma before -que in a series or joining words that share a verb (twice); 2.2 colon → ; (contrast, autem)
    **Apply:** `Eccl.2.26` la: `scientiam,` → `scientiam`
    **Apply:** `Eccl.2.26` la: `largiātur:` → `largiātur;`
    **Apply:** `Eccl.2.26` la: `est,` → `est`

19. **3:9** (punct) 2.4 relative clause marked off
    **Apply:** `Eccl.3.9` la: `eō` → `eō,`

20. **3:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.3.12` la: `Sciō,` → `Sciō`

21. **3:13** (punct) 2.4 no comma after the conjunction before the nested quod clause
    **Apply:** `Eccl.3.13` la: `quidem,` → `quidem`

22. **3:14** (punct) 2.4 no comma before aut joining phrases that share one verb; 2.2 colon → ; (autem)
    **Apply:** `Eccl.3.14` la: `addendum,` → `addendum`
    **Apply:** `Eccl.3.14` la: `esse:` → `esse;`

23. **3:15** (punct) 2.2 colon → ;
    **Apply:** `Eccl.3.15` la: `est:` → `est;`

24. **3:16** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.3.16` la: `sōle,` → `sōle`

25. **3:17** (punct) 2.4 no comma before the accusative and infinitive; 2.2 ; before nam
    **Apply:** `Eccl.3.17` la: `mē,` → `mē`
    **Apply:** `Eccl.3.17` la: `jūdicātūrum:` → `jūdicātūrum;`

26. **3:19** (punct) 2.2 the first colon explains condiciō and stays; the second → ;
    **Apply:** `Eccl.3.19` la: `ille:` → `ille;`

27. **3:20** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Eccl.3.20` la: `petit:` → `petit;`

28. **3:22** (punct) 2.4 no comma before the accusative and infinitive; 2.2 ; before nam, not ,
    **Apply:** `Eccl.3.22` la: `videō,` → `videō`
    **Apply:** `Eccl.3.22` la: `operibus,` → `operibus;`

29. **4:4** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.4.4` la: `item,` → `item`

30. **4:6** (punct) 2.4 no comma before comparative quam without its own verb
    **Apply:** `Eccl.4.6` la: `quiētē,` → `quiētē`

31. **4:8** (punct) 2.5 capital after ? (new sentence, as 5:16 Id quod); 2.4 no comma before et joining two predicates of one verb
    **Apply:** `Eccl.4.8` la: `id quod` → `Id quod`
    **Apply:** `Eccl.4.8` la: `est,` → `est`

32. **4:11** (punct) 2.2 colon → ; (contrast, at)
    **Apply:** `Eccl.4.11` la: `concalēscunt:` → `concalēscunt;`

33. **4:16** (punct) 2.4 no comma in a short et … et pair (4B), none before -que joining words that share a verb; 2.3 ; before the new main clause adeō hoc
    **Apply:** `Eccl.4.16` la: `anteīrent,` → `anteīrent`
    **Apply:** `Eccl.4.16` la: `gāvīsūrī,` → `gāvīsūrī;`
    **Apply:** `Eccl.4.16` la: `est,` → `est`

34. **5:2** (punct) 2.2 ; before nam; colon → ; before quāpropter
    **Apply:** `Eccl.5.2` la: `Deum:` → `Deum;`
    **Apply:** `Eccl.5.2` la: `terrīs:` → `terrīs;`

35. **5:4** (punct) 2.2 ; before nam; colon → ;
    **Apply:** `Eccl.5.4` la: `solvās:` → `solvās;`
    **Apply:** `Eccl.5.4` la: `sunt:` → `sunt;`

36. **5:6** (punct) 2.2 colon → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.5.6` la: `noxiam:` → `noxiam;`
    **Apply:** `Eccl.5.6` la: `dīxeris,` → `dīxeris`

37. **5:7** (punct) 2.2 colon → ;
    **Apply:** `Eccl.5.7` la: `vāna:` → `vāna;`

38. **5:8** (punct) 2.4 no comma before et joining two accusatives and infinitives of one verb; 2.2 ; before nam
    **Apply:** `Eccl.5.8` la: `fierī,` → `fierī`
    **Apply:** `Eccl.5.8` la: `licentiam:` → `licentiam;`

39. **5:10** (punct) 2.2 colon → ;
    **Apply:** `Eccl.5.10` la: `est:` → `est;`

40. **5:11** (punct) 2.4 no comma before quam (aliud … quam) without its own verb
    **Apply:** `Eccl.5.11` la: `dominus,` → `dominus`

41. **5:12** (punct) 2.2 colon → ; (contrast, at)
    **Apply:** `Eccl.5.12` la: `comēderit:` → `comēderit;`

42. **5:15** (punct) 2.2 colon → ;
    **Apply:** `Eccl.5.15` la: `vēnerat:` → `vēnerat;`

43. **5:18** (punct) 2.2 ; before nam
    **Apply:** `Eccl.5.18` la: `dōnātīs:` → `dōnātīs;`

44. **6:2** (punct) 2.4 no comma before et joining two predicates of one verb
    **Apply:** `Eccl.6.2` la: `est,` → `est`

45. **6:3** (punct) 2.4 no comma before the accusative and infinitive, none before comparative quam without its own verb
    **Apply:** `Eccl.6.3` la: `dīcō,` → `dīcō`
    **Apply:** `Eccl.6.3` la: `esse,` → `esse`

46. **6:4** (punct) 2.4 the relative clause (running into 6:5) marked off
    **Apply:** `Eccl.6.4` la: `hic` → `hic,`

47. **6:5** (punct) 2.4 no comma before comparative quam without its own verb
    **Apply:** `Eccl.6.5` la: `est,` → `est`

48. **6:8** (punct) 2.5 capital after ? (a second question, not an alternative)
    **Apply:** `Eccl.6.8` la: `quid modestus,` → `Quid modestus,`

49. **6:9** (punct) 2.4 no comma before comparative quam without its own verb, none before et joining two predicates of one verb
    **Apply:** `Eccl.6.9` la: `aspectiō,` → `aspectiō`
    **Apply:** `Eccl.6.9` la: `est,` → `est`

50. **6:10** (punct) 2.4 no comma after the conjunction or round the accusative-and-infinitive subject
    **Apply:** `Eccl.6.10` la: `et,` → `et`
    **Apply:** `Eccl.6.10` la: `hominem,` → `hominem`

51. **7:1** (punct) 2.4 no comma before comparative quam without its own verb (twice)
    **Apply:** `Eccl.7.1` la: `nōmen,` → `nōmen`
    **Apply:** `Eccl.7.1` la: `mortis,` → `mortis`

52. **7:2** (punct) 2.4 no comma before comparative quam without its own verb (the colon explains and stays)
    **Apply:** `Eccl.7.2` la: `domum,` → `domum`

53. **7:3** (punct) 2.2 ; before nam
    **Apply:** `Eccl.7.3` la: `rīsuī:` → `rīsuī;`

54. **7:8** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Eccl.7.8` la: `prīncipiō:` → `prīncipiō;`

55. **7:9** (punct) 2.2 ; before nam
    **Apply:** `Eccl.7.9` la: `inrītābilī:` → `inrītābilī;`

56. **7:10** (punct) 2.2 ; before nam
    **Apply:** `Eccl.7.10` la: `præsentibus:` → `præsentibus;`

57. **7:11** (punct) 2.4 no comma before comparative quam without its own verb
    **Apply:** `Eccl.7.11` la: `sapientia,` → `sapientia`

58. **7:13** (punct) 2.4 no comma after the conjunction before the nested quod clause
    **Apply:** `Eccl.7.13` la: `ut,` → `ut`

59. **7:14** (punct) 2.2 ; before sīquidem (a reason, as nam)
    **Apply:** `Eccl.7.14` la: `spectēs:` → `spectēs;`

60. **7:15** (punct) 2.2 first colon announces the two cases and stays; second → ;
    **Apply:** `Eccl.7.15` la: `innocentiā:` → `innocentiā;`

61. **7:18** (punct) 2.2 ; before nam
    **Apply:** `Eccl.7.18` la: `dīmittās:` → `dīmittās;`

62. **7:19** (punct) 2.4 no comma before comparative quam without a finite verb
    **Apply:** `Eccl.7.19` la: `sapientia,` → `sapientia`

63. **7:22** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.7.22` la: `sīs,` → `sīs`

64. **7:23** (punct) 2.2 colon → ; (contrast, sed)
    **Apply:** `Eccl.7.23` la: `adipīscī:` → `adipīscī;`

65. **7:26** (punct) 2.2 colon → ; (contrast, autem)
    **Apply:** `Eccl.7.26` la: `ēvādit:` → `ēvādit;`

66. **7:28** (punct) 2.2 colon → ; (contrast, sed)
    **Apply:** `Eccl.7.28` la: `invēnī:` → `invēnī;`

67. **8:1** (punct) 2.5 capital after ? (a second question, not an alternative)
    **Apply:** `Eccl.8.1` la: `et quis` → `Et quis`

68. **8:3** (punct) 2.2 ; before nam
    **Apply:** `Eccl.8.3` la: `perstātō:` → `perstātō;`

69. **8:5** (punct) 2.2 colon → ; ; verse-final colon before 8:6 nam → ;
    **Apply:** `Eccl.8.5` la: `malam:` → `malam;`
    **Apply:** `Eccl.8.5` la: `sapiēns:` → `sapiēns;`

70. **8:6** (punct) 2.3 colon before the dependent quoniam clause → comma
    **Apply:** `Eccl.8.6` la: `habet:` → `habet,`

71. **8:7** (punct) 2.2 ; before nam
    **Apply:** `Eccl.8.7` la: `ignōret:` → `ignōret;`

72. **8:12** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon → ; (contrast, autem in 8:13)
    **Apply:** `Eccl.8.12` la: `sciō,` → `sciō`
    **Apply:** `Eccl.8.12` la: `metuentibus:` → `metuentibus;`

73. **8:14** (punct) 2.2/2.3 colons → ; (list members with commas of their own; connective relative)
    **Apply:** `Eccl.8.14` la: `sontibus: rūrsumque` → `sontibus; rūrsumque`
    **Apply:** `Eccl.8.14` la: `īnsontibus:` → `īnsontibus;`

74. **8:16** (punct) 2.4 no comma before et joining two phrases of one verb
    **Apply:** `Eccl.8.16` la: `appulissem,` → `appulissem`

75. **8:17** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon → ;
    **Apply:** `Eccl.8.17` la: `animadvertī,` → `animadvertī`
    **Apply:** `Eccl.8.17` la: `inveniat:` → `inveniat;`

76. **9:5** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon → ; (contrast, at); verse-final colon → ;
    **Apply:** `Eccl.9.5` la: `vīvī,` → `vīvī`
    **Apply:** `Eccl.9.5` la: `esse:` → `esse;`
    **Apply:** `Eccl.9.5` la: `memoriā:` → `memoriā;`

77. **9:9** (punct) 2.3 colon before the repeated dependent quamdiū clause → comma
    **Apply:** `Eccl.9.9` la: `est:` → `est,`

78. **9:10** (punct) 2.2 ; before nam; 4B no commas in the short nec list
    **Apply:** `Eccl.9.10` la: `vīribus:` → `vīribus;`
    **Apply:** `Eccl.9.10` la: `opus,` → `opus`
    **Apply:** `Eccl.9.10` la: `ratiō,` → `ratiō`

79. **9:12** (punct) 2.2 colon → ; ; 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Eccl.9.12` la: `hominēs:` → `hominēs;`
    **Apply:** `Eccl.9.12` la: `rētī,` → `rētī`

80. **9:16** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Eccl.9.16` la: `ego,` → `ego`

81. **9:17** (punct) 2.4 no comma before comparative quam without its own verb
    **Apply:** `Eccl.9.17` la: `audiuntur,` → `audiuntur`

82. **10:4** (punct) 2.2 ; before nam; 2.4 no comma between the infinitive subject and its verb
    **Apply:** `Eccl.10.4` la: `dēseritō:` → `dēseritō;`
    **Apply:** `Eccl.10.4` la: `esse,` → `esse`

83. **10:6** (punct) 2.2 verse-final colon between the two parallel cases → ;
    **Apply:** `Eccl.10.6` la: `humiliter:` → `humiliter;`

84. **10:8** (punct) 2.2 colon → ;
    **Apply:** `Eccl.10.8` la: `cadet:` → `cadet;`

85. **10:9** (punct) 2.2 colon → ;
    **Apply:** `Eccl.10.9` la: `labōrat:` → `labōrat;`

86. **10:10** (punct) 2.4 no comma after the conjunction before the nested sī clause
    **Apply:** `Eccl.10.10` la: `Quemadmodum,` → `Quemadmodum`

87. **10:12** (punct) 2.2 colon → ; (contrast)
    **Apply:** `Eccl.10.12` la: `est:` → `est;`

88. **10:16** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Eccl.10.16` la: `rēgem,` → `rēgem`

89. **10:18** (punct) 2.2 colon → ;
    **Apply:** `Eccl.10.18` la: `contignātiō:` → `contignātiō;`

90. **10:20** (punct) 2.2 ; before nam
    **Apply:** `Eccl.10.20` la: `dētestātor:` → `dētestātor;`

91. **11:1** (punct) 2.2 ; before nam
    **Apply:** `Eccl.11.1` la: `hūmōrem:` → `hūmōrem;`

92. **11:2** (punct) 2.2 ; before the enim clause
    **Apply:** `Eccl.11.2` la: `hominibus:` → `hominibus;`

93. **11:4** (punct) 2.2 colon → ;
    **Apply:** `Eccl.11.4` la: `serit:` → `serit;`

94. **11:5** (punct) 2.4 the quōmodo clause closed by a comma before its correlative sīc; colon → ,
    **Apply:** `Eccl.11.5` la: `ossa:` → `ossa,`

95. **11:6** (punct) 2.2 ; before the enim clause; 2.4 no comma before an
    **Apply:** `Eccl.11.6` la: `manum,` → `manum;`
    **Apply:** `Eccl.11.6` la: `expediat,` → `expediat`

96. **11:7** (punct) 2.2 verse-final colon before 11:8 sed → ;
    **Apply:** `Eccl.11.7` la: `sōlem:` → `sōlem;`

97. **11:9** (punct) 2.2 colon → ; (contrast, sed); 2.4 no comma before the infinitive futūrum
    **Apply:** `Eccl.11.9` la: `indulgē:` → `indulgē;`
    **Apply:** `Eccl.11.9` la: `scītō,` → `scītō`

98. **11:10** (punct) 2.2 ; before nam
    **Apply:** `Eccl.11.10` la: `aufer:` → `aufer;`

99. **12:13** (punct) 2.2 ; before nam
    **Apply:** `Eccl.12.13` la: `exsequere:` → `exsequere;`

100. **12:14** (punct) 4B no comma in a short tum … tum pair
    **Apply:** `Eccl.12.14` la: `bonum,` → `bonum`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

**Recommendation (Claude, 2026-12-16):** accept all 11. 2:19 *sapiēnsne*: the audited books write the enclitic joined (1 Sam 25:10 *is nē* → *Isne*); phase 2 had written it apart after 1573's *ſapiés'ne*, a mark of the printer rather than a separate word. The rest apply the settled rules: a question carried to the end of the clause that belongs to it (2:22–23); a colon before an explaining accusative and infinitive (7:29, 9:1); brackets made commas round a plain ablative absolute (2:3), kept where commas would mislead (9:4); 12:1–7 one sentence under *mementō*, its *cum* and *antequam* clauses lowercase (1738's full stops are its printer's, the Hebrew and the NRSVue run on); two `\p` taken out inside one argument where the NRSVue has one paragraph (9:2, 9:15).


101. **2:3** (punct) 2.4 no comma before the infinitive object (high); edge: the bracketed ablative absolute → commas
    **Apply:** `Eccl.2.3` la: `dēcrēvī,` → `dēcrēvī`
    **Apply:** `Eccl.2.3` la: `(mente` → `mente`
    **Apply:** `Eccl.2.3` la: `sapientiam,)` → `sapientiam,`

102. **2:19** (form,punct) the enclitic -ne joined to its word, as the audited books write it (1 Sam 25:10 *is nē* → *Isne*, 1sam-audit.md 7); phase 2 wrote it apart after 1573 *ſapiés'ne* (Eccl.forms.tsv); with r1's row (no comma before *an*)
    **Apply:** `Eccl.2.19` la: `sapiēns ne sit,` → `sapiēnsne sit`

103. **2:22** (punct) edge: the question runs on through 2:23's cum clause (Hebrew כִּי), so its ? moves to the end of that clause; ? → ,
    **Apply:** `Eccl.2.22` la: `tolerat?` → `tolerat,`

104. **7:29** (punct) edge: the comma before the accusative and infinitive that explains quid invēnerim → colon (2.2 explanation); or drop it (2.4)
    **Apply:** `Eccl.7.29` la: `invēnerim,` → `invēnerim:`

105. **9:1** (punct) high: 4B no comma in the short nec … nec pair; 2.4 none before the accusative and infinitive after perspicuum; edge: the comma before the acc.+inf. that explains hoc tōtum → colon (2.2)
    **Apply:** `Eccl.9.1` la: `sum,` → `sum:`
    **Apply:** `Eccl.9.1` la: `hominēs,` → `hominēs`
    **Apply:** `Eccl.9.1` la: `perspicuum,` → `perspicuum`

106. **9:2** (para) edge: \p removed; 9:2 spells out 9:1's eadem ūsū venīre cūnctīs; the NRSVue runs 9:1–6 as one paragraph
    **Apply:** `Eccl.9.2` la: `\p \v 2` → `\v 2`

107. **9:4** (punct) high: ; before nam; edge (paren flag): brackets kept round the aside, the commas round and inside them dropped (commas instead would read id as the subject)
    **Apply:** `Eccl.9.4` la: `Etenim,` → `Etenim`
    **Apply:** `Eccl.9.4` la: `est,)` → `est)`
    **Apply:** `Eccl.9.4` la: `est:` → `est;`

108. **9:15** (para) edge: \p removed inside the parable of the small town (9:13–16 one paragraph in the NRSVue)
    **Apply:** `Eccl.9.15` la: `\p \v 15` → `\v 15`

109. **12:4** (punct) edge: full stop → comma; 12:5 is another cum clause of the one sentence that hangs on mementō (12:1–7, no main verb after 12:1; 1738 prints the stops)
    **Apply:** `Eccl.12.4` la: `puellæ.` → `puellæ,`

110. **12:5** (punct) edge: Cum → cum, full stop → comma (as 12:4: dependent clauses of mementō, 12:1)
    **Apply:** `Eccl.12.5` la: `Cum` → `cum`
    **Apply:** `Eccl.12.5` la: `lūgentibus.` → `lūgentibus,`

111. **12:6** (punct) edge: Antequam → antequam (it resumes 12:1–2's antequam under mementō); the stanza break stays
    **Apply:** `Eccl.12.6` la: `Antequam` → `antequam`
