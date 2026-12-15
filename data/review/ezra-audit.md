# Ezra: the final audit's changes

Built by `python -m pipeline audit Ezra --proposals` from the readers' verses (`data/review/audit/Ezra/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:2** (note) note moved before the closing full stop
    **Apply:** `Ezra.2.2` la: `est.\f` → `est\f`
    **Apply:** `Ezra.2.2` la: `Hebraicē.\f*` → `Hebraicē.\f*.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:3** (punct) 2.2 colon closing the sī clause → , (as 2Chr 36:23)
    **Apply:** `Ezra.1.3` la: `populō:` → `populō,`

3. **1:5** (punct) 2.2 verse-final colon leading into nothing (6 iīsque…) → ;
    **Apply:** `Ezra.1.5` la: `Hierosolymītānum:` → `Hierosolymītānum;`

4. **1:7** (punct) 2.4 no comma between subject and object; participle phrase marked off
    **Apply:** `Ezra.1.7` la: `rēx,` → `rēx`
    **Apply:** `Ezra.1.7` la: `Nabūchodonosor` → `Nabūchodonosor,`

5. **1:9** (punct) 2.2/2.4 list items: commas, one pattern through 9–10
    **Apply:** `Ezra.1.9` la: `trīgintā;` → `trīgintā,`
    **Apply:** `Ezra.1.9` la: `mīlle:` → `mīlle,`
    **Apply:** `Ezra.1.9` la: `ūndētrīgintā:` → `ūndētrīgintā,`

6. **1:10** (punct) 2.2/2.4 list items: commas
    **Apply:** `Ezra.1.10` la: `trīgintā:` → `trīgintā,`
    **Apply:** `Ezra.1.10` la: `decem:` → `decem,`

7. **1:11** (punct) 2.4 no comma between verb and complement; relative clause marked off
    **Apply:** `Ezra.1.11` la: `est,` → `est`
    **Apply:** `Ezra.1.11` la: `hīs` → `hīs,`

8. **2:1** (punct) 2.3 colon before the relative clause of 2 (quī quidem vēnērunt) → ,
    **Apply:** `Ezra.2.1` la: `rediērunt:` → `rediērunt,`

9. **2:60** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `Ezra.2.60` la: `Tōbīæ,` → `Tōbīæ`

10. **2:62** (punct) 2.4 participle phrase inside the cum clause closed by a comma (none after cum)
    **Apply:** `Ezra.2.62` la: `scrūtātī` → `scrūtātī,`

11. **2:63** (punct) 2.4 no comma before the infinitive
    **Apply:** `Ezra.2.63` la: `Atersāthā,` → `Atersāthā`

12. **2:64** (punct) 2.2 colon before præter phrase (65) → ,
    **Apply:** `Ezra.2.64` la: `sexāgintā:` → `sexāgintā,`

13. **2:66** (punct) 2.2/2.4 list items: commas, one pattern through 66–67
    **Apply:** `Ezra.2.66` la: `sex:` → `sex,`
    **Apply:** `Ezra.2.66` la: `quīnque:` → `quīnque,`

14. **2:67** (punct) 2.2/2.4 list items: commas
    **Apply:** `Ezra.2.67` la: `quīnque:` → `quīnque,`

15. **2:69** (punct) 2.2 colon before the list (the object of cōnferrent, no comma); 2.4 no comma before et in A, B et C
    **Apply:** `Ezra.2.69` la: `impēnsās,` → `impēnsās:`
    **Apply:** `Ezra.2.69` la: `mīllia, et` → `mīllia et`

16. **3:2** (punct) 2.2 verse-final colon before 3 īnstrūctāque (no speech) → ;
    **Apply:** `Ezra.3.2` la: `est:` → `est;`

17. **3:4** (punct) 2.4 no comma between object and its verb's phrase; the ut clause marked off
    **Apply:** `Ezra.3.4` la: `sacrificia,` → `sacrificia`

18. **3:8** (punct) 2.2 verse-final colon before 9 fuēruntque (no speech) → ;
    **Apply:** `Ezra.3.8` la: `præfēcērunt:` → `præfēcērunt;`

19. **3:12** (punct) 2.2 colon between main clauses (contrast) → ;
    **Apply:** `Ezra.3.12` la: `vōce:` → `vōce;`

20. **4:1** (punct) 2.4 no comma before the acc. and inf.; verse-final colon closing the postquam clause → , (4:2 main clause)
    **Apply:** `Ezra.4.1` la: `audīvēre,` → `audīvēre`
    **Apply:** `Ezra.4.1` la: `īnstaurārī:` → `īnstaurārī,`

21. **4:2** (punct) 2.2 colon before enim → ;
    **Apply:** `Ezra.4.2` la: `postulant:` → `postulant;`

22. **4:3** (punct) 2.4 no comma between subject and verb or before the acc. and inf.; colon before sed → ,
    **Apply:** `Ezra.4.3` la: `prīmāriī, respondent,` → `prīmāriī respondent`
    **Apply:** `Ezra.4.3` la: `cōnstruendum:` → `cōnstruendum,`

23. **4:7** (punct) 2.4 no comma before et in a series A, B, C et D
    **Apply:** `Ezra.4.7` la: `Tābeēl,` → `Tābeēl`

24. **4:12** (punct) 2.4 vocative marked off (as 4:13); participle phrase marked off
    **Apply:** `Ezra.4.12` la: `Scītō` → `Scītō,`
    **Apply:** `Ezra.4.12` la: `Jūdæōs` → `Jūdæōs,`

25. **4:13** (punct) 2.2 colon closing the sī clause → ,; colon between main clauses → ;
    **Apply:** `Ezra.4.13` la: `cōnstrūctī:` → `cōnstrūctī,`
    **Apply:** `Ezra.4.13` la: `solūtūrōs:` → `solūtūrōs;`

26. **4:15** (punct) 2.4 no comma before the acc. and inf., nor before et joining two adjectives
    **Apply:** `Ezra.4.15` la: `cognōscēs,` → `cognōscēs`
    **Apply:** `Ezra.4.15` la: `rebellem,` → `rebellem`

27. **4:16** (punct) 2.4 one ablative absolute pair joined by -que, no comma inside
    **Apply:** `Ezra.4.16` la: `īnstaurātā,` → `īnstaurātā`

28. **4:18** (punct) 2.2 verse-final colon leading into nothing (4:19 meōque…) → ;
    **Apply:** `Ezra.4.18` la: `est:` → `est;`

29. **4:19** (punct) 2.2 colon closing the cum clause → ,; 2.4 no comma before the acc. and inf.
    **Apply:** `Ezra.4.19` la: `esset:` → `esset,`
    **Apply:** `Ezra.4.19` la: `est,` → `est`

30. **4:22** (punct) 2.3 colons before dependent nē and quod clauses → ,
    **Apply:** `Ezra.4.22` la: `fīat:` → `fīat,`
    **Apply:** `Ezra.4.22` la: `damnum:` → `damnum,`

31. **5:1** (punct) 2.4 no comma before et joining the two names; relative quō erant præditī closed
    **Apply:** `Ezra.5.1` la: `vāte, et` → `vāte et`
    **Apply:** `Ezra.5.1` la: `præditī` → `præditī,`

32. **5:2** (punct) 2.4 no comma between the joined subjects and their verb; one ablative absolute, no comma before -que
    **Apply:** `Ezra.5.2` la: `Salathiēlis,` → `Salathiēlis`
    **Apply:** `Ezra.5.2` la: `fīlius,` → `fīlius`
    **Apply:** `Ezra.5.2` la: `præsentibus,` → `præsentibus`

33. **5:6** (punct) 2.4 relative clause closed; no comma inside the joined subjects
    **Apply:** `Ezra.5.6` la: `Stharbōzanais,` → `Stharbōzanais`
    **Apply:** `Ezra.5.6` la: `mīsērunt` → `mīsērunt,`

34. **5:8** (punct) 2.4 vocative marked off; ruling 4B no comma in a short et … et pair
    **Apply:** `Ezra.5.8` la: `Scītō` → `Scītō,`
    **Apply:** `Ezra.5.8` la: `opus,` → `opus`

35. **5:11** (punct) 2.4 no comma before atque joining two participles sharing fuerat
    **Apply:** `Ezra.5.11` la: `fuerat,` → `fuerat`

36. **5:12** (punct) 2.4 no comma between subject and object
    **Apply:** `Ezra.5.12` la: `Deus,` → `Deus`

37. **6:3** (punct) 2.4 no comma before et joining subjects sharing patēret; 60/60 = Aramaic
    **Apply:** `Ezra.6.3` la: `sexāgintā,` → `sexāgintā`

38. **6:4** (punct) 2.4 no comma before et joining phrases; 2.2 colon leading into nothing → ;
    **Apply:** `Ezra.6.4` la: `ōrdinibus,` → `ōrdinibus`
    **Apply:** `Ezra.6.4` la: `lignī:` → `lignī;`

39. **6:7** (punct) 2.4 no comma before et joining two infinitives of sinite
    **Apply:** `Ezra.6.7` la: `fierī,` → `fierī`

40. **6:8** (punct) 2.4 ut clause marked off; colon before the dependent nē clause → ,
    **Apply:** `Ezra.6.8` la: `autem` → `autem,`
    **Apply:** `Ezra.6.8` la: `sūmptus:` → `sūmptus,`

41. **6:9** (punct) 2.2 verse-final colon before the dependent ut clause (6:10) → ,
    **Apply:** `Ezra.6.9` la: `subministrentur:` → `subministrentur,`

42. **6:11** (punct) 2.3 semicolon closing the relative quisquis clause → ,
    **Apply:** `Ezra.6.11` la: `immūtāverit;` → `immūtāverit,`

43. **6:13** (punct) 2.4 no comma inside the joined subjects
    **Apply:** `Ezra.6.13` la: `Stharbōzanais,` → `Stharbōzanais`

44. **6:14** (punct) 2.4 no comma before et joining the names; ruling 4B no comma in tum … tum
    **Apply:** `Ezra.6.14` la: `vāte,` → `vāte`
    **Apply:** `Ezra.6.14` la: `jussū,` → `jussū`

45. **6:16** (punct) 2.2 verse-final colon leading into nothing (6:17 ad quam…) → ;
    **Apply:** `Ezra.6.16` la: `lætitiā:` → `lætitiā;`

46. **6:17** (punct) 2.2 verse-final colon before the ablative absolute (6:18) → ,; numbers = Aramaic
    **Apply:** `Ezra.6.17` la: `Isrāēlīticārum:` → `Isrāēlīticārum,`

47. **6:18** (punct) 2.4 one ablative absolute, no comma before et inside it
    **Apply:** `Ezra.6.18` la: `cūriās,` → `cūriās`

48. **6:19** (punct) 2.2 verse-final colon leading into nothing (6:20 lūstrātīsque…) → ;
    **Apply:** `Ezra.6.19` la: `quārtā:` → `quārtā;`

49. **6:20** (punct) ruling 4B no commas in the tum … tum … et list; 2.2 verse-final colon → ;
    **Apply:** `Ezra.6.20` la: `exsulibus,` → `exsulibus`
    **Apply:** `Ezra.6.20` la: `cōnsanguineīs,` → `cōnsanguineīs`
    **Apply:** `Ezra.6.20` la: `immolārunt:` → `immolārunt;`

50. **6:21** (punct) 2.4 no comma before quam of tam … quam; 2.2 verse-final colon → ;
    **Apply:** `Ezra.6.21` la: `Isrāēlītæ,` → `Isrāēlītæ`
    **Apply:** `Ezra.6.21` la: `studiō:` → `studiō;`

51. **6:22** (punct) 2.3 semicolon before the dependent quod clause → ,
    **Apply:** `Ezra.6.22` la: `lætitiā;` → `lætitiā,`

52. **7:1** (punct) 2.4 ablative absolute marked off both sides; the participle phrase (ad Aharōnem … genus referēns, 7:5) opened after Esdrās
    **Apply:** `Ezra.7.1` la: `rēs` → `rēs,`
    **Apply:** `Ezra.7.1` la: `Esdrās` → `Esdrās,`

53. **7:11** (punct) 2.2 colon before the connecting relative → ; (the final colon announces the letter)
    **Apply:** `Ezra.7.11` la: `ērudītō:` → `ērudītō;`

54. **7:14** (punct) 2.2 verse-final colon → , (the ut clause runs on: nec sōlum … ferās, 7:15)
    **Apply:** `Ezra.7.14` la: `excutiās:` → `excutiās,`

55. **7:23** (punct) 2.3 colon before the dependent nē clause → ,
    **Apply:** `Ezra.7.23` la: `exhibeātur:` → `exhibeātur,`

56. **7:24** (punct) 2.4 no serial comma before et (A, B … et C)
    **Apply:** `Ezra.7.24` la: `dēditīciōrum,` → `dēditīciōrum`

57. **7:25** (punct) 2.4 vocative marked off
    **Apply:** `Ezra.7.25` la: `vērō` → `vērō,`

58. **7:26** (punct) 2.3 ; before the main clause after the quisquis clause → ,; ruling 4B, no commas in the short vel … vel list
    **Apply:** `Ezra.7.26` la: `pāruerit;` → `pāruerit,`
    **Apply:** `Ezra.7.26` la: `morte,` → `morte`
    **Apply:** `Ezra.7.26` la: `exsiliō,` → `exsiliō`
    **Apply:** `Ezra.7.26` la: `multātiōne,` → `multātiōne`

59. **7:28** (punct) 2.4 no comma before -que joining genitives of one noun; participle phrase marked off both sides
    **Apply:** `Ezra.7.28` la: `cōnsiliāriōrum,` → `cōnsiliāriōrum`
    **Apply:** `Ezra.7.28` la: `igitur` → `igitur,`

60. **8:15** (punct) 2.2 verse-final colon closing the cum clauses before the main verb mīsī (8:16) → ,
    **Apply:** `Ezra.8.15` la: `invēnissem:` → `invēnissem,`

61. **8:16** (punct) ruling 4B, no comma in the et … et pair of names; 2.2 verse-final colon before a new main clause (iīsque … dedī) → ;
    **Apply:** `Ezra.8.16` la: `Jojārībum,` → `Jojārībum`
    **Apply:** `Ezra.8.16` la: `prūdentēs:` → `prūdentēs;`

62. **8:22** (punct) 2.4 no comma before the infinitive or the acc. and inf.; 2.2 colon before nam → ;; colon inside the reported contrast → , (one acc. and inf. pair under dīxerāmus)
    **Apply:** `Ezra.8.22` la: `mē,` → `mē`
    **Apply:** `Ezra.8.22` la: `dēfenderent:` → `dēfenderent;`
    **Apply:** `Ezra.8.22` la: `dīxerāmus,` → `dīxerāmus`
    **Apply:** `Ezra.8.22` la: `juvārī:` → `juvārī,`

63. **8:23** (punct) 2.2 verse-final colon closing the cum clause before dēlēgī (8:24) → ,
    **Apply:** `Ezra.8.23` la: `impetrāssēmus:` → `impetrāssēmus,`

64. **8:25** (punct) 2.2 colon between the tum … tum members → , (phrases, not clauses)
    **Apply:** `Ezra.8.25` la: `prīncipibus:` → `prīncipibus,`

65. **8:28** (punct) 2.4 no comma before the acc. and inf. (the et … et members are clauses: their commas stay)
    **Apply:** `Ezra.8.28` la: `dēmōnstrāvī,` → `dēmōnstrāvī`

66. **8:30** (punct) 2.2 verse-final colon closing the cum clause before contendimus (8:31) → ,
    **Apply:** `Ezra.8.30` la: `recēpissent:` → `recēpissent,`

67. **8:32** (punct) 2.4 no comma before et joining two participle phrases in the postquam clause; 2.2 verse-final colon where the narrative goes on → . (8:33 begins a sentence)
    **Apply:** `Ezra.8.32` la: `adjūtī,` → `adjūtī`
    **Apply:** `Ezra.8.32` la: `fuimus:` → `fuimus.`

68. **8:33** (punct) 2.5 capital after 8:32's new full stop; 2.4 no serial comma before et
    **Apply:** `Ezra.8.33` la: `quārtō` → `Quārtō`
    **Apply:** `Ezra.8.33` la: `aurum,` → `aurum`

69. **8:36** (punct) 2.3 colon after the postquam clause → ,
    **Apply:** `Ezra.8.36` la: `sunt:` → `sunt,`

70. **9:1** (punct) 2.4 ablative absolute marked off; no comma before the acc. and inf. nor round its subject; no comma between the genitives and flāgitia
    **Apply:** `Ezra.9.1` la: `perāctīs` → `perāctīs,`
    **Apply:** `Ezra.9.1` la: `ostendērunt,` → `ostendērunt`
    **Apply:** `Ezra.9.1` la: `Isrāēlītās,` → `Isrāēlītās`
    **Apply:** `Ezra.9.1` la: `Lēvītās,` → `Lēvītās`
    **Apply:** `Ezra.9.1` la: `Amorræōrum,` → `Amorræōrum`

71. **9:4** (punct) postquam clause marked off both sides; verse-final colon before the main clause (9:5) → ,
    **Apply:** `Ezra.9.4` la: `ego` → `ego,`
    **Apply:** `Ezra.9.4` la: `sēdī:` → `sēdī,`

72. **9:5** (punct) colon leading into nothing → ;; no comma before et closing the list of ablative absolutes
    **Apply:** `Ezra.9.5` la: `surrēxī:` → `surrēxī;`
    **Apply:** `Ezra.9.5` la: `genibus,` → `genibus`

73. **9:7** (punct) no comma before et in the subject list nor between subject and the dative
    **Apply:** `Ezra.9.7` la: `rēgēs,` → `rēgēs`
    **Apply:** `Ezra.9.7` la: `sacerdōtēs,` → `sacerdōtēs`

74. **9:9** (punct) colon leading into nothing → ;; colon after the cum clause → , (note kept, before the comma)
    **Apply:** `Ezra.9.9` la: `servī:` → `servī;`
    **Apply:** `Ezra.9.9` la: `legit.\f*:` → `legit.\f*,`

75. **9:11** (punct) capital after 9:10's ? (connecting relative); no comma before the acc. and inf.
    **Apply:** `Ezra.9.11` la: `quī per` → `Quī per`
    **Apply:** `Ezra.9.11` la: `præcēperās,` → `præcēperās`

76. **9:12** (punct) colon before the dependent ut clause → ,
    **Apply:** `Ezra.9.12` la: `studērēmus:` → `studērēmus,`

77. **9:14** (punct) capital after ? (flag)
    **Apply:** `Ezra.9.14` la: `nōnne` → `Nōnne`

78. **10:1** (punct) dum clause marked off both sides; colon after it → ,
    **Apply:** `Ezra.10.1` la: `Intereā` → `Intereā,`
    **Apply:** `Ezra.10.1` la: `cōnfitētur:` → `cōnfitētur,`

79. **10:2** (punct) detached apposition opened; colon leading into nothing → ; before sed
    **Apply:** `Ezra.10.2` la: `Sechenīās` → `Sechenīās,`
    **Apply:** `Ezra.10.2` la: `dūxerimus:` → `dūxerimus;`

80. **10:3** (punct) no comma before the infinitive nor before et joining its objects; et … et short member; colon → ;
    **Apply:** `Ezra.10.3` la: `nostrō,` → `nostrō`
    **Apply:** `Ezra.10.3` la: `fēminās,` → `fēminās`
    **Apply:** `Ezra.10.3` la: `dominī,` → `dominī`
    **Apply:** `Ezra.10.3` la: `dēcrētum:` → `dēcrētum;`

81. **10:4** (punct) ; before nam; colon leading into nothing → . (new commands)
    **Apply:** `Ezra.10.4` la: `Surge,` → `Surge;`
    **Apply:** `Ezra.10.4` la: `rēfert: cōnfirmā` → `rēfert. Cōnfirmā`

82. **10:6** (punct) colon leading into nothing → ;
    **Apply:** `Ezra.10.6` la: `fīliī:` → `fīliī;`

83. **10:7** (punct) verse-final colon before the second ut clause (10:8, dependent) → ,
    **Apply:** `Ezra.10.7` la: `Hierosolymam:` → `Hierosolymam,`

84. **10:10** (punct) cum clause marked off both sides
    **Apply:** `Ezra.10.10` la: `sacerdōs` → `sacerdōs,`

85. **10:11** (punct) ruling 4B, no comma in the short et … et pair
    **Apply:** `Ezra.10.11` la: `nātiōnibus,` → `nātiōnibus`

86. **10:13** (punct) ; before nam
    **Apply:** `Ezra.10.13` la: `diēī:` → `diēī;`

87. **10:16** (punct) colons leading into nothing → ;; no comma before et joining the subjects; participle phrase marked off both sides
    **Apply:** `Ezra.10.16` la: `exsulēs:` → `exsulēs;`
    **Apply:** `Ezra.10.16` la: `sacerdōs,` → `sacerdōs`
    **Apply:** `Ezra.10.16` la: `prīmāriī:` → `prīmāriī;`
    **Apply:** `Ezra.10.16` la: `omnēs` → `omnēs,`

88. **10:18** (punct) verse-final colon before the relative clause of 10:19 → ,
    **Apply:** `Ezra.10.18` la: `Godolīās:` → `Godolīās,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

