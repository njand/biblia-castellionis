# 2Kgs: the final audit's changes

Built by `python -m pipeline audit 2Kgs --proposals` from the readers' verses (`data/review/audit/2Kgs/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **25:25** (slip) S: Godoliamque lacks the macron of Godolīam (22, 23; printed Godoliamque)
    **Apply:** `2Kgs.25.25` la: `Godoliamque` → `Godolīamque`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:2** (punct) 2.4 participle and cum clause marked off; 2.2 colon before the main clause → ,
    **Apply:** `2Kgs.1.2` la: `autem` → `autem,`
    **Apply:** `2Kgs.1.2` la: `ægrōtāret:` → `ægrōtāret,`

3. **1:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.1.5` la: `illum:` → `illum;`

4. **1:8** (para,punct) 2.7 change of speaker twice (messengers, then the king); 2.2 colon after inquit leading into narrative → . (1:9 a new sentence)
    **Apply:** `2Kgs.1.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Kgs.1.8` la: `cīnctīs.”` → `cīnctīs.” \p`
    **Apply:** `2Kgs.1.8` la: `inquit:` → `inquit.`

5. **1:10** (para,punct) 2.7 change of speaker (Elijah answers the captain); 2.4 participle phrase marked off
    **Apply:** `2Kgs.1.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Kgs.1.10` la: `Atque ignis dē` → `Atque ignis, dē`
    **Apply:** `2Kgs.1.10` la: `dēlāpsus` → `dēlāpsus,`

6. **1:12** (para,punct) 2.7 change of speaker; 2.4 participle phrase marked off both sides
    **Apply:** `2Kgs.1.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Kgs.1.12` la: `dīvīnus dē` → `dīvīnus, dē`

7. **1:13** (punct) 2.2 colon before a new sentence (connective quī) → .; 2.3 ; before the main clause → ,; postquam clause marked off
    **Apply:** `2Kgs.1.13` la: `mīsit: quī tertius` → `mīsit. Quī tertius,`
    **Apply:** `2Kgs.1.13` la: `pervēnit;` → `pervēnit,`

8. **1:14** (punct) 2.4 no comma before -que joining two objects; 2.2 colon after the cum clause → ,
    **Apply:** `2Kgs.1.14` la: `semicenturiōnēs,` → `semicenturiōnēs`
    **Apply:** `2Kgs.1.14` la: `cōnfēcerit:` → `cōnfēcerit,`

9. **1:16** (punct) 2.3 ; before the dependent perinde ac sī → ,; 2.2 colon before the main clause → ,
    **Apply:** `2Kgs.1.16` la: `nūntiōs;` → `nūntiōs,`
    **Apply:** `2Kgs.1.16` la: `esset:` → `esset,`

10. **1:17** (punct) 2.2 colon between clauses with new subject → ;; colon before the quoniam clause → ,
    **Apply:** `2Kgs.1.17` la: `est:` → `est;`
    **Apply:** `2Kgs.1.17` la: `rēgis:` → `rēgis,`

11. **2:1** (punct) 2.2 colon after the cum clause → ,
    **Apply:** `2Kgs.2.1` la: `cælum:` → `cælum,`

12. **2:3** (para,punct) 2.4 no comma before the acc. and inf.; 2.7 change of speaker (Elisha answers)
    **Apply:** `2Kgs.2.3` la: `“Scīsne,` → `“Scīsne`
    **Apply:** `2Kgs.2.3` la: `īrī?”` → `īrī?” \p`

13. **2:5** (punct) 2.4 no comma before an acc. and inf. (twice)
    **Apply:** `2Kgs.2.5` la: `sciatne,` → `sciatne`
    **Apply:** `2Kgs.2.5` la: `respondet,` → `respondet`

14. **2:6** (para,punct) 2.7 new exchange, NRSVue breaks; 2.4 ut clause marked off both sides
    **Apply:** `2Kgs.2.6` la: `\v 6` → `\p \v 6`
    **Apply:** `2Kgs.2.6` la: `Ēlīæ` → `Ēlīæ,`

15. **2:7** (punct) 2.4 no comma before et joining two participles of one ablative absolute
    **Apply:** `2Kgs.2.7` la: `secūtīs,` → `secūtīs`

16. **2:10** (para,punct) 2.7 change of speaker (Elijah); 2.2 colon before the contrast sīn minus → ;
    **Apply:** `2Kgs.2.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Kgs.2.10` la: `continget:` → `continget;`

17. **2:11** (punct) 2.4 no comma before et/-que joining phrases that share one construction (three places)
    **Apply:** `2Kgs.2.11` la: `ambulantibus,` → `ambulantibus`
    **Apply:** `2Kgs.2.11` la: `igneum,` → `igneum`
    **Apply:** `2Kgs.2.11` la: `Elisæō,` → `Elisæō`

18. **2:12** (punct) 2.2 colon after the cum clause → ,
    **Apply:** `2Kgs.2.12` la: `cerneret:` → `cerneret,`

19. **2:14** (punct) 2.2 colon after the cum clause → ,
    **Apply:** `2Kgs.2.14` la: `percussisset:` → `percussisset,`

20. **2:15** (punct) 2.4 no comma before the acc. and inf.; 2.2 colon between clauses → ;; colon after the cum clause → , (main verb in 16)
    **Apply:** `2Kgs.2.15` la: `dīxērunt,` → `dīxērunt`
    **Apply:** `2Kgs.2.15` la: `īnsēdisse:` → `īnsēdisse;`
    **Apply:** `2Kgs.2.15` la: `habuissent:` → `habuissent,`

21. **2:16** (punct) 2.4 cum clause marked off both sides after the subject
    **Apply:** `2Kgs.2.16` la: `Ille` → `Ille,`

22. **2:18** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.2.18` la: `dēmōnstrāvit,` → `dēmōnstrāvit`

23. **2:19** (punct) 2.4 no comma before the acc. and inf.; et … et short pair; 2.2 colon after the cum clause → , (main verb in 20)
    **Apply:** `2Kgs.2.19` la: `ostendissent,` → `ostendissent`
    **Apply:** `2Kgs.2.19` la: `vitiōsam,` → `vitiōsam`
    **Apply:** `2Kgs.2.19` la: `sterilem:` → `sterilem,`

24. **2:21** (punct) 2.4 no comma before the acc. and inf.; vel … vel short pair
    **Apply:** `2Kgs.2.21` la: `Jōva,` → `Jōva`
    **Apply:** `2Kgs.2.21` la: `deinceps,` → `deinceps`

25. **2:23** (punct) 2.2 colon after the cum clause → ,; 2.4 vocatives marked off
    **Apply:** `2Kgs.2.23` la: `cōnferret:` → `cōnferret,`
    **Apply:** `2Kgs.2.23` la: `“Ascende` → `“Ascende,`
    **Apply:** `2Kgs.2.23` la: `ascende` → `ascende,`

26. **2:24** (punct) 2.2 colon between main clauses (new subject) → ;; 2.4 participle phrase marked off both sides
    **Apply:** `2Kgs.2.24` la: `est:` → `est;`
    **Apply:** `2Kgs.2.24` la: `ursæ` → `ursæ,`

27. **3:1** (punct) 2.2 colon leading into nothing → ; (as settled 1 Kgs 16:29)
    **Apply:** `2Kgs.3.1` la: `rēgis:` → `rēgis;`

28. **3:2** (punct) 2.3 colon before the dependent quamquam phrase → ,; ; before nam
    **Apply:** `2Kgs.3.2` la: `Jōvam:` → `Jōvam,`
    **Apply:** `2Kgs.3.2` la: `parentēs:` → `parentēs;`

29. **3:4** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Kgs.3.4` la: `mīllia,` → `mīllia`

30. **3:7** (punct) 2.4 no comma before the acc. and inf.; 2.2 verse-final colon leading into nothing → ; (3:8 goes on with quæsīvitque)
    **Apply:** `2Kgs.3.7` la: `significārent,` → `significārent`
    **Apply:** `2Kgs.3.7` la: `futūrōs:` → `futūrōs;`

31. **3:8** (punct,para) 2.1 true indirect question loses ?; 2.7 direct reply to reported speech = change of speaker
    **Apply:** `2Kgs.3.8` la: `proficīscerentur?` → `proficīscerentur. \p`

32. **3:9** (punct) 2.4 et … et list of single words without commas; 2.3 colon before the main clause after the cum clause → ,
    **Apply:** `2Kgs.3.9` la: `Isrāēlītārum,` → `Isrāēlītārum`
    **Apply:** `2Kgs.3.9` la: `circuīvissent:` → `circuīvissent,`

33. **3:11** (para,punct) 2.7 change of speaker twice (Jehoshaphat after the king of Israel; the servant); 2.4 detached apposition marked off
    **Apply:** `2Kgs.3.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Kgs.3.11` la: `scīscitēmur?”` → `scīscitēmur?” \p`
    **Apply:** `2Kgs.3.11` la: `Elisæus` → `Elisæus,`

34. **3:12** (para,punct) 2.7 change of speaker; 2.4 et … et list of short phrases without commas
    **Apply:** `2Kgs.3.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Kgs.3.12` la: `Isrāēlītārum,` → `Isrāēlītārum`

35. **3:15** (punct) 2.4 participle phrase marked off
    **Apply:** `2Kgs.3.15` la: `agitātus` → `agitātus,`

36. **3:16** (punct) 2.4 no comma before the acc. and inf.; 2.2 ; before namque (3:17)
    **Apply:** `2Kgs.3.16` la: `Jōva,` → `Jōva`
    **Apply:** `2Kgs.3.16` la: `fossās:` → `fossās;`

37. **3:17** (punct) 2.4 neque … neque list of short phrases without commas (the ablative absolute stays marked off)
    **Apply:** `2Kgs.3.17` la: `vōbīs,` → `vōbīs`

38. **3:20** (punct) 2.3 colon before the dependent ut clause → ,
    **Apply:** `2Kgs.3.20` la: `aqua:` → `aqua,`

39. **3:23** (punct) 2.4 no comma before the acc. and inf.; the participle phrase closed by a comma, not a colon
    **Apply:** `2Kgs.3.23` la: `ratīque,` → `ratīque`
    **Apply:** `2Kgs.3.23` la: `rēgum,` → `rēgum`
    **Apply:** `2Kgs.3.23` la: `perēmisse:` → `perēmisse,`

40. **3:24** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.3.24` la: `fugantque:` → `fugantque;`

41. **3:25** (punct) 2.2 verse-final colon: the cum clause depends on 3:26's main clause → ,
    **Apply:** `2Kgs.3.25` la: `reliquī:` → `reliquī,`

42. **4:1** (punct) 2.4 no comma before the acc. and inf.; colon before an apposition → ,
    **Apply:** `2Kgs.4.1` la: `commemorābat,` → `commemorābat`
    **Apply:** `2Kgs.4.1` la: `mortuum:` → `mortuum,`

43. **4:2** (punct) 2.1 true indirect questions lose ?; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.4.2` la: `habēret? respondit,` → `habēret, respondit`

44. **4:5** (punct) 2.4 participle phrase marked off
    **Apply:** `2Kgs.4.5` la: `Illa` → `Illa,`

45. **4:6** (punct) 2.2 colon before sed → ;
    **Apply:** `2Kgs.4.6` la: `suggerat:` → `suggerat;`

46. **4:8** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Kgs.4.8` la: `erat:` → `erat;`

47. **4:9** (punct) 2.4 no comma before the infinitive / acc. and inf.
    **Apply:** `2Kgs.4.9` la: `dēmōnstrat,` → `dēmōnstrat`

48. **4:10** (punct) 2.4 et … et list of single words without commas; no comma after ut before the nested clause
    **Apply:** `2Kgs.4.10` la: `mēnsam,` → `mēnsam`
    **Apply:** `2Kgs.4.10` la: `sellam,` → `sellam`
    **Apply:** `2Kgs.4.10` la: `ut,` → `ut`

49. **4:11** (para,punct) 2.7 new time (Quōdam diē), NRSVue breaks at 11; 2.2 verse-final colon before the main clause (4:12 jussit) → ,
    **Apply:** `2Kgs.4.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Kgs.4.11` la: `cubāret:` → `cubāret,`

50. **4:12** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.12` la: `vocāret:` → `vocāret;`

51. **4:13** (punct) 2.1 true indirect questions lose ? (flag: rēgemne after ?); 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.4.13` la: `habēret? rēgemne` → `habēret, rēgemne`
    **Apply:** `2Kgs.4.13` la: `habēret? Illa respondet,` → `habēret. Illa respondet`

52. **4:14** (punct) 2.1 true indirect question loses ?; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.4.14` la: `habēret?` → `habēret,`
    **Apply:** `2Kgs.4.14` la: `Gihezis,` → `Gihezis`

53. **4:19** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.19` la: `reportāret:` → `reportāret;`

54. **4:23** (punct) 2.4 neque … neque short list without a comma; colon before the main clause → ,; no comma before the acc. and inf.
    **Apply:** `2Kgs.4.23` la: `sit,` → `sit`
    **Apply:** `2Kgs.4.23` la: `sabbatum: respondit,` → `sabbatum, respondit`

55. **4:26** (punct) 2.1 true indirect questions lose ?; 2.4 no comma before the infinitive; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.26` la: `puer?` → `puer.`
    **Apply:** `2Kgs.4.26` la: `respondit, valēre:` → `respondit valēre;`

56. **4:31** (punct) 2.4 participle phrase marked off; colon before the main clause → ,; no comma before the acc. and inf.
    **Apply:** `2Kgs.4.31` la: `autem` → `autem,`
    **Apply:** `2Kgs.4.31` la: `sentīret:` → `sentīret,`
    **Apply:** `2Kgs.4.31` la: `renūntiatque,` → `renūntiatque`

57. **4:32** (punct) 2.4 no comma before et joining two participles of one verb; verse-final colon before the main clause (4:33 inclūdit) → ,
    **Apply:** `2Kgs.4.32` la: `ingressusque,` → `ingressusque`
    **Apply:** `2Kgs.4.32` la: `exanimem:` → `exanimem,`

58. **4:33** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.33` la: `inclūdit:` → `inclūdit;`

59. **4:36** (punct) 2.4 ablative absolute marked off both sides; 2.2 a speech that inquit introduces takes no colon → ,
    **Apply:** `2Kgs.4.36` la: `ille` → `ille,`
    **Apply:** `2Kgs.4.36` la: `adfuit:` → `adfuit,`

60. **4:38** (punct) 2.4 participle phrase marked off; colon before the main clause → ,
    **Apply:** `2Kgs.4.38` la: `Elisæus` → `Elisæus,`
    **Apply:** `2Kgs.4.38` la: `dēgerent:` → `dēgerent,`

61. **4:40** (punct) 2.4 no comma before the acc. and inf.; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.40` la: `exclāmant,` → `exclāmant`
    **Apply:** `2Kgs.4.40` la: `ōllā:` → `ōllā;`

62. **4:41** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.4.41` la: `adfundī:` → `adfundī;`

63. **4:42** (punct) 2.4 no comma between subject and verb's object, nor before -que joining two objects; 2.2 colon → ;
    **Apply:** `2Kgs.4.42` la: `quīdam,` → `quīdam`
    **Apply:** `2Kgs.4.42` la: `vīgintī,` → `vīgintī`
    **Apply:** `2Kgs.4.42` la: `attulit:` → `attulit;`

64. **4:43** (para,punct) 2.5 capital after Quid? (flag); 2.7 change of speaker twice; 2.2 ; before nam
    **Apply:** `2Kgs.4.43` la: `\v 43` → `\p \v 43`
    **Apply:** `2Kgs.4.43` la: `hæc,”` → `Hæc,”`
    **Apply:** `2Kgs.4.43` la: `appōnam?”` → `appōnam?” \p`
    **Apply:** `2Kgs.4.43` la: `comedant:` → `comedant;`

65. **5:3** (punct) 2.4 no comma before the acc. and inf.; ut clause closed; colon before enim → ;
    **Apply:** `2Kgs.5.3` la: `dīxit,` → `dīxit`
    **Apply:** `2Kgs.5.3` la: `dēgentis:` → `dēgentis;`

