# Neh: the final audit's changes

Built by `python -m pipeline audit Neh --proposals` from the readers' verses (`data/review/audit/Neh/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **7:7** (note) note moved before the closing full stop (as Ezra 2:2)
    **Apply:** `Neh.7.7` la: `est.\f` → `est\f`
    **Apply:** `Neh.7.7` la: `Hebraicē.\f*` → `Hebraicē.\f*.`

2. **10:26** (note) note moved before the comma
    **Apply:** `Neh.10.26` la: `Achīās,\f` → `Achīās\f`
    **Apply:** `Neh.10.26` la: `omittit.\f*` → `omittit.\f*,`

3. **12:36** (note) note moved before the comma, at its word (Hebrew מִלֲלַי גִּלֲלַי: note accurate)
    **Apply:** `Neh.12.36` la: `Malalai,\f` → `Malalai\f`
    **Apply:** `Neh.12.36` la: `omittit.\f*` → `omittit.\f*,`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **13:26** (punct,quote) paren flag: *inquiēbam* marked off by commas, the speech broken round it as 13:17 *“Quodnam,” inquam, “facinus…”*
    **Apply:** `Neh.13.26` la: `eō (inquiēbam) offendit` → `eō,” inquiēbam, “offendit`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

5. **1:1** (punct) 2.2 verse-final colon before the main clause (advēnit, 1:2) → ,
    **Apply:** `Neh.1.1` la: `essem:` → `essem,`

6. **1:2** (punct) 2.4 no comma before et joining two subjects of advēnit
    **Apply:** `Neh.1.2` la: `cognātīs,` → `cognātīs`

7. **1:3** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.1.3` la: `respondērunt,` → `respondērunt`

8. **1:5** (punct) 2.4 no comma before -que joining the two objects of ergā
    **Apply:** `Neh.1.5` la: `amantēs,` → `amantēs`

9. **1:6** (punct) 4B no commas in the short et … et pair; none before the prepositional phrase
    **Apply:** `Neh.1.6` la: `attentās,` → `attentās`
    **Apply:** `Neh.1.6` la: `apertōs,` → `apertōs`

10. **1:8** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.1.8` la: `dīcerēs,` → `dīcerēs`

11. **1:9** (punct) 2.3 colon after the etiamsī clause before the main clause → ,
    **Apply:** `Neh.1.9` la: `dispersī:` → `dispersī,`

12. **1:10** (punct) 2.4 no comma before et joining two complements of sunt
    **Apply:** `Neh.1.10` la: `sunt,` → `sunt`

13. **2:1** (punct) 2.3 colon closing the cum clause before the main clause → ,
    **Apply:** `Neh.2.1` la: `trīstis:` → `trīstis,`

14. **2:2** (punct,para) 2.1 the cum clause belongs to the question: ? moves after ægrōtēs (flag); \p at the change of speaker; speech led by inquam (2:3): colon → , (as 4:3)
    **Apply:** `Neh.2.2` la: `trīstī?` → `trīstī,`
    **Apply:** `Neh.2.2` la: `ægrōtēs.` → `ægrōtēs?`
    **Apply:** `Neh.2.2` la: `est.”` → `est.” \p`
    **Apply:** `Neh.2.2` la: `territus:` → `territus,`

15. **2:4** (punct,para) \p at each change of speaker; 2.4 participle phrase marked off
    **Apply:** `Neh.2.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Neh.2.4` la: `petis?”` → `petis?” \p`
    **Apply:** `Neh.2.4` la: `ego` → `ego,`

16. **2:6** (punct,para) \p at each change of speaker; speech led by inquit: colon → comma, ablative absolute marked off; 2.5 capital after ? (et quandō is a second question, flag)
    **Apply:** `Neh.2.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Neh.2.6` la: `rēx` → `rēx,`
    **Apply:** `Neh.2.6` la: `conjuge:` → `conjuge,`
    **Apply:** `Neh.2.6` la: `et quandō reditūrus?”` → `Et quandō reditūrus?” \p`

17. **2:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.2.10` la: `tulērunt,` → `tulērunt`

18. **2:11** (punct) 2.4 postquam clause marked off both sides; colon before the main clause (2:12 surrēxī) → ,
    **Apply:** `Neh.2.11` la: `Ego` → `Ego,`
    **Apply:** `Neh.2.11` la: `fuī:` → `fuī,`

19. **2:12** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Neh.2.12` la: `comitātū:` → `comitātū;`

20. **2:13** (punct) 2.2 colon between main clauses → ;
    **Apply:** `Neh.2.13` la: `pervēnī:` → `pervēnī;`

21. **2:14** (punct) 2.4 no comma before et joining phrases of one verb; colon closing the cum clause before the main clause (2:15) → ,
    **Apply:** `Neh.2.14` la: `fontis,` → `fontis`
    **Apply:** `Neh.2.14` la: `dēesset:` → `dēesset,`

22. **2:15** (punct) 5A no comma after et before the participle phrase
    **Apply:** `Neh.2.15` la: `et,` → `et`

23. **2:16** (punct) colon between main clauses → ;; 4B no commas in the neque … neque list
    **Apply:** `Neh.2.16` la: `agerem:` → `agerem;`
    **Apply:** `Neh.2.16` la: `Jūdæīs,` → `Jūdæīs`
    **Apply:** `Neh.2.16` la: `sacerdōtibus,` → `sacerdōtibus`
    **Apply:** `Neh.2.16` la: `prīmātibus,` → `prīmātibus`
    **Apply:** `Neh.2.16` la: `magistrātibus,` → `magistrātibus`

24. **2:18** (punct) colon closing the cum clause → ,; participle phrase marked off
    **Apply:** `Neh.2.18` la: `dīxisset: illī` → `dīxisset, illī,`

25. **2:19** (punct) colon closing the ubi clause → ,; indirect questions after quærēbant lose their ? (flag)
    **Apply:** `Neh.2.19` la: `Arabs:` → `Arabs,`
    **Apply:** `Neh.2.19` la: `agerēmus?` → `agerēmus,`

26. **2:20** (punct) no comma before the acc. and inf.; apposition marked off; colon → ; (contrast); no commas before aut joining objects of one verb
    **Apply:** `Neh.2.20` la: `respondī, nōs` → `respondī nōs,`
    **Apply:** `Neh.2.20` la: `cultōrēs` → `cultōrēs,`
    **Apply:** `Neh.2.20` la: `adgredī:` → `adgredī;`
    **Apply:** `Neh.2.20` la: `partem,` → `partem`
    **Apply:** `Neh.2.20` la: `jūs,` → `jūs`