89. **10:12** (para) \p at the change of speaker (the assembly answers Ezra)
    **Apply:** `Ezra.10.12` la: `\v 12` → `\p \v 12`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

*Recommendation (Claude, 2026-12-15):* accept all 28 (items 90–117). Each follows a call already accepted in the earlier books: a paragraph where the NRSVue breaks, with letters and Ezra's prayer set off as quoted documents (1:2, 4:11, 7:12, 9:6); a new sentence for the summing *Quōrum* (2:57–58); brackets turned into commas (5:14, 6:2, 8:18); commas in a list of nouns with no *et* (4:9, 7:13, 10:5), where 1738's lack of commas makes the list hard to follow. 1:2 runs on in 2 Chr 36:23, but there the decree closes the book; here it opens a narrative, as the NRSVue sets it. Checked as printed and kept: 10:22 *Eliōnais* and 10:36 *Merēmōtus* (1738 538/1/102 and 539/1/30; 1573 canvas 311 prints *Elionais* and *Meremotus* too), 8:33 *Bennois*, 10:25 *Malcīās* and *Melchīās*, 10:33 *Mattanīās*. Left for Nathan: the 10:15 note gives one reading of an ambiguous Hebrew phrase (the KJV reads it as Castellio does).

90. **1:2** (para) 2.7 the decree set off as its own paragraph (NRSVue breaks at 2); edge since 2Chr 36:23 runs on
    **Apply:** `Ezra.1.2` la: `\v 2` → `\p \v 2`

