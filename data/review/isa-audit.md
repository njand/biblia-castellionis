# Isa: the final audit's changes

Built by `python -m pipeline audit Isa --proposals` from the readers' verses (`data/review/audit/Isa/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **36:10** (slip) S: the subject of jussit, nominative Jōva (page 848/0/38 Ioua; 2 Kgs 18:25 Ipse mē Jōva jussit); the ablative ā misread from the sine Jōvā before it
    **Apply:** `Isa.36.10` la: `Jōvā jussit` → `Jōva jussit`

2. **37:12** (slip,punct) S: ēvertērunt needs a nominative subject (Hebrew אֲבוֹתַי subject); page 849/0/36 maiores meos, 2 Kgs 19:12 (1738) maiores mei: printer's slip; no serial comma
    **Apply:** `Isa.37.12` la: `meōs` → `meī`
    **Apply:** `Isa.37.12` la: `Resepham,` → `Resepham`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **4:1** (form,punct) S: sūmptū, the spelling everywhere else in text/ (sūmptus, sūmptum ×15); 2.2 colon → ;
    **Apply:** `Isa.4.1` la: `sūmtū` → `sūmptū`
    **Apply:** `Isa.4.1` la: `vestiēmur:` → `vestiēmur;`

4. **5:2** (form,punct) S: sæpīvit (sæpiō, decision 18; the draft also lacked the ī); 2.2 colon → ;; 2.4 no commas round the accusative and (understood) infinitive
    **Apply:** `Isa.5.2` la: `sēpivit,` → `sæpīvit,`
    **Apply:** `Isa.5.2` la: `excīdit:` → `excīdit;`
    **Apply:** `Isa.5.2` la: `cum,` → `cum`
    **Apply:** `Isa.5.2` la: `ēditūram,` → `ēditūram`

5. **5:5** (form,punct) S: sæpem (sæpēs, decision 18); 2.2 colon → ;
    **Apply:** `Isa.5.5` la: `sēpem` → `sæpem`
    **Apply:** `Isa.5.5` la: `dēpāscātur:` → `dēpāscātur;`

6. **8:19** (form,punct) after-? flag: a new question, capital; enclitic -ne joined (vīvīsne, as Eccl 2:19 sapiēnsne)
    **Apply:** `Isa.8.19` la: `prō vīvīs ne` → `Prō vīvīsne`