27. **3:1** (punct) no comma before -que or between subject and verb; colon between main clauses → ;
    **Apply:** `Neh.3.1` la: `pontifex,` → `pontifex`
    **Apply:** `Neh.3.1` la: `sacerdōtēs,` → `sacerdōtēs`
    **Apply:** `Neh.3.1` la: `exstrūxērunt:` → `exstrūxērunt;`

28. **3:4** (punct) colons between the list's clauses → ; (one pattern for the chapter)
    **Apply:** `Neh.3.4` la: `nepōs: et` → `nepōs; et`
    **Apply:** `Neh.3.4` la: `nepōs: deinde` → `nepōs; deinde`

29. **3:5** (punct) colon before the relative clause → ,
    **Apply:** `Neh.3.5` la: `Thecuānī:` → `Thecuānī,`

30. **3:8** (punct) colon → ;
    **Apply:** `Neh.3.8` la: `fīlius:` → `fīlius;`

31. **3:10** (punct) colon → ;
    **Apply:** `Neh.3.10` la: `ædēs:` → `ædēs;`

32. **3:13** (punct) colon → ;
    **Apply:** `Neh.3.13` la: `posuērunt:` → `posuērunt;`

33. **3:14** (punct) colon inside the relative clause (eāque continues it) → ,
    **Apply:** `Neh.3.14` la: `Bēthaccāremæ:` → `Bēthaccāremæ,`

34. **3:17** (punct) detached apposition præfectus … marked off (as 3:9, 3:12, 3:18)
    **Apply:** `Neh.3.17` la: `Hasabīās` → `Hasabīās,`

35. **3:23** (punct) colon → ;
    **Apply:** `Neh.3.23` la: `suās:` → `suās;`

36. **3:25** (punct) no comma before et joining two nouns of one preposition
    **Apply:** `Neh.3.25` la: `regiōne,` → `regiōne`

37. **3:29** (punct) colon before the relative clause → ,
    **Apply:** `Neh.3.29` la: `domum:` → `domum,`

38. **4:1** (punct) no comma before the acc. and inf.; colon closing the postquam clause → ,
    **Apply:** `Neh.4.1` la: `Sanaballatus,` → `Sanaballatus`
    **Apply:** `Neh.4.1` la: `mūrōs:` → `mūrōs,`

39. **4:7** (punct) no comma before the acc. and inf.; colon closing the postquam clause → ,
    **Apply:** `Neh.4.7` la: `Azōtiī,` → `Azōtiī`
    **Apply:** `Neh.4.7` la: `reficī:` → `reficī,`

40. **4:9** (punct) participle phrase marked off; colon before quamvīs + ablative absolute (4:10) → ,
    **Apply:** `Neh.4.9` la: `nōs` → `nōs,`
    **Apply:** `Neh.4.9` la: `mūnīvimus:` → `mūnīvimus,`

41. **4:10** (punct) no comma before the acc. and inf.; the ablative absolute marked off
    **Apply:** `Neh.4.10` la: `Jūdæīs, sē` → `Jūdæīs sē,`

42. **4:11** (punct) no comma before the object infinitives or before -que joining them
    **Apply:** `Neh.4.11` la: `nostrī,` → `nostrī`
    **Apply:** `Neh.4.11` la: `opprimere,` → `opprimere`

43. **4:12** (punct) colon closing the cum clause before the main clause (4:13 conlocāvī) → ,
    **Apply:** `Neh.4.12` la: `vēnissent:` → `vēnissent,`

44. **4:13** (punct) no comma before et ending a series
    **Apply:** `Neh.4.13` la: `hastīs,` → `hastīs`

45. **4:15** (punct) no comma before the acc. and inf.; colon closing the postquam clause → ,
    **Apply:** `Neh.4.15` la: `nostrīs,` → `nostrīs`
    **Apply:** `Neh.4.15` la: `notam:` → `notam,`

46. **4:19** (punct) no comma before -que, before the acc. and inf., or before et joining two complements
    **Apply:** `Neh.4.19` la: `magistrātūs,` → `magistrātūs`
    **Apply:** `Neh.4.19` la: `vulgus,` → `vulgus`
    **Apply:** `Neh.4.19` la: `opus,` → `opus`

47. **4:20** (punct) colon leading into no explanation → ;
    **Apply:** `Neh.4.20` la: `convenīrent:` → `convenīrent;`

48. **4:22** (punct) colon inside the ut clause (atque ita … essēmus continues it) → ,; verse-final colon before a new sentence → .
    **Apply:** `Neh.4.22` la: `pernoctārent:` → `pernoctārent,`
    **Apply:** `Neh.4.22` la: `essēmus:` → `essēmus.`

49. **4:23** (punct) new sentence: capital; 4B no commas in the nec … nec list
    **Apply:** `Neh.4.23` la: `nec ego,` → `Nec ego`
    **Apply:** `Neh.4.23` la: `famulī,` → `famulī`
    **Apply:** `Neh.4.23` la: `custōdēs,` → `custōdēs`

50. **5:1** (punct) 2.4 no comma before -que joining words
    **Apply:** `Neh.5.1` la: `hominum,` → `hominum`
    **Apply:** `Neh.5.1` la: `uxōrum,` → `uxōrum`

51. **5:2** (punct) 2.2 colon announcing nothing (consequence) → ;
    **Apply:** `Neh.5.2` la: `numerus:` → `numerus;`

52. **5:5** (punct) 2.2/2.3 colon after the cum clause → ,; ; before the cum clause → ,
    **Apply:** `Neh.5.5` la: `nostrī:` → `nostrī,`
    **Apply:** `Neh.5.5` la: `nequīmus;` → `nequīmus,`

53. **5:7** (punct) 2.2 colon after the postquam clause → ,; colon before atque (new action) → ;
    **Apply:** `Neh.5.7` la: `perpendī:` → `perpendī,`
    **Apply:** `Neh.5.7` la: `exigerent:` → `exigerent;`

54. **5:8** (punct) 2.2 colon (contrast) → ;; verse-final colon → , (the cum clause leads into the speech of 9, which has inquam)
    **Apply:** `Neh.5.8` la: `redimēmus:` → `redimēmus;`
    **Apply:** `Neh.5.8` la: `respondērent:` → `respondērent,`

55. **5:10** (punct) 2.2 colons announcing nothing → ; (11 goes on with reddite)
    **Apply:** `Neh.5.10` la: `mūtuāvimus:` → `mūtuāvimus;`
    **Apply:** `Neh.5.10` la: `nōmen:` → `nōmen;`

56. **5:11** (punct) 2.2 colon before tum → ;
    **Apply:** `Neh.5.11` la: `domōs:` → `domōs;`

