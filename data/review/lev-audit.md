# Lev: the final audit's changes

Built by `python -m pipeline audit Lev --proposals` from the readers' verses (`data/review/audit/Lev/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **25:22** (slip) S: 1726 seretis, Hebrew וּזְרַעְתֶּם 'you shall sow'; 1738 read feretis (long ſ read as f?), 1750 OCR feretis; page to check; 1738 leaf 183 line 14 prints ſeretis (crop 1738-lev25-22), 1573 ſeretis: OCR misreading (Claude)
    **Apply:** `Lev.25.22` la: `ferētis,` → `serētis,`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **11:20** (para,quote) new subject (winged creeping things), NRSVue break (1738 ¶ at 21, the exception); speech reopens
    **Apply:** `Lev.11.20` la: `\v 20 Omnia` → `\p \v 20 “Omnia`

3. **11:46** (para,quote) the closing summary, NRSVue break; speech reopens
    **Apply:** `Lev.11.46` la: `\v 46 Et` → `\p \v 46 “Et`

4. **17:8** (para,quote) new law (burnt offering at the tent); NRSVue para at 8; speech reopens
    **Apply:** `Lev.17.8` la: `\v 8 Atque` → `\p \v 8 “Atque`

5. **17:13** (para,quote,punct) new case (game); NRSVue para at 13; no comma before aut joining words
    **Apply:** `Lev.17.13` la: `\v 13 Quod` → `\p \v 13 “Quod`
    **Apply:** `Lev.17.13` la: `aliquam,` → `aliquam`

6. **18:10** (para,quote,punct) NRSVue groups 6–18 (one subject, incest): no break; tum … tum short phrases; colon before nam → ;
    **Apply:** `Lev.18.10` la: `\p \v 10 “Neptis` → `\v 10 Neptis`
    **Apply:** `Lev.18.10` la: `fīliō,` → `fīliō`
    **Apply:** `Lev.18.10` la: `dētegitō:` → `dētegitō;`

7. **18:13** (para,quote,punct) NRSVue groups 6–18: no break; comma before nam → ;
    **Apply:** `Lev.18.13` la: `\p \v 13 “Māterteræ` → `\v 13 Māterteræ`
    **Apply:** `Lev.18.13` la: `dētegitō,` → `dētegitō;`

8. **18:17** (para,quote,punct) NRSVue groups 6–18: no break; no comma before et joining phrases with one verb; colon before nam → ;
    **Apply:** `Lev.18.17` la: `\p \v 17 “Cum muliere,` → `\v 17 Cum muliere`
    **Apply:** `Lev.18.17` la: `habeās:` → `habeās;`

9. **19:5** (para,quote,punct) new subject (peace offering); NRSVue para at 5; comma closes the sī clause after Castellio's bracket
    **Apply:** `Lev.19.5` la: `\v 5 Quod` → `\p \v 5 “Quod`
    **Apply:** `Lev.19.5` la: `faciētis)` → `faciētis),`

10. **19:11** (para,quote,punct) NRSVue para at 11, after the refrain; asyndetic commands: colons → ;
    **Apply:** `Lev.19.11` la: `\v 11 Nē fūrāminī:` → `\p \v 11 “Nē fūrāminī;`
    **Apply:** `Lev.19.11` la: `fallitōte:` → `fallitōte;`
    **Apply:** `Lev.19.11` la: `aliī:` → `aliī;`

11. **19:13** (para,quote) NRSVue para at 13, after the refrain Ego Jōva
    **Apply:** `Lev.19.13` la: `\v 13 Nē` → `\p \v 13 “Nē`

12. **19:15** (para,quote,punct) NRSVue para at 15 (justice); colon → ; (contrast)
    **Apply:** `Lev.19.15` la: `\v 15 Inīquum` → `\p \v 15 “Inīquum`
    **Apply:** `Lev.19.15` la: `adsentātor:` → `adsentātor;`

13. **19:17** (para,quote) NRSVue para at 17, after the refrain Ego Jōva
    **Apply:** `Lev.19.17` la: `\v 17 Frātrem` → `\p \v 17 “Frātrem`

14. **19:29** (para,quote) NRSVue para at 29, after the refrain Ego Jōva
    **Apply:** `Lev.19.29` la: `\v 29 Fīliam` → `\p \v 29 “Fīliam`

15. **19:31** (para,quote) NRSVue para at 31, after the refrain Jōva sum
    **Apply:** `Lev.19.31` la: `\v 31 Ad` → `\p \v 31 “Ad`

16. **19:32** (para,quote) NRSVue para at 32, after the refrain
    **Apply:** `Lev.19.32` la: `\v 32 Cānō` → `\p \v 32 “Cānō`

17. **19:33** (para,quote) NRSVue para at 33 (the alien), after the refrain
    **Apply:** `Lev.19.33` la: `\v 33 Quod` → `\p \v 33 “Quod`

18. **20:6** (para,quote) new subject (mediums); NRSVue para at 6
    **Apply:** `Lev.20.6` la: `\v 6 Quīque` → `\p \v 6 “Quīque`

19. **20:17** (para,quote) NRSVue para at 17 (laws cut off rather than put to death)
    **Apply:** `Lev.20.17` la: `\v 17 Sī` → `\p \v 17 “Sī`

20. **20:27** (para,quote,punct) NRSVue para at 27; aut/sīve pairs of single words, no comma; ; before a dependent clause → ,
    **Apply:** `Lev.20.27` la: `\v 27 Quod` → `\p \v 27 “Quod`
    **Apply:** `Lev.20.27` la: `ventriloquus,` → `ventriloquus`
    **Apply:** `Lev.20.27` la: `exsistet;` → `exsistet,`
    **Apply:** `Lev.20.27` la: `vir,` → `vir`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

21. **1:2** (punct) 2.4 comma closes the sī clause after the parenthesis (the aside stays in brackets; sentence goes on in v3)
    **Apply:** `Lev.1.2` la: `facitōte)` → `facitōte),`

22. **1:3** (punct) verse-final colon → ; (no speech; v4 victimæque continues)
    **Apply:** `Lev.1.3` la: `conciliandum:` → `conciliandum;`

23. **1:7** (punct) verse-final colon → . (v8 can begin a sentence)
    **Apply:** `Lev.1.7` la: `excitantō:` → `excitantō.`

24. **1:8** (punct) capital after v7's new full stop
    **Apply:** `Lev.1.8` la: `ex` → `Ex`

25. **1:10** (punct) no comma before aut joining two words
    **Apply:** `Lev.1.10` la: `ovibus,` → `ovibus`

26. **1:11** (punct) colon (not speech) → . new subject
    **Apply:** `Lev.1.11` la: `immolātor: sanguinem` → `immolātor. Sanguinem`

27. **1:15** (punct) colons (not speech) → . new subject; verse-final colon → . (v16 can begin a sentence)
    **Apply:** `Lev.1.15` la: `adolētō: sanguis` → `adolētō. Sanguis`
    **Apply:** `Lev.1.15` la: `exprimitor:` → `exprimitor.`

28. **1:16** (punct) capital after v15's new full stop
    **Apply:** `Lev.1.16` la: `ingluviem` → `Ingluviem`

29. **2:11** (para,punct) para: 1738 ¶ and NRSVue; relative clause marked off; ; before enim
    **Apply:** `Lev.2.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Lev.2.11` la: `fertum` → `fertum,`
    **Apply:** `Lev.2.11` la: `fīat:` → `fīat;`

30. **2:12** (punct) colon (not speech) → ; contrast
    **Apply:** `Lev.2.12` la: `tantum:` → `tantum;`

31. **2:13** (punct) colon (not speech) → ;
    **Apply:** `Lev.2.13` la: `condītō:` → `condītō;`

32. **2:14** (para,punct) para: 1738 ¶ and NRSVue; verse-final colon → . (v15 can begin a sentence)
    **Apply:** `Lev.2.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Lev.2.14` la: `obmovētō:` → `obmovētō.`

33. **2:15** (punct) capital; asyndetic commands , ; colons (not speech) → ; and verse-final . (v16 can begin a sentence)
    **Apply:** `Lev.2.15` la: `oleum adhibētō:` → `Oleum adhibētō,`
    **Apply:** `Lev.2.15` la: `impōnitō:` → `impōnitō;`
    **Apply:** `Lev.2.15` la: `estō:` → `estō.`

34. **2:16** (punct) capital after v15's full stop
    **Apply:** `Lev.2.16` la: `ejus` → `Ejus`

35. **4:6** (punct) verse-final colon (not speech) → ; (partim … partim continues in v7)
    **Apply:** `Lev.4.6` la: `spargitō:` → `spargitō;`

36. **4:7** (punct) colon (not speech) → ;
    **Apply:** `Lev.4.7` la: `tabernāculō:` → `tabernāculō;`

37. **4:17** (punct) comma closes the ablative absolute (as 4:6); verse-final colon → ; (partim continues in v18)
    **Apply:** `Lev.4.17` la: `intīnctō` → `intīnctō,`
    **Apply:** `Lev.4.17` la: `irrōrātō:` → `irrōrātō;`

38. **4:25** (punct) colon (not speech) → ;
    **Apply:** `Lev.4.25` la: `imbuitō:` → `imbuitō;`

39. **5:6** (punct) no comma before aut joining words that share a verb
    **Apply:** `Lev.5.6` la: `ovem,` → `ovem`

40. **5:9** (punct) colon between two main clauses → ;
    **Apply:** `Lev.5.9` la: `irrōret:` → `irrōret;`

41. **5:13** (punct) colon between main clauses (contrast, autem) → ;
    **Apply:** `Lev.5.13` la: `remittātur:` → `remittātur;`

42. **6:10** (punct) participle phrase with words of its own marked off
    **Apply:** `Lev.6.10` la: `Pontifex` → `Pontifex,`
    **Apply:** `Lev.6.10` la: `indūtus` → `indūtus,`