66. **5:4** (punct) 2.2 verse-final colon before the main clause (5:5 jussit) → ,
    **Apply:** `2Kgs.5.4` la: `retulisset:` → `retulisset,`

67. **5:5** (punct) 2.4 no comma after et, none before the acc. and inf. or its verb; no commas before et/-que joining the objects of ferēns
    **Apply:** `2Kgs.5.5` la: `et, sē` → `et sē`
    **Apply:** `2Kgs.5.5` la: `missūrum,` → `missūrum`
    **Apply:** `2Kgs.5.5` la: `talenta,` → `talenta`
    **Apply:** `2Kgs.5.5` la: `mīllia,` → `mīllia`

68. **5:8** (punct) 2.4 no comma before the acc. and inf. (twice); 2.2 colon before the main clause → ,; colon leading into nothing → ;
    **Apply:** `2Kgs.5.8` la: `dīvīnus,` → `dīvīnus`
    **Apply:** `2Kgs.5.8` la: `lacerāsse:` → `lacerāsse,`
    **Apply:** `2Kgs.5.8` la: `fuisse:` → `fuisse;`
    **Apply:** `2Kgs.5.8` la: `intellēctūrum,` → `intellēctūrum`

69. **5:9** (punct) 2.4 no comma between the verb and its prepositional phrase; 2.2 verse-final colon → , (5:10 et … mandāvit Elisæus, a new subject)
    **Apply:** `2Kgs.5.9` la: `curribus,` → `curribus`
    **Apply:** `2Kgs.5.9` la: `Elisæī:` → `Elisæī,`

70. **5:10** (punct) 2.2 colon leading into nothing → ; (as 5:3)
    **Apply:** `2Kgs.5.10` la: `īret:` → `īret;`

71. **5:11** (punct) 2.4 no comma between subject and verb; no comma after et before the ablative absolute
    **Apply:** `2Kgs.5.11` la: `Naaman,` → `Naaman`
    **Apply:** `2Kgs.5.11` la: `et,` → `et`

72. **5:12** (para,punct) 2.7 change of speaker (the servants' speech, 5:13) begins with its sentence; 2.4 no comma between subject and verb in the cum clause; verse-final colon → , before the main clause (5:13 accēdunt)
    **Apply:** `2Kgs.5.12` la: `expūrger.”` → `expūrger.” \p`
    **Apply:** `2Kgs.5.12` la: `conversus,` → `conversus`
    **Apply:** `2Kgs.5.12` la: `succēnsēns:` → `succēnsēns,`

73. **5:13** (punct) 2.5 capital after ? (a new question, not an alternative)
    **Apply:** `2Kgs.5.13` la: `quantō` → `Quantō`

74. **5:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.5.14` la: `mandātum:` → `mandātum;`

75. **5:15** (punct) 2.4 no comma after atque before the nested ubi clause; none before the acc. and inf. (twice); 2.2 colon → ;
    **Apply:** `2Kgs.5.15` la: `atque,` → `atque`
    **Apply:** `2Kgs.5.15` la: `est, scīre sē,` → `est scīre sē`
    **Apply:** `2Kgs.5.15` la: `Deum:` → `Deum;`

76. **5:16** (punct) 2.4 no comma before the acc. and inf.; 2.2 colon → ;
    **Apply:** `2Kgs.5.16` la: `est,` → `est`
    **Apply:** `2Kgs.5.16` la: `esse:` → `esse;`

77. **5:17** (para,punct) 2.7 direct reply to Elisha's reported refusal (change of speaker); 2.2 ; before neque enim
    **Apply:** `2Kgs.5.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Kgs.5.17` la: `onus:` → `onus;`

78. **5:19** (para,punct) 2.7 change of speaker (Elisha after Naaman); 2.4 participle phrase marked off both sides; verse-final colon → , before the main clause (5:20 cœpit)
    **Apply:** `2Kgs.5.19` la: `\v 19` → `\p \v 19`
    **Apply:** `2Kgs.5.19` la: `ille` → `ille,`
    **Apply:** `2Kgs.5.19` la: `prōcessisset:` → `prōcessisset,`

79. **5:20** (punct) 2.4 detached apposition marked off
    **Apply:** `2Kgs.5.20` la: `Gihezis` → `Gihezis,`
    **Apply:** `2Kgs.5.20` la: `famulus` → `famulus,`

80. **5:21** (punct) 2.4 the comma stood between subject and verb; it marks off the participle phrase instead (as 6:32 Hæc locūtus,)
    **Apply:** `2Kgs.5.21` la: `locūtus Gihezis,` → `locūtus, Gihezis`

81. **5:22** (para,punct) 2.7 Gehazi's direct reply to Naaman's reported question; 2.4 no comma before the acc. and inf., none before et joining two objects
    **Apply:** `2Kgs.5.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Kgs.5.22` la: `nūntiārem,` → `nūntiārem`
    **Apply:** `2Kgs.5.22` la: `talentum,` → `talentum`

82. **5:23** (para,punct) 2.7 change of speaker; 2.2 colon leading into nothing → ;; 2.4 no comma before -que joining two objects
    **Apply:** `2Kgs.5.23` la: `\v 23` → `\p \v 23`
    **Apply:** `2Kgs.5.23` la: `inquit:` → `inquit;`
    **Apply:** `2Kgs.5.23` la: `fiscīs,` → `fiscīs`

83. **5:25** (punct) 2.2 colon leading into nothing → ;; 2.4 vocative marked off; no comma before the acc. and inf.
    **Apply:** `2Kgs.5.25` la: `venit:` → `venit;`
    **Apply:** `2Kgs.5.25` la: `“Undenam` → `“Undenam,`
    **Apply:** `2Kgs.5.25` la: `respondit,` → `respondit`

84. **6:1** (punct) 2.4 no commas round comparative quam; the quoniam clause closes with , before its main clause (6:2 īrent), not ;
    **Apply:** `2Kgs.6.1` la: `esset,` → `esset`
    **Apply:** `2Kgs.6.1` la: `iīs, angustior;` → `iīs angustior,`

85. **6:2** (punct) 2.2 verse-final colon after an ablative absolute before the main clause (6:3 petīvit) → ,
    **Apply:** `2Kgs.6.2` la: `permittente:` → `permittente,`

86. **6:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.6.3` la: `vellet:` → `vellet;`

87. **6:5** (punct) 2.4 vocative marked off; the cum clause closes with , before its main clause (6:6 interrogāvit), not :
    **Apply:** `2Kgs.6.5` la: `“Heu` → `“Heu,`
    **Apply:** `2Kgs.6.5` la: `commodātō”:` → `commodātō”,`

88. **6:6** (punct) 2.1 indirect question (subjunctive) loses ?; 2.5 the new sentence takes a capital
    **Apply:** `2Kgs.6.6` la: `foret? ostēnsōque` → `foret. Ostēnsōque`

89. **6:8** (punct) 2.4 participle phrase marked off both sides; no comma between verb and its prepositional phrase; verse-final colon → , before the main clause (6:9 mīsit)
    **Apply:** `2Kgs.6.8` la: `rēx` → `rēx,`
    **Apply:** `2Kgs.6.8` la: `cēpisset,` → `cēpisset`
    **Apply:** `2Kgs.6.8` la: `conlocandīs:` → `conlocandīs,`

90. **6:9** (punct) 2.2 colon before enim → ;
    **Apply:** `2Kgs.6.9` la: `prōgrederētur:` → `prōgrederētur;`

91. **6:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.6.10` la: `cāvit:` → `cāvit;`

92. **6:13** (punct) 2.4 no comma before the acc. and inf.; the ubi clause closes with , before its main clause (6:14 mīsit), not ;
    **Apply:** `2Kgs.6.13` la: `est,` → `est`
    **Apply:** `2Kgs.6.13` la: `Dōthāne;` → `Dōthāne,`

93. **6:14** (punct) 2.2 colon leading into nothing → ;; 2.4 the participle phrase marked off (the comma stood between subject and verb)
    **Apply:** `2Kgs.6.14` la: `manū: quī` → `manū; quī,`

94. **6:15** (para,punct) 2.7 new time (Māne) and a new speaker; NRSVue breaks here; 2.4 no comma before the acc. and inf.; 2.2 colon → ;
    **Apply:** `2Kgs.6.15` la: `\v 15` → `\p \v 15`
    **Apply:** `2Kgs.6.15` la: `videt,` → `videt`
    **Apply:** `2Kgs.6.15` la: `obsidērī:` → `obsidērī;`

95. **6:17** (punct) 2.4 parenthetical quæsō marked off; no comma before -que joining the two objects
    **Apply:** `2Kgs.6.17` la: `“Aperī quæsō` → `“Aperī, quæsō,`
    **Apply:** `2Kgs.6.17` la: `montem,` → `montem`

96. **6:18** (punct) 2.2 colon before the main clause → ,; verse-final colon → , before the main clause (6:19 dīxit)
    **Apply:** `2Kgs.6.18` la: `dēscendērunt:` → `dēscendērunt,`
    **Apply:** `2Kgs.6.18` la: `fēcit:` → `fēcit,`

97. **6:19** (punct) 2.4 no comma before the acc. and inf.; 2.2 colon leading into nothing → ; (as 5:8)
    **Apply:** `2Kgs.6.19` la: `Elisæus,` → `Elisæus`
    **Apply:** `2Kgs.6.19` la: `esse:` → `esse;`

98. **6:21** (para,punct) 2.7 a new speaker; 2.4 vocative marked off
    **Apply:** `2Kgs.6.21` la: `\v 21` → `\p \v 21`
    **Apply:** `2Kgs.6.21` la: `“Occīdamne` → `“Occīdamne,`

99. **6:22** (para,punct) 2.7 change of speaker; 2.4 no comma between the bare participle's subject and its verb
    **Apply:** `2Kgs.6.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Kgs.6.22` la: `epulātī,` → `epulātī`

100. **6:24** (punct) 2.2 verse-final colon leading into nothing → ; (6:25 quā obsidiōne …)
    **Apply:** `2Kgs.6.24` la: `obsēditque:` → `obsēditque;`

101. **6:26** (punct) 2.4 no comma after Ac before the ablative absolute
    **Apply:** `2Kgs.6.26` la: `Ac,` → `Ac`

102. **6:27** (para,punct) 2.7 change of speaker; 2.5 capital after ? for the new question (an stays lowercase, the alternative)
    **Apply:** `2Kgs.6.27` la: `\v 27` → `\p \v 27`
    **Apply:** `2Kgs.6.27` la: `ab` → `Ab`

103. **6:29** (punct) 2.3 no ; before the main clause: the ablative absolute and its ut clause close with ,
    **Apply:** `2Kgs.6.29` la: `concēderet;` → `concēderet,`

104. **6:31** (punct) 2.4 detached apposition marked off
    **Apply:** `2Kgs.6.31` la: `Elisæō` → `Elisæō,`
    **Apply:** `2Kgs.6.31` la: `fīliō` → `fīliō,`

105. **6:33** (para,punct) 2.7 change of speaker (the king after Elisha); 2.2 colon leading into nothing → ;; 2.4 no comma between subject and verb
    **Apply:** `2Kgs.6.33` la: `\v 33` → `\p \v 33`
    **Apply:** `2Kgs.6.33` la: `nūntius:` → `nūntius;`
    **Apply:** `2Kgs.6.33` la: `rēx,` → `rēx`

106. **7:1** (punct) 2.2 the acc. and inf. explains hoc: comma → colon; 2.4 no comma before -que joining the two subjects
    **Apply:** `2Kgs.7.1` la: `Jōva,` → `Jōva:`
    **Apply:** `2Kgs.7.1` la: `siclō,` → `siclō`

107. **7:4** (punct) 2.3/2.4 sīve and sī clauses are dependent: ; and : before the main clauses → ,; ; between the two conditionals; age; → ,
    **Apply:** `2Kgs.7.4` la: `famēs;` → `famēs,`
    **Apply:** `2Kgs.7.4` la: `manēre:` → `manēre,`
    **Apply:** `2Kgs.7.4` la: `age;` → `age,`
    **Apply:** `2Kgs.7.4` la: `cōnservāverint; vīvēmus:` → `cōnservāverint, vīvēmus;`
    **Apply:** `2Kgs.7.4` la: `occīderint;` → `occīderint,`

108. **7:5** (punct) 2.2 colon leading into nothing → ;; ; closing the ubi clause → ,
    **Apply:** `2Kgs.7.5` la: `contendunt:` → `contendunt;`
    **Apply:** `2Kgs.7.5` la: `est;` → `est,`

109. **7:6** (punct) 2.2 colon before the second member of the ut clause → ,; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.7.6` la: `exercitūs:` → `exercitūs,`
    **Apply:** `2Kgs.7.6` la: `Syrī,` → `Syrī`

110. **7:8** (punct) 2.3 ; closing the ubi clause → ,; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.7.8` la: `est;` → `est,`
    **Apply:** `2Kgs.7.8` la: `eunt:` → `eunt;`

111. **7:10** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma before the acc. and inf., nor before aut/et joining objects of one verb
    **Apply:** `2Kgs.7.10` la: `adeunt: clāmant,` → `adeunt; clāmant`
    **Apply:** `2Kgs.7.10` la: `hominum,` → `hominum`
    **Apply:** `2Kgs.7.10` la: `vīnctōs,` → `vīnctōs`

112. **7:12** (punct) 2.4 no comma before the acc. and inf.; none after ut before the nested sī clause
    **Apply:** `2Kgs.7.12` la: `Sciunt,` → `Sciunt`
    **Apply:** `2Kgs.7.12` la: `ut,` → `ut`

113. **7:13** (punct) 2.4 comma closing the relative clause and the ablative absolute after the bracket; bracket kept (commas would pile up)
    **Apply:** `2Kgs.7.13` la: `cōnsūmptīs)` → `cōnsūmptīs),`

114. **7:14** (punct) 2.4 participle phrase marked off; 2.2 verse-final colon before the relative of 7:15 → ,
    **Apply:** `2Kgs.7.14` la: `quī Syrōrum` → `quī, Syrōrum`
    **Apply:** `2Kgs.7.14` la: `explōrārent:` → `explōrārent,`

115. **7:15** (punct) 2.4 participle phrase marked off; 2.2 verse-final colon before the main clause (7:16) → ,
    **Apply:** `2Kgs.7.15` la: `quī` → `quī,`
    **Apply:** `2Kgs.7.15` la: `nūntiārunt:` → `nūntiārunt,`

116. **7:16** (punct) 2.4 no comma between subject and verb, nor before et joining the subjects; 2.3 ; before the sīcutī clause → ,
    **Apply:** `2Kgs.7.16` la: `populus,` → `populus`
    **Apply:** `2Kgs.7.16` la: `siclō,` → `siclō`
    **Apply:** `2Kgs.7.16` la: `siclō;` → `siclō,`

117. **7:17** (punct) 2.2 colon before the quemadmodum clause → ,
    **Apply:** `2Kgs.7.17` la: `interiit:` → `interiit,`

118. **7:18** (punct) 2.4 no comma before the infinitive fore (object of pollicitō)
    **Apply:** `2Kgs.7.18` la: `pollicitō,` → `pollicitō`

119. **7:19** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.7.19` la: `esse:` → `esse;`
    **Apply:** `2Kgs.7.19` la: `dīxit,` → `dīxit`

120. **8:5** (punct) 2.4 no comma after atque before the ablative absolute; colon before the main clause → ,; brackets round the relative clause the sentence needs → commas
    **Apply:** `2Kgs.8.5` la: `Atque,` → `Atque`
    **Apply:** `2Kgs.8.5` la: `revocāsset:` → `revocāsset,`
    **Apply:** `2Kgs.8.5` la: `(cujus` → `cujus`
    **Apply:** `2Kgs.8.5` la: `revocāverat)` → `revocāverat,`

