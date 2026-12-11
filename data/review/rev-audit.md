# Rev: the final audit's changes

Built by `python -m pipeline audit Rev --proposals` from the readers' verses (`data/review/audit/Rev/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **18:13** (form,punct) Gaffiot cinnamōmum (as Exod 30:23, Prov 7:17); no commas inside the et … et … lists (1573 has mostly none), the Greek's group commas kept
    **Apply:** `Rev.18.13` la: `cinamōmum,` → `cinnamōmum`
    **Apply:** `Rev.18.13` la: `odōrēs,` → `odōrēs`
    **Apply:** `Rev.18.13` la: `unguentum,` → `unguentum`
    **Apply:** `Rev.18.13` la: `tūs,` → `tūs`
    **Apply:** `Rev.18.13` la: `vīnum,` → `vīnum`
    **Apply:** `Rev.18.13` la: `oleum,` → `oleum`
    **Apply:** `Rev.18.13` la: `similam,` → `similam`
    **Apply:** `Rev.18.13` la: `trīticum,` → `trīticum`
    **Apply:** `Rev.18.13` la: `jūmenta,` → `jūmenta`
    **Apply:** `Rev.18.13` la: `equōrum,` → `equōrum`
    **Apply:** `Rev.18.13` la: `rhēdārum,` → `rhēdārum`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **8:7** (para,punct,note) first trumpet, NRSVue breaks; colon → ;; note moved before its comma
    **Apply:** `Rev.8.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Rev.8.7` la: `sanguinī:` → `sanguinī;`
    **Apply:** `Rev.8.7` la: `dējectīs,\f` → `dējectīs\f`
    **Apply:** `Rev.8.7` la: `est’.\f*` → `est’.\f*,`

3. **9:13** (note) TR-only τεσσάρων (SBLGNT omits; NRSVue footnote) bracketed, decision 52
    **Apply:** `Rev.9.13` la: `quattuor` → `[quattuor]`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **1:2** (punct) no comma before et joining two objects of testātus est
    **Apply:** `Rev.1.2` la: `sermōnem,` → `sermōnem`

5. **1:4** (punct) one greeting list (ab eō … et ā septem spīritibus … et ā Jēsū): inner and verse-final colons → ,
    **Apply:** `Rev.1.4` la: `est:` → `est,`
    **Apply:** `Rev.1.4` la: `solium:` → `solium,`

6. **1:5** (punct) continues 1:4's list, cannot begin a sentence: Et → et
    **Apply:** `Rev.1.5` la: `Et` → `et`

7. **1:9** (punct) no comma in et … et list, nor before -que joining phrases (inque, propterque)
    **Apply:** `Rev.1.9` la: `vester,` → `vester`
    **Apply:** `Rev.1.9` la: `calamitāte,` → `calamitāte`
    **Apply:** `Rev.1.9` la: `sermōnem,` → `sermōnem`

8. **1:11** (punct) et … et list of cities: no commas
    **Apply:** `Rev.1.11` la: `Ephesum,` → `Ephesum`
    **Apply:** `Rev.1.11` la: `Smyrnam,` → `Smyrnam`
    **Apply:** `Rev.1.11` la: `Pergamum,` → `Pergamum`
    **Apply:** `Rev.1.11` la: `Thyatīra,` → `Thyatīra`
    **Apply:** `Rev.1.11` la: `Sardēs,` → `Sardēs`
    **Apply:** `Rev.1.11` la: `Philadelphīam,` → `Philadelphīam`

9. **1:14** (punct) colon (no list/speech) → ; verse-final colon → . (1:15 Pedēs begins a sentence)
    **Apply:** `Rev.1.14` la: `nix:` → `nix;`
    **Apply:** `Rev.1.14` la: `flamma:` → `flamma.`

10. **1:17** (punct) ablative absolute marked off; verse-final colon → . (1:18 Et fuī begins a sentence)
    **Apply:** `Rev.1.17` la: `ille` → `ille,`
    **Apply:** `Rev.1.17` la: `impositā` → `impositā,`
    **Apply:** `Rev.1.17` la: `vīvō:` → `vīvō.`

11. **1:18** (punct) colon after the bracketed Ita est (TR ἀμήν) → . and capital, so the text reads whole with or without the bracket
    **Apply:** `Rev.1.18` la: `est:] et` → `est.] Et`

12. **1:20** (punct) no comma between subject and verb (stēllæ angelī sunt); both halves explain hoc: . → ;
    **Apply:** `Rev.1.20` la: `stēllæ,` → `stēllæ`
    **Apply:** `Rev.1.20` la: `ecclēsiārum. Septem` → `ecclēsiārum; septem`

13. **2:2** (punct) no comma before et joining nouns; colon inside the ut-clauses (nequeās … et explōrāverīs) → ,
    **Apply:** `Rev.2.2` la: `labōrem,` → `labōrem`
    **Apply:** `Rev.2.2` la: `nequeās:` → `nequeās,`

14. **2:7** (punct) colon → . and capital (new sentence; as 2:11)
    **Apply:** `Rev.2.7` la: `ecclēsiīs: victōrī` → `ecclēsiīs. Victōrī`

15. **2:10** (punct) colon (consequence) → ;
    **Apply:** `Rev.2.10` la: `explōrēminī:` → `explōrēminī;`

16. **2:13** (punct) colon (no speech, list or explanation) → ;
    **Apply:** `Rev.2.13` la: `est:` → `est;`

17. **2:16** (punct) colon → ;
    **Apply:** `Rev.2.16` la: `tē:` → `tē;`

18. **2:17** (punct) first colon → . and capital (as 2:11); second colon → ;
    **Apply:** `Rev.2.17` la: `ecclēsiīs: victōrī` → `ecclēsiīs. Victōrī`
    **Apply:** `Rev.2.17` la: `vēscī:` → `vēscī;`

19. **2:19** (punct) et … et list: no commas inside it
    **Apply:** `Rev.2.19` la: `cāritātem,` → `cāritātem`
    **Apply:** `Rev.2.19` la: `administrātiōnem,` → `administrātiōnem`
    **Apply:** `Rev.2.19` la: `fidem,` → `fidem`

20. **2:20** (punct) no comma before an infinitive, before -que, or in the et … et list
    **Apply:** `Rev.2.20` la: `sinis,` → `sinis`
    **Apply:** `Rev.2.20` la: `dēcipī,` → `dēcipī`
    **Apply:** `Rev.2.20` la: `scortārī,` → `scortārī`

21. **2:22** (punct) no comma before et joining two objects of prōsternam
    **Apply:** `Rev.2.22` la: `lectum,` → `lectum`

22. **2:23** (punct) no comma before an accusative and infinitive
    **Apply:** `Rev.2.23` la: `ecclēsiæ,` → `ecclēsiæ`

23. **2:24** (punct) verse-final colon → . (2:25 Ac quod habētis begins a sentence)
    **Apply:** `Rev.2.24` la: `onus:` → `onus.`

24. **2:27** (punct) verse-final colon → . (2:28 Eīque … begins a sentence)
    **Apply:** `Rev.2.27` la: `accēpī:` → `accēpī.`

25. **3:1** (punct) relative clause marked off (as 2:1, 2:12); no comma before et joining objects; cum-clause marked off both sides
    **Apply:** `Rev.3.1` la: `dīcit` → `dīcit,`
    **Apply:** `Rev.3.1` la: `spīritūs,` → `spīritūs`
    **Apply:** `Rev.3.1` la: `quī cum` → `quī, cum`

