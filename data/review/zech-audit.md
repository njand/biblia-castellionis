# Zech: the final audit's changes

Built by `python -m pipeline audit Zech --proposals` from the readers' verses (`data/review/audit/Zech/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **7:3** (form) the enclitic joined: Plōrābimus ne → Plōrābimusne (the brief; 1 Sam 25:10 Isne)
    **Apply:** `Zech.7.3` la: `“Plōrābimus ne` → `“Plōrābimusne`

2. **7:5** (form,punct) the enclitic joined: mihi ne → mihine (the brief); 2.2 colon before the quoted message, not a full stop; septuāgintā = Hebrew שִׁבְעִים
    **Apply:** `Zech.7.5` la: `dīcitō.` → `dīcitō:`
    **Apply:** `Zech.7.5` la: `mihi ne` → `mihine`

3. **12:7** (form,punct) S: genitive domus → domūs (the brief; Hebrew תִּפְאֶרֶת בֵּית־דָּוִיד); 2.4 no commas round the second genitive sharing decus, none between subject and its phrase
    **Apply:** `Zech.12.7` la: `domus,` → `domūs`
    **Apply:** `Zech.12.7` la: `decus,` → `decus`

4. **14:2** (form,punct) S: nominative plural domus → domūs (Hebrew הַבָּתִּים, plural; Gaffiot domūs); 2.4 no comma after et before the ablative absolute; 2.2 colons joining clauses → ;
    **Apply:** `Zech.14.2` la: `et,` → `et`
    **Apply:** `Zech.14.2` la: `domus,` → `domūs,`
    **Apply:** `Zech.14.2` la: `violābuntur:` → `violābuntur;`
    **Apply:** `Zech.14.2` la: `urbe:` → `urbe;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

5. **1:1** (punct) 2.2 colon before the speech of 1:2 (as Hag 1:1)
    **Apply:** `Zech.1.1` la: `modum.` → `modum:`

6. **1:3** (punct) 2.2 the formula's colon, lowercase after it as 1:14, 1:16 and Haggai; colon joining two clauses → ;
    **Apply:** `Zech.1.3` la: `Jōva. Redīte` → `Jōva: redīte`
    **Apply:** `Zech.1.3` la: `Jōva: et` → `Jōva; et`

7. **1:5** (punct) after-? flag: a new question, 2.5 capital Et
    **Apply:** `Zech.1.5` la: `et vātēs` → `Et vātēs`

8. **1:8** (punct) 2.4 no comma before et ending the series; 2.2 verse-final colon leading into nothing (1:9 runs on with et) → ;
    **Apply:** `Zech.1.8` la: `variī,` → `variī`
    **Apply:** `Zech.1.8` la: `albī:` → `albī;`

9. **1:9** (para,punct) after-? flag: dīxī is the tag, lowercase stays; 2.7 \p at the change of speaker (the angel), colon → . and capital Tum; the colon after the closed quotation → . (1:10 a new speaker)
    **Apply:** `Zech.1.9` la: `dīxī: tum` → `dīxī. \p Tum`
    **Apply:** `Zech.1.9` la: `istī”:` → `istī.”`

10. **1:10** (para,punct) 2.7 \p at the change of speaker (the man among the myrtles); 2.5 capital at the sentence's start
    **Apply:** `Zech.1.10` la: `\v 10 responditque` → `\p \v 10 Responditque`

11. **1:11** (para,punct) 2.7 \p at the change of speaker (the riders); 2.2 colon joining two clauses → ;
    **Apply:** `Zech.1.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Zech.1.11` la: `terram:` → `terram;`

12. **1:14** (punct) 2.2 colon before the quoted proclamation (hīs verbīs: as 2:4), not a full stop
    **Apply:** `Zech.1.14` la: `verbīs.` → `verbīs:`

13. **1:15** (punct) 2.4 the nested cum clause closed by a comma, not opened after the relative (as 1:4 ad quōs cum prōclāmārent)
    **Apply:** `Zech.1.15` la: `quæ,` → `quæ`

14. **1:16** (punct) 2.2 the second colon joins two clauses → ;
    **Apply:** `Zech.1.16` la: `clēmenter:` → `clēmenter;`

15. **1:17** (punct) 2.2 the formula's colon, lowercase after it (1:14, 1:16)
    **Apply:** `Zech.1.17` la: `Jōva. Futūrum` → `Jōva: futūrum`

16. **1:19** (para,punct) after-? flag: the answer is a new sentence, capital Et; 2.7 \p at the change of speaker
    **Apply:** `Zech.1.19` la: `et ille:` → `\p Et ille:`

17. **1:21** (para,punct) after-? flag: the answer is a new sentence, capital Et; 2.7 \p at the change of speaker
    **Apply:** `Zech.1.21` la: `et ille:` → `\p Et ille:`

18. **2:2** (para,punct) 2.7 \p at the change of speaker (the man with the line); the colon after the closed quotation → . (2:3 a new action)
    **Apply:** `Zech.2.2` la: `inquam.` → `inquam. \p`
    **Apply:** `Zech.2.2` la: `longitūdinis”:` → `longitūdinis.”`

19. **2:3** (para,punct) 2.7 \p: a new action and a new speaker (the other angel); 2.5 capital; 2.4 no comma between the subject alter angelus and dīxit
    **Apply:** `Zech.2.3` la: `\v 3 et` → `\p \v 3 Et`
    **Apply:** `Zech.2.3` la: `angelus, dīxit:` → `angelus dīxit:`

20. **2:4** (punct) 2.2 verse-final colon leading into nothing (2:5 atque …) → ;
    **Apply:** `Zech.2.4` la: `eā:` → `eā;`

21. **2:5** (punct) paren flag: the brackets round inquit Jōva → commas (parenthetical inquit)
    **Apply:** `Zech.2.5` la: `(inquit Jōva,)` → `inquit Jōva,`

22. **2:6** (punct) 2.2 ; before nam
    **Apply:** `Zech.2.6` la: `Jōva:` → `Jōva;`

23. **2:7** (punct) 2.4 the vocatives marked off
    **Apply:** `Zech.2.7` la: `Heus` → `Heus,`
    **Apply:** `Zech.2.7` la: `ēvāde` → `ēvāde,`

24. **2:8** (punct) 2.2 ; before nam
    **Apply:** `Zech.2.8` la: `dispoliārunt:` → `dispoliārunt;`

25. **2:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.2.9` la: `sciētisque,` → `sciētisque`

