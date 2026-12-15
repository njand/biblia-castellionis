# Esth: the final audit's changes

Built by `python -m pipeline audit Esth --proposals` from the readers' verses (`data/review/audit/Esth/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **9:30** (slip) S: adverb (courteously), Gaffiot offĭcĭōsē; officiōse is the adjective's vocative
    **Apply:** `Esth.9.30` la: `officiōse` → `officiōsē`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:4** (punct) 2.4 no comma before et joining two objects of one verb; 2.2 colon → ;
    **Apply:** `Esth.1.4` la: `opulentiam,` → `opulentiam`
    **Apply:** `Esth.1.4` la: `ostentāret:` → `ostentāret;`

3. **1:6** (punct) 2.4 no comma before et in a series A, B et C (twice)
    **Apply:** `Esth.1.6` la: `carbasea,` → `carbasea`
    **Apply:** `Esth.1.6` la: `speculārī,` → `speculārī`

4. **1:14** (punct) 2.4 no comma before et in the name list (the seven names checked against the Hebrew)
    **Apply:** `Esth.1.14` la: `Marsana,` → `Marsana`

5. **1:17** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Esth.1.17` la: `dīcētur,` → `dīcētur`

6. **1:18** (punct) 2.2 colon leading into nothing → ; (connecting relative); 2.4 no comma before et joining two objects
    **Apply:** `Esth.1.18` la: `proceribus:` → `proceribus;`
    **Apply:** `Esth.1.18` la: `pariet,` → `pariet`

7. **1:19** (punct) 2.4 vocative rēx marked off; colon after the sī clause → comma
    **Apply:** `Esth.1.19` la: `tibi rēx` → `tibi, rēx,`
    **Apply:** `Esth.1.19` la: `placet:` → `placet,`

8. **1:20** (punct) 2.2 colon after the ablative absolute and before the sīve clauses → commas
    **Apply:** `Esth.1.20` la: `pūblicātā:` → `pūblicātā,`
    **Apply:** `Esth.1.20` la: `conjugem:` → `conjugem,`

9. **1:22** (punct) 2.3 colon before the relative clause quibus → comma
    **Apply:** `Esth.1.22` la: `explicātās:` → `explicātās,`

10. **2:1** (punct) 2.4 colon closing the cum clause (main verb in 2:2) → comma
    **Apply:** `Esth.2.1` la: `recordārētur:` → `recordārētur,`

11. **2:3** (punct) 2.4 no comma between object and verb; 2.2 colon → ; between the long members of the ut clause (2:4 ac quæ … rēgnāret)
    **Apply:** `Esth.2.3` la: `ēlegantēs,` → `ēlegantēs`
    **Apply:** `Esth.2.3` la: `ministrāret:` → `ministrāret;`

12. **2:8** (punct) 2.4 no comma after cum before the ablative absolute (ruling 5A)
    **Apply:** `Esth.2.8` la: `cum,` → `cum`

13. **2:9** (punct) 2.4 colon closing the cum clause → comma; no comma before et joining two objects; 2.2 colon → ;
    **Apply:** `Esth.2.9` la: `probāvisset:` → `probāvisset,`
    **Apply:** `Esth.2.9` la: `eī,` → `eī`
    **Apply:** `Esth.2.9` la: `attribuit:` → `attribuit;`

14. **2:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Esth.2.14` la: `cūrātōris:` → `cūrātōris;`

15. **2:16** (punct) 2.4 colon closing the ubi clause (main verb in 2:17) → comma; tenth month and seventh year = Hebrew
    **Apply:** `Esth.2.16` la: `septimō:` → `septimō,`

16. **2:18** (punct) 2.2 colon leading into nothing → comma (-que joining a third main clause)
    **Apply:** `Esth.2.18` la: `est:` → `est,`

17. **2:19** (punct) 2.4 colon closing the cum clause → comma
    **Apply:** `Esth.2.19` la: `congregārentur:` → `congregārentur,`

18. **2:20** (punct) 2.2 colon leading into nothing → ; (connecting relative)
    **Apply:** `Esth.2.20` la: `Mardochæus:` → `Mardochæus;`

19. **2:22** (punct) 2.4 colon closing the ubi clause → comma; 2.3 ; between the two main clauses (new subject)
    **Apply:** `Esth.2.22` la: `Mardochæus:` → `Mardochæus,`
    **Apply:** `Esth.2.22` la: `indicāvit,` → `indicāvit;`