26. **3:4** (punct) colon → ;
    **Apply:** `Rev.3.4` la: `contāminārunt:` → `contāminārunt;`

27. **3:5** (punct) colon → ; no comma before -que joining phrases, nor between object and verb
    **Apply:** `Rev.3.5` la: `dēlēbō:` → `dēlēbō;`
    **Apply:** `Rev.3.5` la: `Patre,` → `Patre`
    **Apply:** `Rev.3.5` la: `angelīs,` → `angelīs`

28. **3:8** (punct) colon before the quoniam-clause → ,
    **Apply:** `Rev.3.8` la: `queat:` → `queat,`

29. **3:9** (punct) colon → ;
    **Apply:** `Rev.3.9` la: `mentiuntur:` → `mentiuntur;`

30. **3:10** (punct) colon after the quoniam-clause → ,
    **Apply:** `Rev.3.10` la: `cōnservāstī:` → `cōnservāstī,`

31. **3:11** (punct) colon → ;
    **Apply:** `Rev.3.11` la: `sum:` → `sum;`

32. **3:12** (punct) colon → ;
    **Apply:** `Rev.3.12` la: `exībit:` → `exībit;`

33. **3:14** (punct) . → : before the speech (Novī …), as in every other letter
    **Apply:** `Rev.3.14` la: `caput.` → `caput:`

34. **3:15** (punct) no comma in neque … neque, aut … aut
    **Apply:** `Rev.3.15` la: `sīs,` → `sīs`
    **Apply:** `Rev.3.15` la: `essēs,` → `essēs`

35. **3:16** (punct) no comma in neque … neque; verse-final colon → . (3:17 Quoniam begins a sentence)
    **Apply:** `Rev.3.16` la: `frīgidus,` → `frīgidus`
    **Apply:** `Rev.3.16` la: `meō:` → `meō.`

36. **3:17** (punct) the quoniam-clause's main verb is 3:18 suādeō (Greek ὅτι … συμβουλεύω): colon → , and verse-final . → ,; no comma before infinitives or in the et … et list
    **Apply:** `Rev.3.17` la: `dīcis,` → `dīcis`
    **Apply:** `Rev.3.17` la: `indigēre:` → `indigēre,`
    **Apply:** `Rev.3.17` la: `scīs,` → `scīs`
    **Apply:** `Rev.3.17` la: `ærumnōsum,` → `ærumnōsum`
    **Apply:** `Rev.3.17` la: `miserum,` → `miserum`
    **Apply:** `Rev.3.17` la: `pauperem,` → `pauperem`
    **Apply:** `Rev.3.17` la: `cæcum,` → `cæcum`
    **Apply:** `Rev.3.17` la: `nūdum.` → `nūdum,`

37. **3:18** (punct) continues 3:17: Suādeō → suādeō; colon → ; (third item of the list)
    **Apply:** `Rev.3.18` la: `Suādeō` → `suādeō`
    **Apply:** `Rev.3.18` la: `obscēnitās:` → `obscēnitās;`

38. **3:20** (punct) ablative absolute marked off
    **Apply:** `Rev.3.20` la: `quis` → `quis,`
    **Apply:** `Rev.3.20` la: `meā` → `meā,`

39. **4:2** (punct) participle phrase marked off both sides
    **Apply:** `Rev.4.2` la: `ego` → `ego,`

40. **4:3** (punct) no comma before et joining words; verse-final colon → . (4:4 Idemque begins a sentence)
    **Apply:** `Rev.4.3` la: `gemmæ,` → `gemmæ`
    **Apply:** `Rev.4.3` la: `referēns:` → `referēns.`

41. **4:5** (punct) et … et list of subjects: no commas inside it
    **Apply:** `Rev.4.5` la: `fulgura,` → `fulgura`
    **Apply:** `Rev.4.5` la: `tonitrua,` → `tonitrua`
    **Apply:** `Rev.4.5` la: `fragōrēs,` → `fragōrēs`

42. **4:6** (punct) colon → ; no comma before -que joining phrases, nor between them and their subject
    **Apply:** `Rev.4.6` la: `simile:` → `simile;`
    **Apply:** `Rev.4.6` la: `soliī,` → `soliī`
    **Apply:** `Rev.4.6` la: `solium,` → `solium`

43. **4:7** (punct) colons between parallel clauses → ;
    **Apply:** `Rev.4.7` la: `simile: alterum` → `simile; alterum`
    **Apply:** `Rev.4.7` la: `simile: tertium` → `simile; tertium`
    **Apply:** `Rev.4.7` la: `hominis:` → `hominis;`

44. **4:9** (punct) et … et list: no commas; the cum-clause's main verb is 4:10 prōcumbunt: verse-final colon → ,
    **Apply:** `Rev.4.9` la: `glōriam,` → `glōriam`
    **Apply:** `Rev.4.9` la: `honōrem,` → `honōrem`
    **Apply:** `Rev.4.9` la: `sæcula:` → `sæcula,`

45. **4:10** (punct) continues 4:9's cum-clause: Prōcumbunt → prōcumbunt
    **Apply:** `Rev.4.10` la: `Prōcumbunt` → `prōcumbunt`

46. **4:11** (punct) et … et lists: no commas
    **Apply:** `Rev.4.11` la: `glōriam,` → `glōriam`
    **Apply:** `Rev.4.11` la: `honōrem,` → `honōrem`
    **Apply:** `Rev.4.11` la: `sunt,` → `sunt`

47. **5:8** (punct) no comma before et/-que joining words that share a verb
    **Apply:** `Rev.5.8` la: `animālia,` → `animālia`
    **Apply:** `Rev.5.8` la: `citharās,` → `citharās`

48. **5:12** (punct) no comma in an et … et list
    **Apply:** `Rev.5.12` la: `accipiat,` → `accipiat`
    **Apply:** `Rev.5.12` la: `dīvitiās,` → `dīvitiās`
    **Apply:** `Rev.5.12` la: `sapientiam,` → `sapientiam`
    **Apply:** `Rev.5.12` la: `honōrem,` → `honōrem`
    **Apply:** `Rev.5.12` la: `glōriam,` → `glōriam`

49. **5:13** (punct) no comma in an et … et list (twice)
    **Apply:** `Rev.5.13` la: `est,` → `est`
    **Apply:** `Rev.5.13` la: `in terrā, et sub terrā, et` → `in terrā et sub terrā et`
    **Apply:** `Rev.5.13` la: `laus,` → `laus`
    **Apply:** `Rev.5.13` la: `honōs,` → `honōs`
    **Apply:** `Rev.5.13` la: `glōria,` → `glōria`

50. **6:1** (punct) no comma between verb/subject and object inside the cum clause
    **Apply:** `Rev.6.1` la: `Agnus,` → `Agnus`

51. **6:2** (punct) colon (not speech or explanation) → ;
    **Apply:** `Rev.6.2` la: `est:` → `est;`

52. **6:4** (punct) colon → ;
    **Apply:** `Rev.6.4` la: `necārent:` → `necārent;`

53. **6:9** (punct) comma closing the ubi clause; none before -que joining phrases that share a verb
    **Apply:** `Rev.6.9` la: `sigillum` → `sigillum,`
    **Apply:** `Rev.6.9` la: `sermōnem,` → `sermōnem`