43. **6:16** (punct) verse-final colon, v.17 nēve continues → ;
    **Apply:** `Lev.6.16` la: `tabernāculī:` → `tabernāculī;`

44. **6:19** (punct) no comma before aut joining words
    **Apply:** `Lev.6.19` la: `Aharōnis,` → `Aharōnis`

45. **6:22** (punct) participle phrase with words of its own marked off
    **Apply:** `Lev.6.22` la: `pontifex` → `pontifex,`
    **Apply:** `Lev.6.22` la: `ejus facitō,` → `ejus, facitō,`

46. **6:28** (punct) colon between contrasted main clauses → ;
    **Apply:** `Lev.6.28` la: `frangitor:` → `frangitor;`

47. **7:14** (punct) colon between main clauses → ;
    **Apply:** `Lev.7.14` la: `Jōvæ:` → `Jōvæ;`

48. **7:18** (punct) colon between main clauses → ;
    **Apply:** `Lev.7.18` la: `tætrum:` → `tætrum;`

49. **7:19** (punct) colon between main clauses → ;
    **Apply:** `Lev.7.19` la: `cremātor:` → `cremātor;`

50. **7:23** (punct) no comma before aut joining words that share a verb
    **Apply:** `Lev.7.23` la: `bovis, aut ovis, aut` → `bovis aut ovis aut`

51. **7:25** (punct) relative clause quī vēscētur marked off both sides
    **Apply:** `Lev.7.25` la: `is quī` → `is, quī`

52. **7:26** (punct) no comma inside a neu … neu pair of single words
    **Apply:** `Lev.7.26` la: `volucris,` → `volucris`

53. **7:30** (punct) verse-final colon, v.31 a new main clause → ;
    **Apply:** `Lev.7.30` la: `porriciātur:` → `porriciātur;`

54. **8:4** (punct) colon between main clauses (no speech follows) → ;
    **Apply:** `Lev.8.4` la: `est:` → `est;`

55. **8:6** (punct) verse-final colon, v.7 tum continues the actions → ;
    **Apply:** `Lev.8.6` la: `abluit:` → `abluit;`

56. **8:11** (punct) no comma before et joining objects of one verb
    **Apply:** `Lev.8.11` la: `supellectile,` → `supellectile`

57. **8:14** (punct) colon between main clauses → ;
    **Apply:** `Lev.8.14` la: `admōvit:` → `admōvit;`

58. **8:15** (punct) colon between main clauses → ;
    **Apply:** `Lev.8.15` la: `expiāvit:` → `expiāvit;`

59. **8:19** (punct) colon between main clauses → ;
    **Apply:** `Lev.8.19` la: `mactāvit:` → `mactāvit;`

60. **8:20** (punct) colon between main clauses → ;
    **Apply:** `Lev.8.20` la: `lacerāvit:` → `lacerāvit;`

61. **8:21** (punct) colon between parallel main clauses → ;
    **Apply:** `Lev.8.21` la: `sacrificium:` → `sacrificium;`

62. **8:25** (punct) verse-final colon, v.26 tum a new main clause → ;
    **Apply:** `Lev.8.25` la: `dextrum:` → `dextrum;`

63. **8:28** (punct) colon between parallel main clauses → ;
    **Apply:** `Lev.8.28` la: `suāvitātem:` → `suāvitātem;`

64. **8:33** (punct) colon before nam → ;; verse-final colon → . (v.34 can begin a sentence)
    **Apply:** `Lev.8.33` la: `spatium:` → `spatium;`
    **Apply:** `Lev.8.33` la: `initiābuntur:` → `initiābuntur.`

65. **8:34** (punct) capital after 8:33's new full stop
    **Apply:** `Lev.8.34` la: `quod` → `Quod`

66. **8:35** (punct) colon before nam → ;
    **Apply:** `Lev.8.35` la: `plectāminī:` → `plectāminī;`

67. **9:2** (punct) no comma before et joining two objects of sūmeret
    **Apply:** `Lev.9.2` la: `expiātiōnem,` → `expiātiōnem`

68. **9:4** (punct) colon → comma before the relative quibus; colon → ; before enim
    **Apply:** `Lev.9.4` la: `salūte:` → `salūte,`
    **Apply:** `Lev.9.4` la: `subāctum:` → `subāctum;`

69. **9:6** (punct) colon → ; before nam
    **Apply:** `Lev.9.6` la: `exposuit:` → `exposuit;`

70. **9:9** (punct) ablative absolute closed by a comma; colon → ;
    **Apply:** `Lev.9.9` la: `subministrātō` → `subministrātō,`
    **Apply:** `Lev.9.9` la: `imbuit:` → `imbuit;`

71. **9:15** (para,punct) the people's offerings begin, NRSVue break; colon → ;
    **Apply:** `Lev.9.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Lev.9.15` la: `immolāvit:` → `immolāvit;`

72. **9:20** (punct) verse-final colon → . (21 can begin a sentence)
    **Apply:** `Lev.9.20` la: `ārā:` → `ārā.`

73. **9:21** (punct) capital after 20's stop; verse-final colon → .
    **Apply:** `Lev.9.21` la: `pectora` → `Pectora`
    **Apply:** `Lev.9.21` la: `Mōsēs:` → `Mōsēs.`

74. **9:23** (punct) colon → ; (new subject); verse-final colon → .
    **Apply:** `Lev.9.23` la: `sunt:` → `sunt;`
    **Apply:** `Lev.9.23` la: `populō:` → `populō.`

75. **10:1** (punct) ablative absolute closed by a comma
    **Apply:** `Lev.10.1` la: `impositō` → `impositō,`

76. **10:3** (punct) no comma before the accusative and infinitive after dīceret
    **Apply:** `Lev.10.3` la: `dīceret,` → `dīceret`

77. **10:5** (punct) capital after 4's stop
    **Apply:** `Lev.10.5` la: `id` → `Id`

78. **10:6** (para,punct) 1738 ¶, new speech to new hearers; colon → ; before sed
    **Apply:** `Lev.10.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Lev.10.6` la: `sæviātur:` → `sæviātur;`

79. **10:12** (para,punct) 1738 ¶ and NRSVue break, new speech; colon → ; before nam
    **Apply:** `Lev.10.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Lev.10.12` la: `āram:` → `āram;`

80. **10:13** (punct) colon → ; before etenim
    **Apply:** `Lev.10.13` la: `est:` → `est;`

81. **10:14** (punct) colon → ; before nam
    **Apply:** `Lev.10.14` la: `tēcum:` → `tēcum;`

82. **10:16** (para,punct) new episode, NRSVue break; colon → ; before quārē; detached apposition marked off
    **Apply:** `Lev.10.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Lev.10.16` la: `dēflagrāverat:` → `dēflagrāverat;`
    **Apply:** `Lev.10.16` la: `Īthāmārō` → `Īthāmārō,`
    **Apply:** `Lev.10.16` la: `fīliīs` → `fīliīs,`

83. **10:19** (para,punct) change of speaker (Aaron answers); colon → . before the question
    **Apply:** `Lev.10.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Lev.10.19` la: `accidērunt: quid` → `accidērunt. Quid`

84. **11:4** (punct) no comma in vel … vel of short phrases; colon → ; before nam and before hic
    **Apply:** `Lev.11.4` la: `rūminant,` → `rūminant`
    **Apply:** `Lev.11.4` la: `camēlus:` → `camēlus;`
    **Apply:** `Lev.11.4` la: `est:` → `est;`

85. **11:5** (punct) before nam ; not comma; comma before hic → ; (comma splice)
    **Apply:** `Lev.11.5` la: `cunīculus,` → `cunīculus;`
    **Apply:** `Lev.11.5` la: `est,` → `est;`

86. **11:6** (punct) colon → ; before the enim reason and before hic
    **Apply:** `Lev.11.6` la: `lepus:` → `lepus;`
    **Apply:** `Lev.11.6` la: `est:` → `est;`

87. **11:7** (punct) colon → ; before nam and hic; no comma in et … et
    **Apply:** `Lev.11.7` la: `sūs:` → `sūs;`
    **Apply:** `Lev.11.7` la: `habeat,` → `habeat`
    **Apply:** `Lev.11.7` la: `rūminat:` → `rūminat;`

88. **11:9** (punct) no comma before et joining two objects of habent
    **Apply:** `Lev.11.9` la: `habent,` → `habent`

89. **11:10** (punct) verse-final colon → . (11 can begin a sentence)
    **Apply:** `Lev.11.10` la: `habētōte:` → `habētōte.`

90. **11:11** (punct) capital after 10's stop
    **Apply:** `Lev.11.11` la: `et ita` → `Et ita`

91. **11:14** (punct) comma missing at the end of a list item (1738 prints none either)
    **Apply:** `Lev.11.14` la: `genera` → `genera,`

92. **11:26** (punct) no comma inside neque … neque; colon → ;
    **Apply:** `Lev.11.26` la: `sunt,` → `sunt`
    **Apply:** `Lev.11.26` la: `suntō:` → `suntō;`

93. **11:27** (punct) colon → ;; verse-final colon → .
    **Apply:** `Lev.11.27` la: `habētōte:` → `habētōte;`
    **Apply:** `Lev.11.27` la: `vesperum:` → `vesperum.`

94. **11:28** (punct) capital after 27's stop; comma splice → ; before hæc
    **Apply:** `Lev.11.28` la: `et quī` → `Et quī`
    **Apply:** `Lev.11.28` la: `estō,` → `estō;`

95. **11:31** (punct) colon → ;; verse-final colon → .
    **Apply:** `Lev.11.31` la: `habētōte:` → `habētōte;`
    **Apply:** `Lev.11.31` la: `vesperum:` → `vesperum.`

96. **11:33** (punct) colon → ; (contrast, autem)
    **Apply:** `Lev.11.33` la: `estō:` → `estō;`

97. **11:34** (punct) colon → ;; verse-final colon → .
    **Apply:** `Lev.11.34` la: `estō: et` → `estō; et`
    **Apply:** `Lev.11.34` la: `immundus estō:` → `immundus estō.`

