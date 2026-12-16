# Job: the final audit's changes

Built by `python -m pipeline audit Job --proposals` from the readers' verses (`data/review/audit/Job/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **6:14** (slip) S: phase-1 misreading: 1738 leaf 622 col 0 line 13 prints *deſerunt* (long ſ, no crossbar; *fit* in the line above has one), read on the page image by Claude 2026-12-16; the Hebrew (forsakes the fear of the Almighty) wants dēserunt. text/orig/ corrected by job-orig-fixes.md
    **Apply:** `Job.6.14` la: `dēferunt.` → `dēserunt.`

2. **7:9** (slip,punct) S: cōnsūmptā (abl.) → nominative cōnsūmpta agreeing with nūbēs (Wikisource consumpta; H כָּלָה עָנָן); 2.2 colon after the ut clause before sīc → ,
    **Apply:** `Job.7.9` la: `cōnsūmptā` → `cōnsūmpta`
    **Apply:** `Job.7.9` la: `abit:` → `abit,`

3. **11:7** (slip) S: 1738 misprint: leaf 625 col 0 line 38 prints *Tunc* (c clear on the page image, read by Claude 2026-12-16); Wikisource *Tune*; the Hebrew question and the -ne … aut alternative want Tūne. text/orig/ keeps *Tunc* as printed
    **Apply:** `Job.11.7` la: `Tunc` → `Tūne`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **1:1** (punct) 2.4 no comma before et ending a series
    **Apply:** `Job.1.1` la: `religiōsus,` → `religiōsus`

5. **1:3** (punct) 2.4 no comma before et in the series; 2.2 colon leading into nothing → ;
    **Apply:** `Job.1.3` la: `quīngenta,` → `quīngenta`
    **Apply:** `Job.1.3` la: `servitium:` → `servitium;`

6. **1:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.1.5` la: `Deō:` → `Deō;`

7. **1:8** (para,punct) 2.7 change of speaker (the LORD); 2.4 no comma before et ending the series
    **Apply:** `Job.1.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Job.1.8` la: `religiōsum,` → `religiōsum`

8. **1:10** (punct) 2.4 no comma before -que joining objects of one verb
    **Apply:** `Job.1.10` la: `nīmīrum,` → `nīmīrum`

9. **1:12** (para,punct) 2.7 change of speaker (the LORD); 2.2 colon before a restriction, not an explanation → ;
    **Apply:** `Job.1.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Job.1.12` la: `permittitur:` → `permittitur;`

10. **1:13** (punct) 2.2 verse-final colon inside the sentence (main clause venit in 1:14) → comma closing the cum clause
    **Apply:** `Job.1.13` la: `maximī:` → `maximī,`

11. **1:14** (punct) 2.2 verse-final colon inside the sentence (main clause inruērunt in 1:15) → comma closing the cum clause
    **Apply:** `Job.1.14` la: `pāscerentur:` → `pāscerentur,`

12. **1:16** (punct) 2.4 no comma between subject (ignis) and verb; et … et list of single words
    **Apply:** `Job.1.16` la: `ignis,` → `ignis`

13. **1:20** (para,punct) 2.7 Job's response, new speaker after the messengers (NRSVue breaks here); 2.4 no comma after et before the ablative absolutes, none before -que joining them
    **Apply:** `Job.1.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Job.1.20` la: `et,` → `et`
    **Apply:** `Job.1.20` la: `togā,` → `togā`

14. **2:1** (punct) 2.2 colon before the main clause after the cum clauses → comma
    **Apply:** `Job.2.1` la: `stāret:` → `stāret,`

15. **2:4** (para,punct) 2.7 change of speaker (Satan); comma, not colon, around inquit inside one sentence; 2.4 no comma after et before the nested relative
    **Apply:** `Job.2.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Job.2.4` la: `inquit: “et,` → `inquit, “et`

16. **2:8** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `Job.2.8` la: `ut,` → `ut`

17. **2:10** (para,punct) 2.7 change of speaker (Job answers); new sentence after inquit, the first sentence complete
    **Apply:** `Job.2.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Job.2.10` la: `eī: “scīlicet` → `eī. “Scīlicet`

18. **2:11** (punct) 2.2 colon before the main clause → comma; 2.4 no comma before et joining two gerundive phrases of one verb
    **Apply:** `Job.2.11` la: `ēvēnisset:` → `ēvēnisset,`
    **Apply:** `Job.2.11` la: `dolendam,` → `dolendam`

19. **2:12** (punct) 2.2 colon before the main clause → comma; 2.4 no comma after et before the ablative absolute
    **Apply:** `Job.2.12` la: `agnōvissent:` → `agnōvissent,`
    **Apply:** `Job.2.12` la: `et,` → `et`

20. **2:13** (punct) 2.4 no comma before -que joining words of one verb
    **Apply:** `Job.2.13` la: `diēs,` → `diēs`

21. **3:3** (punct) 2.4 no comma before the accusative and infinitive; comma splice before the new jussive sentence of 3:4 → ;
    **Apply:** `Job.3.3` la: `est,` → `est`
    **Apply:** `Job.3.3` la: `marem,` → `marem;`

22. **3:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.3.7` la: `ovātus:` → `ovātus;`

23. **3:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.3.9` la: `stēllæ:` → `stēllæ;`

24. **3:11** (punct) 2.5 capital after ? (a new question, flag)
    **Apply:** `Job.3.11` la: `cūr` → `Cūr`

25. **3:12** (punct) 2.5 capital after ? (new questions, flag and 3:11's end)
    **Apply:** `Job.3.12` la: `quārē` → `Quārē`
    **Apply:** `Job.3.12` la: `quid` → `Quid`

26. **3:21** (punct) 2.4 no comma before comparative quam; 2.2 colon between parallel relatives → comma
    **Apply:** `Job.3.21` la: `indāgent,` → `indāgent`
    **Apply:** `Job.3.21` la: `pecūniās:` → `pecūniās,`

27. **3:22** (punct) 2.2 colon before the apposition hominibus (3:23) → comma
    **Apply:** `Job.3.22` la: `invenīrent:` → `invenīrent,`

28. **3:25** (punct) 2.4 no comma after etenim before the nested relative; 2.2 colon between parallel clauses → ;
    **Apply:** `Job.3.25` la: `Etenim,` → `Etenim`
    **Apply:** `Job.3.25` la: `mihi:` → `mihi;`

29. **4:2** (punct) 2.3 no ; before the main clause after sī → comma; 2.2 colon before sed → ;
    **Apply:** `Job.4.2` la: `temptēmus;` → `temptēmus,`
    **Apply:** `Job.4.2` la: `ferēs:` → `ferēs;`

30. **4:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.4.3` la: `cōnfirmāstī:` → `cōnfirmāstī;`

31. **4:4** (punct) 2.2 colon before the contrast at nunc → ;
    **Apply:** `Job.4.4` la: `genua:` → `genua;`

32. **4:6** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.4.6` la: `exspectātiōnis:` → `exspectātiōnis;`

33. **4:9** (punct) 2.4 no comma before et joining two ablatives of one participle
    **Apply:** `Job.4.9` la: `flātū,` → `flātū`

34. **4:10** (punct) 2.4 no comma before et ending the series; asyndetic main clause in 4:11 → ;
    **Apply:** `Job.4.10` la: `vōx,` → `vōx`
    **Apply:** `Job.4.10` la: `conlīduntur,` → `conlīduntur;`

35. **4:14** (punct) 2.4 no comma after ut before the nested relative (trace flag quanstum documented, job1-42-draft-fixes.md:17)
    **Apply:** `Job.4.14` la: `ut,` → `ut`

36. **4:16** (punct) 2.2 the voice's speech follows in 4:17 → colon
    **Apply:** `Job.4.16` la: `audīvī.` → `audīvī:`

37. **5:18** (punct) 4B no comma in et … et of single verbs; colon → ; (parallel clause, no announcement)
    **Apply:** `Job.5.18` la: `cruciat,` → `cruciat`
    **Apply:** `Job.5.18` la: `medicātur:` → `medicātur;`

38. **5:27** (punct) 2.2 colon leads into no speech/explanation → ;
    **Apply:** `Job.5.27` la: `habet:` → `habet;`

39. **6:1** (punct) 2.4 no comma between subject (with bare participle) and verb
    **Apply:** `Job.6.1` la: `respondēns,` → `respondēns`

40. **6:2** (punct) 2.2 ; before the enim clause (6:3), not :
    **Apply:** `Job.6.2` la: `ponderētur:` → `ponderētur;`

41. **6:9** (punct) 2.4 no comma after the conjunction ac before the ablative absolute
    **Apply:** `Job.6.9` la: `ac,` → `ac`

42. **6:25** (punct) 2.1 ō quam exclaims → !; 2.5 capital for the new question
    **Apply:** `Job.6.25` la: `dicta?` → `dicta!`
    **Apply:** `Job.6.25` la: `ecquid` → `Ecquid`

43. **6:29** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.6.29` la: `inīquitās:` → `inīquitās;`

44. **7:2** (punct) 2.2/2.4 colon after the ut clauses before the main clause sīc (7:3) → ,
    **Apply:** `Job.7.2` la: `mercēnārius:` → `mercēnārius,`

45. **7:4** (punct) 2.3 ; after the sī clause → ,
    **Apply:** `Job.7.4` la: `dēcumbō;` → `dēcumbō,`