26. **2:10** (punct) 2.4 the vocative marked off; 2.2 ; before nam; verse-final colon leading into nothing (2:11 jungenturque) → ;
    **Apply:** `Zech.2.10` la: `gaudē` → `gaudē,`
    **Apply:** `Zech.2.10` la: `Sīōn:` → `Sīōn;`
    **Apply:** `Zech.2.10` la: `Jōva:` → `Jōva;`

27. **2:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.2.11` la: `sciēsque,` → `sciēsque`

28. **2:13** (punct) 2.2 ; before enim
    **Apply:** `Zech.2.13` la: `Jōvæ:` → `Jōvæ;`

29. **3:2** (punct) 2.2 colons joining parallel clauses → ;
    **Apply:** `Zech.3.2` la: `Satan:` → `Satan;`
    **Apply:** `Zech.3.2` la: `ēlēgit:` → `ēlēgit;`

30. **3:3** (punct) 2.2 colon after a cum clause whose main clause opens 3:4 → ,
    **Apply:** `Zech.3.3` la: `angelō:` → `angelō,`

31. **3:4** (punct) paren flag: brackets round inquit eī → commas; 2.2 colons joining clauses → ;
    **Apply:** `Zech.3.4` la: `vestīmenta:` → `vestīmenta;`
    **Apply:** `Zech.3.4` la: `(inquit eī,)` → `inquit eī,`
    **Apply:** `Zech.3.4` la: `induō:` → `induō;`

32. **3:9** (punct) 2.4 no comma after the conjunction before the nested relative clause; septem = Hebrew שִׁבְעָה
    **Apply:** `Zech.3.9` la: `Etenim,` → `Etenim`

33. **3:10** (punct) paren flag: brackets round inquit … → commas; 2.4 no comma before -que joining phrases that share vocābitis
    **Apply:** `Zech.3.10` la: `(inquit` → `inquit`
    **Apply:** `Zech.3.10` la: `Jōva,)` → `Jōva,`
    **Apply:** `Zech.3.10` la: `vītem,` → `vītem`

34. **4:2** (para,punct) 2.7 \p at the change of speaker; 2.2 colons in the list → ;
    **Apply:** `Zech.4.2` la: `mihi.` → `mihi. \p`
    **Apply:** `Zech.4.2` la: `lucernæ:` → `lucernæ;`
    **Apply:** `Zech.4.2` la: `īnfundibula:` → `īnfundibula;`

35. **4:6** (para,punct) 2.7 \p at the change of speaker; 2.4 no comma in the short nōn … neque pair; 2.2 verse-final colon leading into nothing → . (4:7 can begin a sentence)
    **Apply:** `Zech.4.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Zech.4.6` la: `potentiā,` → `potentiā`
    **Apply:** `Zech.4.6` la: `Jōva:` → `Jōva.`

36. **4:7** (punct) 2.5 capital: the sentence begins here (4:6 ends with .)
    **Apply:** `Zech.4.7` la: `quī mōns` → `Quī mōns`

37. **4:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.4.9` la: `sciēsque,` → `sciēsque`