98. **11:35** (punct) capital after 34's stop; colon → ; before nam
    **Apply:** `Lev.11.35` la: `et quamcumque` → `Et quamcumque`
    **Apply:** `Lev.11.35` la: `dīruuntor:` → `dīruuntor;`

99. **11:39** (punct) verse-final colon → .
    **Apply:** `Lev.11.39` la: `vesperum:` → `vesperum.`

100. **11:40** (punct) capital after 39's stop; colon → ;
    **Apply:** `Lev.11.40` la: `40 et quī` → `40 Et quī`
    **Apply:** `Lev.11.40` la: `estō:` → `estō;`

101. **11:42** (punct) colon → ; before the reason (Hebrew כִּי)
    **Apply:** `Lev.11.42` la: `vēsciminī:` → `vēsciminī;`

102. **11:43** (punct) no comma before aut joining two verbs with one object
    **Apply:** `Lev.11.43` la: `spurcātōte,` → `spurcātōte`

103. **11:47** (punct) colon removed: -que joins a second object of discernendum
    **Apply:** `Lev.11.47` la: `impūrō:` → `impūrō`

104. **12:6** (para,punct) 1738 ¶ and NRSVue break (the offering); no comma before aut joining two objects
    **Apply:** `Lev.12.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Lev.12.6` la: `nātum,` → `nātum`

105. **12:7** (punct) no comma in tum … tum of short phrases
    **Apply:** `Lev.12.7` la: `marem,` → `marem`

106. **12:8** (punct) no comma before comparative quam or before aut joining two objects; colon → ; (new subject, sacerdōs)
    **Apply:** `Lev.12.8` la: `erit,` → `erit`
    **Apply:** `Lev.12.8` la: `turturēs,` → `turturēs`
    **Apply:** `Lev.12.8` la: `expiandum:` → `expiandum;`

107. **13:2** (punct) no comma before aut joining single words
    **Apply:** `Lev.13.2` la: `tumor,` → `tumor`
    **Apply:** `Lev.13.2` la: `papula,` → `papula`

108. **13:4** (punct) no comma before comparative quam
    **Apply:** `Lev.13.4` la: `superficiē,` → `superficiē`

109. **13:5** (punct) colon before quod sī (no speech/explanation) → .
    **Apply:** `Lev.13.5` la: `aspicitō: quod` → `aspicitō. Quod`

110. **13:6** (punct) colon before quod sī → .; second colon (new instruction) → ;
    **Apply:** `Lev.13.6` la: `aspicitō: quod` → `aspicitō. Quod`
    **Apply:** `Lev.13.6` la: `est:` → `est;`

111. **13:7** (punct) verse-final colon → . (13:8 begins a sentence)
    **Apply:** `Lev.13.7` la: `ostenditor:` → `ostenditor.`

112. **13:8** (punct) capital after 13:7's new full stop
    **Apply:** `Lev.13.8` la: `quod` → `Quod`

113. **13:9** (punct) verse-final colon → . (13:10 Quī sī begins a sentence)
    **Apply:** `Lev.13.9` la: `addūcitor:` → `addūcitor.`

114. **13:10** (punct) capital after 13:9's full stop
    **Apply:** `Lev.13.10` la: `quī` → `Quī`

115. **13:11** (punct) first colon (consequence, not explanation) → ;
    **Apply:** `Lev.13.11` la: `inveterāta:` → `inveterāta;`

116. **13:14** (punct) verse-final colon → . (13:15 can begin a sentence)
    **Apply:** `Lev.13.14` la: `erit:` → `erit.`

117. **13:15** (punct) capital after 13:14's full stop
    **Apply:** `Lev.13.15` la: `vīsāque` → `Vīsāque`

118. **13:16** (punct) verse-final colon → . (13:17 begins a sentence)
    **Apply:** `Lev.13.16` la: `adītō:` → `adītō.`

119. **13:17** (punct) capital after 13:16's stop; colon before quī sī → .
    **Apply:** `Lev.13.17` la: `sacerdōs` → `Sacerdōs`
    **Apply:** `Lev.13.17` la: `aspicitō: quī` → `aspicitō. Quī`

120. **13:19** (punct) verse-final colon → . (13:20 Quī sī begins a sentence)
    **Apply:** `Lev.13.19` la: `ostenditor:` → `ostenditor.`

121. **13:20** (punct) capital after 13:19's full stop
    **Apply:** `Lev.13.20` la: `quī` → `Quī`

122. **13:23** (punct) colon before a command (consequence) → ;
    **Apply:** `Lev.13.23` la: `est:` → `est;`

123. **13:28** (punct) colon before nam → ;
    **Apply:** `Lev.13.28` la: `jūdicātō:` → `jūdicātō;`

124. **13:30** (punct) no comma before aut joining two genitives
    **Apply:** `Lev.13.30` la: `capitis,` → `capitis`

125. **13:31** (punct) no comma before comparative quam
    **Apply:** `Lev.13.31` la: `superficiē,` → `superficiē`

126. **13:33** (punct) colon (new action, no explanation) → ;
    **Apply:** `Lev.13.33` la: `porrīgine:` → `porrīgine;`

127. **13:34** (punct) colon before a new command → ;
    **Apply:** `Lev.13.34` la: `jūdicātō:` → `jūdicātō;`

128. **13:37** (punct) no comma after the conjunction an ablative absolute follows
    **Apply:** `Lev.13.37` la: `autem,` → `autem`

129. **13:44** (punct) colon before a command (consequence) → ;
    **Apply:** `Lev.13.44` la: `pollūtus:` → `pollūtus;`

130. **13:50** (punct) ablative absolute between subject and object marked off both sides
    **Apply:** `Lev.13.50` la: `Sacerdōs` → `Sacerdōs,`

131. **13:52** (punct) colon before nam → ;
    **Apply:** `Lev.13.52` la: `est:` → `est;`

132. **13:55** (punct) colon closing the sī clause → comma; the explanation jam penitus īnsēdit takes the colon
    **Apply:** `Lev.13.55` la: `morbum:` → `morbum,`
    **Apply:** `Lev.13.55` la: `cremātor,` → `cremātor:`

133. **14:2** (punct) verse-final colon → . (14:3 begins a sentence)
    **Apply:** `Lev.14.2` la: `addūcitor:` → `addūcitor.`

134. **14:3** (punct) capital after 14:2's full stop
    **Apply:** `Lev.14.3` la: `sacerdōs` → `Sacerdōs`

135. **14:4** (punct) verse-final colon → . (14:5 can begin a sentence)
    **Apply:** `Lev.14.4` la: `hyssōpum:` → `hyssōpum.`

136. **14:5** (punct) capital after 14:4's full stop
    **Apply:** `Lev.14.5` la: `jubētōque` → `Jubētōque`

137. **14:7** (punct) colon before at (contrast, no explanation) → ;
    **Apply:** `Lev.14.7` la: `pūrificātō:` → `pūrificātō;`

138. **14:8** (punct) colon (new action) → ;
    **Apply:** `Lev.14.8` la: `pūrificātor:` → `pūrificātor;`

139. **14:9** (punct) list colon kept; second colon (new instructions) → ;
    **Apply:** `Lev.14.9` la: `rāditō: vestīmenta` → `rāditō; vestīmenta`

140. **14:11** (punct) no comma before et joining two objects of one verb
    **Apply:** `Lev.14.11` la: `pūrificandum,` → `pūrificandum`

141. **14:13** (punct) colon before nam → ;
    **Apply:** `Lev.14.13` la: `sacrō:` → `sacrō;`

142. **14:14** (punct) verse-final colon → . (14:15 Tum begins a sentence)
    **Apply:** `Lev.14.14` la: `notātō:` → `notātō.`

143. **14:15** (punct) capital after 14:14's full stop
    **Apply:** `Lev.14.15` la: `tum` → `Tum`

144. **14:18** (punct) verse-final colon → . (14:19 Tum begins a sentence)
    **Apply:** `Lev.14.18` la: `supplicātō:` → `supplicātō.`

145. **14:19** (punct) capital after 14:18's full stop
    **Apply:** `Lev.14.19` la: `tum` → `Tum`

146. **14:22** (punct) no comma before aut joining objects of one verb; colon before the relative clause → comma
    **Apply:** `Lev.14.22` la: `turturēs,` → `turturēs`
    **Apply:** `Lev.14.22` la: `facultāte:` → `facultāte,`

147. **14:35** (punct) relative clause marked off both sides; no comma before the accusative and infinitive
    **Apply:** `Lev.14.35` la: `is` → `is,`
    **Apply:** `Lev.14.35` la: `sacerdōtī,` → `sacerdōtī`

148. **14:36** (punct) relative clause marked off; colon (new action) → ;
    **Apply:** `Lev.14.36` la: `omnia` → `omnia,`
    **Apply:** `Lev.14.36` la: `domō polluantur:` → `domō, polluantur;`

149. **14:38** (punct) verse-final colon → . (14:39 begins a sentence)
    **Apply:** `Lev.14.38` la: `clauditō:` → `clauditō.`

150. **14:39** (punct) capital after 14:38's full stop
    **Apply:** `Lev.14.39` la: `diē` → `Diē`

151. **14:44** (punct) colon before quī sī → .
    **Apply:** `Lev.14.44` la: `īnspicitō: quī` → `īnspicitō. Quī`

152. **14:47** (punct) colon between two parallel laws → ;
    **Apply:** `Lev.14.47` la: `lavātō:` → `lavātō;`

153. **14:48** (punct) no comma before the accusative and infinitive; colon before nam → ;
    **Apply:** `Lev.14.48` la: `dēprehenderit,` → `dēprehenderit`
    **Apply:** `Lev.14.48` la: `jūdicātō:` → `jūdicātō;`

154. **14:49** (punct) no comma before et in a list of objects of one verb (as 14:4)
    **Apply:** `Lev.14.49` la: `cedrinum,` → `cedrinum`