20. **3:1** (punct) 2.4 apposition closed (as 3:10 Āmānī, Amadāthæ fīliō, Agāgæō,); colon inside the ut clause (continued by Āmānemque … venerārentur, 3:2) → comma
    **Apply:** `Esth.3.1` la: `Agāgæum` → `Agāgæum,`
    **Apply:** `Esth.3.1` la: `conlocāret:` → `conlocāret,`

21. **3:2** (punct) 2.3 ; before the dependent quod clause → comma
    **Apply:** `Esth.3.2` la: `venerārentur;` → `venerārentur,`

22. **3:4** (punct) 2.4 indirect question marked off; no comma before the accusative and infinitive; 2.2 colon before enim → ;
    **Apply:** `Esth.3.4` la: `vidērent` → `vidērent,`
    **Apply:** `Esth.3.4` la: `persevērāret:` → `persevērāret;`
    **Apply:** `Esth.3.4` la: `enim,` → `enim`

23. **3:5** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive or before neque joining the two infinitives
    **Apply:** `Esth.3.5` la: `Āmān vidēns,` → `Āmān, vidēns`
    **Apply:** `Esth.3.5` la: `sē,` → `sē`

24. **3:7** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma before atque joining two nouns; numbers (first month, twelfth year, twelfth month) = Hebrew
    **Apply:** `Esth.3.7` la: `jaciendam:` → `jaciendam;`
    **Apply:** `Esth.3.7` la: `diēbus,` → `diēbus`

25. **3:8** (punct) 2.4 no comma between the infinitive subject and expedit (vocative keeps its commas)
    **Apply:** `Esth.3.8` la: `tolerārī,` → `tolerārī`

26. **3:9** (punct) 2.2 colon leading into nothing → ;; 10,000 talents = Hebrew
    **Apply:** `Esth.3.9` la: `intereant:` → `intereant;`

27. **3:10** (punct) 2.2 colon leading into nothing → comma (3:11 sēque … dīcit continues the sentence)
    **Apply:** `Esth.3.10` la: `trādit:` → `trādit,`

28. **3:12** (punct) 2.4 no comma after Itaque before the ablative absolute; colon leading into nothing → comma; ruling 4B no comma in the short vel … vel pair (as 1:22); 13th day of the first month = Hebrew
    **Apply:** `Esth.3.12` la: `Itaque,` → `Itaque`
    **Apply:** `Esth.3.12` la: `prīncipēs:` → `prīncipēs,`
    **Apply:** `Esth.3.12` la: `litterīs,` → `litterīs`

29. **3:14** (punct) 2.2 colon closing the ablative absolute (main verb in 3:15) → comma
    **Apply:** `Esth.3.14` la: `parātī:` → `parātī,`

30. **3:15** (punct) 2.3 ; before the dependent cum clause → comma
    **Apply:** `Esth.3.15` la: `est;` → `est,`

31. **4:1** (punct) 2.2 colon before the main clause after the postquam clause → ,
    **Apply:** `Esth.4.1` la: `Mardochæus:` → `Mardochæus,`

32. **4:2** (punct) ; before nam
    **Apply:** `Esth.4.2` la: `prōgredī:` → `prōgredī;`

33. **4:4** (punct) colons closing dependent clauses (postquam, cum) → , (the sentence runs into 4:5)
    **Apply:** `Esth.4.4` la: `nūntiātum:` → `nūntiātum,`
    **Apply:** `Esth.4.4` la: `accēpisset:` → `accēpisset,`

34. **4:5** (punct) indirect question loses ?; detached apposition marked off
    **Apply:** `Esth.4.5` la: `Athāchum` → `Athāchum,`
    **Apply:** `Esth.4.5` la: `foret?` → `foret.`

35. **4:7** (punct) no comma before -que joining objects of one verb; verse-final colon leading into nothing → ; (4:8 tum…)
    **Apply:** `Esth.4.7` la: `expōnit,` → `expōnit`
    **Apply:** `Esth.4.7` la: `Jūdæī:` → `Jūdæī;`