91. **2:3** (para) 2.7 the list begins (NRSVue breaks here)
    **Apply:** `Ezra.2.3` la: `\v 3` → `\p \v 3`

92. **2:40** (para) 2.7 new section of the list, the Levites (NRSVue)
    **Apply:** `Ezra.2.40` la: `\v 40` → `\p \v 40`

93. **2:43** (para) 2.7 new section, the temple servants (NRSVue)
    **Apply:** `Ezra.2.43` la: `\v 43` → `\p \v 43`

94. **2:55** (para) 2.7 new section, Solomon's servants (NRSVue)
    **Apply:** `Ezra.2.55` la: `\v 55` → `\p \v 55`

95. **2:57** (punct) 2.2 colon leading into the summing relative of 58 → . (58 can open a sentence with Quōrum); goes with 2.58
    **Apply:** `Ezra.2.57` la: `Āmī:` → `Āmī.`

96. **2:58** (para,punct) 2.5 capital after the new full stop in 57; 2.7 the total set off (NRSVue)
    **Apply:** `Ezra.2.58` la: `\v 58 quōrum` → `\p \v 58 Quōrum`

97. **2:61** (punct) 2.2 colon leading into no speech/list (62 resumes with hī, inquam) → ; edge: anacoluthon, could stay
    **Apply:** `Ezra.2.61` la: `concesserat:` → `concesserat;`