155. **14:51** (punct) no commas in a list of objects joined by conjunctions, nor before et in aquam (same verb); colon → ;
    **Apply:** `Lev.14.51` la: `hyssōpum,` → `hyssōpum`
    **Apply:** `Lev.14.51` la: `iterātum,` → `iterātum`
    **Apply:** `Lev.14.51` la: `immergitō,` → `immergitō`
    **Apply:** `Lev.14.51` la: `vīvam:` → `vīvam;`

156. **14:52** (punct) et … et list of short phrases: no commas
    **Apply:** `Lev.14.52` la: `aviculæ,` → `aviculæ`
    **Apply:** `Lev.14.52` la: `aquā vīvā, et aviculā vīvā, et` → `aquā vīvā et aviculā vīvā et`
    **Apply:** `Lev.14.52` la: `cedrinō,` → `cedrinō`
    **Apply:** `Lev.14.52` la: `hyssōpō,` → `hyssōpō`

157. **15:4** (punct) colon between two parallel laws → ;
    **Apply:** `Lev.15.4` la: `estō:` → `estō;`

158. **15:14** (punct) verse-final colon before 15:15's relative (purpose) clause → comma
    **Apply:** `Lev.15.14` la: `datō:` → `datō,`

159. **15:15** (punct) colon inside the relative clause (et … supplicet continues it) → comma
    **Apply:** `Lev.15.15` la: `sacrificiō:` → `sacrificiō,`

160. **15:19** (punct) colon (new law, no explanation) → ;
    **Apply:** `Lev.15.19` la: `dēgitō:` → `dēgitō;`

161. **15:20** (punct) colon between two parallel laws → ;
    **Apply:** `Lev.15.20` la: `estō:` → `estō;`

162. **15:21** (punct) colon inside a series of commands → comma (as 15:22)
    **Apply:** `Lev.15.21` la: `perluitor:` → `perluitor,`

163. **15:23** (punct) no comma before aut joining two phrases of one verb
    **Apply:** `Lev.15.23` la: `lectō,` → `lectō`

164. **15:24** (punct) colon (no explanation) → ;
    **Apply:** `Lev.15.24` la: `erit:` → `erit;`

165. **15:26** (punct) no comma before comparative ac after eādem
    **Apply:** `Lev.15.26` la: `habētor,` → `habētor`

166. **15:29** (punct) no comma before aut joining objects of one verb
    **Apply:** `Lev.15.29` la: `turturēs,` → `turturēs`

167. **15:32** (punct) capital after 15:31's full stop; verse-final colon inside the tum … tum list → comma
    **Apply:** `Lev.15.32` la: `et hæc` → `Et hæc`
    **Apply:** `Lev.15.32` la: `cubuerit:` → `cubuerit,`

168. **16:2** (punct) no comma after the conjunction an ablative absolute follows
    **Apply:** `Lev.16.2` la: `nē,` → `nē`

169. **16:4** (punct) colon before the connecting relative (new action, no explanation) → .
    **Apply:** `Lev.16.4` la: `redimiātur: quās` → `redimiātur. Quās`

170. **16:5** (punct) verse-final colon → . (16:6 Deinde begins a sentence)
    **Apply:** `Lev.16.5` la: `sūmat:` → `sūmat.`

171. **16:6** (punct) capital after 16:5's full stop
    **Apply:** `Lev.16.6` la: `deinde` → `Deinde`

172. **16:12** (punct) colon (new action, no explanation) → ;
    **Apply:** `Lev.16.12` la: `friātī:` → `friātī;`

173. **16:13** (punct) no comma after the conjunction an ablative absolute follows
    **Apply:** `Lev.16.13` la: `ut,` → `ut`

174. **16:16** (punct) colon (no explanation) → ;
    **Apply:** `Lev.16.16` la: `expiet:` → `expiet;`

175. **16:17** (punct) verse-final colon after the ubi clause (16:18 is its main clause) → comma
    **Apply:** `Lev.16.17` la: `supplicāverit:` → `supplicāverit,`

176. **16:18** (punct) colon (no explanation) → ;
    **Apply:** `Lev.16.18` la: `expiātō:` → `expiātō;`

177. **16:20** (punct) verse-final colon → . (16:21 can begin a sentence)
    **Apply:** `Lev.16.20` la: `addūcitō:` → `addūcitō.`

178. **16:21** (punct) capital after 16:20's full stop; ablative absolute closed by a comma before the participle phrase
    **Apply:** `Lev.16.21` la: `applicātīsque` → `Applicātīsque`
    **Apply:** `Lev.16.21` la: `manibus` → `manibus,`

179. **16:27** (punct) verse-final colon → . (16:28 can begin a sentence)
    **Apply:** `Lev.16.27` la: `cremantō:` → `cremantō.`

180. **16:28** (punct) capital after 16:27's full stop
    **Apply:** `Lev.16.28` la: `quīque` → `Quīque`

181. **16:32** (punct) relative clauses marked off both sides; verse-final colon → . (16:33 can begin a sentence)
    **Apply:** `Lev.16.32` la: `autem` → `autem,`
    **Apply:** `Lev.16.32` la: `induitō:` → `induitō.`

182. **16:33** (punct) capital after 16:32's full stop
    **Apply:** `Lev.16.33` la: `sānctius` → `Sānctius`

183. **17:11** (punct) colon before nam → ;
    **Apply:** `Lev.17.11` la: `vestrīs:` → `vestrīs;`

184. **17:14** (punct) colons → ; (consequence); comma, not colon, before the quoniam clause
    **Apply:** `Lev.17.14` la: `est: quam` → `est; quam`
    **Apply:** `Lev.17.14` la: `vēscī:` → `vēscī,`
    **Apply:** `Lev.17.14` la: `est: quō` → `est; quō`

185. **18:8** (punct) colon before nam → ;
    **Apply:** `Lev.18.8` la: `dētegitō:` → `dētegitō;`

