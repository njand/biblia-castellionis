# Hos: the final audit's changes

Built by `python -m pipeline audit Hos --proposals` from the readers' verses (`data/review/audit/Hos/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:6** (form,punct) decision 18 sæp-; verse-final colon → , (the ut clause runs on in 2:7)
    **Apply:** `Hos.2.6` la: `sēpī obsēpiam,` → `sæpī obsæpiam,`
    **Apply:** `Hos.2.6` la: `inveniat:` → `inveniat,`

2. **10:6** (form,punct) dative Jarebō (2nd decl., cf. 5:13 Jarebum); colon → ;
    **Apply:** `Hos.10.6` la: `Jarebo:` → `Jarebō;`

3. **14:9** (form,punct) decision 37 intelleg-; ; before nam; colon → ;
    **Apply:** `Hos.14.9` la: `intelliget` → `intelleget`
    **Apply:** `Hos.14.9` la: `cognōscet:` → `cognōscet;`
    **Apply:** `Hos.14.9` la: `viæ:` → `viæ;`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **12:4** (note) note before the comma
    **Apply:** `Hos.12.4` la: `supplicantem,\f` → `supplicantem\f`
    **Apply:** `Hos.12.4` la: `angelum.\f*` → `angelum.\f*,`

5. **13:14** (note,punct) colons → ; (and ; at the turn to erō); N: the Vulgate reads ero mors tua, o mors; only the Greek has the reading Paul follows, so Versiōnēs antīquæ habent → Græcē est (as the Daniel 3:1 note; reader 1 asked)
    **Apply:** `Hos.13.14` la: `vindicābō,` → `vindicābō;`
    **Apply:** `Hos.13.14` la: `mors:` → `mors;`
    **Apply:** `Hos.13.14` la: `Versiōnēs antīquæ habent` → `Græcē est`
    **Apply:** `Hos.13.14` la: `15:55).\f*:` → `15:55).\f*;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

6. **1:2** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.1.2` la: `meretrīciōs:` → `meretrīciōs,`

7. **1:3** (punct) 2.4 bare participle, no comma subject-verb; verse-final colon → , (relative dē quō follows)
    **Apply:** `Hos.1.3` la: `gravidāta,` → `gravidāta`
    **Apply:** `Hos.1.3` la: `peperit:` → `peperit,`

8. **1:4** (punct) 2.2 ; before nam
    **Apply:** `Hos.1.4` la: `Jezrælem,` → `Jezrælem;`

9. **1:6** (punct) 2.3 ; after the cum clause → ,
    **Apply:** `Hos.1.6` la: `peperisset;` → `peperisset,`

10. **1:8** (punct) 2.4 no comma subject-verb; ; after cum clause → ,
    **Apply:** `Hos.1.8` la: `conjūnx,` → `conjūnx`
    **Apply:** `Hos.1.8` la: `peperisset;` → `peperisset,`

11. **1:9** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.1.9` la: `Nopopulmeum:` → `Nopopulmeum,`

12. **1:10** (punct) 2.2 colon → ;; 2.4 quod clause marked off
    **Apply:** `Hos.1.10` la: `innumerābilis:` → `innumerābilis;`
    **Apply:** `Hos.1.10` la: `eō` → `eō,`
    **Apply:** `Hos.1.10` la: `populus` → `populus,`

13. **2:2** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.2.2` la: `objūrgāte:` → `objūrgāte,`

14. **2:7** (punct) colon between the ut clauses → ,; ; before nam; no comma before comparative quam
    **Apply:** `Hos.2.7` la: `adsequātur:` → `adsequātur,`
    **Apply:** `Hos.2.7` la: `priōrem:` → `priōrem;`
    **Apply:** `Hos.2.7` la: `agēbātur,` → `agēbātur`

15. **2:8** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `Hos.2.8` la: `nescit,` → `nescit`

16. **2:13** (punct) 2.4 no comma after the conjunction before the participle phrase
    **Apply:** `Hos.2.13` la: `et,` → `et`

17. **2:18** (punct) 2.4 no comma after et before the ablative absolute; none before atque in A, B atque C
    **Apply:** `Hos.2.18` la: `et,` → `et`
    **Apply:** `Hos.2.18` la: `gladiīs,` → `gladiīs`

18. **2:19** (punct) 2.4 none before ac in the series; colon leading to nothing → ;
    **Apply:** `Hos.2.19` la: `pietāte,` → `pietāte`
    **Apply:** `Hos.2.19` la: `dēspondēbō:` → `dēspondēbō;`