54. **6:12** (punct) colons → ;; no comma before comparative quam; verse-final colon → . (13 begins a sentence)
    **Apply:** `Rev.6.12` la: `mōtus:` → `mōtus;`
    **Apply:** `Rev.6.12` la: `āter,` → `āter`
    **Apply:** `Rev.6.12` la: `cilicīnus:` → `cilicīnus;`
    **Apply:** `Rev.6.12` la: `sanguinea:` → `sanguinea.`

55. **6:13** (punct) verse-final colon → . (14 begins a sentence)
    **Apply:** `Rev.6.13` la: `quatitur:` → `quatitur.`

56. **6:14** (punct) colon → ;
    **Apply:** `Rev.6.14` la: `convolvātur:` → `convolvātur;`

57. **6:16** (punct) colon inside the speech removed (et joins phrases sharing abdite); verse-final colon → . (17 is a full sentence)
    **Apply:** `Rev.6.16` la: `soliō:` → `soliō`
    **Apply:** `Rev.6.16` la: `Agnī:` → `Agnī.`

58. **7:1** (punct) no comma before aut joining words that share a verb
    **Apply:** `Rev.7.1` la: `terram,` → `terram`
    **Apply:** `Rev.7.1` la: `mare,` → `mare`

59. **7:2** (punct) paren flag: the relative clause marked off by commas, not parentheses
    **Apply:** `Rev.7.2` la: `(quibus,` → `quibus,`
    **Apply:** `Rev.7.2` la: `erat)` → `erat,`

60. **7:12** (punct) no comma in an et … et list; colon before the closing Āmēn → .
    **Apply:** `Rev.7.12` la: `Faustitās,` → `Faustitās`
    **Apply:** `Rev.7.12` la: `glōria,` → `glōria`
    **Apply:** `Rev.7.12` la: `sapientia,` → `sapientia`
    **Apply:** `Rev.7.12` la: `āctiō,` → `āctiō`
    **Apply:** `Rev.7.12` la: `honōs,` → `honōs`
    **Apply:** `Rev.7.12` la: `potentia,` → `potentia`
    **Apply:** `Rev.7.12` la: `vīrēs,` → `vīrēs`
    **Apply:** `Rev.7.12` la: `sæcula:` → `sæcula.`

61. **8:1** (punct) verse-final colon → . (2 begins a sentence)
    **Apply:** `Rev.8.1` la: `hōram:` → `hōram.`

62. **8:5** (punct) colon → ;; no comma in an et … et list
    **Apply:** `Rev.8.5` la: `dējēcit:` → `dējēcit;`
    **Apply:** `Rev.8.5` la: `tonitrua,` → `tonitrua`
    **Apply:** `Rev.8.5` la: `fulgura,` → `fulgura`

63. **8:8** (para,punct) second trumpet, NRSVue breaks; verse-final colon → .
    **Apply:** `Rev.8.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Rev.8.8` la: `sanguinem:` → `sanguinem.`

64. **8:12** (para,punct) fourth trumpet, NRSVue breaks; no comma in an et … et list
    **Apply:** `Rev.8.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Rev.8.12` la: `tertia pars, et lūnæ tertia pars, et stēllārum` → `tertia pars et lūnæ tertia pars et stēllārum`

65. **9:2** (punct) colon → ; (consequence, no speech or explanation)
    **Apply:** `Rev.9.2` la: `fornācis:` → `fornācis;`

66. **9:3** (punct) verse-final colon → . (9:4 Iīsque begins a sentence)
    **Apply:** `Rev.9.3` la: `scorpiī:` → `scorpiī.`

67. **9:4** (punct) no comma before -ve joining objects of one verb
    **Apply:** `Rev.9.4` la: `viriditātem,` → `viriditātem`

68. **9:5** (punct) colon → , before the dependent ita ut clause
    **Apply:** `Rev.9.5` la: `cruciārentur:` → `cruciārentur,`

69. **9:6** (punct) colon → ; (two clauses joined in sense)
    **Apply:** `Rev.9.6` la: `invenient:` → `invenient;`

70. **9:8** (punct) colon → ;
    **Apply:** `Rev.9.8` la: `similēs:` → `similēs;`

71. **9:9** (punct) colon → ;
    **Apply:** `Rev.9.9` la: `lōrīcæ:` → `lōrīcæ;`

72. **9:10** (punct) no comma before the infinitive; verse-final colon → . (9:11 Habentque begins a sentence)
    **Apply:** `Rev.9.10` la: `est,` → `est`
    **Apply:** `Rev.9.10` la: `mēnsēs:` → `mēnsēs.`

73. **9:12** (punct) colon → ;
    **Apply:** `Rev.9.12` la: `præteriit:` → `præteriit;`

74. **9:15** (punct) no commas in the et … et list
    **Apply:** `Rev.9.15` la: `hōram,` → `hōram`
    **Apply:** `Rev.9.15` la: `diem,` → `diem`
    **Apply:** `Rev.9.15` la: `mēnsem,` → `mēnsem`

75. **9:17** (punct) no comma before et joining words of one verb (three places)
    **Apply:** `Rev.9.17` la: `equōs,` → `equōs`
    **Apply:** `Rev.9.17` la: `igneās,` → `igneās`
    **Apply:** `Rev.9.17` la: `ignis,` → `ignis`
    **Apply:** `Rev.9.17` la: `fūmus,` → `fūmus`

76. **9:18** (punct) no commas in the et … et list
    **Apply:** `Rev.9.18` la: `igne,` → `igne`
    **Apply:** `Rev.9.18` la: `fūmō,` → `fūmō`

77. **9:21** (punct) no commas in the nec … nec list sharing one verb
    **Apply:** `Rev.9.21` la: `homicīdia,` → `homicīdia`
    **Apply:** `Rev.9.21` la: `venēficia,` → `venēficia`
    **Apply:** `Rev.9.21` la: `stupra,` → `stupra`

78. **10:1** (punct) comma between the two participle phrases (list without conjunction)
    **Apply:** `Rev.10.1` la: `dēscendentem` → `dēscendentem,`

79. **10:3** (punct) verse-final colon → . (10:4 Quibus begins a sentence)
    **Apply:** `Rev.10.3` la: `vōcēs:` → `vōcēs.`

80. **10:10** (punct) colon → ; before sed (contrast)
    **Apply:** `Rev.10.10` la: `mel:` → `mel;`

81. **10:11** (punct) no commas in the et … et … -que list
    **Apply:** `Rev.10.11` la: `populīs,` → `populīs`
    **Apply:** `Rev.10.11` la: `gentibus,` → `gentibus`
    **Apply:** `Rev.10.11` la: `linguīs,` → `linguīs`

82. **11:1** (punct) no commas before -que/et joining objects of one verb
    **Apply:** `Rev.11.1` la: `templum, āramque,` → `templum āramque`

83. **11:2** (punct) no comma between object and verb
    **Apply:** `Rev.11.2` la: `templī,` → `templī`

84. **11:4** (punct) no comma before -que joining two predicates of one verb
    **Apply:** `Rev.11.4` la: `duæ,` → `duæ`

85. **11:6** (punct) colon → ;; no comma before et joining the two gerunds
    **Apply:** `Rev.11.6` la: `vāticinātiōnis:` → `vāticinātiōnis;`
    **Apply:** `Rev.11.6` la: `convertendī,` → `convertendī`