57. **5:12** (punct) 2.4 no comma before the accusative and infinitive (ita factūrōs)
    **Apply:** `Neh.5.12` la: `coēgī,` → `coēgī`

58. **5:13** (para,punct) 2.7 change of speaker (the assembly) inside the verse; 2.2 colon after inquiunt → ;
    **Apply:** `Neh.5.13` la: `vacuus.”` → `vacuus.” \p`
    **Apply:** `Neh.5.13` la: `inquiunt:` → `inquiunt;`

59. **5:14** (punct) 2.4 no comma inside ab … ad; verse-final colon → , (15 is a cum clause)
    **Apply:** `Neh.5.14` la: `vīcēsimō,` → `vīcēsimō`
    **Apply:** `Neh.5.14` la: `vīximus:` → `vīximus,`

60. **5:15** (punct) 2.3 colon before the ut clause → ,
    **Apply:** `Neh.5.15` la: `exigendō:` → `exigendō,`

61. **5:18** (punct) 2.4 no comma before et joining two subjects; 2.2 colons → ; ; colon before the quandoquidem clause → ,
    **Apply:** `Neh.5.18` la: `ūnus,` → `ūnus`
    **Apply:** `Neh.5.18` la: `avēs:` → `avēs;`
    **Apply:** `Neh.5.18` la: `cōpiam:` → `cōpiam;`
    **Apply:** `Neh.5.18` la: `exigēbam:` → `exigēbam,`

62. **6:2** (punct) 2.4 no comma between two subjects of one verb; none before the infinitive
    **Apply:** `Neh.6.2` la: `Sanaballatus,` → `Sanaballatus`
    **Apply:** `Neh.6.2` la: `animō,` → `animō`

63. **6:3** (punct) 2.4 no comma before the accusative and infinitive, the participle phrase marked off; colon before the nē clause → ,; no comma after nē before the nested sī clause
    **Apply:** `Neh.6.3` la: `significāvī, mē` → `significāvī mē,`
    **Apply:** `Neh.6.3` la: `discēdere: nē,` → `discēdere, nē`

64. **6:4** (punct) 2.2 verse-final colon → , (5 is the main clause)
    **Apply:** `Neh.6.4` la: `respondissem:` → `respondissem,`

65. **6:6** (punct) 2.4 no comma before the accusative and infinitive; 2.3 ; between two dependent accusative-and-infinitive clauses → ,
    **Apply:** `Neh.6.6` la: `dīcit,` → `dīcit`
    **Apply:** `Neh.6.6` la: `cōgitāre;` → `cōgitāre,`

66. **6:7** (punct) 2.2 colon after the cum clause → ,
    **Apply:** `Neh.6.7` la: `audītūrus:` → `audītūrus,`