36. **4:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Esth.4.11` la: `prōvinciālēs,` → `prōvinciālēs`

37. **4:12** (para,punct) change of speaker (Mordecai answers; NRSVue Greek breaks here); ablative absolute closed by comma, not colon
    **Apply:** `Esth.4.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Esth.4.12` la: `renūntiātīs:` → `renūntiātīs,`

38. **4:13** (punct) no comma before the accusative and infinitive
    **Apply:** `Esth.4.13` la: `putāre,` → `putāre`

39. **4:14** (punct) colon after sī clause → ,; colon between main clauses → ;
    **Apply:** `Esth.4.14` la: `tacueris:` → `tacueris,`
    **Apply:** `Esth.4.14` la: `perībitis:` → `perībitis;`

40. **4:16** (punct) colons leading into nothing → ;
    **Apply:** `Esth.4.16` la: `abstineant:` → `abstineant;`
    **Apply:** `Esth.4.16` la: `conveniam:` → `conveniam;`

41. **5:6** (punct) capital after ?; colon → ;; no comma after ac before the nested clause
    **Apply:** `Esth.5.6` la: `nam` → `Nam`
    **Apply:** `Esth.5.6` la: `obtinēbis: ac,` → `obtinēbis; ac`

42. **5:9** (punct) participle phrase marked off; 4B neque list; no comma between participles sharing
    **Apply:** `Esth.5.9` la: `Āmān` → `Āmān,`
    **Apply:** `Esth.5.9` la: `gaudēns,` → `gaudēns`
    **Apply:** `Esth.5.9` la: `adsurgentem,` → `adsurgentem`

43. **5:10** (punct) colon → ;; participle phrase closed; no comma before et joining objects
    **Apply:** `Esth.5.10` la: `dissimulāvit:` → `dissimulāvit;`
    **Apply:** `Esth.5.10` la: `reversus` → `reversus,`
    **Apply:** `Esth.5.10` la: `suōs,` → `suōs`

44. **5:12** (punct) colon → ; before the relative connective
    **Apply:** `Esth.5.12` la: `mē:` → `mē;`

45. **5:14** (punct) no comma inside the subject
    **Apply:** `Esth.5.14` la: `uxor,` → `uxor`

46. **6:1** (punct) 2.4 cum clause marked off; colon → ; (relative connective)
    **Apply:** `Esth.6.1` la: `rēx` → `rēx,`
    **Apply:** `Esth.6.1` la: `esset:` → `esset,`
    **Apply:** `Esth.6.1` la: `commentāriōs:` → `commentāriōs;`

47. **6:2** (punct) 2.4 detached apposition marked off
    **Apply:** `Esth.6.2` la: `Tharis` → `Tharis,`

48. **6:3** (punct) 2.4 no comma before acc. + inf.; verse-final colon → comma (cum clause runs into 6:4)
    **Apply:** `Esth.6.3` la: `negāssent,` → `negāssent`
    **Apply:** `Esth.6.3` la: `cōnsecūtum:` → `cōnsecūtum,`

49. **6:5** (punct) 2.4 no comma before acc. + inf.
    **Apply:** `Esth.6.5` la: `famulī,` → `famulī`

50. **6:6** (para,punct) paragraph at change of speaker (Haman); 2.4 participle phrase marked off, no comma before acc. + inf. or comparative quam; colon → comma (sentence runs into 6:7)
    **Apply:** `Esth.6.6` la: `adficī?”` → `adficī?” \p`
    **Apply:** `Esth.6.6` la: `Āmān cōgitāns,` → `Āmān, cōgitāns`
    **Apply:** `Esth.6.6` la: `tribuere,` → `tribuere`
    **Apply:** `Esth.6.6` la: `sibi:` → `sibi,`

51. **6:9** (punct) 2.2 colon → ;
    **Apply:** `Esth.6.9` la: `proceribus:` → `proceribus;`

52. **6:13** (punct) 2.4 no comma before et joining words; 2.3 ; before/after dependent clauses → ,
    **Apply:** `Esth.6.13` la: `Zaresæ,` → `Zaresæ`
    **Apply:** `Esth.6.13` la: `esset;` → `esset,`
    **Apply:** `Esth.6.13` la: `cœpisset;` → `cœpisset,`

53. **7:1** (punct) 2.2 colon → comma (cum clause into 7:2)
    **Apply:** `Esth.7.1` la: `vēnissent:` → `vēnissent,`

54. **7:2** (punct) 2.2 colon → ;
    **Apply:** `Esth.7.2` la: `concēdētur:` → `concēdētur;`

55. **7:3** (para,punct) paragraph at change of speaker (Esther answers); 2.2 colon after sī clause → comma
    **Apply:** `Esth.7.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Esth.7.3` la: `placet:` → `placet,`

56. **7:4** (punct) 2.2 colons before/after dependent clauses → commas; 2.4 no comma before acc. + inf.
    **Apply:** `Esth.7.4` la: `dēderēmur:` → `dēderēmur,`
    **Apply:** `Esth.7.4` la: `ferrem:` → `ferrem,`
    **Apply:** `Esth.7.4` la: `esset,` → `esset`

57. **7:7** (punct) 2.2 colon → comma before participle phrase; 2.4 no comma before acc. + inf.
    **Apply:** `Esth.7.7` la: `remānsit: vidēns,` → `remānsit, vidēns`

58. **7:8** (punct) 2.4 participle phrases marked off on both sides
    **Apply:** `Esth.7.8` la: `rēx` → `rēx,`

59. **8:5** (punct) 2.2 colon after sī clauses → comma
    **Apply:** `Esth.8.5` la: `placeō:` → `placeō,`

60. **8:6** (punct) 2.5 capital after ? (a second question, not an alternative)
    **Apply:** `Esth.8.6` la: `meæne` → `Meæne`

61. **8:9** (punct) 2.4 ruling 4B: et … et of short phrases, no comma
    **Apply:** `Esth.8.9` la: `litterīs,` → `litterīs`

62. **8:10** (punct) 2.4 ruling 4B: vel … vel, no comma
    **Apply:** `Esth.8.10` la: `verēdīs,` → `verēdīs`

63. **8:11** (punct) 2.4 no comma before -que joining two infinitives of one verb
    **Apply:** `Esth.8.11` la: `coīre,` → `coīre`

64. **8:16** (punct) 2.4 ruling 4B: et … et of short phrases
    **Apply:** `Esth.8.16` la: `lūce,` → `lūce`
    **Apply:** `Esth.8.16` la: `gestiente,` → `gestiente`

65. **8:17** (punct) 2.2 colon → ;
    **Apply:** `Esth.8.17` la: `agēbant:` → `agēbant;`

66. **9:1** (punct) 2.4 no comma before the acc.+inf. fore; verse-final colon → , (the sentence runs into 9:2 coiērunt)
    **Apply:** `Esth.9.1` la: `hostēs,` → `hostēs`
    **Apply:** `Esth.9.1` la: `opprimendī:` → `opprimendī,`

67. **9:2** (punct) 2.4 no comma before et joining two phrases under one verb
    **Apply:** `Esth.9.2` la: `suās,` → `suās`

68. **9:3** (punct) 2.4 series A, B, C et D: no comma before et
    **Apply:** `Esth.9.3` la: `prætōrēs,` → `prætōrēs`

69. **9:4** (punct) 2.4 no comma before the acc.+inf. (the report's content)
    **Apply:** `Esth.9.4` la: `pervāserat,` → `pervāserat`

70. **9:6** (punct) 2.2 colon between main clauses (9:7-10 has its own verb occīdērunt) → ;
    **Apply:** `Esth.9.6` la: `hominēs:` → `hominēs;`

71. **9:9** (punct) 2.4 series: no comma before et
    **Apply:** `Esth.9.9` la: `Aridaim,` → `Aridaim`

72. **9:11** (punct) 2.2 colon after an ablative absolute → , (the final colon before the speech stays)
    **Apply:** `Esth.9.11` la: `occīsī:` → `occīsī,`

73. **9:13** (para,punct) para: change of speaker (Esther answers the king); 2.4 no comma before et joining two infinitives under liceat
    **Apply:** `Esth.9.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Esth.9.13` la: `facere,` → `facere`

74. **9:17** (punct) 2.3 colon after a cum clause → ,
    **Apply:** `Esth.9.17` la: `fēcissent:` → `fēcissent,`

75. **9:21** (punct) 2.4 no comma before et joining two objects of agere
    **Apply:** `Esth.9.21` la: `quārtum,` → `quārtum`

76. **9:22** (punct) 2.4 no comma before et joining phrases that share one verb (esset conversus; missitārent)
    **Apply:** `Esth.9.22` la: `gaudium,` → `gaudium`
    **Apply:** `Esth.9.22` la: `sēsē,` → `sēsē`

77. **9:25** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Esth.9.25` la: `rēx` → `rēx,`