186. **18:9** (punct) sīve … sīve pairs of short phrases, no comma inside a pair; the qualifiers marked off (print's commas unequal)
    **Apply:** `Lev.18.9` la: `tuæ` → `tuæ,`
    **Apply:** `Lev.18.9` la: `patre,` → `patre`
    **Apply:** `Lev.18.9` la: `mātre` → `mātre,`
    **Apply:** `Lev.18.9` la: `domī,` → `domī`

187. **18:12** (punct) comma before nam → ;; colon (no explanation) → .
    **Apply:** `Lev.18.12` la: `dētegitō,` → `dētegitō;`
    **Apply:** `Lev.18.12` la: `est: ejus` → `est. Ejus`

188. **18:14** (punct) explanation takes a colon, as 18:11, 18:15
    **Apply:** `Lev.18.14` la: `accēditō,` → `accēditō:`

189. **19:1** (punct) the words to be spoken follow in v2: colon, as 18:1
    **Apply:** `Lev.19.1` la: `facitō.` → `facitō:`

190. **19:2** (punct) colon before nam → ;
    **Apply:** `Lev.19.2` la: `estōte:` → `estōte;`

191. **19:7** (punct) verse-final colon (no explanation) → ;
    **Apply:** `Lev.19.7` la: `litābitur:` → `litābitur;`

192. **19:10** (punct) colon → ; (contrast)
    **Apply:** `Lev.19.10` la: `relegitō:` → `relegitō;`

193. **19:34** (punct) colon before nam → ;
    **Apply:** `Lev.19.34` la: `dīligitōte:` → `dīligitōte;`

194. **19:36** (punct) list of four items: comma, not colon, in the middle
    **Apply:** `Lev.19.36` la: `jūsta:` → `jūsta,`

195. **20:4** (punct) participle phrase marked off; the sī clause ends with a comma, not a colon (apodosis in v5)
    **Apply:** `Lev.20.4` la: `incolæ` → `incolæ,`
    **Apply:** `Lev.20.4` la: `interēmerint:` → `interēmerint,`

196. **20:5** (punct) no comma inside tum … tum and et … et of short members
    **Apply:** `Lev.20.5` la: `eī,` → `eī`
    **Apply:** `Lev.20.5` la: `eum,` → `eum`

197. **20:7** (punct) colon before nam → ;
    **Apply:** `Lev.20.7` la: `estōte:` → `estōte;`

198. **20:10** (punct) no comma inside tum … tum of single words
    **Apply:** `Lev.20.10` la: `adulter,` → `adulter`

199. **20:18** (punct) colon between protasis and apodosis → ,
    **Apply:** `Lev.20.18` la: `indicāvisset:` → `indicāvisset,`

200. **20:19** (punct) no comma before aut joining phrases with one verb; colon before nam → ;
    **Apply:** `Lev.20.19` la: `amitā,` → `amitā`
    **Apply:** `Lev.20.19` la: `habuerīs:` → `habuerīs;`

201. **20:23** (punct) colon before nam → ;
    **Apply:** `Lev.20.23` la: `abigō:` → `abigō;`

202. **20:26** (punct) colon before nam → ;
    **Apply:** `Lev.20.26` la: `sānctī:` → `sānctī;`

203. **21:6** (punct) colon → ; (no speech, list or explanation)
    **Apply:** `Lev.21.6` la: `suntō:` → `suntō;`

204. **21:7** (punct) colon → ; before enim
    **Apply:** `Lev.21.7` la: `repudiātam:` → `repudiātam;`

205. **21:8** (punct) colon → , before the relative quippe quī; colon → ; before nam
    **Apply:** `Lev.21.8` la: `dēbētis:` → `dēbētis,`
    **Apply:** `Lev.21.8` la: `suntō:` → `suntō;`

206. **21:9** (punct) colon → ; (consequence)
    **Apply:** `Lev.21.9` la: `profānāvit:` → `profānāvit;`

207. **21:12** (punct) colon → , before the relative quippe quī
    **Apply:** `Lev.21.12` la: `profānet:` → `profānet,`

208. **21:20** (punct) no comma before aut joining words of one list
    **Apply:** `Lev.21.20` la: `gibbus,` → `gibbus`
    **Apply:** `Lev.21.20` la: `lusciōsus,` → `lusciōsus`
    **Apply:** `Lev.21.20` la: `habēns,` → `habēns`
    **Apply:** `Lev.21.20` la: `scabiōsus,` → `scabiōsus`
    **Apply:** `Lev.21.20` la: `impetīginōsus,` → `impetīginōsus`

209. **21:22** (punct) no comma in a tum … tum pair of short phrases; verse-final colon → ; (23 begins sed)
    **Apply:** `Lev.21.22` la: `sacrāriō,` → `sacrāriō`
    **Apply:** `Lev.21.22` la: `vēscitor:` → `vēscitor;`

210. **21:23** (punct) ; → , before the purpose clause nē; no comma after nē before the nested cum clause
    **Apply:** `Lev.21.23` la: `propinquātō; nē,` → `propinquātō, nē`

211. **21:24** (punct) no comma before et joining words
    **Apply:** `Lev.21.24` la: `nātīs,` → `nātīs`

212. **22:2** (punct) colon → , before the purpose clause nē
    **Apply:** `Lev.22.2` la: `contineant:` → `contineant,`

213. **22:4** (punct) ; → , closing the relative clause before its main clause
    **Apply:** `Lev.22.4` la: `labōrābit;` → `labōrābit,`

214. **22:5** (punct) no comma in a vel … vel pair of single words
    **Apply:** `Lev.22.5` la: `bēstiæ,` → `bēstiæ`

215. **22:10** (punct) no comma before aut joining two subjects
    **Apply:** `Lev.22.10` la: `inquilīnus,` → `inquilīnus`

216. **22:12** (punct) participle phrase marked off both sides
    **Apply:** `Lev.22.12` la: `fīlia` → `fīlia,`

217. **22:13** (punct) no comma before aut joining words; colon → ; (contrast)
    **Apply:** `Lev.22.13` la: `vidua,` → `vidua`
    **Apply:** `Lev.22.13` la: `ūtitor:` → `ūtitor;`

218. **22:14** (punct) ablative absolute marked off both sides
    **Apply:** `Lev.22.14` la: `is` → `is,`

219. **22:18** (punct) no comma before -que/et joining datives; none in a vel … vel pair nor between subject and verb
    **Apply:** `Lev.22.18` la: `Aharōnī,` → `Aharōnī`
    **Apply:** `Lev.22.18` la: `nātīs,` → `nātīs`
    **Apply:** `Lev.22.18` la: `Isrāēlīta,` → `Isrāēlīta`
    **Apply:** `Lev.22.18` la: `peregrīnus,` → `peregrīnus`

220. **22:19** (punct) no comma before aut joining words
    **Apply:** `Lev.22.19` la: `bovillus, aut ovillus, aut` → `bovillus aut ovillus aut`

221. **22:20** (punct) colon → ; (consequence)
    **Apply:** `Lev.22.20` la: `adhibētōte:` → `adhibētōte;`

222. **22:21** (para,punct) new law (peace offerings), NRSVue breaks, speech reopens; no comma in sīve/seu pairs of short phrases; ; → , inside the conditional
    **Apply:** `Lev.22.21` la: `\v 21 Sī` → `\p \v 21 “Sī`
    **Apply:** `Lev.22.21` la: `vōtō,` → `vōtō`
    **Apply:** `Lev.22.21` la: `sponte;` → `sponte,`
    **Apply:** `Lev.22.21` la: `bove,` → `bove`

223. **22:22** (punct) no comma before aut joining words (Castellio already lacks it before the last)
    **Apply:** `Lev.22.22` la: `Cæcum,` → `Cæcum`
    **Apply:** `Lev.22.22` la: `frāctum,` → `frāctum`
    **Apply:** `Lev.22.22` la: `mutilātum,` → `mutilātum`
    **Apply:** `Lev.22.22` la: `verrūcōsum,` → `verrūcōsum`

224. **22:23** (punct) no comma before -ve/aut joining words, none in a vel … vel pair; colon → ; before nam
    **Apply:** `Lev.22.23` la: `Bovem, ovemve,` → `Bovem ovemve`
    **Apply:** `Lev.22.23` la: `supererit,` → `supererit`
    **Apply:** `Lev.22.23` la: `licet:` → `licet;`

225. **22:24** (punct) no comma before aut joining words
    **Apply:** `Lev.22.24` la: `Suppressīs,` → `Suppressīs`
    **Apply:** `Lev.22.24` la: `contūsīs,` → `contūsīs`
    **Apply:** `Lev.22.24` la: `abruptīs,` → `abruptīs`

226. **22:25** (punct) colon → ; before enim
    **Apply:** `Lev.22.25` la: `facitōte:` → `facitōte;`

227. **22:27** (punct) no comma in the et … et list; cum clause marked off; colon → ; before at
    **Apply:** `Lev.22.27` la: `ovis,` → `ovis`
    **Apply:** `Lev.22.27` la: `capra` → `capra,`
    **Apply:** `Lev.22.27` la: `subrūmētur:` → `subrūmētur;`

228. **22:28** (punct) no comma before -ve/aut/et joining objects of one verb
    **Apply:** `Lev.22.28` la: `autem,` → `autem`
    **Apply:** `Lev.22.28` la: `capram,` → `capram`
    **Apply:** `Lev.22.28` la: `pullum,` → `pullum`

229. **22:32** (punct) ablative absolute after ut closed by a comma
    **Apply:** `Lev.22.32` la: `profānantibus` → `profānantibus,`

230. **23:3** (para,punct) the Sabbath, after the heading verse 2; NRSVue breaks; speech reopens; colon → ; (contrast)
    **Apply:** `Lev.23.3` la: `\v 3 Sex` → `\p \v 3 “Sex`
    **Apply:** `Lev.23.3` la: `opus:` → `opus;`

231. **23:8** (punct) colon → ;
    **Apply:** `Lev.23.8` la: `facitōte:` → `facitōte;`

232. **23:10** (punct) colon → , closing the cum clause before its main clause
    **Apply:** `Lev.23.10` la: `fēceritis:` → `fēceritis,`

233. **23:14** (punct) no comma in a nēve list of short phrases; colon → ;
    **Apply:** `Lev.23.14` la: `frūgēs,` → `frūgēs`
    **Apply:** `Lev.23.14` la: `lībāveritis:` → `lībāveritis;`

234. **23:18** (punct) no comma before -que/et joining objects of one verb
    **Apply:** `Lev.23.18` la: `hōrnōs,` → `hōrnōs`
    **Apply:** `Lev.23.18` la: `taurum,` → `taurum`
    **Apply:** `Lev.23.18` la: `fertum,` → `fertum`

235. **23:19** (punct) no comma before et joining objects; verse-final ; → , before the relative clause of 20
    **Apply:** `Lev.23.19` la: `expiātiōnem,` → `expiātiōnem`
    **Apply:** `Lev.23.19` la: `salūte;` → `salūte,`

236. **23:21** (punct) two colons → ;
    **Apply:** `Lev.23.21` la: `indīcitōte:` → `indīcitōte;`
    **Apply:** `Lev.23.21` la: `facitōte:` → `facitōte;`

237. **23:27** (punct) colon → ;
    **Apply:** `Lev.23.27` la: `propitiātōrius:` → `propitiātōrius;`

238. **23:28** (punct) colon → ; before nam
    **Apply:** `Lev.23.28` la: `facitōte:` → `facitōte;`

239. **23:29** (punct) verse-final colon → ; (30 begins quīque)
    **Apply:** `Lev.23.29` la: `tollētur:` → `tollētur;`

240. **23:36** (punct) colon → ;
    **Apply:** `Lev.23.36` la: `facitōte:` → `facitōte;`

241. **23:37** (para,punct) summary of the feasts, NRSVue breaks; speech reopens; no comma before et in the list
    **Apply:** `Lev.23.37` la: `\v 37 Hæ` → `\p \v 37 “Hæ`
    **Apply:** `Lev.23.37` la: `sacrificiō, et` → `sacrificiō et`

242. **23:38** (punct) no comma in a vel … vel pair
    **Apply:** `Lev.23.38` la: `vōtō,` → `vōtō`

243. **23:40** (punct) no comma before et/-que joining objects; comma before the second main clause kept
    **Apply:** `Lev.23.40` la: `spādīcēs,` → `spādīcēs`
    **Apply:** `Lev.23.40` la: `rāmōs,` → `rāmōs`

244. **23:42** (punct) verse-final colon → , before the ut clause of 43
    **Apply:** `Lev.23.42` la: `dēguntō:` → `dēguntō,`

245. **23:43** (punct) no comma before an accusative and infinitive
    **Apply:** `Lev.23.43` la: `vestrī,` → `vestrī`

246. **24:2** (punct) ; → , before the relative (purpose) clause
    **Apply:** `Lev.24.2` la: `illūcendum;` → `illūcendum,`

247. **24:5** (punct) detached apposition closed by a comma
    **Apply:** `Lev.24.5` la: `decimīs` → `decimīs,`

248. **24:6** (punct) verse-final colon → , (7 goes on with et, same subject)
    **Apply:** `Lev.24.6` la: `appōnitō:` → `appōnitō,`

249. **24:10** (punct) no comma after ut before the ablative absolute; none before et joining mātre/patre
    **Apply:** `Lev.24.10` la: `ut,` → `ut`
    **Apply:** `Lev.24.10` la: `mātre,` → `mātre`

250. **24:16** (punct) no comma in tam … quam
    **Apply:** `Lev.24.16` la: `peregrīnum,` → `peregrīnum`

251. **24:22** (punct) colon → ; before nam
    **Apply:** `Lev.24.22` la: `estō:` → `estō;`

252. **24:23** (punct) ; → , after the ablative absolute
    **Apply:** `Lev.24.23` la: `ēlocūtō;` → `ēlocūtō,`

253. **25:8** (punct) ubi-clause closed by a comma before the main clause (tum … cōnsecrātōte, v10); colon → ,
    **Apply:** `Lev.25.8` la: `quadrāgintā:` → `quadrāgintā,`

254. **25:14** (punct) colon after the sī clause → ,
    **Apply:** `Lev.25.14` la: `emētis:` → `emētis,`

255. **25:15** (punct) two main clauses joined in sense: colon → ;
    **Apply:** `Lev.25.15` la: `alterō:` → `alterō;`

256. **25:16** (punct) before nam: colon → ;
    **Apply:** `Lev.25.16` la: `minuitō:` → `minuitō;`

257. **25:17** (punct) comma before sed; before nam ;
    **Apply:** `Lev.25.17` la: `datōte:` → `datōte,`
    **Apply:** `Lev.25.17` la: `timētōte:` → `timētōte;`

258. **25:18** (punct) sī clauses closed by a comma, not ; before the main clause
    **Apply:** `Lev.25.18` la: `obībitis;` → `obībitis,`

259. **25:20** (punct) colon after the sī clause before the main clause (v21 ego …) → ,
    **Apply:** `Lev.25.20` la: `percipiētis:` → `percipiētis,`

260. **25:23** (punct) before nam: colon → ;
    **Apply:** `Lev.25.23` la: `perpetuum:` → `perpetuum;`

261. **25:25** (punct) no ; before a dependent clause: → ,
    **Apply:** `Lev.25.25` la: `vēndiderit;` → `vēndiderit,`

262. **25:26** (punct) sī clause closed by a comma before the main clause (v27 is … redditō): ; → ,
    **Apply:** `Lev.25.26` la: `redimendō;` → `redimendō,`

263. **25:28** (punct) sīn clause closed by a comma: ; → ,
    **Apply:** `Lev.25.28` la: `sit;` → `sit,`

264. **25:29** (punct) colon after the sī clause → ,
    **Apply:** `Lev.25.29` la: `vēndiderit:` → `vēndiderit,`

265. **25:30** (punct) sī clause closed by a comma: ; → ,
    **Apply:** `Lev.25.30` la: `annum;` → `annum,`

266. **25:32** (punct) verse-final colon, next verse goes on with quīque (no explanation): → ;
    **Apply:** `Lev.25.32` la: `habentō:` → `habentō;`

267. **25:34** (punct) before enim: colon → ;
    **Apply:** `Lev.25.34` la: `vēnditor:` → `vēnditor;`

268. **25:35** (punct) sī clause closed by a comma: ; → ,
    **Apply:** `Lev.25.35` la: `recēperit;` → `recēperit,`

269. **25:36** (punct) verse-final colon, v37 nēve goes on with another command: → ;
    **Apply:** `Lev.25.36` la: `cōnsanguineus:` → `cōnsanguineus;`

270. **25:39** (punct) sī clause closed by a comma: ; → ,
    **Apply:** `Lev.25.39` la: `vēnierit;` → `vēnierit,`

271. **25:40** (punct) cum clause closed by a comma before the main clause (v41): ; → ,
    **Apply:** `Lev.25.40` la: `jūbilēum;` → `jūbilēum,`

272. **25:42** (punct) cum clause closed by a comma: colon → ,
    **Apply:** `Lev.25.42` la: `ēdūxerim:` → `ēdūxerim,`

273. **25:47** (punct) sī clause closed by a comma before the main clause (v48): ; → ,
    **Apply:** `Lev.25.47` la: `vēnierit;` → `vēnierit,`

274. **25:49** (punct) colon before the alternative aut ipse → ;
    **Apply:** `Lev.25.49` la: `gentīlitātis:` → `gentīlitātis;`

275. **25:50** (punct) no ; before the dependent perinde ac sī clause: → ,
    **Apply:** `Lev.25.50` la: `annōrum;` → `annōrum,`

276. **25:52** (punct) sīn clause closed by a comma (; → ,); ablative absolute marked off
    **Apply:** `Lev.25.52` la: `superābunt;` → `superābunt,`
    **Apply:** `Lev.25.52` la: `ratiōne` → `ratiōne,`

277. **25:54** (punct) sī clause closed by a comma: ; → ,
    **Apply:** `Lev.25.54` la: `fuerit;` → `fuerit,`

278. **25:55** (punct) no ; before the dependent utpote quōs clause: → ,
    **Apply:** `Lev.25.55` la: `inquam;` → `inquam,`

279. **26:1** (punct) before nam: colon → ;
    **Apply:** `Lev.26.1` la: `venerātiōnem:` → `venerātiōnem;`

280. **26:3** (para,punct) new section (the blessings) after the laws of 1–2, NRSVue para; speech reopens; colon after the sī clause → ,
    **Apply:** `Lev.26.3` la: `\v 3 Sī` → `\p \v 3 “Sī`
    **Apply:** `Lev.26.3` la: `exsequēminī:` → `exsequēminī,`

281. **26:14** (punct) sī clauses run on into v15, closed by commas: ; → ,
    **Apply:** `Lev.26.14` la: `jussa;` → `jussa,`

282. **26:15** (punct) sī clause closed by a comma before the main clause (v16 ego …): colon → ,
    **Apply:** `Lev.26.15` la: `pārueritis:` → `pārueritis,`

283. **26:24** (punct) participle phrase marked off both sides
    **Apply:** `Lev.26.24` la: `quoque` → `quoque,`

284. **26:25** (punct) colon after the sī clause → ,
    **Apply:** `Lev.26.25` la: `recēperitis:` → `recēperitis,`

285. **26:27** (punct) sī clause closed by a comma before the main clause (v28): colon → ,
    **Apply:** `Lev.26.27` la: `contrāveniētis:` → `contrāveniētis,`

286. **26:28** (punct) participle phrase marked off both sides
    **Apply:** `Lev.26.28` la: `ego` → `ego,`

287. **26:35** (punct) capital after the new full stop (v34); no comma between the conjunction and the nested ablative absolute
    **Apply:** `Lev.26.35` la: `fēriābitur,` → `Fēriābitur,`
    **Apply:** `Lev.26.35` la: `quod,` → `quod`

288. **26:37** (punct) colon between main clauses (no explanation) → ;
    **Apply:** `Lev.26.37` la: `prōsequente:` → `prōsequente;`

289. **26:40** (punct) no commas in a tum … tum pair of short phrases; no ; before the dependent quōrum clause
    **Apply:** `Lev.26.40` la: `suam,` → `suam`
    **Apply:** `Lev.26.40` la: `suōrum,` → `suōrum`
    **Apply:** `Lev.26.40` la: `cōnfiteantur;` → `cōnfiteantur,`

290. **26:41** (punct) participle phrase marked off both sides
    **Apply:** `Lev.26.41` la: `ego` → `ego,`

291. **26:43** (punct) verse-final colon before the contrast ipsī tamen (v44) → ;
    **Apply:** `Lev.26.43` la: `rejēcerint:` → `rejēcerint;`

292. **26:45** (punct) no ; before the dependent ut quī clause: → ,
    **Apply:** `Lev.26.45` la: `intercēdit;` → `intercēdit,`

293. **27:5** (punct) colon after the sīn clause → ,
    **Apply:** `Lev.27.5` la: `vīgintī:` → `vīgintī,`

294. **27:8** (punct) colon after the sī clause → ,
    **Apply:** `Lev.27.8` la: `pretiō:` → `pretiō,`

295. **27:9** (para,punct) new law (animals), 1738 ¶ and NRSVue para; colon after the sī clause → ,
    **Apply:** `Lev.27.9` la: `\v 9 Quod` → `\p \v 9 “Quod`
    **Apply:** `Lev.27.9` la: `lībantur:` → `lībantur,`

296. **27:10** (punct) colon after the sīn clause → ,
    **Apply:** `Lev.27.10` la: `fuerit:` → `fuerit,`

297. **27:11** (punct) colon after the sīn clause → ,
    **Apply:** `Lev.27.11` la: `liceat:` → `liceat,`

298. **27:13** (punct) colon after the sī clause → ,
    **Apply:** `Lev.27.13` la: `redimet:` → `redimet,`

299. **27:14** (punct) colon after the sī clause → ,; colon between main clauses → ;
    **Apply:** `Lev.27.14` la: `cōnsecrāverit:` → `cōnsecrāverit,`
    **Apply:** `Lev.27.14` la: `æstimātō:` → `æstimātō;`

300. **27:15** (punct) colon after the sī clause → ,
    **Apply:** `Lev.27.15` la: `redimet:` → `redimet,`

301. **27:16** (para,punct) new law (land), 1738 ¶ and NRSVue para; colon after the sīn clause → ,
    **Apply:** `Lev.27.16` la: `\v 16 Sīn` → `\p \v 16 “Sīn`
    **Apply:** `Lev.27.16` la: `Jōvæ:` → `Jōvæ,`

302. **27:17** (punct) colon after the sī clause → ,
    **Apply:** `Lev.27.17` la: `cōnsecrāverit:` → `cōnsecrāverit,`

303. **27:19** (punct) colon after the sī clause → ,; ablative absolute marked off
    **Apply:** `Lev.27.19` la: `redimet:` → `redimet,`
    **Apply:** `Lev.27.19` la: `quīntā` → `quīntā,`

304. **27:20** (punct) colon after the sīn clause → ,
    **Apply:** `Lev.27.20` la: `fuerit:` → `fuerit,`

305. **27:21** (punct) ablative absolute with words of its own marked off
    **Apply:** `Lev.27.21` la: `fundus` → `fundus,`
    **Apply:** `Lev.27.21` la: `Jūbilī` → `Jūbilī,`

306. **27:22** (punct) sīn clause closed by a comma before the main clause (v23): colon → ,
    **Apply:** `Lev.27.22` la: `cōnsecrāverit:` → `cōnsecrāverit,`

307. **27:23** (punct) colon between main clauses → ;
    **Apply:** `Lev.27.23` la: `jūbilēum:` → `jūbilēum;`

308. **27:27** (punct) colon after the sīn clause → ,
    **Apply:** `Lev.27.27` la: `redimentur:` → `redimentur,`

309. **27:31** (punct) colon after the sī clause → ,
    **Apply:** `Lev.27.31` la: `redimet:` → `redimet,`

310. **27:33** (punct) colon before a new condition (no explanation) → ;
    **Apply:** `Lev.27.33` la: `permūtētur:` → `permūtētur;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

311. **2:4** (para) para: 1738 ¶ and NRSVue; baked offerings begin
    **Apply:** `Lev.2.4` la: `\v 4` → `\p \v 4`

312. **3:6** (para) para: 1738 ¶ and NRSVue; flock offering begins
    **Apply:** `Lev.3.6` la: `\v 6` → `\p \v 6`

313. **3:12** (para) para: NRSVue; the Latin turns to the goat (parallel to 3:6)
    **Apply:** `Lev.3.12` la: `\v 12` → `\p \v 12`

314. **7:37** (para) paragraph: 1738 ¶ and NRSVue break at the closing summary
    **Apply:** `Lev.7.37` la: `\v 37` → `\p \v 37`

315. **8:10** (para) paragraph: 1738 ¶ and NRSVue (the anointing begins)
    **Apply:** `Lev.8.10` la: `\v 10` → `\p \v 10`

316. **8:30** (para) paragraph: 1738 ¶ and NRSVue
    **Apply:** `Lev.8.30` la: `\v 30` → `\p \v 30`

317. **9:12** (para) new offering (burnt offering), NRSVue break; 8–24 over 250 words
    **Apply:** `Lev.9.12` la: `\v 12` → `\p \v 12`

318. **9:18** (para) peace offering, NRSVue break
    **Apply:** `Lev.9.18` la: `\v 18` → `\p \v 18`

319. **13:40** (para) ¶ 1738 and NRSVue: baldness, a new case; speech reopens
    **Apply:** `Lev.13.40` la: `\v 40 Sī` → `\p \v 40 “Sī`

320. **13:45** (para) ¶ 1738 and NRSVue: the leper's conduct, a new section; speech reopens
    **Apply:** `Lev.13.45` la: `\v 45 Leprōsus` → `\p \v 45 “Leprōsus`

321. **14:54** (para) ¶ 1738 and NRSVue: the closing summary; speech reopens
    **Apply:** `Lev.14.54` la: `\v 54 Hæc` → `\p \v 54 “Hæc`

322. **15:16** (para) NRSVue break: a new law (emission of semen); speech reopens
    **Apply:** `Lev.15.16` la: `\v 16 Vir,` → `\p \v 16 “Vir,`

323. **15:25** (para) ¶ 1738 and NRSVue: a new law (a discharge outside the period); speech reopens
    **Apply:** `Lev.15.25` la: `\v 25 Mulier,` → `\p \v 25 “Mulier,`

324. **21:10** (para) new section, the high priest (autem); NRSVue breaks here; speech reopens
    **Apply:** `Lev.21.10` la: `\v 10 Pontifex` → `\p \v 10 “Pontifex`

325. **23:22** (para) new law (gleanings): 1738 ¶ and NRSVue; speech reopens
    **Apply:** `Lev.23.22` la: `\v 22 Cum` → `\p \v 22 “Cum`

326. **23:39** (para) Booths resumed (Igitur): 1738 ¶ and NRSVue; speech reopens
    **Apply:** `Lev.23.39` la: `\v 39 Igitur` → `\p \v 39 “Igitur`

327. **23:44** (para) narrative closing after the speech; NRSVue breaks
    **Apply:** `Lev.23.44` la: `\v 44` → `\p \v 44`

328. **24:13** (para) God's answer begins; NRSVue breaks
    **Apply:** `Lev.24.13` la: `\v 13` → `\p \v 13`

329. **27:26** (para) new law (firstborn), 1738 ¶ and NRSVue para; speech reopens
    **Apply:** `Lev.27.26` la: `\v 26 Cēterum` → `\p \v 26 “Cēterum`

330. **27:28** (para) new law (devoted things), 1738 ¶ and NRSVue para; speech reopens
    **Apply:** `Lev.27.28` la: `\v 28 Vērum` → `\p \v 28 “Vērum`

## Edge cases, for Nathan

**Decision:** accept all except 374–375, as Claude recommended (Nathan, 2026-12-12: "Accept them")

Claude's recommendation: **accept all except 374–375.** The verse moves (332–341, 352–360, 364–365, 371–372) keep
every word in order (checked word by word) and put the words under the verse the Hebrew and the KJV give them, as in
Exodus; the paragraphs follow the NRSVue (decision 101); the colons follow `docs/style-rules.md` §2.2.
- **374–375 (22:8–9), reject:** 1738 prints a ¶ and a colon before *Jōva sum*, tying it to 9 ("I am Jehovah:
  therefore keep…"). Castellio's own punctuation shows his reading, so the move would change his sense, not only
  the numbering.
- **369 (19:20):** paragraph and comma only. The reader's note on *verberibus* (Hebrew בִּקֹּרֶת, obscure) is left out:
  'flogging' is the Vulgate's and the rabbis' reading, not Castellio's own departure.
- **Azazel (16:8, 10, 26), no row:** Castellio's *caper ēmissītius* follows the Septuagint and the Vulgate; no note
  recommended, for the same reason.
- 24:6 *in ārā pūrā* for the table: 1573 the same; Castellio's own, no contradiction close by (ruling 101); no note.

331. **2:1** (punct) colon (no speech, no explanation) → ; (edge: could be read as explanation of how the offering is made)
    **Apply:** `Lev.2.1` la: `estō:` → `estō;`

332. **3:3** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.3` la: `lactēs et ambōs rēnēs ūnā cum eōrum adipe lumbīs adhærente, fibramque jecoris cum rēnibus exēmptam.` → `lactēs`

333. **3:4** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.4` la: `Hoc Aharōnis fīliī in ārā adolentō, super victimam rogālī struī impositam,` → `et ambōs rēnēs ūnā cum eōrum adipe lumbīs adhærente, fibramque jecoris cum rēnibus exēmptam.`

334. **3:5** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.5` la: `5` → `5 Hoc Aharōnis fīliī in ārā adolentō, super victimam rogālī struī impositam,`

335. **3:9** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.9` la: `lactēs, ambōs rēnēs cum eōrum adipe lumbīs adhærente,` → `lactēs,`

336. **3:10** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.10` la: `10` → `10 ambōs rēnēs cum eōrum adipe lumbīs adhærente,`

337. **3:14** (slip,punct) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report); no comma before et joining two objects (r1, high)
    **Apply:** `Lev.3.14` la: `ōmentum,` → `ōmentum`
    **Apply:** `Lev.3.14` la: `tōtōs, ambōs rēnēs cum eōrum adipe, quī est super lumbīs,` → `tōtōs,`