46. **7:7** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.7.7` la: `Mementō,` → `Mementō`

47. **7:8** (punct) 2.2 colon leads into no explanation → ;
    **Apply:** `Job.7.8` la: `cernentium:` → `cernentium;`

48. **7:10** (punct) 2.2 colon → ;
    **Apply:** `Job.7.10` la: `repetit:` → `repetit;`

49. **7:13** (punct) 2.4 no comma before the infinitive fore; 2.2 colon after the sī clause before the main clause (7:14) → ,
    **Apply:** `Job.7.13` la: `cōgitō,` → `cōgitō`
    **Apply:** `Job.7.13` la: `cubīle:` → `cubīle,`

50. **7:15** (punct) 2.4 no comma before et joining two objects, none before comparative quam
    **Apply:** `Job.7.15` la: `mālit,` → `mālit`
    **Apply:** `Job.7.15` la: `mortem,` → `mortem`

51. **7:16** (punct) 2.2 colon → ;
    **Apply:** `Job.7.16` la: `perpetuō:` → `perpetuō;`

52. **7:17** (punct) 2.2 colon inside the question whose ut clauses run on into 7:18 → ,
    **Apply:** `Job.7.17` la: `habeās:` → `habeās,`

53. **7:20** (punct) 2.5 capital after ? for the new question
    **Apply:** `Job.7.20` la: `cūr` → `Cūr`

54. **7:21** (punct) 2.1 the direct question (aut cūr …) ends with ? (its relative clause inside it)
    **Apply:** `Job.7.21` la: `erō.”` → `erō?”`

55. **8:5** (punct) 2.3 ; after a sī clause → ,
    **Apply:** `Job.8.5` la: `supplicāveris;` → `supplicāveris,`

56. **8:9** (punct) 2.4 no comma before et joining two predicates; no comma before the closing bracket; brackets kept (commas would pile up)
    **Apply:** `Job.8.9` la: `sumus,` → `sumus`
    **Apply:** `Job.8.9` la: `umbra,)` → `umbra)`

57. **8:10** (punct) 2.4 no comma after the conjunction et before the ablative absolute
    **Apply:** `Job.8.10` la: `et,` → `et`

58. **8:15** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.8.15` la: `stat:` → `stat;`

59. **8:16** (punct) 2.4 participle with words of its own marked off
    **Apply:** `Job.8.16` la: `arbor` → `arbor,`
    **Apply:** `Job.8.16` la: `sōlī` → `sōlī,`

60. **8:18** (punct) 2.2 colon after the sī clause before the main clause (8:19) → ,
    **Apply:** `Job.8.18` la: `vestīgia:` → `vestīgia,`

61. **9:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.9.2` la: `“sciō,` → `“sciō`

62. **9:4** (punct) 2.2/2.3 two main clauses (statement, question): comma → ;
    **Apply:** `Job.9.4` la: `pollēns,` → `pollēns;`

63. **9:5** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.9.5` la: `ēvertēns:` → `ēvertēns;`

64. **9:9** (punct) 2.4 series A, B, C et D: no comma before et
    **Apply:** `Job.9.9` la: `Vergiliās,` → `Vergiliās`

65. **9:12** (punct) 2.5 flag: a new question after ? takes a capital
    **Apply:** `Job.9.12` la: `quis ab` → `Quis ab`

66. **9:15** (punct) 2.3 ; after a dependent clause → ,; 2.2 verse-final colon between parallel clauses → ;
    **Apply:** `Job.9.15` la: `essem;` → `essem,`
    **Apply:** `Job.9.15` la: `respondērem:` → `respondērem;`

67. **9:16** (punct) 2.2 colon after the dependent clause → ,; 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.9.16` la: `exaudīret:` → `exaudīret,`
    **Apply:** `Job.9.16` la: `crēderem,` → `crēderem`

68. **9:17** (punct) 2.2 colon after the sī clause before its main clause (9:18) → ,
    **Apply:** `Job.9.17` la: `immeritō:` → `immeritō,`

69. **9:19** (punct) 2.2 colon between parallel clauses → ;; note accurate and anchored, kept
    **Apply:** `Job.9.19` la: `est:` → `est;`

70. **9:20** (punct) 2.3 ; after the sī clause → ,
    **Apply:** `Job.9.20` la: `erō;` → `erō,`

71. **9:22** (punct) 2.2 sīc statuō announces its content: comma → colon (Castellio's statement, not quoted)
    **Apply:** `Job.9.22` la: `statuō,` → `statuō:`

72. **9:23** (punct) 2.3 ; after the sī clause → ,
    **Apply:** `Job.9.23` la: `interfēcerit;` → `interfēcerit,`

73. **9:25** (punct) 2.2 colon leads into nothing (9:26 another main clause) → ;
    **Apply:** `Job.9.25` la: `fruitur:` → `fruitur;`

74. **9:27** (punct) 2.4 no comma before the infinitives statuō governs; colon after the sī clause before its main clause (9:28) → ,
    **Apply:** `Job.9.27` la: `statuō,` → `statuō`
    **Apply:** `Job.9.27` la: `oblīvīscī,` → `oblīvīscī`
    **Apply:** `Job.9.27` la: `colligere:` → `colligere,`

75. **9:29** (punct) 2.2 colon not announcing (a consequence) → ;
    **Apply:** `Job.9.29` la: `nocēns:` → `nocēns;`

76. **9:30** (punct) 2.2 colon after the dependent clause before its main clause (9:31 tamen) → ,
    **Apply:** `Job.9.30` la: `ēmundāverō:` → `ēmundāverō,`

77. **9:32** (punct) 2.2 colon leads into nothing (9:33 a new main clause) → ;
    **Apply:** `Job.9.32` la: `experientibus:` → `experientibus;`

78. **9:34** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.9.34` la: `perturbet:` → `perturbet;`

79. **9:35** (punct) 2.4 participle phrase marked off; ; before nam
    **Apply:** `Job.9.35` la: `loquar` → `loquar,`
    **Apply:** `Job.9.35` la: `metuēns:` → `metuēns;`

80. **10:2** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.10.2` la: `condemnāre:` → `condemnāre;`

81. **10:3** (punct) 2.1 Hoccine is a direct question: . → ?; 2.4 no comma before et joining infinitives sharing placet
    **Apply:** `Job.10.3` la: `repudiāre,` → `repudiāre`
    **Apply:** `Job.10.3` la: `cōnsilium.` → `cōnsilium?`

82. **10:5** (punct) 2.2 colon before the ut clause (10:6) that depends on it → ,
    **Apply:** `Job.10.5` la: `hominum:` → `hominum,`

83. **10:9** (punct) 2.4 quæsō a parenthesis, marked off
    **Apply:** `Job.10.9` la: `Recordāre` → `Recordāre,`

84. **10:13** (punct) 2.4 no comma before the accusative and infinitive; colon not announcing → ;
    **Apply:** `Job.10.13` la: `condita:` → `condita;`
    **Apply:** `Job.10.13` la: `sciō,` → `sciō`

85. **10:14** (punct) 2.4 no comma after An before the nested sī clause
    **Apply:** `Job.10.14` la: `An,` → `An`

86. **10:18** (punct) 2.5 flag: a new sentence after ? takes a capital
    **Apply:** `Job.10.18` la: `exspīrāssem,` → `Exspīrāssem,`

87. **10:22** (punct) 2.4 no comma before comparative atque
    **Apply:** `Job.10.22` la: `est,` → `est`

88. **11:6** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.11.6` la: `intellegās,` → `intellegās`

89. **11:8** (punct) flag: capital Cum after ?; 2.2 colons after the cum clauses → ,
    **Apply:** `Job.11.8` la: `adæquet:` → `adæquet,`
    **Apply:** `Job.11.8` la: `cum sit` → `Cum sit`
    **Apply:** `Job.11.8` la: `profundior:` → `profundior,`

90. **11:13** (punct) 2.3 ; before the second sī clause (11:14) → ,; 11:14's ; at the main joint kept
    **Apply:** `Job.11.13` la: `tetenderis;` → `tetenderis,`

91. **11:16** (punct) 2.4 no comma before comparative quam
    **Apply:** `Job.11.16` la: `recordātūrus,` → `recordātūrus`

92. **11:17** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.11.17` la: `clārius:` → `clārius;`

93. **11:18** (punct) 2.4 no comma after et before the nested cum clause
    **Apply:** `Job.11.18` la: `et,` → `et`

94. **12:6** (punct) 2.4 the relative clause marked off
    **Apply:** `Job.12.6` la: `tūtō` → `tūtō,`

95. **12:7** (punct) 2.4 no comma before aut joining two objects; colon before the relative → ,; verse-final colon leads into nothing → ;
    **Apply:** `Job.12.7` la: `bēlluās,` → `bēlluās`
    **Apply:** `Job.12.7` la: `volucrēs:` → `volucrēs,`
    **Apply:** `Job.12.7` la: `expōnant:` → `expōnant;`

96. **12:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.12.9` la: `nescit,` → `nescit`

97. **12:13** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.12.13` la: `fortitūdō:` → `fortitūdō;`

98. **12:14** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.12.14` la: `īnstaurātur:` → `īnstaurātur;`

99. **12:15** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.12.15` la: `ārēscit:` → `ārēscit;`

100. **12:16** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.12.16` la: `ratiō:` → `ratiō;`

101. **12:25** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Job.12.25` la: `et,` → `et`

102. **13:1** (punct) 2.2 verse-final colon leads into nothing → ;
    **Apply:** `Job.13.1` la: `percēpī:` → `percēpī;`

103. **13:4** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.13.4` la: `estis:` → `estis;`