78. **9:26** (punct) 2.4 no comma between the subject Jūdæī and its verb statuērunt (9:27); note checked, accurate and anchored
    **Apply:** `Esth.9.26` la: `Jūdæī,` → `Jūdæī`

79. **9:27** (punct) 4B et … et list of short members, -que joining subjects of one verb: no commas
    **Apply:** `Esth.9.27` la: `ipsī,` → `ipsī`
    **Apply:** `Esth.9.27` la: `posterī,` → `posterī`

80. **9:29** (punct) 2.4 detached apposition marked off (the comma before et otherwise splits two subjects)
    **Apply:** `Esth.9.29` la: `rēgīna` → `rēgīna,`

81. **9:31** (punct) 2.4 no commas round two agents of one participle; colon before the second quemadmodum clause → ,; 4B tum … tum; no comma between the prepositional phrase and its verb
    **Apply:** `Esth.9.31` la: `Jūdæō,` → `Jūdæō`
    **Apply:** `Esth.9.31` la: `rēgīnā, sancītum:` → `rēgīnā sancītum,`
    **Apply:** `Esth.9.31` la: `sē,` → `sē`
    **Apply:** `Esth.9.31` la: `suōs,` → `suōs`
    **Apply:** `Esth.9.31` la: `querēlās,` → `querēlās`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