67. **6:8** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.6.8` la: `respondī,` → `respondī`

68. **6:10** (punct) 2.2 verse-final colon → , (the cum clause runs into 11's respondī; the speech is reported)
    **Apply:** `Neh.6.10` la: `noctū:` → `noctū,`

69. **6:11** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before itaque → ;
    **Apply:** `Neh.6.11` la: `respondī,` → `respondī`
    **Apply:** `Neh.6.11` la: `intrārem:` → `intrārem;`

70. **6:12** (punct) 2.4 no comma before the accusative and infinitive; verse-final colon → , (13 et ideō persuāsum continues the same construction)
    **Apply:** `Neh.6.12` la: `intellēxī,` → `intellēxī`
    **Apply:** `Neh.6.12` la: `dīceret:` → `dīceret,`

71. **6:16** (punct) 2.2 colon after the postquam clause → ,; 2.4 no comma between subject and verb, none before the accusative and infinitive
    **Apply:** `Neh.6.16` la: `incrēbuit:` → `incrēbuit,`
    **Apply:** `Neh.6.16` la: `gentēs, multum` → `gentēs multum`
    **Apply:** `Neh.6.16` la: `intellegentēs,` → `intellegentēs`

72. **6:17** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `Neh.6.17` la: `Tōbīam,` → `Tōbīam`

73. **6:18** (punct) quippe quī + subjunctive takes a comma, not ;; verse-final colon → ; (19 atque goes on, no speech)
    **Apply:** `Neh.6.18` la: `sociātī;` → `sociātī,`
    **Apply:** `Neh.6.18` la: `dūxisset:` → `dūxisset;`

74. **7:1** (punct) 2.2 verse-final colon → , (the ablative absolute runs into 2's præcēpī)
    **Apply:** `Neh.7.1` la: `Lēvītīs:` → `Lēvītīs,`

75. **7:3** (punct) 2.2 colon inside the ut clause (neque … et) → ,; no comma after et before the ablative absolute
    **Apply:** `Neh.7.3` la: `patefierent: et,` → `patefierent, et`

76. **7:4** (punct) 2.2 verse-final colon → , (the cum clause runs into 5's ego … convocāvī)
    **Apply:** `Neh.7.4` la: `cōnstrūctīs:` → `cōnstrūctīs,`

77. **7:56** (punct) 2.2 colon announcing nothing → . (57 opens the next section; as Ezra 2:54)
    **Apply:** `Neh.7.56` la: `Hatīphā:` → `Hatīphā.`

78. **7:57** (para,punct) 2.5 capital after the new full stop in 56; 2.7 new section, Solomon's servants (NRSVue; Ezra 2:55)
    **Apply:** `Neh.7.57` la: `\v 57 tum` → `\p \v 57 Tum`

79. **7:59** (punct) 2.2 the list ends; 60 opens a sentence with Quōrum (as Ezra 2:57)
    **Apply:** `Neh.7.59` la: `prōgnātī,` → `prōgnātī.`

80. **7:60** (para,punct) 2.5 capital after the new full stop in 59; 2.7 the total set off (NRSVue; Ezra 2:58)
    **Apply:** `Neh.7.60` la: `\v 60 quōrum` → `\p \v 60 Quōrum`

81. **7:61** (punct) 2.4 the list in apposition marked off, no comma before et in A, B et C (Ezra 2:59's pattern)
    **Apply:** `Neh.7.61` la: `profectī` → `profectī,`
    **Apply:** `Neh.7.61` la: `Addōn,` → `Addōn`

82. **7:63** (punct) 2.4 no comma between ortī and its phrase (Ezra 2:61); the ablative absolute marked off on both sides (Ezra 2:61)
    **Apply:** `Neh.7.63` la: `ortī,` → `ortī`
    **Apply:** `Neh.7.63` la: `quī` → `quī,`

83. **7:64** (punct) 2.4 participle phrase inside the cum clause closed by a comma (Ezra 2:62); colon after the cum clause → ,
    **Apply:** `Neh.7.64` la: `scrūtātī` → `scrūtātī,`
    **Apply:** `Neh.7.64` la: `invenīrentur:` → `invenīrentur,`

84. **7:67** (punct) 2.3 colon before the relative clause → ,; verse-final colon → ; (68 goes on with the beasts, lowercase)
    **Apply:** `Neh.7.67` la: `septem:` → `septem,`
    **Apply:** `Neh.7.67` la: `quīnque:` → `quīnque;`

85. **7:68** (punct) 2.2/2.4 list items: commas (Ezra 2:66–67's pattern)
    **Apply:** `Neh.7.68` la: `sex:` → `sex,`
    **Apply:** `Neh.7.68` la: `quīnque:` → `quīnque,`

86. **7:69** (punct) 2.2/2.4 list items: commas
    **Apply:** `Neh.7.69` la: `quīnque:` → `quīnque,`

87. **8:2** (punct) 4B tum … tum short members, no comma; nested clause after quī opened by no comma
    **Apply:** `Neh.8.2` la: `virōrum,` → `virōrum`
    **Apply:** `Neh.8.2` la: `quī,` → `quī`

88. **8:6** (punct) 2.2 colon between main clauses, new subject → .; 2.4 ablative absolute marked off
    **Apply:** `Neh.8.6` la: `conlaudāvit: et` → `conlaudāvit. Et`
    **Apply:** `Neh.8.6` la: `populus` → `populus,`

89. **8:8** (punct) 2.2 colon where the sentence runs on into 8:9's main clause → ,
    **Apply:** `Neh.8.8` la: `intellegerētur:` → `intellegerētur,`

90. **8:10** (punct) 2.5 capital at the speech's new sentence; ; before nam (twice); colon between main clauses → .
    **Apply:** `Neh.8.10` la: `“īte,` → `“Īte,`
    **Apply:** `Neh.8.10` la: `est: nam` → `est; nam`
    **Apply:** `Neh.8.10` la: `est: nēve dolēte,` → `est. Nēve dolēte;`

91. **8:12** (punct) no comma before et joining gerunds under one ad; quippe quī + subjunctive takes a comma, not a colon
    **Apply:** `Neh.8.12` la: `epulandum,` → `epulandum`
    **Apply:** `Neh.8.12` la: `impertiendum,` → `impertiendum`
    **Apply:** `Neh.8.12` la: `agitandum:` → `agitandum,`

92. **8:16** (punct) 2.2 colon that leads into nothing → ; (8:17 atque goes on)
    **Apply:** `Neh.8.16` la: `Ephrāimītārum:` → `Ephrāimītārum;`

93. **8:17** (punct) colon before the appositive id quod → ,; then ; before the new main clause; verse-final colon before 8:18's cum clause → ,
    **Apply:** `Neh.8.17` la: `mānsit:` → `mānsit,`
    **Apply:** `Neh.8.17` la: `Isrāēlītæ,` → `Isrāēlītæ;`
    **Apply:** `Neh.8.17` la: `lætitia:` → `lætitia,`

94. **8:18** (punct) 2.2 colon between clauses → ;
    **Apply:** `Neh.8.18` la: `recitārētur:` → `recitārētur;`

95. **9:1** (punct) 2.4 participle phrase marked off; no comma before et joining adjectives/participles
    **Apply:** `Neh.9.1` la: `Isrāēlītæ jejūnī,` → `Isrāēlītæ, jejūnī`
    **Apply:** `Neh.9.1` la: `indūtī,` → `indūtī`

96. **9:2** (punct) colon between main clauses → ;; 4B tum … tum short members
    **Apply:** `Neh.9.2` la: `sēparārunt:` → `sēparārunt;`
    **Apply:** `Neh.9.2` la: `peccāta,` → `peccāta`

97. **9:4** (punct) ablative absolute closed by a comma; no comma between subject and verb; colon that leads into nothing → ; (9:5 dīxēruntque)
    **Apply:** `Neh.9.4` la: `pulpitō` → `pulpitō,`
    **Apply:** `Neh.9.4` la: `Benānis,` → `Benānis`
    **Apply:** `Neh.9.4` la: `invocāvērunt:` → `invocāvērunt;`

98. **9:5** (punct) apposition Deum vestrum marked off; colon between sentences (turn from the people to God) → . and capital
    **Apply:** `Neh.9.5` la: `vestrum` → `vestrum,`
    **Apply:** `Neh.9.5` la: `æternitātem:` → `æternitātem.`
    **Apply:** `Neh.9.5` la: `et tuum,` → `Et tuum,`

99. **9:6** (punct) no comma before et joining objects of condidistī; second colon (between main clauses) → ;
    **Apply:** `Neh.9.6` la: `cælōs,` → `cælōs`
    **Apply:** `Neh.9.6` la: `iīs:` → `iīs;`

100. **9:8** (punct) no comma before et in a series; colon before the relative connective → ;
    **Apply:** `Neh.9.8` la: `Jebūsæam,` → `Jebūsæam`
    **Apply:** `Neh.9.8` la: `datūrum:` → `datūrum;`

101. **9:17** (punct) colon closing the cum clause before its main clause → ,
    **Apply:** `Neh.9.17` la: `creāverint:` → `creāverint,`

102. **9:18** (punct) colon closing the cum clause before the main clause in 9:19 → ,
    **Apply:** `Neh.9.18` la: `commīsissent:` → `commīsissent,`

103. **9:19** (punct) indirect question nested after et: closed by a comma
    **Apply:** `Neh.9.19` la: `viā` → `viā,`

104. **9:22** (punct) no comma before -que joining genitives that share terrās
    **Apply:** `Neh.9.22` la: `rēgis,` → `rēgis`

105. **9:23** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Neh.9.23` la: `nātōs` → `nātōs,`

106. **9:24** (punct) no commas between objects sharing dēdidissēs; colon closing the cum clause before 9:25's main clause → ,
    **Apply:** `Neh.9.24` la: `incolās,` → `incolās`
    **Apply:** `Neh.9.24` la: `rēgēs,` → `rēgēs`
    **Apply:** `Neh.9.24` la: `arbitrium:` → `arbitrium,`

107. **9:25** (punct) no comma before et joining objects of cēpēre or in a series; colon before the relative connective → ;
    **Apply:** `Neh.9.25` la: `urbēs,` → `urbēs`
    **Apply:** `Neh.9.25` la: `olīvēta,` → `olīvēta`
    **Apply:** `Neh.9.25` la: `cōpiā:` → `cōpiā;`