104. **13:8** (punct) 2.5 -ne … an alternative: lowercase an
    **Apply:** `Job.13.8` la: `An` → `an`

105. **13:9** (punct) no comma after aut before the nested clause
    **Apply:** `Job.13.9` la: `aut,` → `aut`

106. **13:15** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Job.13.15` la: `mōrēs:` → `mōrēs;`

107. **13:16** (punct) 2.3 quippe cum + subjunctive is dependent: ; → ,
    **Apply:** `Job.13.16` la: `erit;` → `erit,`

108. **13:18** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.13.18` la: `sciō,` → `sciō`

109. **13:19** (punct) no comma after sed before the nested clause; colon after the sī clause → ,
    **Apply:** `Job.13.19` la: `Sed,` → `Sed`
    **Apply:** `Job.13.19` la: `experiātur:` → `experiātur,`

110. **13:20** (punct) 2.2 colon leads into nothing (the two things follow in 21) → ;
    **Apply:** `Job.13.20` la: `facitō:` → `facitō;`

111. **13:21** (punct) 2.2 verse-final colon leads into nothing → ;
    **Apply:** `Job.13.21` la: `perturbā:` → `perturbā;`

112. **13:22** (punct) 2.2 colon → ;
    **Apply:** `Job.13.22` la: `respondēbō:` → `respondēbō;`

113. **13:23** (punct) 2.5 after ? a new sentence: Ostende; 2.1 a command takes . not ?
    **Apply:** `Job.13.23` la: `ostende` → `Ostende`
    **Apply:** `Job.13.23` la: `dēlicta?` → `dēlicta.`

114. **14:1** (punct) 2.2 colon before the relative clause of 14:2 → ,
    **Apply:** `Job.14.1` la: `miseriæ:` → `miseriæ,`

115. **14:5** (punct) the sī clauses have their main clause in 14:6 (omitte): . → ,
    **Apply:** `Job.14.5` la: `prætereat.` → `prætereat,`

116. **14:6** (punct) 2.5 continues 14:5's sentence: lowercase omitte
    **Apply:** `Job.14.6` la: `Omitte` → `omitte`

117. **14:8** (punct) 2.2 colon after the sī clause before its main clause → ,
    **Apply:** `Job.14.8` la: `caudex:` → `caudex,`

118. **14:14** (punct) 2.2 colon after the sī clause before its main clause → ,
    **Apply:** `Job.14.14` la: `resurgat:` → `resurgat,`

119. **14:17** (punct) no comma after sed before the ablative absolute
    **Apply:** `Job.14.17` la: `sed,` → `sed`

120. **14:18** (punct) 2.3 no ; between the cum clauses (dependent) → ,
    **Apply:** `Job.14.18` la: `tollantur;` → `tollantur,`

121. **14:19** (punct) 2.2 colon between the cum clause and its main clause → ,
    **Apply:** `Job.14.19` la: `terræ:` → `terræ,`

122. **14:20** (punct) 2.2 colon before 14:21's nec … sciat (the ut clause goes on) → ,
    **Apply:** `Job.14.20` la: `discēdat:` → `discēdat,`

123. **14:21** (punct) 2.4 no comma before an of the double indirect question
    **Apply:** `Job.14.21` la: `sint,` → `sint`

124. **15:6** (punct) 2.2 colon → ;
    **Apply:** `Job.15.6` la: `ego:` → `ego;`

125. **15:9** (punct) 2.5 after ? a second question: Quid
    **Apply:** `Job.15.9` la: `quid` → `Quid`

126. **15:12** (punct) 2.4 no comma before et joining two predicates sharing es
    **Apply:** `Job.15.12` la: `captus,` → `captus`

127. **15:15** (punct) 2.2 verse-final colon leads into nothing → ; (15:16 nēdum)
    **Apply:** `Job.15.15` la: `est:` → `est;`

128. **15:16** (punct) 2.5 no capital after colon/semicolon: nēdum
    **Apply:** `Job.15.16` la: `Nēdum` → `nēdum`

129. **15:21** (punct) 2.2 colon → ;
    **Apply:** `Job.15.21` la: `vōx:` → `vōx;`

130. **15:22** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.15.22` la: `crēdit,` → `crēdit`

131. **15:23** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.15.23` la: `scit,` → `scit`

132. **15:25** (punct) 2.2 colon after the quoniam clause before its main clause → ,
    **Apply:** `Job.15.25` la: `nītitur:` → `nītitur,`

133. **15:27** (punct) 2.4 no comma before et joining two objects of habeat
    **Apply:** `Job.15.27` la: `faciem,` → `faciem`

134. **15:28** (punct) 2.2 colon after the quamvīs clause before its main clause (15:29) → ,
    **Apply:** `Job.15.28` la: `redāctæ:` → `redāctæ,`

135. **15:30** (punct) 2.2 colon → ;
    **Apply:** `Job.15.30` la: `tenebrās:` → `tenebrās;`

136. **16:4** (punct) 2.4 no comma before comparative quam; 2.2 colon → ;
    **Apply:** `Job.16.4` la: `minus,` → `minus`
    **Apply:** `Job.16.4` la: `essētis:` → `essētis;`

137. **16:6** (punct) 2.2 colon → ;
    **Apply:** `Job.16.6` la: `meus:` → `meus;`

138. **16:11** (punct) 2.2 verse-final colon leads into nothing → ;
    **Apply:** `Job.16.11` la: `impēgit:` → `impēgit;`

139. **16:18** (punct) 2.4 vocative marked off
    **Apply:** `Job.16.18` la: `Terra` → `Terra,`

140. **16:19** (punct) 2.2 colon after the cum clause before its main clause (16:20) → ,
    **Apply:** `Job.16.19` la: `habeam:` → `habeam,`

141. **16:21** (punct) 2.4 et … et short phrases: no comma; ; / : before the dependent quandoquidem clause → ,
    **Apply:** `Job.16.21` la: `disputet,` → `disputet`
    **Apply:** `Job.16.21` la: `hominibus:` → `hominibus,`

142. **17:3** (punct) 2.2 comma splice before the question, a new main clause → ;
    **Apply:** `Job.17.3` la: `spōnsiōnem,` → `spōnsiōnem;`

143. **17:6** (punct) 2.4 no comma before et joining two predicates of one verb (fābula … et ostentum)
    **Apply:** `Job.17.6` la: `sim,` → `sim`

144. **17:9** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Job.17.9` la: `et,` → `et`

145. **17:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.17.11` la: `cōnātibus:` → `cōnātibus;`

146. **18:6** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Job.18.6` la: `et, quod` → `et quod`

147. **18:15** (punct) 2.2 colon leading into nothing (18:16 a new clause) → ;
    **Apply:** `Job.18.15` la: `cōnspergat:` → `cōnspergat;`

148. **19:4** (punct) 2.3 no ; before the second sī clause (19:5) → comma
    **Apply:** `Job.19.4` la: `error;` → `error,`

149. **19:5** (punct) 2.2 colon before the main clause (tamen scītōte, 19:6) → comma
    **Apply:** `Job.19.5` la: `coarguerētis:` → `coarguerētis,`

150. **19:6** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.19.6` la: `scītōte,` → `scītōte`

151. **19:7** (punct) 2.3 no ; between the sī clause and its main clause → comma
    **Apply:** `Job.19.7` la: `conqueror;` → `conqueror,`

152. **19:8** (punct) 2.2 colon leading into nothing (19:9 goes on with the list) → ;
    **Apply:** `Job.19.8` la: `tenebrīs:` → `tenebrīs;`

153. **19:11** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Job.19.11` la: `et,` → `et`

154. **19:12** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Job.19.12` la: `et,` → `et`

155. **19:19** (punct) 2.2 colon leading into nothing before et → comma (coordinated main clauses)
    **Apply:** `Job.19.19` la: `intimī:` → `intimī,`

156. **19:25** (punct) 2.4 no comma before the accusative and infinitive, none before et joining the two infinitives of one subject
    **Apply:** `Job.19.25` la: `sciō,` → `sciō`
    **Apply:** `Job.19.25` la: `vīvere,` → `vīvere`

157. **19:26** (punct) 2.4 no comma between the adverb posteā and its accusative and infinitive
    **Apply:** `Job.19.26` la: `posteā,` → `posteā`

158. **19:28** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.19.28` la: `dolēbitis,` → `dolēbitis`

159. **19:29** (punct) 2.2 ; before nam
    **Apply:** `Job.19.29` la: `gladiō:` → `gladiō;`

160. **20:5** (punct) 2.4 no comma before et joining two objects of one esse
    **Apply:** `Job.20.5` la: `brevēs,` → `brevēs`

161. **20:7** (punct) 2.4 no comma before comparative quam
    **Apply:** `Job.20.7` la: `minus,` → `minus`

162. **20:13** (punct) 2.2 colon before the main clause (20:14) after the sī clause → comma
    **Apply:** `Job.20.13` la: `cohibet:` → `cohibet,`

163. **20:23** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Job.20.23` la: `ille` → `ille,`

164. **20:24** (punct) 2.2 verse-final colon leading into nothing; 20:25 a new sentence → .
    **Apply:** `Job.20.24` la: `arcus:` → `arcus.`

165. **20:25** (punct) 2.4 no comma between the subject sagitta and its verb splendet
    **Apply:** `Job.20.25` la: `sagitta,` → `sagitta`

166. **20:26** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.20.26` la: `ignis:` → `ignis;`

167. **20:29** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.20.29` la: `Deō:` → `Deō;`