82. **5:7** (para) change of speaker (Esther answers)
    **Apply:** `Esth.5.7` la: `\v 7` → `\p \v 7`

83. **7:6** (para) paragraph at change of speaker (Esther answers the king)
    **Apply:** `Esth.7.6` la: `\v 6` → `\p \v 6`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

*Recommendation (Claude, 2026-12-15):* accept all 19 (items 84–102). Each follows a call accepted in the earlier books: paragraphs where the NRSVue breaks (1:5, 1:21, 6:14, 9:16) and where a Greek addition begins or the Hebrew text resumes (4:17, 5:2, 8:13, 10:3); the letters of 3:13 and 8:12 and the prayers of 4:17 quoted and divided as the NRSVue divides Additions B, C and E; brackets turned into commas where they hold a relative or an ablative absolute the sentence could lose (1:9, 3:6, 4:17, 8:12, 10:3) and kept at 8:1, where commas would pile up. 5:4 keeps Castellio's comma after *quod* against the nested-clause rule, so it is not read as *quodsī*. Checked and kept: the 3:13 letter's *decimō tertiō* (1738 609/0/49 *decimo tertio die mensis duodeci-*), the Hebrew's 13th where Brenton's Greek has the 14th, no note. No paragraph at 5:3 (Castellio's sentence runs on from 5:2); *Bibliothēcam* at 10:3 left as it stands (a reader asked whether it should be lowercase, and wrote no row).

84. **1:5** (para) 2.7 new feast and time (Eō exāctō spatiō); the NRSVue breaks here
    **Apply:** `Esth.1.5` la: `\v 5` → `\p \v 5`

85. **1:9** (punct) 2.4 cum clause marked off, colon → comma before the main verb (high); no comma before et in the name list (high); edge: the two bracketed relative clauses → commas
    **Apply:** `Esth.1.9` la: `rēx` → `rēx,`
    **Apply:** `Esth.1.9` la: `exhilarāsset:` → `exhilarāsset,`
    **Apply:** `Esth.1.9` la: `Zētharī,` → `Zētharī`
    **Apply:** `Esth.1.9` la: `(quōrum` → `quōrum`
    **Apply:** `Esth.1.9` la: `ūtēbātur,)` → `ūtēbātur,`
    **Apply:** `Esth.1.9` la: `(quæ` → `quæ`
    **Apply:** `Esth.1.9` la: `habēbat,)` → `habēbat,`

86. **1:21** (para) 2.7 the narrative resumes after Memucan's speech; the NRSVue breaks here
    **Apply:** `Esth.1.21` la: `\v 21` → `\p \v 21`

87. **3:6** (punct) bracketed relative clause → commas (edge, per the convention)
    **Apply:** `Esth.3.6` la: `(quōs` → `quōs`
    **Apply:** `Esth.3.6` la: `intellēxerat,)` → `intellēxerat,`

88. **3:13** (punct,para) high: apposition list closed (mulierēs,); colons closing cum clauses and before the final ut → commas; no comma before et joining two objects (dominātum et); no comma after et before a gerund or adjective phrase (et rēgnum …, et nostrīs …); no comma before the accusative and infinitive (dēmōnstrāvit omnibus…, perspectum sit hanc…). edge: the letter split into three paragraphs as the NRSVue's Addition B (intent / Haman's report / the command), each reopened with “ (all under 250 words together, so optional)
    **Apply:** `Esth.3.13` la: `mulierēs` → `mulierēs,`
    **Apply:** `Esth.3.13` la: `dominātum,` → `dominātum`
    **Apply:** `Esth.3.13` la: `essem:` → `essem,`
    **Apply:** `Esth.3.13` la: `et, rēgnum` → `et rēgnum`
    **Apply:** `Esth.3.13` la: `Quæ` → `\p “Quæ`
    **Apply:** `Esth.3.13` la: `interrogāvissem:` → `interrogāvissem,`
    **Apply:** `Esth.3.13` la: `dēmōnstrāvit,` → `dēmōnstrāvit`
    **Apply:** `Esth.3.13` la: `Cum igitur` → `\p “Cum igitur`
    **Apply:** `Esth.3.13` la: `sit, hanc` → `sit hanc`
    **Apply:** `Esth.3.13` la: `et, nostrīs` → `et nostrīs`
    **Apply:** `Esth.3.13` la: `adsequātur:` → `adsequātur,`
    **Apply:** `Esth.3.13` la: `annī:` → `annī,`