38. **4:12** (punct) 2.2 colon before a relative clause → ,
    **Apply:** `Zech.4.12` la: `spīcæ:` → `spīcæ,`

39. **5:4** (punct) 2.4 the participle phrase adgressa … domum marked off; no commas inside it round the second genitive sharing domum
    **Apply:** `Zech.5.4` la: `eaque` → `eaque,`
    **Apply:** `Zech.5.4` la: `fūris,` → `fūris`
    **Apply:** `Zech.5.4` la: `pejerantis,` → `pejerantis`

40. **5:11** (para,punct) 2.7 \p at the change of speaker; 2.2 colon before the relative ubi → ,
    **Apply:** `Zech.5.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Zech.5.11` la: `Senaariā:` → `Senaariā,`

41. **6:2** (punct) 2.2 colons in a list of clauses → ;
    **Apply:** `Zech.6.2` la: `rubrī:` → `rubrī;`
    **Apply:** `Zech.6.2` la: `nigrī:` → `nigrī;`

42. **6:3** (punct) 2.2 colon in the list of clauses → ;
    **Apply:** `Zech.6.3` la: `albī:` → `albī;`

43. **6:5** (para,punct) paren flag: the inquit phrase inside the quotation set outside the marks, as 1:19, 1:21 (no brackets); 2.7 \p at the change of speaker; quattuor = Hebrew אַרְבַּע
    **Apply:** `Zech.6.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Zech.6.5` la: `ventī, (inquit` → `ventī,” inquit`
    **Apply:** `Zech.6.5` la: `angelus,) dīgredientēs` → `angelus, “dīgredientēs`

44. **6:7** (punct) 2.2 colon after the ablative absolute → ,; 2.4 no comma before et joining the two participles of one ablative absolute
    **Apply:** `Zech.6.7` la: `validīs,` → `validīs`
    **Apply:** `Zech.6.7` la: `cōnantibus:` → `cōnantibus,`

45. **6:10** (punct) 2.4 no comma before et ending the series; 2.2 colon joining two clauses → ;
    **Apply:** `Zech.6.10` la: `Tōbīānīs,` → `Tōbīānīs`
    **Apply:** `Zech.6.10` la: `vēnērunt:` → `vēnērunt;`