108. **9:27** (punct) colon → ;; ; before the main clause after the cum clause → ,; colon → ,; no comma after et before the nested clause
    **Apply:** `Neh.9.27` la: `dēdidistī:` → `dēdidistī;`
    **Apply:** `Neh.9.27` la: `implōrāssent;` → `implōrāssent,`
    **Apply:** `Neh.9.27` la: `exaudīvistī: et,` → `exaudīvistī, et`

109. **9:28** (punct) participle phrases marked off; colon before the relative connective → ;
    **Apply:** `Neh.9.28` la: `illī` → `illī,`
    **Apply:** `Neh.9.28` la: `trādēbās:` → `trādēbās;`
    **Apply:** `Neh.9.28` la: `tū dē` → `tū, dē`

110. **9:29** (punct) colon before sed → ;
    **Apply:** `Neh.9.29` la: `audiēbant:` → `audiēbant;`

111. **9:30** (punct) no comma before et joining the two participles of one ablative absolute
    **Apply:** `Neh.9.30` la: `cūnctante,` → `cūnctante`

112. **9:31** (punct) ; before quippe giving the reason
    **Apply:** `Neh.9.31` la: `exstīnxeris:` → `exstīnxeris;`

113. **9:33** (punct) colon between contrasting main clauses → ;
    **Apply:** `Neh.9.33` la: `fēcistī:` → `fēcistī;`

114. **9:37** (punct) colon before the relative connective → ;
    **Apply:** `Neh.9.37` la: `imposuistī:` → `imposuistī;`

115. **10:9** (punct) 2.2 verse-final colon inside the list (10 et eōrum frātrēs…) → ,
    **Apply:** `Neh.10.9` la: `Cadmīēl:` → `Cadmīēl,`

116. **10:28** (punct) 2.4 no serial comma before et
    **Apply:** `Neh.10.28` la: `dēditīciī,` → `dēditīciī`

117. **10:29** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.10.29` la: `jūrāruntque,` → `jūrāruntque`

118. **10:31** (punct) 2.4 no comma before aut/atque joining phrases of one verb
    **Apply:** `Neh.10.31` la: `sabbatī,` → `sabbatī`
    **Apply:** `Neh.10.31` la: `septimum,` → `septimum`

119. **10:33** (punct) 2.4 no comma before et joining two objects of ad
    **Apply:** `Neh.10.33` la: `ōrdinārium,` → `ōrdinārium`

120. **10:34** (punct) 2.2 verse-final colon leading into nothing (35 itemque dē…) → ;
    **Apply:** `Neh.10.34` la: `combūrenda:` → `combūrenda;`

121. **10:39** (punct) 2.4 no comma before -que joining objects; 2.2 colon before the contrast (autem) → ;
    **Apply:** `Neh.10.39` la: `frūmentum,` → `frūmentum`
    **Apply:** `Neh.10.39` la: `īnferre:` → `īnferre;`

122. **11:4** (punct) 2.4 participle phrase (… genus referēns) marked off; verse-final colon inside the list (5 et Maaseiās) → ,
    **Apply:** `Neh.11.4` la: `Athaiās` → `Athaiās,`
    **Apply:** `Neh.11.4` la: `referēns:` → `referēns,`

123. **11:11** (punct) 2.4 participle phrase marked off; colon before the title æditimus (apposition, nothing announced) → ,
    **Apply:** `Neh.11.11` la: `Saraiās` → `Saraiās,`
    **Apply:** `Neh.11.11` la: `dūcēns:` → `dūcēns,`

124. **11:12** (punct) 2.3 colon between list items with commas of their own → ;
    **Apply:** `Neh.11.12` la: `duo:` → `duo;`

125. **11:13** (punct) 2.3 colon → ; between list items; comma after Amassais dropped: one pattern in the list (Adaiās Jerōhāmī fīlius, Samaiās Hasūbī fīlius)
    **Apply:** `Neh.11.13` la: `duo:` → `duo;`
    **Apply:** `Neh.11.13` la: `Amassais,` → `Amassais`

126. **11:17** (punct) 2.3 colon between list items with commas of their own → ;
    **Apply:** `Neh.11.17` la: `nepōs:` → `nepōs;`

127. **11:19** (punct) 2.4 no serial comma before et
    **Apply:** `Neh.11.19` la: `Talmōn,` → `Talmōn`

128. **11:20** (punct) 2.4 asyndetic list marked with commas (Hebrew the rest of Israel, the priests, the Levites)
    **Apply:** `Neh.11.20` la: `Isrāēlītæ sacerdōtēs` → `Isrāēlītæ, sacerdōtēs,`

129. **11:21** (punct) 2.4 ablative absolute marked off
    **Apply:** `Neh.11.21` la: `incoluērunt` → `incoluērunt,`

130. **11:27** (punct) colon inside the town list → , (one pattern 25–35)
    **Apply:** `Neh.11.27` la: `colōniās:` → `colōniās,`

131. **11:28** (punct) colon inside the town list → ,
    **Apply:** `Neh.11.28` la: `colōniās:` → `colōniās,`

132. **11:30** (punct) the list's full stops (fragments) → ,; no serial comma before et; colon before the new clause occupāvēruntque → ;
    **Apply:** `Neh.11.30` la: `Adullāmam,` → `Adullāmam`
    **Apply:** `Neh.11.30` la: `pāgōs.` → `pāgōs,`
    **Apply:** `Neh.11.30` la: `agrōs.` → `agrōs,`
    **Apply:** `Neh.11.30` la: `colōniās:` → `colōniās;`

133. **11:31** (punct) colon inside the town list (32 Anāthōtha…) → ,
    **Apply:** `Neh.11.31` la: `colōniās:` → `colōniās,`

134. **11:35** (punct) 2.4 no serial comma before et
    **Apply:** `Neh.11.35` la: `Ōnōnem,` → `Ōnōnem`

135. **12:31** (punct) 2.2 colon that announces nothing → ;
    **Apply:** `Neh.12.31` la: `cōnscendere:` → `cōnscendere;`

136. **12:34** (punct) 2.2/2.3 colon inside the list (12:32–36, one sentence) → ; between list members with commas of their own
    **Apply:** `Neh.12.34` la: `Jēremīā:` → `Jēremīā;`

137. **12:35** (punct) 2.2/2.4 colon → comma closing the relative clause; *ejusque cōnsanguineīs* (12:36) continues Zechariah's item
    **Apply:** `Neh.12.35` la: `dūcēbat:` → `dūcēbat,`

138. **12:38** (para,punct) 2.7 second procession after 12:37's full stop, NRSVue breaks here; 2.2 verse-final colon where the route goes on (12:39 *et ā portā…*) → comma
    **Apply:** `Neh.12.38` la: `\v 38` → `\p \v 38`
    **Apply:** `Neh.12.38` la: `mūrum:` → `mūrum,`

139. **12:43** (punct) 2.2 colon that announces nothing → ;
    **Apply:** `Neh.12.43` la: `cōnsecūtī:` → `cōnsecūtī;`

140. **12:44** (punct) 2.4 no comma before *et* ending a series; no comma before the accusative and infinitive
    **Apply:** `Neh.12.44` la: `prīmitiās,` → `prīmitiās`
    **Apply:** `Neh.12.44` la: `Jūdæī,` → `Jūdæī`

141. **12:46** (punct) 2.4 no comma before -que joining subjects that share *fuerant īnstitūta*
    **Apply:** `Neh.12.46` la: `magistrī,` → `magistrī`

142. **13:1** (punct) 2.2/2.4 colon after the *cum* clause → comma; verse-final colon before the dependent *quoniam* clause (13:2) → comma
    **Apply:** `Neh.13.1` la: `recitārētur:` → `recitārētur,`
    **Apply:** `Neh.13.1` la: `cīvitātem:` → `cīvitātem,`

143. **13:2** (punct) 2.3 colon before the dependent *quamquam* clause → comma
    **Apply:** `Neh.13.2` la: `imprecārētur:` → `imprecārētur,`

144. **13:7** (punct) 2.3 verse-final ; between the subordinate clauses and the main verb *improbāvī* (13:8) → comma
    **Apply:** `Neh.13.7` la: `fēcisset;` → `fēcisset,`

145. **13:10** (punct) 2.4 no comma before the accusative and infinitive; verse-final colon before the main clause *eōs … convocāvī* (13:11) → comma
    **Apply:** `Neh.13.10` la: `cognōvissem,` → `cognōvissem`
    **Apply:** `Neh.13.10` la: `diffūgisse:` → `diffūgisse,`

146. **13:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.13.11` la: `dīcerem,` → `dīcerem`