168. **21:3** (punct) 2.2 colon leading into nothing → ;; no comma after et before the nested postquam clause
    **Apply:** `Job.21.3` la: `loquor:` → `loquor;`
    **Apply:** `Job.21.3` la: `et,` → `et`

169. **21:5** (punct) no comma after et before the ablative absolute
    **Apply:** `Job.21.5` la: `et,` → `et`

170. **21:7** (punct) 2.4 no comma before et ending a series
    **Apply:** `Job.21.7` la: `dūrant,` → `dūrant`

171. **21:8** (punct) 2.2 colon in a list of parallel clauses → ;
    **Apply:** `Job.21.8` la: `conditur:` → `conditur;`

172. **21:9** (punct) 2.2 colons in a list of parallel clauses → ;
    **Apply:** `Job.21.9` la: `salvās:` → `salvās;`
    **Apply:** `Job.21.9` la: `verbere:` → `verbere;`

173. **21:10** (punct) 2.2 colon in a list of parallel clauses → ;
    **Apply:** `Job.21.10` la: `inertēs:` → `inertēs;`

174. **21:14** (punct) 2.2 colon leading into nothing → ; (trace nōbīs documented, draft-fixes 4)
    **Apply:** `Job.21.14` la: `hinc:` → `hinc;`

175. **21:17** (punct) 2.2 colon between the sī clause and its main clause (21:18 est) → ,
    **Apply:** `Job.21.17` la: `impertiente:` → `impertiente,`

176. **21:18** (punct) 2.4 no comma before aut joining phrases that share est
    **Apply:** `Job.21.18` la: `palea,` → `palea`

177. **21:24** (punct) 2.4 no comma before et joining two ablative phrases
    **Apply:** `Job.21.24` la: `plēnīs,` → `plēnīs`

178. **21:28** (punct) 2.1 indirect question (sint after quærētis) loses its ?
    **Apply:** `Job.21.28` la: `tabernācula?` → `tabernācula.`

179. **21:29** (punct) 2.2 colon before enim (21:30 Prōrogārī, capital) → .
    **Apply:** `Job.21.29` la: `agnōscī:` → `agnōscī.`

180. **21:31** (punct) no comma after aut before the nested quod clause
    **Apply:** `Job.21.31` la: `aut,` → `aut`

181. **22:2** (punct) 2.2 colon inside a run of quasi clauses (22:3, 22:4) → ,
    **Apply:** `Job.22.2` la: `sapit:` → `sapit,`

182. **22:7** (punct) 2.3 colon before the dependent cum clause (22:8) → ,
    **Apply:** `Job.22.7` la: `pānem:` → `pānem,`

183. **22:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.22.13` la: `negās,` → `negās`

184. **22:14** (punct) no comma after et before the nested cum clause
    **Apply:** `Job.22.14` la: `et,` → `et`

185. **22:16** (punct) 2.3 colon before the relative quī of 22:17 → ,
    **Apply:** `Job.22.16` la: `offūsō:` → `offūsō,`

186. **22:18** (punct) 2.5 capital after ?: a new question, not an alternative
    **Apply:** `Job.22.18` la: `et mē` → `Et mē`

187. **22:23** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.22.23` la: `nēquitiā:` → `nēquitiā;`

188. **22:25** (punct) 2.4 no comma before et joining objects of habēbis
    **Apply:** `Job.22.25` la: `immēnsam,` → `immēnsam`

189. **22:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.22.27` la: `solvēs:` → `solvēs;`

190. **23:3** (punct) 2.2 colon leading into nothing (a consequence) → ;
    **Apply:** `Job.23.3` la: `inveniam:` → `inveniam;`

191. **23:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.23.4` la: `argūmentīs:` → `argūmentīs;`

192. **23:5** (punct) no comma after et before the nested indirect question
    **Apply:** `Job.23.5` la: `et, quid` → `et quid`

193. **23:6** (punct) 2.4 no comma before an of utrum … an
    **Apply:** `Job.23.6` la: `dēcertāret,` → `dēcertāret`

194. **23:8** (punct) no comma after sed before the nested sīve clause; colon leading into nothing → ;
    **Apply:** `Job.23.8` la: `Sed,` → `Sed`
    **Apply:** `Job.23.8` la: `eum:` → `eum;`

195. **23:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Job.23.9` la: `cernam:` → `cernam;`

196. **23:13** (punct) no comma between sed and the subject; none after quō minus before the nested quod clause
    **Apply:** `Job.23.13` la: `Sed,` → `Sed`
    **Apply:** `Job.23.13` la: `minus,` → `minus`

197. **24:1** (punct) ita ut one conjunction; no comma before the nested relative
    **Apply:** `Job.24.1` la: `ita,` → `ita`

198. **24:2** (punct) 2.2 colons in a list of parallel clauses → ;
    **Apply:** `Job.24.2` la: `līmitēs:` → `līmitēs;`
    **Apply:** `Job.24.2` la: `gregēs:` → `gregēs;`

199. **24:3** (punct) 2.2 colons in a list of parallel clauses → ;
    **Apply:** `Job.24.3` la: `asinī:` → `asinī;`
    **Apply:** `Job.24.3` la: `capitur:` → `capitur;`

200. **24:4** (punct) adeō ut one conjunction (as 24:1 ita ut); verse-final colon → . (24:5 Ecce begins a sentence, at the stanza break)
    **Apply:** `Job.24.4` la: `adeō,` → `adeō`
    **Apply:** `Job.24.4` la: `inopēs:` → `inopēs.`

201. **24:5** (punct) 2.5 capital: new sentence after 24:4's full stop
    **Apply:** `Job.24.5` la: `ecce` → `Ecce`

202. **24:10** (punct) 2.4 no comma before et joining two objects of cōgunt
    **Apply:** `Job.24.10` la: `vestītū,` → `vestītū`

203. **24:16** (punct) 2.2 ; before nam (24:17), never a comma
    **Apply:** `Job.24.16` la: `lūcem,` → `lūcem;`

204. **24:20** (punct) 2.2 colon leading into nothing → ;; no commas round the verbless velut lignum after ac
    **Apply:** `Job.24.20` la: `memoriā:` → `memoriā;`
    **Apply:** `Job.24.20` la: `ac,` → `ac`
    **Apply:** `Job.24.20` la: `lignum,` → `lignum`

205. **24:25** (punct) 2.2 colon between the sī clause and its main clause → ,
    **Apply:** `Job.24.25` la: `est:` → `est,`

206. **25:3** (punct) 2.2 colon before the main clause (25:4) after the cum clauses → ,
    **Apply:** `Job.25.3` la: `oriātur:` → `oriātur,`

207. **25:4** (punct) 2.5 after ?: a second question, not an alternative → capital
    **Apply:** `Job.25.4` la: `scīlicet pūrus` → `Scīlicet pūrus`

208. **25:5** (punct) 2.2 colon before the main clause nēdum (25:6) → ,
    **Apply:** `Job.25.5` la: `niteant:` → `niteant,`

209. **26:3** (punct) 2.5 after ?: the ironic answer is a new sentence → capital
    **Apply:** `Job.26.3` la: `īnsipientī` → `Īnsipientī`

210. **26:4** (punct) 2.5 after ?: a new question, not an alternative → capital
    **Apply:** `Job.26.4` la: `et` → `Et`

211. **26:14** (punct) 2.5 after ?: a new question → capital
    **Apply:** `Job.26.14` la: `et quis` → `Et quis`

212. **27:3** (punct) 2.2 colon after the quamdiū clause before the main clause (27:4) → ,
    **Apply:** `Job.27.3` la: `spīritum:` → `spīritum,`

213. **27:5** (punct) 2.4 no comma after ut before the nested acc. + inf., none before fatear; 2.2 colon leading into nothing → ;
    **Apply:** `Job.27.5` la: `ut,` → `ut`
    **Apply:** `Job.27.5` la: `esse, fatear:` → `esse fatear;`

214. **27:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.27.6` la: `remittam:` → `remittam;`

215. **27:14** (punct) 2.2 colon between the sī clause and its main clause → ,
    **Apply:** `Job.27.14` la: `abundant:` → `abundant,`

216. **27:16** (punct) 2.2 colon after the sī clauses before the main clause (27:17) → ,
    **Apply:** `Job.27.16` la: `argilla:` → `argilla,`

217. **27:17** (punct) 2.2 colon leading into nothing (27:18 a new sentence) → .
    **Apply:** `Job.27.17` la: `innocēns:` → `innocēns.`

218. **28:3** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Job.28.3` la: `et,` → `et`

219. **28:4** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Job.28.4` la: `et,` → `et`

220. **28:12** (punct) 2.5 after ?: a new question, not an alternative → capital
    **Apply:** `Job.28.12` la: `et` → `Et`

221. **28:16** (punct) capital for the adjective from a proper name, as *Ophīriēnsis* and the edition's 43 of 44 *Æthiop-* (r7 asked)
    **Apply:** `Job.28.16` la: `ophīreō,` → `Ophīreō,`

222. **28:19** (punct) capital for the adjective from a proper name: the edition has *Æthiop-* capitalized 43 times of 44 (r7 asked)
    **Apply:** `Job.28.19` la: `æthiopicus,` → `Æthiopicus,`

223. **28:25** (punct) 2.4 relative clause marked off on both sides
    **Apply:** `Job.28.25` la: `is` → `is,`

224. **28:26** (punct) 4B: no comma in a short et … et list sharing one verb
    **Apply:** `Job.28.26` la: `lēgem,` → `lēgem`