89. **4:17** (para,punct) para: \p where Addition C begins (Deumque, NRSVue 13:8) and at Esther (Et Estēra rēgīna, NRSVue 14:1); brackets round the abl. abs. → commas (paren flag); participle phrases marked off; acc.+inf. commas off; nēque list 4B; colons → ; or , (nēdum ut dependent); Greek new sentences at Neque ego (Καὶ οὐκ ἔφαγεν) and Exaudī (Ὁ Θεὸς … εἰσάκουσον): edge for the bracket, nēdum and the two full stops
    **Apply:** `Esth.4.17` la: `Deumque tot` → `\p Deumque, tot`
    **Apply:** `Esth.4.17` la: `est:` → `est;`
    **Apply:** `Esth.4.17` la: `est quī` → `est, quī`
    **Apply:** `Esth.4.17` la: `contumēliā,` → `contumēliā`
    **Apply:** `Esth.4.17` la: `superbiā,` → `superbiā`
    **Apply:** `Esth.4.17` la: `adōrārem: nēdum,` → `adōrārem, nēdum`
    **Apply:** `Esth.4.17` la: `redēmistī:` → `redēmistī;`
    **Apply:** `Esth.4.17` la: `estō:` → `estō;`
    **Apply:** `Esth.4.17` la: `Domine:` → `Domine;`
    **Apply:** `Esth.4.17` la: `querēbantur.` → `querēbantur. \p`
    **Apply:** `Esth.4.17` la: `rēgīna` → `rēgīna,`
    **Apply:** `Esth.4.17` la: `cōnfūgit:` → `cōnfūgit;`
    **Apply:** `Esth.4.17` la: `adflīctāvit:` → `adflīctāvit;`
    **Apply:** `Esth.4.17` la: `es, succurre` → `es; succurre`
    **Apply:** `Esth.4.17` la: `manūs:` → `manūs,`
    **Apply:** `Esth.4.17` la: `illī nostræ` → `illī, nostræ`
    **Apply:** `Esth.4.17` la: `(manibus` → `manibus`
    **Apply:** `Esth.4.17` la: `īnsertīs,)` → `īnsertīs,`
    **Apply:** `Esth.4.17` la: `sunt,` → `sunt`
    **Apply:** `Esth.4.17` la: `sunt;` → `sunt,`
    **Apply:** `Esth.4.17` la: `dērīdeant:` → `dērīdeant;`
    **Apply:** `Esth.4.17` la: `ipsīus,` → `ipsīus`
    **Apply:** `Esth.4.17` la: `perniciem:` → `perniciem;`
    **Apply:** `Esth.4.17` la: `cognitiōnem: scīs, mē` → `cognitiōnem: scīs mē`
    **Apply:** `Esth.4.17` la: `ōdisse,` → `ōdisse`
    **Apply:** `Esth.4.17` la: `incircumcīsōrum,` → `incircumcīsōrum`
    **Apply:** `Esth.4.17` la: `Tū scīs, mē` → `Tū scīs mē`
    **Apply:** `Esth.4.17` la: `cōgī:` → `cōgī;`
    **Apply:** `Esth.4.17` la: `pannum:` → `pannum;`
    **Apply:** `Esth.4.17` la: `quiēscō: neque` → `quiēscō. Neque`
    **Apply:** `Esth.4.17` la: `bibī:` → `bibī;`
    **Apply:** `Esth.4.17` la: `potentissime: exaudī` → `potentissime. Exaudī`