147. **13:12** (punct) 2.4 no comma before -que (as 13:5 *vīnī oleīque*); verse-final colon before the relative *quem* (13:13) → comma
    **Apply:** `Neh.13.12` la: `vīnī,` → `vīnī`
    **Apply:** `Neh.13.12` la: `adferrent:` → `adferrent,`

148. **13:13** (punct) 2.2 colon that announces nothing → ;; colon before the relative *quī* → comma
    **Apply:** `Neh.13.13` la: `commīsī:` → `commīsī;`
    **Apply:** `Neh.13.13` la: `attribuī:` → `attribuī,`

149. **13:15** (punct) 2.4 no comma before the accusative and infinitive; colon after the *cum* clause → comma
    **Apply:** `Neh.13.15` la: `vīdissem,` → `vīdissem`
    **Apply:** `Neh.13.15` la: `importārī:` → `importārī,`

150. **13:16** (punct) 2.4 no comma before *et* joining two objects; verse-final colon before the main clause *objūrgāvī* (13:17) → comma
    **Apply:** `Neh.13.16` la: `piscēs,` → `piscēs`
    **Apply:** `Neh.13.16` la: `vēnderent:` → `vēnderent,`

151. **13:20** (punct) 2.2 verse-final colon before the main clause *eōs admonuī* (13:21) → comma
    **Apply:** `Neh.13.20` la: `pernoctāssent:` → `pernoctāssent,`