225. **28:28** (punct) 2.4 no comma before the acc. + inf., none before et joining two acc. + inf. sharing esse
    **Apply:** `Job.28.28` la: `dīxit,` → `dīxit`
    **Apply:** `Job.28.28` la: `sapientiam,` → `sapientiam`

226. **29:1** (punct) 2.4 no comma between subject and verb (Hæc fātus a two-word participle at the head)
    **Apply:** `Job.29.1` la: `Jōbus,` → `Jōbus`

227. **29:12** (punct) 4B: no comma in a short et … et list sharing one verb
    **Apply:** `Job.29.12` la: `līberābam,` → `līberābam`

228. **29:15** (punct) 4B: no comma in a short et … et list sharing one verb
    **Apply:** `Job.29.15` la: `oculōrum,` → `oculōrum`

229. **29:18** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Job.29.18` la: `cōgitābam,` → `cōgitābam`

230. **30:11** (punct) 2.2 colon after the quoniam clause before its main clause (30:12) → ,
    **Apply:** `Job.30.11` la: `adflīxit:` → `adflīxit,`

231. **30:16** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.30.16` la: `animus:` → `animus;`

232. **30:20** (punct) 2.2 colons leading into nothing (sī … sīn contrast; 30:21 a further clause) → ;
    **Apply:** `Job.30.20` la: `mē: \q2` → `mē; \q2`
    **Apply:** `Job.30.20` la: `contemplāris mē:` → `contemplāris mē;`

233. **30:22** (punct) 2.4 no comma after et before the nested nē clause
    **Apply:** `Job.30.22` la: `et,` → `et`

234. **30:24** (punct) 2.4 relative clause marked off
    **Apply:** `Job.30.24` la: `carēbuntque` → `carēbuntque,`
    **Apply:** `Job.30.24` la: `exitiō` → `exitiō,`

235. **30:25** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.30.25` la: `tempora:` → `tempora;`

236. **30:30** (punct) 2.2 colon leading into nothing (30:31 a parallel clause) → ;
    **Apply:** `Job.30.30` la: `æstuant:` → `æstuant;`

237. **31:5** (punct) 2.2 colon after the sī clause before its main clause (31:6) → ,
    **Apply:** `Job.31.5` la: `festīnāvī:` → `festīnāvī,`

238. **31:7** (punct) 2.2 colon after the sī clauses before the main clause (31:8) → ,
    **Apply:** `Job.31.7` la: `macula:` → `macula,`

239. **31:8** (punct) 2.4 relative clause marked off (as 27:17 quod comparāverit,)
    **Apply:** `Job.31.8` la: `sēmināverō` → `sēmināverō,`

240. **31:9** (punct) 2.2 colon after the sī clauses before the main clause (31:10) → ,
    **Apply:** `Job.31.9` la: `sum:` → `sum,`

241. **31:12** (punct) 2.3 ; before a relative clause → ,
    **Apply:** `Job.31.12` la: `edāx;` → `edāx,`

242. **31:13** (punct) 2.2 colon after the sī clause before its main clause (31:14) → ,
    **Apply:** `Job.31.13` la: `contenderent:` → `contenderent,`

243. **31:21** (punct) 2.4 no comma before the acc. + inf.; 2.2 colon after the sī clauses before the main clause (31:22) → ,
    **Apply:** `Job.31.21` la: `vidērem,` → `vidērem`
    **Apply:** `Job.31.21` la: `senātū:` → `senātū,`

244. **31:25** (punct) 2.4 no comma before the acc. + inf., none before -que joining the two infinitives
    **Apply:** `Job.31.25` la: `lætātus,` → `lætātus`
    **Apply:** `Job.31.25` la: `opēs,` → `opēs`

245. **31:26** (punct) 2.2 colon after the sī clause before its main clause (31:27) → ,
    **Apply:** `Job.31.26` la: `vīdī:` → `vīdī,`

246. **31:30** (punct) 2.2 colon before the dependent quamvīs clause (31:31) → ,
    **Apply:** `Job.31.30` la: `imprecārer:` → `imprecārer,`

247. **31:32** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.31.32` la: `peregrīnī:` → `peregrīnī;`

248. **31:39** (punct) 2.2 colon after the sī clauses before the main clause (31:40) → ,
    **Apply:** `Job.31.39` la: `vexāvī:` → `vexāvī,`

249. **32:1** (punct) 2.3 ; before the dependent quoniam clause → ,; 2.2 colon before the main clause (32:2) → ,
    **Apply:** `Job.32.1` la: `dēsiissent;` → `dēsiissent,`
    **Apply:** `Job.32.1` la: `vidērētur:` → `vidērētur,`

250. **32:6** (punct) 2.2 colon leading into nothing (a connecting relative) → ;
    **Apply:** `Job.32.6` la: `estis:` → `estis;`

251. **32:13** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Job.32.13` la: `dīcātis,` → `dīcātis`

252. **32:16** (punct) 2.2 colon after the quia clause before its main clause (32:17) → ,
    **Apply:** `Job.32.16` la: `contrādīcunt:` → `contrādīcunt,`

253. **32:21** (punct) 2.2 colon leading into nothing (aliōquī, 32:22) → ;
    **Apply:** `Job.32.21` la: `nescius:` → `nescius;`

254. **33:6** (punct) 2.2 colon after the cum clause before its main clause (33:7) → ,
    **Apply:** `Job.33.6` la: `fictus:` → `fictus,`

255. **33:12** (punct) 2.3 ; after the sī clause before its main clause (33:13) → ,
    **Apply:** `Job.33.12` la: `Deus;` → `Deus,`

256. **33:15** (punct) 2.2 colon after the cum clause before the main clause (33:16 tum …) → ,
    **Apply:** `Job.33.15` la: `cubīlī:` → `cubīlī,`

257. **33:21** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Job.33.21` la: `et,` → `et`

258. **33:23** (punct) 2.2 colon after the sī clause before its main clause (33:24) → ,
    **Apply:** `Job.33.23` la: `officium:` → `officium,`

259. **33:24** (punct) 2.4 participle phrase marked off; no comma before the acc. + inf. after jubet
    **Apply:** `Job.33.24` la: `Deus` → `Deus,`
    **Apply:** `Job.33.24` la: `miseritus jubet,` → `miseritus, jubet`

260. **33:27** (punct) 2.4 participle phrase marked off; no comma before the acc. + inf.; colon in the series → ;
    **Apply:** `Job.33.27` la: `ille` → `ille,`
    **Apply:** `Job.33.27` la: `fatētur,` → `fatētur`
    **Apply:** `Job.33.27` la: `esse:` → `esse;`

261. **33:31** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Job.33.31` la: `loquar:` → `loquar;`

262. **33:32** (punct) 2.2 colons leading into nothing: , between the imperatives, ; before nam, ; before sīn minus (33:33)
    **Apply:** `Job.33.32` la: `mihi:` → `mihi,`
    **Apply:** `Job.33.32` la: `loquere:` → `loquere;`
    **Apply:** `Job.33.32` la: `cupiō:` → `cupiō;`

263. **34:3** (punct) 2.4 no comma before the infinitives
    **Apply:** `Job.34.3` la: `est,` → `est`
    **Apply:** `Job.34.3` la: `palātī,` → `palātī`

264. **34:5** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Job.34.5` la: `Jōbus,` → `Jōbus`

265. **34:8** (punct) 2.2 colon leading into nothing (et tamen …, a contrast) → ;
    **Apply:** `Job.34.8` la: `impiīs:` → `impiīs;`

266. **34:9** (punct) 2.4 no comma before the acc. + inf.
    **Apply:** `Job.34.9` la: `dīcit,` → `dīcit`

267. **34:11** (punct) 2.4 no comma after et before the nested ut clause
    **Apply:** `Job.34.11` la: `et,` → `et`

268. **34:14** (punct) 2.4 no comma before the infinitive; 2.2 colon after the sī clause before its main clause (34:15) → ,
    **Apply:** `Job.34.14` la: `indūceret,` → `indūceret`
    **Apply:** `Job.34.14` la: `recipere:` → `recipere,`

269. **34:16** (punct) 2.2 colon after the sī clause → ,
    **Apply:** `Job.34.16` la: `ingeniī:` → `ingeniī,`

270. **34:19** (punct) quippe quī + subjunctive keeps a comma; colon → ,
    **Apply:** `Job.34.19` la: `tenuī:` → `tenuī,`

271. **34:27** (punct) 2.3 ; inside the dependent quod clause → ,
    **Apply:** `Job.34.27` la: `dēclīnāverint;` → `dēclīnāverint,`