98. **2:70** (para,punct) 4B short et-list without commas (high); 2.7 settlement set off (NRSVue) edge
    **Apply:** `Ezra.2.70` la: `\v 70` → `\p \v 70`
    **Apply:** `Ezra.2.70` la: `sacerdōtēs,` → `sacerdōtēs`
    **Apply:** `Ezra.2.70` la: `Lēvītæ,` → `Lēvītæ`
    **Apply:** `Ezra.2.70` la: `plēbejī, cantōrēsque,` → `plēbejī cantōrēsque`
    **Apply:** `Ezra.2.70` la: `jānitōrēs,` → `jānitōrēs`
    **Apply:** `Ezra.2.70` la: `dēditīciī,` → `dēditīciī`

99. **3:10** (para,punct) 2.2 colon closing the cum clause → , and ablative absolute marked off (high); 2.7 the ceremony set off (NRSVue breaks at 10) edge
    **Apply:** `Ezra.3.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Ezra.3.10` la: `Jōvæ:` → `Jōvæ,`
    **Apply:** `Ezra.3.10` la: `Jōvam` → `Jōvam,`
    **Apply:** `Ezra.3.10` la: `rēge` → `rēge,`

100. **3:11** (punct) 2.4 ablative absolute after Atque closed, not split; two objects joined by et; edge: the second ablative absolute (jaciendīs … fundāmentīs) marked off
    **Apply:** `Ezra.3.11` la: `bonitātem,` → `bonitātem`
    **Apply:** `Ezra.3.11` la: `clēmentiam,` → `clēmentiam`
    **Apply:** `Ezra.3.11` la: `laudātiōne` → `laudātiōne,`