19. **3:2** (punct) 2.4 no comma before et joining objects, none between object and verb
    **Apply:** `Hos.3.2` la: `corō, et` → `corō et`
    **Apply:** `Hos.3.2` la: `corō, conciliāverim,` → `corō conciliāverim,`

20. **3:5** (punct) 2.4 et joins two objects of one verb
    **Apply:** `Hos.3.5` la: `Jōvam,` → `Jōvam`

21. **4:1** (punct) ; before nam; colon before quoniam → ,
    **Apply:** `Hos.4.1` la: `Isrāēlītæ:` → `Isrāēlītæ;`
    **Apply:** `Hos.4.1` la: `incolīs:` → `incolīs,`

22. **4:3** (punct) 2.4 -que joins two words, no comma
    **Apply:** `Hos.4.3` la: `bēstiīs,` → `bēstiīs`

23. **4:4** (punct) 2.3 colon before cum clause → ,
    **Apply:** `Hos.4.4` la: `reprehendat:` → `reprehendat,`

24. **4:7** (punct) colon leading to nothing → ;
    **Apply:** `Hos.4.7` la: `dēlinquunt:` → `dēlinquunt;`

25. **4:10** (punct) 2.3 colon before quia → ,
    **Apply:** `Hos.4.10` la: `prōpāgentur:` → `prōpāgentur,`

26. **4:11** (punct) 2.4 et joins subjects of one verb
    **Apply:** `Hos.4.11` la: `Venus,` → `Venus`

27. **4:12** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `Hos.4.12` la: `ut,` → `ut`

28. **4:13** (punct) ruling 4B et … et list of single words
    **Apply:** `Hos.4.13` la: `rōbore,` → `rōbore`
    **Apply:** `Hos.4.13` la: `pōpulō,` → `pōpulō`

29. **4:14** (punct) 4B vel … vel; colon before quippe cum → ,; colon → ; before itaque
    **Apply:** `Hos.4.14` la: `scortātās,` → `scortātās`
    **Apply:** `Hos.4.14` la: `animadvertam:` → `animadvertam,`
    **Apply:** `Hos.4.14` la: `sacrificētis:` → `sacrificētis;`

30. **4:15** (punct) vocative marked off; ; after the sī clause → ,; colons leading to nothing → ; and , in the list of prohibitions
    **Apply:** `Hos.4.15` la: `tū Isrāēlīta;` → `tū, Isrāēlīta,`
    **Apply:** `Hos.4.15` la: `Jūdæus:` → `Jūdæus;`
    **Apply:** `Hos.4.15` la: `Galgala:` → `Galgala,`

31. **4:17** (punct) colon leading to nothing → ;
    **Apply:** `Hos.4.17` la: `Ephrāimīta:` → `Ephrāimīta;`

32. **5:1** (punct) vocatives marked off; ; before nam
    **Apply:** `Hos.5.1` la: `hoc` → `hoc,`
    **Apply:** `Hos.5.1` la: `attendite` → `attendite,`
    **Apply:** `Hos.5.1` la: `et rēgia domus auscultāte:` → `et, rēgia domus, auscultāte;`

33. **5:3** (punct) vocative marked off
    **Apply:** `Hos.5.3` la: `meretrīcāris` → `meretrīcāris,`

34. **5:8** (punct) colon leading to nothing → ;
    **Apply:** `Hos.5.8` la: `sublīmī:` → `sublīmī;`

35. **5:10** (punct) 2.4 no comma between verb and complement
    **Apply:** `Hos.5.10` la: `prīncipēs,` → `prīncipēs`