86. **11:7** (punct) participle phrase marked off both sides; verse-final colon → . (11:8 Jacēbuntque begins a sentence)
    **Apply:** `Rev.11.7` la: `quæ` → `quæ,`
    **Apply:** `Rev.11.7` la: `interficiet:` → `interficiet.`

87. **11:9** (punct) no comma before -que in the list
    **Apply:** `Rev.11.9` la: `nātiōnibus,` → `nātiōnibus`

88. **11:13** (punct) participle phrase marked off both sides
    **Apply:** `Rev.11.13` la: `Reliquī` → `Reliquī,`

89. **11:14** (punct) comma between main clauses → ; (as 9:12)
    **Apply:** `Rev.11.14` la: `præteriit,` → `præteriit;`

90. **11:17** (punct) colon → , before the subordinate quod clause; participle phrase marked off
    **Apply:** `Rev.11.17` la: `es]:` → `es],`
    **Apply:** `Rev.11.17` la: `quod` → `quod,`
    **Apply:** `Rev.11.17` la: `adeptus` → `adeptus,`

91. **12:2** (punct) participle phrase marked off both sides
    **Apply:** `Rev.12.2` la: `Ea` → `Ea,`
    **Apply:** `Rev.12.2` la: `gestāns` → `gestāns,`

92. **12:3** (punct) no commas in the et … et list
    **Apply:** `Rev.12.3` la: `capita,` → `capita`
    **Apply:** `Rev.12.3` la: `cornua,` → `cornua`

93. **12:5** (punct) colon → . (new action, relative connective); no comma before -que joining objects of one preposition
    **Apply:** `Rev.12.5` la: `est: quī` → `est. Quī`
    **Apply:** `Rev.12.5` la: `Deum,` → `Deum`

94. **12:7** (punct) comma → colon (explanation the clause leads up to); verse-final colon → . (12:8 Et dracō begins a sentence)
    **Apply:** `Rev.12.7` la: `prælium,` → `prælium:`
    **Apply:** `Rev.12.7` la: `pugnābant:` → `pugnābant.`

95. **12:9** (punct) colon → ; (resumption, no speech or explanation)
    **Apply:** `Rev.12.9` la: `dēcipit:` → `dēcipit;`

96. **12:10** (punct) no commas in the et … et list; colon → , before the subordinate quoniam clause
    **Apply:** `Rev.12.10` la: `salūs,` → `salūs`
    **Apply:** `Rev.12.10` la: `potestās,` → `potestās`
    **Apply:** `Rev.12.10` la: `nostrī,` → `nostrī`
    **Apply:** `Rev.12.10` la: `ejus:` → `ejus,`

97. **12:11** (punct) no comma before -que joining ablatives of one verb; colon → ;
    **Apply:** `Rev.12.11` la: `sanguine,` → `sanguine`
    **Apply:** `Rev.12.11` la: `vīcērunt:` → `vīcērunt;`

98. **12:12** (punct) vocative marked off, no comma before et; colon → , before the subordinate quandoquidem clause; no comma before the accusative and infinitive
    **Apply:** `Rev.12.12` la: `lætāminī cælī,` → `lætāminī, cælī`
    **Apply:** `Rev.12.12` la: `incolīs:` → `incolīs,`
    **Apply:** `Rev.12.12` la: `sciēns,` → `sciēns`

99. **12:14** (punct) no commas in the et … et list
    **Apply:** `Rev.12.14` la: `tempus,` → `tempus`
    **Apply:** `Rev.12.14` la: `tempora,` → `tempora`

100. **12:15** (punct) no commas between verb and object
    **Apply:** `Rev.12.15` la: `mulierem,` → `mulierem`
    **Apply:** `Rev.12.15` la: `suō,` → `suō`

101. **12:17** (punct) no comma between subject and verb
    **Apply:** `Rev.12.17` la: `dracō,` → `dracō`

102. **13:2** (punct) no comma before et joining objects of one verb
    **Apply:** `Rev.13.2` la: `solium,` → `solium`

103. **13:4** (punct) capital after ? (second question, not an alternative)
    **Apply:** `Rev.13.4` la: `quis` → `Quis`

104. **13:7** (punct) no comma before -que/et/atque joining words sharing a verb or preposition; colon → ; (two joined clauses)
    **Apply:** `Rev.13.7` la: `gerere,` → `gerere`
    **Apply:** `Rev.13.7` la: `vincere:` → `vincere;`
    **Apply:** `Rev.13.7` la: `nātiōnēs,` → `nātiōnēs`
    **Apply:** `Rev.13.7` la: `linguās,` → `linguās`

105. **13:10** (punct) no comma before -que joining two subjects
    **Apply:** `Rev.13.10` la: `patientia,` → `patientia`

106. **13:12** (punct) colon → ; (no explanation); verse-final colon → . (13:13 begins a sentence)
    **Apply:** `Rev.13.12` la: `cōnspectū:` → `cōnspectū;`
    **Apply:** `Rev.13.12` la: `venerārentur:` → `venerārentur.`

107. **13:14** (punct) no comma between jubēns and its dative
    **Apply:** `Rev.13.14` la: `jubēns,` → `jubēns`

108. **13:15** (punct) no comma before the infinitive
    **Apply:** `Rev.13.15` la: `est,` → `est`

109. **13:17** (punct) nēve continues 13:16's ut-clause: lower case; no comma before aut joining words sharing a verb
    **Apply:** `Rev.13.17` la: `Nēve` → `nēve`
    **Apply:** `Rev.13.17` la: `licēret,` → `licēret`
    **Apply:** `Rev.13.17` la: `bēstiæ,` → `bēstiæ`

110. **14:1** (punct) verse-final colon → . (14:2 Audīvīque begins a sentence)
    **Apply:** `Rev.14.1` la: `habentia:` → `habentia.`

111. **14:2** (punct) no comma before -que joining genitives; colon → ; (joined clauses)
    **Apply:** `Rev.14.2` la: `aquārum,` → `aquārum`
    **Apply:** `Rev.14.2` la: `est:` → `est;`

112. **14:3** (punct) no comma before et joining phrases of one verb; comma before the detached apposition redēmptī ā terrā
    **Apply:** `Rev.14.3` la: `solium,` → `solium`
    **Apply:** `Rev.14.3` la: `mīllia` → `mīllia,`

113. **14:6** (punct) no commas in the -que/et … et list of objects of one verb
    **Apply:** `Rev.14.6` la: `incolās,` → `incolās`
    **Apply:** `Rev.14.6` la: `nātiōnēs,` → `nātiōnēs`
    **Apply:** `Rev.14.6` la: `linguās,` → `linguās`

114. **14:7** (punct) two colons → ; (a reason, then a new command; neither an explanation)
    **Apply:** `Rev.14.7` la: `tribuite:` → `tribuite;`
    **Apply:** `Rev.14.7` la: `jūdiciī:` → `jūdiciī;`