121. **8:7** (punct) 2.4 no comma before the acc. and inf.; 2.2 verse-final colon before the main clause (8:8 jussit) → ,
    **Apply:** `2Kgs.8.7` la: `esset,` → `esset`
    **Apply:** `2Kgs.8.7` la: `dīvīnum:` → `dīvīnum,`

122. **8:8** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `2Kgs.8.8` la: `ut,` → `ut`

123. **8:9** (punct) 2.4 no comma before et joining the objects of ferēns; none after atque before the ubi clause; none between the verb and its prepositional phrase
    **Apply:** `2Kgs.8.9` la: `mūnus,` → `mūnus`
    **Apply:** `2Kgs.8.9` la: `Atque,` → `Atque`
    **Apply:** `2Kgs.8.9` la: `tē,` → `tē`

124. **8:10** (para,punct) 2.7 change of speaker (Elisha answers Hazael); 2.4 no comma before the acc. and inf. (twice); 2.2 colon before quamquam → ,
    **Apply:** `2Kgs.8.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Kgs.8.10` la: `eī,` → `eī`
    **Apply:** `2Kgs.8.10` la: `esse:` → `esse,`
    **Apply:** `2Kgs.8.10` la: `Jōva,` → `Jōva`

125. **8:11** (punct) 2.4 participle phrase marked off, no comma between subject and its object/verb
    **Apply:** `2Kgs.8.11` la: `locūtus dīvīnus,` → `locūtus, dīvīnus`

126. **8:12** (punct) 2.2 colon before nam → ;
    **Apply:** `2Kgs.8.12` la: `adfectūrus:` → `adfectūrus;`

127. **8:14** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.8.14` la: `adit:` → `adit;`
    **Apply:** `2Kgs.8.14` la: `respondet,` → `respondet`

128. **8:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.8.15` la: `obtēxit:` → `obtēxit;`

129. **8:18** (punct) 2.4 the comma closing the participle phrase moves after the bracket; bracket kept (an aside with nam)
    **Apply:** `2Kgs.8.18` la: `familiā,` → `familiā`
    **Apply:** `2Kgs.8.18` la: `mātrimōniō)` → `mātrimōniō),`

130. **8:19** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.8.19` la: `prōmīserat,` → `prōmīserat`

131. **8:21** (punct) 2.4 no comma before -que joining the objects of vīcit
    **Apply:** `2Kgs.8.21` la: `vīcit,` → `vīcit`

132. **8:23** (punct) 2.4 no comma before -que joining the subjects (as 1 Kgs 14:29)
    **Apply:** `2Kgs.8.23` la: `rēs,` → `rēs`

133. **9:1** (punct) 2.2 verse-final colon leading into nothing: 9:2 begins a new sentence → .
    **Apply:** `2Kgs.9.1` la: `Galaadītārum:` → `Galaadītārum.`

134. **9:2** (punct) 2.5 capital (new sentence); 2.3 ; closing the postquam clause → ,; 2.4 detached apposition marked off (as 9:14); participle phrase marked off
    **Apply:** `2Kgs.9.2` la: `eō` → `Eō`
    **Apply:** `2Kgs.9.2` la: `pervēneris;` → `pervēneris,`
    **Apply:** `2Kgs.9.2` la: `Jēhum` → `Jēhum,`
    **Apply:** `2Kgs.9.2` la: `Hunc` → `Hunc,`

135. **9:5** (para,punct) 2.5 capital (new sentence); 2.7 change of speaker twice (Jehu, then the young prophet)
    **Apply:** `2Kgs.9.5` la: `quō` → `Quō`
    **Apply:** `2Kgs.9.5` la: `dux.”` → `dux.” \p`
    **Apply:** `2Kgs.9.5` la: `nostrum?”` → `nostrum?” \p`

136. **9:7** (punct) 2.4 no comma before et joining two genitive phrases sharing sanguinem, nor before the prepositional phrase
    **Apply:** `2Kgs.9.7` la: `vātum,` → `vātum`
    **Apply:** `2Kgs.9.7` la: `servōrum,` → `servōrum`

137. **9:8** (punct) 2.4 ut clause marked off (efficiam, ut)
    **Apply:** `2Kgs.9.8` la: `faciamque` → `faciamque,`

138. **9:11** (punct) 2.4 participle phrase marked off; 2.3 colon closing the indirect questions → ,; no comma before the acc. and inf.; ruling 4B et … et
    **Apply:** `2Kgs.9.11` la: `autem` → `autem,`
    **Apply:** `2Kgs.9.11` la: `ille: respondit,` → `ille, respondit`
    **Apply:** `2Kgs.9.11` la: `hominem,` → `hominem`

139. **9:12** (punct) 2.4 no comma before et inside the ablative absolute; colon closing it → ,; no comma between the acc. and inf. and dīcit
    **Apply:** `2Kgs.9.12` la: `Negantibus,` → `Negantibus`
    **Apply:** `2Kgs.9.12` la: `postulantibus:` → `postulantibus,`
    **Apply:** `2Kgs.9.12` la: `ūnctum,` → `ūnctum`

140. **9:15** (punct) 2.4 no comma after ut before the nested sī clause
    **Apply:** `2Kgs.9.15` la: `ut,` → `ut`

141. **9:18** (para,punct) 2.1 indirect question loses ?; 2.7 direct reply to reported speech; 2.5 capital after ?; 2.4 no comma before the acc. and inf.; verse-final colon in the cum clause → , (main clause 9:19)
    **Apply:** `2Kgs.9.18` la: `habeat?` → `habeat. \p`
    **Apply:** `2Kgs.9.18` la: `recēde` → `Recēde`
    **Apply:** `2Kgs.9.18` la: `nūntiāsset,` → `nūntiāsset`
    **Apply:** `2Kgs.9.18` la: `revertī:` → `revertī,`

142. **9:19** (para,punct) 2.1 indirect question loses ?; 2.7 direct reply to reported speech; 2.5 capital after ?
    **Apply:** `2Kgs.9.19` la: `habeat?` → `habeat. \p`
    **Apply:** `2Kgs.9.19` la: `recēde` → `Recēde`

143. **9:20** (punct) 2.4 no comma before the acc. and inf.; verse-final colon inside the cum clause → , (main clause 9:21 jussit)
    **Apply:** `2Kgs.9.20` la: `renūntiāsset,` → `renūntiāsset`
    **Apply:** `2Kgs.9.20` la: `incēdere:` → `incēdere,`

144. **9:22** (para,punct) 2.4 no comma after Atque before the ablative absolute; 2.7 change of speaker (Jehu)
    **Apply:** `2Kgs.9.22` la: `Atque,` → `Atque`
    **Apply:** `2Kgs.9.22` la: `Jēhū?”` → `Jēhū?” \p`

145. **9:25** (punct) 2.4 detached apposition marked off
    **Apply:** `2Kgs.9.25` la: `Achābum` → `Achābum,`
    **Apply:** `2Kgs.9.25` la: `patrem` → `patrem,`

146. **9:26** (punct) 2.4 no comma before the acc. and inf., nor before -que joining two genitives
    **Apply:** `2Kgs.9.26` la: `prōnūntiāret,` → `prōnūntiāret`
    **Apply:** `2Kgs.9.26` la: `Nābōthī,` → `Nābōthī`

147. **9:30** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.9.30` la: `cōmpsit:` → `cōmpsit;`

148. **9:32** (para,punct) 2.7 change of speaker (Jehu answers Jezebel); 2.5 capitals after ? (new question; new sentence); verse-final colon closing the cum clause before the inquit speech → ,
    **Apply:** `2Kgs.9.32` la: `\v 32` → `\p \v 32`
    **Apply:** `2Kgs.9.32` la: `quis?” cumque` → `Quis?” Cumque`
    **Apply:** `2Kgs.9.32` la: `spadōnēs:` → `spadōnēs,`

149. **9:34** (punct) 2.3 ; before the quod clause → ,; paren flag: brackets kept (a true aside)
    **Apply:** `2Kgs.9.34` la: `jussit;` → `jussit,`

150. **9:35** (punct) 2.4 no commas round the prepositional phrase, nor in the -que/et list
    **Apply:** `2Kgs.9.35` la: `nihil,` → `nihil`
    **Apply:** `2Kgs.9.35` la: `calvam, pedēsque,` → `calvam pedēsque`

151. **9:36** (punct) 2.3 colon closing the postquam clause → ,; 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.9.36` la: `retulērunt: dīxit,` → `retulērunt, dīxit`

152. **10:1** (punct) 2.3 colon closing the cum clause → ,
    **Apply:** `2Kgs.10.1` la: `Samarīæ:` → `Samarīæ,`

153. **10:2** (punct) 2.3 ; closing the dependent clauses before the main clause (10:3) → ,
    **Apply:** `2Kgs.10.2` la: `habētis;` → `habētis,`

154. **10:3** (punct) 2.4 no comma before et joining two adjectives
    **Apply:** `2Kgs.10.3` la: `præstantissimum,` → `præstantissimum`

155. **10:4** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.10.4` la: `cōgitantēs,` → `cōgitantēs`

156. **10:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.10.7` la: `septuāgintā:` → `septuāgintā;`

157. **10:8** (punct) 2.4 no commas round the acc. and inf.; 2.3 colon closing the postquam clause → ,
    **Apply:** `2Kgs.10.8` la: `et,` → `et`
    **Apply:** `2Kgs.10.8` la: `esse, nūntiāvit:` → `esse nūntiāvit,`

158. **10:9** (punct) 2.2 colon before sed → ; (first colon kept: the explanation)
    **Apply:** `2Kgs.10.9` la: `interfēcī:` → `interfēcī;`

159. **10:10** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.10.10` la: `cognōscite,` → `cognōscite`

160. **10:11** (punct) 2.4 ablative absolute marked off from the subject
    **Apply:** `2Kgs.10.11` la: `Jēhūs` → `Jēhūs,`

161. **10:13** (punct) 2.1 indirect question loses ?; 2.4 no comma before the acc. and inf.; verse-final colon closing the cum clause → , (main clause 10:14)
    **Apply:** `2Kgs.10.13` la: `sint?` → `sint.`
    **Apply:** `2Kgs.10.13` la: `respondissent,` → `respondissent`
    **Apply:** `2Kgs.10.13` la: `venīrent:` → `venīrent,`

162. **10:14** (punct) 2.4 no comma before the acc. and inf., nor before -que joining the infinitives
    **Apply:** `2Kgs.10.14` la: `jussit,` → `jussit`
    **Apply:** `2Kgs.10.14` la: `comprehendī,` → `comprehendī`

163. **10:16** (punct) 2.4 no comma before et joining the infinitives, nor before jussit
    **Apply:** `2Kgs.10.16` la: `comitārī,` → `comitārī`
    **Apply:** `2Kgs.10.16` la: `esse,` → `esse`

164. **10:18** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.10.18` la: `facit,` → `facit`

165. **10:19** (punct) 2.4 no comma before -que in the list
    **Apply:** `2Kgs.10.19` la: `cultōrēs,` → `cultōrēs`

166. **10:20** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.10.20` la: `ēdīcī:` → `ēdīcī;`

167. **10:21** (punct) verse-final colon closing the postquam clause → , (main clause 10:22 jussit)
    **Apply:** `2Kgs.10.21` la: `jungerentur:` → `jungerentur,`

168. **10:23** (punct) 2.4 detached apposition marked off (as 10:15), no comma between it and in ædem
    **Apply:** `2Kgs.10.23` la: `Jōnādābō` → `Jōnādābō,`

169. **10:25** (punct) 2.4 no comma after the bare participle before its object
    **Apply:** `2Kgs.10.25` la: `ingressī,` → `ingressī`

170. **10:28** (punct) verse-final colon before the quamquam clause (10:29) → ,
    **Apply:** `2Kgs.10.28` la: `Baalem:` → `Baalem,`

171. **10:31** (punct) 2.3 colon before the dum clause → ,
    **Apply:** `2Kgs.10.31` la: `vīveret:` → `vīveret,`

172. **10:33** (punct) ruling 4B: et … et list of single words without commas
    **Apply:** `2Kgs.10.33` la: `Galaadītārum,` → `Galaadītārum`
    **Apply:** `2Kgs.10.33` la: `Gadīnōrum,` → `Gadīnōrum`
    **Apply:** `2Kgs.10.33` la: `Rūbēnītārum,` → `Rūbēnītārum`

173. **10:35** (punct) 2.4 no comma before et inside the ablative absolute
    **Apply:** `2Kgs.10.35` la: `dēfūnctō,` → `dēfūnctō`

174. **11:2** (punct) 2.4 detached apposition Jōam, Ochozīæ fīlium, marked off (as 9:2); no comma between the objects and their verb
    **Apply:** `2Kgs.11.2` la: `Jōam` → `Jōam,`
    **Apply:** `2Kgs.11.2` la: `nūtrīcem,` → `nūtrīcem`

175. **11:3** (punct) 2.4 participle phrase marked off as one; no comma before et joining the two participles
    **Apply:** `2Kgs.11.3` la: `eumque` → `eumque,`
    **Apply:** `2Kgs.11.3` la: `abditum,` → `abditum`

176. **11:7** (punct) 2.4 relative clause marked off both sides
    **Apply:** `2Kgs.11.7` la: `omnēs` → `omnēs,`

177. **11:8** (punct) 2.2 colons leading into nothing → ;; 2.4 no comma after ac before the nested relative clause
    **Apply:** `2Kgs.11.8` la: `gerentēs: ac,` → `gerentēs; ac`
    **Apply:** `2Kgs.11.8` la: `moriātur:` → `moriātur;`

178. **11:10** (punct) 2.2 verse-final colon leading into nothing (11:11 goes on with stantibusque) → ;
    **Apply:** `2Kgs.11.10` la: `trādidit:` → `trādidit;`

179. **11:11** (punct) 2.2 colon closing the ablative absolute before its main verb (11:12 ēdūcit) → ,
    **Apply:** `2Kgs.11.11` la: `stīpārent:` → `stīpārent,`

180. **11:12** (punct) 2.2 colon leading into nothing (new subject) → ;
    **Apply:** `2Kgs.11.12` la: `impōnit:` → `impōnit;`

181. **11:14** (punct) 2.2 colon closing the participle phrase → ,; 2.4 no comma before -que joining two participles of one object; no commas round the accusative and infinitive
    **Apply:** `2Kgs.11.14` la: `lætantēs,` → `lætantēs`
    **Apply:** `2Kgs.11.14` la: `clangentēs:` → `clangentēs,`
    **Apply:** `2Kgs.11.14` la: `et,` → `et`
    **Apply:** `2Kgs.11.14` la: `esse,` → `esse`

182. **11:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Kgs.11.15` la: `sacerdōs,` → `sacerdōs`

183. **11:18** (punct) 2.4 participle phrase and ablative absolute marked off both sides
    **Apply:** `2Kgs.11.18` la: `hominēs` → `hominēs,`
    **Apply:** `2Kgs.11.18` la: `Pontifex` → `Pontifex,`

184. **11:19** (punct) 2.2 colon → ;; 2.4 no comma between the object and its verb; no comma after et before the ablative absolute
    **Apply:** `2Kgs.11.19` la: `advocat:` → `advocat;`
    **Apply:** `2Kgs.11.19` la: `rēgem,` → `rēgem`
    **Apply:** `2Kgs.11.19` la: `et,` → `et`

185. **11:20** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.11.20` la: `sunt:` → `sunt;`

186. **12:2** (punct) 2.2 colon before the dependent tametsī clause (12:3) → ,
    **Apply:** `2Kgs.12.2` la: `habuit:` → `habuit,`

187. **12:6** (punct) 2.2 colon closing the cum clause before its main verb (12:7 vocāvit) → ,
    **Apply:** `2Kgs.12.6` la: `īnstaurāssent:` → `īnstaurāssent,`