36. **5:11** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.5.11` la: `suppliciō:` → `suppliciō,`

37. **5:13** (punct) ; after the cum clause → ,; colon → ; before sed
    **Apply:** `Hos.5.13` la: `vulnus;` → `vulnus,`
    **Apply:** `Hos.5.13` la: `rēgem:` → `rēgem;`

38. **5:14** (punct) colon leading to nothing → ;
    **Apply:** `Hos.5.14` la: `abībō:` → `abībō;`

39. **6:1** (punct) ; before nam; 4B et … et; colons → ;
    **Apply:** `Hos.6.1` la: `Jōvam:` → `Jōvam;`
    **Apply:** `Hos.6.1` la: `rapuit,` → `rapuit`
    **Apply:** `Hos.6.1` la: `sānābit:` → `sānābit;`
    **Apply:** `Hos.6.1` la: `sauciāvit,` → `sauciāvit`
    **Apply:** `Hos.6.1` la: `cūrābit:` → `cūrābit;`

40. **6:2** (punct) verse-final colon leading to nothing → ;
    **Apply:** `Hos.6.2` la: `vīvēmus:` → `vīvēmus;`

41. **6:5** (punct) verse-final colon before quandoquidem clause → ,
    **Apply:** `Hos.6.5` la: `lūx:` → `lūx,`

42. **6:6** (punct) 2.4 no comma before comparative quam
    **Apply:** `Hos.6.6` la: `malō,` → `malō`
    **Apply:** `Hos.6.6` la: `cognitiōnem,` → `cognitiōnem`

43. **6:7** (punct) 2.4 comparison opened by a comma is closed by one
    **Apply:** `Hos.6.7` la: `Ādamus` → `Ādamus,`

44. **6:8** (punct) verse-final colon, estque follows → ;
    **Apply:** `Hos.6.8` la: `callida:` → `callida;`

45. **6:11** (punct) vocative marked off
    **Apply:** `Hos.6.11` la: `quoque Jūdæe` → `quoque, Jūdæe,`

46. **7:2** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `Hos.7.2` la: `animīs,` → `animīs`

47. **7:6** (punct) colon leading to nothing → ;
    **Apply:** `Hos.7.6` la: `īnsidiīs:` → `īnsidiīs;`

48. **7:7** (punct) colon leading to nothing → ;
    **Apply:** `Hos.7.7` la: `gubernātōrēs:` → `gubernātōrēs;`

49. **7:9** (punct) colons → ;
    **Apply:** `Hos.7.9` la: `sentit: \q1` → `sentit; \q1`
    **Apply:** `Hos.7.9` la: `cōnspergitur, \q2 et tamen nōn sentit:` → `cōnspergitur, \q2 et tamen nōn sentit;`

50. **7:10** (punct) verse-final colon, suntque follows → ;
    **Apply:** `Hos.7.10` la: `requīrunt:` → `requīrunt;`

51. **7:11** (punct) verse-final colon before the relative quōs → ,
    **Apply:** `Hos.7.11` la: `adeunt:` → `adeunt,`

52. **7:14** (punct) verse-final colon → ;
    **Apply:** `Hos.7.14` la: `recēdunt:` → `recēdunt;`

53. **7:16** (punct) colon leading to nothing → ;
    **Apply:** `Hos.7.16` la: `nēquidquam:` → `nēquidquam;`

54. **8:3** (punct) colon → ;
    **Apply:** `Hos.8.3` la: `bonum:` → `bonum;`

55. **8:4** (punct) colons → ;
    **Apply:** `Hos.8.4` la: `mē: \q2` → `mē; \q2`
    **Apply:** `Hos.8.4` la: `mē: \q1` → `mē; \q1`

56. **8:6** (punct) ; before nam
    **Apply:** `Hos.8.6` la: `deus:` → `deus;`

57. **8:7** (punct) colon → ;; colon before the aut-phrase continuing the participle → ,
    **Apply:** `Hos.8.7` la: `tempestātem:` → `tempestātem;`
    **Apply:** `Hos.8.7` la: `farīnam:` → `farīnam,`

58. **8:10** (punct) 2.3 ; after the etiamsī clause → ,
    **Apply:** `Hos.8.10` la: `condūxerint;` → `condūxerint,`

59. **8:11** (punct) colon → ;
    **Apply:** `Hos.8.11` la: `peccandum:` → `peccandum;`

60. **8:13** (punct) colon before relative → ,; et joins two participles of one verb; verse-final colon → ;
    **Apply:** `Hos.8.13` la: `comeduntque:` → `comeduntque,`
    **Apply:** `Hos.8.13` la: `recordātūrus,` → `recordātūrus`
    **Apply:** `Hos.8.13` la: `Ægyptum:` → `Ægyptum;`

61. **8:14** (punct) 2.3 colon after the cum clause → ,
    **Apply:** `Hos.8.14` la: `mūnītās:` → `mūnītās,`

62. **9:2** (punct) verse-final colon → ;
    **Apply:** `Hos.9.2` la: `mentiētur:` → `mentiētur;`

63. **9:4** (punct) ; before nam
    **Apply:** `Hos.9.4` la: `polluuntur:` → `polluuntur;`

64. **9:7** (punct) colon → ;
    **Apply:** `Hos.9.7` la: `diēs:` → `diēs;`

65. **9:8** (punct) verse-final colon → ;
    **Apply:** `Hos.9.8` la: `Deī:` → `Deī;`

66. **9:9** (punct) no comma before comparative quam; colon → ;
    **Apply:** `Hos.9.9` la: `sunt,` → `sunt`
    **Apply:** `Hos.9.9` la: `tempore:` → `tempore;`

67. **9:11** (punct) none before et in A, B et C; verse-final colon → ;
    **Apply:** `Hos.9.11` la: `ventre,` → `ventre`
    **Apply:** `Hos.9.11` la: `conceptū:` → `conceptū;`

68. **9:12** (punct) ; before nam
    **Apply:** `Hos.9.12` la: `tollam:` → `tollam;`

69. **9:14** (punct) vocative marked off; 4B et … et
    **Apply:** `Hos.9.14` la: `iīs Jōva,` → `iīs, Jōva,`
    **Apply:** `Hos.9.14` la: `sterilem,` → `sterilem`

70. **9:15** (punct) ; before nam
    **Apply:** `Hos.9.15` la: `Galgalīs:` → `Galgalīs;`

71. **9:16** (punct) colon → ;
    **Apply:** `Hos.9.16` la: `ferent:` → `ferent;`

72. **10:1** (punct) colons → ;
    **Apply:** `Hos.10.1` la: `ēdit:` → `ēdit;`
    **Apply:** `Hos.10.1` la: `ārās:` → `ārās;`

73. **10:2** (punct) colon → ;
    **Apply:** `Hos.10.2` la: `commissūrī:` → `commissūrī;`

74. **10:3** (punct) colon → ; (the quoniam clause belongs to the question after it)
    **Apply:** `Hos.10.3` la: `rēge:` → `rēge;`

75. **10:4** (punct) colon → ;
    **Apply:** `Hos.10.4` la: `ferientēs:` → `ferientēs;`

76. **10:13** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.10.13` la: `mendāciī:` → `mendāciī,`