46. **6:12** (punct) 2.2 the formula's colon before the Lord's words (as 6:9's chapter and 8:2), not a semicolon
    **Apply:** `Zech.6.12` la: `Jōva;` → `Jōva:`

47. **6:13** (punct) 2.2 verse-final colon leading into nothing (6:14 et corōnās …) → ;
    **Apply:** `Zech.6.13` la: `utrumque:` → `utrumque;`

48. **6:14** (punct) 2.4 no comma before et ending the series of names; note checked: accurate (Hebrew 6:14 חֵלֶם, חֵן; 6:10 חֶלְדַּי, יֹאשִׁיָּה), at its word, before the comma
    **Apply:** `Zech.6.14` la: `Idaiās,` → `Idaiās`

49. **6:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.6.15` la: `Sciētisque,` → `Sciētisque`

50. **7:2** (punct) 2.4 no commas between the subjects joined by et and -que
    **Apply:** `Zech.7.2` la: `Sarasar,` → `Sarasar`
    **Apply:** `Zech.7.2` la: `Rogommelechus,` → `Rogommelechus`

51. **7:4** (punct) 2.2 colon before the speech of 7:5
    **Apply:** `Zech.7.4` la: `ēgit.` → `ēgit:`

52. **7:9** (punct) 2.2 verse-final colon leading into nothing (7:10 et …) → ;
    **Apply:** `Zech.7.9` la: `ūtiminī:` → `ūtiminī;`

53. **7:11** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Zech.7.11` la: `offirmārunt:` → `offirmārunt;`

54. **7:13** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Zech.7.13` la: `Jōva:` → `Jōva;`

55. **7:14** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.7.14` la: `obversante:` → `obversante;`

56. **8:3** (punct) 2.2 colon joining two clauses → ;; the second colon before et (the second subject of vocābitur) → ,
    **Apply:** `Zech.8.3` la: `Hierosolymā:` → `Hierosolymā;`
    **Apply:** `Zech.8.3` la: `vēritātis:` → `vēritātis,`

57. **8:4** (punct) 2.2 verse-final colon leading into nothing (8:5 urbisque …) → ;
    **Apply:** `Zech.8.4` la: `longitūdine:` → `longitūdine;`

58. **8:11** (punct) 2.4 the ut (as) clause marked off both sides
    **Apply:** `Zech.8.11` la: `temporibus` → `temporibus,`

59. **8:12** (punct) 2.4 (4B) no commas in the et … et list of short members sharing dabit
    **Apply:** `Zech.8.12` la: `frūctum,` → `frūctum`
    **Apply:** `Zech.8.12` la: `frūgēs,` → `frūgēs`

60. **8:13** (punct) 2.2 colon closing the quemadmodum clause and the vocative → ,; colon joining two commands → ;
    **Apply:** `Zech.8.13` la: `posterī:` → `posterī,`
    **Apply:** `Zech.8.13` la: `metuite:` → `metuite;`

61. **8:15** (punct) 2.4 no commas between statuī and its infinitive; bare participle; 2.2 colon → ;
    **Apply:** `Zech.8.15` la: `reconciliātus, statuī,` → `reconciliātus statuī`
    **Apply:** `Zech.8.15` la: `Jūdææ:` → `Jūdææ;`

62. **8:17** (punct) 2.2 ; before enim
    **Apply:** `Zech.8.17` la: `amāte:` → `amāte;`

63. **8:19** (punct) 2.4 (4B) no commas in the et … et list of single words, none before -que joining phrases that share vertentur; 2.2 colon → ;
    **Apply:** `Zech.8.19` la: `jejūnium,` → `jejūnium`
    **Apply:** `Zech.8.19` la: `quīntī,` → `quīntī`
    **Apply:** `Zech.8.19` la: `septimī,` → `septimī`
    **Apply:** `Zech.8.19` la: `gaudium,` → `gaudium`
    **Apply:** `Zech.8.19` la: `sollemnitātēs:` → `sollemnitātēs;`

64. **8:21** (punct) 2.4 no comma before -que joining the gerundives; 2.2 colon joining two clauses → ;
    **Apply:** `Zech.8.21` la: `ōrandum,` → `ōrandum`
    **Apply:** `Zech.8.21` la: `Jōvam:` → `Jōvam;`

65. **8:22** (punct) 2.4 no comma before -que joining the subjects, none before et joining the two supines
    **Apply:** `Zech.8.22` la: `populī,` → `populī`
    **Apply:** `Zech.8.22` la: `Jōvam,` → `Jōvam`

66. **8:23** (punct) 2.2 the formula's colon, lowercase after it; ; before enim; 2.4 no comma before the accusative and infinitive; dēnī = Hebrew עֲשָׂרָה
    **Apply:** `Zech.8.23` la: `Jōva. Illā` → `Jōva: illā`
    **Apply:** `Zech.8.23` la: `vōs,` → `vōs;`
    **Apply:** `Zech.8.23` la: `enim,` → `enim`

67. **9:1** (punct) paren flag: the bracketed nam aside is one the sentence could lose, kept; inside it 2.4 no comma before the infinitive phrase, the apposition nōn sōlum … tribūs marked off both sides
    **Apply:** `Zech.9.1` la: `est,` → `est`
    **Apply:** `Zech.9.1` la: `tribūs` → `tribūs,`

68. **9:2** (punct) 2.4 no comma before et joining the two names; 2.2 verse-final colon → . (9:3 Tyrus begins the sentence resumed by Eam in 9:4)
    **Apply:** `Zech.9.2` la: `Tyrus,` → `Tyrus`
    **Apply:** `Zech.9.2` la: `sapiēns:` → `sapiēns.`

69. **9:5** (punct) 2.2 colons joining clauses → ;
    **Apply:** `Zech.9.5` la: `Accarōnem:` → `Accarōnem;`
    **Apply:** `Zech.9.5` la: `inculta:` → `inculta;`

70. **9:6** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.9.6` la: `spuriī:` → `spuriī;`

71. **9:8** (punct) 2.2 colon before quippe → ; (the brief)
    **Apply:** `Zech.9.8` la: `exāctōrēs:` → `exāctōrēs;`

72. **9:9** (punct) 2.2 colon between the two parallel commands → ; (the colon before ecce, giving the cause of the joy, stays); 2.4 no comma before et joining the two phrases of equitāns
    **Apply:** `Zech.9.9` la: `Sīōn:` → `Sīōn;`
    **Apply:** `Zech.9.9` la: `asinō,` → `asinō`

73. **9:10** (punct) 2.4 no comma before et joining phrases that share exterminābō; no comma after ac before the ablative absolute (closed by its comma); 2.2 colon → ;
    **Apply:** `Zech.9.10` la: `quadrīgās,` → `quadrīgās`
    **Apply:** `Zech.9.10` la: `equōs:` → `equōs;`
    **Apply:** `Zech.9.10` la: `ac,` → `ac`

74. **9:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.9.12` la: `nūntiō,` → `nūntiō`

75. **9:13** (punct) 2.2 colon joining clauses → ;; trace flag nātōs documented (zech-draft-fixes.md, 1738 natus, 1750 natos), no change
    **Apply:** `Zech.9.13` la: `Græcia:` → `Græcia;`

76. **9:14** (punct) 2.2 colon joining clauses → ;; verse-final colon → . (9:15 Jōva armipotēns begins a sentence)
    **Apply:** `Zech.9.14` la: `sagittā:` → `sagittā;`
    **Apply:** `Zech.9.14` la: `procellīs:` → `procellīs.`

77. **9:15** (punct) 2.2 verse-final colon leading into nothing (9:16 et eōs …) → ;
    **Apply:** `Zech.9.15` la: `pateræ:` → `pateræ;`

78. **9:16** (punct) 2.2 ; before nam (9:17)
    **Apply:** `Zech.9.16` la: `ēvectās:` → `ēvectās;`

79. **9:17** (punct) paren flag: the bracketed exclamation kept (an aside); 2.4 no comma after nam before it; no comma before et joining the two objects of fēcundābit
    **Apply:** `Zech.9.17` la: `nam,` → `nam`
    **Apply:** `Zech.9.17` la: `juvenēs,` → `juvenēs`

80. **10:1** (punct) 2.4 the new clause Jōva … dabit set off by ; (two main clauses, a new subject); 2.2 ; before nam (10:2)
    **Apply:** `Zech.10.1` la: `tempore,` → `tempore;`
    **Apply:** `Zech.10.1` la: `agrō:` → `agrō;`

81. **10:2** (punct) 2.2 colon joining clauses → ;
    **Apply:** `Zech.10.2` la: `præsignificant:` → `præsignificant;`

82. **10:3** (punct) 2.2 ; before enim; colon joining clauses → ;
    **Apply:** `Zech.10.3` la: `animadvertam:` → `animadvertam;`
    **Apply:** `Zech.10.3` la: `genus:` → `genus;`

83. **10:4** (punct) 2.2 verse-final colon leading into nothing (10:5 eruntque) → ;
    **Apply:** `Zech.10.4` la: `exāctor:` → `exāctor;`

84. **10:5** (punct) 2.2 verse-final colon → . (10:6 begins a sentence)
    **Apply:** `Zech.10.5` la: `equitantēs:` → `equitantēs.`

85. **10:7** (punct) 2.2 colon joining clauses → ;
    **Apply:** `Zech.10.7` la: `vīnō:` → `vīnō;`

86. **10:8** (punct) 2.2 verse-final colon leading into nothing (10:9 ac …) → ;
    **Apply:** `Zech.10.8` la: `crēverant:` → `crēverant;`

87. **10:11** (punct) 2.2 colon → ;; 2.4 no comma after et before the ablative absolutes, none before -que joining them (closed by the comma)
    **Apply:** `Zech.10.11` la: `flūminis:` → `flūminis;`
    **Apply:** `Zech.10.11` la: `et,` → `et`
    **Apply:** `Zech.10.11` la: `superbiā,` → `superbiā`

88. **10:12** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.10.12` la: `Jōvā:` → `Jōvā;`

89. **11:2** (punct) 2.2 ; before enim and nam (the colon before nempe, an explanation, stays); the second cry a new sentence, 2.5 capital Ejulāte
    **Apply:** `Zech.11.2` la: `pīne,` → `pīne;`
    **Apply:** `Zech.11.2` la: `periērunt,` → `periērunt.`
    **Apply:** `Zech.11.2` la: `ejulāte,` → `Ejulāte,`
    **Apply:** `Zech.11.2` la: `quercūs,` → `quercūs;`

90. **11:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Zech.11.3` la: `nōbilitās:` → `nōbilitās;`

91. **11:5** (punct) 2.2 colons between the et … et clauses of one relative clause → ,
    **Apply:** `Zech.11.5` la: `impūne:` → `impūne,`
    **Apply:** `Zech.11.5` la: `sint:` → `sint,`

92. **11:6** (punct) 2.4 (4B) no comma in the short tum … tum pair
    **Apply:** `Zech.11.6` la: `aliīs,` → `aliīs`

93. **11:10** (punct) 2.2 verse-final colon leading into nothing (11:11 quō …) → ;
    **Apply:** `Zech.11.10` la: `percussī:` → `percussī;`

94. **11:12** (punct) 2.2 colon between the two alternatives → ;; trīgintā = Hebrew שְׁלֹשִׁים
    **Apply:** `Zech.11.12` la: `meam:` → `meam;`

95. **11:13** (para,punct) 2.7 \p at the change of speaker (Jōva after the prophet); 2.2 verse-final colon leading into nothing → ;
    **Apply:** `Zech.11.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Zech.11.13` la: `figulum:` → `figulum;`

96. **11:15** (punct) 2.2 ; before nam (11:16)
    **Apply:** `Zech.11.15` la: `īnstrūmentum:` → `īnstrūmentum;`

97. **11:17** (punct) 2.1 ! after the exclamation opened by heu (the brief)
    **Apply:** `Zech.11.17` la: `cālīgātūrō.”` → `cālīgātūrō!”`

98. **12:3** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.12.3` la: `lacerentur:` → `lacerentur;`

99. **12:4** (punct) 2.4 (4B) no comma in the short et … et pair; 2.2 colons joining clauses → ;
    **Apply:** `Zech.12.4` la: `stupōre,` → `stupōre`
    **Apply:** `Zech.12.4` la: `āmentiā:` → `āmentiā;`
    **Apply:** `Zech.12.4` la: `cæcitāte:` → `cæcitāte;`

100. **12:5** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Zech.12.5` la: `animīs,` → `animīs`

101. **12:6** (punct) 2.4 no comma before et joining the two comparisons; 2.2 colon → ;
    **Apply:** `Zech.12.6` la: `lignīs,` → `lignīs`
    **Apply:** `Zech.12.6` la: `populōs:` → `populōs;`

102. **12:8** (punct) 2.4 no comma before et joining the two datives of similēs, none before similēs
    **Apply:** `Zech.12.8` la: `Deō,` → `Deō`
    **Apply:** `Zech.12.8` la: `prōpositō,` → `prōpositō`

103. **12:9** (punct) 2.2 verse-final colon leading into nothing (12:10 effundamque) → ;
    **Apply:** `Zech.12.9` la: `venientēs:` → `venientēs;`

104. **12:10** (punct) 2.4 no commas round et in Hierosolymītānōs (the two phrases share effundam); 2.2 colon inside the ut clause → ,
    **Apply:** `Zech.12.10` la: `genus,` → `genus`
    **Apply:** `Zech.12.10` la: `Hierosolymītānōs,` → `Hierosolymītānōs`
    **Apply:** `Zech.12.10` la: `plangitur:` → `plangitur,`

105. **12:11** (punct) 2.2 verse-final colon leading into nothing (12:12 plangentque) → ;
    **Apply:** `Zech.12.11` la: `Magedōniō:` → `Magedōniō;`

106. **12:12** (punct) 2.2 the colon before the list stays; between its items, which have commas of their own, ; (2.3)
    **Apply:** `Zech.12.12` la: `uxōrēs seorsum: cognātiō Nāthanidārum seorsum, eōrumque uxōrēs seorsum:` → `uxōrēs seorsum; cognātiō Nāthanidārum seorsum, eōrumque uxōrēs seorsum;`

107. **12:13** (punct) 2.3 ; between the list's items
    **Apply:** `Zech.12.13` la: `seorsum: cognātiō Simeōniōrum seorsum, eōrumque uxōrēs seorsum:` → `seorsum; cognātiō Simeōniōrum seorsum, eōrumque uxōrēs seorsum;`

108. **13:1** (punct) 2.4 no comma between the verb's complement and its subject; 2.2 verse-final colon leading into nothing (13:2 ac …) → ;
    **Apply:** `Zech.13.1` la: `Hierosolymītānīs,` → `Hierosolymītānīs`
    **Apply:** `Zech.13.1` la: `mēnstruālēs:` → `mēnstruālēs;`

109. **13:2** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.13.2` la: `amplius:` → `amplius;`

110. **13:3** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.13.3` la: `dīcere:` → `dīcere;`

111. **13:5** (punct) paren flag: the bracketed inquiet set outside the quotation marks with commas (as 1:19)
    **Apply:** `Zech.13.5` la: `sum, (inquiet,) nam` → `sum,” inquiet, “nam`

112. **13:6** (para,punct) paren flags: the bracketed dīcētur eī and inquit ille set outside the quotation marks with commas; 2.7 \p at the change of speaker
    **Apply:** `Zech.13.6` la: `vulnera, (dīcētur eī,) inter` → `vulnera,” dīcētur eī, “inter`
    **Apply:** `Zech.13.6` la: `tuās?”` → `tuās?” \p`
    **Apply:** `Zech.13.6` la: `sunt, (inquit ille,) quibus` → `sunt,” inquit ille, “quibus`

113. **13:7** (punct) 2.4 no comma before et joining the two phrases of excitāre; 2.2 colon joining clauses → ;
    **Apply:** `Zech.13.7` la: `meum, \q2` → `meum \q2`
    **Apply:** `Zech.13.7` la: `Jōva:` → `Jōva;`

114. **13:8** (punct) paren flag: brackets round inquit Jōva → commas; 2.2 colon → ;
    **Apply:** `Zech.13.8` la: `(inquit Jōva,)` → `inquit Jōva,`
    **Apply:** `Zech.13.8` la: `exspīrābunt:` → `exspīrābunt;`

115. **13:9** (punct) 2.2 colons joining clauses → ;
    **Apply:** `Zech.13.9` la: `trājiciam:` → `trājiciam;`
    **Apply:** `Zech.13.9` la: `probātur:` → `probātur;`
    **Apply:** `Zech.13.9` la: `exaudiam:` → `exaudiam;`

116. **14:4** (punct) 2.2 colons joining clauses → ;
    **Apply:** `Zech.14.4` la: `oriente:` → `oriente;`
    **Apply:** `Zech.14.4` la: `vergente:` → `vergente;`

117. **14:5** (punct) paren flag: the bracketed nam aside kept (the sentence could lose it); 2.2 colon joining clauses → ;
    **Apply:** `Zech.14.5` la: `rēgis:` → `rēgis;`

118. **14:8** (punct) 2.2 verse-final colon leading into nothing (14:9 et erit) → ;
    **Apply:** `Zech.14.8` la: `hieme:` → `hieme;`

119. **14:9** (punct) 2.4 (4B) no comma in the short et … et pair sharing erit
    **Apply:** `Zech.14.9` la: `ūnus,` → `ūnus`

120. **14:10** (punct) 2.2 verse-final colon leading into nothing (14:11 eaque) → ;
    **Apply:** `Zech.14.10` la: `torculāria:` → `torculāria;`

121. **14:12** (punct) the colon before the explanation stays; 2.4 (4B) no comma in the et … et pair; verse-final colon leading into nothing (14:13 atque …) → ;
    **Apply:** `Zech.14.12` la: `cavīs,` → `cavīs`
    **Apply:** `Zech.14.12` la: `tābēscent:` → `tābēscent;`

122. **14:14** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.14.14` la: `oppugnent:` → `oppugnent;`

123. **14:16** (punct) 2.4 no comma before -que joining the two supines; 2.2 verse-final colon leading into nothing (14:17 quīque …) → ;
    **Apply:** `Zech.14.16` la: `armipotentem,` → `armipotentem`
    **Apply:** `Zech.14.16` la: `umbrāculōrum:` → `umbrāculōrum;`

124. **14:21** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Zech.14.21` la: `sacræ:` → `sacræ;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

125. **1:12** (para) 2.7 \p at the change of speaker (the angel of Jōva); septuāgintā = Hebrew שִׁבְעִים
    **Apply:** `Zech.1.12` la: `\v 12` → `\p \v 12`

126. **4:5** (para) 2.7 \p at each change of speaker (the angel; then the prophet)
    **Apply:** `Zech.4.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Zech.4.5` la: `sint?”` → `sint?” \p`

127. **4:8** (para) 2.7 \p: a new word of Jōva (the Latin turns; the NRSVue breaks here)
    **Apply:** `Zech.4.8` la: `\v 8` → `\p \v 8`

128. **4:11** (para) 2.7 \p at the change of speaker (the prophet after Jōva's word)
    **Apply:** `Zech.4.11` la: `\v 11` → `\p \v 11`

129. **4:13** (para) 2.7 \p at each change of speaker
    **Apply:** `Zech.4.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Zech.4.13` la: `sint?”` → `sint?” \p`

130. **4:14** (para) 2.7 \p at the change of speaker (the angel)
    **Apply:** `Zech.4.14` la: `\v 14` → `\p \v 14`

131. **5:2** (para) 2.7 \p at the change of speaker; vīgintī, decem = Hebrew עֶשְׂרִים, עֶשֶׂר
    **Apply:** `Zech.5.2` la: `mihi.` → `mihi. \p`

132. **5:6** (para) 2.7 \p at each change of speaker
    **Apply:** `Zech.5.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Zech.5.6` la: `inquam.` → `inquam. \p`

133. **5:10** (para) 2.7 \p at the change of speaker
    **Apply:** `Zech.5.10` la: `\v 10` → `\p \v 10`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-18.

Recommendation: accept all 11: 3:5–6 the sentence ended for a paragraph at 3:6; 8:6 the comma after *illō tempore*; 8:9, 8:14 and 8:20 paragraphs at the new oracles, the speech reopening with “; stanza breaks at 9:11 and 10:6; 11:7 a paragraph and the brackets → commas; 11:9 a new sentence after *inquam*; 14:7 the brackets → commas.

Words checked and kept: *Plōrābimusne* (7:3) and *mihine* (7:5), the enclitic joined, and genitive and plural *domūs* (12:7, 14:2) corrected. 14:12 *iīs in pedēs stantibus* kept: 1738 prints it so (leaf 1064 col. 1). 5:3 *terræ solum* kept: the reader's *sōlum* was taken out of the item, the word being the soil (short o). 1:3's second Apply line made unique (`Jōva: et`). Left open: the quotation phase 2 runs from 2:4 to 2:13 (the NRSVue closes it at 2:5); 14:18, where Castellio follows the Hebrew's negative.

134. **3:5** (punct,para) edge: the NRSVue begins a paragraph at 3:6; Castellio's sentence runs on with the relative quī, so ended here (verse-final comma → .) for the \p at 3:6
    **Apply:** `Zech.3.5` la: `angelō,` → `angelō.`

135. **3:6** (para,punct) edge: \p with the NRSVue (the angel's charge to Joshua), Quī as a connecting relative opening the sentence (see 3:5)
    **Apply:** `Zech.3.6` la: `\v 6 quī` → `\p \v 6 Quī`

136. **5:3** (para,punct) 2.7 \p at the change of speaker; 2.2 colon between parallel clauses → ;
    **Apply:** `Zech.5.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Zech.5.3` la: `absolvētur:` → `absolvētur;`

137. **8:6** (punct,note) edge: illō tempore belongs to the sī clause (Hebrew בַּיָּמִים הָהֵם inside it), so the comma before it goes and the clause closes after it; high: the note's colon announcing nothing → ; (as Hag 2:7); note checked: accurate (LXX μὴ … ; Vulgate numquid … ? both ask), at its word, before the comma
    **Apply:** `Zech.8.6` la: `arduum,` → `arduum`
    **Apply:** `Zech.8.6` la: `erit’:` → `erit’;`

138. **8:9** (para,quote) edge: \p at a new oracle (Sīc dīcit after 8:8's close; the NRSVue breaks here), the speech reopening with “ (the quotation 8:2–17 runs on; 8:8 left open)
    **Apply:** `Zech.8.9` la: `\v 9 Sīc` → `\p \v 9 “Sīc`

139. **8:14** (para,quote,punct) edge: \p at a new oracle (the NRSVue breaks here), the speech reopening with “; high: verse-final colon closing the quemadmodum clause before sīc (8:15) → ,
    **Apply:** `Zech.8.14` la: `\v 14 Etenim` → `\p \v 14 “Etenim`
    **Apply:** `Zech.8.14` la: `continuī:` → `continuī,`

140. **8:20** (para,quote,punct) edge: \p at a new oracle (the NRSVue breaks here), the speech reopening with “; high: no comma before -que joining the subjects; verse-final colon leading into nothing → ;
    **Apply:** `Zech.8.20` la: `\v 20 Sīc` → `\p \v 20 “Sīc`
    **Apply:** `Zech.8.20` la: `populī,` → `populī`
    **Apply:** `Zech.8.20` la: `incolæ:` → `incolæ;`

141. **9:11** (para) edge: a stanza break where the Latin turns to the captives (9:10 ends a sentence) and the NRSVue begins a stanza
    **Apply:** `Zech.9.11` la: `\q1 \v 11` → `\b \q1 \v 11`

142. **10:6** (para,punct) high: 2.2 colon before the quoniam clause → ,; edge: a stanza break (the Latin turns to Judah and Joseph's restoration; the NRSVue begins a stanza)
    **Apply:** `Zech.10.6` la: `\q1 \v 6` → `\b \q1 \v 6`
    **Apply:** `Zech.10.6` la: `eōs:` → `eōs,`

143. **11:7** (para,punct) edge: paren flag, the bracketed relative clause → commas (the brief); \p where the Lord's charge ends and the prophet's own account begins (the NRSVue breaks here)
    **Apply:** `Zech.11.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Zech.11.7` la: `(quōrum` → `quōrum`
    **Apply:** `Zech.11.7` la: `vocābō,)` → `vocābō,`

144. **11:9** (punct) edge: a new sentence after inquam, the speech's first sentence complete; high: colon between the et … et jussive clauses → ,
    **Apply:** `Zech.11.9` la: `inquam: “moritūra` → `inquam. “Moritūra`
    **Apply:** `Zech.11.9` la: `perdātur:` → `perdātur,`

145. **14:7** (punct) edge: paren flag, the bracketed relative clause → commas (the brief); high: colon joining clauses → ;
    **Apply:** `Zech.14.7` la: `(quæ` → `quæ`
    **Apply:** `Zech.14.7` la: `est,)` → `est,`
    **Apply:** `Zech.14.7` la: `nox:` → `nox;`