101. **4:4** (para) 2.7 NRSVue breaks at 4:4, the Latin turns to the outcome (Ita factum est); 1738 no indent
    **Apply:** `Ezra.4.4` la: `\v 4` → `\p \v 4`

102. **4:9** (punct) 2.4 no comma before et in the series; the peoples set off as apposition to reliquī (edge: the list's joints)
    **Apply:** `Ezra.4.9` la: `scrība,` → `scrība`
    **Apply:** `Ezra.4.9` la: `societātis` → `societātis,`

103. **4:11** (para) 2.7 the letter set off as its own paragraph (NRSVue breaks at 4:11; as r1 at 1:2)
    **Apply:** `Ezra.4.11` la: `\v 11` → `\p \v 11`

104. **4:23** (para,punct) punct high: 2.4 no comma before et joining objects of apud, nor before the verb; colon closing the simul ac clause → ,; para edge: narrative resumes after the letter (NRSVue breaks)
    **Apply:** `Ezra.4.23` la: `\v 23` → `\p \v 23`
    **Apply:** `Ezra.4.23` la: `magistrum,` → `magistrum`
    **Apply:** `Ezra.4.23` la: `sociōs,` → `sociōs`
    **Apply:** `Ezra.4.23` la: `est:` → `est,`

105. **5:3** (para,punct) punct high: 2.1 indirect question (subjunctive) loses ?; 2.4 no commas between the joined subjects; para edge: new scene, NRSVue breaks at 5:3, 1738 no indent
    **Apply:** `Ezra.5.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Ezra.5.3` la: `prætor,` → `prætor`
    **Apply:** `Ezra.5.3` la: `Stharbōzanais,` → `Stharbōzanais`
    **Apply:** `Ezra.5.3` la: `reficerent?` → `reficerent.`

106. **5:14** (punct) colon between main clauses → ; (high); brackets round the relative → commas (edge)
    **Apply:** `Ezra.5.14` la: `fānō:` → `fānō;`
    **Apply:** `Ezra.5.14` la: `(quem` → `quem`
    **Apply:** `Ezra.5.14` la: `fēcerat,)` → `fēcerat,`

107. **6:2** (punct) brackets round the relative → commas (edge)
    **Apply:** `Ezra.6.2` la: `Ecbatanīs (quod` → `Ecbatanīs, quod`
    **Apply:** `Ezra.6.2` la: `prōvinciā,)` → `prōvinciā,`

108. **7:7** (para,punct) edge: \p (NRSVue breaks at 7:7, the Latin turns from Ezra to the journey; 1738 no indent); high: ruling 4B, no commas in the et … et list of single words
    **Apply:** `Ezra.7.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Ezra.7.7` la: `Isrāēlītārum,` → `Isrāēlītārum`
    **Apply:** `Ezra.7.7` la: `sacerdōtum,` → `sacerdōtum`
    **Apply:** `Ezra.7.7` la: `Lēvītārum,` → `Lēvītārum`
    **Apply:** `Ezra.7.7` la: `cantōrum,` → `cantōrum`

109. **7:12** (para) 2.7 the letter set off as its own paragraph (as r1 at 1:2, r2 at 4:11)
    **Apply:** `Ezra.7.12` la: `\v 12` → `\p \v 12`

110. **7:13** (punct) high: verse-final colon before the causal quandoquidem clause (7:14) → ,; edge: commas in the asyndetic list people, priests, Levites, as the Aramaic (1738 sacerdotum Leuitarum, no comma)
    **Apply:** `Ezra.7.13` la: `populī sacerdōtum` → `populī, sacerdōtum,`
    **Apply:** `Ezra.7.13` la: `proficīscātur:` → `proficīscātur,`

111. **8:18** (punct) paren flag: brackets round the ablative absolute → commas (2.7 Parentheses; edge by convention)
    **Apply:** `Ezra.8.18` la: `(hoc` → `hoc`
    **Apply:** `Ezra.8.18` la: `propitiō,)` → `propitiō,`

112. **8:35** (para) 2.7 NRSVue breaks at 8:35, the Latin turns to the sacrifices (new sentence, autem); 1738 no indent
    **Apply:** `Ezra.8.35` la: `\v 35` → `\p \v 35`

113. **9:6** (para,punct) edge: \p setting off the long prayer (NRSVue breaks at 9:6; as letters at 1:2, 4:11, 7:12); high: no comma before the infinitive complement; ; before nam
    **Apply:** `Ezra.9.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Ezra.9.6` la: `pudōre,` → `pudōre`
    **Apply:** `Ezra.9.6` la: `attollere:` → `attollere;`

114. **10:5** (punct) edge: comma after prīmāriōs (Hebrew: leading priests, Levites and all Israel; 1738 538/0/33–34 prints none), none before -que
    **Apply:** `Ezra.10.5` la: `prīmāriōs Lēvītās,` → `prīmāriōs, Lēvītās`

115. **10:9** (para,punct) edge: \p (NRSVue; the assembly, a new scene); high: ruling 4B, no comma in the short tum … tum pair
    **Apply:** `Ezra.10.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Ezra.10.9` la: `ipsam,` → `ipsam`

116. **10:23** (para) edge: \p (NRSVue; the list turns from priests to Levites)
    **Apply:** `Ezra.10.23` la: `\v 23` → `\p \v 23`

117. **10:25** (para) edge: \p (NRSVue; the list turns to the laymen)
    **Apply:** `Ezra.10.25` la: `\v 25` → `\p \v 25`