7. **9:4** (form,punct) form: humerōrum → umerōrum (Gaffiot umerus; the text's only humer- for the shoulder, cf. umerīs 9:6, umerō 10:27); 2.4 no comma before -que
    **Apply:** `Isa.9.4` la: `jugum,` → `jugum`
    **Apply:** `Isa.9.4` la: `humerōrumque` → `umerōrumque`

8. **14:9** (form) macron: *tītānes* is the object of *conciet*, accusative plural *tītānēs* (lookup: Tītānēs acc. pl. [M]; 1738 *titanes* leaf 832 l.11, no accents; reader r3)
    **Apply:** `Isa.14.9` la: `tītānes` → `tītānēs`

9. **23:1** (form,punct) S: vāstātīs, ablative absolute's participle (abl. pl. -īs; 1738 vastatis, leaf 837 col 1 line 54); vocative marked off
    **Apply:** `Isa.23.1` la: `Ejulāte` → `Ejulāte,`
    **Apply:** `Isa.23.1` la: `vāstātis,` → `vāstātīs,`

10. **29:2** (form) S: ablative after ūtor, 2nd declension -ō long (Leodeus, -um in 29:1, 2, 7); 1738 leaf 842 l.32 *Leodeo*, no accents
    **Apply:** `Isa.29.2` la: `Leodeo` → `Leodeō`

11. **43:13** (form) S: quōque (quō + -que, "and with whom acting"), not the adverb quoque; printed quoque, lookup quōque
    **Apply:** `Isa.43.13` la: `quoque` → `quōque`

12. **44:10** (form) S: simulacrumve → simulācrumve (Gaffiot simulācrum; every other form in Isaiah has ā, 44:9, 44:15, 45:20). Capital Deum for an idol (cf. deum 44:15, 44:17): see report, edge, not changed here
    **Apply:** `Isa.44.10` la: `simulacrumve` → `simulācrumve`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

13. **56:8** (note) note flag: the note stands at its word, before the comma; its text accurate (Hebrew, gloss, Castellio's construal) and kept
    **Apply:** `Isa.56.8` la: `collēctītiōs,\f` → `collēctītiōs\f`
    **Apply:** `Isa.56.8` la: `39:17.\f*` → `39:17.\f*,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

14. **1:1** (punct) 2.4 no comma before et ending a list
    **Apply:** `Isa.1.1` la: `Achazī,` → `Achazī`

15. **1:2** (punct) 2.2 ; before nam
    **Apply:** `Isa.1.2` la: `terra:` → `terra;`

16. **1:3** (punct) 2.4 no comma before et joining objects of one verb; colon → ; (contrast)
    **Apply:** `Isa.1.3` la: `suum,` → `suum`
    **Apply:** `Isa.1.3` la: `dominicum:` → `dominicum;`

17. **1:4** (punct) 2.1 ! after the exclamation opened by Heu
    **Apply:** `Isa.1.4` la: `recessērunt.` → `recessērunt!`

18. **1:5** (punct) 2.5 capital after ? (flag): a new sentence
    **Apply:** `Isa.1.5` la: `tōtum caput` → `Tōtum caput`

19. **1:7** (punct) 2.2 colons between clauses → ;
    **Apply:** `Isa.1.7` la: `est:` → `est;`
    **Apply:** `Isa.1.7` la: `cremātæ:` → `cremātæ;`

20. **1:13** (punct) 2.2 colons between clauses → ;
    **Apply:** `Isa.1.13` la: `obmovēte:` → `obmovēte;`
    **Apply:** `Isa.1.13` la: `abhorreō:` → `abhorreō;`

21. **1:14** (punct) 2.2 colon → ;
    **Apply:** `Isa.1.14` la: `sunt:` → `sunt;`

22. **1:15** (punct) 2.4 no comma after a conjunction before a nested clause
    **Apply:** `Isa.1.15` la: `ac,` → `ac`

23. **1:16** (punct) 2.2 colon → ;
    **Apply:** `Isa.1.16` la: `cōnspectū:` → `cōnspectū;`

24. **1:19** (punct) 2.2 verse-final colon → ; before sīn autem
    **Apply:** `Isa.1.19` la: `fruēminī:` → `fruēminī;`

25. **1:21** (punct) 2.4 no comma after a conjunction before a nested clause
    **Apply:** `Isa.1.21` la: `ut,` → `ut`

26. **1:22** (punct) 2.2 colons → ;
    **Apply:** `Isa.1.22` la: `est:` → `est;`
    **Apply:** `Isa.1.22` la: `mixtum:` → `mixtum;`

27. **1:23** (punct) 2.4 no comma before et/atque joining predicates of one verb; colon → ;
    **Apply:** `Isa.1.23` la: `dēsertōrēs,` → `dēsertōrēs`
    **Apply:** `Isa.1.23` la: `cupidī,` → `cupidī`
    **Apply:** `Isa.1.23` la: `nummāriī:` → `nummāriī;`

28. **1:27** (punct) 2.2 colon → ; (contrast with vērō)
    **Apply:** `Isa.1.27` la: `redimentur:` → `redimentur;`

29. **1:28** (punct) 2.2 colon → ;
    **Apply:** `Isa.1.28` la: `prōflīgābuntur:` → `prōflīgābuntur;`

30. **2:2** (punct) 2.4 no comma before et joining phrases of one verb
    **Apply:** `Isa.2.2` la: `montium,` → `montium`

31. **2:4** (punct) 2.4 no comma before et joining objects of one verb
    **Apply:** `Isa.2.4` la: `vōmerēs,` → `vōmerēs`

32. **2:10** (punct) 2.4 no comma before et joining nouns under one ob
    **Apply:** `Isa.2.10` la: `terrōrem,` → `terrōrem`

33. **2:19** (punct) 2.4 no comma before et joining phrases of one verb
    **Apply:** `Isa.2.19` la: `cavernās,` → `cavernās`
    **Apply:** `Isa.2.19` la: `terrōrem,` → `terrōrem`

34. **2:20** (punct) brackets round a relative clause → commas (flag); 2.4 no comma before -que joining phrases
    **Apply:** `Isa.2.20` la: `(quōs` → `quōs`
    **Apply:** `Isa.2.20` la: `colendōs,)` → `colendōs,`
    **Apply:** `Isa.2.20` la: `forāmina,` → `forāmina`

35. **2:21** (punct) 2.4 no comma before et joining phrases of one verb
    **Apply:** `Isa.2.21` la: `petrārum,` → `petrārum`
    **Apply:** `Isa.2.21` la: `terrōrem,` → `terrōrem`

36. **2:22** (punct) 2.2 ; before nam
    **Apply:** `Isa.2.22` la: `nāribus:` → `nāribus;`

37. **3:1** (punct) 2.4 no comma before atque joining objects of one verb
    **Apply:** `Isa.3.1` la: `opem,` → `opem`

38. **3:7** (punct) 2.2 colon → ;; brackets round a needed relative → commas (flag); 4B no comma in neque … neque; speech ends the sentence, closing colon → .
    **Apply:** `Isa.3.7` la: `medear:` → `medear;`
    **Apply:** `Isa.3.7` la: `(quī` → `quī`
    **Apply:** `Isa.3.7` la: `domī,` → `domī`
    **Apply:** `Isa.3.7` la: `habeam,)` → `habeam,`
    **Apply:** `Isa.3.7` la: `gubernātōrem”:` → `gubernātōrem.”`

39. **3:8** (punct) 2.5 capital: a new sentence after 3:7; 2.3 ; before quoniam → ,
    **Apply:** `Isa.3.8` la: `usque` → `Usque`
    **Apply:** `Isa.3.8` la: `Jūdæī;` → `Jūdæī,`

40. **3:9** (punct) brackets round the aside → commas (flag); 2.2 ; before enim
    **Apply:** `Isa.3.9` la: `(ut Sodomītānī,)` → `ut Sodomītānī,`
    **Apply:** `Isa.3.9` la: `miserī:` → `miserī;`

41. **3:10** (punct) 2.2 colon → ; before sed
    **Apply:** `Isa.3.10` la: `accūsāte:` → `accūsāte;`

42. **3:11** (punct) 2.2 ; before nam
    **Apply:** `Isa.3.11` la: `impiīs:` → `impiīs;`

43. **3:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.3.13` la: `Jōva:` → `Jōva;`

44. **3:14** (punct) 2.2 verse-final colon → ; (quid quod … goes on)
    **Apply:** `Isa.3.14` la: `sunt:` → `sunt;`

45. **3:16** (punct) 2.5 capital at the speech's first word, as 1:24 Heu
    **Apply:** `Isa.3.16` la: `quoniam` → `Quoniam`

46. **3:17** (punct) 2.2 verse-final colon → .: 3:18 begins a new sentence (NRSVue breaks)
    **Apply:** `Isa.3.17` la: `dēteget:` → `dēteget.`

47. **3:18** (punct) 2.5 capital: new sentence after 3:17
    **Apply:** `Isa.3.18` la: `aliquandō` → `Aliquandō`

48. **3:23** (punct) 2.4 no comma before et ending a list
    **Apply:** `Isa.3.23` la: `flammea,` → `flammea`

49. **3:24** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Isa.3.24` la: `fœtor:` → `fœtor;`
    **Apply:** `Isa.3.24` la: `ruptiō:` → `ruptiō;`
    **Apply:** `Isa.3.24` la: `glabrētum:` → `glabrētum;`
    **Apply:** `Isa.3.24` la: `centōnis:` → `centōnis;`

50. **4:2** (punct) 2.2 verse-final colon → ;
    **Apply:** `Isa.4.2` la: `Isrāēlītæ:` → `Isrāēlītæ;`

51. **4:3** (punct) 2.4 no comma after a conjunction before a nested clause
    **Apply:** `Isa.4.3` la: `ac,` → `ac`

52. **4:4** (punct) 2.4 no comma before et joining two ablatives
    **Apply:** `Isa.4.4` la: `æquitātis,` → `æquitātis`

53. **4:5** (punct) 2.4 no comma between verb and object
    **Apply:** `Isa.4.5` la: `conventūs,` → `conventūs`

54. **4:6** (punct) 2.4 no comma before et joining phrases of one verb
    **Apply:** `Isa.4.6` la: `æstum,` → `æstum`

55. **5:6** (punct) 4B no comma in a short neque … neque; 2.2 colon → ;
    **Apply:** `Isa.5.6` la: `putētur,` → `putētur`
    **Apply:** `Isa.5.6` la: `spīnæ:` → `spīnæ;`

56. **5:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.5.7` la: `ictus:` → `ictus;`

57. **5:8** (punct) 2.4 no comma after the conjunction before the ablative absolute
    **Apply:** `Isa.5.8` la: `ut,` → `ut`

58. **5:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.5.10` la: `facient:` → `facient;`

59. **5:11** (punct) 2.3 verse-final colon before the relative quī of 5:12 → ,
    **Apply:** `Isa.5.11` la: `incalēscunt:` → `incalēscunt,`

60. **5:19** (punct) 2.2 colon → ;
    **Apply:** `Isa.5.19` la: `videāmus:` → `videāmus;`

61. **5:20** (punct) 2.4 no comma before et joining objects of one verb; 2.3 colons before relative clauses → ,
    **Apply:** `Isa.5.20` la: `bonum,` → `bonum`
    **Apply:** `Isa.5.20` la: `dīcunt:` → `dīcunt,`
    **Apply:** `Isa.5.20` la: `lūcem,` → `lūcem`
    **Apply:** `Isa.5.20` la: `convertunt:` → `convertunt,`
    **Apply:** `Isa.5.20` la: `dulce,` → `dulce`

62. **5:22** (punct) 2.4 no comma before et joining predicates of one verb; 2.3 colon before the relative of 5:23 → ,
    **Apply:** `Isa.5.22` la: `sunt,` → `sunt`
    **Apply:** `Isa.5.22` la: `rōbustī:` → `rōbustī,`

63. **5:24** (punct) 2.2 colon → ;; 2.3 colon before the relative quī → ,
    **Apply:** `Isa.5.24` la: `erit:` → `erit;`
    **Apply:** `Isa.5.24` la: `abībit:` → `abībit,`

64. **5:25** (punct) 2.3 colon before a dependent adeō ut clause → ,
    **Apply:** `Isa.5.25` la: `cohorrēscant:` → `cohorrēscant,`

65. **5:26** (punct) 2.2 colon → ;
    **Apply:** `Isa.5.26` la: `vocābit:` → `vocābit;`

66. **5:27** (punct) 2.4 no comma before aut joining two verbs; 2.2 colons → ;
    **Apply:** `Isa.5.27` la: `dēfatīgētur,` → `dēfatīgētur`
    **Apply:** `Isa.5.27` la: `impingat:` → `impingat;`
    **Apply:** `Isa.5.27` la: `somnīculōsus:` → `somnīculōsus;`

67. **5:28** (punct) 4B no comma in a short et … et; 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.5.28` la: `sagittæ,` → `sagittæ`
    **Apply:** `Isa.5.28` la: `ungulās,` → `ungulās`

68. **5:29** (punct) 2.4 no comma before aut joining two nouns
    **Apply:** `Isa.5.29` la: `leōnis,` → `leōnis`

69. **5:30** (punct) 2.4 no comma after a conjunction before a nested clause
    **Apply:** `Isa.5.30` la: `ut,` → `ut`

70. **6:8** (para,punct) 2.7 paragraph at each change of speaker (the Lord, then Isaiah); 2.2 speech with no inquit takes a colon
    **Apply:** `Isa.6.8` la: `\m \v 8` → `\p \v 8`
    **Apply:** `Isa.6.8` la: `dīcentis,` → `dīcentis:`
    **Apply:** `Isa.6.8` la: `\m Et` → `\p Et`

71. **6:9** (para,punct) 2.7 change of speaker; 2.2 colon → ;
    **Apply:** `Isa.6.9` la: `\m \v 9` → `\p \v 9`
    **Apply:** `Isa.6.9` la: `intellegite:` → `intellegite;`

72. **6:11** (para,punct) 2.7 paragraph at each change of speaker (inline \p before Et ille); 2.4 vocative marked off
    **Apply:** `Isa.6.11` la: `\m \v 11` → `\p \v 11`
    **Apply:** `Isa.6.11` la: `“Quousque Domine?”` → `“Quousque, Domine?” \p`

73. **6:13** (punct) 2.4 the relative takes no comma before the short fused ablative absolute (its closing comma was missing); 2.2 colon → ;
    **Apply:** `Isa.6.13` la: `quæ,` → `quæ`
    **Apply:** `Isa.6.13` la: `statum:` → `statum;`

74. **7:2** (punct) 2.4 no comma before the acc. and inf.; colon after the postquam clause → ,
    **Apply:** `Isa.7.2` la: `est,` → `est`
    **Apply:** `Isa.7.2` la: `Syrōs:` → `Syrōs,`

75. **7:4** (punct) 2.4 no comma before et/-que joining the genitives
    **Apply:** `Isa.7.4` la: `Razīnis,` → `Razīnis`
    **Apply:** `Isa.7.4` la: `Syrōrum,` → `Syrōrum`

76. **7:5** (punct) 2.4 no comma before et ending the list
    **Apply:** `Isa.7.5` la: `Ephrāimītæ,` → `Ephrāimītæ`

77. **7:6** (punct) 2.4 no comma before the infinitive, nor before et joining infinitives of one verb
    **Apply:** `Isa.7.6` la: `statuentēs,` → `statuentēs`
    **Apply:** `Isa.7.6` la: `invādere,` → `invādere`

78. **7:7** (punct) 2.2 ; before nam (7:8)
    **Apply:** `Isa.7.7` la: `fīet:` → `fīet;`

79. **7:8** (punct) 2.4 no comma after et before the ablative absolute (65 = Hebrew)
    **Apply:** `Isa.7.8` la: `et,` → `et`

80. **7:11** (punct) 4B no comma in the short vel … vel pair
    **Apply:** `Isa.7.11` la: `dēpressæ,` → `dēpressæ`

81. **7:12** (punct) 2.4 no comma before the acc. and inf. or before aut joining them; verse-final colon → , (the cum clause runs into 7:13's “Audīte,” inquit ille)
    **Apply:** `Isa.7.12` la: `negāret,` → `negāret`
    **Apply:** `Isa.7.12` la: `petītūrum,` → `petītūrum`
    **Apply:** `Isa.7.12` la: `temptātūrum:` → `temptātūrum,`

82. **7:15** (punct) 2.4 no comma before et joining infinitives of one verb
    **Apply:** `Isa.7.15` la: `malum,` → `malum`

83. **7:16** (punct) 2.4 no comma before -que joining infinitives of one verb
    **Apply:** `Isa.7.16` la: `reprobāre,` → `reprobāre`

84. **7:18** (punct) 2.4 no comma before et joining objects of one verb
    **Apply:** `Isa.7.18` la: `Ægyptī,` → `Ægyptī`

85. **7:22** (punct) 2.2 colon → ; (consequence)
    **Apply:** `Isa.7.22` la: `vēscātur:` → `vēscātur;`

86. **7:23** (punct) 2.3 verse-final colon before the result clause adeō ut (7:24) → ,
    **Apply:** `Isa.7.23` la: `dūmēta:` → `dūmēta,`

87. **7:24** (punct) 2.2 colon → ; between clauses
    **Apply:** `Isa.7.24` la: `veniātur:` → `veniātur;`

88. **8:1** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `Isa.8.1` la: `ut,` → `ut`

89. **8:3** (punct) 2.2 colon → ; ; verse-final colon → ; before enim (8:4)
    **Apply:** `Isa.8.3` la: `vātem:` → `vātem;`
    **Apply:** `Isa.8.3` la: `nōminārem:` → `nōminārem;`

90. **8:4** (punct) 2.4 no comma before aut joining the two cries; none between subject (opēs … spolia) and verb
    **Apply:** `Isa.8.4` la: `pater,` → `pater`
    **Apply:** `Isa.8.4` la: `Damascī,` → `Damascī`
    **Apply:** `Isa.8.4` la: `spolia,` → `spolia`

91. **8:9** (punct) 2.2 colons between parallel commands → ;
    **Apply:** `Isa.8.9` la: `et prōflīgābiminī: \q2 attendite` → `et prōflīgābiminī; \q2 attendite`
    **Apply:** `Isa.8.9` la: `remōtīs:` → `remōtīs;`
    **Apply:** `Isa.8.9` la: `et prōflīgābiminī: \q2 accingite vōs, et prōflīgābiminī:` → `et prōflīgābiminī; \q2 accingite vōs, et prōflīgābiminī;`

92. **8:10** (punct) 2.2 colon → ; ; 2.3 ; before quoniam → ,
    **Apply:** `Isa.8.10` la: `dissolvētur:` → `dissolvētur;`
    **Apply:** `Isa.8.10` la: `inrita;` → `inrita,`

93. **8:11** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `Isa.8.11` la: `docuit,` → `docuit`

94. **8:12** (punct) 2.2 colons → ; (the next verse begins sed)
    **Apply:** `Isa.8.12` la: `dīcit:` → `dīcit;`
    **Apply:** `Isa.8.12` la: `pavēte:` → `pavēte;`

95. **8:14** (punct) 2.2 colons → ; (list members)
    **Apply:** `Isa.8.14` la: `domibus:` → `domibus;`
    **Apply:** `Isa.8.14` la: `Hierosolymītānīs:` → `Hierosolymītānīs;`

96. **8:16** (punct) 2.2 colon between parallel commands → ;
    **Apply:** `Isa.8.16` la: `ōrāculum:` → `ōrāculum;`

97. **8:17** (punct) 2.2 colon → , (closes the relative; -que joins the main clause)
    **Apply:** `Isa.8.17` la: `abscondit:` → `abscondit,`

98. **8:18** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Isa.8.18` la: `ostenta,` → `ostenta`

99. **8:21** (punct) 4B no comma in the short et … et pair of participles running into 8:22
    **Apply:** `Isa.8.21` la: `intuentēs,` → `intuentēs`

100. **8:22** (punct) 2.4 no comma before et/-que within the two pairs
    **Apply:** `Isa.8.22` la: `adversās,` → `adversās`
    **Apply:** `Isa.8.22` la: `necessitātem,` → `necessitātem`

101. **9:7** (punct) 2.4 no comma before et joining gerundives of one phrase
    **Apply:** `Isa.9.7` la: `condendum,` → `condendum`

102. **9:9** (punct) 2.4 no comma before et joining subjects of one verb
    **Apply:** `Isa.9.9` la: `populus,` → `populus`

103. **9:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.9.10` la: `ædificābimus:` → `ædificābimus;`

104. **9:12** (punct) 2.2 colon → . before the refrain, a sentence of its own (as 9:17, 9:21)
    **Apply:** `Isa.9.12` la: `dēvorent:` → `dēvorent.`
    **Apply:** `Isa.9.12` la: `nē` → `Nē`

105. **9:13** (punct) 2.3 colon after the quia clause → , before its main clause (9:14)
    **Apply:** `Isa.9.13` la: `sēcūrus:` → `sēcūrus,`

106. **9:15** (punct) 2.2 colon → ; (contrast)
    **Apply:** `Isa.9.15` la: `præditī:` → `præditī;`

107. **9:17** (punct) 2.4 no comma before et joining complements; the refrain a sentence (. and capital), as 9:12
    **Apply:** `Isa.9.17` la: `sunt,` → `sunt`
    **Apply:** `Isa.9.17` la: `loquuntur,` → `loquuntur.`
    **Apply:** `Isa.9.17` la: `nē sīc` → `Nē sīc`

108. **9:18** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Isa.9.18` la: `et, incēnsā` → `et incēnsā`

109. **9:21** (punct) 2.4 no comma before et joining the two subjects of one participle; the refrain a sentence (as 9:12)
    **Apply:** `Isa.9.21` la: `Ephrāimītā,` → `Ephrāimītā`
    **Apply:** `Isa.9.21` la: `cōnspīrantibus,` → `cōnspīrantibus.`
    **Apply:** `Isa.9.21` la: `nē` → `Nē`

110. **10:2** (punct) 2.4 no comma before -que joining the two gerundive phrases under ad
    **Apply:** `Isa.10.2` la: `causās,` → `causās`

111. **10:3** (punct) after-? flag: a new question, capital; aut (alternative) lowercase (2.5, Job 6:5)
    **Apply:** `Isa.10.3` la: `ad quem` → `Ad quem`
    **Apply:** `Isa.10.3` la: `Aut` → `aut`

112. **10:13** (punct) 2.4 no comma before -que, none after ut before the ablative absolute; colon → ;
    **Apply:** `Isa.10.13` la: `vīribus,` → `vīribus`
    **Apply:** `Isa.10.13` la: `ut,` → `ut`
    **Apply:** `Isa.10.13` la: `dīriperem:` → `dīriperem;`

113. **10:14** (punct) 4B no comma in the short vel … vel pair
    **Apply:** `Isa.10.14` la: `movente,` → `movente`

114. **10:17** (punct) 2.4 no comma before et joining two subjects of sit; note unchanged
    **Apply:** `Isa.10.17` la: `igne,` → `igne`

115. **10:18** (punct) 4B no comma in the short tum … tum pair
    **Apply:** `Isa.10.18` la: `animās,` → `animās`

116. **10:22** (punct) 2.3 colon after the concessive clause → ,
    **Apply:** `Isa.10.22` la: `arēnā:` → `arēnā,`

117. **10:26** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Isa.10.26` la: `et,` → `et`

118. **10:29** (punct) 2.3 ; before the apostrophes of 10:30
    **Apply:** `Isa.10.29` la: `fugiente,` → `fugiente;`

119. **10:30** (punct) 2.4 vocatives marked off; colon → ; ; verse end ; (asyndetic clauses)
    **Apply:** `Isa.10.30` la: `ululātum` → `ululātum,`
    **Apply:** `Isa.10.30` la: `Gallima:` → `Gallima;`
    **Apply:** `Isa.10.30` la: `attende` → `attende,`
    **Apply:** `Isa.10.30` la: `Anāthōtha,` → `Anāthōtha;`

120. **11:6** (punct) 2.2 verse-final colon → ; (the series runs on in 11:7)
    **Apply:** `Isa.11.6` la: `parvulus:` → `parvulus;`

121. **11:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.11.7` la: `pullīs:` → `pullīs;`

122. **11:9** (punct) 2.3 ; before quoniam → ,
    **Apply:** `Isa.11.9` la: `monte;` → `monte,`

123. **11:11** (punct) 2.4 no comma before et ending the list
    **Apply:** `Isa.11.11` la: `Hemāthā,` → `Hemāthā`

124. **11:15** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Isa.11.15` la: `et,` → `et`

125. **12:4** (punct) 2.2 colons between parallel imperatives → ;
    **Apply:** `Isa.12.4` la: `grātiās:` → `grātiās;`
    **Apply:** `Isa.12.4` la: `invocāte:` → `invocāte;`

126. **12:6** (punct) 2.4 vocative marked off; colon before nam → ;
    **Apply:** `Isa.12.6` la: `ovā` → `ovā,`
    **Apply:** `Isa.12.6` la: `habitātrīx:` → `habitātrīx;`

127. **13:6** (punct) 2.2 colon before enim → ;
    **Apply:** `Isa.13.6` la: `Ejulāte:` → `Ejulāte;`

128. **13:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Isa.13.11` la: `noxam:` → `noxam;`

129. **13:17** (punct) 2.3 colon before the relative clause → ,; no comma before -que joining the participle phrases
    **Apply:** `Isa.13.17` la: `Mēdōs:` → `Mēdōs,`
    **Apply:** `Isa.13.17` la: `dēspicientēs,` → `dēspicientēs`

130. **13:18** (punct) 2.2 colon → ;
    **Apply:** `Isa.13.18` la: `ēlīdent:` → `ēlīdent;`

131. **13:20** (punct) 2.2 colon → ;
    **Apply:** `Isa.13.20` la: `habitābitur:` → `habitābitur;`

132. **13:21** (punct) 2.2 colons (inner and verse-final, the list of clauses runs on into 13:22) → ;
    **Apply:** `Isa.13.21` la: `faunī:` → `faunī;`
    **Apply:** `Isa.13.21` la: `satyrī:` → `satyrī;`

133. **14:1** (punct) 2.2 verse-final colon, the narrative runs on (14:2 arcessītōsque) → ;
    **Apply:** `Isa.14.1` la: `cōnsociātīs:` → `cōnsociātīs;`

134. **14:11** (punct) 2.5 a new question after 14:10's ? takes a capital; colon before -que clause → ,
    **Apply:** `Isa.14.11` la: `dēpressāque` → `Dēpressāque`
    **Apply:** `Isa.14.11` la: `lumbrīcī:` → `lumbrīcī,`

135. **14:13** (punct) 2.2 colon inside the speech leading into nothing → ;
    **Apply:** `Isa.14.13` la: `scandam:` → `scandam;`

136. **14:18** (punct) 2.2 verse-final colon before the contrast at tū → ;
    **Apply:** `Isa.14.18` la: `honōrificē:` → `honōrificē;`

137. **14:22** (punct) ruling 4B: et … et list of single words, no commas
    **Apply:** `Isa.14.22` la: `nōmen,` → `nōmen`
    **Apply:** `Isa.14.22` la: `reliquiās,` → `reliquiās`
    **Apply:** `Isa.14.22` la: `nepōtēs,` → `nepōtēs`

138. **14:23** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Isa.14.23` la: `habitātiōnem,` → `habitātiōnem`

139. **14:26** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Isa.14.26` la: `dēcrētum:` → `dēcrētum;`

140. **14:27** (punct) flag after ?: second question takes a capital; no comma after nam before the nested clause
    **Apply:** `Isa.14.27` la: `Nam,` → `Nam`
    **Apply:** `Isa.14.27` la: `ejusque` → `Ejusque`

141. **14:29** (punct) 2.4 vocative marked off; colon before nam → ;
    **Apply:** `Isa.14.29` la: `gaudē` → `gaudē,`
    **Apply:** `Isa.14.29` la: `cædēbat:` → `cædēbat;`

142. **14:31** (punct) 2.4 vocatives marked off; colons between clauses and before enim → ;
    **Apply:** `Isa.14.31` la: `Ejulā porta: quirītāre urbs:` → `Ejulā, porta; quirītāre, urbs;`
    **Apply:** `Isa.14.31` la: `dissolveris` → `dissolveris,`
    **Apply:** `Isa.14.31` la: `Palæstīna:` → `Palæstīna;`

143. **15:1** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Isa.15.1` la: `Mōabītārum:` → `Mōabītārum;`

144. **15:2** (punct) 2.4 no comma before -que joining the two ablatives absolute; verse-final colon, new main clause follows → ;
    **Apply:** `Isa.15.2` la: `rāsīs,` → `rāsīs`
    **Apply:** `Isa.15.2` la: `mentīs:` → `mentīs;`

145. **15:3** (punct) 2.2 colon → ;
    **Apply:** `Isa.15.3` la: `sunt:` → `sunt;`

146. **15:4** (punct) 2.4 no comma before et joining two subjects
    **Apply:** `Isa.15.4` la: `Hesebōn,` → `Hesebōn`

147. **15:5** (punct) 2.2 colons (inner and verse-final, the nempe series runs on) → ;
    **Apply:** `Isa.15.5` la: `perveniunt:` → `perveniunt;`
    **Apply:** `Isa.15.5` la: `clāmor:` → `clāmor;`

148. **15:6** (punct) 2.2 colon → ;
    **Apply:** `Isa.15.6` la: `aqua:` → `aqua;`

149. **15:7** (punct) 2.4 no comma between subject and verb
    **Apply:** `Isa.15.7` la: `facultātēs,` → `facultātēs`

150. **16:3** (punct) 2.2 colons between parallel imperatives (and verse-final, 16:4 goes on) → ;
    **Apply:** `Isa.16.3` la: `cōnsiliō:` → `cōnsiliō;`
    **Apply:** `Isa.16.3` la: `ratiōnem:` → `ratiōnem;`
    **Apply:** `Isa.16.3` la: `merīdiē:` → `merīdiē;`
    **Apply:** `Isa.16.3` la: `disjectōs:` → `disjectōs;`
    **Apply:** `Isa.16.3` la: `vagōs:` → `vagōs;`

151. **16:4** (punct) 2.2 colon before nam → ;
    **Apply:** `Isa.16.4` la: `latebra:` → `latebra;`

152. **16:8** (punct) 2.2 colon → ;; 2.3 colon before the second relative clause → ,
    **Apply:** `Isa.16.8` la: `succīduntur:` → `succīduntur;`
    **Apply:** `Isa.16.8` la: `pererrant:` → `pererrant,`

153. **16:9** (punct) 2.4 vocative marked off
    **Apply:** `Isa.16.9` la: `aspergēns` → `aspergēns,`

154. **16:10** (punct) 2.2 colons between clauses → ;
    **Apply:** `Isa.16.10` la: `ovātur:` → `ovātur;`
    **Apply:** `Isa.16.10` la: `clāmātur:` → `clāmātur;`
    **Apply:** `Isa.16.10` la: `factor:` → `factor;`

155. **16:14** (punct) 2.4 no comma before et joining two predicates
    **Apply:** `Isa.16.14` la: `sint,` → `sint`

156. **17:3** (punct) ruling 4B: et … et of short phrases, no comma
    **Apply:** `Isa.17.3` la: `præsidiō,` → `præsidiō`

157. **17:8** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Isa.17.8` la: `lūcōs,` → `lūcōs`

158. **17:10** (punct) 2.4 participle phrase marked off; 2.2 colon → ;
    **Apply:** `Isa.17.10` la: `tū` → `tū,`
    **Apply:** `Isa.17.10` la: `fueris:` → `fueris;`

159. **17:12** (punct) 2.2 colon between the parallel exclamations → ;
    **Apply:** `Isa.17.12` la: `tumultuantium:` → `tumultuantium;`

160. **17:13** (punct) 2.4 participle phrase marked off; no comma before aut joining two phrases of one comparison
    **Apply:** `Isa.17.13` la: `populī` → `populī,`
    **Apply:** `Isa.17.13` la: `stipula,` → `stipula`

161. **17:14** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Isa.17.14` la: `ingruet:` → `ingruet;`
    **Apply:** `Isa.17.14` la: `dēpopulantur:` → `dēpopulantur;`

162. **18:2** (punct) 2.4 vocative marked off; colon before the apposition → ,; verse-final colon → . (18:3 begins a new address, NRSVue ¶)
    **Apply:** `Isa.18.2` la: `Īte` → `Īte,`
    **Apply:** `Isa.18.2` la: `nūntiī` → `nūntiī,`
    **Apply:** `Isa.18.2` la: `formīdābilissimum:` → `formīdābilissimum,`
    **Apply:** `Isa.18.2` la: `flūminibus:` → `flūminibus.`

163. **18:3** (punct) 2.5 capital: a new sentence after 18:2's full stop
    **Apply:** `Isa.18.3` la: `ō omnēs` → `Ō omnēs`

164. **18:6** (punct) 4B no comma in a short tum … tum list
    **Apply:** `Isa.18.6` la: `ālitibus,` → `ālitibus`

165. **18:7** (punct) 2.4 relative clause closed (as 18:2)
    **Apply:** `Isa.18.7` la: `ipsum` → `ipsum,`

166. **19:1** (punct) 2.4 participle phrase marked off
    **Apply:** `Isa.19.1` la: `nūbe` → `nūbe,`

167. **19:3** (punct) 2.4 no comma before -que closing a series; verse-final colon → ; (the main clause dēdamque follows)
    **Apply:** `Isa.19.3` la: `ventriloquōs,` → `ventriloquōs`
    **Apply:** `Isa.19.3` la: `cōnsulant:` → `cōnsulant;`

168. **19:5** (punct) 2.2 colon → ;
    **Apply:** `Isa.19.5` la: `fluvius:` → `fluvius;`

169. **19:6** (punct) 2.2 colons → ;
    **Apply:** `Isa.19.6` la: `aggerātī:` → `aggerātī;`
    **Apply:** `Isa.19.6` la: `dēprimētur:` → `dēprimētur;`

170. **19:11** (punct) 2.2 colon → ;, colon before the question → . and capital; no comma before the acc. and inf.
    **Apply:** `Isa.19.11` la: `prīncipēs:` → `prīncipēs;`
    **Apply:** `Isa.19.11` la: `cōnsilium:` → `cōnsilium.`
    **Apply:** `Isa.19.11` la: `audēbitisne` → `Audēbitisne`
    **Apply:** `Isa.19.11` la: `dīcere,` → `dīcere`

171. **19:12** (punct) flag after ?: a new sentence, capital
    **Apply:** `Isa.19.12` la: `age` → `Age`

172. **19:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.19.13` la: `prīncipēs:` → `prīncipēs;`

173. **19:16** (punct) 2.2 verse-final colon, the sentence runs on (tantōque) → ;
    **Apply:** `Isa.19.16` la: `vibrābit:` → `vibrābit;`

174. **19:18** (punct) 2.4 no comma before -que joining the participle phrases; colon before the relative → ,
    **Apply:** `Isa.19.18` la: `Chananæō:` → `Chananæō`
    **Apply:** `Isa.19.18` la: `jūrantēs:` → `jūrantēs,`

175. **19:19** (punct) 2.3 verse-final colon before the relative quæ (19:20) → ,
    **Apply:** `Isa.19.19` la: `cōnfīnia:` → `cōnfīnia,`

176. **19:20** (punct) 2.4 ablative absolute after quō closed by a comma
    **Apply:** `Isa.19.20` la: `invocantibus` → `invocantibus,`

177. **19:23** (punct) 4B no comma in a short et … et list
    **Apply:** `Isa.19.23` la: `Ægyptum,` → `Ægyptum`

178. **20:1** (punct) 2.4 participle phrase marked off; verse-final colon before the main clause (eō tempore locūtus est) → ,
    **Apply:** `Isa.20.1` la: `Tartān` → `Tartān,`
    **Apply:** `Isa.20.1` la: `missus` → `missus,`
    **Apply:** `Isa.20.1` la: `cēpit:` → `cēpit,`

179. **20:2** (punct) 2.2 colon between sentences → . and capital (Quod cum … 20:3 sīc dīxit)
    **Apply:** `Isa.20.2` la: `dētraheret: quod` → `dētraheret. Quod`

180. **20:3** (punct) 2.3 ; after the quemadmodum clause before its main clause (sīc abiget) → ,
    **Apply:** `Isa.20.3` la: `esset;` → `esset,`

181. **20:4** (punct) 2.4 no comma before -que joining the objects
    **Apply:** `Isa.20.4` la: `Ægyptiōs,` → `Ægyptiōs`

182. **20:5** (punct) 2.2 colon → ;
    **Apply:** `Isa.20.5` la: `decoris:` → `decoris;`

183. **21:3** (punct) 2.2 colons → ;
    **Apply:** `Isa.21.3` la: `latera:` → `latera;`
    **Apply:** `Isa.21.3` la: `parturientium:` → `parturientium;`
    **Apply:** `Isa.21.3` la: `percellor:` → `percellor;`
    **Apply:** `Isa.21.3` la: `perturbor:` → `perturbor;`

184. **21:4** (punct) 2.2 colons → ;, verse-final → . (21:5 a new image)
    **Apply:** `Isa.21.4` la: `palpitat:` → `palpitat;`
    **Apply:** `Isa.21.4` la: `perterret:` → `perterret;`
    **Apply:** `Isa.21.4` la: `horrōrem:` → `horrōrem.`

185. **21:5** (punct) 2.5 capital after 21:4's stop; colons → ;; vocative marked off
    **Apply:** `Isa.21.5` la: `adōrnātur` → `Adōrnātur`
    **Apply:** `Isa.21.5` la: `speculātōre:` → `speculātōre;`
    **Apply:** `Isa.21.5` la: `pōtātur:` → `pōtātur;`
    **Apply:** `Isa.21.5` la: `surgite prīncipēs:` → `surgite, prīncipēs,`

186. **21:10** (punct) 2.4 no comma before -que joining the vocatives
    **Apply:** `Isa.21.10` la: `mea,` → `mea`

187. **21:11** (punct) flag after ?: the repeated question a new sentence, capital; vocatives marked off
    **Apply:** `Isa.21.11` la: `“Custōs` → `“Custōs,`
    **Apply:** `Isa.21.11` la: `custōs` → `Custōs,`

188. **21:12** (punct) 2.2 speech with inquit: comma, not colon (decision 101, Quibus Pharaō, “…,” inquit); colons → ;
    **Apply:** `Isa.21.12` la: `custōs:` → `custōs,`
    **Apply:** `Isa.21.12` la: `nox:` → `nox;`
    **Apply:** `Isa.21.12` la: `licet:` → `licet;`

189. **21:14** (punct) 2.2 colon → ;
    **Apply:** `Isa.21.14` la: `Thēmānī:` → `Thēmānī;`

190. **22:3** (punct) 2.2 colon → ;
    **Apply:** `Isa.22.3` la: `vīnctī:` → `vīnctī;`

191. **22:5** (punct) 2.4 no comma before -que closing a series
    **Apply:** `Isa.22.5` la: `dēpopulātiōnis,` → `dēpopulātiōnis`

192. **22:12** (punct) 2.4 no comma before -que
    **Apply:** `Isa.22.12` la: `tondendum,` → `tondendum`

193. **22:13** (punct) 2.2 ; before nam
    **Apply:** `Isa.22.13` la: `pōtēmus,` → `pōtēmus;`

194. **22:19** (punct) no comma after the conjunction before the ablative absolute (5A)
    **Apply:** `Isa.22.19` la: `ita,` → `ita`

195. **22:22** (punct) 5A no comma after ut before the nested clause; verse-final colon → ; (eumque fīgam follows)
    **Apply:** `Isa.22.22` la: `ut,` → `ut`
    **Apply:** `Isa.22.22` la: `aperiat:` → `aperiat;`

196. **22:24** (punct) no comma inside the ā … ad range
    **Apply:** `Isa.22.24` la: `vāsīs,` → `vāsīs`

197. **23:2** (punct) 2.4 vocative marked off
    **Apply:** `Isa.23.2` la: `Obmūtēscite` → `Obmūtēscite,`

198. **23:4** (punct) vocative marked off; ; before nam; colon before the speech no inquit introduces (decision 101)
    **Apply:** `Isa.23.4` la: `Ērubēsce Sīdōn:` → `Ērubēsce, Sīdōn;`
    **Apply:** `Isa.23.4` la: `potentia.` → `potentia:`

199. **23:6** (punct) 2.4 vocative marked off
    **Apply:** `Isa.23.6` la: `ejulāte` → `ejulāte,`

200. **23:10** (punct) vocative marked off; colon → ;
    **Apply:** `Isa.23.10` la: `flūminis` → `flūminis,`
    **Apply:** `Isa.23.10` la: `Cilicia:` → `Cilicia;`

201. **23:12** (punct) 2.2 colon → ;
    **Apply:** `Isa.23.12` la: `Sīdōn:` → `Sīdōn;`

202. **23:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.23.13` la: `silvānīs:` → `silvānīs;`

203. **23:14** (punct) vocative marked off; ; before nam
    **Apply:** `Isa.23.14` la: `Ejulāte` → `Ejulāte,`
    **Apply:** `Isa.23.14` la: `Cilicæ:` → `Cilicæ;`

204. **23:15** (punct) 2.2 colon → . before the connecting relative's new sentence
    **Apply:** `Isa.23.15` la: `ætās: quibus` → `ætās. Quibus`

205. **23:16** (punct) 2.2 colons between the commands → ;
    **Apply:** `Isa.23.16` la: `citharam:` → `citharam;`
    **Apply:** `Isa.23.16` la: `oblīta:` → `oblīta;`
    **Apply:** `Isa.23.16` la: `bene:` → `bene;`

206. **24:1** (punct) 4B no comma in a short et … et pair
    **Apply:** `Isa.24.1` la: `inversūrus,` → `inversūrus`

207. **24:2** (punct) 2.2 verse-final colon → . (24:3 a new sentence)
    **Apply:** `Isa.24.2` la: `differat:` → `differat.`

208. **24:3** (punct) capital after 24:2's stop; colon before quoniam → ,
    **Apply:** `Isa.24.3` la: `adeō` → `Adeō`
    **Apply:** `Isa.24.3` la: `terra:` → `terra,`

209. **24:4** (punct) 2.2 colons → ;
    **Apply:** `Isa.24.4` la: `tellūs:` → `tellūs;`
    **Apply:** `Isa.24.4` la: `orbis:` → `orbis;`

210. **24:5** (punct) verse-final colon after the quia clause before its main clause (ideō …) → ,
    **Apply:** `Isa.24.5` la: `æternum:` → `æternum,`

211. **24:6** (punct) 2.4 ablative absolute marked off
    **Apply:** `Isa.24.6` la: `terræ` → `terræ,`

212. **24:7** (punct) 2.2 colons → ;
    **Apply:** `Isa.24.7` la: `mustum:` → `mustum;`
    **Apply:** `Isa.24.7` la: `vītēs:` → `vītēs;`
    **Apply:** `Isa.24.7` la: `hilarēs:` → `hilarēs;`

213. **24:8** (punct) 2.2 colons → ;
    **Apply:** `Isa.24.8` la: `voluptās: \q2` → `voluptās; \q2`
    **Apply:** `Isa.24.8` la: `exsultantium:` → `exsultantium;`
    **Apply:** `Isa.24.8` la: `citharæ voluptās:` → `citharæ voluptās;`

214. **24:9** (punct) 2.2 colon → ;, verse-final → . (new stanza)
    **Apply:** `Isa.24.9` la: `vīnum:` → `vīnum;`
    **Apply:** `Isa.24.9` la: `tēmētum:` → `tēmētum.`

215. **24:10** (punct) capital after 24:9's stop; colons → ;
    **Apply:** `Isa.24.10` la: `frācta` → `Frācta`
    **Apply:** `Isa.24.10` la: `nēquam:` → `nēquam;`
    **Apply:** `Isa.24.10` la: `aditus:` → `aditus;`

216. **24:11** (punct) 2.2 colons → ;
    **Apply:** `Isa.24.11` la: `vīcīs:` → `vīcīs;`
    **Apply:** `Isa.24.11` la: `gaudium:` → `gaudium;`
    **Apply:** `Isa.24.11` la: `voluptās:` → `voluptās;`

217. **24:17** (punct) 4B no comma in an et … et list of single words
    **Apply:** `Isa.24.17` la: `pavor,` → `pavor`
    **Apply:** `Isa.24.17` la: `fovea,` → `fovea`

218. **24:18** (punct) 2.2 colons → ;, ; before nam; 5A no comma after nam before the ablative absolute
    **Apply:** `Isa.24.18` la: `foveam:` → `foveam;`
    **Apply:** `Isa.24.18` la: `laqueō:` → `laqueō;`
    **Apply:** `Isa.24.18` la: `nam,` → `nam`

219. **24:19** (punct) 2.2 colons → ;
    **Apply:** `Isa.24.19` la: `Rumpētur tellūs: \q2 dissolvētur tellūs: \q2 commovēbitur tellūs:` → `Rumpētur tellūs; \q2 dissolvētur tellūs; \q2 commovēbitur tellūs;`

220. **24:21** (punct) 2.2 verse-final colon → ; (vīnctīque follows)
    **Apply:** `Isa.24.21` la: `terrā:` → `terrā;`

221. **25:1** (punct) 2.4 vocative marked off
    **Apply:** `Isa.25.1` la: `Tē` → `Tē,`

222. **25:8** (punct) 2.2 ; before nam
    **Apply:** `Isa.25.8` la: `terrārum:` → `terrārum;`

223. **25:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Isa.25.9` la: `servāvit:` → `servāvit;`

224. **25:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Isa.25.11` la: `natandum:` → `natandum;`

225. **26:4** (punct) 2.2 ; before nam (note checked: Hebrew בְּיָהּ יְהוָה, at its word)
    **Apply:** `Isa.26.4` la: `perpetuum:` → `perpetuum;`

226. **26:5** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Isa.26.5` la: `habitantēs:` → `habitantēs;`

227. **26:7** (punct) 2.3 two main clauses with own subjects, no conjunction → ;
    **Apply:** `Isa.26.7` la: `æquitās,` → `æquitās;`

228. **26:8** (punct) 2.4 vocative marked off
    **Apply:** `Isa.26.8` la: `sententiārum Jōva` → `sententiārum, Jōva,`

229. **26:9** (punct) 2.2 ; before nam
    **Apply:** `Isa.26.9` la: `invigilāns:` → `invigilāns;`

230. **26:11** (punct) 2.2 colons between clauses → ;
    **Apply:** `Isa.26.11` la: `cernunt:` → `cernunt;`
    **Apply:** `Isa.26.11` la: `pudēbit:` → `pudēbit;`

231. **26:12** (punct) 2.4 vocative marked off
    **Apply:** `Isa.26.12` la: `Tū Jōva` → `Tū, Jōva,`

232. **26:13** (punct) 2.4 colon closing the cum clause → ,
    **Apply:** `Isa.26.13` la: `tē:` → `tē,`

233. **26:14** (punct) 2.2 colon → ;
    **Apply:** `Isa.26.14` la: `resurgent:` → `resurgent;`

234. **26:15** (punct) 2.4 vocative marked off
    **Apply:** `Isa.26.15` la: `gentem Jōva,` → `gentem, Jōva,`

235. **26:16** (punct) 2.2 colon → ;
    **Apply:** `Isa.26.16` la: `cūra:` → `cūra;`

236. **26:17** (punct) 2.4 vocative marked off
    **Apply:** `Isa.26.17` la: `tē` → `tē,`

237. **26:19** (punct) 2.2 colon → ;
    **Apply:** `Isa.26.19` la: `resurgent:` → `resurgent;`

238. **26:20** (punct) 2.2 colon → ;
    **Apply:** `Isa.26.20` la: `conclūde:` → `conclūde;`

239. **26:21** (punct) 2.2 colon → ;
    **Apply:** `Isa.26.21` la: `vindicanda:` → `vindicanda;`

240. **27:1** (punct) 2.4 no comma before -que closing a series
    **Apply:** `Isa.27.1` la: `magnō,` → `magnō`

241. **27:4** (punct) 2.2 colons (inner and verse-final, 27:5 aliōquī goes on) → ;
    **Apply:** `Isa.27.4` la: `īrācundus:` → `īrācundus;`
    **Apply:** `Isa.27.4` la: `incendam:` → `incendam;`

242. **27:9** (punct) 2.4 the quālēs clause marked off
    **Apply:** `Isa.27.9` la: `sint` → `sint,`

243. **27:10** (punct) 2.4 no comma before -que joining two participles
    **Apply:** `Isa.27.10` la: `dērelicta,` → `dērelicta`

244. **27:11** (punct) 2.2 colon → ;
    **Apply:** `Isa.27.11` la: `veniant:` → `veniant;`

245. **27:12** (punct) 2.4 vocative marked off
    **Apply:** `Isa.27.12` la: `colligēminī` → `colligēminī,`

246. **27:13** (punct) 2.4 no comma before et joining two subjects of venient
    **Apply:** `Isa.27.13` la: `Assyriā,` → `Assyriā`

247. **28:2** (punct) 2.4 no comma before -que joining two nouns
    **Apply:** `Isa.28.2` la: `procella,` → `procella`

248. **28:7** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Isa.28.7` la: `tēmētō:` → `tēmētō;`
    **Apply:** `Isa.28.7` la: `errant:` → `errant;`

249. **28:9** (punct) 2.4 no comma after ut before the nested indirect question; no comma before et joining two accusatives; after ? flag: quemve is the alternative, lowercase stays
    **Apply:** `Isa.28.9` la: `ut,` → `ut`
    **Apply:** `Isa.28.9` la: `Dēliculōs,` → `Dēliculōs`

250. **28:10** (punct) 2.3 list items with commas of their own: colons → ;
    **Apply:** `Isa.28.10` la: `præcipe: ad` → `præcipe; ad`
    **Apply:** `Isa.28.10` la: `præcipe: \q2` → `præcipe; \q2`
    **Apply:** `Isa.28.10` la: `normam: ad` → `normam; ad`
    **Apply:** `Isa.28.10` la: `normam: \q2` → `normam; \q2`

251. **28:13** (punct) 2.3 list colons → ;; colon before the ut clause → ,; 4B no commas in the short et … et list
    **Apply:** `Isa.28.13` la: `præcipe: ad` → `præcipe; ad`
    **Apply:** `Isa.28.13` la: `præcipe: \q2` → `præcipe; \q2`
    **Apply:** `Isa.28.13` la: `normam: ad` → `normam; ad`
    **Apply:** `Isa.28.13` la: `normam: \q2` → `normam; \q2`
    **Apply:** `Isa.28.13` la: `ibi:` → `ibi,`
    **Apply:** `Isa.28.13` la: `eant,` → `eant`
    **Apply:** `Isa.28.13` la: `ruant,` → `ruant`
    **Apply:** `Isa.28.13` la: `frangantur,` → `frangantur`
    **Apply:** `Isa.28.13` la: `inrētiantur,` → `inrētiantur`

252. **28:15** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `Isa.28.15` la: `dīcitis,` → `dīcitis`

253. **28:17** (punct) 2.4 no comma before et joining objects of one verb; verse-final colon → ; (28:18 goes on)
    **Apply:** `Isa.28.17` la: `normam,` → `normam`
    **Apply:** `Isa.28.17` la: `aqua:` → `aqua;`

254. **28:18** (punct) 2.2 colons → ;
    **Apply:** `Isa.28.18` la: `cautiō:` → `cautiō;`
    **Apply:** `Isa.28.18` la: `prōterēminī:` → `prōterēminī;`

255. **28:19** (punct) 2.4 no comma after ac before the nested clause; colons → ;
    **Apply:** `Isa.28.19` la: `ac,` → `ac`
    **Apply:** `Isa.28.19` la: `comprehendet:` → `comprehendet;`
    **Apply:** `Isa.28.19` la: `noctēsque:` → `noctēsque;`

256. **28:20** (punct) 2.2 colon → ;
    **Apply:** `Isa.28.20` la: `exporrigat:` → `exporrigat;`

257. **28:22** (punct) 2.2 ; before nam
    **Apply:** `Isa.28.22` la: `pœnæ:` → `pœnæ;`

258. **28:23** (punct) 2.2 colon → ;
    **Apply:** `Isa.28.23` la: `audīte:` → `audīte;`

259. **28:25** (punct) 2.4 no comma before et joining objects, none between object and verb
    **Apply:** `Isa.28.25` la: `trīticum,` → `trīticum`
    **Apply:** `Isa.28.25` la: `zēam,` → `zēam`

260. **28:27** (punct) 2.2 colon before sed → ;; 2.4 no comma before et joining two pairs of one verb
    **Apply:** `Isa.28.27` la: `volvitur:` → `volvitur;`
    **Apply:** `Isa.28.27` la: `perticā gith, \q2` → `perticā gith \q2`

261. **28:28** (punct) 2.2 ; before enim
    **Apply:** `Isa.28.28` la: `teruntur:` → `teruntur;`

262. **29:1** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Isa.29.1` la: `Dāvīdī:` → `Dāvīdī;`
    **Apply:** `Isa.29.1` la: `annō:` → `annō;`

263. **29:8** (punct) 2.4 no comma before -que joining the two predicates of sē
    **Apply:** `Isa.29.8` la: `sē,` → `sē`

264. **29:11** (punct) 2.2 verse-final colon → ; (29:12 rūrsum sī … the second case)
    **Apply:** `Isa.29.11` la: `obsignātum:` → `obsignātum;`

265. **29:12** (punct) colon inside the sī clause → , (as 29:11); 2.4 no comma before the acc. and inf.
    **Apply:** `Isa.29.12` la: `inlitterātō:` → `inlitterātō,`
    **Apply:** `Isa.29.12` la: `neget,` → `neget`

266. **29:13** (punct) 2.4 participle phrases marked off; verse-final colon closing the quoniam clause → , (main clause proptereā, 29:14)
    **Apply:** `Isa.29.13` la: `iste` → `iste,`
    **Apply:** `Isa.29.13` la: `disciplīna:` → `disciplīna,`

267. **29:19** (punct) 2.4 verse-final colon before the quippe ablative absolutes (29:20) → ,
    **Apply:** `Isa.29.19` la: `exsultābunt:` → `exsultābunt,`

268. **29:22** (punct) 2.4 relative clause marked off; verse-final colon before sed (29:23) → ;
    **Apply:** `Isa.29.22` la: `is` → `is,`
    **Apply:** `Isa.29.22` la: `ērubēscent:` → `ērubēscent;`

269. **29:23** (punct) verse-final colon between the two cum clauses (29:24 cumque) → ,
    **Apply:** `Isa.29.23` la: `reformīdāre:` → `reformīdāre,`

270. **30:1** (punct) verse-final colon before the second relative (30:2 quī pergunt) → ,
    **Apply:** `Isa.30.1` la: `peccātō:` → `peccātō,`

271. **30:4** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Isa.30.4` la: `lēgātī:` → `lēgātī;`

272. **30:6** (punct) 2.4 no comma before -que joining the ablatives, none between verb phrase and object or its prepositional phrase
    **Apply:** `Isa.30.6` la: `dorsīs,` → `dorsīs`
    **Apply:** `Isa.30.6` la: `tūberibus,` → `tūberibus`
    **Apply:** `Isa.30.6` la: `thēsaurōs,` → `thēsaurōs`

273. **30:10** (punct) 2.2 speech without inquit takes a colon (ruling 2026-12-12); colons between parallel commands → ;
    **Apply:** `Isa.30.10` la: `dīcunt,` → `dīcunt:`
    **Apply:** `Isa.30.10` la: `prævidēre”:` → `prævidēre”;`
    **Apply:** `Isa.30.10` la: `fātidicīs,` → `fātidicīs:`
    **Apply:** `Isa.30.10` la: `sāna:` → `sāna;`
    **Apply:** `Isa.30.10` la: `blanda:` → `blanda;`
    **Apply:** `Isa.30.10` la: `fallāciās:` → `fallāciās;`

274. **30:11** (punct) 2.2 colons between parallel commands → ;
    **Apply:** `Isa.30.11` la: `viā:` → `viā;`
    **Apply:** `Isa.30.11` la: `sēmitā:` → `sēmitā;`

275. **30:12** (punct) verse-final colon closing the quoniam clause (main clause proptereā, 30:13) → ,
    **Apply:** `Isa.30.12` la: `innītiminī:` → `innītiminī,`

276. **30:13** (punct) 2.4 no comma before et ending a list
    **Apply:** `Isa.30.13` la: `cadūcā,` → `cadūcā`

277. **30:17** (punct) 2.4 comma before the ut clause completing eō usque (as 25:2 eō redēgeris, ut)
    **Apply:** `Isa.30.17` la: `usque` → `usque,`

278. **30:19** (punct) 2.2 colon → ;
    **Apply:** `Isa.30.19` la: `flēbitis:` → `flēbitis;`

279. **30:20** (punct) 2.4 no comma before -que joining the objects
    **Apply:** `Isa.30.20` la: `pānem,` → `pānem`

280. **30:21** (punct) 2.3 two main clauses in the speech → ;; colon before the sī clause → ,
    **Apply:** `Isa.30.21` la: `est,` → `est;`
    **Apply:** `Isa.30.21` la: `eam”:` → `eam,”`

281. **30:22** (punct) 2.4 no comma before et joining objects of one verb
    **Apply:** `Isa.30.22` la: `vestra,` → `vestra`

282. **30:25** (punct) 2.4 no comma before -que joining two phrases of one verb
    **Apply:** `Isa.30.25` la: `montibus,` → `montibus`

283. **30:29** (punct) 2.3 colon between members with commas of their own → ;
    **Apply:** `Isa.30.29` la: `indīcitur:` → `indīcitur;`

284. **30:31** (punct) 2.2 verse-final colon leading into nothing → ; (30:32 ac goes on)
    **Apply:** `Isa.30.31` la: `fūste:` → `fūste;`

285. **31:1** (punct) 2.2 colons leading into nothing: , (et equitibus shares cōnfīdunt), ; before neque
    **Apply:** `Isa.31.1` la: `multīs:` → `multīs,`
    **Apply:** `Isa.31.1` la: `prævalidīs:` → `prævalidīs;`

286. **31:3** (punct) 2.2 colon → ;; no comma after et before the ablative absolute
    **Apply:** `Isa.31.3` la: `spīritūs:` → `spīritūs;`
    **Apply:** `Isa.31.3` la: `et,` → `et`

287. **31:4** (punct) 2.2 quālis … tālis: colon → ,
    **Apply:** `Isa.31.4` la: `cēdit:` → `cēdit,`

288. **31:5** (punct) 2.2 colon → ;
    **Apply:** `Isa.31.5` la: `Hierosolymam:` → `Hierosolymam;`

289. **31:7** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Isa.31.7` la: `fēcerint:` → `fēcerint;`

290. **32:2** (punct) 2.2 verse-final colon, the list runs on (neque …) → ,
    **Apply:** `Isa.32.2` la: `terrā:` → `terrā,`

291. **32:9** (punct) 2.4 vocative marked off
    **Apply:** `Isa.32.9` la: `quiētæ` → `quiētæ,`

292. **32:11** (punct) 2.4 vocatives marked off
    **Apply:** `Isa.32.11` la: `Pavēte` → `Pavēte,`
    **Apply:** `Isa.32.11` la: `horrēte` → `horrēte,`

293. **33:1** (punct) 2.2 colons inside the address → ,; between the two cum sentences → ;
    **Apply:** `Isa.33.1` la: `ipse:` → `ipse,`
    **Apply:** `Isa.33.1` la: `prōderis:` → `prōderis,`
    **Apply:** `Isa.33.1` la: `vāstāberis:` → `vāstāberis;`

294. **33:2** (punct) 2.4 vocative
    **Apply:** `Isa.33.2` la: `Jōva` → `Jōva,`

295. **33:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.33.7` la: `plōrant:` → `plōrant;`

296. **33:8** (punct) 2.2 colons between clauses → ;
    **Apply:** `Isa.33.8` la: `itinera:` → `itinera;`
    **Apply:** `Isa.33.8` la: `viātōrēs:` → `viātōrēs;`
    **Apply:** `Isa.33.8` la: `violat:` → `violat;`
    **Apply:** `Isa.33.8` la: `repudiat:` → `repudiat;`
    **Apply:** `Isa.33.8` la: `hominēs:` → `hominēs;`

297. **33:9** (punct) 2.2 colons → ;
    **Apply:** `Isa.33.9` la: `tellūs:` → `tellūs;`
    **Apply:** `Isa.33.9` la: `Libanus:` → `Libanus;`

298. **33:10** (punct) 2.2 colons in a run of short clauses → , and ;
    **Apply:** `Isa.33.10` la: `mē:` → `mē,`
    **Apply:** `Isa.33.10` la: `invehar:` → `invehar;`

299. **33:11** (punct) 2.2 colon → ;
    **Apply:** `Isa.33.11` la: `pariētis:` → `pariētis;`

300. **33:14** (punct) 2.2 colon → ; (the second, before the speech, kept); 2.5 capital after ?: two questions
    **Apply:** `Isa.33.14` la: `sontēs:` → `sontēs;`
    **Apply:** `Isa.33.14` la: `quis` → `Quis`

301. **33:17** (punct) 2.2 colon → ;
    **Apply:** `Isa.33.17` la: `oculīs:` → `oculīs;`

302. **33:18** (punct) 2.2 colon before the speech; 2.5 capitals after ?: separate questions (as 2 Kgs 18:34 Ubi … ? Ubi)
    **Apply:** `Isa.33.18` la: `animō.` → `animō:`
    **Apply:** `Isa.33.18` la: `ubi pūblicānus?` → `Ubi pūblicānus?`
    **Apply:** `Isa.33.18` la: `ubi scrība` → `Ubi scrība`

303. **33:20** (punct) 2.2 colons → ;
    **Apply:** `Isa.33.20` la: `sollemnium:` → `sollemnium;`
    **Apply:** `Isa.33.20` la: `abrumpentur:` → `abrumpentur;`

304. **33:23** (punct) 2.2 verse-final colon → ;
    **Apply:** `Isa.33.23` la: `dīripiant:` → `dīripiant;`

305. **34:1** (punct) 2.4 vocatives; no comma before et joining subjects; 2.2 colons → ; and , (orbis restates tellūs)
    **Apply:** `Isa.34.1` la: `Accēdite gentēs` → `Accēdite, gentēs,`
    **Apply:** `Isa.34.1` la: `et populī attendite:` → `et, populī, attendite;`
    **Apply:** `Isa.34.1` la: `tellūs,` → `tellūs`
    **Apply:** `Isa.34.1` la: `continētur:` → `continētur,`
    **Apply:** `Isa.34.1` la: `orbis,` → `orbis`

306. **34:3** (punct) 2.2 verse-final colon → ;
    **Apply:** `Isa.34.3` la: `montibus:` → `montibus;`

307. **34:11** (punct) 2.4 no comma before -que joining words
    **Apply:** `Isa.34.11` la: `ībēs,` → `ībēs`
    **Apply:** `Isa.34.11` la: `ululæ,` → `ululæ`

308. **34:14** (punct) 2.2 colon → ;
    **Apply:** `Isa.34.14` la: `invicem:` → `invicem;`

309. **34:15** (punct) 2.2 colon → ;
    **Apply:** `Isa.34.15` la: `pullōs:` → `pullōs;`

310. **34:16** (punct) 2.2 colon → ;; before the dependent quoniam clause → , (the first colon, announcing, kept)
    **Apply:** `Isa.34.16` la: `dēerit:` → `dēerit;`
    **Apply:** `Isa.34.16` la: `dēsīderābitur:` → `dēsīderābitur,`

311. **35:1** (punct) 2.4 no comma before et joining subjects
    **Apply:** `Isa.35.1` la: `dēserta,` → `dēserta`

312. **35:3** (punct) 2.2 verse-final colon → ;
    **Apply:** `Isa.35.3` la: `genua:` → `genua;`

313. **35:5** (punct) 2.2 colon → ;
    **Apply:** `Isa.35.5` la: `aurēs:` → `aurēs;`

314. **35:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.35.7` la: `lymphīs:` → `lymphīs;`

315. **35:9** (punct) 2.2 colon before sed → ;
    **Apply:** `Isa.35.9` la: `exstābit:` → `exstābit;`

316. **35:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.35.10` la: `ovantēs:` → `ovantēs;`

317. **36:1** (punct) 2.4 no comma after the time phrase; the ablative absolute closed by a comma (sentence runs into 36:2)
    **Apply:** `Isa.36.1` la: `Ezechīæ,` → `Ezechīæ`
    **Apply:** `Isa.36.1` la: `captīs` → `captīs,`

318. **36:2** (punct) 2.2 colon → . (relative connective opens a sentence); ; before the main clause prōdiit (36:3) → ,
    **Apply:** `Isa.36.2` la: `Ezechīam: quī` → `Ezechīam. Quī`
    **Apply:** `Isa.36.2` la: `cōnstitit;` → `cōnstitit,`

319. **36:3** (punct) 2.2 verse-final colon leading into nothing → . (36:4 Ad quōs a new sentence)
    **Apply:** `Isa.36.3` la: `commentāriēnsis:` → `commentāriēnsis.`

320. **36:4** (punct) 2.5 capital: relative connective after 36:3 .
    **Apply:** `Isa.36.4` la: `ad` → `Ad`

321. **36:5** (punct) 2.5 capital after 36:4 ? (a new sentence, the answer); no comma before et joining subjects
    **Apply:** `Isa.36.5` la: `verba` → `Verba`
    **Apply:** `Isa.36.5` la: `cōnsilium,` → `cōnsilium`

322. **36:7** (punct) 2.4 no comma before the accusative and infinitive; the sī clause closed by , not :
    **Apply:** `Isa.36.7` la: `dīcēs,` → `dīcēs`
    **Apply:** `Isa.36.7` la: `cōnfīdere:` → `cōnfīdere,`

323. **36:9** (punct) 2.5 capital after ?: a second question (as 2 Kgs 18:24)
    **Apply:** `Isa.36.9` la: `et fīdūciam` → `Et fīdūciam`

324. **36:11** (punct) paren flag: brackets kept round the aside, comma after the bracket (as 2 Kgs 18:26)
    **Apply:** `Isa.36.11` la: `Syriacē,` → `Syriacē`
    **Apply:** `Isa.36.11` la: `scīre,)` → `scīre),`

325. **36:12** (para,punct) ¶ change of speaker (the officials asked, Rabsaces answers; NRSVue breaks; 2 Kgs 18:27 has \p); colon → , (ac nōn potius continues the same clause); no comma in a short et … et pair
    **Apply:** `Isa.36.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Isa.36.12` la: `dīcenda:` → `dīcenda,`
    **Apply:** `Isa.36.12` la: `comedant,` → `comedant`

326. **36:14** (punct) 2.2 ; before enim; verse-final colon, nēve runs on → ; (as 2 Kgs 18:29)
    **Apply:** `Isa.36.14` la: `Ezechīās:` → `Ezechīās;`
    **Apply:** `Isa.36.14` la: `dēfendere:` → `dēfendere;`

327. **36:16** (punct) 2.2 colon before nam → . (long reason opening the quoted edict; as 2 Kgs 18:31); no serial comma
    **Apply:** `Isa.36.16` la: `obtemperāre: nam` → `obtemperāre. Nam`
    **Apply:** `Isa.36.16` la: `fīcubus,` → `fīcubus`

328. **36:17** (punct) 2.4 no comma between veniam and its gerundive complement (as 2 Kgs 18:32)
    **Apply:** `Isa.36.17` la: `veniam,` → `veniam`

329. **36:19** (punct) 2.4 no comma before et joining two words; 2.5 capitals after ?: separate questions (as 2 Kgs 18:34)
    **Apply:** `Isa.36.19` la: `Hemāthēnsēs,` → `Hemāthēnsēs`
    **Apply:** `Isa.36.19` la: `ubi` → `Ubi`
    **Apply:** `Isa.36.19` la: `numquid` → `Numquid`

330. **36:21** (punct) 2.2 ; before enim
    **Apply:** `Isa.36.21` la: `retulērunt:` → `retulērunt;`

331. **36:22** (punct) 2.4 no comma between subject and object; the ablative absolute marked off (as 2 Kgs 18:37)
    **Apply:** `Isa.36.22` la: `commentāriīs, Ezechīam` → `commentāriīs Ezechīam,`
    **Apply:** `Isa.36.22` la: `vestīmentīs` → `vestīmentīs,`

332. **37:3** (punct) 4B short et … et list (as 2 Kgs 19:3)
    **Apply:** `Isa.37.3` la: `angustiæ,` → `angustiæ`
    **Apply:** `Isa.37.3` la: `atrōcitātis,` → `atrōcitātis`

333. **37:4** (punct) 2.4 no comma before the ablative of manner; 2.2 colon → . with relative connective (as 2 Kgs 19:4)
    **Apply:** `Isa.37.4` la: `vīventī,` → `vīventī`
    **Apply:** `Isa.37.4` la: `verbīs: quæ` → `verbīs. Quæ`

334. **37:7** (punct) no comma after a conjunction before an ablative absolute (style-rules l.112)
    **Apply:** `Isa.37.7` la: `ut,` → `ut`

335. **37:8** (punct) 2.4 no comma between subject and object, bare participle (as 2 Kgs 19:8)
    **Apply:** `Isa.37.8` la: `reversus,` → `reversus`

336. **37:9** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before the speech in 37:10
    **Apply:** `Isa.37.9` la: `audīret,` → `audīret`
    **Apply:** `Isa.37.9` la: `mandātō.` → `mandātō:`

337. **37:11** (punct) 2.2 colon → , (one question; as 2 Kgs 19:11)
    **Apply:** `Isa.37.11` la: `fēcerint:` → `fēcerint,`

338. **37:16** (punct) 2.4 apposition to the vocative marked off
    **Apply:** `Isa.37.16` la: `armipotēns` → `armipotēns,`

339. **37:17** (punct) 2.4 vocatives; 2.2 parallel clauses → ;
    **Apply:** `Isa.37.17` la: `præbē Jōva` → `præbē, Jōva,`
    **Apply:** `Isa.37.17` la: `audī, aperī Jōva` → `audī; aperī, Jōva,`
    **Apply:** `Isa.37.17` la: `vidē:` → `vidē;`

340. **37:19** (punct) 2.2 colon → ;
    **Apply:** `Isa.37.19` la: `lapidea:` → `lapidea;`

341. **37:20** (punct) 2.4 vocative marked off; no comma before the accusative and infinitive
    **Apply:** `Isa.37.20` la: `tū` → `tū,`
    **Apply:** `Isa.37.20` la: `terrārum,` → `terrārum`

342. **37:21** (punct) 2.2 colon before the speech; the quod clause depends on 37:22 hoc est → ,
    **Apply:** `Isa.37.21` la: `Ezechīæ.` → `Ezechīæ:`
    **Apply:** `Isa.37.21` la: `es:` → `es,`

343. **37:22** (punct) 2.4 no comma between verb and subject (as 2 Kgs 19:21)
    **Apply:** `Isa.37.22` la: `dērīdet,` → `dērīdet`
    **Apply:** `Isa.37.22` la: `movet,` → `movet`

344. **37:23** (punct) after-? flag: capital, a second question (as 2 Kgs 19:22); colon leading into nothing → . (37:24 new sentence)
    **Apply:** `Isa.37.23` la: `in quem` → `In quem`
    **Apply:** `Isa.37.23` la: `Isrāēlītārum:` → `Isrāēlītārum.`

345. **37:24** (punct) 2.5 capital after 37:23 .
    **Apply:** `Isa.37.24` la: `tū per` → `Tū per`

346. **37:25** (punct) 2.4 attributive participle inside the noun phrase, no commas (as 2 Kgs 19:24)
    **Apply:** `Isa.37.25` la: `omnia,` → `omnia`
    **Apply:** `Isa.37.25` la: `flūmina,` → `flūmina`

347. **37:26** (punct) 2.4 no comma before the accusative and infinitive; after-? flag: capital (as 2 Kgs 19:25)
    **Apply:** `Isa.37.26` la: `audīstī,` → `audīstī`
    **Apply:** `Isa.37.26` la: `urbēs` → `Urbēs`

348. **37:28** (punct) 2.4 no comma before -que joining objects (as 2 Kgs 19:27)
    **Apply:** `Isa.37.28` la: `nōvī,` → `nōvī`

349. **37:29** (punct) 2.2 colon after the quoniam clause → ,
    **Apply:** `Isa.37.29` la: `pervēnit:` → `pervēnit,`

350. **37:30** (punct) 2.4 vocative; 2.2 colons → ; and , (as 2 Kgs 19:29)
    **Apply:** `Isa.37.30` la: `vērō` → `vērō,`
    **Apply:** `Isa.37.30` la: `restibilī:` → `restibilī;`
    **Apply:** `Isa.37.30` la: `annō eō,` → `annō, eō,`
    **Apply:** `Isa.37.30` la: `prōveniet:` → `prōveniet;`
    **Apply:** `Isa.37.30` la: `cōnseritōte:` → `cōnseritōte,`

351. **37:31** (punct) 2.4 ablative absolute marked off
    **Apply:** `Isa.37.31` la: `rūrsus` → `rūrsus,`

352. **37:35** (punct) 2.4 no comma before -que joining phrases (as 2 Kgs 19:34)
    **Apply:** `Isa.37.35` la: `mē,` → `mē`

353. **37:36** (punct) 2.4 no comma between subject and object; the ubi clause and the ablative absolute marked off (sentence runs into 37:37)
    **Apply:** `Isa.37.36` la: `angelus,` → `angelus`
    **Apply:** `Isa.37.36` la: `Māne` → `Māne,`
    **Apply:** `Isa.37.36` la: `strāge` → `strāge,`

354. **37:37** (punct) 2.4 no comma between subject and object
    **Apply:** `Isa.37.37` la: `rēx,` → `rēx`

355. **38:1** (punct) 2.2 ; before nam
    **Apply:** `Isa.38.1` la: `testāmentum,` → `testāmentum;`

356. **38:3** (punct) 2.4 vocative; no comma after et before the nested clause; colon after the speech leads into nothing → . and capital
    **Apply:** `Isa.38.3` la: `“Quæsō` → `“Quæsō,`
    **Apply:** `Isa.38.3` la: `et,` → `et`
    **Apply:** `Isa.38.3` la: `fēcerim”: flēvitque` → `fēcerim.” Flēvitque`

357. **38:5** (punct) as settled 2 Kgs 20:5 (. Sīc; apposition marked off); 2.2 colon → ;
    **Apply:** `Isa.38.5` la: `dīcitō; sīc` → `dīcitō. Sīc`
    **Apply:** `Isa.38.5` la: `Jōva` → `Jōva,`
    **Apply:** `Isa.38.5` la: `respexī:` → `respexī;`

358. **38:6** (punct) 2.2 colon → ;
    **Apply:** `Isa.38.6` la: `tuēbor:` → `tuēbor;`

359. **38:8** (punct) 2.4 relative clause closed; the speech ends with its sentence: . inside, capital after
    **Apply:** `Isa.38.8` la: `sōle` → `sōle,`
    **Apply:** `Isa.38.8` la: `gradūs’”, estque` → `gradūs.’” Estque`

360. **38:10** (punct) 2.4 no comma before the infinitive clause
    **Apply:** `Isa.38.10` la: `cōgitāvī,` → `cōgitāvī`

361. **38:12** (punct) 2.2 colons → ;; 2.4 participle phrase marked off
    **Apply:** `Isa.38.12` la: `tabernāculum:` → `tabernāculum;`
    **Apply:** `Isa.38.12` la: `vīta:` → `vīta;`
    **Apply:** `Isa.38.12` la: `tū` → `tū,`

362. **38:13** (punct) 2.2 colons → ;
    **Apply:** `Isa.38.13` la: `mātūtīnum:` → `mātūtīnum;`
    **Apply:** `Isa.38.13` la: `perfringuntur:` → `perfringuntur;`

363. **38:14** (punct) 2.1 the address to the Lord begins a new sentence
    **Apply:** `Isa.38.14` la: `tābēscentibus,` → `tābēscentibus.`
    **Apply:** `Isa.38.14` la: `ō Domine,` → `Ō Domine,`

364. **38:16** (punct) 2.2 colon → ;
    **Apply:** `Isa.38.16` la: `terminātur:` → `terminātur;`

365. **38:18** (punct) 2.2 colons → ;
    **Apply:** `Isa.38.18` la: `orcus:` → `orcus;`
    **Apply:** `Isa.38.18` la: `mors:` → `mors;`

366. **38:19** (punct) 2.2 colon → ;
    **Apply:** `Isa.38.19` la: `hodiē:` → `hodiē;`

367. **38:22** (punct) 2.4 no comma before the accusative and infinitive (as 2 Kgs 20:8)
    **Apply:** `Isa.38.22` la: `scīret,` → `scīret`

368. **39:2** (punct) as settled 2 Kgs 20:13: participle phrase marked off, no comma subject–verb; ; before dēnique; 4B tum … tum
    **Apply:** `Isa.39.2` la: `dēlectātus Ezechīās,` → `dēlectātus, Ezechīās`
    **Apply:** `Isa.39.2` la: `ūniversum,` → `ūniversum;`
    **Apply:** `Isa.39.2` la: `Ezechīās, tum` → `Ezechīās tum`
    **Apply:** `Isa.39.2` la: `suæ,` → `suæ`
    **Apply:** `Isa.39.2` la: `suō,` → `suō`

369. **39:4** (para,punct) 2.7 change of speaker each time (as 2 Kgs 20:15); colon → . (as 2 Kgs)
    **Apply:** `Isa.39.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Isa.39.4` la: `vīdērunt?”` → `vīdērunt?” \p`
    **Apply:** `Isa.39.4` la: `vīdērunt: nihil` → `vīdērunt. Nihil`

370. **39:5** (para,punct) 2.7 change of speaker (NRSVue breaks); 2.2 an inquit speech takes the comma, not a colon (as 2 Kgs 20:16)
    **Apply:** `Isa.39.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Isa.39.5` la: `Ēsāiās:` → `Ēsāiās,`

371. **39:6** (punct) 2.4 no comma before the accusative and infinitive (as 2 Kgs 20:17)
    **Apply:** `Isa.39.6` la: `“‘Scītō,` → `“‘Scītō`

372. **39:8** (para,punct) 2.7 change of speaker; inquit speech takes the comma; colon before the dependent dummodo → ,; no comma before et (shared sit), as 2 Kgs 20:19
    **Apply:** `Isa.39.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Isa.39.8` la: `Ezechīās:` → `Ezechīās,`
    **Apply:** `Isa.39.8` la: `est:` → `est,`
    **Apply:** `Isa.39.8` la: `pāx,` → `pāx`

373. **40:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.40.2` la: `eī,` → `eī`

374. **40:3** (punct) 2.2 colons inside the speech → ;
    **Apply:** `Isa.40.3` la: `Jōvæ:` → `Jōvæ;`
    **Apply:** `Isa.40.3` la: `sēmitam:` → `sēmitam;`

375. **40:7** (punct) 2.2 colons → , (as 40:8) and ;
    **Apply:** `Isa.40.7` la: `herba:` → `herba,`
    **Apply:** `Isa.40.7` la: `ventō:` → `ventō;`

376. **40:8** (punct) 2.2 colon → ; before at
    **Apply:** `Isa.40.8` la: `flōs:` → `flōs;`

377. **40:9** (punct) 2.4 vocatives; 2.2 colons → ;; a speech with no inquit takes the colon
    **Apply:** `Isa.40.9` la: `montem:` → `montem,`
    **Apply:** `Isa.40.9` la: `Sīōnis:` → `Sīōnis;`
    **Apply:** `Isa.40.9` la: `Hierosolymōrum:` → `Hierosolymōrum;`
    **Apply:** `Isa.40.9` la: `cīvitātibus,` → `cīvitātibus:`

378. **40:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.40.10` la: `dominantem:` → `dominantem;`

379. **40:11** (punct) 2.2 colon → ;
    **Apply:** `Isa.40.11` la: `pāscet:` → `pāscet;`

380. **40:15** (punct) 2.2 colon → ;
    **Apply:** `Isa.40.15` la: `habentur:` → `habentur;`

381. **40:22** (punct) 2.2 colon → ;
    **Apply:** `Isa.40.22` la: `similibus:` → `similibus;`

382. **40:28** (punct) 2.4 no comma before aut (shared object) nor before the accusative and infinitive
    **Apply:** `Isa.40.28` la: `nescīs,` → `nescīs`
    **Apply:** `Isa.40.28` la: `audīstī,` → `audīstī`

383. **40:30** (punct) 2.2 the cum clause runs into 40:31's main clause: colon → ,
    **Apply:** `Isa.40.30` la: `adulēscentēs:` → `adulēscentēs,`

384. **41:1** (punct) 2.4 vocative
    **Apply:** `Isa.41.1` la: `mihi` → `mihi,`

385. **41:4** (punct) after-? flag: the answer is a new sentence; 2.4 participle phrase marked off
    **Apply:** `Isa.41.4` la: `facit` → `facit,`
    **Apply:** `Isa.41.4` la: `ego Jōva` → `Ego Jōva`

386. **41:7** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.41.7` la: `dīcēns,` → `dīcēns`

387. **41:10** (punct) 2.2 ; before nam; colon → ;
    **Apply:** `Isa.41.10` la: `metue,` → `metue;`
    **Apply:** `Isa.41.10` la: `adsum:` → `adsum;`
    **Apply:** `Isa.41.10` la: `remollēsce,` → `remollēsce;`

388. **41:11** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.11` la: `īrātī:` → `īrātī;`

389. **41:12** (punct) 2.4 no comma after ut before the participle phrase; 2.2 colon → ;
    **Apply:** `Isa.41.12` la: `ut,` → `ut`
    **Apply:** `Isa.41.12` la: `inventūrus:` → `inventūrus;`

390. **41:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.13` la: `prehendō:` → `prehendō;`

391. **41:14** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.14` la: `Isrāēlītæ:` → `Isrāēlītæ;`

392. **41:18** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.18` la: `fontēs:` → `fontēs;`

393. **41:19** (punct) 2.2 colon → ;; verse-final colon before the ut clause (41:20) → ,
    **Apply:** `Isa.41.19` la: `cupressum:` → `cupressum;`
    **Apply:** `Isa.41.19` la: `simul:` → `simul,`

394. **41:20** (punct) 2.4 no serial comma before atque; none before the accusative and infinitive; none before atque joining infinitives with one object
    **Apply:** `Isa.41.20` la: `advertātur, atque animadvertātur,` → `advertātur atque animadvertātur`
    **Apply:** `Isa.41.20` la: `ēgisse,` → `ēgisse`

395. **41:21** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.21` la: `Jōva:` → `Jōva;`

396. **41:22** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.22` la: `exitum:` → `exitum;`

397. **41:23** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon → ;
    **Apply:** `Isa.41.23` la: `intellegēmus,` → `intellegēmus`
    **Apply:** `Isa.41.23` la: `vōs:` → `vōs;`

398. **41:24** (punct) 2.2 colon → ;
    **Apply:** `Isa.41.24` la: `est:` → `est;`

399. **41:26** (punct) after-? flag: capital; 2.2 colons → ;
    **Apply:** `Isa.41.26` la: `quis` → `Quis`
    **Apply:** `Isa.41.26` la: `significet:` → `significet;`
    **Apply:** `Isa.41.26` la: `ēloquātur:` → `ēloquātur;`

400. **41:28** (punct) 2.2 verse-final colon → ; (41:29 a new clause, lowercase)
    **Apply:** `Isa.41.28` la: `respondeat:` → `respondeat;`

401. **42:1** (punct) 2.2 colons → ;
    **Apply:** `Isa.42.1` la: `dōnāvī:` → `dōnāvī;`
    **Apply:** `Isa.42.1` la: `gentibus:` → `gentibus;`

402. **42:2** (punct) 2.2 colons → ;
    **Apply:** `Isa.42.2` la: `quirītābitur:` → `quirītābitur;`
    **Apply:** `Isa.42.2` la: `strepet:` → `strepet;`

403. **42:3** (punct) 2.2 colon → ;
    **Apply:** `Isa.42.3` la: `perdūcet:` → `perdūcet;`

404. **42:9** (punct) 2.2 colon → ;
    **Apply:** `Isa.42.9` la: `significō:` → `significō;`

405. **42:11** (punct) 2.2 colons → ;
    **Apply:** `Isa.42.11` la: `pāgī:` → `pāgī;`
    **Apply:** `Isa.42.11` la: `vōciferantēs:` → `vōciferantēs;`

406. **42:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.42.13` la: `prōdībit:` → `prōdībit;`

407. **42:15** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Isa.42.15` la: `montēs,` → `montēs`

408. **42:16** (punct) 2.4 no comma before et (shared convertēns); 2.2 colon → ;
    **Apply:** `Isa.42.16` la: `lūcem,` → `lūcem`
    **Apply:** `Isa.42.16` la: `eōs:` → `eōs;`

409. **42:18** (punct) 2.4 vocatives
    **Apply:** `Isa.42.18` la: `surdī` → `surdī,`
    **Apply:** `Isa.42.18` la: `cæcī` → `cæcī,`

410. **42:19** (punct) after-? flags: capitals (separate questions); colon inside the question → ,
    **Apply:** `Isa.42.19` la: `meus:` → `meus,`
    **Apply:** `Isa.42.19` la: `\q1 quis cæcus,` → `\q1 Quis cæcus,`
    **Apply:** `Isa.42.19` la: `\q2 quis cæcus,` → `\q2 Quis cæcus,`

411. **42:20** (punct) 2.2 colon → ;
    **Apply:** `Isa.42.20` la: `observantur:` → `observantur;`

412. **42:21** (punct) 2.4 participle phrase marked off
    **Apply:** `Isa.42.21` la: `Jōva` → `Jōva,`

413. **42:24** (punct) after-? flag: the answering question is a new sentence
    **Apply:** `Isa.42.24` la: `nōnne` → `Nōnne`

414. **42:25** (punct) 2.4 no comma before -que joining two objects; 2.2 colon → ;
    **Apply:** `Isa.42.25` la: `ārdōrem,` → `ārdōrem`
    **Apply:** `Isa.42.25` la: `sentiunt:` → `sentiunt;`

415. **43:2** (punct) 2.2 colons → ;
    **Apply:** `Isa.43.2` la: `adsum:` → `adsum;`
    **Apply:** `Isa.43.2` la: `summergent:` → `summergent;`

416. **43:4** (punct) 2.4 no comma before et (shared es)
    **Apply:** `Isa.43.4` la: `es,` → `es`

417. **43:5** (punct) 2.2 ; before nam
    **Apply:** `Isa.43.5` la: `metue:` → `metue;`

418. **43:6** (punct) 2.4 no comma before the infinitive's object nor before -que joining two objects
    **Apply:** `Isa.43.6` la: `recūset,` → `recūset`
    **Apply:** `Isa.43.6` la: `longē,` → `longē`

419. **43:8** (punct) 2.2 colon leading into nothing → ,
    **Apply:** `Isa.43.8` la: `oculī:` → `oculī,`

420. **43:9** (punct) after-? flag: capital; 2.2 colons → ; and .
    **Apply:** `Isa.43.9` la: `omnēs:` → `omnēs;`
    **Apply:** `Isa.43.9` la: `populī:` → `populī.`
    **Apply:** `Isa.43.9` la: `quis` → `Quis`
    **Apply:** `Isa.43.9` la: `dent` → `Dent`

421. **43:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.43.10` la: `perspiciātisque,` → `perspiciātisque`

422. **43:12** (punct) 4B short et … et list
    **Apply:** `Isa.43.12` la: `cōnservō,` → `cōnservō`

423. **43:16** (punct) 2.2 the relative clause runs on into 43:17 (quī quadrīgās…): colon → ,
    **Apply:** `Isa.43.16` la: `præbet:` → `præbet,`

424. **43:20** (punct) 2.2 verse-final colon before the relative (43:21) → ,
    **Apply:** `Isa.43.20` la: `populus:` → `populus,`

425. **43:23** (punct) 2.2 colons → ;
    **Apply:** `Isa.43.23` la: `sacrificiīs:` → `sacrificiīs;`
    **Apply:** `Isa.43.23` la: `fatīgāveram:` → `fatīgāveram;`

426. **43:24** (punct) 2.2 colon → ;
    **Apply:** `Isa.43.24` la: `perfūderās:` → `perfūderās;`

427. **44:3** (punct) 2.4 no comma before -que joining phrases that share the verb; 2.2 colon → ;
    **Apply:** `Isa.44.3` la: `sitientēs,` → `sitientēs`
    **Apply:** `Isa.44.3` la: `rīvīs:` → `rīvīs;`
    **Apply:** `Isa.44.3` la: `stirpem,` → `stirpem`

428. **44:5** (punct) 2.2 colons → ;
    **Apply:** `Isa.44.5` la: `dīcet:` → `dīcet;`
    **Apply:** `Isa.44.5` la: `appellābit:` → `appellābit;`

429. **44:6** (punct) 2.4 no comma before et joining two predicates (as 48:12 ego prīmus et īdem postrēmus)
    **Apply:** `Isa.44.6` la: `prīmus,` → `prīmus`

430. **44:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.44.7` la: `populō:` → `populō;`

431. **44:9** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Isa.44.9` la: `et,` → `et`

432. **44:13** (punct) 2.4 no comma before -que joining two objects of ad
    **Apply:** `Isa.44.13` la: `effigiem,` → `effigiem`

433. **44:15** (punct) 2.2 colon → ;
    **Apply:** `Isa.44.15` la: `coquit:` → `coquit;`

434. **44:17** (punct) 2.2 ; before nam
    **Apply:** `Isa.44.17` la: `inquit:` → `inquit;`

435. **44:18** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.44.18` la: `cōnsīderant,` → `cōnsīderant`

436. **44:19** (punct) 2.4 no comma before aut joining two genitives; 2.2 colon inside the speech → ;
    **Apply:** `Isa.44.19` la: `habet,` → `habet`
    **Apply:** `Isa.44.19` la: `assāvī:` → `assāvī;`

437. **44:20** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.44.20` la: `cōgitat,` → `cōgitat`

438. **44:21** (punct) 2.4 vocative
    **Apply:** `Isa.44.21` la: `meminerīs` → `meminerīs,`

439. **44:22** (punct) 2.4 no comma between object and verb (verbless tamquam phrase); 2.2 colon → ;
    **Apply:** `Isa.44.22` la: `tua,` → `tua`
    **Apply:** `Isa.44.22` la: `dēleō:` → `dēleō;`

440. **44:25** (punct) 2.2 colons between the relative items → ;
    **Apply:** `Isa.44.25` la: `īnfatuō:` → `īnfatuō;`
    **Apply:** `Isa.44.25` la: `scientiam:` → `scientiam;`

441. **44:26** (punct) 2.2 colons → ;; 2.4 no comma before -que joining two infinitives of imperō
    **Apply:** `Isa.44.26` la: `cōnsilium:` → `cōnsilium;`
    **Apply:** `Isa.44.26` la: `incolī,` → `incolī`
    **Apply:** `Isa.44.26` la: `īnstaurō:` → `īnstaurō;`

442. **44:27** (punct) 2.2 colon → ;
    **Apply:** `Isa.44.27` la: `fluviōs:` → `fluviōs;`

443. **44:28** (punct) 2.2 ; before quippe; 2.4 no comma before -que joining two infinitives
    **Apply:** `Isa.44.28` la: `voluntātem:` → `voluntātem;`
    **Apply:** `Isa.44.28` la: `reficī,` → `reficī`

444. **45:1** (punct) 2.4 no comma before -que joining two gerundives
    **Apply:** `Isa.45.1` la: `reclūdenda,` → `reclūdenda`

445. **45:2** (punct) 2.4 participle phrase marked off
    **Apply:** `Isa.45.2` la: `Ego` → `Ego,`
    **Apply:** `Isa.45.2` la: `præcēdēns` → `præcēdēns,`

446. **45:3** (punct) 2.4 no comma before -que joining two objects, nor before the accusative and infinitive
    **Apply:** `Isa.45.3` la: `thēsaurōs,` → `thēsaurōs`
    **Apply:** `Isa.45.3` la: `sciās,` → `sciās`

447. **45:5** (punct) 2.2 colon before the ut clause of 45:6 → ,
    **Apply:** `Isa.45.5` la: `ignōrēs:` → `ignōrēs,`

448. **45:6** (punct) 2.4 no comma before the accusative and infinitive; colon before the relatives of 45:7 → ,
    **Apply:** `Isa.45.6` la: `occāsum,` → `occāsum`
    **Apply:** `Isa.45.6` la: `quisquam:` → `quisquam,`

449. **45:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.45.7` la: `creem:` → `creem;`

450. **45:8** (punct) 2.4 vocative
    **Apply:** `Isa.45.8` la: `Rōrāte cælī` → `Rōrāte, cælī,`

451. **45:13** (punct) 2.2 colon before the tag dīcit … Jōva → ,
    **Apply:** `Isa.45.13` la: `dīmittat:` → `dīmittat,`

452. **45:18** (punct) 2.2 verse-final colon → ;
    **Apply:** `Isa.45.18` la: `est:` → `est;`

453. **45:19** (punct) 2.2 colons → ;
    **Apply:** `Isa.45.19` la: `locō:` → `locō;`
    **Apply:** `Isa.45.19` la: `requīrat:` → `requīrat;`

454. **45:21** (punct) 2.2 second colon → ; (the first answers the question, kept)
    **Apply:** `Isa.45.21` la: `est:` → `est;`

455. **45:22** (punct) 2.2 ; before nam
    **Apply:** `Isa.45.22` la: `terrārum:` → `terrārum;`

456. **45:24** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Isa.45.24` la: `et,` → `et`

457. **46:1** (punct) 2.2 colons → ;
    **Apply:** `Isa.46.1` la: `Bel:` → `Bel;`
    **Apply:** `Isa.46.1` la: `Nabō:` → `Nabō;`

458. **46:2** (punct) 2.2 colon before the ablative absolute → ,
    **Apply:** `Isa.46.2` la: `valeant:` → `valeant,`

459. **46:4** (punct) 2.2 verse-final colon → . (46:5 a new question, NRSVue ¶)
    **Apply:** `Isa.46.4` la: `perferam:` → `perferam.`

460. **46:5** (punct) 2.5 capital: a new sentence (46:4 ends .)
    **Apply:** `Isa.46.5` la: `cui` → `Cui`

461. **46:8** (punct) 2.2 colon → ;; 2.4 vocative
    **Apply:** `Isa.46.8` la: `colligite:` → `colligite;`
    **Apply:** `Isa.46.8` la: `redīte sontēs` → `redīte, sontēs,`

462. **46:9** (punct) 2.2 colon before the apposition → ,
    **Apply:** `Isa.46.9` la: `nūllus:` → `nūllus,`

463. **46:10** (punct) 2.4 no comma after et before the nested clause; 2.2 colon between the relative items → ;
    **Apply:** `Isa.46.10` la: `et, quidquid` → `et quidquid`
    **Apply:** `Isa.46.10` la: `faciō:` → `faciō;`

464. **46:11** (punct) 2.2 colons → ;; 4B no comma in a short et … et pair
    **Apply:** `Isa.46.11` la: `ēvocō:` → `ēvocō;`
    **Apply:** `Isa.46.11` la: `dīcō,` → `dīcō`
    **Apply:** `Isa.46.11` la: `præstō:` → `præstō;`
    **Apply:** `Isa.46.11` la: `inchoō,` → `inchoō`

465. **46:12** (punct) 2.4 vocative
    **Apply:** `Isa.46.12` la: `mē` → `mē,`

466. **47:1** (punct) 2.2 colons → ;
    **Apply:** `Isa.47.1` la: `Babylōn:` → `Babylōn;`
    **Apply:** `Isa.47.1` la: `Chaldæa:` → `Chaldæa;`

467. **47:2** (punct) 2.2 colons → ;
    **Apply:** `Isa.47.2` la: `farīnam:` → `farīnam;`
    **Apply:** `Isa.47.2` la: `tuōs:` → `tuōs;`
    **Apply:** `Isa.47.2` la: `plantās:` → `plantās;`
    **Apply:** `Isa.47.2` la: `crūra:` → `crūra;`

468. **47:3** (punct) 2.2 colon → ;
    **Apply:** `Isa.47.3` la: `obscēna:` → `obscēna;`

469. **47:5** (punct) 2.2 colons → ; (the verse runs on into 47:6 quæ)
    **Apply:** `Isa.47.5` la: `Chaldæa:` → `Chaldæa;`
    **Apply:** `Isa.47.5` la: `rēgnōrum:` → `rēgnōrum;`

470. **47:6** (punct) 2.4 participle phrases marked off
    **Apply:** `Isa.47.6` la: `ego` → `ego,`
    **Apply:** `Isa.47.6` la: `tū` → `tū,`

471. **47:8** (punct) 2.4 vocative; no comma before the accusative and infinitive
    **Apply:** `Isa.47.8` la: `audī` → `audī,`
    **Apply:** `Isa.47.8` la: `tuō,` → `tuō`

472. **47:11** (punct) 2.2 colons → ;
    **Apply:** `Isa.47.11` la: `ignōrābis:` → `ignōrābis;`
    **Apply:** `Isa.47.11` la: `āverruncāre:` → `āverruncāre;`

473. **47:12** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Isa.47.12` la: `et,` → `et`

474. **47:14** (punct) 2.4 no comma before aut joining two nouns
    **Apply:** `Isa.47.14` la: `prūnā,` → `prūnā`

475. **48:4** (punct) 2.4 no comma inside the accusative and infinitive (before -que, et) nor before sciēbam
    **Apply:** `Isa.48.4` la: `tē,` → `tē`
    **Apply:** `Isa.48.4` la: `cervīcis,` → `cervīcis`

476. **48:6** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Isa.48.6` la: `nunc,` → `nunc`

477. **48:7** (punct) 2.4 no comma before aut joining two adverbs
    **Apply:** `Isa.48.7` la: `ōlim,` → `ōlim`

478. **48:8** (punct) 4B short nec list; 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.48.8` la: `audīverās,` → `audīverās`
    **Apply:** `Isa.48.8` la: `scīverās,` → `scīverās`
    **Apply:** `Isa.48.8` la: `enim,` → `enim`

479. **48:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.48.10` la: `pecūniam:` → `pecūniam;`

480. **48:12** (punct) 2.4 vocative; 2.2 colon → ;
    **Apply:** `Isa.48.12` la: `mē Jācōbida,` → `mē, Jācōbida,`
    **Apply:** `Isa.48.12` la: `postrēmus:` → `postrēmus;`

481. **48:15** (punct) 4B short et … et pair
    **Apply:** `Isa.48.15` la: `loquor,` → `loquor`

482. **48:16** (punct) 2.2 colon → ;; 2.4 no comma before -que joining two objects
    **Apply:** `Isa.48.16` la: `sum:` → `sum;`
    **Apply:** `Isa.48.16` la: `mē, suumque` → `mē suumque`

483. **48:17** (punct) 2.4 two appositions marked off (Hebrew your Redeemer, the Holy One of Israel)
    **Apply:** `Isa.48.17` la: `tuus Augustus` → `tuus, Augustus`

484. **48:18** (punct) 4B short et … et pair; 2.2 colon → ;
    **Apply:** `Isa.48.18` la: `flūminī,` → `flūminī`
    **Apply:** `Isa.48.18` la: `undīs:` → `undīs;`

485. **48:19** (punct) 4B short et … et pair
    **Apply:** `Isa.48.19` la: `simile,` → `simile`

486. **48:20** (punct) 2.2 colons → ; (the one before the speech kept)
    **Apply:** `Isa.48.20` la: `sonitū:` → `sonitū;`
    **Apply:** `Isa.48.20` la: `terrās:` → `terrās;`

487. **48:21** (punct) 2.2 colon → ;
    **Apply:** `Isa.48.21` la: `dūcente:` → `dūcente;`

488. **49:1** (punct) 2.4 vocatives
    **Apply:** `Isa.49.1` la: `Audīte īnsulæ` → `Audīte, īnsulæ,`
    **Apply:** `Isa.49.1` la: `attendite` → `attendite,`

489. **49:2** (punct) 2.2 colon → ;
    **Apply:** `Isa.49.2` la: `gladiī:` → `gladiī;`

490. **49:4** (punct) 2.2 colon before the dependent tametsī clause → , (the first colon explains, kept)
    **Apply:** `Isa.49.4` la: `cōnsūmō:` → `cōnsūmō,`

491. **49:5** (punct) 2.4 no comma before et joining two gerundive phrases of ad
    **Apply:** `Isa.49.5` la: `Jācōbēōs,` → `Jācōbēōs`

492. **49:6** (punct) 2.4 no comma before -que joining two gerundives; 2.2 colon → ;
    **Apply:** `Isa.49.6` la: `tribubus,` → `tribubus`
    **Apply:** `Isa.49.6` la: `Isrāēlītārum:` → `Isrāēlītārum;`

493. **49:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.49.10` la: `dūcet:` → `dūcet;`

494. **49:13** (punct) 2.2 colon → ;
    **Apply:** `Isa.49.13` la: `tellūs:` → `tellūs;`

495. **49:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.49.14` la: `Sīōn,` → `Sīōn`

496. **49:19** (punct) 2.4 no comma between subject and verb (before -que), none before comparative quam nor inside the comparison
    **Apply:** `Isa.49.19` la: `loca,` → `loca`
    **Apply:** `Isa.49.19` la: `sit,` → `sit`
    **Apply:** `Isa.49.19` la: `incolīs,` → `incolīs`

497. **49:20** (punct) 2.2 colon inside the speech → ;
    **Apply:** `Isa.49.20` la: `est:` → `est;`

498. **49:21** (punct) after-? flags: capitals, separate questions (Hebrew three questions)
    **Apply:** `Isa.49.21` la: `hōs vērō` → `Hōs vērō`
    **Apply:** `Isa.49.21` la: `cum ego` → `Cum ego`

499. **49:23** (punct) 2.2 colon → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.49.23` la: `nūtrīcēs:` → `nūtrīcēs;`
    **Apply:** `Isa.49.23` la: `sciēsque,` → `sciēsque`

500. **49:25** (punct) 2.2 colons between the clauses → , and ; (et … et pairs); verse-final → ;
    **Apply:** `Isa.49.25` la: `auferētur:` → `auferētur,`
    **Apply:** `Isa.49.25` la: `præda:` → `præda;`
    **Apply:** `Isa.49.25` la: `contendam:` → `contendam,`
    **Apply:** `Isa.49.25` la: `nātōs:` → `nātōs;`

501. **49:26** (punct) 2.2 colon → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.49.26` la: `inēbriābuntur:` → `inēbriābuntur;`
    **Apply:** `Isa.49.26` la: `omnēs,` → `omnēs`

502. **50:6** (punct) 2.4 no comma before -que joining phrases sharing the verb (twice); 2.2 colons → ; (50:7 et Dominus … continues)
    **Apply:** `Isa.50.6` la: `verberantibus,` → `verberantibus`
    **Apply:** `Isa.50.6` la: `præbeō:` → `præbeō;`
    **Apply:** `Isa.50.6` la: `ignōminiīs,` → `ignōminiīs`
    **Apply:** `Isa.50.6` la: `subtrahō:` → `subtrahō;`

503. **50:8** (punct) 2.2 colon → ;; 2.3 ; between the two parallel conditional sentences
    **Apply:** `Isa.50.8` la: `absolvat:` → `absolvat;`
    **Apply:** `Isa.50.8` la: `congrediāmur,` → `congrediāmur;`

504. **50:11** (punct) 2.2 colons → ;; 2.4 no comma before -que joining two phrases sharing īte
    **Apply:** `Isa.50.11` la: `circumjectī:` → `circumjectī;`
    **Apply:** `Isa.50.11` la: `lūmine,` → `lūmine`
    **Apply:** `Isa.50.11` la: `accendistis:` → `accendistis;`

505. **51:1** (punct) 2.2 colon between two imperative clauses → ;
    **Apply:** `Isa.51.1` la: `studiōsī:` → `studiōsī;`

506. **51:4** (punct) 2.4 vocative meī marked off; ; before nam
    **Apply:** `Isa.51.4` la: `mē meī,` → `mē, meī,`
    **Apply:** `Isa.51.4` la: `populus:` → `populus;`

507. **51:5** (punct) 2.2 colon in a series of main clauses → comma; ; at the main joint
    **Apply:** `Isa.51.5` la: `jūstitia:` → `jūstitia,`
    **Apply:** `Isa.51.5` la: `jūdicābunt,` → `jūdicābunt;`

508. **51:6** (punct) ; before nam
    **Apply:** `Isa.51.6` la: `dēspicite:` → `dēspicite;`

509. **51:7** (punct) 2.4 vocative marked off (as 51:1); 2.2 colon → ;
    **Apply:** `Isa.51.7` la: `mē jūstitiæ` → `mē, jūstitiæ`
    **Apply:** `Isa.51.7` la: `habentēs:` → `habentēs;`

510. **51:9** (punct) 2.2 colon → ;
    **Apply:** `Isa.51.9` la: `Jōvæ:` → `Jōvæ;`

511. **51:11** (punct) 2.4 no comma between subject and verb; none before et joining two objects of adeptī
    **Apply:** `Isa.51.11` la: `clientēs,` → `clientēs`
    **Apply:** `Isa.51.11` la: `adeptī,` → `adeptī`

512. **51:16** (punct) 2.4 no comma before -que joining two gerundives under ad
    **Apply:** `Isa.51.16` la: `cælum,` → `cælum`

513. **51:17** (punct) 2.4 vocative marked off; colon between the two parallel relatives → comma; verse-final colon → ; (51:18 a connecting relative quam … nūllus est). Trace flag documented (draft-fixes item 14)
    **Apply:** `Isa.51.17` la: `surge` → `surge,`
    **Apply:** `Isa.51.17` la: `pōtāstī: \q1` → `pōtāstī, \q1`
    **Apply:** `Isa.51.17` la: `fæcem pōtāstī:` → `fæcem pōtāstī;`

514. **51:22** (punct) 2.2 verse-final colon → ; (51:23 quīn … continues)
    **Apply:** `Isa.51.22` la: `pōtābis:` → `pōtābis;`

515. **52:1** (punct) ; before enim
    **Apply:** `Isa.52.1` la: `sāncta:` → `sāncta;`

516. **52:2** (punct) 2.2 colons in a run of imperatives → commas, ; at the joint; 2.4 vocative marked off
    **Apply:** `Isa.52.2` la: `pulvere:` → `pulvere,`
    **Apply:** `Isa.52.2` la: `surge: sedē Hierosolyma:` → `surge, sedē, Hierosolyma;`

517. **52:4** (punct) 2.2 colon → ;
    **Apply:** `Isa.52.4` la: `commorandum:` → `commorandum;`

518. **52:6** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.52.6` la: `tum,` → `tum`

519. **52:8** (punct) 2.2 colon before a dependent cum clause → comma
    **Apply:** `Isa.52.8` la: `spectābunt:` → `spectābunt,`

520. **52:9** (punct) 2.4 vocative marked off; ; before enim; colon between two parallel clauses → comma
    **Apply:** `Isa.52.9` la: `ovāte` → `ovāte,`
    **Apply:** `Isa.52.9` la: `Hierosolymæ:` → `Hierosolymæ;`
    **Apply:** `Isa.52.9` la: `populum:` → `populum,`

521. **52:12** (punct) ; before nam
    **Apply:** `Isa.52.12` la: `abībitis:` → `abībitis;`

522. **52:14** (punct) 2.2 verse-final colon → ; before the second tam clause (52:15)
    **Apply:** `Isa.52.14` la: `genere:` → `genere;`

523. **53:1** (punct) after-? flag: a new question takes a capital (2.5, as Mark 11:28)
    **Apply:** `Isa.53.1` la: `et` → `Et`

524. **53:2** (punct) 2.4 no comma before et joining two nouns under ut
    **Apply:** `Isa.53.2` la: `virgultum,` → `virgultum`

525. **53:3** (punct) 2.4 no comma before et joining two predicates; 2.2 colon in a run of descriptions → comma
    **Apply:** `Isa.53.3` la: `Contemptus,` → `Contemptus`
    **Apply:** `Isa.53.3` la: `homō:` → `homō,`

526. **53:4** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Isa.53.4` la: `dīvīnitus,` → `dīvīnitus`

527. **53:5** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Isa.53.5` la: `ipse` → `ipse,`

528. **53:10** (punct) 2.3 colon before the dependent quia clause → comma
    **Apply:** `Isa.53.10` la: `contundere:` → `contundere,`

529. **53:11** (punct) 2.2 colon → comma (-que joins feret to reddet)
    **Apply:** `Isa.53.11` la: `multōs:` → `multōs,`

530. **53:12** (punct) 2.3 colon before the dependent quoniam clause → comma
    **Apply:** `Isa.53.12` la: `participābit:` → `participābit,`

531. **54:1** (punct) 2.4 vocative marked off; colon → comma (two imperatives to one addressee); ; before nam; no comma before comparative quam or between the accusative-and-infinitive and its verb
    **Apply:** `Isa.54.1` la: `Ovā` → `Ovā,`
    **Apply:** `Isa.54.1` la: `paris:` → `paris,`
    **Apply:** `Isa.54.1` la: `ēnīteris:` → `ēnīteris;`
    **Apply:** `Isa.54.1` la: `dēsertæ,` → `dēsertæ`
    **Apply:** `Isa.54.1` la: `marītæ, nātōs,` → `marītæ nātōs`

532. **54:4** (punct) ; before enim (twice); colons → ;
    **Apply:** `Isa.54.4` la: `metue,` → `metue;`
    **Apply:** `Isa.54.4` la: `pudēbit:` → `pudēbit;`
    **Apply:** `Isa.54.4` la: `ērubēsce,` → `ērubēsce;`
    **Apply:** `Isa.54.4` la: `dēdecorāberis:` → `dēdecorāberis;`

533. **54:5** (punct) 2.2 colon → ;; 2.4 apposition Augustus Isrāēlītārum marked off on both sides
    **Apply:** `Isa.54.5` la: `armipotēns:` → `armipotēns;`
    **Apply:** `Isa.54.5` la: `tuus Augustus` → `tuus, Augustus`

534. **54:9** (punct) 2.4 no comma before the accusative and infinitive (twice), none before aut joining two infinitives; 2.2 colon → ;
    **Apply:** `Isa.54.9` la: `jūrāvī,` → `jūrāvī`
    **Apply:** `Isa.54.9` la: `aquās:` → `aquās;`
    **Apply:** `Isa.54.9` la: `jūrō,` → `jūrō`
    **Apply:** `Isa.54.9` la: `sævītūrum,` → `sævītūrum`

535. **54:11** (punct) 2.4 the vocative closed by a comma (colon leads into no speech); verse-final colon → comma (54:12 et … pōnam continues the list)
    **Apply:** `Isa.54.11` la: `expers:` → `expers,`
    **Apply:** `Isa.54.11` la: `fundābō:` → `fundābō,`

536. **54:12** (punct) 2.2 colon → comma (-que joins the objects); 2.4 no comma before et joining objects sharing pōnam; verse-final colon → ;
    **Apply:** `Isa.54.12` la: `pōnam:` → `pōnam,`
    **Apply:** `Isa.54.12` la: `gemmīs,` → `gemmīs`
    **Apply:** `Isa.54.12` la: `lapidibus:` → `lapidibus;`

537. **54:14** (punct) 2.2 colon → comma (et ā terrōre continues remōta)
    **Apply:** `Isa.54.14` la: `metuās:` → `metuās,`

538. **54:17** (punct) 2.4 no comma before et joining two subjects of est
    **Apply:** `Isa.54.17` la: `hērēditās,` → `hērēditās`

539. **55:1** (punct) 2.4 the relative clause marked off after the interjection
    **Apply:** `Isa.55.1` la: `Heus` → `Heus,`

540. **55:5** (punct) 2.4 no comma before -que joining two objects of propter
    **Apply:** `Isa.55.5` la: `tuum,` → `tuum`

541. **55:7** (punct) 2.2 colon before an apposition (ad Deum nostrum resumes ad Jōvam) → comma
    **Apply:** `Isa.55.7` la: `misereātur:` → `misereātur,`

542. **55:8** (punct) 2.2 colon before nec … → comma (coordinated main clauses)
    **Apply:** `Isa.55.8` la: `cōgitātiōnēs:` → `cōgitātiōnēs,`

543. **55:10** (punct) 2.4 no comma before aut joining two subjects; verse-final colon → comma (Ut … 55:11 ita accidet)
    **Apply:** `Isa.55.10` la: `pluvia,` → `pluvia`
    **Apply:** `Isa.55.10` la: `vēscendum:` → `vēscendum,`

544. **56:1** (punct) ; before nam
    **Apply:** `Isa.56.1` la: `facite:` → `facite;`

545. **56:2** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Isa.56.2` la: `faciet:` → `faciet;`

546. **56:3** (punct) 2.2 colon after the closing quotation (leads into nothing) → ;
    **Apply:** `Isa.56.3` la: `populō”:` → `populō”;`

547. **56:5** (punct) 2.4 no comma before -que joining two objects; 2.2 colon → ;
    **Apply:** `Isa.56.5` la: `locum,` → `locum`
    **Apply:** `Isa.56.5` la: `præstantius:` → `præstantius;`

548. **56:6** (punct) 2.4 no comma before -que joining two gerund phrases under ad; the nē clause marked off on both sides
    **Apply:** `Isa.56.6` la: `ministrandum,` → `ministrandum`
    **Apply:** `Isa.56.6` la: `omnēs` → `omnēs,`

549. **56:7** (punct) ; before nam
    **Apply:** `Isa.56.7` la: `litantēs:` → `litantēs;`

550. **56:11** (punct) 2.4 no comma between subject and verb
    **Apply:** `Isa.56.11` la: `ingluviōsī,` → `ingluviōsī`

551. **57:1** (punct) 2.2 colon → ; (parallel clause)
    **Apply:** `Isa.57.1` la: `advertente:` → `advertente;`

552. **57:2** (punct) 2.4 ablative absolute marked off
    **Apply:** `Isa.57.2` la: `cubīlibus` → `cubīlibus,`

553. **57:3** (punct) 2.2 colon → , (vocative apposition, no speech); 2.4 no comma before atque joining two genitives
    **Apply:** `Isa.57.3` la: `nātī:` → `nātī,`
    **Apply:** `Isa.57.3` la: `adulterī,` → `adulterī`

554. **57:4** (punct) after-? flags: 2.5 each a new question, capitals
    **Apply:** `Isa.57.4` la: `in quem` → `In quem`
    **Apply:** `Isa.57.4` la: `nōnne` → `Nōnne`

555. **57:6** (punct) 2.2 second colon → . before the new question (capital); first colon kept (explanation); illa illa doubled as Hebrew הֵם הֵם
    **Apply:** `Isa.57.6` la: `adfers:` → `adfers.`
    **Apply:** `Isa.57.6` la: `egone` → `Egone`

556. **57:8** (punct) 2.2 colon → ; between main clauses
    **Apply:** `Isa.57.8` la: `prōstēs:` → `prōstēs;`

557. **57:10** (punct) 2.2 second colon → ; (consequence, ideōque); first kept (explanation)
    **Apply:** `Isa.57.10` la: `vigor:` → `vigor;`

558. **57:11** (punct) 2.3 colon inside the ut clause → ,; 2.4 no comma before the accusative and infinitive mē … connīvēre
    **Apply:** `Isa.57.11` la: `sīs:` → `sīs,`
    **Apply:** `Isa.57.11` la: `reputēs,` → `reputēs`

559. **57:12** (punct) 2.4 no comma before -que joining two objects of one verb
    **Apply:** `Isa.57.12` la: `innocentiam,` → `innocentiam`

560. **57:16** (punct) 2.2 colon before nam → ;
    **Apply:** `Isa.57.16` la: `sæviam:` → `sæviam;`

561. **57:17** (punct) verse-final comma → . (57:18 begins a new sentence: I saw his ways and will heal him)
    **Apply:** `Isa.57.17` la: `viā,` → `viā.`

562. **57:18** (punct) 2.5 capital: a new sentence after 57:17's full stop
    **Apply:** `Isa.57.18` la: `ejus viās` → `Ejus viās`

563. **58:1** (punct) 2.2 colon → ; (commands in series, nothing announced)
    **Apply:** `Isa.58.1` la: `effūsē:` → `effūsē;`

564. **58:3** (punct) after-? flag: 2.5 a second question, capital Et
    **Apply:** `Isa.58.3` la: `et nōs` → `Et nōs`

565. **58:7** (punct) 2.2 colon inside the series of ut clauses → ,; 2.4 sī clause marked off both sides
    **Apply:** `Isa.58.7` la: `intrōdūcās:` → `intrōdūcās,`
    **Apply:** `Isa.58.7` la: `nūdum` → `nūdum,`

566. **58:8** (punct) 2.4 no comma between the object tē and its verbs
    **Apply:** `Isa.58.8` la: `tēque,` → `tēque`

567. **58:11** (punct) 2.4 participle phrase marked off; no comma before aut joining two complements of similis
    **Apply:** `Isa.58.11` la: `Jōva` → `Jōva,`
    **Apply:** `Isa.58.11` la: `viridāriī,` → `viridāriī`

568. **58:12** (punct) 2.2 colon → ; (parallel clause)
    **Apply:** `Isa.58.12` la: `loca:` → `loca;`

569. **58:13** (punct) 2.2 verse-final colon → , (the sī clauses run into 58:14 tunc …; nothing announced)
    **Apply:** `Isa.58.13` la: `loquendō:` → `loquendō,`

570. **58:14** (punct) 2.4 participle phrase marked off
    **Apply:** `Isa.58.14` la: `tēque` → `tēque,`
    **Apply:** `Isa.58.14` la: `sublātum` → `sublātum,`

571. **59:3** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `Isa.59.3` la: `sanguine,` → `sanguine`

572. **59:4** (punct) 2.2 colon → ;
    **Apply:** `Isa.59.4` la: `est:` → `est;`

573. **59:5** (punct) 2.2 colon → ;
    **Apply:** `Isa.59.5` la: `texuntur:` → `texuntur;`

574. **59:8** (punct) 2.2 colon → ;
    **Apply:** `Isa.59.8` la: `callibus:` → `callibus;`

575. **59:9** (punct) 2.3 ; between the two halves (comma splice); 2.2 colon → ; (parallel)
    **Apply:** `Isa.59.9` la: `jūstitia,` → `jūstitia;`
    **Apply:** `Isa.59.9` la: `tenebræ:` → `tenebræ;`

576. **59:11** (punct) 2.2 colons → ; (parallel clauses)
    **Apply:** `Isa.59.11` la: `sonāmus:` → `sonāmus;`
    **Apply:** `Isa.59.11` la: `est:` → `est;`

577. **59:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.59.15` la: `dolet,` → `dolet`

578. **59:21** (punct) 4B no comma in a short vel … vel list
    **Apply:** `Isa.59.21` la: `tuō,` → `tuō`

579. **60:1** (punct) 2.2 ; before the enim clause
    **Apply:** `Isa.60.1` la: `relūcē,` → `relūcē;`

580. **60:2** (punct) 2.4 no comma after ut before the ablative absolute; none before et inside it
    **Apply:** `Isa.60.2` la: `ut,` → `ut`
    **Apply:** `Isa.60.2` la: `tenebrīs,` → `tenebrīs`

581. **60:6** (punct) 2.4 no comma before et joining two adjectives; 2.3 ; before the new clause omnēs … venient
    **Apply:** `Isa.60.6` la: `Madiānīticī,` → `Madiānīticī`
    **Apply:** `Isa.60.6` la: `Ephani,` → `Ephani;`

582. **60:7** (punct) 2.2 colon → ; (parallel)
    **Apply:** `Isa.60.7` la: `ovēs:` → `ovēs;`

583. **60:9** (punct) 2.4 no comma before et joining two subjects, and two phrases, of one verb
    **Apply:** `Isa.60.9` la: `īnsulæ,` → `īnsulæ`
    **Apply:** `Isa.60.9` la: `nōmen,` → `nōmen`

584. **60:13** (punct) 2.4 no comma before atque in a list of single words
    **Apply:** `Isa.60.13` la: `ulmus,` → `ulmus`

585. **60:15** (punct) 2.4 no comma before et ending a series
    **Apply:** `Isa.60.15` la: `invīsa,` → `invīsa`

586. **60:16** (punct) 2.4 no comma before -que joining two objects (twice)
    **Apply:** `Isa.60.16` la: `lac,` → `lac`
    **Apply:** `Isa.60.16` la: `servātōrem,` → `servātōrem`

587. **60:17** (punct) 2.2 colons → ; (2.3 list members with commas); 2.4 no comma before et joining two subjects of sit
    **Apply:** `Isa.60.17` la: `aurum:` → `aurum;`
    **Apply:** `Isa.60.17` la: `ferrum:` → `ferrum;`
    **Apply:** `Isa.60.17` la: `pāx,` → `pāx`

588. **60:18** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Isa.60.18` la: `salūtem,` → `salūtem`

589. **60:20** (punct) 2.2 ; before nam, never ,
    **Apply:** `Isa.60.20` la: `occidet,` → `occidet;`

590. **61:3** (punct) 2.2 colon before a dependent ut clause → ,
    **Apply:** `Isa.61.3` la: `animō:` → `animō,`

591. **61:5** (punct) 2.4 no comma between subject and verb
    **Apply:** `Isa.61.5` la: `hominēs,` → `hominēs`

592. **61:6** (punct) 2.4 no comma between subject and complement
    **Apply:** `Isa.61.6` la: `vērō,` → `vērō`

593. **61:8** (punct) 2.4 detached apposition marked off both sides
    **Apply:** `Isa.61.8` la: `Jōva` → `Jōva,`

594. **61:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Isa.61.9` la: `agnōscant,` → `agnōscant`

595. **61:11** (punct) 2.2 colon before sīc of ut … sīc → , (the ut clauses are dependent)
    **Apply:** `Isa.61.11` la: `prōcreat:` → `prōcreat,`

596. **62:4** (punct) 2.2 colon before nam → ;
    **Apply:** `Isa.62.4` la: `nupta:` → `nupta;`

597. **62:5** (punct) 2.3 ; before sīc after a dependent ut clause → ,; 2.2 colon → ;
    **Apply:** `Isa.62.5` la: `adulēscēns;` → `adulēscēns,`
    **Apply:** `Isa.62.5` la: `capient:` → `capient;`

598. **62:7** (punct) 4B no comma in a short vel … vel list
    **Apply:** `Isa.62.7` la: `ipsīs,` → `ipsīs`

599. **62:8** (punct) 2.2 speech with no inquit takes a colon; 2.4 no comma before -que joining two phrases of one verb
    **Apply:** `Isa.62.8` la: `Jōva,` → `Jōva`
    **Apply:** `Isa.62.8` la: `lacertum,` → `lacertum:`

600. **63:3** (punct) 2.2 colon → ; ; colon before the main clause → , (cum clause closed); 2.4 participle phrase marked off
    **Apply:** `Isa.63.3` la: `adfuit:` → `adfuit;`
    **Apply:** `Isa.63.3` la: `eōs` → `eōs,`
    **Apply:** `Isa.63.3` la: `incēnsus` → `incēnsus,`
    **Apply:** `Isa.63.3` la: `contunderem:` → `contunderem,`

601. **63:5** (punct) 2.4 participle phrase closed by a comma (not opened after Cumque)
    **Apply:** `Isa.63.5` la: `animadvertēns` → `animadvertēns,`

602. **63:7** (punct) 2.2 colon leading into nothing (totque bona a further object of commemorābō) → ,; 2.4 no comma inside the relative between its phrases
    **Apply:** `Isa.63.7` la: `meritīs:` → `meritīs,`
    **Apply:** `Isa.63.7` la: `domum,` → `domum`

603. **63:9** (punct) 2.2 colon → ;
    **Apply:** `Isa.63.9` la: `cōnservante:` → `cōnservante;`

604. **63:10** (punct) 2.2 colon → ;; 2.4 participle phrase closed by a comma
    **Apply:** `Isa.63.10` la: `fēcērunt:` → `fēcērunt;`
    **Apply:** `Isa.63.10` la: `hostem` → `hostem,`

605. **63:15** (punct) after-? flag: new question, capital Tuāne; 2.4 no comma before -que joining subjects
    **Apply:** `Isa.63.15` la: `impetus,` → `impetus`
    **Apply:** `Isa.63.15` la: `tuāne` → `Tuāne`

606. **63:16** (punct) 2.2 colon → ; (contrast); 2.4 vocative Jōva
    **Apply:** `Isa.63.16` la: `agnōscit:` → `agnōscit;`
    **Apply:** `Isa.63.16` la: `tū Jōva` → `tū, Jōva,`

607. **63:17** (punct) after-? flag: new question, capital Cūr; 2.4 vocative Jōva
    **Apply:** `Isa.63.17` la: `tuīs Jōva` → `tuīs, Jōva,`
    **Apply:** `Isa.63.17` la: `cūr` → `Cūr`

608. **64:4** (punct) 4B no comma in a short vel … vel list
    **Apply:** `Isa.64.4` la: `audītus,` → `audītus`

609. **64:7** (punct) colon before quippe quī + subjunctive (dependent) → ,
    **Apply:** `Isa.64.7` la: `excitāns:` → `excitāns,`

610. **64:8** (punct) 2.4 vocative Jōva
    **Apply:** `Isa.64.8` la: `tū Jōva` → `tū, Jōva,`

611. **64:11** (punct) 2.4 no comma before -que joining subjects
    **Apply:** `Isa.64.11` la: `sacra,` → `sacra`

612. **65:1** (punct) 2.2 verse-final colon leading into nothing (65:2 parallel clause) → ;
    **Apply:** `Isa.65.1` la: `invocantī:` → `invocantī;`

613. **65:2** (punct) 2.4 no comma between verb and its complement
    **Apply:** `Isa.65.2` la: `diēs,` → `diēs`

614. **65:3** (punct) 2.4 no comma before et joining two participle phrases
    **Apply:** `Isa.65.3` la: `hortīs,` → `hortīs`

615. **65:4** (punct) 2.4 no comma before et joining two participle phrases (as 65:3)
    **Apply:** `Isa.65.4` la: `suīllā,` → `suīllā`

616. **65:5** (punct) ; before nam
    **Apply:** `Isa.65.5` la: `accēdās,` → `accēdās;`

617. **65:8** (punct) colon after the quemadmodum clause before its main clause → ,
    **Apply:** `Isa.65.8` la: `bonī:` → `bonī,`

618. **65:12** (punct) 5A no comma after quod before the ablative absolute
    **Apply:** `Isa.65.12` la: `quod,` → `quod`

619. **65:13** (punct) 5A no comma after ut before the ablative absolute
    **Apply:** `Isa.65.13` la: `ut,` → `ut`

620. **65:14** (punct) 2.2 verse-final colon leading into nothing (65:15 -que clause) → ;
    **Apply:** `Isa.65.14` la: `ejulētis:` → `ejulētis;`

621. **65:16** (punct) 5A no comma after ut / et before the nested relative
    **Apply:** `Isa.65.16` la: `ut,` → `ut`
    **Apply:** `Isa.65.16` la: `et, quī` → `et quī`

622. **65:17** (punct) 2.4 no comma before -que joining objects
    **Apply:** `Isa.65.17` la: `novum,` → `novum`

623. **65:18** (punct) 2.4 no comma before -que joining objects
    **Apply:** `Isa.65.18` la: `Hierosolymam,` → `Hierosolymam`

624. **65:19** (punct) 2.4 no comma before aut joining subjects
    **Apply:** `Isa.65.19` la: `plōrātus,` → `plōrātus`

625. **65:20** (punct) 2.4 no comma before aut joining subjects; 2.2 colon → ;
    **Apply:** `Isa.65.20` la: `īnfāns,` → `īnfāns`
    **Apply:** `Isa.65.20` la: `erit:` → `erit;`

626. **65:21** (punct) 2.2 colon → ;
    **Apply:** `Isa.65.21` la: `incolent:` → `incolent;`

627. **65:23** (punct) ; before an enim clause
    **Apply:** `Isa.65.23` la: `gignent:` → `gignent;`

628. **66:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Isa.66.1` la: `scabellum:` → `scabellum;`

629. **66:2** (punct) colon after the cum clauses before their main clause → ,; 2.4 no comma before -que/et joining the objects
    **Apply:** `Isa.66.2` la: `Jōva:` → `Jōva,`
    **Apply:** `Isa.66.2` la: `inopem,` → `inopem`
    **Apply:** `Isa.66.2` la: `frāctum,` → `frāctum`

630. **66:3** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Isa.66.3` la: `hominem:` → `hominem;`
    **Apply:** `Isa.66.3` la: `canem:` → `canem;`
    **Apply:** `Isa.66.3` la: `obmovet:` → `obmovet;`

631. **66:4** (punct) colon before quoniam (dependent) → ,; 5A no comma after et before the nested relative; note checked, kept
    **Apply:** `Isa.66.4` la: `importābō:` → `importābō,`
    **Apply:** `Isa.66.4` la: `et, quæ` → `et quæ`

632. **66:7** (punct) 2.2 colon → ;
    **Apply:** `Isa.66.7` la: `parit:` → `parit;`

633. **66:9** (punct) 2.2 colon leading into nothing → . (a second question)
    **Apply:** `Isa.66.9` la: `Jōva:` → `Jōva.`
    **Apply:** `Isa.66.9` la: `ego parere` → `Ego parere`

634. **66:10** (punct) 2.2 colon → ;
    **Apply:** `Isa.66.10` la: `amātōrēs:` → `amātōrēs;`

635. **66:16** (punct) 2.4 no comma between the subject and the -que joining the ablatives
    **Apply:** `Isa.66.16` la: `Jōva,` → `Jōva`

636. **66:17** (punct) 2.4 no comma before -que joining participles or objects
    **Apply:** `Isa.66.17` la: `lūstrātī,` → `lūstrātī`
    **Apply:** `Isa.66.17` la: `suīllam,` → `suīllam`

637. **66:19** (punct) 2.4 no comma before et/-que in the lists; colon before the relative purpose clause → ,
    **Apply:** `Isa.66.19` la: `Āfricæ,` → `Āfricæ`
    **Apply:** `Isa.66.19` la: `Hesperiæque,` → `Hesperiæque`
    **Apply:** `Isa.66.19` la: `glōriam:` → `glōriam,`

638. **66:22** (punct) 2.4 no comma before -que joining subjects
    **Apply:** `Isa.66.22` la: `novum,` → `novum`

639. **66:23** (punct) 2.4 no comma before -que joining phrases
    **Apply:** `Isa.66.23` la: `mēnsibus,` → `mēnsibus`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

640. **6:4** (para) 2.7 new paragraph: the sentence that brings in Isaiah as speaker (6:5) after the seraphs; NRSVue breaks
    **Apply:** `Isa.6.4` la: `\m \v 4` → `\p \v 4`

641. **6:6** (para) 2.7 new paragraph: the seraph acts and speaks (6:7); NRSVue breaks
    **Apply:** `Isa.6.6` la: `\m \v 6` → `\p \v 6`

642. **39:3** (para) 2.7 change of speaker (as 2 Kgs 20:14)
    **Apply:** `Isa.39.3` la: `vēnērunt?”` → `vēnērunt?” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

**Recommendation (Claude, 2026-12-16):** accept all 90. Two word-forms: 44:14 *satā auctāque* (an ablative absolute with the feminine *ornō*; 1738 *sata auctaque*, no accents) and 30:7 *nēquidquam* (the adverb, printed apart). The rest apply the rules settled in the books before: one ? where a run of questions is one sentence; a capital for the connecting relative after ?; brackets made commas round a plain aside, kept where they hold a question; *Sīc dīcit Jōva* followed by a colon and the oracle; God's speech quoted where the NRSVue quotes it (22:15–25, 10:24–27); stanza breaks and paragraphs moved to where the Latin turns and the NRSVue breaks; ! after *Heu*, *Ō*, *Hei mihi*.

Words checked and kept (no rows): 18:2 *senēs nūntiī* (1573 *Ite ſenes nuncij*); 33:23 *mālum firmābunt suam* (1573 canvas 501, page image read: *firmabunt ſuam*, its margin *alloquitur hostium clas[sem]*); 51:20 *irretītī virī* (1573 the same, canvas 512); 50:2 *in silvās*; 14:32 *in eō*; 60:6 *Ephani* and the names at 7:3, 10:9, 21:13 as phase 2 harmonized them. 37:12 *meī* (a slip item) is confirmed by 1573 *quas mei maiores euerterunt*.


643. **1:10** (punct) 2.2 colon → ; between the two commands; verse-final colon → . since 1:11 has its own inquit (edge, with 1:11)
    **Apply:** `Isa.1.10` la: `Sodomītānī:` → `Sodomītānī;`
    **Apply:** `Isa.1.10` la: `Gomorrāne:` → `Gomorrāne.`

644. **1:11** (punct) 2.5 capital: the speech begins a sentence (edge, with 1:10); 2.4 no comma before et joining ablatives of one verb; colon → ;
    **Apply:** `Isa.1.11` la: `quid` → `Quid`
    **Apply:** `Isa.1.11` la: `victimīs,` → `victimīs`
    **Apply:** `Isa.1.11` la: `adipe:` → `adipe;`

645. **1:18** (punct) new sentence after inquit, the first sentence complete (edge); 2.2 colon → ;
    **Apply:** `Isa.1.18` la: `Jōva:` → `Jōva.`
    **Apply:** `Isa.1.18` la: `etiamsī` → `Etiamsī`
    **Apply:** `Isa.1.18` la: `nive:` → `nive;`

646. **1:24** (punct) 2.1 ! after the exclamation Heu ut … (how!); the sentence ends there, 1:25 begins one (edge, with 1:25)
    **Apply:** `Isa.1.24` la: `ulcīscar,` → `ulcīscar!`

647. **1:25** (punct) capital: new sentence after 1:24 ! (edge); 2.4 no comma after the conjunction before the ablative absolute
    **Apply:** `Isa.1.25` la: `et,` → `Et`

648. **2:6** (para,punct) stanza break where the address turns to God and the NRSVue breaks (edge); verse-final colon → ; before utque … sīc
    **Apply:** `Isa.2.6` la: `\q1 \v 6` → `\b \q1 \v 6`
    **Apply:** `Isa.2.6` la: `hominibus:` → `hominibus;`

649. **5:3** (punct) 5:4 is a direct question (indicative fuit, its own ?): the sentence ends here, as the NRSVue (edge, with 5:4)
    **Apply:** `Isa.5.3` la: `vīneam,` → `vīneam.`

650. **5:4** (punct) capital: new sentence (edge, with 5:3); 2.4 no comma before the accusative and infinitive in the ablative absolute
    **Apply:** `Isa.5.4` la: `quid` → `Quid`
    **Apply:** `Isa.5.4` la: `mē,` → `mē`

651. **7:9** (punct) paren flag: brackets round the aside → commas (edge)
    **Apply:** `Isa.7.9` la: `(ut` → `ut`
    **Apply:** `Isa.7.9` la: `incrēdulī,)` → `incrēdulī,`

652. **7:20** (punct,para) verse-final comma → . so that 7:21 (a new 'in that day' oracle, NRSVue ¶) can begin a paragraph
    **Apply:** `Isa.7.20` la: `tondēbit,` → `tondēbit.`

653. **7:21** (punct,para) edge: \p and capital (NRSVue ¶ at 21); high: no comma before vel joining objects
    **Apply:** `Isa.7.21` la: `\v 21 atque` → `\p \v 21 Atque`
    **Apply:** `Isa.7.21` la: `būculam,` → `būculam`

654. **8:20** (punct) colons → ; (the first after an elliptic cry: edge; or ! ?)
    **Apply:** `Isa.8.20` la: `ōrāculum:` → `ōrāculum;`
    **Apply:** `Isa.8.20` la: `aurōræ:` → `aurōræ;`

655. **10:4** (punct) edge: the question ends at occumbant; the refrain a statement as in 9:12, 9:17, 9:21
    **Apply:** `Isa.10.4` la: `occumbant,` → `occumbant?`
    **Apply:** `Isa.10.4` la: `nē sīc` → `Nē sīc`
    **Apply:** `Isa.10.4` la: `manum?` → `manum.`

656. **10:6** (punct) paren flag: brackets round the relative → commas
    **Apply:** `Isa.10.6` la: `(cui` → `cui`
    **Apply:** `Isa.10.6` la: `sum,)` → `sum,`

657. **10:12** (punct) edge: paren flag, brackets → commas; high: colon after the postquam clause → , ; no comma before -que
    **Apply:** `Isa.10.12` la: `expedīverit:` → `expedīverit,`
    **Apply:** `Isa.10.12` la: `(ut` → `ut`
    **Apply:** `Isa.10.12` la: `erit,)` → `erit,`
    **Apply:** `Isa.10.12` la: `fastum,` → `fastum`

658. **10:24** (quote) God's speech after sīc dīcit quoted (NRSVue quotes 24–25); Castellio's sentence runs 25–27, so it closes at 10:27
    **Apply:** `Isa.10.24` la: `nē` → `“Nē`

659. **10:27** (quote,punct) edge: the quotation from 10:24 closes here; high: 4B no comma in the et … et pair
    **Apply:** `Isa.10.27` la: `tuō,` → `tuō`
    **Apply:** `Isa.10.27` la: `corruptō.` → `corruptō.”`

660. **13:4** (punct) comma splice before the new main clause (own subject, no conjunction) → ;
    **Apply:** `Isa.13.4` la: `coeuntibus,` → `coeuntibus;`

661. **13:19** (punct) 2.4 detached apposition to Babylōn (Hebrew: Babylon, glory of kingdoms, will be like Sodom); no comma before -que; as it stands it reads "Babylon will be the ornament"
    **Apply:** `Isa.13.19` la: `Babylōn` → `Babylōn,`
    **Apply:** `Isa.13.19` la: `ōrnāmentum,` → `ōrnāmentum`

662. **14:4** (punct) flag after ?: cesset tribūtum hangs on the same quī fit, ut: one question, one ? (or capital Cesset?)
    **Apply:** `Isa.14.4` la: `exāctor?` → `exāctor,`

663. **14:10** (punct) 2.4 the comma after similis split subject from verb; nostrī similis taken as a detached predicate (Hebrew: you too have become weak as we)
    **Apply:** `Isa.14.10` la: `etiam` → `etiam,`

664. **14:20** (para,punct) stanza break moved from 14:21 (mid-sentence) to the new sentence Nūlla fīat, where the NRSVue breaks; verse-final colon → ;
    **Apply:** `Isa.14.20` la: `occīderīs.` → `occīderīs. \b`
    **Apply:** `Isa.14.20` la: `mentiō:` → `mentiō;`

665. **14:21** (para) the \b moved to 14:20b (it stood inside Castellio's sentence)
    **Apply:** `Isa.14.21` la: `\b \q1 \v 21` → `\q1 \v 21`

666. **15:9** (punct) colon → ;; the increments are the lions (Hebrew: a lion for Moab's escapees and the land's remnant): colon of explanation before them, the datives joined by -que without commas; as it stands ēlāpsīs Mōabītīs reads as an ablative absolute
    **Apply:** `Isa.15.9` la: `replētur:` → `replētur;`
    **Apply:** `Isa.15.9` la: `incrēmenta,` → `incrēmenta:`
    **Apply:** `Isa.15.9` la: `Mōabītīs:` → `Mōabītīs`
    **Apply:** `Isa.15.9` la: `reliquīs,` → `reliquīs`

667. **16:12** (para,punct) stanza break where the Latin turns (Ita fīet) and the NRSVue breaks; 2.4 the participle phrases marked off as one, no comma before -que
    **Apply:** `Isa.16.12` la: `\q1 \v 12` → `\b \q1 \v 12`
    **Apply:** `Isa.16.12` la: `Mōabītās` → `Mōabītās,`
    **Apply:** `Isa.16.12` la: `fatīgātōs,` → `fatīgātōs`

668. **19:7** (punct) herbæ and sēmen both subjects of interībit: no comma before -que (if herbæ is read as a hanging nominative, keep the comma)
    **Apply:** `Isa.19.7` la: `herbæ,` → `herbæ`

669. **19:21** (punct) the comma stood between the subject Ægyptiī and peragent; moved to close the participle phrase (Ægyptiī read as subject of peragent)
    **Apply:** `Isa.19.21` la: `tempore Ægyptiī,` → `tempore, Ægyptiī`

670. **21:2** (punct) vocatives marked off (Castellio reads oppressor … vāstātor as vocatives, Elam addressed), no comma before -que; colon → ; Question: construal of the first line
    **Apply:** `Isa.21.2` la: `oppressor,` → `oppressor`
    **Apply:** `Isa.21.2` la: `vāstātor proficīscere` → `vāstātor, proficīscere,`
    **Apply:** `Isa.21.2` la: `obside Mēde:` → `obside, Mēde;`

671. **21:17** (quote,punct) ; before quoniam → ,; the closing mark moved to the verse end: the quoniam clause is the Lord's words in the Hebrew and the NRSVue (else keep it and write exiguus,” quoniam)
    **Apply:** `Isa.21.17` la: `exiguus”;` → `exiguus,`
    **Apply:** `Isa.21.17` la: `fātur.` → `fātur.”`

672. **22:15** (quote,punct) the Lord's speech after Sīc dīcit quoted, as the NRSVue (15–25) and Isaiah elsewhere (21:6, 21:16); capital at the speech's start
    **Apply:** `Isa.22.15` la: `ī,` → `“Ī,`

673. **22:16** (punct) flag after ?: the ut clause hangs on the two questions: one question, one ? (Hebrew one sentence; NRSVue one question)
    **Apply:** `Isa.22.16` la: `habēs? aut` → `habēs, aut`
    **Apply:** `Isa.22.16` la: `habēs? ut` → `habēs, ut`
    **Apply:** `Isa.22.16` la: `sculpēns.` → `sculpēns?`

674. **22:17** (quote) with 22:15: the speech reopens at the new paragraph
    **Apply:** `Isa.22.17` la: `Ēn` → `“Ēn`

675. **22:25** (quote) with 22:15: the speech reopens at its new paragraph (with its own inquit) and closes at the chapter's end
    **Apply:** `Isa.22.25` la: `Tunc,` → `“Tunc,”`
    **Apply:** `Isa.22.25` la: `refīxus` → `“refīxus`
    **Apply:** `Isa.22.25` la: `Jōva.` → `Jōva.”`

676. **24:16** (punct) colon → ;; ! after the exclamatory hei mihi (as heu), so . before it and a capital after (NRSVue exclaims here)
    **Apply:** `Isa.24.16` la: `jūstōrum:` → `jūstōrum;`
    **Apply:** `Isa.24.16` la: `sentiō:` → `sentiō.`
    **Apply:** `Isa.24.16` la: `hei mihi, perfidī` → `Hei mihi! Perfidī`

677. **24:23** (punct) the adeō clause explains the shame (Hebrew kî): comma splice → colon (or ;); no comma before et/-que joining phrases with one verb
    **Apply:** `Isa.24.23` la: `sōlem,` → `sōlem:`
    **Apply:** `Isa.24.23` la: `Sīōne,` → `Sīōne`
    **Apply:** `Isa.24.23` la: `Hierosolymīs,` → `Hierosolymīs`

678. **28:16** (punct) paren flag: the brackets stay (a whole saying; commas would pile up), the printer's commas moved outside: none before the bracket, the closing comma after it (edge)
    **Apply:** `Isa.28.16` la: `fundātum,` → `fundātum`
    **Apply:** `Isa.28.16` la: `properābit,)` → `properābit),`

679. **29:16** (punct) edge: ! after the exclamatory accusative with Ō, capital; high: no comma before the acc. and inf.; colon inside the ut clause before aut → ,
    **Apply:** `Isa.29.16` la: `perversōs:` → `perversōs!`
    **Apply:** `Isa.29.16` la: `scīlicet` → `Scīlicet`
    **Apply:** `Isa.29.16` la: `neget,` → `neget`
    **Apply:** `Isa.29.16` la: `factum:` → `factum,`

680. **30:2** (punct) 2.1 ! closing the exclamation opened by Heu in 30:1 (as r1 at 1:4; edge, the sentence is long)
    **Apply:** `Isa.30.2` la: `umbræ.` → `umbræ!`

681. **30:7** (form,punct) edge: the adverb nēquidquam (in vain; Hebrew הֶבֶל וָרִיק) joined, as the text has it 9 times (49:4 1738 *nequidquam*); 1738 leaf 843 l.58 prints *ne quidquam*; high: colon → ;, no comma before the acc. and inf.
    **Apply:** `Isa.30.7` la: `nē quidquam` → `nēquidquam`
    **Apply:** `Isa.30.7` la: `succurrent:` → `succurrent;`
    **Apply:** `Isa.30.7` la: `clāmō,` → `clāmō`

682. **30:16** (punct) paren flag: the bracket stays (the prophet's retort inside their words), the printer's commas inside it and before it dropped (edge); colons → ; (verse-final: 30:17 ac goes on)
    **Apply:** `Isa.30.16` la: `equīs,”` → `equīs”`
    **Apply:** `Isa.30.16` la: `fugiētis,)` → `fugiētis)`
    **Apply:** `Isa.30.16` la: `equitābimus”:` → `equitābimus”;`
    **Apply:** `Isa.30.16` la: `persequentur:` → `persequentur;`

683. **33:15** (punct) 2.2 colons → ; (high); edge: the relative clause Quī … continet is the subject of 33:16 Is altē habitābit, so the full stop → , and 16 lowercase
    **Apply:** `Isa.33.15` la: `loquitur:` → `loquitur;`
    **Apply:** `Isa.33.15` la: `excutit:` → `excutit;`
    **Apply:** `Isa.33.15` la: `continet.` → `continet,`

684. **33:16** (punct) edge, with 33:15: the sentence runs on from the relative clause (Quī …, is altē habitābit)
    **Apply:** `Isa.33.16` la: `Is` → `is`

685. **36:6** (punct) 2.5 capital after ? (high; as 2 Kgs 18:21); edge: brackets round the apposition → commas (2 Kgs 18:21 id est, Ægyptiīs,)
    **Apply:** `Isa.36.6` la: `(vidēlicet Ægyptiīs,)` → `vidēlicet Ægyptiīs,`
    **Apply:** `Isa.36.6` la: `tālis` → `Tālis`

686. **36:13** (para,punct) commas round bare stāns off (as 2 Kgs 18:28, high); edge: \p at the new public address (NRSVue breaks at 13; 2 Kgs 18:28 has \p), same speaker as 36:12
    **Apply:** `Isa.36.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Isa.36.13` la: `inquit, stāns,` → `inquit stāns`

687. **38:4** (para) 2.7 NRSVue breaks here; the Lord's answer is a new speech after the narrative close of 38:3
    **Apply:** `Isa.38.4` la: `\v 4` → `\p \v 4`

688. **38:11** (quote,punct) paren flag: brackets round inquiēbam → commas, the quotation closed and reopened round the tag; colon → ;
    **Apply:** `Isa.38.11` la: `Jōvam, (inquiēbam,)` → `Jōvam,” inquiēbam,`
    **Apply:** `Isa.38.11` la: `Jōvam in` → `“Jōvam in`
    **Apply:** `Isa.38.11` la: `vīventium:` → `vīventium;`

689. **40:12** (punct) after-? flags: one question (the -que clauses go on with quis), one ?; no comma before et (shared ponderāvit)
    **Apply:** `Isa.40.12` la: `aquās?` → `aquās,`
    **Apply:** `Isa.40.12` la: `comprehendit?` → `comprehendit,`
    **Apply:** `Isa.40.12` la: `montēs,` → `montēs`

690. **40:14** (punct) 2.5 a new question after 40:13's ? (Hebrew a new question); or 40:13 ? → , with cujus relative to homō
    **Apply:** `Isa.40.14` la: `cujus` → `Cujus`

691. **41:2** (punct) after-? flag: capital (a second question, quis understood); or one question with ? → ,
    **Apply:** `Isa.41.2` la: `ejus diciōnī` → `Ejus diciōnī`

692. **42:5** (punct) 2.2 the oracle after Sīc dīcit takes the colon (book convention, unquoted, lowercase: 7:7); with 42:6 ego
    **Apply:** `Isa.42.5` la: `dāns.` → `dāns:`

693. **42:6** (punct) lowercase after 42:5's colon (edge, with 42:5); 2.4 no comma before -que joining two datives (high)
    **Apply:** `Isa.42.6` la: `Ego` → `ego`
    **Apply:** `Isa.42.6` la: `fœderī,` → `fœderī`

694. **42:14** (punct) 2.4 the relative clause closed and the participle phrase marked off (īdem taken with exclāmābō: edge); verse-final colon → ; (high)
    **Apply:** `Isa.42.14` la: `continēns dissimulāvī īdem,` → `continēns, dissimulāvī, īdem`
    **Apply:** `Isa.42.14` la: `populāns:` → `populāns;`

695. **43:1** (punct) oracle after Sīc dīcit: colon, lowercase (book convention, 7:7; edge); apposition marked off; ; before nam (high)
    **Apply:** `Isa.43.1` la: `Jōva` → `Jōva,`
    **Apply:** `Isa.43.1` la: `Isrāēlīta.` → `Isrāēlīta:`
    **Apply:** `Isa.43.1` la: `Nē metue:` → `nē metue;`

696. **43:11** (punct) 2.4 no comma between sum and its complement (edge: Castellio's comma may read "I am he, Jōva")
    **Apply:** `Isa.43.11` la: `sum,` → `sum`

697. **43:17** (punct) the oracle after 43:16's Sīc dīcit Jōva begins at 43:18: colon (book convention), with 43:18 lowercase
    **Apply:** `Isa.43.17` la: `ellychnium.` → `ellychnium:`

698. **43:18** (punct) lowercase after 43:17's colon (edge, with 43:17); verse-final colon → ; (high)
    **Apply:** `Isa.43.18` la: `Nē` → `nē`
    **Apply:** `Isa.43.18` la: `cōnsīderāte:` → `cōnsīderāte;`

699. **44:2** (punct) oracle after Sīc mandat: colon, lowercase (book convention, 7:7; edge); verse-final colon before 44:3 nam → ; (high)
    **Apply:** `Isa.44.2` la: `adjūtor.` → `adjūtor:`
    **Apply:** `Isa.44.2` la: `Nē` → `nē`
    **Apply:** `Isa.44.2` la: `ēlēgī:` → `ēlēgī;`

700. **44:8** (punct) paren flag: brackets round the relative → commas (edge); 2.4 no comma before aut joining two subjects of esse (high)
    **Apply:** `Isa.44.8` la: `(cujus` → `cujus`
    **Apply:** `Isa.44.8` la: `estis,)` → `estis,`
    **Apply:** `Isa.44.8` la: `deum,` → `deum`

701. **44:11** (punct) paren flag: brackets round the relative clause → commas
    **Apply:** `Isa.44.11` la: `(quī` → `quī`
    **Apply:** `Isa.44.11` la: `cōnstent,)` → `cōnstent,`

702. **44:14** (form,punct) S?: sata auctaque → satā auctāque, the ablative absolute with ornō (ornus f.; nominative sata agrees with nothing; Hebrew 'he plants an ash and the rain makes it grow'); printed sata auctaque (leaf 856 col 0 line 30): edge; 2.4 no comma before et joining two objects (high)
    **Apply:** `Isa.44.14` la: `tirsam,` → `tirsam`
    **Apply:** `Isa.44.14` la: `sata auctaque` → `satā auctāque`

703. **44:23** (para,punct) 2.7 stanza break: the hymn turns, NRSVue breaks (edge); 2.4 vocatives, no comma before -que; 2.2 colon → ; (high)
    **Apply:** `Isa.44.23` la: `\q1 \v 23 Ovāte` → `\b \q1 \v 23 Ovāte,`
    **Apply:** `Isa.44.23` la: `agit:` → `agit;`
    **Apply:** `Isa.44.23` la: `exclāmāte` → `exclāmāte,`
    **Apply:** `Isa.44.23` la: `terrārum,` → `terrārum;`
    **Apply:** `Isa.44.23` la: `ērumpite montēs` → `ērumpite, montēs,`
    **Apply:** `Isa.44.23` la: `silvæ,` → `silvæ`

704. **44:24** (punct) oracle after Sīc prōnūntiat: colon, lowercase (book convention; edge); 2.4 no comma before -que joining two titles; 2.2 colons between the relative clauses (24–28, items with commas of their own) → ; (high)
    **Apply:** `Isa.44.24` la: `vindex,` → `vindex`
    **Apply:** `Isa.44.24` la: `Jōva.` → `Jōva:`
    **Apply:** `Isa.44.24` la: `Ego` → `ego`
    **Apply:** `Isa.44.24` la: `porrēxī:` → `porrēxī;`

705. **45:12** (punct) the two Ego, quī … are the subject of 45:13 ego īdem … excitō: colons → , (edge: ; also possible)
    **Apply:** `Isa.45.12` la: `creāvī:` → `creāvī,`
    **Apply:** `Isa.45.12` la: `imperāvī:` → `imperāvī,`

706. **45:14** (punct) 2.4 no comma between the subjects and migrābunt nor before et (shared merx) (high); colon → ; (edge: the NRSVue quotes the nations' confession; Castellio states it)
    **Apply:** `Isa.45.14` la: `merx,` → `merx`
    **Apply:** `Isa.45.14` la: `prōcērōrum,` → `prōcērōrum`
    **Apply:** `Isa.45.14` la: `suppliciter:` → `suppliciter;`

707. **47:10** (punct) paren flag: brackets round the ablative absolute → commas (edge); 2.4 participle phrase marked off, no comma before the accusatives and infinitives nor inside the ablative absolute; 2.2 colon → ; (high)
    **Apply:** `Isa.47.10` la: `quæ istā` → `quæ, istā`
    **Apply:** `Isa.47.10` la: `negās,` → `negās`
    **Apply:** `Isa.47.10` la: `cōnspicī:` → `cōnspicī;`
    **Apply:** `Isa.47.10` la: `quæ (tuā` → `quæ, tuā`
    **Apply:** `Isa.47.10` la: `scientiā,` → `scientiā`
    **Apply:** `Isa.47.10` la: `pervertente)` → `pervertente,`
    **Apply:** `Isa.47.10` la: `tuō,` → `tuō`

708. **48:14** (para,punct) 2.7 stanza break at the new summons, NRSVue breaks (edge); 2.4 vocative, no comma before et (shared exsequētur) (high)
    **Apply:** `Isa.48.14` la: `\q1 \v 14 Coīte` → `\b \q1 \v 14 Coīte,`
    **Apply:** `Isa.48.14` la: `Babylōnem,` → `Babylōnem`

709. **49:7** (punct) oracle after Sīc adloquitur Jōva: colon, lowercase (book convention, as 49:8; edge)
    **Apply:** `Isa.49.7` la: `servum.` → `servum:`
    **Apply:** `Isa.49.7` la: `Vīsō` → `vīsō`

710. **50:2** (punct) after-? flags: capitals Cum, Brevior (new sentences; Cum shares Cūr, edge); 2.2 colon before aut → comma; verse-final colon → comma (the relative runs into 50:3)
    **Apply:** `Isa.50.2` la: `cum clāmem,` → `Cum clāmem,`
    **Apply:** `Isa.50.2` la: `brevior` → `Brevior`
    **Apply:** `Isa.50.2` la: `adserere:` → `adserere,`
    **Apply:** `Isa.50.2` la: `putrēscant:` → `putrēscant,`

711. **50:4** (punct) verse-final comma → . (50:5 begins a main clause with capital; the ut clause taken with vellit, edge)
    **Apply:** `Isa.50.4` la: `audiam,` → `audiam.`

712. **50:9** (punct) after-? flag: the second cum clause belongs to the question (no main clause of its own): one question, one ? (edge)
    **Apply:** `Isa.50.9` la: `condemnet?` → `condemnet,`
    **Apply:** `Isa.50.9` la: `corrōsī.` → `corrōsī?`

713. **51:12** (punct) after-? flag: the question runs on through cujus … and 51:13 oblītusque … formīdēs (-que joins metuās and formīdēs) to its ? at dum sē compōnit ad perdendum: ? → comma, verse-final colon → comma (edge); colon after cōnsōlātor → ; (high)
    **Apply:** `Isa.51.12` la: `cōnsōlātor:` → `cōnsōlātor;`
    **Apply:** `Isa.51.12` la: `metuās?` → `metuās,`
    **Apply:** `Isa.51.12` la: `est:` → `est,`

714. **51:19** (punct) after-? flag: the question interrupts the list of the two things; brackets round it (they hold a whole question), the list stays in the sentence (edge; alternative: capital Dēpopulātiō); colon before ecquis → ;
    **Apply:** `Isa.51.19` la: `ēvēnērunt:` → `ēvēnērunt`
    **Apply:** `Isa.51.19` la: `quis tuam` → `(quis tuam`
    **Apply:** `Isa.51.19` la: `dolet?` → `dolet?),`
    **Apply:** `Isa.51.19` la: `arma:` → `arma;`

715. **52:5** (punct) one question running to audiat?: the ? after agō → comma (edge); 2.4 no comma between subject populus and ejulet (high)
    **Apply:** `Isa.52.5` la: `agō?` → `agō,`
    **Apply:** `Isa.52.5` la: `populus,` → `populus`

716. **52:7** (punct) 2.1 ! after exclamatory Ō quam; the quotation's own stop yields to the sentence's ! (edge: placement)
    **Apply:** `Isa.52.7` la: `tuus.”` → `tuus”!`

717. **53:7** (punct) 2.4 no comma inside the -que pair of participles; the participles with ipse closed by a comma (edge)
    **Apply:** `Isa.53.7` la: `ipse, oppressusque` → `ipse oppressusque,`

718. **53:8** (punct) after-? flag: the cum clause (with 53:9 sitque …) has no main clause but the question: ? moves to 53:9's end (edge)
    **Apply:** `Isa.53.8` la: `ēloquātur?` → `ēloquātur,`

719. **53:9** (punct) the question from 53:8 closes here (edge, with 53:8)
    **Apply:** `Isa.53.9` la: `ōre.` → `ōre?`

720. **57:15** (punct) 2.2 speech after Sīc dīcit takes a colon, not . (edge: across the stanza break, capital kept at the stanza's start); 2.4 no comma before et joining two participle phrases
    **Apply:** `Isa.57.15` la: `habitāns,` → `habitāns`
    **Apply:** `Isa.57.15` la: `habēns.` → `habēns:`

721. **57:19** (punct) 2.2 . → colon before the words ōrātiōnem announces (edge; unquoted, as the oracle convention); Pāx, pāx comma as 57:14 Complānāte, complānāte (doubled flag: Hebrew שָׁלוֹם שָׁלוֹם); 4B no comma in short tum … tum
    **Apply:** `Isa.57.19` la: `ōrātiōnem.` → `ōrātiōnem:`
    **Apply:** `Isa.57.19` la: `Pāx` → `Pāx,`
    **Apply:** `Isa.57.19` la: `remōtīs,` → `remōtīs`

722. **58:5** (punct) after-? flags: diēs … is in apposition to jejūnium, one question, first ? → , (edge; the other choice is capital Diēs); Scīlicet begins a new sentence, capital; 2.4 no comma before et joining two predicates
    **Apply:** `Isa.58.5` la: `approbem?` → `approbem,`
    **Apply:** `Isa.58.5` la: `scīlicet` → `Scīlicet`
    **Apply:** `Isa.58.5` la: `jejūnium, et` → `jejūnium et`

723. **58:6** (punct) 2.2 colon before the list that hoc announces (edge)
    **Apply:** `Isa.58.6` la: `jejūnium,` → `jejūnium:`

724. **59:6** (punct) 2.3 ; at the new main clause; 2.4 no comma between subject and verb in opera eōrum opera sunt (edge: Castellio's comma marks the repetition)
    **Apply:** `Isa.59.6` la: `operibus,` → `operibus;`
    **Apply:** `Isa.59.6` la: `eōrum,` → `eōrum`

725. **59:7** (punct) 2.4 no comma between subject and verb (edge, as 59:6); 2.2 colon → ;
    **Apply:** `Isa.59.7` la: `eōrum,` → `eōrum`
    **Apply:** `Isa.59.7` la: `nēquitiæ:` → `nēquitiæ;`

726. **63:1** (punct) after-? flag: iste … incēdēns is in apposition to iste, one question, one ? (edge; else capital Iste)
    **Apply:** `Isa.63.1` la: `Bosrā?` → `Bosrā,`

727. **63:11** (punct) after-? flag: second ubi-question capital Ubi (high); the question runs on through the quī clauses of 63:12–13, one ? at 63:13's end (edge)
    **Apply:** `Isa.63.11` la: `ovium? \q1 ubi est, quī` → `ovium? \q1 Ubi est, quī`
    **Apply:** `Isa.63.11` la: `spīritum?` → `spīritum,`

728. **63:12** (punct) after-? flag: quī clauses continue Ubi est (63:11), one question ending at 63:13 (edge)
    **Apply:** `Isa.63.12` la: `bracchiō?` → `bracchiō,`
    **Apply:** `Isa.63.12` la: `æternum?` → `æternum,`

729. **64:6** (punct) 2.5 connecting relative after 64:5's ? begins a new sentence: capital Quī (edge)
    **Apply:** `Isa.64.6` la: `quī` → `Quī`

730. **65:22** (punct) 2.2 colon → ; (high); ; before adverbial quīn (nay rather) opening a main clause (edge); 2.4 no comma between subject and predicate
    **Apply:** `Isa.65.22` la: `aliī:` → `aliī;`
    **Apply:** `Isa.65.22` la: `aliī,` → `aliī;`
    **Apply:** `Isa.65.22` la: `ætās,` → `ætās`

731. **66:8** (punct) after-? flags: new questions, capitals Quis, Numquid (high); aut alternative stays lowercase (high); ut + subjunctive depends on the aut question, one ? (edge)
    **Apply:** `Isa.66.8` la: `quis` → `Quis`
    **Apply:** `Isa.66.8` la: `numquid` → `Numquid`
    **Apply:** `Isa.66.8` la: `semel?` → `semel,`

732. **66:21** (para) 2.7 \p removed: NRSVue keeps 20–21 one paragraph, the Latin does not turn (Et ex iīs continues 18–20)
    **Apply:** `Isa.66.21` la: `\p \v 21` → `\v 21`