152. **13:23** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Neh.13.23` la: `vidēns,` → `vidēns`

153. **13:24** (punct) 2.4 participle phrase marked off; verse-final colon before the main clause *verberāvī* (13:25) → comma
    **Apply:** `Neh.13.24` la: `nātōs` → `nātōs,`
    **Apply:** `Neh.13.24` la: `ūtī:` → `ūtī,`

154. **13:25** (punct) 2.4 no comma before the oath's accusative and infinitive (the long *neque … neque* members keep theirs)
    **Apply:** `Neh.13.25` la: `coēgī,` → `coēgī`

155. **13:31** (punct) 2.4 no comma before -que joining phrases that share *cāvī*
    **Apply:** `Neh.13.31` la: `lignīs,` → `lignīs`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

156. **4:3** (para) \p at the change of speaker
    **Apply:** `Neh.4.3` la: `\v 3` → `\p \v 3`

157. **7:43** (para) 2.7 new section of the list, the Levites (NRSVue; Ezra 2:40)
    **Apply:** `Neh.7.43` la: `\v 43` → `\p \v 43`

158. **7:46** (para) 2.7 new section, the temple servants (NRSVue; Ezra 2:43)
    **Apply:** `Neh.7.46` la: `\v 46` → `\p \v 46`

159. **12:8** (para) 2.7 the Latin turns from the priests to the Levites after 12:7's full stop; NRSVue breaks here
    **Apply:** `Neh.12.8` la: `\v 8` → `\p \v 8`

160. **12:12** (para) 2.7 a new list (Joiakim's generation) after 12:11's full stop; NRSVue breaks here
    **Apply:** `Neh.12.12` la: `\v 12` → `\p \v 12`

161. **13:28** (para) 2.7 narrative after the speech turns to a new case; NRSVue breaks here
    **Apply:** `Neh.13.28` la: `\v 28` → `\p \v 28`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

*Recommendation (Claude, 2026-12-15):* accept all 39 (items 162–200). Each follows a call accepted in the earlier books: paragraphs where the NRSVue breaks (the gates of chapter 3, the list of 11, the scenes of 1, 2, 4, 12 and 13); prayers and speeches quoted and set off (4:4–5, 9:9, 9:38); brackets turned into commas where they hold a clause the sentence could lose (6:1, 9:26) and kept where commas would pile up or they hold a whole sentence (8:5, 8:9, 9:10, 11:3, 12:29); commas in lists of nouns with no *et* (4:14, 8:13, 13:5), where 1738 prints none and the list reads as one group without them. 7:73 gets its paragraph at the verse's start, as Ezra 2:70; 8:1 keeps its `\p` although Castellio's sentence begins at 7:73 *Jamque* (a reader proposed moving it there, withdrawn: every chapter must open with a paragraph mark, and the KJV's chapter break falls inside the sentence). Kept as printed and left: 7:19 2,607 (Castellio's, documented); the name pairs *Bennoi* (7:15) / *Bennūis* (3:24, 10:9, 12:8), *Bēsai* for Bezai and Besai (7:23, 7:52), *Semaiās* / *Semeiā* (12), *Sellumus* / *Sellum* (3:12, 3:15), and 11:8 *Gabbaisallais* (documented). No paragraph at 13:26: a reader asked, but wrote no row; left as it stands.

162. **1:11** (punct,para) colon before et → ; (high); edge: inline \p before Eram (NRSVue sets the cupbearer line apart; Hebrew פ after it)
    **Apply:** `Neh.1.11` la: `precibus:` → `precibus;`
    **Apply:** `Neh.1.11` la: `conciliēs.”` → `conciliēs.” \p`

163. **2:8** (punct,para) detached apposition marked off (high); edge: sentence ended at dedit so 2:9 can begin the NRSVue's paragraph
    **Apply:** `Neh.2.8` la: `Āsāphum` → `Āsāphum,`
    **Apply:** `Neh.2.8` la: `dedit,` → `dedit.`

164. **2:9** (punct,para) edge with 2:8: NRSVue paragraph at 9, the journey; capital Et; participle phrase marked off
    **Apply:** `Neh.2.9` la: `\v 9 et ego` → `\p \v 9 Et ego,`

165. **2:17** (punct,para) no comma before the accusative and infinitive (high); edge: \p, the NRSVue's new section (the call to build)
    **Apply:** `Neh.2.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Neh.2.17` la: `dēmōnstrāvī,` → `dēmōnstrāvī`

166. **3:3** (para) \p at the Fish Gate, the NRSVue's paragraph; the list breaks at each gate
    **Apply:** `Neh.3.3` la: `\v 3` → `\p \v 3`

167. **3:6** (punct,para) colon → ; (high); edge: \p at the Old Gate, the NRSVue's paragraph
    **Apply:** `Neh.3.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Neh.3.6` la: `fīlius:` → `fīlius;`

168. **3:15** (punct,para) colons → ; (high); edge: \p at the Fountain Gate, the NRSVue's paragraph
    **Apply:** `Neh.3.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Neh.3.15` la: `operuit:` → `operuit;`
    **Apply:** `Neh.3.15` la: `fīxit:` → `fīxit;`

169. **3:20** (para) \p merged: no turn in the Latin, none in the NRSVue (BSB's break)
    **Apply:** `Neh.3.20` la: `\p \v 20` → `\v 20`

170. **3:28** (para) \p at the Horse Gate, the NRSVue's paragraph
    **Apply:** `Neh.3.28` la: `\v 28` → `\p \v 28`

171. **4:2** (punct) brackets round the inquit phrase → quotation closed and reopened (flag paren); new sentence after inquiēbat; the three ut clauses one question (they depend on permittētur), ? only at its end (flags after ?)
    **Apply:** `Neh.4.2` la: `Jūdæī? (inquiēbat` → `Jūdæī?” inquiēbat`
    **Apply:** `Neh.4.2` la: `Samarītānōs,) idne` → `Samarītānōs. “Idne`
    **Apply:** `Neh.4.2` la: `sacrificent?` → `sacrificent,`
    **Apply:** `Neh.4.2` la: `perficiant?` → `perficiant,`

172. **4:4** (quote,para) Nehemiah's prayer 4:4–5 quoted as the NRSVue sets it; \p at the change of speaker
    **Apply:** `Neh.4.4` la: `\v 4 Exaudī,` → `\p \v 4 “Exaudī,`

173. **4:5** (quote) closes the prayer's quotation (with 4:4)
    **Apply:** `Neh.4.5` la: `indignentur.` → `indignentur.”`

174. **4:6** (punct,para) ; before the following postquam clause → , (high); edge: \p, the NRSVue's paragraph at 6
    **Apply:** `Neh.4.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Neh.4.6` la: `habēret;` → `habēret,`

175. **4:14** (punct) comma between cognātīs and līberīs (asyndetic series; Hebrew brothers, sons, daughters, wives, houses; 1738 leaf 542 col 1 l. 96–97 prints none)
    **Apply:** `Neh.4.14` la: `cognātīs` → `cognātīs,`

176. **4:21** (para) \p, the NRSVue's paragraph at 21 (the summary of the watch)
    **Apply:** `Neh.4.21` la: `\v 21` → `\p \v 21`

177. **6:1** (punct) 2.4 no comma before the accusative and infinitive (high); edge: brackets round the quamquam clause → commas, the ; before it → , (the postquam clause runs into 2's mīsērunt); the et-list of names keeps its commas (apposition Arabī)
    **Apply:** `Neh.6.1` la: `hostibus,` → `hostibus`
    **Apply:** `Neh.6.1` la: `restāret; (quamquam` → `restāret, quamquam`
    **Apply:** `Neh.6.1` la: `portīs:)` → `portīs,`

178. **7:73** (para,punct) verse-final colon → , (high: the cum clause runs into 8:1 convēnit); edge: \p, the settlement set off (NRSVue; Ezra 2:70); (Claude) no inline \p before Jamque: a chapter must open with a paragraph mark (publish.parse), so 8:1 keeps its \p
    **Apply:** `Neh.7.73` la: `\v 73` → `\p \v 73`
    **Apply:** `Neh.7.73` la: `oppidīs:` → `oppidīs,`

179. **8:5** (punct) paren flag: brackets kept (an aside with its own ablative absolute; commas would pile), comma moved after the bracket as 2 Chr 10:1; ablative absolute in the aside closed by a comma
    **Apply:** `Neh.8.5` la: `librō,` → `librō`
    **Apply:** `Neh.8.5` la: `aperiente` → `aperiente,`
    **Apply:** `Neh.8.5` la: `populus)` → `populus),`

180. **8:9** (punct) colon → ; (consequence); no comma before aut joining infinitives; speech's sentence closed and the bracketed aside (paren flag; kept, it holds a whole sentence with an ablative absolute) made a sentence, so 8:10 opens a new one
    **Apply:** `Neh.8.9` la: `est:` → `est;`
    **Apply:** `Neh.8.9` la: `lūgēre,` → `lūgēre`
    **Apply:** `Neh.8.9` la: `plōrāre,” (plōrābat` → `plōrāre.” (Plōrābat`
    **Apply:** `Neh.8.9` la: `sermōne,)` → `sermōne.)`

181. **8:13** (punct) 2.4 series A, B et C: the Hebrew has three groups (heads of ancestral houses, the priests and the Levites); without the comma it reads 'the leading priests'
    **Apply:** `Neh.8.13` la: `prīmāriī` → `prīmāriī,`

182. **9:9** (para,quote,punct) 2.7 paragraph where the NRSVue breaks (the prayer turns to Egypt), quote reopened (9:8 left open); colon → ; before 9:10 et
    **Apply:** `Neh.9.9` la: `\v 9 Etenim` → `\p \v 9 “Etenim`
    **Apply:** `Neh.9.9` la: `exaudīvistī:` → `exaudīvistī;`

183. **9:10** (punct) no comma after et before the ablative absolute, none before et joining its phrases; paren flag: brackets kept (they hold a whole enim clause), no comma before acc.+inf., comma moved after the bracket; colon → ;
    **Apply:** `Neh.9.10` la: `et,` → `et`
    **Apply:** `Neh.9.10` la: `Pharaōniōs,` → `Pharaōniōs`
    **Apply:** `Neh.9.10` la: `populum,` → `populum`
    **Apply:** `Neh.9.10` la: `portentīs,` → `portentīs`
    **Apply:** `Neh.9.10` la: `enim,` → `enim`
    **Apply:** `Neh.9.10` la: `premī,)` → `premī),`
    **Apply:** `Neh.9.10` la: `comparāstī:` → `comparāstī;`

184. **9:26** (punct) paren flag: brackets round the relative → commas (edge); nested ut clause after the relative closed by a comma
    **Apply:** `Neh.9.26` la: `(ā quibus,` → `ā quibus`
    **Apply:** `Neh.9.26` la: `admonēbantur,)` → `admonēbantur,`

185. **9:38** (para,quote) 2.7 paragraph where the NRSVue breaks (v. 38 = Hebrew 10:1, the covenant); Castellio keeps it in the first-person prayer, so the quote reopens (9:37 left open)
    **Apply:** `Neh.9.38` la: `\v 38 Et` → `\p \v 38 “Et`

186. **10:36** (punct) 2.2 colon → ; (the herds' firstlings a further item, as the Hebrew's וְאֶת; edge: could be read as explaining pecorum)
    **Apply:** `Neh.10.36` la: `præscrīptum:` → `præscrīptum;`

187. **10:37** (punct) 4B no commas in the short et … et list (high); colon before terræque → ; (high); verse-final colon → . since 38 Pontifex autem … decimāret begins as 37 Item ut does (edge)
    **Apply:** `Neh.10.37` la: `prīmitiās,` → `prīmitiās`
    **Apply:** `Neh.10.37` la: `exceptītia,` → `exceptītia`
    **Apply:** `Neh.10.37` la: `adferrēmus:` → `adferrēmus;`
    **Apply:** `Neh.10.37` la: `decimārent:` → `decimārent.`

188. **11:1** (punct) 2.3 colon before the second subjunctive clause, parallel to quī … incolerent and dependent on sortīta est → , (edge: could be read as an independent jussive, then ;)
    **Apply:** `Neh.11.1` la: `incolerent:` → `incolerent,`

189. **11:3** (para,punct) paragraph: the list begins (NRSVue breaks here); brackets kept round the nam aside, commas inside/outside them dropped, no serial comma before et; the verse closed with . since 4 resumes with a capital (Hierosolymīs, inquam)
    **Apply:** `Neh.11.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Neh.11.3` la: `cōnsēdērunt,` → `cōnsēdērunt`
    **Apply:** `Neh.11.3` la: `dēditīciī,` → `dēditīciī`
    **Apply:** `Neh.11.3` la: `ortī,)` → `ortī).`

190. **11:7** (para,punct) paragraph at the Benjaminites (NRSVue; the groups as 10 priests) (edge); verse-final colon inside the list (8 et post eum…) → , (high)
    **Apply:** `Neh.11.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Neh.11.7` la: `fīliī:` → `fīliī,`

191. **11:15** (para) paragraph at the Levites (NRSVue; parallel to 10 Ex sacerdōtibus)
    **Apply:** `Neh.11.15` la: `\v 15` → `\p \v 15`

192. **11:25** (para,punct) paragraph: the villages (NRSVue heading here) (edge); 2.2 colon before the list instead of the comma between subject and object (edge); no comma before -que; colon inside the list → , (Ezra's list pattern)
    **Apply:** `Neh.11.25` la: `\v 25` → `\p \v 25`
    **Apply:** `Neh.11.25` la: `ortī,` → `ortī:`
    **Apply:** `Neh.11.25` la: `Dībōnem,` → `Dībōnem`
    **Apply:** `Neh.11.25` la: `colōniās:` → `colōniās,`
    **Apply:** `Neh.11.25` la: `pāgōs:` → `pāgōs,`

193. **12:23** (punct) 2.3 colon before the relative *quōrum* (12:24) → comma; edge: connecting relative, Castellio's sentence runs 12:22–25
    **Apply:** `Neh.12.23` la: `fīliī:` → `fīliī,`

194. **12:29** (punct) 2.4 no comma before -que joining words that share *agrīs*; paren flag: brackets kept round the *nam* aside (commas would pile up in the long ablative absolute 12:28–29), its comma moved outside to close the absolute before 12:30
    **Apply:** `Neh.12.29` la: `agrīs, Azmavethānīsque,` → `agrīs Azmavethānīsque`
    **Apply:** `Neh.12.29` la: `cantōrēs,)` → `cantōrēs),`

195. **12:40** (para) 2.7 NRSVue breaks at 40 (both choirs stand in the temple); edge: the Latin's *Ita* sums up the procession
    **Apply:** `Neh.12.40` la: `\v 40` → `\p \v 40`

196. **13:5** (punct) 2.4 comma before the relative *quæ* (high); edge: comma *Lēvītīs, cantōribus* (Hebrew three groups: Levites, singers, gatekeepers; without it *Lēvītīs cantōribus* may read 'Levite singers')
    **Apply:** `Neh.13.5` la: `Lēvītīs` → `Lēvītīs,`
    **Apply:** `Neh.13.5` la: `ea` → `ea,`

197. **13:19** (para,punct) 2.2 colon after the *cum prīmum* clause → comma, colon before the next main clause → ; (high); edge: \p, NRSVue breaks here, the narrative turns from the speech to the action
    **Apply:** `Neh.13.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Neh.13.19` la: `sunt:` → `sunt,`
    **Apply:** `Neh.13.19` la: `aperīrī:` → `aperīrī;`

198. **13:21** (punct) colon before the reported threat (accusative and infinitive still governed by *admonuī*) → comma; edge: could be ;
    **Apply:** `Neh.13.21` la: `pernoctārent:` → `pernoctārent,`

199. **13:27** (punct) after-? flag: the *ut* clause depends on *obtemperābimus* (one question, Hebrew one question) → first ? to comma; edge: Castellio's double ? may be rhetorical
    **Apply:** `Neh.13.27` la: `obtemperābimus?` → `obtemperābimus,`

200. **13:30** (para) 2.7 NRSVue breaks at 30 (closing summary after the prayer 13:29); edge
    **Apply:** `Neh.13.30` la: `\v 30` → `\p \v 30`