272. **34:32** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.34.32` la: `mē:` → `mē;`

273. **34:33** (punct) 2.5 after ?: quod sī begins a new sentence → capital
    **Apply:** `Job.34.33` la: `quod` → `Quod`

274. **35:2** (punct) 2.4 no comma between the acc. + inf. and its verb, nor before the acc. + inf. after dīxistī
    **Apply:** `Job.35.2` la: `esse,` → `esse`
    **Apply:** `Job.35.2` la: `dīxistī,` → `dīxistī`

275. **35:6** (punct) 2.2 colon after the sīve clause before its main clause → ,
    **Apply:** `Job.35.6` la: `peccēs:` → `peccēs,`

276. **35:8** (punct) 4B no comma in a short vel … vel pair
    **Apply:** `Job.35.8` la: `attingit,` → `attingit`

277. **35:11** (punct) 4B no comma in a short et … et pair
    **Apply:** `Job.35.11` la: `terrestribus,` → `terrestribus`

278. **35:12** (punct) 2.2 colon before the dependent utpote cum clause (35:13) → ,
    **Apply:** `Job.35.12` la: `exaudit:` → `exaudit,`

279. **35:14** (punct) 2.2 colon after the quamvīs clause → ,; 2.3 ; before the dependent modo clause → ,
    **Apply:** `Job.35.14` la: `sīs:` → `sīs,`
    **Apply:** `Job.35.14` la: `locus;` → `locus,`

280. **35:15** (punct) 2.2 colon after the cum clause before its main clause (35:16) → ,
    **Apply:** `Job.35.15` la: `vehementior:` → `vehementior,`

281. **36:1** (punct) the speech has its inquit (36:2): the heading ends in a comma, as 34:1 and 35:1
    **Apply:** `Job.36.1` la: `Elīus:` → `Elīus,`

282. **36:2** (punct) 2.2 ; before enim
    **Apply:** `Job.36.2` la: `ēdisserō:` → `ēdisserō;`

283. **36:5** (punct) 2.2 colon after the cum clauses before the main clause (36:6) → ,
    **Apply:** `Job.36.5` la: `magnanimus:` → `magnanimus,`

284. **36:8** (punct) 2.2 colon after the sī clause before its main clause (36:9) → ,
    **Apply:** `Job.36.8` la: `fuerint:` → `fuerint,`

285. **36:10** (punct) 2.4 no comma after et before the nested ut clause
    **Apply:** `Job.36.10` la: `et,` → `et`

286. **36:11** (punct) 2.2 colon after the sī clause → ,; colon before sīn minus (36:12) → ;
    **Apply:** `Job.36.11` la: `obsequuntur:` → `obsequuntur,`
    **Apply:** `Job.36.11` la: `suōs:` → `suōs;`

287. **36:12** (punct) 2.3 ; after the sīn clause before its main clause → ,
    **Apply:** `Job.36.12` la: `obœdiunt;` → `obœdiunt,`

288. **36:14** (punct) 2.2 colon before the dependent cum clause (36:15) → ,
    **Apply:** `Job.36.14` la: `effēminātōs:` → `effēminātōs,`

289. **36:15** (punct) 2.3 ; inside the dependent cum clause → ,
    **Apply:** `Job.36.15` la: `miseriā;` → `miseriā,`

290. **36:17** (punct) 2.2 colon after the sī clause → ,
    **Apply:** `Job.36.17` la: `fungeris:` → `fungeris,`

291. **36:22** (punct) 2.4 detached apposition marked off
    **Apply:** `Job.36.22` la: `quidem` → `quidem,`

292. **36:27** (punct) 2.4 no comma after nam before the ablative absolute
    **Apply:** `Job.36.27` la: `Nam,` → `Nam`

293. **36:30** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Job.36.30` la: `explicāns` → `explicāns,`

294. **36:33** (punct) 2.2 colon after the nested dum clause → ,
    **Apply:** `Job.36.33` la: `alteram:` → `alteram,`

295. **37:5** (punct) 2.2 colon leading into a parallel clause, no speech or list → ;
    **Apply:** `Job.37.5` la: `mīrificē:` → `mīrificē;`

296. **37:17** (punct) 2.5 aut continues 37:16's Nostīne (the alternative of the same question) → lowercase
    **Apply:** `Job.37.17` la: `Aut` → `aut`

297. **37:23** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Job.37.23` la: `æquitāte,` → `æquitāte`

298. **38:1** (punct) 2.2 speech with no inquit takes a colon (decision 101), as 40:1
    **Apply:** `Job.38.1` la: `respondit,` → `respondit:`

299. **38:4** (punct) 2.5 new sentence (imperative) after ? → capital
    **Apply:** `Job.38.4` la: `expōne,` → `Expōne,`

300. **38:5** (punct) 2.5 new question after ? → capital
    **Apply:** `Job.38.5` la: `quis` → `Quis`

301. **38:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.38.11` la: `veniēs:` → `veniēs;`

302. **38:18** (punct) 2.5 new sentence (imperative) after ? → capital
    **Apply:** `Job.38.18` la: `indicā,` → `Indicā,`

303. **38:20** (punct) 2.4 no comma after et before the nested clause
    **Apply:** `Job.38.20` la: `et,` → `et`

304. **38:36** (punct) 2.5 new question after ? → capital
    **Apply:** `Job.38.36` la: `quis` → `Quis`

305. **38:39** (punct) 2.2 colon before the dependent cum clause (38:40) → ,
    **Apply:** `Job.38.39` la: `explēbis:` → `explēbis,`

306. **39:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.39.15` la: `cōgitāns,` → `cōgitāns`

307. **39:30** (punct) 2.4 no comma after et before the nested ubi clause
    **Apply:** `Job.39.30` la: `et,` → `et`

308. **40:4** (punct) 2.5 after ? a new sentence → capital
    **Apply:** `Job.40.4` la: `meam` → `Meam`

309. **40:8** (punct) 2.5 a second question, new sentence → capital
    **Apply:** `Job.40.8` la: `mē` → `Mē`

310. **40:9** (punct) 2.2 colon closing the sī clause before its main clause (40:10 ōrnāre) → ,
    **Apply:** `Job.40.9` la: `īdem:` → `īdem,`

311. **40:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.40.14` la: `ego,` → `ego`

312. **40:16** (punct) 2.4 no comma before et joining two phrases under one verb
    **Apply:** `Job.40.16` la: `lateribus,` → `lateribus`

313. **40:22** (punct) 2.2 verse-final colon leading into nothing (40:23 a new main clause) → ;
    **Apply:** `Job.40.22` la: `salicibus:` → `salicibus;`

314. **40:23** (punct) 2.4 no comma inside the ut clause before its accusative and infinitive; 2.3 ; before the next main clause tantum abest (as 41:10)
    **Apply:** `Job.40.23` la: `ut,` → `ut`
    **Apply:** `Job.40.23` la: `haustūrum, cōnfīdat,` → `haustūrum cōnfīdat;`

315. **41:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.41.4` la: `abdūcās:` → `abdūcās;`

316. **41:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Job.41.5` la: `puellīs:` → `puellīs;`

317. **41:7** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Job.41.7` la: `ēverriculum,` → `ēverriculum`

318. **41:8** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.41.8` la: `meminerīs,` → `meminerīs`

319. **41:11** (punct) 2.5 after ? a new sentence → capital
    **Apply:** `Job.41.11` la: `quod` → `Quod`

320. **41:12** (punct) 2.4 objects of one verb joined by -que and et: no commas
    **Apply:** `Job.41.12` la: `membra,` → `membra`
    **Apply:** `Job.41.12` la: `ratiōnem,` → `ratiōnem`

321. **41:13** (punct) 2.5 after ? a new question → capital
    **Apply:** `Job.41.13` la: `quis` → `Quis`

322. **41:25** (punct) 2.4 the ablative absolute marked off
    **Apply:** `Job.41.25` la: `commovente` → `commovente,`

323. **42:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Job.42.2` la: `“Sciō,` → `“Sciō`

324. **42:3** (punct) 2.2 two colons leading into nothing → ;; no comma after itaque before the nested relative; no commas round comparative quam without a verb
    **Apply:** `Job.42.3` la: `est:` → `est;`
    **Apply:** `Job.42.3` la: `itaque,` → `itaque`
    **Apply:** `Job.42.3` la: `intellegēbam:` → `intellegēbam;`
    **Apply:** `Job.42.3` la: `sunt,` → `sunt`
    **Apply:** `Job.42.3` la: `captū,` → `captū`

325. **42:7** (punct) 2.2 colon closing the postquam clause → ,
    **Apply:** `Job.42.7` la: `Jōva:` → `Jōva,`

326. **42:8** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Job.42.8` la: `taurōs,` → `taurōs`

327. **42:10** (punct) 2.4 the participle phrase marked off
    **Apply:** `Job.42.10` la: `Jōva` → `Jōva,`

328. **42:11** (punct) 2.4 no comma before et joining subjects of one verb
    **Apply:** `Job.42.11` la: `cognātæ,` → `cognātæ`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

329. **1:7** (para) 2.7 change of speaker inside the verse (Satan answers)
    **Apply:** `Job.1.7` la: `inquit.` → `inquit. \p`

330. **1:9** (para) 2.7 change of speaker (Satan)
    **Apply:** `Job.1.9` la: `\v 9` → `\p \v 9`

331. **2:2** (para) 2.7 change of speaker inside the verse (Satan answers)
    **Apply:** `Job.2.2` la: `ades?”` → `ades?” \p`

332. **2:6** (para) 2.7 change of speaker (the LORD)
    **Apply:** `Job.2.6` la: `\v 6` → `\p \v 6`

## Edge cases, for Nathan

**Decision:** accept all but item 336 (Nathan, 2026-12-16: "Accept them", on the recommendation below). Applied 2026-12-16; 336 rejected, 4:7 keeps its ?.