188. **12:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.12.7` la: `sacerdōtēs:` → `sacerdōtēs;`

189. **12:8** (punct) 2.4 no comma before the infinitives nor before neque joining them; 2.2 colon closing the cum clause (main verb 12:9 cēpit) → ,
    **Apply:** `2Kgs.12.8` la: `statuissent,` → `statuissent`
    **Apply:** `2Kgs.12.8` la: `accipere,` → `accipere`
    **Apply:** `2Kgs.12.8` la: `resarcīre:` → `resarcīre,`

190. **12:10** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon closing the postquam clause → ,; verse-final colon leading into nothing (12:11 inque …) → ;
    **Apply:** `2Kgs.12.10` la: `erat,` → `erat`
    **Apply:** `2Kgs.12.10` la: `pecūniæ:` → `pecūniæ,`
    **Apply:** `2Kgs.12.10` la: `numerābant:` → `numerābant;`

191. **12:13** (punct) 2.4 no comma between the prepositional phrase and its verb; none before -ve joining two adjectives
    **Apply:** `2Kgs.12.13` la: `pecūniā,` → `pecūniā`
    **Apply:** `2Kgs.12.13` la: `aureum,` → `aureum`

192. **12:15** (punct) 2.2 verse-final colon before vērum (12:16) → ;
    **Apply:** `2Kgs.12.15` la: `agentibus:` → `agentibus;`

193. **12:17** (punct) 2.2 colon closing the cum clause (main verb 12:18 cēpit) → ,
    **Apply:** `2Kgs.12.17` la: `advertisset:` → `advertisset,`

194. **12:18** (punct) 2.4 no serial comma before et; none in the short vel … vel pair; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.12.18` la: `Jorāmō,` → `Jorāmō`
    **Apply:** `2Kgs.12.18` la: `templī,` → `templī`
    **Apply:** `2Kgs.12.18` la: `est:` → `est;`

195. **12:20** (punct) 2.4 the names, a detached apposition to suīs, marked off
    **Apply:** `2Kgs.12.20` la: `suīs` → `suīs,`

196. **13:2** (punct) 2.2 colon closing the cum clause (main verb 13:3 dēdidit) → ,
    **Apply:** `2Kgs.13.2` la: `recēderet:` → `recēderet,`

197. **13:3** (punct) 2.4 no comma between subject and verb; none before et joining two objects of one verb
    **Apply:** `2Kgs.13.3` la: `Jōva,` → `Jōva`
    **Apply:** `2Kgs.13.3` la: `rēgī,` → `rēgī`

198. **13:7** (punct) 2.4 no serial comma; colon before the ablative absolute → ,; no comma before et inside the ablative absolute (as 10:35); numbers 50/10/10,000 = Hebrew
    **Apply:** `2Kgs.13.7` la: `currūs,` → `currūs`
    **Apply:** `2Kgs.13.7` la: `peditum:` → `peditum,`
    **Apply:** `2Kgs.13.7` la: `perditīs,` → `perditīs`

199. **13:9** (punct) 2.4 no comma before et inside the ablative absolute (as 10:35)
    **Apply:** `2Kgs.13.9` la: `dēfūnctō,` → `dēfūnctō`

200. **13:11** (punct) 2.4 no comma before -que joining two gerund phrases of one verb
    **Apply:** `2Kgs.13.11` la: `recēdendō,` → `recēdendō`

201. **13:14** (punct) 2.2 colon closing the cum clause → ,
    **Apply:** `2Kgs.13.14` la: `interiit:` → `interiit,`

202. **13:15** (punct) 2.2 colon closing the cum clause (main verb 13:16 jussit) → ,
    **Apply:** `2Kgs.13.15` la: `cēpisset:` → `cēpisset,`

203. **13:16** (punct) 2.3 ; closing the postquam clause → ,
    **Apply:** `2Kgs.13.16` la: `admōvit;` → `admōvit,`

204. **13:17** (punct) 2.4 no comma after et, none round the accusative and infinitive
    **Apply:** `2Kgs.13.17` la: `et,` → `et`
    **Apply:** `2Kgs.13.17` la: `fenestram,` → `fenestram`