90. **5:1** (punct) abl. abs. and participle phrases marked off; colons → ; (and , before the ut clause's second verb); the king's words: edge (Accēde a sentence of its own)
    **Apply:** `Esth.5.1` la: `supplicātiōne` → `supplicātiōne,`
    **Apply:** `Esth.5.1` la: `induit:` → `induit;`
    **Apply:** `Esth.5.1` la: `innītēbātur:` → `innītēbātur;`
    **Apply:** `Esth.5.1` la: `Ipsa` → `Ipsa,`
    **Apply:** `Esth.5.1` la: `hilarī,` → `hilarī`
    **Apply:** `Esth.5.1` la: `Rēx` → `Rēx,`
    **Apply:** `Esth.5.1` la: `conlāberētur:` → `conlāberētur,`
    **Apply:** `Esth.5.1` la: `frāter,` → `frāter;`
    **Apply:** `Esth.5.1` la: `animō:` → `animō;`
    **Apply:** `Esth.5.1` la: `moriēre:` → `moriēre;`
    **Apply:** `Esth.5.1` la: `est: accēde.”` → `est. Accēde.”`

91. **5:2** (para,punct) \p before Cui illa (change of speaker, high); \p at 5:2 where the NRSVue breaks (15:11, the scepter): edge; ; before nam
    **Apply:** `Esth.5.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Esth.5.2` la: `inquit.` → `inquit. \p`
    **Apply:** `Esth.5.2` la: `tuī:` → `tuī;`

92. **5:4** (para,punct) change of speaker (high); vocative rēx marked off; Castellio's comma after quod kept against the nested-clause rule so it is not read as quodsī (edge)
    **Apply:** `Esth.5.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Esth.5.4` la: `tibi rēx` → `tibi, rēx,`

93. **5:8** (punct) vocative rēx marked off; no comma before et (shared verb), tū rēx read as apposition (edge)
    **Apply:** `Esth.5.8` la: `tibi rēx` → `tibi, rēx,`
    **Apply:** `Esth.5.8` la: `tū rēx,` → `tū rēx`

94. **5:11** (punct) no comma before et in A, B et C; colon before the indirect questions (still objects of expōnit) → , (edge); participles sharing esset
    **Apply:** `Esth.5.11` la: `dīvitiās,` → `dīvitiās`
    **Apply:** `Esth.5.11` la: `expōnit:` → `expōnit,`
    **Apply:** `Esth.5.11` la: `ēvectus,` → `ēvectus`

95. **6:14** (para) para: NRSVue begins a new section here (eunuchs fetch Haman to the banquet); 7:1 keeps 1738's ¶
    **Apply:** `Esth.6.14` la: `\v 14` → `\p \v 14`

96. **7:9** (para,punct) paragraph at change of speaker (Harbona), apposition marked off: high; edge: comma before acc. + inf. explaining hoc → colon (or drop it)
    **Apply:** `Esth.7.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Esth.7.9` la: `Harbōna` → `Harbōna,`
    **Apply:** `Esth.7.9` la: `spadōnum` → `spadōnum,`
    **Apply:** `Esth.7.9` la: `scītō,` → `scītō:`

97. **8:1** (punct) apposition marked off (high); edge: bracketed nam aside kept (commas would pile up), its comma moved outside the bracket
    **Apply:** `Esth.8.1` la: `Āmānis` → `Āmānis,`
    **Apply:** `Esth.8.1` la: `intrōductō,` → `intrōductō`
    **Apply:** `Esth.8.1` la: `necessitūdō,)` → `necessitūdō),`

98. **8:12** (para,punct) high: relatives, participle and sī clause marked off, apposition Āmān, Amadāthæ fīlius, colons → ; or , (2.2), no comma before acc. + inf. or after Sed before the abl. abs., tum … tum (ruling 4B) with its relative marked off; edge: paragraphs after the greeting and at Itaque (NRSVue E 2, E 17), the two bracketed relatives → commas
    **Apply:** `Esth.8.12` la: `et iīs quī` → `et iīs, quī`
    **Apply:** `Esth.8.12` la: `Multī` → `\p “Multī,`
    **Apply:** `Esth.8.12` la: `ōrnātī` → `ōrnātī,`
    **Apply:** `Esth.8.12` la: `mōliuntur:` → `mōliuntur;`
    **Apply:** `Esth.8.12` la: `(quibus` → `quibus`
    **Apply:** `Esth.8.12` la: `commissæ,)` → `commissæ,`
    **Apply:** `Esth.8.12` la: `iīs sī` → `iīs, sī`
    **Apply:** `Esth.8.12` la: `quæ ante` → `quæ, ante`
    **Apply:** `Esth.8.12` la: `proficīscī:` → `proficīscī,`
    **Apply:** `Esth.8.12` la: `Āmān Amadāthæ` → `Āmān, Amadāthæ`
    **Apply:** `Esth.8.12` la: `gereret:` → `gereret,`
    **Apply:** `Esth.8.12` la: `spērābat,` → `spērābat`
    **Apply:** `Esth.8.12` la: `Itaque` → `\p “Itaque`
    **Apply:** `Esth.8.12` la: `Sed,` → `Sed`
    **Apply:** `Esth.8.12` la: `(ā` → `ā`
    **Apply:** `Esth.8.12` la: `sunt,)` → `sunt,`
    **Apply:** `Esth.8.12` la: `nōbīs, tum iīs quī` → `nōbīs tum iīs, quī`
    **Apply:** `Esth.8.12` la: `salūtis:` → `salūtis;`
    **Apply:** `Esth.8.12` la: `autem,` → `autem`
    **Apply:** `Esth.8.12` la: `fuerit:` → `fuerit,`

99. **8:13** (para,quote,punct) edge: paragraph where the Hebrew text resumes (NRSVue sets 8:13 apart, still inside the letter's quotation), reopened “; 2.4 no comma before the infinitive (high)
    **Apply:** `Esth.8.13` la: `\v 13 Atque` → `\p \v 13 “Atque`
    **Apply:** `Esth.8.13` la: `parātī,` → `parātī`

100. **9:12** (punct) flag after ?: capital Et (new sentence, high); colon before quid → . (edge: the question is a new sentence, as the NRSVue); no comma after et before the nested relative
    **Apply:** `Esth.9.12` la: `fīliōs: quid` → `fīliōs. Quid`
    **Apply:** `Esth.9.12` la: `et tamen` → `Et tamen`
    **Apply:** `Esth.9.12` la: `et,` → `et`

101. **9:16** (para,punct) para (edge): NRSVue breaks here, the scene turns from Susa to the provinces; 2.4 no comma between the prepositional phrase and its verb (high)
    **Apply:** `Esth.9.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Esth.9.16` la: `cōnsequendō,` → `cōnsequendō`

102. **10:3** (punct,para) edge: vir magnus, in aulā rēgiā adsectātor (Greek μέγας θεραπεύων ἐν τῇ αὐλῇ; the phrase recurs below as in aulā rēgiā adsectātor); edge: \p at Tum experrēctus (NRSVue breaks at the waking, A 11.12); edge: the paren flag, bracketed relative → commas, as the brief. High: series and shared-verb commas off (terræ mōtus et; lūmen sōlemque et; quandō et); colon → ; before ortāque and comma after its ablative absolute; colons → , before main clauses (id memoriæ, intellēxit); no comma before acc.+inf. eōs parāre; apposition Gabathā et Tharrā marked off; Rēx, habitā …; Deus, suōrum memor,; no comma between Annō … Cleopatræ and intulit, nor between subject fīlius and object
    **Apply:** `Esth.10.3` la: `magnus` → `magnus,`
    **Apply:** `Esth.10.3` la: `rēgiā,` → `rēgiā`
    **Apply:** `Esth.10.3` la: `mōtus,` → `mōtus`
    **Apply:** `Esth.10.3` la: `abundāns:` → `abundāns;`
    **Apply:** `Esth.10.3` la: `sōle humilēs` → `sōle, humilēs`
    **Apply:** `Esth.10.3` la: `cōnfēcērunt.` → `cōnfēcērunt. \p`
    **Apply:** `Esth.10.3` la: `statuerat:` → `statuerat,`
    **Apply:** `Esth.10.3` la: `Tharrā` → `Tharrā,`
    **Apply:** `Esth.10.3` la: `spadōnibus aulæ custōdibus` → `spadōnibus, aulæ custōdibus,`
    **Apply:** `Esth.10.3` la: `perscrūtātus: intellēxit,` → `perscrūtātus, intellēxit`
    **Apply:** `Esth.10.3` la: `Rēx` → `Rēx,`
    **Apply:** `Esth.10.3` la: `lūmen, sōlemque,` → `lūmen sōlemque`
    **Apply:** `Esth.10.3` la: `Deus suōrum` → `Deus, suōrum`
    **Apply:** `Esth.10.3` la: `quandō,` → `quandō`
    **Apply:** `Esth.10.3` la: `Cleopatræ,` → `Cleopatræ`
    **Apply:** `Esth.10.3` la: `Dōsitheus (quī` → `Dōsitheus, quī`
    **Apply:** `Esth.10.3` la: `ferēbat)` → `ferēbat,`
    **Apply:** `Esth.10.3` la: `fīlius, positam` → `fīlius positam`