115. **14:9** (punct) no comma before et joining two objects; verse-final colon → , (the sī-clause's apodosis follows in 14:10)
    **Apply:** `Rev.14.9` la: `bēstiam,` → `bēstiam`
    **Apply:** `Rev.14.9` la: `admittit:` → `admittit,`

116. **14:10** (punct) apodosis of 14:9's sī-clause: lower case; no comma before -que joining adjectives; verse-final colon → . (14:11 begins a sentence)
    **Apply:** `Rev.14.10` la: `Is` → `is`
    **Apply:** `Rev.14.10` la: `mixtum,` → `mixtum`
    **Apply:** `Rev.14.10` la: `cōnspectū:` → `cōnspectū.`

117. **14:14** (punct) no comma before et joining objects of one verb (animadvertī; habentem)
    **Apply:** `Rev.14.14` la: `candidam,` → `candidam`
    **Apply:** `Rev.14.14` la: `auream,` → `auream`

118. **14:15** (punct) colon before nam → ;
    **Apply:** `Rev.14.15` la: `mete:` → `mete;`

119. **14:17** (punct) verse-final colon → . (14:18 Et alius prōdiit begins a sentence)
    **Apply:** `Rev.14.17` la: `acūtam:` → `acūtam.`

120. **14:18** (punct) participle phrase magnā vōce clāmāns marked off both sides
    **Apply:** `Rev.14.18` la: `quī magnā` → `quī, magnā`

121. **14:19** (punct) verse-final colon → . (14:20 Quō … begins a sentence)
    **Apply:** `Rev.14.19` la: `conjēcit:` → `conjēcit.`

122. **15:3** (punct) no comma before -que joining two objects; colon → ; between the two acclamations
    **Apply:** `Rev.15.3` la: `carmen,` → `carmen`
    **Apply:** `Rev.15.3` la: `omnipotēns:` → `omnipotēns;`

123. **15:4** (punct) capital after ?; colon → ; (two parallel nam-clauses)
    **Apply:** `Rev.15.4` la: `nam tū` → `Nam tū`
    **Apply:** `Rev.15.4` la: `sānctus:` → `sānctus;`

124. **16:3** (punct) colon → ; (consequence, not an explanation)
    **Apply:** `Rev.16.3` la: `mare:` → `mare;`

125. **16:7** (punct) colon after the vocative → comma
    **Apply:** `Rev.16.7` la: `omnipotēns:` → `omnipotēns,`

126. **16:9** (punct) colon → ;
    **Apply:** `Rev.16.9` la: `potestātem:` → `potestātem;`

127. **16:10** (punct) colon → ;
    **Apply:** `Rev.16.10` la: `solium:` → `solium;`

128. **16:11** (punct) no comma between the dative object and its verb (a one-sided comma)
    **Apply:** `Rev.16.11` la: `Deō,` → `Deō`

129. **16:13** (punct) no commas in the et … et list, nor between it and the object
    **Apply:** `Rev.16.13` la: `dracōnis,` → `dracōnis`
    **Apply:** `Rev.16.13` la: `bēstiæ,` → `bēstiæ`
    **Apply:** `Rev.16.13` la: `vātis,` → `vātis`

130. **16:18** (punct) no comma before ac joining subjects; colon → ; ; verse-final colon → . (16:19 begins a sentence)
    **Apply:** `Rev.16.18` la: `tonitrua,` → `tonitrua`
    **Apply:** `Rev.16.18` la: `fulgura:` → `fulgura;`
    **Apply:** `Rev.16.18` la: `exstiterit:` → `exstiterit.`

131. **16:19** (punct) colon → ;
    **Apply:** `Rev.16.19` la: `corruērunt:` → `corruērunt;`

132. **17:3** (punct) no comma before et joining objects of one participle
    **Apply:** `Rev.17.3` la: `capita,` → `capita`

133. **17:4** (punct) no comma before et joining ablatives of one participle; verse-final colon → . (v. 5 begins a sentence)
    **Apply:** `Rev.17.4` la: `deaurāta,` → `deaurāta`
    **Apply:** `Rev.17.4` la: `refertum:` → `refertum.`

134. **17:6** (punct) no comma before -que joining genitives; colon → . (new action)
    **Apply:** `Rev.17.6` la: `sānctōrum,` → `sānctōrum`
    **Apply:** `Rev.17.6` la: `ēbriam: quā` → `ēbriam. Quā`

135. **17:7** (punct) capital after ?; no comma before et joining genitives / objects of one verb
    **Apply:** `Rev.17.7` la: `ego` → `Ego`
    **Apply:** `Rev.17.7` la: `ēloquar,` → `ēloquar`
    **Apply:** `Rev.17.7` la: `capita,` → `capita`

136. **17:8** (punct) two colons → ; (joined clauses, no explanation)
    **Apply:** `Rev.17.8` la: `est:` → `est;`
    **Apply:** `Rev.17.8` la: `abitūra:` → `abitūra;`

137. **17:10** (punct) colon → ; (joined clauses)
    **Apply:** `Rev.17.10` la: `est:` → `est;`

138. **17:12** (punct) colon → ; before sed (contrast)
    **Apply:** `Rev.17.12` la: `sunt:` → `sunt;`

139. **17:14** (punct) no comma before et / -que joining words; colon → ;
    **Apply:** `Rev.17.14` la: `Dominus,` → `Dominus`
    **Apply:** `Rev.17.14` la: `Rēx:` → `Rēx;`
    **Apply:** `Rev.17.14` la: `eō,` → `eō`

140. **17:15** (punct) no commas in an et … et … list
    **Apply:** `Rev.17.15` la: `sunt,` → `sunt`
    **Apply:** `Rev.17.15` la: `plēbēs,` → `plēbēs`
    **Apply:** `Rev.17.15` la: `gentēs,` → `gentēs`

141. **18:4** (punct) colon → comma before the nē clause (dependent)
    **Apply:** `Rev.18.4` la: `populus:` → `populus,`

142. **18:6** (punct) verse-final colon → . (v. 7 begins a new sentence)
    **Apply:** `Rev.18.6` la: `duplum:` → `duplum.`

143. **18:7** (punct) colon → comma before the quoniam clause (dependent)
    **Apply:** `Rev.18.7` la: `date:` → `date,`

144. **18:8** (punct) colon → comma before the quoniam clause (dependent)
    **Apply:** `Rev.18.8` la: `cremābitur:` → `cremābitur,`

145. **18:10** (punct) vocative marked off after the interjection (as 18:16, 18:19 Heu, heu, urbs)
    **Apply:** `Rev.18.10` la: `“Ēheu` → `“Ēheu,`

146. **18:15** (punct) participle phrase marked off both sides
    **Apply:** `Rev.18.15` la: `mercātōrēs` → `mercātōrēs,`

147. **18:16** (punct) no commas in the et … et … list or before -que joining ablatives
    **Apply:** `Rev.18.16` la: `byssinō,` → `byssinō`
    **Apply:** `Rev.18.16` la: `purpureō,` → `purpureō`
    **Apply:** `Rev.18.16` la: `deaurāta,` → `deaurāta`

148. **18:19** (punct) no comma between subject and verb; colon → ; (two joined clauses)
    **Apply:** `Rev.18.19` la: `nāvigia,` → `nāvigia`
    **Apply:** `Rev.18.19` la: `pretiīs:` → `pretiīs;`

149. **18:20** (punct) vocative marked off
    **Apply:** `Rev.18.20` la: `eā` → `eā,`

150. **18:22** (punct) no commas in the et … et … list; colon → comma among the parallel nec clauses (as the others)
    **Apply:** `Rev.18.22` la: `citharœdōrum,` → `citharœdōrum`
    **Apply:** `Rev.18.22` la: `mūsicōrum,` → `mūsicōrum`
    **Apply:** `Rev.18.22` la: `tībīcinum,` → `tībīcinum`
    **Apply:** `Rev.18.22` la: `audiētur:` → `audiētur,`

151. **18:23** (punct) colon → ; (two joined clauses)
    **Apply:** `Rev.18.23` la: `optimātēs:` → `optimātēs;`

152. **18:24** (punct) no comma before et joining genitives of one subject
    **Apply:** `Rev.18.24` la: `est,` → `est`

153. **19:1** (punct) no commas in the et … et … list
    **Apply:** `Rev.19.1` la: `Salūs,` → `Salūs`
    **Apply:** `Rev.19.1` la: `glōria,` → `glōria`
    **Apply:** `Rev.19.1` la: `honōs,]` → `honōs]`

154. **19:4** (punct) no comma before et joining two subjects
    **Apply:** `Rev.19.4` la: `senātōrēs,` → `senātōrēs`

155. **19:5** (punct) vocative marked off; no comma before -que joining the vocatives
    **Apply:** `Rev.19.5` la: `nostrum` → `nostrum,`
    **Apply:** `Rev.19.5` la: `servī,` → `servī`

156. **19:6** (punct) no comma before et joining genitives of one noun
    **Apply:** `Rev.19.6` la: `aquārum,` → `aquārum`

157. **19:10** (punct) no comma before -que joining genitives; no comma between subject and predicate
    **Apply:** `Rev.19.10` la: `sum,` → `sum`
    **Apply:** `Rev.19.10` la: `testimōnium,` → `testimōnium`

158. **19:11** (punct) colon → ; (no explanation; a joined clause)
    **Apply:** `Rev.19.11` la: `cælum:` → `cælum;`

159. **19:12** (punct) colons → ; (a series of joined clauses)
    **Apply:** `Rev.19.12` la: `similēs:` → `similēs;`
    **Apply:** `Rev.19.12` la: `diadēmata:` → `diadēmata;`

160. **19:13** (punct) verse-final colon → . (v. 14 begins a sentence)
    **Apply:** `Rev.19.13` la: `Deī:` → `Deī.`

161. **19:15** (punct) colon → ; (joined clause)
    **Apply:** `Rev.19.15` la: `reget:` → `reget;`

162. **19:16** (punct) no comma before et joining two titles (as 17:14)
    **Apply:** `Rev.19.16` la: `Rēx,` → `Rēx`

163. **19:17** (punct) participle phrase marked off both sides
    **Apply:** `Rev.19.17` la: `quī` → `quī,`

164. **19:18** (punct) no comma before -que joining genitives
    **Apply:** `Rev.19.18` la: `equōrum,` → `equōrum`

165. **19:19** (punct) no commas between the objects joined by -que/et, nor before ac joining the objects of cum
    **Apply:** `Rev.19.19` la: `bēluam,` → `bēluam`
    **Apply:** `Rev.19.19` la: `rēgēs,` → `rēgēs`
    **Apply:** `Rev.19.19` la: `equite,` → `equite`

166. **19:20** (punct) no comma before et joining two subjects of one verb
    **Apply:** `Rev.19.20` la: `bēlua,` → `bēlua`

167. **20:1** (punct) no comma before et joining objects of one participle
    **Apply:** `Rev.20.1` la: `tartarī,` → `tartarī`

168. **20:2** (punct) verse-final colon → . (v. 3 Et … begins a sentence)
    **Apply:** `Rev.20.2` la: `annōs:` → `annōs.`

169. **20:4** (punct) colon → ; (joined clause); no comma before -que / aut joining words; colon → comma before the further object et quī …
    **Apply:** `Rev.20.4` la: `est:` → `est;`
    **Apply:** `Rev.20.4` la: `testimōnium,` → `testimōnium`
    **Apply:** `Rev.20.4` la: `sermōnem:` → `sermōnem,`
    **Apply:** `Rev.20.4` la: `bēstiam,` → `bēstiam`

170. **20:6** (punct) no comma before -que joining two predicates
    **Apply:** `Rev.20.6` la: `Fēlīcēs,` → `Fēlīcēs`

171. **20:9** (punct) ablative absolute marked off both sides; no comma before et joining objects; verse-final colon → . (v. 10 Et … begins a sentence)
    **Apply:** `Rev.20.9` la: `Hī` → `Hī,`
    **Apply:** `Rev.20.9` la: `castra,` → `castra`
    **Apply:** `Rev.20.9` la: `cōnfēcit:` → `cōnfēcit.`

172. **20:10** (punct) no comma before -que joining subjects; colon → ;
    **Apply:** `Rev.20.10` la: `bēlua,` → `bēlua`
    **Apply:** `Rev.20.10` la: `vātēs:` → `vātēs;`

173. **20:12** (punct) colon → ; (joined clause); verse-final colon → . (v. 13 begins a sentence)
    **Apply:** `Rev.20.12` la: `adstantēs:` → `adstantēs;`
    **Apply:** `Rev.20.12` la: `factīs:` → `factīs.`

174. **20:13** (punct) colon → ; (consequence)
    **Apply:** `Rev.20.13` la: `suōs:` → `suōs;`

175. **21:1** (punct) no comma before -que joining objects / subjects
    **Apply:** `Rev.21.1` la: `cælum, novamque` → `cælum novamque`
    **Apply:** `Rev.21.1` la: `cælum, priorque` → `cælum priorque`

176. **21:3** (punct) colon → ; (joined clause); verse-final colon → . (v. 4 Abstergetque begins a sentence)
    **Apply:** `Rev.21.3` la: `erunt:` → `erunt;`
    **Apply:** `Rev.21.3` la: `eōrum:` → `eōrum.`

177. **21:5** (punct) no comma inside the accusative and infinitive
    **Apply:** `Rev.21.5` la: `dicta,` → `dicta`

178. **21:6** (punct) colon → . (a new statement, no explanation; Greek stop)
    **Apply:** `Rev.21.6` la: `fīnis: ego` → `fīnis. Ego`

179. **21:8** (punct) no commas in the et … et … list, nor before et joining ablatives of one verb
    **Apply:** `Rev.21.8` la: `ignāvōs,` → `ignāvōs`
    **Apply:** `Rev.21.8` la: `īnfidēlēs,` → `īnfidēlēs`
    **Apply:** `Rev.21.8` la: `exsecrābilēs,` → `exsecrābilēs`
    **Apply:** `Rev.21.8` la: `homicīdās,` → `homicīdās`
    **Apply:** `Rev.21.8` la: `impudīcōs,` → `impudīcōs`
    **Apply:** `Rev.21.8` la: `venēficōs,` → `venēficōs`
    **Apply:** `Rev.21.8` la: `deastricolās,` → `deastricolās`
    **Apply:** `Rev.21.8` la: `ārdet,` → `ārdet`

180. **21:13** (punct) colons → ; (a series of elliptic clauses)
    **Apply:** `Rev.21.13` la: `portæ:` → `portæ;`
    **Apply:** `Rev.21.13` la: `boreā trēs: ab austrō trēs: ab` → `boreā trēs; ab austrō trēs; ab`

181. **21:15** (punct) verse-final colon → . (v. 16 Cujus … begins a sentence)
    **Apply:** `Rev.21.15` la: `mētīrētur:` → `mētīrētur.`

182. **21:16** (punct) no commas before et / ac joining ablatives
    **Apply:** `Rev.21.16` la: `longitūdine, et lātitūdine,` → `longitūdine et lātitūdine`

183. **21:18** (punct) colon → ; (two joined clauses)
    **Apply:** `Rev.21.18` la: `jaspide:` → `jaspide;`

184. **21:24** (punct) verse-final colon → . (v. 25 Nec … begins a sentence)
    **Apply:** `Rev.21.24` la: `honōrem]:` → `honōrem].`

185. **21:26** (punct) verse-final colon → . (v. 27 Nec … begins a sentence)
    **Apply:** `Rev.21.26` la: `honōs:` → `honōs.`

186. **21:27** (punct) no comma before aut joining the objects of committat (Greek ποιῶν βδέλυγμα καὶ ψεῦδος)
    **Apply:** `Rev.21.27` la: `committat,` → `committat`

187. **22:7** (punct) colon → . (a new statement, no explanation)
    **Apply:** `Rev.22.7` la: `sum: fēlīx,` → `sum. Fēlīx,`

188. **22:9** (punct) inquit marked off by commas, not a colon; no comma before -que / et joining the genitives (as 19:10)
    **Apply:** `Rev.22.9` la: `inquit:` → `inquit,`
    **Apply:** `Rev.22.9` la: `sum,` → `sum`
    **Apply:** `Rev.22.9` la: `vātum,` → `vātum`

189. **22:11** (punct) colons → ; (parallel clauses)
    **Apply:** `Rev.22.11` la: `nocentior fīat: et` → `nocentior fīat; et`
    **Apply:** `Rev.22.11` la: `sordidior fīat: et` → `sordidior fīat; et`
    **Apply:** `Rev.22.11` la: `jūstior fīat: et` → `jūstior fīat; et`

190. **22:15** (punct) no commas in the et … et … list
    **Apply:** `Rev.22.15` la: `canēs,` → `canēs`
    **Apply:** `Rev.22.15` la: `venēficī,` → `venēficī`
    **Apply:** `Rev.22.15` la: `impudīcī,` → `impudīcī`
    **Apply:** `Rev.22.15` la: `homicīdæ,` → `homicīdæ`
    **Apply:** `Rev.22.15` la: `deastricolæ,` → `deastricolæ`

191. **22:17** (punct) colon before speech; colons between the parallel clauses → ;
    **Apply:** `Rev.22.17` la: `dīcunt, “Venī”:` → `dīcunt: “Venī”;`
    **Apply:** `Rev.22.17` la: `dīcat, “Venī”:` → `dīcat: “Venī”;`
    **Apply:** `Rev.22.17` la: `veniat:` → `veniat;`

192. **22:19** (punct) no comma before -que / et joining the ablatives of dē
    **Apply:** `Rev.22.19` la: `vītæ’.\f*,` → `vītæ’.\f*`
    **Apply:** `Rev.22.19` la: `urbe,` → `urbe`

## Edge cases, for Nathan

**Decision:** accept 199, 207, 222, 224 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

193. **1:3** (para,punct) edge (para): the beatitude turns from the title, NRSVue breaks; colon before nam → ;
    **Apply:** `Rev.1.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Rev.1.3` la: `exsequuntur:` → `exsequuntur;`

194. **1:6** (punct) edge: colon before Āmēn (no speech, list or explanation) → . ; note kept
    **Apply:** `Rev.1.6` la: `sæcula:` → `sæcula.`

195. **1:7** (para) edge: the oracle of his coming turns from the doxology; NRSVue breaks
    **Apply:** `Rev.1.7` la: `\v 7` → `\p \v 7`

196. **2:9** (punct) edge (paren flag): the cum-clause marked off by commas instead of parentheses
    **Apply:** `Rev.2.9` la: `pauperiem (cum` → `pauperiem, cum`
    **Apply:** `Rev.2.9` la: `sīs)` → `sīs,`

197. **4:1** (punct) edge (paren flag): the relative clause marked off by commas instead of parentheses, its perinde ac sī clause by commas both sides
    **Apply:** `Rev.4.1` la: `prīma (quam` → `prīma, quam,`
    **Apply:** `Rev.4.1` la: `audieram)` → `audieram,`

198. **5:6** (para,punct) new sighting (the Lamb), NRSVue breaks here; no comma between subject and verb (ego aspiciēns animadvertī, as 6:2), before et/-que joining words (soliī et; cornua septemque)
    **Apply:** `Rev.5.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Rev.5.6` la: `aspiciēns,` → `aspiciēns`
    **Apply:** `Rev.5.6` la: `soliī,` → `soliī`
    **Apply:** `Rev.5.6` la: `cornua,` → `cornua`

199. **6:15** (punct) no comma in an et … et list, nor between subject and object; edge: tum … tum also without comma
    **Apply:** `Rev.6.15` la: `rēgēs,` → `rēgēs`
    **Apply:** `Rev.6.15` la: `summātēs,` → `summātēs`
    **Apply:** `Rev.6.15` la: `dīvitēs,` → `dīvitēs`
    **Apply:** `Rev.6.15` la: `tribūnī,` → `tribūnī`
    **Apply:** `Rev.6.15` la: `potentēs,` → `potentēs`
    **Apply:** `Rev.6.15` la: `servī,` → `servī`
    **Apply:** `Rev.6.15` la: `līberī,` → `līberī`

200. **6:17** (note) R: TR αὐτοῦ (his wrath), SBLGNT αὐτῶν (their: God's and the Lamb's), footnoted in NRSVue
    **Apply:** `Rev.6.17` la: `ejus` → `ejus\f + \fr 6:17 \ft Cōdicēs antīquiōrēs habent αὐτῶν, ‘eōrum’.\f*`

201. **7:13** (para) a new exchange (the elder's question) after the hymn; NRSVue breaks
    **Apply:** `Rev.7.13` la: `\v 13` → `\p \v 13`

202. **7:16** (punct) verse-final colon: 17's quoniam clause depends on 16 (no main clause of its own) → ,
    **Apply:** `Rev.7.16` la: `feriet:` → `feriet,`

203. **7:17** (punct) quoniam lower case, continuing 16's sentence
    **Apply:** `Rev.7.17` la: `Quoniam` → `quoniam`

204. **8:3** (para,punct) edge: a new figure (the angel at the altar), NRSVue breaks; verse-final colon → .
    **Apply:** `Rev.8.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Rev.8.3` la: `obmovēret:` → `obmovēret.`

205. **8:10** (para,form,punct) third trumpet, NRSVue breaks; dēlāpsa → dēlāpsā (ablative absolute with quā, main verb conversa est in 11); no comma before et joining phrases; edge: verse-final colon dropped, the sentence running into 11's parenthesis
    **Apply:** `Rev.8.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Rev.8.10` la: `partem,` → `partem`
    **Apply:** `Rev.8.10` la: `dēlāpsa:` → `dēlāpsā`

206. **8:11** (punct) paren flag: parenthesis inside the sentence, est lower case, the ablative absolute's comma after it; edge: or commas instead of parentheses
    **Apply:** `Rev.8.11` la: `(Est` → `(est`
    **Apply:** `Rev.8.11` la: `Absinthium)` → `Absinthium),`

207. **8:13** (para,punct,note) NRSVue breaks; ! after the væ exclamation; edge: R note, TR ἀγγέλου, SBLGNT ἀετοῦ (eagle)
    **Apply:** `Rev.8.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Rev.8.13` la: `angelum` → `angelum\f + \fr 8:13 \ft Cōdicēs antīquiōrēs habent ἀετοῦ, ‘aquilam’.\f*`
    **Apply:** `Rev.8.13` la: `clangent.”` → `clangent!”`

208. **9:7** (para,punct) edge para: the Latin turns from the plague to the locusts' description (NRSVue breaks here; 9:1–12 near 250 words); colon → ;
    **Apply:** `Rev.9.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Rev.9.7` la: `parātīs:` → `parātīs;`

209. **9:19** (punct) edge: colon → , before the subordinate sīquidem clause (or keep as explanation?)
    **Apply:** `Rev.9.19` la: `erat:` → `erat,`

210. **9:20** (para,punct) edge para: the Latin turns to the survivors' response (NRSVue breaks here); no comma before et (one verb) or in the nec … nec list; verse-final colon → . (9:21 Nec begins a sentence)
    **Apply:** `Rev.9.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Rev.9.20` la: `venerārentur,` → `venerārentur`
    **Apply:** `Rev.9.20` la: `possunt,` → `possunt`
    **Apply:** `Rev.9.20` la: `audīre,` → `audīre`
    **Apply:** `Rev.9.20` la: `ingredī:` → `ingredī.`

211. **10:8** (para) edge para: a new speech and episode (taking the book), not an answer; NRSVue breaks here
    **Apply:** `Rev.10.8` la: `\v 8` → `\p \v 8`

212. **11:8** (note,punct) edge note: noster follows TR ἡμῶν, SBLGNT αὐτῶν (their Lord), said of Christ; verse-final colon → . (11:9 Et aspicient begins a sentence)
    **Apply:** `Rev.11.8` la: `noster` → `noster\f + \fr 11:8 \ft Cōdicēs antīquiōrēs habent αὐτῶν, ‘eōrum’.\f*`
    **Apply:** `Rev.11.8` la: `est:` → `est.`

213. **11:11** (para) edge para: a new time and turn (Vērum post diēs …), NRSVue breaks here
    **Apply:** `Rev.11.11` la: `\v 11` → `\p \v 11`

214. **11:19** (para,punct) edge para: \m → \p, a new vision (temple opened), NRSVue breaks here; no commas in the et … et list
    **Apply:** `Rev.11.19` la: `\m \v 19` → `\p \v 19`
    **Apply:** `Rev.11.19` la: `fulgura,` → `fulgura`
    **Apply:** `Rev.11.19` la: `sonitūs,` → `sonitūs`
    **Apply:** `Rev.11.19` la: `tonitrua,` → `tonitrua`
    **Apply:** `Rev.11.19` la: `mōtus,` → `mōtus`

215. **13:16** (para,punct) edge: \p off (same scene, second beast's acts go on; NRSVue no break); verse-final colon → , (ut … nēve continues in 13:17)
    **Apply:** `Rev.13.16` la: `\p \v 16` → `\v 16`
    **Apply:** `Rev.13.16` la: `inūreret:` → `inūreret,`

216. **14:12** (para,punct) edge: \p added (the angel's speech ends, the narrator comments; NRSVue breaks); colon → ; ; no comma before -que joining two objects
    **Apply:** `Rev.14.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Rev.14.12` la: `patientia:` → `patientia;`
    **Apply:** `Rev.14.12` la: `præcepta,` → `præcepta`

217. **14:13** (punct,quote) colon before the quotation to be written; edge: parenthesis (adfirmat Spīritus) set off with commas as inquit; comma before et joining clauses with their own subjects
    **Apply:** `Rev.14.13` la: `“Scrībe,` → `“Scrībe:`
    **Apply:** `Rev.14.13` la: `deinceps (adfirmat Spīritus)` → `deinceps, adfirmat Spīritus,`
    **Apply:** `Rev.14.13` la: `labōribus` → `labōribus,`

218. **15:2** (para) edge: \p added (a new sight after 15:1's heading sign; NRSVue breaks)
    **Apply:** `Rev.15.2` la: `\v 2` → `\p \v 2`

219. **15:5** (punct) edge: . → , since 15:6 et … prōdīre angelōs is a second accusative and infinitive on vīdī
    **Apply:** `Rev.15.5` la: `cælō.` → `cælō,`

220. **15:6** (punct) edge: lower case, the infinitive depends on 15:5's vīdī
    **Apply:** `Rev.15.6` la: `Et` → `et`

221. **17:9** (para,punct) para: the interpretation begins (NRSVue breaks), speech reopened; verse-final colon → . (v. 10 Septemque can begin a sentence)
    **Apply:** `Rev.17.9` la: `\v 9 Hīc` → `\p \v 9 “Hīc`
    **Apply:** `Rev.17.9` la: `mulier:` → `mulier.`

222. **18:12** (punct) no commas inside the et … et … lists; the commas between the groups (Greek's) kept
    **Apply:** `Rev.18.12` la: `argentī,` → `argentī`
    **Apply:** `Rev.18.12` la: `gemmārum,` → `gemmārum`
    **Apply:** `Rev.18.12` la: `margarītārum,` → `margarītārum`
    **Apply:** `Rev.18.12` la: `byssī,` → `byssī`
    **Apply:** `Rev.18.12` la: `purpuræ,` → `purpuræ`
    **Apply:** `Rev.18.12` la: `sēricī,` → `sēricī`
    **Apply:** `Rev.18.12` la: `eburneaque,` → `eburneaque`
    **Apply:** `Rev.18.12` la: `ære,` → `ære`
    **Apply:** `Rev.18.12` la: `ferrō,` → `ferrō`

223. **18:17** (punct) no commas before -que/et joining the subjects; the quīcumque clause closed by its comma only
    **Apply:** `Rev.18.17` la: `nāviculāriī,` → `nāviculāriī`
    **Apply:** `Rev.18.17` la: `nāvālis,` → `nāvālis`
    **Apply:** `Rev.18.17` la: `nautæ,` → `nautæ`

224. **20:14** (note) R: TR lacks the lake of fire as the second death; SBLGNT/NRSVue identify them (teaching on the second death)
    **Apply:** `Rev.20.14` la: `mors.` → `mors\f + \fr 20:14 \ft Cōdicēs antīquiōrēs addunt ἡ λίμνη τοῦ πυρός, ‘stagnum igneum’.\f*.`

225. **21:25** (punct) flag paren: the brackets kept (commas would run the nam clause into v. 26); comma after them before v. 26's et with a new subject
    **Apply:** `Rev.21.25` la: `erit)` → `erit),`

226. **22:1** (punct) v. 2 has no verb (its arborem is mōnstrāvit's object): the sentence runs on, . → ,
    **Apply:** `Rev.22.1` la: `mānantem.` → `mānantem,`

227. **22:2** (punct) lower case after v. 1's comma (see 22:1); verse-final colon → . (v. 3 begins a sentence)
    **Apply:** `Rev.22.2` la: `Et` → `et`
    **Apply:** `Rev.22.2` la: `pertinent:` → `pertinent.`

228. **22:18** (punct) comma → colon before what is testified (the sī clause belongs to addet, not to testificor)
    **Apply:** `Rev.22.18` la: `audientibus,` → `audientibus:`

229. **22:21** (note,punct) TR-only Ἀμήν bracketed (SBLGNT lacks it; NRSVue keeps it with a footnote); colon → .
    **Apply:** `Rev.22.21` la: `omnibus: Āmēn.` → `omnibus. [Āmēn.]`