338. **3:15** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.15` la: `15` → `15 ambōs rēnēs cum eōrum adipe, quī est super lumbīs,`
    **Apply:** `Lev.3.15` la: `exēmptam. Hæc pontifex in ārā adolētō,` → `exēmptam.`

339. **3:16** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.3.16` la: `16` → `16 Hæc pontifex in ārā adolētō,`

340. **4:8** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.4.8` la: `lactēs, et ambōs rēnēs cum eōrum adipe lumbīs adhærente,` → `lactēs,`

341. **4:9** (slip) verse division: moved to the KJV/Hebrew boundary, no word or order changed (Claude, from r1 report)
    **Apply:** `Lev.4.9` la: `9` → `9 et ambōs rēnēs cum eōrum adipe lumbīs adhærente,`

342. **5:1** (punct) verse-final colon between conditional members (vv.1–4, each with commas of its own) → ;
    **Apply:** `Lev.5.1` la: `commīserit:` → `commīserit;`

343. **5:2** (punct) colon between conditional members → ; (as 5:1)
    **Apply:** `Lev.5.2` la: `sit:` → `sit;`

344. **5:3** (punct) colon between conditional members → ; (as 5:1)
    **Apply:** `Lev.5.3` la: `sit:` → `sit;`

345. **5:4** (punct) colon before the resumptive sī …, inquam → ; (as 5:1)
    **Apply:** `Lev.5.4` la: `illōrum:` → `illōrum;`

346. **6:4** (punct) no comma before aut joining words that share a verb; verse-final colon (v.5 dēnique continues the list) → ;
    **Apply:** `Lev.6.4` la: `ēreptum,` → `ēreptum`
    **Apply:** `Lev.6.4` la: `commissum,` → `commissum`
    **Apply:** `Lev.6.4` la: `repertum:` → `repertum;`

347. **6:20** (punct) relative quō diē clause marked off both sides (high); verse-final colon before v.21 ita ut (result clause) → , (edge)
    **Apply:** `Lev.6.20` la: `lībābunt` → `lībābunt,`
    **Apply:** `Lev.6.20` la: `lībētur:` → `lībētur,`

348. **9:22** (punct) capital after 21's stop (edge: sentence opening with -que); ablative absolute closed by a comma
    **Apply:** `Lev.9.22` la: `sublātāque` → `Sublātāque`
    **Apply:** `Lev.9.22` la: `manū` → `manū,`

349. **9:24** (punct) capital after 23's stop; comma between subject ignis and object removed (edge); colon → . before a new action
    **Apply:** `Lev.9.24` la: `et profectus` → `Et profectus`
    **Apply:** `Lev.9.24` la: `ignis,` → `ignis`
    **Apply:** `Lev.9.24` la: `perēdit: quō` → `perēdit. Quō`

350. **10:2** (punct) comma between subject ignis and object eōs removed (edge; as 9:24)
    **Apply:** `Lev.10.2` la: `ignis,` → `ignis`

351. **10:4** (para,punct) new episode (removing the dead), NRSVue break (edge: 1738 breaks at 6 only); verse-final colon → .
    **Apply:** `Lev.10.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Lev.10.4` la: `auferrent:` → `auferrent.`

352. **10:7** (slip) verse division: Hebrew 10:7 ends with their obeying Moses; Latin's 8 moved here
    **Apply:** `Lev.10.7` la: `sītis.”` → `sītis.” Hæc illī ad præscrīptum Mōsis fēcērunt.`

353. **10:8** (slip) verse division: Hebrew 10:8 is the LORD speaking to Aaron; these words moved from 9
    **Apply:** `Lev.10.8` la: `Hæc illī ad præscrīptum Mōsis fēcērunt.` → `Et Jōva Aharōnī præcēpit,`

354. **10:9** (slip,punct) verse division: opening words moved to 8; no comma before aut joining two objects; verse-final colon → ; (edge: list of purposes, tum … tum in 10–11)
    **Apply:** `Lev.10.9` la: `9 Et Jōva Aharōnī præcēpit,` → `9`
    **Apply:** `Lev.10.9` la: `vīnum,` → `vīnum`
    **Apply:** `Lev.10.9` la: `trāderētur:` → `trāderētur;`

355. **10:10** (punct) verse-final colon → ; between the purposes (edge)
    **Apply:** `Lev.10.10` la: `discernendum:` → `discernendum;`

356. **11:23** (slip) verse division: *et ab hīs polluēminī* is Hebrew 11:24's opening (וּלְאֵלֶּה תִּטַּמָּאוּ), moved to 24
    **Apply:** `Lev.11.23` la: `abhorrētōte, et ab hīs polluēminī.` → `abhorrētōte.`

357. **11:24** (slip) verse division: opening words moved from 23 (capital Et, colon before the explanation; edge: placing them after the reopening quotation mark)
    **Apply:** `Lev.11.24` la: `“Quisquis` → `“Et ab hīs polluēminī: quisquis`

358. **11:32** (punct) capital after 31's stop; ; before the new rule resumed by id (edge); no comma before aut joining single words
    **Apply:** `Lev.11.32` la: `ex` → `Ex`
    **Apply:** `Lev.11.32` la: `estō, quodcumque` → `estō; quodcumque`
    **Apply:** `Lev.11.32` la: `fuerit, aut vestis,` → `fuerit aut vestis`
    **Apply:** `Lev.11.32` la: `pellis,` → `pellis`

359. **12:1** (slip) verse division: “Hæc Isrāēlītīs expōnitō.” is Hebrew 12:2's opening ("Speak to the Israelites"), moved to 2
    **Apply:** `Lev.12.1` la: `est: “Hæc Isrāēlītīs expōnitō.` → `est:`

360. **12:2** (slip) verse division: opening words moved from 1
    **Apply:** `Lev.12.2` la: `2` → `2 “Hæc Isrāēlītīs expōnitō.`

361. **12:5** (punct) colon → comma: *hoc est …* is a parenthesis, and *ac … estō* continues the main law (edge)
    **Apply:** `Lev.12.5` la: `estō:` → `estō,`

362. **13:59** (para) NRSVue break: the closing summary of the law; 1738 none
    **Apply:** `Lev.13.59` la: `\v 59 Et` → `\p \v 59 “Et`

363. **14:23** (para) the poor man's offering continues from 14:21 (no turn); no ¶ in 1738, no NRSVue break: \p and reopening “ removed
    **Apply:** `Lev.14.23` la: `\p \v 23 “Hæc` → `\v 23 Hæc`

364. **14:56** (slip) Hebrew/KJV 14:57 begins with "to teach when unclean and when clean": ad docendum … sit moved to 14:57
    **Apply:** `Lev.14.56` la: `maculā, ad docendum, cum quid pollūtum aut mundum sit.` → `maculā,`

365. **14:57** (slip) receives ad docendum … sit from 14:56 (Hebrew 14:57a)
    **Apply:** `Lev.14.57` la: `57` → `57 ad docendum, cum quid pollūtum aut mundum sit.`

366. **15:27** (para) touching her bed and seat runs on from 15:26 (no ¶ in 1738, no NRSVue break): \p and “ removed; the break goes to 15:28
    **Apply:** `Lev.15.27` la: `\p \v 27 “Quisquis` → `\v 27 Quisquis`

367. **15:28** (para) ¶ 1738: her purification, as 15:13 (which has its break); speech reopens
    **Apply:** `Lev.15.28` la: `\v 28 Quod` → `\p \v 28 “Quod`

368. **15:31** (para,punct) para (edge): NRSVue break, the closing charge; speech reopens. Verse-final colon → . (15:32 Et begins a sentence)
    **Apply:** `Lev.15.31` la: `\v 31 Atque` → `\p \v 31 “Atque`
    **Apply:** `Lev.15.31` la: `polluendō:` → `polluendō.`

369. **19:20** (para,quote,punct,note) para (NRSVue 20, new case) and comma closing 'nōn morte' high; EDGE: note? the penalty is what the law requires: H בִּקֹּרֶת 'inquiry/compensation' (NRSVue), Vulgate vapulabunt, Castellio 'verberibus'. Note line taken out by Claude (recommended none: the Vulgate's and the rabbis' reading, not Castellio's own departure); paragraph and comma kept
    **Apply:** `Lev.19.20` la: `\v 20 Sī` → `\p \v 20 “Sī`
    **Apply:** `Lev.19.20` la: `morte` → `morte,`

370. **19:30** (para,quote) EDGE: NRSVue keeps 29–30 together (next break 31, after the refrain); present break (BSB) removed; keep it if the subject change (sabbath) should count
    **Apply:** `Lev.19.30` la: `\p \v 30 “Sabbata` → `\v 30 Sabbata`

371. **20:24** (slip) EDGE verse boundary: H 20:24 ends 'I am the LORD your God who separated you from the peoples'; the sentence moved from 25 unchanged
    **Apply:** `Lev.20.24` la: `abundantem.` → `abundantem. Jōva sum Deus vester, quī vōs ā cēterīs populīs discrēvī.`

372. **20:25** (slip,punct) EDGE: its first sentence to 24 (H); punct high: no comma inside aut … aut of single words
    **Apply:** `Lev.20.25` la: `25 Jōva sum Deus vester, quī vōs ā cēterīs populīs discrēvī.` → `25`
    **Apply:** `Lev.20.25` la: `quadrupedibus,` → `quadrupedibus`

373. **21:14** (punct) no comma before aut joining objects of one verb; colon → , before sed; verse-final ; → , since 15 nē … profānet is purpose (Hebrew, NRSVue 'so that'): edge
    **Apply:** `Lev.21.14` la: `Viduam,` → `Viduam`
    **Apply:** `Lev.21.14` la: `repudiātam,` → `repudiātam`
    **Apply:** `Lev.21.14` la: `dūcitō:` → `dūcitō,`
    **Apply:** `Lev.21.14` la: `dūcitō;` → `dūcitō,`

374. **22:8** (slip,punct) S: Jōva sum moved from 9 to 8 (Hebrew and LXX end v. 8 with it); no word or order changed; 1738's ¶ and colon link it to 9: edge
    **Apply:** `Lev.22.8` la: `inquinantō.` → `inquinantō. Jōva sum.`

375. **22:9** (slip,punct) S: Jōva sum moved to 8 (see 8); Ergō capitalized: edge
    **Apply:** `Lev.22.9` la: `Jōva sum: ergō` → `Ergō`

376. **22:15** (punct) verse-final colon → . since 16 can begin a sentence (relative connective Quibus): edge
    **Apply:** `Lev.22.15` la: `polluant:` → `polluant.`

377. **22:16** (punct) capital after the new full stop at 15: edge
    **Apply:** `Lev.22.16` la: `quibus` → `Quibus`

378. **22:29** (punct) brackets kept (an aside the sentence can lose); the comma closing the sī clause moved after the bracket: edge
    **Apply:** `Lev.22.29` la: `sacrificābitis,` → `sacrificābitis`
    **Apply:** `Lev.22.29` la: `faciētis)` → `faciētis),`

379. **22:31** (para,punct) closing exhortation (Igitur), NRSVue breaks, speech reopens; comma before the ut clause of 32 moved after the bracket: edge
    **Apply:** `Lev.22.31` la: `\v 31 Igitur` → `\p \v 31 “Igitur`
    **Apply:** `Lev.22.31` la: `obītōte,` → `obītōte`
    **Apply:** `Lev.22.31` la: `sum)` → `sum),`

380. **24:11** (punct) relative clause marked off; cum clause marked off, its closing comma moved after the bracket (brackets kept, an aside): edge
    **Apply:** `Lev.24.11` la: `is quī` → `is, quī`
    **Apply:** `Lev.24.11` la: `Hic` → `Hic,`
    **Apply:** `Lev.24.11` la: `perductus,` → `perductus`
    **Apply:** `Lev.24.11` la: `Danis)` → `Danis),`

381. **25:45** (punct) colon before the resumptive 'ex hīs, inquam' (no explanation or list) → ;
    **Apply:** `Lev.25.45` la: `peregrīnantibus:` → `peregrīnantibus;`

382. **26:21** (para,punct) new stage of the threats, NRSVue para (edge: 1738 none); colon after the sī clause → ,
    **Apply:** `Lev.26.21` la: `\v 21 Quod` → `\p \v 21 “Quod`
    **Apply:** `Lev.26.21` la: `renuētis:` → `renuētis,`

383. **26:23** (para,punct) new stage of the threats, NRSVue para (edge: 1738 none); colon after the sī clause → ,
    **Apply:** `Lev.26.23` la: `\v 23 Quod` → `\p \v 23 “Quod`
    **Apply:** `Lev.26.23` la: `pergētis:` → `pergētis,`

384. **26:34** (para,punct) Tunc turns to the land's rest, NRSVue para (edge: 1738 none); verse-final colon → . (v35 can begin a sentence)
    **Apply:** `Lev.26.34` la: `\v 34 Tunc` → `\p \v 34 “Tunc`
    **Apply:** `Lev.26.34` la: `fruētur:` → `fruētur.`