77. **11:2** (punct) colon → ;
    **Apply:** `Hos.11.2` la: `cōnspectū:` → `cōnspectū;`

78. **11:3** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `Hos.11.3` la: `nesciunt,` → `nesciunt`

79. **11:4** (punct) verse-final colon before quasi clause → ,
    **Apply:** `Hos.11.4` la: `pābulum:` → `pābulum,`

80. **11:5** (punct) colon → ; before sed
    **Apply:** `Hos.11.5` la: `habitūrī:` → `habitūrī;`

81. **11:8** (punct) 2.5 capitals after ? (separate questions); verse-final colon → ;
    **Apply:** `Hos.11.8` la: `\q2 ut tē` → `\q2 Ut tē`
    **Apply:** `Hos.11.8` la: `\q1 ut tē` → `\q1 Ut tē`
    **Apply:** `Hos.11.8` la: `tē adficiam` → `Tē adficiam`
    **Apply:** `Hos.11.8` la: `permoveor:` → `permoveor;`

82. **11:9** (punct) colon before quippe cum → ,
    **Apply:** `Hos.11.9` la: `convertam:` → `convertam,`

83. **11:10** (punct) ; before enim-clause
    **Apply:** `Hos.11.10` la: `rūgientem:` → `rūgientem;`

84. **11:11** (punct) colon → ;
    **Apply:** `Hos.11.11` la: `terrā:` → `terrā;`

85. **12:1** (punct) colon → ;
    **Apply:** `Hos.12.1` la: `perniciem:` → `perniciem;`

86. **12:7** (punct) verse-final colon → ;
    **Apply:** `Hos.12.7` la: `fraudāre:` → `fraudāre;`

87. **12:8** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `Hos.12.8` la: `Ephrāimīta,` → `Ephrāimīta`

88. **12:9** (punct) apposition marked off; verse-final colon → ;
    **Apply:** `Hos.12.9` la: `ego` → `ego,`
    **Apply:** `Hos.12.9` la: `diēbus:` → `diēbus;`

89. **12:14** (punct) colon → ;
    **Apply:** `Hos.12.14` la: `Dominum:` → `Dominum;`

90. **13:3** (punct) 2.4 no comma between verb and complement
    **Apply:** `Hos.13.3` la: `erunt,` → `erunt`

91. **13:4** (punct) colon → ;
    **Apply:** `Hos.13.4` la: `est:` → `est;`

92. **13:6** (punct) colon → ;
    **Apply:** `Hos.13.6` la: `extulērunt:` → `extulērunt;`

93. **13:7** (punct) no comma between verb and complement; verse-final colon → ;
    **Apply:** `Hos.13.7` la: `erō,` → `erō`
    **Apply:** `Hos.13.7` la: `Assyriæ:` → `Assyriæ;`

94. **13:8** (punct) colon → ,; no comma after et before the ablative absolute
    **Apply:** `Hos.13.8` la: `ursus:` → `ursus,`
    **Apply:** `Hos.13.8` la: `et,` → `et`