*Claude's recommendation (2026-12-16):* accept all but item 336. Most are punctuation that follows Castellio's sentence where the KJV's verse divides it (a question or a *cum* clause running on into the next verse: 338, 339, 347–351, 353, 356–358, 365–366, 369, 386–391, 394) and stanza breaks moved to where the Latin sentence and the NRSVue turn (341, 344–345, 354–355, 360, 362, 373, 375, 379, 381, 392–393). Item 363 *nummāria* harmonizes with Isaiah and Micah (Gaffiot *nummārius*); 384 *Rāmiā* follows the capitals of 28:16 *Ophīreō* and 28:19 *Æthiopicus* (standing items 221–222: the edition capitalizes *Æthiop-* 43 times of 44); 370–371 move *et quia festīnō* to 20:2, where the Hebrew and the BSB's line have it, without changing Castellio's word order. Reject 336: 4:7 is a rhetorical question after *recordāre*, which the BSB prints as a question (“Who, being innocent, has ever perished?”, the Hebrew’s מִי … וְאֵיפֹה); keep Castellio's ?.

Also for Nathan, not items here: (1) `data/review/job-orig-fixes.md`, 6:14 *deferunt* → *deserunt* in `text/orig/` (leaf 622 prints *deſerunt*; the edited text's *dēserunt* is standing item 1); recommended: accept. (2) 30:17 *īnfēstor*: the edition spells the word *īnfest-* about 100 times, *īnfēst-* four times (Job 30:17 and Jeremiah twice, Psalms once; Whitaker *īnfestō*, Gaffiot *īnfēstō*); recommended: leave for an edition-wide macron ruling. (3) Questions the readers left in their notes without rows (1:16–18 a paragraph per messenger, 3:20–23, 21:31–33, 24:12–13, 29:5–6, 34:2, 34:13–14, 42:3–4 quotation marks): recommended: leave as they are.

333. **1:22** (para) 2.7 \m → \p: narrator's verdict after Job's poem; NRSVue begins a paragraph here (edge)
    **Apply:** `Job.1.22` la: `\m \v 22` → `\p \v 22`

334. **2:3** (para,punct) 2.7 change of speaker (the LORD), high; after-? flag: the question runs on through the apposition virum … abstinentem, so ? moves to its end and the relative Quī begins the next sentence (as 1:8 ends its question at aliēnum), edge; 2.4 no comma before et ending the series
    **Apply:** `Job.2.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Job.2.3` la: `est?` → `est,`
    **Apply:** `Job.2.3` la: `religiōsum,` → `religiōsum`
    **Apply:** `Job.2.3` la: `abstinentem: quī` → `abstinentem? Quī`

335. **2:9** (para,punct) 2.7 new speaker (his wife), NRSVue breaks here, high; colon before a command it does not explain → ; (edge: could be read as a question, Castellio prints a statement)
    **Apply:** `Job.2.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Job.2.9` la: `tuā:` → `tuā;`

336. **4:7** (punct) 2.1 indirect questions (subjunctive after recordāre) lose ? (edge: rhetorical; keep ? if Nathan prefers)
    **Apply:** `Job.4.7` la: `sint?` → `sint.`

337. **4:18** (punct) 2.2 colon before nēdum → ; (edge: the colon could be read as leading to the conclusion)
    **Apply:** `Job.4.18` la: `īnsimulat:` → `īnsimulat;`

338. **7:12** (punct) edge: one question (H הֲיָם … אִם … כִּי); the ? inside the run become commas, the ut clause depends on it
    **Apply:** `Job.7.12` la: `sum?` → `sum,`
    **Apply:** `Job.7.12` la: `cētus?` → `cētus,`

339. **7:19** (punct) edge: dum clause belongs to the question (H עַד־בִּלְעִי); ? moved to its end
    **Apply:** `Job.7.19` la: `laxābis?` → `laxābis,`
    **Apply:** `Job.7.19` la: `salīvam.` → `salīvam?`

340. **8:6** (punct) high: ; after the sī clause and before the adeō ut clause (8:7) → ,; edge: participle phrase tuā causā permōtus marked off (jam taken with beābit)
    **Apply:** `Job.8.6` la: `es;` → `es,`
    **Apply:** `Job.8.6` la: `jam` → `jam,`
    **Apply:** `Job.8.6` la: `permōtus` → `permōtus,`
    **Apply:** `Job.8.6` la: `beābit;` → `beābit,`

341. **8:11** (para) edge: stanza break where the ancients' saying begins (NRSVue stanza 8:11–19)
    **Apply:** `Job.8.11` la: `\q1 \v 11` → `\b \q1 \v 11`

342. **9:10** (punct) 2.4 no comma before et joining words sharing facit; verse-final colon → . (9:11 Quī is the connective relative, God, beginning a sentence) (edge: the stop)
    **Apply:** `Job.9.10` la: `facit,` → `facit`
    **Apply:** `Job.9.10` la: `innumera:` → `innumera.`

343. **9:11** (punct) 2.5 capital Quī with 9:10's stop (edge); 2.2 colon between parallel clauses → ;
    **Apply:** `Job.9.11` la: `quī` → `Quī`
    **Apply:** `Job.9.11` la: `vidēbō:` → `vidēbō;`

344. **9:13** (para) stanza break moved from 9:14 to 9:13: the Latin turns here (new sentence after 9:12's question), the NRSVue breaks at 13
    **Apply:** `Job.9.13` la: `\q1 \v 13` → `\b \q1 \v 13`

345. **9:14** (para,punct) \b taken out: inside Castellio's sentence (9:13 ends with a comma), no NRSVue break; no comma inside nēdum ut
    **Apply:** `Job.9.14` la: `\b \q1 \v 14 nēdum,` → `\q1 \v 14 nēdum`

346. **9:21** (punct) concessive subjunctive (suppose I be blameless) before its main clause: colon → , (edge)
    **Apply:** `Job.9.21` la: `sim:` → `sim,`

347. **10:6** (punct) the question runs on into 10:7's cum clause, which has no main clause of its own: ? → , (edge, with 10:7)
    **Apply:** `Job.10.6` la: `animadvertās?` → `animadvertās,`

348. **10:7** (punct) 2.4 no comma before the accusative and infinitive; the cum clause ends 10:5-6's question (lowercase cum, ? at the end) (edge)
    **Apply:** `Job.10.7` la: `Cum sciās,` → `cum sciās`
    **Apply:** `Job.10.7` la: `dēfendat.` → `dēfendat?`

349. **10:15** (punct) 2.3 ; after the sī/sīn clauses → ,; 2.1 heu exclaims: ! and a capital Sīn (edge: ! versus ;)
    **Apply:** `Job.10.15` la: `nocēns; heu` → `nocēns, heu`
    **Apply:** `Job.10.15` la: `miserum:` → `miserum!`
    **Apply:** `Job.10.15` la: `sīn innocēns;` → `Sīn innocēns,`

350. **10:20** (punct) 2.3 ; after the cum clause → ,; the sentence runs on into 10:21's prius quam clause, which has no main clause of its own: . → , (edge, with 10:21)
    **Apply:** `Job.10.20` la: `brevis;` → `brevis,`
    **Apply:** `Job.10.20` la: `recipiam.` → `recipiam,`

351. **10:21** (punct) lowercase prius with 10:20's comma (edge)
    **Apply:** `Job.10.21` la: `Prius` → `prius`

352. **11:4** (punct) 2.4 no commas round dīcēs: the accusatives and infinitives are its object (edge: Castellio's commas treat it as a tag)
    **Apply:** `Job.11.4` la: `esse, dīcēs,` → `esse dīcēs`

353. **11:9** (punct) ruling 4B no comma in the short et … et pair; the cum clause has no main clause in 11:9: ; → , into 11:10's question (edge)
    **Apply:** `Job.11.9` la: `longior,` → `longior`
    **Apply:** `Job.11.9` la: `lātior;` → `lātior,`

354. **11:10** (para,punct) \b taken out (inside the sentence from 11:9; no NRSVue break); colon after the sī clauses → , (edge)
    **Apply:** `Job.11.10` la: `\b \q1 \v 10` → `\q1 \v 10`
    **Apply:** `Job.11.10` la: `congregābit:` → `congregābit,`

355. **11:19** (para) \b taken out: inside Castellio's sentence (11:18 ends with a comma), no NRSVue break
    **Apply:** `Job.11.19` la: `\b \q1 \v 19` → `\q1 \v 19`

356. **13:25** (punct) edge: one question runs 25–28 (ut … perscrībās … observēs, cum … exolēscam): ? moved to 28's end
    **Apply:** `Job.13.25` la: `stipulam?` → `stipulam,`

357. **13:27** (punct) no comma after ac before the ablative absolute (high); edge: colon → , (the question runs on to 28)
    **Apply:** `Job.13.27` la: `ac,` → `ac`
    **Apply:** `Job.13.27` la: `dēfīniēns:` → `dēfīniēns,`

358. **13:28** (punct,para) edge: \b out (inside Castellio's sentence; NRSVue no break); the question of 25 closes here
    **Apply:** `Job.13.28` la: `\b \q1 \v 28` → `\q1 \v 28`
    **Apply:** `Job.13.28` la: `corrōdit.` → `corrōdit?`

359. **15:14** (punct) edge: the second ut clause belongs to the same question (Hebrew וְכִי): ? → , (or Ut capitalized as its own question?)
    **Apply:** `Job.15.14` la: `sit?` → `sit,`

360. **15:17** (punct,para) no comma after et before the nested clause (high); edge: \b added (NRSVue break; the Latin turns to his teaching)
    **Apply:** `Job.15.17` la: `\q1 \v 17` → `\b \q1 \v 17`
    **Apply:** `Job.15.17` la: `et,` → `et`

361. **15:19** (punct) edge: what he will narrate follows in 15:20 (impius … torquētur): , → colon
    **Apply:** `Job.15.19` la: `peregrīnīs,` → `peregrīnīs:`

362. **15:20** (para) edge: \b out (inside Castellio's sentence of 17–20; NRSVue no break; break moved to 17)
    **Apply:** `Job.15.20` la: `\b \q1 \v 20` → `\q1 \v 20`

363. **15:34** (form) edge: numāria (print numaria, kept in phase 2, Job.forms.tsv) vs Gaffiot nummārius, which Isa and Mic use; harmonize?
    **Apply:** `Job.15.34` la: `numāria` → `nummāria`

364. **16:2** (punct) edge: a new sentence after inquit (the first sentence complete)
    **Apply:** `Job.16.2` la: `inquit:` → `inquit.`
    **Apply:** `Job.16.2` la: `“molestī` → `“Molestī`

365. **16:16** (punct) edge: 16:17's cum clause has no main clause; joined to 16:16
    **Apply:** `Job.16.16` la: `lūmina.` → `lūmina,`

366. **16:17** (punct) edge: the concessive cum clause closes 16:16's sentence: lowercase, ? → .
    **Apply:** `Job.16.17` la: `Cum` → `cum`
    **Apply:** `Job.16.17` la: `precibus?` → `precibus.`

367. **17:8** (punct) 2.4 participle phrase marked off; no comma between the subject probī et īnsontēs and its object sē (edge: the participle could be read as attributive)
    **Apply:** `Job.17.8` la: `hoc` → `hoc,`
    **Apply:** `Job.17.8` la: `īnsontēs,` → `īnsontēs`

368. **18:2** (punct) edge: a new sentence after inquit (the first sentence complete), as 16:2
    **Apply:** `Job.18.2` la: `inquit:` → `inquit.`
    **Apply:** `Job.18.2` la: `“intellegite,` → `“Intellegite,`

369. **19:22** (punct) edge: after-? flag; carne meā īnsatiābilēs is no sentence of its own but describes vōs in the same question → comma (else capital Carne)
    **Apply:** `Job.19.22` la: `Deus?` → `Deus,`

370. **20:2** (punct,move) **Words changed without a slip or form kind.** 2.2 colon leading into nothing → ;; edge (move): et quia festīnō to 20:2, where the Hebrew has וּבַעֲבוּר חוּשִׁי בִי and the BSB its second line (20:3 now opens with a \q2 before its \q1)
    **Apply:** `Job.20.2` la: `meæ:` → `meæ; \q2 et quia festīnō,`

371. **20:3** (move) **Words changed without a slip or form kind.** edge (move): et quia festīnō to 20:2 (with 20:2's row)
    **Apply:** `Job.20.3` la: `\q2 \v 3 et quia festīnō, \q1` → `\q1 \v 3`

372. **21:19** (punct) 2.2 colon leading into nothing (21:20 remūnerētur is a new jussive, not an explanation) → ;
    **Apply:** `Job.21.19` la: `nātīs:` → `nātīs;`

373. **22:4** (para)  removed: it falls inside the sentence of 22:2–4 (aut quasi…), the NRSVue has no break here
    **Apply:** `Job.22.4` la: `\b \q1 \v 4` → `\q1 \v 4`

374. **22:21** (punct) brackets round the aside mihi crēde → commas (edge by convention)
    **Apply:** `Job.22.21` la: `(mihi crēde,)` → `mihi crēde,`

375. **24:22** (para)  removed: it falls inside the sentence of 24:20–22 (improbī, quī …, trahuntque)
    **Apply:** `Job.24.22` la: `\b \q1 \v 22` → `\q1 \v 22`

376. **26:2** (punct) edge: new sentence after inquit (first sentence complete), colon → . and capital; high: parenthetical crēdō marked off
    **Apply:** `Job.26.2` la: `inquit:` → `inquit.`
    **Apply:** `Job.26.2` la: `“imbēcillum crēdō` → `“Imbēcillum, crēdō,`

377. **26:10** (punct) 2.2 colon leading into nothing → . (26:11 a connecting relative, like 26:12 Cujus, 26:13 Quī)
    **Apply:** `Job.26.10` la: `dēficiant:` → `dēficiant.`

378. **26:11** (punct) 2.5 capital for the connecting relative after 26:10's new full stop
    **Apply:** `Job.26.11` la: `quō` → `Quō`

379. **28:9** (para) stanza break: NRSVue breaks here, the Latin returns to the miners after 28:8's full stop (NRSVue's 28:7 break falls inside Castellio's sentence, not taken)
    **Apply:** `Job.28.9` la: `\q1 \v 9` → `\b \q1 \v 9`

380. **28:22** (punct) high: no comma before the acc. + inf.; edge: colon → . (contrast with 28:23, where the NRSVue breaks)
    **Apply:** `Job.28.22` la: `dīcunt,` → `dīcunt`
    **Apply:** `Job.28.22` la: `fāmam:` → `fāmam.`

381. **28:23** (para,punct) edge: stanza break as the NRSVue, capital after 28:22's new stop; high: ; before the dependent utpote quī (28:24) → ,
    **Apply:** `Job.28.23` la: `\q1 \v 23 quā` → `\b \q1 \v 23 Quā`
    **Apply:** `Job.28.23` la: `Deus;` → `Deus,`

382. **29:10** (punct) colon before quippe cum + subjunctive (29:11), a dependent clause → , (as quippe quī keeps its comma); edge as the brief also says ; before quippe
    **Apply:** `Job.29.10` la: `lingua:` → `lingua,`

383. **31:35** (punct) high: mid-verse colon leading into nothing → ;. edge: verse-final colon → ; before 31:36's affirmative nē (= nae, Hebrew 'surely I would carry it'), a new main clause
    **Apply:** `Job.31.35` la: `audiat:` → `audiat;`
    **Apply:** `Job.31.35` la: `meō:` → `meō;`

384. **32:2** (punct,form) high: no comma before comparative quam. edge: detached apposition Barachēlis fīlius Būzīta marked off (as Jōhannēs, Zebedæī fīlius); form: rāmiā → Rāmiā, adjective from the name Ram (cf. Hīrāmicā 1 Kgs 10:22), case slip?
    **Apply:** `Job.32.2` la: `Elīus` → `Elīus,`
    **Apply:** `Job.32.2` la: `rāmiā,` → `Rāmiā,`
    **Apply:** `Job.32.2` la: `contenderet,` → `contenderet`

385. **32:5** (punct) high: colon after the cum clause before the main clause → ,; the speech heading ends in a colon, the speech opening at 32:6 (as 4:1 verba fēcit in hanc sententiam:). edge: apposition marked off as 32:2
    **Apply:** `Job.32.5` la: `Elīus` → `Elīus,`
    **Apply:** `Job.32.5` la: `contrādīcerent:` → `contrādīcerent,`
    **Apply:** `Job.32.5` la: `fēcit.` → `fēcit:`

386. **34:7** (punct) 2.5 after ?: quī begins a new sentence (connecting relative, runs to 34:9); edge: or one question with ? at 34:9
    **Apply:** `Job.34.7` la: `quī` → `Quī`

387. **35:10** (punct) 2.5 after ?: the relatives of 35:10–11 belong to the one question ending at 35:11; inner ? → , (edge)
    **Apply:** `Job.35.10` la: `noster?` → `noster,`

388. **37:22** (punct) 2.4 the Cum clause of 37:21 has no main clause until Deī terribilis est majestās; full stop → , (1738 prints the stop; edge)
    **Apply:** `Job.37.22` la: `aurō.` → `aurō,`

389. **38:12** (punct) 2.5 new question after ? → Suum (high); the final ? → , since 38:13's ut clause depends on adsignāstī and the question ends there (edge)
    **Apply:** `Job.38.12` la: `suum` → `Suum`
    **Apply:** `Job.38.12` la: `adsignāstī?` → `adsignāstī,`

390. **38:26** (punct) inner ? → , : the gerunds of 38:27 continue the same question (edge)
    **Apply:** `Job.38.26` la: `hominēs?` → `hominēs,`

391. **38:27** (punct) 2.5 continuation of 38:25's question → lowercase (with 38:26; edge)
    **Apply:** `Job.38.27` la: `Inculta` → `inculta`

392. **41:9** (para) 2.7 the stanza break stood inside Castellio's sentence (41:8 ends with a comma, 1738 too); \b moved to 41:10
    **Apply:** `Job.41.9` la: `\b \q1 \v 9` → `\q1 \v 9`

393. **41:10** (para) 2.7 \b from 41:9: 1738 begins its chapter 41 here (leaf 645 col 1 line 71), the sentence's start
    **Apply:** `Job.41.10` la: `\q1 \v 10` → `\b \q1 \v 10`

394. **41:14** (punct) after ?: ejus dentibus … circumdatīs is an ablative absolute hanging on the question, not a sentence; ? → , and the ? at its end (1738 prints ? … circumdatis.)
    **Apply:** `Job.41.14` la: `aperiat?` → `aperiat,`
    **Apply:** `Job.41.14` la: `circumdatīs.` → `circumdatīs?`

395. **42:9** (para) 2.7 narrative after the speech stays with it (NRSVue 42:7–9 one paragraph; 1738 none); \p removed
    **Apply:** `Job.42.9` la: `\p \v 9` → `\v 9`

396. **42:12** (para,punct) 2.4 no comma before et in A, B, C et D (high); \p removed: 42:12 goes on from 42:10–11's restoration, NRSVue 42:10–17 one paragraph, 1738 none (edge)
    **Apply:** `Job.42.12` la: `\p \v 12` → `\v 12`
    **Apply:** `Job.42.12` la: `juga,` → `juga`