205. **13:20** (para,punct) 2.7 new episode (Elisha's death and the corpse), NRSVue breaks; 2.2 colon closing the cum clause (main verb 13:21 abjēcērunt) → ,
    **Apply:** `2Kgs.13.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Kgs.13.20` la: `facerent:` → `facerent,`

206. **13:23** (punct) 2.4 no comma between subject and object, nor before the prepositional phrase; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.13.23` la: `Jōva,` → `Jōva`
    **Apply:** `2Kgs.13.23` la: `respexit,` → `respexit`
    **Apply:** `2Kgs.13.23` la: `intercēdēbat:` → `intercēdēbat;`

207. **13:24** (punct) 2.2 colon closing the ablative absolutes before the main clause (13:25) → ,
    **Apply:** `2Kgs.13.24` la: `rēgnante:` → `rēgnante,`

208. **13:25** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.13.25` la: `abstulerat:` → `abstulerat;`

209. **14:5** (punct) 2.2 verse-final colon leading into nothing (14:6 neque …) → ;
    **Apply:** `2Kgs.14.5` la: `occīderant:` → `occīderant;`

210. **14:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.14.7` la: `mīllia:` → `mīllia;`

211. **14:10** (punct) 2.4 quoniam clause marked off both sides; two main clauses (statement, command) → ;; colon before the dependent nē clause → ,
    **Apply:** `2Kgs.14.10` la: `Tū` → `Tū,`
    **Apply:** `2Kgs.14.10` la: `tollis,` → `tollis;`
    **Apply:** `2Kgs.14.10` la: `manēns:` → `manēns,`

212. **14:13** (punct) 2.4 apposition closed before cēpit (as settled 2 Chr 25:23); no commas inside ā … ad … or between dīruit and its object; verse-final colon (14:14 ablātōque …) → ;
    **Apply:** `2Kgs.14.13` la: `nepōtem` → `nepōtem,`
    **Apply:** `2Kgs.14.13` la: `Ephrāimītārum,` → `Ephrāimītārum`
    **Apply:** `2Kgs.14.13` la: `angulī,` → `angulī`
    **Apply:** `2Kgs.14.13` la: `cubitōs:` → `cubitōs;`

213. **14:14** (punct) 2.4 ruling 4B: no comma in a short tum … tum pair
    **Apply:** `2Kgs.14.14` la: `templō,` → `templō`

214. **14:16** (punct) 2.4 no comma before et inside the ablative absolute (as 10:35, 13:9)
    **Apply:** `2Kgs.14.16` la: `dēfūnctō,` → `dēfūnctō`

215. **14:17** (punct) 2.4 no comma between the verb's phrase and its complement annōs quīndecim
    **Apply:** `2Kgs.14.17` la: `rēgis,` → `rēgis`

216. **14:19** (punct) 2.3 ; before the main clause after a cum clause → ,; verse-final colon (14:20 sublātusque …) → ;
    **Apply:** `2Kgs.14.19` la: `profūgisset;` → `profūgisset,`
    **Apply:** `2Kgs.14.19` la: `interfēcērunt:` → `interfēcērunt;`

217. **14:23** (punct) 2.2 colon leading into nothing → ; (as 3:1, settled 1 Kgs 16:29)
    **Apply:** `2Kgs.14.23` la: `rēgnāre:` → `rēgnāre;`

218. **14:26** (punct) 2.2 verse-final colon closing a cum clause whose main clause is 14:27 → ,
    **Apply:** `2Kgs.14.26` la: `ferret:` → `ferret,`

219. **14:28** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Kgs.14.28` la: `Damascum,` → `Damascum`

220. **14:29** (punct) 2.2 colon after the postquam clause → ,
    **Apply:** `2Kgs.14.29` la: `concessit:` → `concessit,`

221. **15:3** (punct) 2.2 verse-final colon; the sentence runs on into 15:4's ablative absolutes → , (as 14:3)
    **Apply:** `2Kgs.15.3` la: `Amasīās:` → `Amasīās,`

222. **15:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.15.5` la: `mortem:` → `mortem;`

223. **15:7** (punct) 2.4 no comma before et inside the ablative absolute (as 10:35)
    **Apply:** `2Kgs.15.7` la: `dēfūnctō,` → `dēfūnctō`

224. **15:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.15.10` la: `fīlius:` → `fīlius;`

225. **15:13** (punct) 2.4 apposition closed; 2.2 colon leading into nothing → . (connecting relative Quod begins the sentence, as Mark 6:28); verse-final colon after the postquam clause (main clause 15:14) → ,
    **Apply:** `2Kgs.15.13` la: `fīlius` → `fīlius,`
    **Apply:** `2Kgs.15.13` la: `iniit: quod` → `iniit. Quod`
    **Apply:** `2Kgs.15.13` la: `tenuit:` → `tenuit,`

226. **15:15** (punct) 2.4 no commas round an et phrase sharing the verb (as settled 1 Kgs 16:20)
    **Apply:** `2Kgs.15.15` la: `rēbus,` → `rēbus`
    **Apply:** `2Kgs.15.15` la: `conjūrātiōne,` → `conjūrātiōne`

227. **15:18** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.15.18` la: `vīxit:` → `vīxit;`

228. **15:19** (punct) 2.2 colon after the cum clause → ,; verse-final colon (15:20 quod quidem …) → ;
    **Apply:** `2Kgs.15.19` la: `rēx:` → `rēx,`
    **Apply:** `2Kgs.15.19` la: `rēgnum:` → `rēgnum;`

229. **15:20** (punct) 2.4 no comma between subject and verb (bare participle reversus)
    **Apply:** `2Kgs.15.20` la: `rēx,` → `rēx`

230. **15:25** (punct) 2.4 no comma before et joining two names; 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.15.25` la: `Argōbō,` → `Argōbō`
    **Apply:** `2Kgs.15.25` la: `comitantibus:` → `comitantibus;`

231. **15:27** (punct) 2.2 colon leading into nothing → ; (as 14:23)
    **Apply:** `2Kgs.15.27` la: `fīlius:` → `fīlius;`

232. **15:29** (punct) 2.4 ruling 4B: no commas in an et … et list of single names
    **Apply:** `2Kgs.15.29` la: `Iōnem,` → `Iōnem`
    **Apply:** `2Kgs.15.29` la: `Ābēlmaacham,` → `Ābēlmaacham`
    **Apply:** `2Kgs.15.29` la: `Jānōam,` → `Jānōam`
    **Apply:** `2Kgs.15.29` la: `Cedesam,` → `Cedesam`
    **Apply:** `2Kgs.15.29` la: `Hāsōr,` → `Hāsōr`
    **Apply:** `2Kgs.15.29` la: `Galaadītidem,` → `Galaadītidem`
    **Apply:** `2Kgs.15.29` la: `Galilæam,` → `Galilæam`

233. **15:35** (punct) 2.4 no comma before -que joining two objects (as 14:4, 15:4)
    **Apply:** `2Kgs.15.35` la: `sacrificia,` → `sacrificia`

234. **15:37** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Kgs.15.37` la: `Syriæ,` → `Syriæ`

235. **15:38** (punct) 2.4 no comma before et inside the ablative absolute (as 10:35)
    **Apply:** `2Kgs.15.38` la: `dēfūnctō,` → `dēfūnctō`

236. **16:3** (punct) 2.4 no comma after ut before the participle phrase; colon before the relative quālia → ,; verse-final colon, the ut clause runs on (sacrificāretque) → ,
    **Apply:** `2Kgs.16.3` la: `ut,` → `ut`
    **Apply:** `2Kgs.16.3` la: `trājiceret:` → `trājiceret,`
    **Apply:** `2Kgs.16.3` la: `ēverterat:` → `ēverterat,`

237. **16:7** (punct) 2.4 no comma before et joining genitives; 2.2 verse-final colon leading into nothing (16:8 eīdemque mīsit) → ;
    **Apply:** `2Kgs.16.7` la: `rēgis,` → `rēgis`
    **Apply:** `2Kgs.16.7` la: `dēfenderet:` → `dēfenderet;`

238. **16:10** (punct) 2.2 colon → ; (twice; 16:11 isque goes on); 2.4 no comma after et before the ablative absolute; no commas round the second object
    **Apply:** `2Kgs.16.10` la: `vēnit: et,` → `vēnit; et`
    **Apply:** `2Kgs.16.10` la: `exemplar,` → `exemplar`
    **Apply:** `2Kgs.16.10` la: `ratiōnem,` → `ratiōnem`
    **Apply:** `2Kgs.16.10` la: `pontificem:` → `pontificem;`

239. **16:12** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `2Kgs.16.12` la: `Rēx` → `Rēx,`

240. **16:15** (punct) 2.2/2.3 colon within the list → ; ; colon before the contrasting main clause (autem) → ;
    **Apply:** `2Kgs.16.15` la: `fertum:` → `fertum;`
    **Apply:** `2Kgs.16.15` la: `īnfunderet:` → `īnfunderet;`

241. **16:18** (punct) 2.4 no comma between the objects and the verb, nor before the prepositional phrase
    **Apply:** `2Kgs.16.18` la: `exteriōrem,` → `exteriōrem`
    **Apply:** `2Kgs.16.18` la: `convertit,` → `convertit`

242. **17:3** (punct) 2.4 cum clause marked off on both sides; verse-final colon before the main clause (17:4 comprehendit) → ,
    **Apply:** `2Kgs.17.3` la: `Ōsēam` → `Ōsēam,`
    **Apply:** `2Kgs.17.3` la: `redēgisset:` → `redēgisset,`

243. **17:5** (punct) 2.3 colon after the cum clause → ,; 2.4 participle phrase marked off
    **Apply:** `2Kgs.17.5` la: `pervāsisset:` → `pervāsisset,`
    **Apply:** `2Kgs.17.5` la: `adortus` → `adortus,`

244. **17:7** (punct) 2.4 no comma before et joining the participles that share fuerant
    **Apply:** `2Kgs.17.7` la: `dēportātī,` → `dēportātī`

245. **17:9** (punct) 2.4 no comma before the prepositional phrase
    **Apply:** `2Kgs.17.9` la: `illicitās,` → `illicitās`

246. **17:10** (punct) 2.4 no comma before et joining phrases that share the verb
    **Apply:** `2Kgs.17.10` la: `collibus,` → `collibus`

247. **17:13** (punct) 2.4 no comma between subject and object; short tum … tum list without commas (long tum … tum members keep theirs); 2.3 ; after the cum clause before its main clause (17:14 nōn obtemperāverant) → ,
    **Apply:** `2Kgs.17.13` la: `Jōva,` → `Jōva`
    **Apply:** `2Kgs.17.13` la: `Isrāēlītās,` → `Isrāēlītās`
    **Apply:** `2Kgs.17.13` la: `mandāta;` → `mandāta,`

248. **17:18** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `2Kgs.17.18` la: `Jōva` → `Jōva,`

249. **17:20** (punct) 2.2 colon → ;
    **Apply:** `2Kgs.17.20` la: `stirpem:` → `stirpem;`

250. **17:24** (punct) 2.4 no serial comma before et; no comma before atque joining the subjects
    **Apply:** `2Kgs.17.24` la: `Hemāthā,` → `Hemāthā`
    **Apply:** `2Kgs.17.24` la: `Samarīa,` → `Samarīa`

251. **17:26** (punct) 2.4 no comma before the accusative and infinitive; colon inside it → ,
    **Apply:** `2Kgs.17.26` la: `est,` → `est`
    **Apply:** `2Kgs.17.26` la: `ignōrārent:` → `ignōrārent,`

252. **17:32** (punct) verse-final colon after the cum clause before its main clause (17:33 factum est) → ,
    **Apply:** `2Kgs.17.32` la: `facerent:` → `facerent,`

253. **17:35** (punct) 2.3 ; before the dependent clause (17:36 sed … reverērentur, still under præcēpit) → ,
    **Apply:** `2Kgs.17.35` la: `sacrificārent;` → `sacrificārent,`

254. **17:37** (punct) 2.3 ; before the dependent nēve clause → ,
    **Apply:** `2Kgs.17.37` la: `cūrārent;` → `cūrārent,`

255. **17:38** (punct) 2.3 ; before the dependent nē clause → ,
    **Apply:** `2Kgs.17.38` la: `oblīvīscerentur;` → `oblīvīscerentur,`

256. **18:5** (punct) 2.2 colon → ;; 4B no comma in the short vel … vel pair
    **Apply:** `2Kgs.18.5` la: `cōnfīdit:` → `cōnfīdit;`
    **Apply:** `2Kgs.18.5` la: `est,` → `est`

257. **18:9** (para,punct) 2.7 the fall of Samaria a new episode (new dating formula), the Hebrew's פ after 18:8 and the NRSVue break here; 2.2 verse-final colon leading into nothing → ; (18:10 atque … trādūxit)
    **Apply:** `2Kgs.18.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Kgs.18.9` la: `obsēdit:` → `obsēdit;`

258. **18:14** (punct) 2.2 verse-final colon closing the cum clause, its main clause in 18:15 (dedit) → ,
    **Apply:** `2Kgs.18.14` la: `imperāsset:` → `imperāsset,`

259. **18:15** (punct) 4B no comma in the vel … vel pair; 2.2 verse-final colon, 18:16 begins a sentence (Ac tum) → .
    **Apply:** `2Kgs.18.15` la: `templō,` → `templō`
    **Apply:** `2Kgs.18.15` la: `est:` → `est.`

260. **18:16** (punct) 2.4 no comma before -que joining two objects of dedit
    **Apply:** `2Kgs.18.16` la: `valvās,` → `valvās`

261. **18:17** (punct) 2.4 no comma between mīsit and its complement; 2.2 colon before the connecting relative (Quī … vocāvēre rēgem, a new action) → . with capital; verse-final colon closing the postquam clause (main verb vocāvēre in 18:18) → ,
    **Apply:** `2Kgs.18.17` la: `mīsit,` → `mīsit`
    **Apply:** `2Kgs.18.17` la: `cōpiīs: quī` → `cōpiīs. Quī`
    **Apply:** `2Kgs.18.17` la: `cōnstitērunt:` → `cōnstitērunt,`

262. **18:18** (punct) 2.2 colon closing the cum clause → ,; the closing colon before the speech kept
    **Apply:** `2Kgs.18.18` la: `commentāriīs:` → `commentāriīs,`

263. **18:20** (punct) 2.4 no comma before an (-ne … an); 2.5 a new question after ? → capital
    **Apply:** `2Kgs.18.20` la: `verbīsne,` → `verbīsne`
    **Apply:** `2Kgs.18.20` la: `cōnsiliō,` → `cōnsiliō`
    **Apply:** `2Kgs.18.20` la: `quā` → `Quā`

264. **18:21** (punct) 2.2 colon before the relative cui → ,; 2.5 new sentence after ? → capital
    **Apply:** `2Kgs.18.21` la: `Ægyptiīs:` → `Ægyptiīs,`
    **Apply:** `2Kgs.18.21` la: `tālis` → `Tālis`

265. **18:22** (punct) 2.4 no comma before the accusative and infinitive; colon closing the sī clause → ,
    **Apply:** `2Kgs.18.22` la: `dīcētis,` → `dīcētis`
    **Apply:** `2Kgs.18.22` la: `cōnfīdere:` → `cōnfīdere,`

266. **18:25** (punct) 2.4 no comma before -que joining two infinitives of jussit
    **Apply:** `2Kgs.18.25` la: `facere,` → `facere`

267. **18:27** (para,punct) 2.7 change of speaker (direct reply to the officials' reported request); 2.4 no comma before aut joining phrases of one verb, none between mīserit and its gerundive complement; colon before ac nōn potius (the same clause's second member) → ,; 4B et … et short pair
    **Apply:** `2Kgs.18.27` la: `\v 27` → `\p \v 27`
    **Apply:** `2Kgs.18.27` la: `tuum,` → `tuum`
    **Apply:** `2Kgs.18.27` la: `tē,` → `tē`
    **Apply:** `2Kgs.18.27` la: `meus,` → `meus`
    **Apply:** `2Kgs.18.27` la: `dīcenda:` → `dīcenda,`
    **Apply:** `2Kgs.18.27` la: `comedant,` → `comedant`

268. **18:29** (punct) 2.2 ; before neque enim
    **Apply:** `2Kgs.18.29` la: `Ezechīās:` → `Ezechīās;`

269. **18:32** (punct) 2.3 colon before the dependent nēve clause → ,
    **Apply:** `2Kgs.18.32` la: `prōspiciātur:` → `prōspiciātur,`

270. **18:34** (punct) 2.4 no comma before et joining words (no serial comma); 2.5 new questions after ? → capitals
    **Apply:** `2Kgs.18.34` la: `Hemāthēnsēs,` → `Hemāthēnsēs`
    **Apply:** `2Kgs.18.34` la: `ubi` → `Ubi`
    **Apply:** `2Kgs.18.34` la: `Hēnēnsēs,` → `Hēnēnsēs`
    **Apply:** `2Kgs.18.34` la: `numquid` → `Numquid`

271. **18:36** (punct) 2.2 ; before enim
    **Apply:** `2Kgs.18.36` la: `retulērunt:` → `retulērunt;`

272. **18:37** (punct) 2.4 no comma between the subject and its object (ā commentāriīs is Joah's title, not a detached apposition)
    **Apply:** `2Kgs.18.37` la: `commentāriīs,` → `commentāriīs`

273. **19:1** (punct) 2.2 verse-final colon leading into nothing (19:2 mīsitque) → ;
    **Apply:** `2Kgs.19.1` la: `est:` → `est;`

274. **19:3** (punct) 4B no comma in the et … et list of single genitives
    **Apply:** `2Kgs.19.3` la: `atrōcitātis,` → `atrōcitātis`

275. **19:4** (punct) 2.2 colon before the connecting relative opening a new sentence (fer tū precēs, an imperative) → . with capital
    **Apply:** `2Kgs.19.4` la: `verbīs: quæ` → `verbīs. Quæ`

276. **19:5** (punct) 2.2 verse-final colon closing the postquam clause, its main clause in 19:6 (Ēsāiās … respondit) → ,
    **Apply:** `2Kgs.19.5` la: `retulērunt:` → `retulērunt,`

277. **19:7** (punct) 5A no comma after ut before the ablative absolute
    **Apply:** `2Kgs.19.7` la: `ut,` → `ut`

278. **19:8** (punct) 2.4 no comma between the subject (with its bare participle) and the object
    **Apply:** `2Kgs.19.8` la: `reversus,` → `reversus`

279. **19:9** (punct) 2.4 no comma before the accusative and infinitive; colon closing the cum clause → ,
    **Apply:** `2Kgs.19.9` la: `audīret,` → `audīret`
    **Apply:** `2Kgs.19.9` la: `facere:` → `facere,`

280. **19:12** (punct) 2.4 no comma before et in A, B, C et D
    **Apply:** `2Kgs.19.12` la: `Resepham,` → `Resepham`

281. **19:14** (punct) 2.2 colon closing the ubi clause → ,
    **Apply:** `2Kgs.19.14` la: `Ezechīās:` → `Ezechīās,`

282. **19:16** (punct) 2.4 vocatives marked off; 2.3 colons between parallel clauses → ;
    **Apply:** `2Kgs.19.16` la: `præbē Jōva` → `præbē, Jōva,`
    **Apply:** `2Kgs.19.16` la: `audī: aperī Jōva` → `audī; aperī, Jōva,`
    **Apply:** `2Kgs.19.16` la: `vidē:` → `vidē;`

283. **19:18** (punct) 2.2 colon before itaque (a consequence) → ;
    **Apply:** `2Kgs.19.18` la: `lapidea:` → `lapidea;`

284. **19:19** (punct) 2.2 colon before the ut clause → ,; 2.4 no comma before the accusative and infinitive (the vocative's commas stay)
    **Apply:** `2Kgs.19.19` la: `manū:` → `manū,`
    **Apply:** `2Kgs.19.19` la: `terrārum,` → `terrārum`

285. **19:26** (punct) 2.4 no comma before -que and et joining the datives of similēs (lines kept)
    **Apply:** `2Kgs.19.26` la: `herbīs,` → `herbīs`
    **Apply:** `2Kgs.19.26` la: `viriditātī,` → `viriditātī`

286. **19:27** (punct) 2.4 no comma before -que joining an object of nōvī (lines kept)
    **Apply:** `2Kgs.19.27` la: `nōvī,` → `nōvī`

287. **19:28** (punct) 2.2 colon closing the quoniam clause → ,
    **Apply:** `2Kgs.19.28` la: `pervēnit:` → `pervēnit,`

288. **19:30** (punct) 2.4 the ablative absolute marked off on both sides
    **Apply:** `2Kgs.19.30` la: `rūrsus` → `rūrsus,`

289. **19:34** (punct) 2.4 no comma before -que joining two phrases
    **Apply:** `2Kgs.19.34` la: `mē,` → `mē`

290. **19:35** (punct) 2.4 the ubi clause marked off on both sides
    **Apply:** `2Kgs.19.35` la: `Māne` → `Māne,`

291. **19:36** (punct) 2.4 no comma between subject and verb
    **Apply:** `2Kgs.19.36` la: `rēx,` → `rēx`

292. **20:1** (punct) 2.2 colon before etenim → ;; 2.4 no comma before neque joining two infinitives of one esse
    **Apply:** `2Kgs.20.1` la: `faceret:` → `faceret;`
    **Apply:** `2Kgs.20.1` la: `esse,` → `esse`

293. **20:3** (punct) 2.4 no comma before -que joining two adverbial phrases of one verb
    **Apply:** `2Kgs.20.3` la: `fidēliter,` → `fidēliter`

294. **20:5** (punct) 2.2 colons between main clauses that announce nothing → ;
    **Apply:** `2Kgs.20.5` la: `respexī:` → `respexī;`
    **Apply:** `2Kgs.20.5` la: `sānābō:` → `sānābō;`

295. **20:7** (punct) 2.4 no comma before -que joining two infinitives of jussit; 2.2 colon → . before the relative connective Quō factō (new action)
    **Apply:** `2Kgs.20.7` la: `sūmī,` → `sūmī`
    **Apply:** `2Kgs.20.7` la: `impōnī: quō` → `impōnī. Quō`

296. **20:9** (punct) 2.4 no comma before an of a double question
    **Apply:** `2Kgs.20.9` la: `prōgredī,` → `prōgredī`

297. **20:10** (punct) 2.2 colon (contrast, announces nothing) → ;
    **Apply:** `2Kgs.20.10` la: `prōclīnārī:` → `prōclīnārī;`

298. **20:11** (punct) 2.4 participle phrase ōrātus ab Ēsāiā vāte marked off
    **Apply:** `2Kgs.20.11` la: `Jōva` → `Jōva,`

299. **20:13** (punct) 2.4 participle phrase marked off, no comma between subject and verb; 2.2 colon → ; before dēnique; ruling 4B no comma in a short tum … tum pair
    **Apply:** `2Kgs.20.13` la: `dēlectātus Ezechīās,` → `dēlectātus, Ezechīās`
    **Apply:** `2Kgs.20.13` la: `armārium:` → `armārium;`
    **Apply:** `2Kgs.20.13` la: `suæ,` → `suæ`

300. **20:17** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.20.17` la: `“‘Scītō,` → `“‘Scītō`

301. **20:19** (para,punct) 2.7 change of speaker (Hezekiah replies); 2.4 no comma before et joining two subjects of sit
    **Apply:** `2Kgs.20.19` la: `\v 19` → `\p \v 19`
    **Apply:** `2Kgs.20.19` la: `pāx,` → `pāx`

302. **21:3** (punct) 2.2 colons in a series of parallel main clauses → ; (the series runs to 21:6)
    **Apply:** `2Kgs.21.3` la: `īnstaurāvit:` → `īnstaurāvit;`
    **Apply:** `2Kgs.21.3` la: `ērēxit:` → `ērēxit;`
    **Apply:** `2Kgs.21.3` la: `fēcit:` → `fēcit;`
    **Apply:** `2Kgs.21.3` la: `coluitque:` → `coluitque;`

303. **21:4** (punct) 2.4 no comma before the acc. and inf.; 2.2 colon in the series → ;
    **Apply:** `2Kgs.21.4` la: `dīxisset,` → `dīxisset`
    **Apply:** `2Kgs.21.4` la: `conlocātūrum:` → `conlocātūrum;`

304. **21:5** (punct) 2.2 colon in the series → ;
    **Apply:** `2Kgs.21.5` la: `exstrūxit:` → `exstrūxit;`

305. **21:6** (punct) 2.2 colon in the series → ;; colon before the summing relative connective Quibus → .
    **Apply:** `2Kgs.21.6` la: `trājēcit:` → `trājēcit;`
    **Apply:** `2Kgs.21.6` la: `īnstituit: quibus` → `īnstituit. Quibus`

306. **21:7** (punct) 2.4 no comma before -que/et joining words that share a verb; none before the acc. and inf.
    **Apply:** `2Kgs.21.7` la: `Dāvīdī,` → `Dāvīdī`
    **Apply:** `2Kgs.21.7` la: `Solomōnī, dīxerat,` → `Solomōnī dīxerat`
    **Apply:** `2Kgs.21.7` la: `æde, et` → `æde et`

307. **21:11** (punct) 2.3 the quandoquidem clause depends on 21:12's proptereā sīc dīcit: colon → ,
    **Apply:** `2Kgs.21.11` la: `obligāvit:` → `obligāvit,`

308. **21:12** (punct) 2.2 verse-final colon, 21:13 et goes on with a main clause → ;
    **Apply:** `2Kgs.21.12` la: `attonitus:` → `attonitus;`

309. **21:13** (punct) 2.4 no comma before et joining two infinitives of solet
    **Apply:** `2Kgs.21.13` la: `patella,` → `patella`

310. **21:14** (punct) 2.3 verse-final colon before 21:15's quoniam clause → ,
    **Apply:** `2Kgs.21.14` la: `dīreptiōnī:` → `dīreptiōnī,`

311. **21:16** (punct) 2.2 colon announces nothing → ;
    **Apply:** `2Kgs.21.16` la: `replēverit:` → `replēverit;`

312. **21:18** (punct) 2.4 the aside id est hortīs Ozæ closed by a comma
    **Apply:** `2Kgs.21.18` la: `Ozæ` → `Ozæ,`

313. **21:20** (punct) 2.2 verse-final colon announces nothing → ;
    **Apply:** `2Kgs.21.20` la: `Manasses:` → `Manasses;`

314. **21:21** (punct) 2.2 verse-final colon announces nothing → ;
    **Apply:** `2Kgs.21.21` la: `adōrāvitque:` → `adōrāvitque;`

315. **21:24** (punct) 2.4 no comma between the subject and prō eō
    **Apply:** `2Kgs.21.24` la: `fīlius,` → `fīlius`

316. **22:3** (punct) 2.4 the detached appositions opened after Sāphānem (closed already after nepōtem)
    **Apply:** `2Kgs.22.3` la: `Sāphānem` → `Sāphānem,`

317. **22:6** (punct) 2.3 ; before 22:7's dependent neque (= et ut nē) clause → ,
    **Apply:** `2Kgs.22.6` la: `resarcīrētur;` → `resarcīrētur,`

318. **22:7** (punct) quippe quī + subjunctive keeps a comma, not ;
    **Apply:** `2Kgs.22.7` la: `committēbātur;` → `committēbātur,`

319. **22:8** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `2Kgs.22.8` la: `dīxit,` → `dīxit`

320. **22:9** (punct) 2.2 colon → ; before ac; 2.4 no comma before the acc. and inf.; participle phrase marked off as in 22:5; 2.3 verse-final colon → , (the postquam clause's main verb is 22:10's nūntiāvit)
    **Apply:** `2Kgs.22.9` la: `īvit:` → `īvit;`
    **Apply:** `2Kgs.22.9` la: `retulit,` → `retulit`
    **Apply:** `2Kgs.22.9` la: `operis` → `operis,`
    **Apply:** `2Kgs.22.9` la: `præpositīs ērogāsse:` → `præpositīs, ērogāsse,`

321. **22:13** (punct) 2.4 no comma before -que joining phrases of one verb
    **Apply:** `2Kgs.22.13` la: `rēge,` → `rēge`

322. **22:16** (punct) 2.4 no comma before -que joining phrases of one verb; 2.3 verse-final colon before 22:17's quoniam clause → ,
    **Apply:** `2Kgs.22.16` la: `locum,` → `locum`
    **Apply:** `2Kgs.22.16` la: `habitātōrēs,` → `habitātōrēs`
    **Apply:** `2Kgs.22.16` la: `continentur:` → `continentur,`

323. **22:19** (punct) 2.3 colon between the quoniam clause and its main clause → ,
    **Apply:** `2Kgs.22.19` la: `flēvistī:` → `flēvistī,`

324. **22:20** (punct) 2.3 colon after the postquam clause, whose main verb is 23:1's cūrāvit → ,
    **Apply:** `2Kgs.22.20` la: `est:` → `est,`

325. **23:2** (punct) 4B no commas in the short et … et list; final colon leads into nothing → ;
    **Apply:** `2Kgs.23.2` la: `Hierosolymītānīs,` → `Hierosolymītānīs`
    **Apply:** `2Kgs.23.2` la: `sacerdōtibus,` → `sacerdōtibus`
    **Apply:** `2Kgs.23.2` la: `recitāvit:` → `recitāvit;`

326. **23:3** (punct) 2.4 no comma before the object infinitive, before -que joining the infinitives or the two ablatives, or after the list ending the object; final colon → . (4 begins a sentence)
    **Apply:** `2Kgs.23.3` la: `Jōvā,` → `Jōvā`
    **Apply:** `2Kgs.23.3` la: `Jōvam,` → `Jōvam`
    **Apply:** `2Kgs.23.3` la: `dēcrēta,` → `dēcrēta`
    **Apply:** `2Kgs.23.3` la: `mente,` → `mente`
    **Apply:** `2Kgs.23.3` la: `populus:` → `populus.`

327. **23:5** (punct) 2.4 participle phrase closed by a comma; no comma before et joining the two places of one preposition
    **Apply:** `2Kgs.23.5` la: `īnstitūtī` → `īnstitūtī,`
    **Apply:** `2Kgs.23.5` la: `oppida,` → `oppida`

328. **23:6** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Kgs.23.6` la: `cremāvit:` → `cremāvit;`

329. **23:7** (punct) 2.2 final colon leads into nothing → ; (a series of the purges)
    **Apply:** `2Kgs.23.7` la: `exstirpāvit:` → `exstirpāvit;`

330. **23:10** (punct) 2.2 final colon leads into nothing → ;
    **Apply:** `2Kgs.23.10` la: `trājiceret:` → `trājiceret;`

331. **23:16** (punct) 2.2 colon after the cum clause and before the relative quod → ,; 2.4 gerundive ablative phrase closed
    **Apply:** `2Kgs.23.16` la: `monte:` → `monte,`
    **Apply:** `2Kgs.23.16` la: `ferēbat:` → `ferēbat,`
    **Apply:** `2Kgs.23.16` la: `prōnūntiandīs` → `prōnūntiandīs,`

332. **23:17** (punct) 2.3 ; before a dependent clause → ,; 2.4 no comma before the accusative and infinitive; final colon before 18's main clause jussit → ,
    **Apply:** `2Kgs.23.17` la: `cernēbat;` → `cernēbat,`
    **Apply:** `2Kgs.23.17` la: `oppidānīs,` → `oppidānīs`
    **Apply:** `2Kgs.23.17` la: `prōnūntiāsset:` → `prōnūntiāsset,`

333. **23:19** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Kgs.23.19` la: `Jōsīās:` → `Jōsīās;`

334. **23:21** (punct) 2.2 colon before the dependent sīcutī clause → ,
    **Apply:** `2Kgs.23.21` la: `agerent:` → `agerent,`

335. **23:25** (punct) 4B no commas in the short neque … neque pair (nor between subject and verb); no comma before -que in A, B -que C; final colon closes the quamquam clause before 26's main clause → ,
    **Apply:** `2Kgs.23.25` la: `nūllus,` → `nūllus`
    **Apply:** `2Kgs.23.25` la: `fuerat,` → `fuerat`
    **Apply:** `2Kgs.23.25` la: `animō,` → `animō`
    **Apply:** `2Kgs.23.25` la: `converterit:` → `converterit,`

336. **23:26** (punct) final colon before 27's dependent quīn clause → ,
    **Apply:** `2Kgs.23.26` la: `erat:` → `erat,`

337. **23:27** (punct) 2.2 colon closing the sīcut clause → , (repudiāre the second infinitive of dēcrēverit); no comma before et joining two objects of one verb
    **Apply:** `2Kgs.23.27` la: `sustulerat:` → `sustulerat,`
    **Apply:** `2Kgs.23.27` la: `Hierosolymam,` → `Hierosolymam`

338. **23:29** (punct) 2.2 colon after the cum clause → ,
    **Apply:** `2Kgs.23.29` la: `obviam:` → `obviam,`

339. **23:30** (punct) 2.4 detached apposition ejus fīlius marked off (note kept at its word, before the comma)
    **Apply:** `2Kgs.23.30` la: `dīcitur.\f*` → `dīcitur.\f*,`
    **Apply:** `2Kgs.23.30` la: `fīlius` → `fīlius,`

340. **23:31** (punct) comma before mātre, as the book's other regnal formulas (15:2, 15:33, 18:2, 21:1, 22:1)
    **Apply:** `2Kgs.23.31` la: `mēnsēs` → `mēnsēs,`

341. **23:32** (punct) 2.4 participle phrase marked off both sides; final colon leads into nothing → ;
    **Apply:** `2Kgs.23.32` la: `Is` → `Is,`
    **Apply:** `2Kgs.23.32` la: `offendit:` → `offendit;`

342. **23:33** (punct) 2.2 final colon leads into nothing → . (34 begins Eliācīmumque)
    **Apply:** `2Kgs.23.33` la: `multāvit:` → `multāvit.`

343. **23:34** (punct) 2.4 detached apposition; 2.2 colon between contrasting main clauses → ;
    **Apply:** `2Kgs.23.34` la: `Eliācīmumque` → `Eliācīmumque,`
    **Apply:** `2Kgs.23.34` la: `fīlium` → `fīlium,`
    **Apply:** `2Kgs.23.34` la: `Jōācimum:` → `Jōācimum;`

344. **23:35** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Kgs.23.35` la: `autem,` → `autem`

345. **23:36** (punct) colons announcing nothing → . and , as the book's regnal formulas (22:1, 23:31); apposition Phadaiæ fīliā marked off
    **Apply:** `2Kgs.23.36` la: `quīnque: rēgnāvit` → `quīnque. Rēgnāvit`
    **Apply:** `2Kgs.23.36` la: `ūndecim:` → `ūndecim,`
    **Apply:** `2Kgs.23.36` la: `Zebudā` → `Zebudā,`

346. **24:1** (punct) 2.2 colon before a new sentence (relative connective) → .; 2.3 ; inside the cum clause → ,; verse-final colon, the cum clause runs into 2's immīsit → ,
    **Apply:** `2Kgs.24.1` la: `rēx: cui` → `rēx. Cui`
    **Apply:** `2Kgs.24.1` la: `fuisset;` → `fuisset,`
    **Apply:** `2Kgs.24.1` la: `fēcisset:` → `fēcisset,`

347. **24:2** (punct) 4B no commas in the et … et list of single words; verse-final colon leads into nothing → . (3 begins Quæ rēs)
    **Apply:** `2Kgs.24.2` la: `Chaldæōs,` → `Chaldæōs`
    **Apply:** `2Kgs.24.2` la: `Syrōs,` → `Syrōs`
    **Apply:** `2Kgs.24.2` la: `Mōabītās,` → `Mōabītās`
    **Apply:** `2Kgs.24.2` la: `minātus:` → `minātus.`

348. **24:3** (punct) 2.5 capital: a new sentence after 2's full stop
    **Apply:** `2Kgs.24.3` la: `quæ` → `Quæ`

349. **24:4** (punct) 2.4 no comma before -que joining two objects of one preposition
    **Apply:** `2Kgs.24.4` la: `facinora,` → `facinora`

350. **24:6** (punct) 2.4 ablative absolute marked off, as the book's formula (10:35, 13:9, 21:18)
    **Apply:** `2Kgs.24.6` la: `dēfūnctō` → `dēfūnctō,`

351. **24:7** (punct) 2.2 colon before the dependent quoniam clause → ,
    **Apply:** `2Kgs.24.7` la: `rēx:` → `rēx,`

352. **24:8** (punct) colon leading into nothing → . as the book's regnal formulas (23:31, 23:36)
    **Apply:** `2Kgs.24.8` la: `iniit: rēgnāvit` → `iniit. Rēgnāvit`

353. **24:9** (punct) 2.4 participle phrase marked off both sides (as 23:32)
    **Apply:** `2Kgs.24.9` la: `Is` → `Is,`

354. **24:10** (punct) 2.2 verse-final colon leads into nothing; 11 goes on with cumque → ;
    **Apply:** `2Kgs.24.10` la: `fēcērunt:` → `fēcērunt;`

355. **24:11** (punct) 2.2 verse-final colon closes the cum clauses before 12's main verb dēdidit → ,
    **Apply:** `2Kgs.24.11` la: `vēnisset:` → `vēnisset,`

356. **24:12** (punct) 2.2 colon before a new sentence (Quō captō … abstulit, 13) → . and capital
    **Apply:** `2Kgs.24.12` la: `spadōnibusque: quō` → `spadōnibusque. Quō`

357. **24:13** (punct) 4B no comma in the short tum … tum pair; 2.2 colon before the dependent quemadmodum clause → ,
    **Apply:** `2Kgs.24.13` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `2Kgs.24.13` la: `fēcerat:` → `fēcerat,`

358. **24:14** (punct) 2.2 verse-final colon leads into no speech or list: 15–16 are an ablative absolute before 17's fēcit → ;
    **Apply:** `2Kgs.24.14` la: `trānstulit:` → `trānstulit;`

359. **24:16** (punct) 2.4 verse-final colon closes the ablative absolute (15–16) before 17's main verb → ,
    **Apply:** `2Kgs.24.16` la: `abductīs:` → `abductīs,`

360. **24:17** (punct) 2.2 verse-final colon before a new sentence (18 Quī Sedecīās, relative connective) → .
    **Apply:** `2Kgs.24.17` la: `Sedecīam:` → `Sedecīam.`

361. **24:18** (punct) 2.5 capital after 17's full stop; apposition Jēremīæ fīliam marked off (as 23:31)
    **Apply:** `2Kgs.24.18` la: `quī` → `Quī`
    **Apply:** `2Kgs.24.18` la: `Hamūtalem` → `Hamūtalem,`

362. **24:20** (punct) 2.3 ; before the dependent ut clause → ,
    **Apply:** `2Kgs.24.20` la: `incēnsō;` → `incēnsō,`

363. **25:1** (punct) 2.2 colon after the date, before the main clause that 24:20's cum clause leads to → ,; 2.4 participle phrase opened by a comma after the subject
    **Apply:** `2Kgs.25.1` la: `decimā:` → `decimā,`
    **Apply:** `2Kgs.25.1` la: `rēx` → `rēx,`

364. **25:2** (punct) 2.3 ; closing the postquam clause before 4's main verb refrācta est → ,
    **Apply:** `2Kgs.25.2` la: `pertulit;` → `pertulit,`

365. **25:7** (punct) 2.4 participle phrase with words of its own marked off both sides
    **Apply:** `2Kgs.25.7` la: `ipse` → `ipse,`

366. **25:9** (punct) 4B no commas in the et … et list of short phrases; no comma between object and verb
    **Apply:** `2Kgs.25.9` la: `templum,` → `templum`
    **Apply:** `2Kgs.25.9` la: `rēgiam,` → `rēgiam`
    **Apply:** `2Kgs.25.9` la: `ædificia,` → `ædificia`
    **Apply:** `2Kgs.25.9` la: `domōs,` → `domōs`

367. **25:11** (punct) 2.4 verse-final colon before 12's ablative absolute (relictīs …) → ,
    **Apply:** `2Kgs.25.11` la: `dēportāvit:` → `dēportāvit,`

368. **25:13** (punct) 2.4 no commas before -que and et joining objects of one verb
    **Apply:** `2Kgs.25.13` la: `aēneās, basēsque,` → `aēneās basēsque`

369. **25:16** (punct) 2.4 relative quās clause marked off; colon before the relative quōrum → ,
    **Apply:** `2Kgs.25.16` la: `basēs` → `basēs,`
    **Apply:** `2Kgs.25.16` la: `templum:` → `templum,`

370. **25:20** (punct) 2.4 no comma between the object (hōs … comprehēnsōs) and the subject; inquam keeps its pair
    **Apply:** `2Kgs.25.20` la: `comprehēnsōs,` → `comprehēnsōs`

371. **25:22** (punct) 2.4 apposition Sāphānis nepōtem closed by a comma before the verb (as 25 Elīsāmæ nepōs,)
    **Apply:** `2Kgs.25.22` la: `nepōtem` → `nepōtem,`

372. **25:24** (punct) 2.4 no comma before the acc. + inf.; 2.2 colons joining reported clauses, announcing nothing → ;; 2.5 capital after 23's full stop
    **Apply:** `2Kgs.25.24` la: `quibus` → `Quibus`
    **Apply:** `2Kgs.25.24` la: `jūrāvit,` → `jūrāvit`
    **Apply:** `2Kgs.25.24` la: `perīculum:` → `perīculum;`
    **Apply:** `2Kgs.25.24` la: `essent:` → `essent;`

373. **25:26** (punct) 2.4 no comma between the subject and its verb (the apposition magnī … parvī keeps its pair)
    **Apply:** `2Kgs.25.26` la: `ducēs,` → `ducēs`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

374. **1:7** (para) 2.7 change of speaker (the king after the messengers)
    **Apply:** `2Kgs.1.7` la: `\v 7` → `\p \v 7`

375. **1:11** (para) 2.7 new episode and speaker (NRSVue breaks)
    **Apply:** `2Kgs.1.11` la: `\v 11` → `\p \v 11`

376. **2:9** (para) 2.7 change of speaker (Elisha answers)
    **Apply:** `2Kgs.2.9` la: `auferor.”` → `auferor.” \p`

377. **3:14** (para) 2.7 change of speaker (Elisha after the king)
    **Apply:** `2Kgs.3.14` la: `\v 14` → `\p \v 14`

378. **4:16** (para) 2.7 change of speaker
    **Apply:** `2Kgs.4.16` la: `complectēris.”` → `complectēris.” \p`

379. **4:28** (para) 2.7 change of speaker (the woman after Elisha)
    **Apply:** `2Kgs.4.28` la: `\v 28` → `\p \v 28`

380. **4:29** (para) 2.7 change of speaker (Elisha after the woman)
    **Apply:** `2Kgs.4.29` la: `\v 29` → `\p \v 29`

381. **4:30** (para) 2.7 change of speaker (the mother after Elisha)
    **Apply:** `2Kgs.4.30` la: `\v 30` → `\p \v 30`

382. **5:26** (para) 2.7 Elisha's direct reply to Gehazi's reported answer (change of speaker)
    **Apply:** `2Kgs.5.26` la: `\v 26` → `\p \v 26`

383. **6:12** (para) 2.7 change of speaker
    **Apply:** `2Kgs.6.12` la: `\v 12` → `\p \v 12`

384. **6:28** (para) 2.7 change of speaker inside the verse
    **Apply:** `2Kgs.6.28` la: `inquit.` → `inquit. \p`

385. **7:2** (para) 2.7 change of speaker: the officer answers Elisha, then Elisha (speech before inquit)
    **Apply:** `2Kgs.7.2` la: `\v 2` → `\p \v 2`
    **Apply:** `2Kgs.7.2` la: `fieret.”` → `fieret.” \p`

386. **8:13** (para) 2.7 change of speaker twice (Hazael, then Elisha)
    **Apply:** `2Kgs.8.13` la: `\v 13` → `\p \v 13`
    **Apply:** `2Kgs.8.13` la: `faciam?”` → `faciam?” \p`

387. **10:32** (para) 2.7 new time (Per ea tempora) and NRSVue section break
    **Apply:** `2Kgs.10.32` la: `\v 32` → `\p \v 32`

388. **20:14** (para) 2.7 change of speaker: Hezekiah answers
    **Apply:** `2Kgs.20.14` la: `vēnērunt?”` → `vēnērunt?” \p`

389. **20:16** (para) 2.7 change of speaker (Isaiah); NRSVue breaks
    **Apply:** `2Kgs.20.16` la: `\v 16` → `\p \v 16`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

Claude's recommendation (2026-12-15): accept all 81. They follow the rulings used in the audited books: paragraphs where the NRSVue breaks or the scene turns (moved to the sentence's start where its break falls inside Castellio's sentence: 2:13, 5:24, 10:24, 22:11), brackets round a relative clause or aside turned into commas (9:3, 16:6, 17:34, 17:36, 18:4, 18:11) and kept where commas would pile up (17:4, 18:26), a colon before an accusative and infinitive that explains *hoc* (1:4, 22:10), ruling 4B in short lists (17:41, 22:14, 23:4, 23:24, 24:15), and `;` before *nam* after *inquit* (4:27). 3:13 *cūr … convocāverit* is an indirect question after *hoc age* (the subjunctive shows it), so it loses its `?`. 13:6's `;` before 13:7's *cum quidem* clause becomes `,` by rule 2.3, though the Hebrew's 13:7 explains 13:5; the Latin's sentence is what is punctuated.

Checked and left (no item): 21:18 *Manassī vītā dēfūnctō* (the edition's other eleven ablatives are *Manasse*, 2 Chr 33:20 too): 1738 (455/1/68) and 1573 (search: *Manaſsi vita defuncto, & in hortis domus suæ, id est hortis Ozæ sepulto*) both print it, so it is Castellio's. 23:12 *eārumque pulverem illinc prōjectum cucurrit in torrentem Cedrōnem*: *cucurrit* cannot take that object, and *cūrāvit* (as 23:16 *cūrāvit adferenda ossa*) would make it "had the dust thrown"; but 1738 (457/1/55) and 1573 (search) both print *cucurrit*, so it stays unless Nathan rules it a slip.

390. **1:4** (punct) 2.4 no comma before the acc. and inf.; it explains hoc, so a colon (edge: colon vs no mark)
    **Apply:** `2Kgs.1.4` la: `esse,` → `esse:`

391. **1:9** (para,punct) 2.7 NRSVue breaks at 1:9, new scene and speaker; 2.5 capital after 1:8's full stop (edge: or keep 1:8 inquit; and run on)
    **Apply:** `2Kgs.1.9` la: `\v 9 mīsitque` → `\p \v 9 Mīsitque`

392. **1:15** (para,punct) 2.4 participle phrase marked off; 2.7 \p: the sentence that introduces Elijah's speech to the king (1:16) after the captain's (edge: NRSVue does not break)
    **Apply:** `2Kgs.1.15` la: `\v 15` → `\p \v 15`
    **Apply:** `2Kgs.1.15` la: `Ēlīās` → `Ēlīās,`

393. **2:2** (para,punct) 2.2 colon before enim → ;; 2.7 \p at Elisha's reply (high) and before the sentence introducing the Bethel prophets' speech (edge)
    **Apply:** `2Kgs.2.2` la: `manēret:` → `manēret;`
    **Apply:** `2Kgs.2.2` la: `Bēthēl.` → `Bēthēl. \p`
    **Apply:** `2Kgs.2.2` la: `relinquam.”` → `relinquam.” \p`

394. **2:4** (para,punct) 2.7 \p at 4 (NRSVue) and at Elisha's reply (high); \p before the sentence introducing the Jericho prophets (edge); 2.2 colon before enim → ;
    **Apply:** `2Kgs.2.4` la: `\v 4` → `\p \v 4`
    **Apply:** `2Kgs.2.4` la: `maneat:` → `maneat;`
    **Apply:** `2Kgs.2.4` la: `mittī.` → `mittī. \p`
    **Apply:** `2Kgs.2.4` la: `relinquam.”` → `relinquam.” \p`

395. **2:13** (para,punct) 2.4 no comma after et before the ablative absolute; colon after the ubi clause → , (main clause in 14); \p for NRSVue's 2:13 section, moved to the first sentence start (edge)
    **Apply:** `2Kgs.2.13` la: `et,` → `et`
    **Apply:** `2Kgs.2.13` la: `est.` → `est. \p`
    **Apply:** `2Kgs.2.13` la: `cōnstitit:` → `cōnstitit,`

396. **3:10** (punct) 2.1 ! after an exclamation opened by ēheu (edge: or keep the full stop)
    **Apply:** `2Kgs.3.10` la: `dēderet.”` → `dēderet!”`

397. **3:13** (para,punct) 2.5 capital after ? (flag); 2.7 change of speaker twice (NRSVue breaks at 13); edge: cūr … convocāverit is an indirect question after age, so ? → . (or keep ? as the king's reproach)
    **Apply:** `2Kgs.3.13` la: `\v 13` → `\p \v 13`
    **Apply:** `2Kgs.3.13` la: `adī` → `Adī`
    **Apply:** `2Kgs.3.13` la: `vātēs.”` → `vātēs.” \p`
    **Apply:** `2Kgs.3.13` la: `addīcat?”` → `addīcat.”`

398. **3:27** (punct) 2.4 no comma between the subject (with its participle phrase before it) and the verb (edge: or mark off Hāc tantā atrōcitāte permōtī); the note stands well at Isrāēlītæ
    **Apply:** `2Kgs.3.27` la: `Isrāēlītās’.\f*,` → `Isrāēlītās’.\f*`

399. **4:17** (para) 2.7 the time turns (a year on); NRSVue breaks at 17 (edge: a one-sentence paragraph)
    **Apply:** `2Kgs.4.17` la: `\v 17` → `\p \v 17`

400. **4:25** (para,punct) 2.4 participle phrase marked off; edge: \p where the NRSVue breaks inside 25 (the scene turns to Elisha)
    **Apply:** `2Kgs.4.25` la: `Ille` → `\p Ille,`

401. **4:27** (punct) 2.2 ; before nam, after the inquit phrase (edge: earlier books have kept inquit, “nam as often)
    **Apply:** `2Kgs.4.27` la: `dīvīnus,` → `dīvīnus;`

402. **4:39** (punct) 2.4 participle phrase marked off; indirect question marked off (edge: the commas round in ōllam coquīnāriam pile up; Castellio's kept)
    **Apply:** `2Kgs.4.39` la: `quīdam` → `quīdam,`
    **Apply:** `2Kgs.4.39` la: `ignārus` → `ignārus,`

403. **5:24** (para) 2.7 new scene (Gehazi home, before Elisha) and the sentence that brings Elisha's question (5:25); NRSVue breaks at 5:25, inside this sentence, so the break moves to its start
    **Apply:** `2Kgs.5.24` la: `\v 24` → `\p \v 24`

404. **6:11** (para) 2.7 the scene turns to the Syrian court and its dialogue; NRSVue breaks here
    **Apply:** `2Kgs.6.11` la: `\v 11` → `\p \v 11`

405. **6:16** (para,punct) 2.7 change of speaker (high); 2.4 no comma before comparative quam (high); edge: a new sentence after inquit, the command being complete
    **Apply:** `2Kgs.6.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Kgs.6.16` la: `inquit, “plūrēs` → `inquit. “Plūrēs`
    **Apply:** `2Kgs.6.16` la: `nōbīs,` → `nōbīs`

406. **6:20** (para,punct) edge: \p at the arrival in Samaria (new place; NRSVue breaks here); 2.2 colon leading into nothing → ; (high)
    **Apply:** `2Kgs.6.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Kgs.6.20` la: `vidērent:` → `vidērent;`

407. **6:30** (para,punct) 2.7 change of speaker (the king after the woman), high; 2.4 participle phrase marked off, no comma before the acc. and inf., high; edge: the bracketed relative aside → commas
    **Apply:** `2Kgs.6.30` la: `\v 30` → `\p \v 30`
    **Apply:** `2Kgs.6.30` la: `rēx` → `rēx,`
    **Apply:** `2Kgs.6.30` la: `lacerāre (in` → `lacerāre, in`
    **Apply:** `2Kgs.6.30` la: `est,` → `est`
    **Apply:** `2Kgs.6.30` la: `vestītum)` → `vestītum,`

408. **6:32** (para,punct) edge: colon before the connecting relative → . and \p (new speaker, Elisha; NRSVue breaks here); 2.4 participle phrase marked off, no comma before the acc. and inf. (high)
    **Apply:** `2Kgs.6.32` la: `mittit: ante` → `mittit. \p Ante`
    **Apply:** `2Kgs.6.32` la: `Elisæus` → `Elisæus,`
    **Apply:** `2Kgs.6.32` la: `est,` → `est`

409. **7:9** (para,punct) 2.4 no comma before the acc. and inf. (high); \p where the lepers turn to report (NRSVue breaks here; edge)
    **Apply:** `2Kgs.7.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Kgs.7.9` la: `cœpērunt,` → `cœpērunt`

410. **7:20** (punct) 2.2 colon → ; (edge: it could announce what happened, but -que coordinates)
    **Apply:** `2Kgs.7.20` la: `accidit:` → `accidit;`

411. **8:27** (punct) 2.2 colon before nam → ; (high); verse-final comma → . so 8:28 begins a sentence (edge, with the \p at 8:28)
    **Apply:** `2Kgs.8.27` la: `offendit:` → `offendit;`
    **Apply:** `2Kgs.8.27` la: `fuit,` → `fuit.`

412. **8:28** (para,punct) 2.7 \p at the new episode (NRSVue breaks here); capital Et; 2.2 verse-final colon before the connecting ubi of 8:29 → . (edge, goes with 8:27)
    **Apply:** `2Kgs.8.28` la: `\v 28 et` → `\p \v 28 Et`
    **Apply:** `2Kgs.8.28` la: `rēge:` → `rēge.`

413. **8:29** (punct) 2.2 colon before the main clause → ,; capital Ubi (a new sentence after 8:28; goes with 8:28's edge)
    **Apply:** `2Kgs.8.29` la: `ubi` → `Ubi`
    **Apply:** `2Kgs.8.29` la: `accēperat:` → `accēperat,`

414. **9:3** (punct) paren flag: brackets round a relative clause → commas (edge); colon kept (explains ita)
    **Apply:** `2Kgs.9.3` la: `Jōvā (quī` → `Jōvā, quī`
    **Apply:** `2Kgs.9.3` la: `jubeat)` → `jubeat,`

415. **9:4** (para,punct) 2.7 NRSVue breaks; Latin turns (Igitur, the journey) (edge); 2.2 verse-final colon → . (9:5 begins a sentence)
    **Apply:** `2Kgs.9.4` la: `\v 4` → `\p \v 4`
    **Apply:** `2Kgs.9.4` la: `est:` → `est.`

416. **9:14** (punct) 2.2 colon leading into nothing → ; before the connecting relative (edge: or . Quī); cum clause marked off
    **Apply:** `2Kgs.9.14` la: `Jorāmum:` → `Jorāmum;`
    **Apply:** `2Kgs.9.14` la: `Jorāmus` → `Jorāmus,`

417. **9:17** (para,punct) 2.7 NRSVue breaks; new scene, the watchman (edge); 2.4 no comma before the acc. and inf. (twice); 2.3 ; closing the cum clause → ,
    **Apply:** `2Kgs.9.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Kgs.9.17` la: `vidēre, dīxisset;` → `vidēre dīxisset,`
    **Apply:** `2Kgs.9.17` la: `Jorāmus,` → `Jorāmus`

418. **9:23** (para) 2.7 change of speaker (Joram, after Jehu's answer); NRSVue none (edge)
    **Apply:** `2Kgs.9.23` la: `\v 23` → `\p \v 23`

419. **9:24** (para,punct) 2.4 ablative absolute marked off; 2.7 Jehu's speech (9:25) begins its paragraph at its sentence's start (edge, with 9:23)
    **Apply:** `2Kgs.9.24` la: `Jēhūs` → `Jēhūs,`
    **Apply:** `2Kgs.9.24` la: `exīret.` → `exīret. \p`

420. **9:27** (para,punct) 2.7 NRSVue breaks (new section, Ahaziah) (edge); 2.4 participle phrase marked off, no comma between subject and verb (twice); 2.2 colon leading into nothing → ;
    **Apply:** `2Kgs.9.27` la: `\v 27` → `\p \v 27`
    **Apply:** `2Kgs.9.27` la: `vidēns` → `vidēns,`
    **Apply:** `2Kgs.9.27` la: `Ochozīās,` → `Ochozīās`
    **Apply:** `2Kgs.9.27` la: `hortēnsem:` → `hortēnsem;`
    **Apply:** `2Kgs.9.27` la: `Jēhūs,` → `Jēhūs`

421. **9:29** (para) 2.7 NRSVue sets the regnal note apart (edge)
    **Apply:** `2Kgs.9.29` la: `\v 29` → `\p \v 29`

422. **10:5** (punct) 2.4 et/-que list of subjects without commas (high); colon → ; before the jussive (edge: colon as explanation?)
    **Apply:** `2Kgs.10.5` la: `urbānus,` → `urbānus`
    **Apply:** `2Kgs.10.5` la: `senātōrēs,` → `senātōrēs`
    **Apply:** `2Kgs.10.5` la: `creātūrōs:` → `creātūrōs;`

423. **10:6** (para,punct) 2.7 Jehu's direct reply to the reported message: change of speaker (edge: letters; NRSVue none); 2.3 ; closing the sī clause → ,
    **Apply:** `2Kgs.10.6` la: `\v 6` → `\p \v 6`
    **Apply:** `2Kgs.10.6` la: `obœdītis;` → `obœdītis,`

424. **10:15** (para,punct) 2.4 no comma after et before the ablative absolute (high); 2.7 change of speaker: Jonadab, then Jehu (edge: the last speech has no inquit; NRSVue supplies Jehu)
    **Apply:** `2Kgs.10.15` la: `et,` → `et`
    **Apply:** `2Kgs.10.15` la: `tē?”` → `tē?” \p`
    **Apply:** `2Kgs.10.15` la: `Jōnādābus.` → `Jōnādābus. \p`

425. **10:24** (para) 2.7 NRSVue breaks inside the verse, inside Castellio's sentence: moved to the sentence's start (edge)
    **Apply:** `2Kgs.10.24` la: `\v 24` → `\p \v 24`

426. **11:4** (punct) 2.2 two colons leading into nothing → ;; cum read as the preposition (pacīscitur cum iīs), the participles marked off as one phrase (edge: the construal)
    **Apply:** `2Kgs.11.4` la: `satellitum:` → `satellitum;`
    **Apply:** `2Kgs.11.4` la: `iīs in` → `iīs, in`
    **Apply:** `2Kgs.11.4` la: `intrōductīs,` → `intrōductīs`
    **Apply:** `2Kgs.11.4` la: `pacīscitur:` → `pacīscitur;`

427. **11:9** (para,punct) 2.7 NRSVue breaks; the orders carried out after Jehoiada's speech (edge); 2.2 colon → ;
    **Apply:** `2Kgs.11.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Kgs.11.9` la: `centuriōnēs:` → `centuriōnēs;`

428. **11:21** (para) 2.7 NRSVue breaks at 11:21: Joash's reign begins, his sentence starting here (12:1's chapter \p stays, as settled 1 Kgs 3:1) (edge)
    **Apply:** `2Kgs.11.21` la: `\v 21` → `\p \v 21`

429. **12:19** (para) 2.7 NRSVue breaks (Joash's end); the Latin turns from Hazael to the closing formula (edge)
    **Apply:** `2Kgs.12.19` la: `\v 19` → `\p \v 19`

430. **13:6** (punct) 2.3 ; before the dependent cum clause (13:7) → , (edge: 13:7 then reads with 13:6, where the Hebrew's כִּי explains 13:5)
    **Apply:** `2Kgs.13.6` la: `lūcus;` → `lūcus,`

431. **13:22** (para,punct) 2.7 NRSVue breaks; back to Hazael's oppression (edge); 2.2 colon before the quamquam clause (13:23) → ,
    **Apply:** `2Kgs.13.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Kgs.13.22` la: `īnfestāvit:` → `īnfestāvit,`

432. **14:3** (punct) 2.2 colon before a qualifying contrast (nōn … sed), not an explanation → ; (edge: could be read as announcing)
    **Apply:** `2Kgs.14.3` la: `pāruit:` → `pāruit;`

433. **14:9** (para,punct) 2.4 no comma between subject and object/verb (bare participle); 2.7 Joash's direct reply to Amaziah's reported challenge is a change of speaker (edge: the paragraph; the NRSVue does not break)
    **Apply:** `2Kgs.14.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Kgs.14.9` la: `Libanī, carduum` → `Libanī carduum`

434. **14:11** (para,punct) 2.2 colon after the cum clause → ,; verse-final colon (14:12 victīque …) → ;; 2.7 NRSVue breaks here, the battle after the speech (edge: the paragraph)
    **Apply:** `2Kgs.14.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Kgs.14.11` la: `Amasīās:` → `Amasīās,`
    **Apply:** `2Kgs.14.11` la: `est:` → `est;`

435. **15:12** (punct) 2.2 colon before the appended id quod ēvēnit, which announces nothing → ; (edge: , also possible)
    **Apply:** `2Kgs.15.12` la: `sedērent:` → `sedērent;`

436. **15:16** (punct) 2.4 no comma before et joining objects, none between the objects and pervāstāvit (edge: the comma after Thersā kept usque ā Thersā with fīnēs)
    **Apply:** `2Kgs.15.16` la: `Thapsam,` → `Thapsam`
    **Apply:** `2Kgs.15.16` la: `Thersā,` → `Thersā`

437. **16:5** (para,punct) 2.4 no comma before et joining the two subjects; 2.7 the war a new episode (Tum), NRSVue breaks (edge: the paragraph)
    **Apply:** `2Kgs.16.5` la: `\v 5` → `\p \v 5`
    **Apply:** `2Kgs.16.5` la: `rēx, et` → `rēx et`

438. **16:6** (punct) brackets round the ablative absolute → commas (edge, convention); note kept
    **Apply:** `2Kgs.16.6` la: `Ēlatham (exāctīs` → `Ēlatham, exāctīs`
    **Apply:** `2Kgs.16.6` la: `Jūdæīs)` → `Jūdæīs,`

439. **16:9** (punct) 2.4 no comma between subject and verb, the participle phrase marked off instead (edge: or no comma at all); 2.2 colon → ;
    **Apply:** `2Kgs.16.9` la: `inductus` → `inductus,`
    **Apply:** `2Kgs.16.9` la: `rēx,` → `rēx`
    **Apply:** `2Kgs.16.9` la: `invāsit:` → `invāsit;`

440. **16:17** (para,punct) 2.2 colon → ; ; 2.7 the furnishings a new section, NRSVue breaks (edge: the paragraph)
    **Apply:** `2Kgs.16.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Kgs.16.17` la: `dētrāxit:` → `dētrāxit;`

441. **17:4** (punct) brackets kept (commas would pile up; edge), the comma before them moved after them to close the ablative absolute
    **Apply:** `2Kgs.17.4` la: `dēfectiōne,` → `dēfectiōne`
    **Apply:** `2Kgs.17.4` la: `mittēbat)` → `mittēbat),`

442. **17:17** (punct) 2.2 verse-final colon announcing nothing → ; at the main joint of the long period 17:7–18 (edge: ; resuming with ob hæc, inquam, or ,)
    **Apply:** `2Kgs.17.17` la: `addictī:` → `addictī;`

443. **17:19** (punct) verse-final colon after the ablative absolute before the main clause (17:20 repudiāvit) → , (high); no comma inside the ablative absolute after etiam (edge)
    **Apply:** `2Kgs.17.19` la: `etiam,` → `etiam`
    **Apply:** `2Kgs.17.19` la: `tenentibus:` → `tenentibus,`

444. **17:21** (punct) 2.4 participle phrase marked off rather than a comma between subject and object (edge); colon before the relative per quem → ,; no comma before et joining the participles
    **Apply:** `2Kgs.17.21` la: `Dāvīdis Isrāēlītæ,` → `Dāvīdis, Isrāēlītæ`
    **Apply:** `2Kgs.17.21` la: `creāverant:` → `creāverant,`
    **Apply:** `2Kgs.17.21` la: `retractī,` → `retractī`

445. **17:25** (para,punct) 2.3 colon after the ut prīmum clause → ,; 2.7 the lions a new episode (Sed), NRSVue breaks (edge: the paragraph)
    **Apply:** `2Kgs.17.25` la: `\v 25` → `\p \v 25`
    **Apply:** `2Kgs.17.25` la: `colōnī:` → `colōnī,`

446. **17:29** (para,punct) 2.3 colon before the prout clause → ,; 2.7 Sed illī turns from the priest to the nations' gods, NRSVue breaks (edge: the paragraph)
    **Apply:** `2Kgs.17.29` la: `\v 29` → `\p \v 29`
    **Apply:** `2Kgs.17.29` la: `posuerant:` → `posuerant,`

447. **17:34** (punct) brackets round the relative clause → commas (edge, convention)
    **Apply:** `2Kgs.17.34` la: `Jācōbō (cui` → `Jācōbō, cui`
    **Apply:** `2Kgs.17.34` la: `Isrāēlis)` → `Isrāēlis,`

448. **17:36** (punct) brackets round the relative clause → commas (edge, convention); 2.4 no comma before -que joining the ablatives
    **Apply:** `2Kgs.17.36` la: `Jōvam (ā` → `Jōvam, ā`
    **Apply:** `2Kgs.17.36` la: `vī,` → `vī`
    **Apply:** `2Kgs.17.36` la: `fuissent)` → `fuissent,`

449. **17:40** (punct) 2.4 participle phrase marked off; no comma between the subject illæ gentēs and its verbs in 17:41 (edge)
    **Apply:** `2Kgs.17.40` la: `retinentēs` → `retinentēs,`
    **Apply:** `2Kgs.17.40` la: `gentēs,` → `gentēs`

450. **17:41** (punct) 4B short et … et phrases without comma (edge: members verb phrases); 2.2 colon → ;
    **Apply:** `2Kgs.17.41` la: `sunt,` → `sunt`
    **Apply:** `2Kgs.17.41` la: `coluērunt:` → `coluērunt;`

451. **18:4** (punct) brackets round the quoniam clause → commas (edge, convention); 2.2 verse-final colon leading into nothing, 18:5 a new statement → .
    **Apply:** `2Kgs.18.4` la: `factum (quoniam` → `factum, quoniam`
    **Apply:** `2Kgs.18.4` la: `adolēbant)` → `adolēbant,`
    **Apply:** `2Kgs.18.4` la: `appellāvit:` → `appellāvit.`

452. **18:11** (punct) brackets round the relative clause → commas (edge, convention); 2.2 colon before the dependent quandoquidem clause (18:12) → ,
    **Apply:** `2Kgs.18.11` la: `Hābōre (quæ` → `Hābōre, quæ`
    **Apply:** `2Kgs.18.11` la: `positæ) conlocāvit:` → `positæ, conlocāvit,`

453. **18:26** (punct) brackets kept round the enim aside (commas would pile up), the stray comma before the bracket moved after it; 2.4 the relative quī … erant marked off inside the ablative absolute (edge: or leave it unmarked inside the phrase)
    **Apply:** `2Kgs.18.26` la: `Syriacē,` → `Syriacē`
    **Apply:** `2Kgs.18.26` la: `scīre)` → `scīre),`
    **Apply:** `2Kgs.18.26` la: `audientibus` → `audientibus,`
    **Apply:** `2Kgs.18.26` la: `erant` → `erant,`

454. **18:28** (para,punct) 2.4 the apposition rēgis Assyriæ closed by a comma; no comma before et joining the two participles of inquit; 2.7 \p (edge): the NRSVue breaks, Rabshakeh turns to the people on the wall, same speaker as 18:27
    **Apply:** `2Kgs.18.28` la: `\v 28` → `\p \v 28`
    **Apply:** `2Kgs.18.28` la: `Assyriæ` → `Assyriæ,`
    **Apply:** `2Kgs.18.28` la: `stāns,` → `stāns`

455. **19:22** (punct) 2.5 new question after ? → capital (high); verse-final colon → . with 19:23 Per… (edge: the colon may stand as announcing the explanation)
    **Apply:** `2Kgs.19.22` la: `in quem` → `In quem`
    **Apply:** `2Kgs.19.22` la: `Isrāēlītārum:` → `Isrāēlītārum.`

456. **19:23** (punct) capital Per with 19:22's full stop (edge, see 19:22); 5A no comma after et before the ablative absolute, none before et joining its two nouns (high)
    **Apply:** `2Kgs.19.23` la: `per nūntiōs` → `Per nūntiōs`
    **Apply:** `2Kgs.19.23` la: `et,` → `et`
    **Apply:** `2Kgs.19.23` la: `prōcēritāte,` → `prōcēritāte`

457. **19:25** (punct) 2.4 no comma before the accusative and infinitive (high); verse-final colon → , (19:26 eārumque … percellendōs esse continues the same accusative and infinitive; high); capital Urbēs after ? (edge: the infinitives explain hoc and stand as their own sentence; or keep lowercase as part of the question)
    **Apply:** `2Kgs.19.25` la: `audīstī,` → `audīstī`
    **Apply:** `2Kgs.19.25` la: `urbēs` → `Urbēs`
    **Apply:** `2Kgs.19.25` la: `īrī:` → `īrī,`

458. **19:29** (punct) 2.3 colons between parallel clauses → ; (high); the relative quod marked off after eō (edge: the comma decides eō quod = 'with what grows', not 'because')
    **Apply:** `2Kgs.19.29` la: `restibilī:` → `restibilī;`
    **Apply:** `2Kgs.19.29` la: `eō` → `eō,`
    **Apply:** `2Kgs.19.29` la: `prōveniet:` → `prōveniet;`

459. **20:8** (para,punct) 2.1 indirect question loses ? (flag); 2.4 no comma before the acc. and inf. nor before et joining its two halves; the question closed by a comma; 2.7 \p (edge): NRSVue breaks, the sign exchange begins
    **Apply:** `2Kgs.20.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Kgs.20.8` la: `scīret,` → `scīret`
    **Apply:** `2Kgs.20.8` la: `sānandum,` → `sānandum`
    **Apply:** `2Kgs.20.8` la: `ascēnsūrum?` → `ascēnsūrum,`

460. **20:15** (para,punct) 2.7 change of speaker twice: Isaiah asks again (\p before \v), Hezekiah answers (inline \p) (high); new sentence after inquit, the first sentence complete (edge; 1738 inquit:)
    **Apply:** `2Kgs.20.15` la: `\v 15` → `\p \v 15`
    **Apply:** `2Kgs.20.15` la: `vīdērunt?”` → `vīdērunt?” \p`
    **Apply:** `2Kgs.20.15` la: `inquit, “nihil` → `inquit. “Nihil`

461. **20:20** (para,punct) 2.4 no comma after utque before the ablative absolute (high); 2.7 \p (edge): NRSVue heading at the closing formula; the Latin turns from story to summary
    **Apply:** `2Kgs.20.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Kgs.20.20` la: `utque,` → `utque`

462. **21:17** (para,punct) 2.4 no comma before -que joining two phrases of one verb (high); 2.7 \p (edge): NRSVue breaks at the closing formula
    **Apply:** `2Kgs.21.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Kgs.21.17` la: `gestīs,` → `gestīs`

463. **22:10** (punct) 2.2 the acc. and inf. explains hoc: colon (as 1:4, edge), then ; so eumque recitāvit is not read inside the report
    **Apply:** `2Kgs.22.10` la: `nūntiāvit,` → `nūntiāvit:`
    **Apply:** `2Kgs.22.10` la: `trāditum,` → `trāditum;`

464. **22:11** (para) 2.7 \p (edge): NRSVue breaks at 22:10 and 22:11; Castellio's sentence allows only 22:11, the king's response
    **Apply:** `2Kgs.22.11` la: `\v 11` → `\p \v 11`

465. **22:14** (punct) ruling 4B no commas in the et-list of bare names (edge: Helcīās pontifex has a title); apposition opened after Sellumī as 22:3 (edge); 2.2 colon → . before the relative connective Quam (high); verse-final colon → , (the ubi clause's main verb is 22:15's fāta est) (high)
    **Apply:** `2Kgs.22.14` la: `pontifex,` → `pontifex`
    **Apply:** `2Kgs.22.14` la: `Ahīchāmus,` → `Ahīchāmus`
    **Apply:** `2Kgs.22.14` la: `Achobōr,` → `Achobōr`
    **Apply:** `2Kgs.22.14` la: `Sāphān,` → `Sāphān`
    **Apply:** `2Kgs.22.14` la: `Sellumī` → `Sellumī,`
    **Apply:** `2Kgs.22.14` la: `habitantem: quam` → `habitantem. Quam`
    **Apply:** `2Kgs.22.14` la: `adlocūtī:` → `adlocūtī,`

466. **23:4** (para,punct) edge: \p where NRSVue breaks (the purge begins), capital after 3's new full stop; 2.4 no commas in the datives sharing jussit or the et … et list; colon → ;
    **Apply:** `2Kgs.23.4` la: `\v 4 jussitque` → `\p \v 4 Jussitque`
    **Apply:** `2Kgs.23.4` la: `maximō,` → `maximō`
    **Apply:** `2Kgs.23.4` la: `sacerdōtibus,` → `sacerdōtibus`
    **Apply:** `2Kgs.23.4` la: `Baalī,` → `Baalī`
    **Apply:** `2Kgs.23.4` la: `lūcō,` → `lūcō`
    **Apply:** `2Kgs.23.4` la: `facta:` → `facta;`

467. **23:13** (punct) edge: detached apposition Solomō, Isrāēlītārum rēx, (title after the name)
    **Apply:** `2Kgs.23.13` la: `Solomō` → `Solomō,`
    **Apply:** `2Kgs.23.13` la: `rēx` → `rēx,`

468. **23:24** (para,punct) edge: \p where NRSVue breaks (back to the purge after the Passover); 4B no commas in the et … et list; colon before ut → ,
    **Apply:** `2Kgs.23.24` la: `\v 24` → `\p \v 24`
    **Apply:** `2Kgs.23.24` la: `ventriloquōs,` → `ventriloquōs`
    **Apply:** `2Kgs.23.24` la: `dīvīnōs,` → `dīvīnōs`
    **Apply:** `2Kgs.23.24` la: `larēs,` → `larēs`
    **Apply:** `2Kgs.23.24` la: `deōs,` → `deōs`
    **Apply:** `2Kgs.23.24` la: `Jōsīās:` → `Jōsīās,`

469. **24:15** (punct) edge: 4B no commas in the et … et list of short ablatives (the list goes on in 16 with longer members, which keep theirs)
    **Apply:** `2Kgs.24.15` la: `rēge,` → `rēge`
    **Apply:** `2Kgs.24.15` la: `mātre,` → `mātre`
    **Apply:** `2Kgs.24.15` la: `proceribus,` → `proceribus`
    **Apply:** `2Kgs.24.15` la: `spadōnibus,` → `spadōnibus`

470. **25:23** (punct) colon closing the postquam clause → , (high); verse-final colon before 24's Quibus (relative connective) → . (high); edge: no comma before the acc. + inf. Godolīam … esse (it explains Quod), none before et in the A, B, C et D series of names; cum … tum keeps its comma
    **Apply:** `2Kgs.25.23` la: `intellēxērunt,` → `intellēxērunt`
    **Apply:** `2Kgs.25.23` la: `præfectum:` → `præfectum,`
    **Apply:** `2Kgs.25.23` la: `Nethōphātīta,` → `Nethōphātīta`
    **Apply:** `2Kgs.25.23` la: `suīs:` → `suīs.`