95. **13:12** (punct) verse-final colon → ;
    **Apply:** `Hos.13.12` la: `est:` → `est;`

96. **13:13** (punct) colon → ; before sed
    **Apply:** `Hos.13.13` la: `īnsipiēns:` → `īnsipiēns;`

97. **13:16** (punct) colons → ;
    **Apply:** `Hos.13.16` la: `dēfēcerit:` → `dēfēcerit;`
    **Apply:** `Hos.13.16` la: `cadent:` → `cadent;`

98. **14:1** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Hos.14.1` la: `tuum:` → `tuum,`

99. **14:3** (punct) 2.3 ; before cum clause → ,
    **Apply:** `Hos.14.3` la: `manuum;` → `manuum,`

100. **14:4** (punct) ; before quippe (no verb: not quippe quī)
    **Apply:** `Hos.14.4` la: `amāns:` → `amāns;`

101. **14:5** (punct) no comma verb-complement; colon → ;
    **Apply:** `Hos.14.5` la: `Isrāēlītæ,` → `Isrāēlītæ`
    **Apply:** `Hos.14.5` la: `quīdam:` → `quīdam;`

102. **14:7** (punct) colon → ;; no comma verb-complement
    **Apply:** `Hos.14.7` la: `pullulāscent:` → `pullulāscent;`
    **Apply:** `Hos.14.7` la: `erit,` → `erit`

103. **14:8** (punct) colon → ;
    **Apply:** `Hos.14.8` la: `respiciam:` → `respiciam;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 8: colons that lead into nothing or into a relative (4:6, 7:4, 10:5), *!* after *væ* (7:13), brackets turned to commas (9:6, 9:13, 10:5), the comma closing *“Obruite nōs,”* (10:8), and 13:10 read as one question.

Words checked and kept: 2:4 *miserer*; 10:11 *vitula, ego trītūrāre amāns* (1738's comma, leaf 1027 col 1 l.78; the Hebrew has the heifer love threshing): for Nathan's later reading. The 14:2 note, corrected the same way as 13:14's after this file was applied: `hos-audit-note14-2.md`.

104. **4:6** (punct) colons → ; (the first could be read as announcing the reason: edge)
    **Apply:** `Hos.4.6` la: `īnscītiā:` → `īnscītiā;`
    **Apply:** `Hos.4.6` la: `rejiciam:` → `rejiciam;`

105. **7:4** (punct) colon before the relative → , (a connective relative: ; also possible)
    **Apply:** `Hos.7.4` la: `furnus:` → `furnus,`

106. **7:13** (punct) ! after the væ exclamation, connective Quī capital (edge); verse-final colon → ;
    **Apply:** `Hos.7.13` la: `rebellent:` → `rebellent!`
    **Apply:** `Hos.7.13` la: `quī,` → `Quī,`
    **Apply:** `Hos.7.13` la: `loquuntur:` → `loquuntur;`

107. **9:6** (punct) brackets round the aside → commas (edge); colons → ;
    **Apply:** `Hos.9.6` la: `(ut` → `ut`
    **Apply:** `Hos.9.6` la: `sciātur,)` → `sciātur,`
    **Apply:** `Hos.9.6` la: `sepeliet:` → `sepeliet;`
    **Apply:** `Hos.9.6` la: `urtīca:` → `urtīca;`

108. **9:13** (punct) brackets round the aside → commas (edge)
    **Apply:** `Hos.9.13` la: `(ut videō,)` → `ut videō,`

109. **10:5** (punct) bracketed relative → commas; colon → , (suīsque … flāminibus continues the ablative absolute) (edge)
    **Apply:** `Hos.10.5` la: `populō:` → `populō,`
    **Apply:** `Hos.10.5` la: `(quī` → `quī`
    **Apply:** `Hos.10.5` la: `exsultābant,)` → `exsultābant,`

110. **10:8** (punct,quote) no comma before ac joining two subjects; colon → ;; ”: between the two speeches → ,” (edge)
    **Apply:** `Hos.10.8` la: `Isrāēlītārum:` → `Isrāēlītārum;`
    **Apply:** `Hos.10.8` la: `spīnæ,` → `spīnæ`
    **Apply:** `Hos.10.8` la: `tribulī:` → `tribulī;`
    **Apply:** `Hos.10.8` la: `nōs”:` → `nōs,”`

111. **13:10** (punct) one question (Ubi … rēx … tuīque gubernātōrēs): one ? (edge)
    **Apply:** `Hos.13.10` la: `servet?` → `servet,`
