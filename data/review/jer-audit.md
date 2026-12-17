# Jer: the final audit's changes

Built by `python -m pipeline audit Jer --proposals` from the readers' verses (`data/review/audit/Jer/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **4:18** (slip,punct) S: consecutive ut needs the subjunctive: permānet (permānō, subj.), not permanet (permaneō, ind.); Hebrew נָגַע עַד־לִבֵּךְ "it reaches your heart"; 1738 permanet (leaf 878 col 1) unmarked; 2.2 colon → ;
    **Apply:** `Jer.4.18` la: `faciunt:` → `faciunt;`
    **Apply:** `Jer.4.18` la: `permanet.` → `permānet.`

2. **19:11** (slip) misprint: 1738 *iustum* (leaf 893 col 1 l.101; 1750 l.115631 the same) for *istum*, the Hebrew's "this people"; 1554 prints *Sic ego iſtum populum urbemque frangam* (canvas 458, page image seen, crop sources/archive/crops/jer19_11-1554.jpg). text/orig keeps 1738's misprint (reader r3)
    **Apply:** `Jer.19.11` la: `jūstum` → `istum`

3. **32:38** (slip) misprint: 1738 *ipse se* (leaf 908 col 1 l.101; 1750 l.117716 the same) for *ipsi*, agreeing with *eōs*/*iīs*; 1554 prints *et ipſi ſe mihi populum* (canvas 466, page image seen, crop sources/archive/crops/jer32_38-1554.jpg), as Ezek 37:23 *et ipſi ſe mihi po-* (1750 l.128045). text/orig keeps 1738's misprint (reader r5)
    **Apply:** `Jer.32.38` la: `ipse` → `ipsī`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **12:11** (form,punct) S: rēgiō (of rēgius) for the noun regiō, as 12:12 (1738 regio, leaf 887 col 0 line 13); 2.2 colon → ;
    **Apply:** `Jer.12.11` la: `mē:` → `mē;`
    **Apply:** `Jer.12.11` la: `rēgiō,` → `regiō,`

5. **16:6** (form) S: glabrandisve → glabrandīsve, the ablative plural keeps its ī before -ve (as meīsve, malīsve, paucīsve elsewhere in the text)
    **Apply:** `Jer.16.6` la: `glabrandisve` → `glabrandīsve`

6. **16:7** (form) S: maternove → maternōve, ablative ō before -ve (as caprīnōve, malōve, lectōve elsewhere)
    **Apply:** `Jer.16.7` la: `maternove` → `maternōve`

7. **16:20** (form) S: Hominem nē → Hominemne, the question's enclitic (indignant accusative and infinitive), not nē; 1738 prints Hominem ne apart (leaf 891, col 0, line 66); as 1 Sam 25:10 Isne
    **Apply:** `Jer.16.20` la: `Hominem nē` → `Hominemne`

8. **22:15** (form,punct) S: esset → ēsset (edō, eat, beside biberet; lookup ēsset ← edō); page esset (leaf 896, col 0, line 36); after-? flag: Cumque begins a statement (2.5)
    **Apply:** `Jer.22.15` la: `esset` → `ēsset`
    **Apply:** `Jer.22.15` la: `cumque` → `Cumque`

9. **31:20** (form,punct) S: the enclitic -ne written apart (page 906/1/16 Pretiosus ne), joined as 1 Sam 25:10; after-? flag: aut … ? stays (alternative), Quoniam begins a sentence; colon → ;; no comma after ideōque before the ablative absolute
    **Apply:** `Jer.31.20` la: `Pretiōsus ne` → `Pretiōsusne`
    **Apply:** `Jer.31.20` la: `quoniam` → `Quoniam`
    **Apply:** `Jer.31.20` la: `meminerō:` → `meminerō;`
    **Apply:** `Jer.31.20` la: `ideōque,` → `ideōque`

10. **35:16** (form) S: macron as Jōnādābus/Jōnādābō (35:6, 8, 10, 19; 2 Sam 13; 2 Kgs 10)
    **Apply:** `Jer.35.16` la: `Jōnādabī` → `Jōnādābī`

11. **35:18** (form,punct) S: macron as 35:16; apposition marked; ; after the quoniam clause before its main clause (35:19) → ,
    **Apply:** `Jer.35.18` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.35.18` la: `Jōnādabī` → `Jōnādābī`
    **Apply:** `Jer.35.18` la: `fēcistis;` → `fēcistis,`

12. **46:9** (form,punct) S: Lybiesque → Libyēsque, the settled form (Ezek 30:5, Nahum 3:9 Libyēs; phase 2 flagged it unknown; printed Lybiesque, leaf 922 col 0 line 27); vocatives marked off; colons → ;; no comma before et ending the list
    **Apply:** `Jer.46.9` la: `Ascendite equī: furite quadrīgæ:` → `Ascendite, equī; furite, quadrīgæ;`
    **Apply:** `Jer.46.9` la: `Lybiesque clipeātī,` → `Libyēsque clipeātī`

13. **48:31** (punct,form) a new clause with its own verb: comma → ;; macron: the suffix *-ēnsis* is long (as *Nethōphātēnsis*), accusative plural *-ēnsēs* (Claude)
    **Apply:** `Jer.48.31` la: `conquerēns,` → `conquerēns;`
    **Apply:** `Jer.48.31` la: `Cirheresenses` → `Cirheresēnsēs`

14. **48:36** (punct,form) capital after 48:35's full stop; colon between parallel clauses → ;; colon before the dependent quandoquidem → ,; 5A no comma after quandoquidem before the nested relative; macron: the suffix *-ēnsis* is long (Claude)
    **Apply:** `Jer.48.36` la: `ergō` → `Ergō`
    **Apply:** `Jer.48.36` la: `rītū sonat: \q2 mihi` → `rītū sonat; \q2 mihi`
    **Apply:** `Jer.48.36` la: `Cirheresensibus` → `Cirheresēnsibus`
    **Apply:** `Jer.48.36` la: `rītū sonat: \q2 quandoquidem,` → `rītū sonat, \q2 quandoquidem`

15. **49:3** (form,punct) form: sēpēs → sæpēs (decision 18); vocatives marked off; colon leading into nothing → ;; colon before dependent sīquidem → ,
    **Apply:** `Jer.49.3` la: `Ejulā` → `Ejulā,`
    **Apply:** `Jer.49.3` la: `Hāis:` → `Hāis;`
    **Apply:** `Jer.49.3` la: `vōciferāminī` → `vōciferāminī,`
    **Apply:** `Jer.49.3` la: `sēpēs:` → `sæpēs,`

16. **49:8** (punct,form) 2.2 colons leading into nothing → ;; ; before nam; macron: the suffix *-ēnsis* is long, as Ezekiel's *Dedanēnsēs* (Claude)
    **Apply:** `Jer.49.8` la: `Fugite:` → `Fugite;`
    **Apply:** `Jer.49.8` la: `vertite:` → `vertite;`
    **Apply:** `Jer.49.8` la: `Dedanenses:` → `Dedanēnsēs;`

17. **49:16** (form,punct) form: terribilitas → terribilitās (Gaffiot -ās); no comma before et joining two subjects; no comma before comparative quam; verse-final colon (17 eritque goes on) → ;
    **Apply:** `Jer.49.16` la: `terribilitas,` → `terribilitās`
    **Apply:** `Jer.49.16` la: `nīdificāveris,` → `nīdificāveris`
    **Apply:** `Jer.49.16` la: `Jōva:` → `Jōva;`

18. **51:12** (form,punct) form: componite → compōnite (compōnō); colons leading into nothing → ;; 4B et … et without comma
    **Apply:** `Jer.51.12` la: `extollite:` → `extollite;`
    **Apply:** `Jer.51.12` la: `firmāte:` → `firmāte;`
    **Apply:** `Jer.51.12` la: `custōdēs:` → `custōdēs;`
    **Apply:** `Jer.51.12` la: `componite;` → `compōnite;`
    **Apply:** `Jer.51.12` la: `dēcrēvit,` → `dēcrēvit`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

19. **1:12** (para,punct,note) 2.7 change of speaker (God answers): \p; ; before nam; note before the closing full stop
    **Apply:** `Jer.1.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Jer.1.12` la: `inquit:` → `inquit;`
    **Apply:** `Jer.1.12` la: `mātūrābō.\f` → `mātūrābō\f`
    **Apply:** `Jer.1.12` la: `(Castelliō).\f*”` → `(Castelliō).\f*.”`

20. **10:11** (punct,note) 2.4 no comma before et joining two phrases; note before the closing full stop
    **Apply:** `Jer.10.11` la: `terrā,` → `terrā`
    **Apply:** `Jer.10.11` la: `tollentur.\f` → `tollentur\f`
    **Apply:** `Jer.10.11` la: `sunt.\f*` → `sunt.\f*.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

21. **1:1** (punct) 2.4 detached apposition Helcīæ fīliī marked off (as 1:2)
    **Apply:** `Jer.1.1` la: `Jēremīæ` → `Jēremīæ,`
    **Apply:** `Jer.1.1` la: `fīliī` → `fīliī,`

22. **1:3** (punct) 2.4 apposition Jōsīæ fīliī, Jūdææ rēgis marked off (as for Sedecīæ)
    **Apply:** `Jer.1.3` la: `Jōācimī` → `Jōācimī,`
    **Apply:** `Jer.1.3` la: `fīliī Jūdææ` → `fīliī, Jūdææ`

23. **1:5** (punct) 2.2 colon leads nowhere → ;; 2.4 no comma after et before the nested priusquam clause
    **Apply:** `Jer.1.5` la: `nōveram:` → `nōveram;`
    **Apply:** `Jer.1.5` la: `et,` → `et`

24. **1:7** (punct) 2.2 ; before nam
    **Apply:** `Jer.1.7` la: `puerum:` → `puerum;`

25. **1:8** (punct) 2.2 ; before enim
    **Apply:** `Jer.1.8` la: `timētō:` → `timētō;`

26. **1:9** (punct) 2.4 ablative absolute closed by a comma (after the connective Tum, no opening comma)
    **Apply:** `Jer.1.9` la: `suā` → `suā,`

27. **1:10** (punct) 2.2 colon between the two infinitive groups leads nowhere → ;
    **Apply:** `Jer.1.10` la: `ēvertendum:` → `ēvertendum;`

28. **1:17** (punct) 2.4 participle phrase accīnctus latera marked off; 2.2 colon before the dependent nē clause → ,
    **Apply:** `Jer.1.17` la: `vērō` → `vērō,`
    **Apply:** `Jer.1.17` la: `pertimēsce:` → `pertimēsce,`

29. **1:18** (punct) 2.4 series A, B et C: no comma before et (twice)
    **Apply:** `Jer.1.18` la: `columnam,` → `columnam`
    **Apply:** `Jer.1.18` la: `sacerdōtēs,` → `sacerdōtēs`

30. **2:5** (punct) 2.1 the question runs on into 2:6 (neque cōgitārent continues the ut clause): ? moves to 2:6
    **Apply:** `Jer.2.5` la: `sequerentur?` → `sequerentur,`

31. **2:6** (punct) 2.1 the question begun in 2:5 ends here
    **Apply:** `Jer.2.6` la: `habitātam.` → `habitātam?`

32. **2:7** (punct) 2.2 colon leads nowhere → ; before the relative connective quō
    **Apply:** `Jer.2.7` la: `vēscerēminī:` → `vēscerēminī;`

33. **2:13** (punct) 2.4 no comma before et joining two adjectives
    **Apply:** `Jer.2.13` la: `frāctās,` → `frāctās`

34. **2:14** (punct) 2.4 no comma before aut joining two nouns; 2.5 capital after ? (a new question)
    **Apply:** `Jer.2.14` la: `Isrāēlīta,` → `Isrāēlīta`
    **Apply:** `Jer.2.14` la: `cūr` → `Cūr`

35. **2:16** (punct) 2.4 no comma before -que joining two names
    **Apply:** `Jer.2.16` la: `quoque,` → `quoque`

36. **2:20** (punct) 2.4 no commas round the accusative and infinitive object of prōmīserīs; 2.2 colon before the main clause after the cum clause → ,
    **Apply:** `Jer.2.20` la: `tū,` → `tū`
    **Apply:** `Jer.2.20` la: `commissūram, prōmīserīs:` → `commissūram prōmīserīs,`

37. **2:21** (punct) 2.4 no comma before -que joining two ablatives
    **Apply:** `Jer.2.21` la: `vīte,` → `vīte`

38. **2:22** (punct) 2.2 colon closing the sī clause → ,
    **Apply:** `Jer.2.22` la: `adhibueris:` → `adhibueris,`

39. **2:23** (punct) 2.4 no comma inside the accusative and infinitive (-que); 2.2 colon between two commands → ;
    **Apply:** `Jer.2.23` la: `pollūtam,` → `pollūtam`
    **Apply:** `Jer.2.23` la: `viam:` → `viam;`

40. **2:25** (punct) paren: inquis as a speech tag, the quotation closed round it
    **Apply:** `Jer.2.25` la: `vērō, (inquis,)` → `vērō,” inquis,`
    **Apply:** `Jer.2.25` la: `quīn` → `“quīn`

41. **2:26** (punct) 2.4 no comma before atque ending the series
    **Apply:** `Jer.2.26` la: `sacerdōtēs,` → `sacerdōtēs`

42. **2:27** (punct) 2.4 no comma between the adverbial and its verb; comma before the ut clause
    **Apply:** `Jer.2.27` la: `tempore, petunt` → `tempore petunt,`

43. **2:28** (punct) 2.5 capital after ? (a new sentence); 2.2 colon before the dependent quandoquidem clause → ,
    **Apply:** `Jer.2.28` la: `surgant,` → `Surgant,`
    **Apply:** `Jer.2.28` la: `sunt:` → `sunt,`

44. **2:31** (punct) 2.4 vocative takes a comma (the colon led nowhere); 2.5 capital after ? (a new question)
    **Apply:** `Jer.2.31` la: `sæculum:` → `sæculum,`
    **Apply:** `Jer.2.31` la: `cūr sibi` → `Cūr sibi`

45. **2:32** (punct) 2.5 capital after ? (a statement begins)
    **Apply:** `Jer.2.32` la: `et` → `Et`

46. **2:36** (punct) 2.5 capital after ? (a statement begins)
    **Apply:** `Jer.2.36` la: `etiam` → `Etiam`

47. **2:37** (punct) 2.2 colon before the dependent quoniam clause → ,
    **Apply:** `Jer.2.37` la: `capite:` → `capite,`

48. **3:2** (punct) 2.2 colon before the relative connective quæ leads nowhere → ;
    **Apply:** `Jer.3.2` la: `sīs:` → `sīs;`

49. **3:4** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.3.4` la: `tuum,` → `tuum`

50. **3:5** (punct) 2.4 et … et with two short members: no comma (ruling 4B)
    **Apply:** `Jer.3.5` la: `potes,` → `potes`

51. **3:6** (punct) 2.4 participle phrase marked off after Ea; no comma before et joining two phrases under commeāns
    **Apply:** `Jer.3.6` la: `Ea` → `Ea,`
    **Apply:** `Jer.3.6` la: `montēs,` → `montēs`

52. **3:8** (punct) 2.2 colon before the main clause (tamen …) → ,
    **Apply:** `Jer.3.8` la: `dedissem:` → `dedissem,`

53. **3:9** (punct) 2.2 colon closing the cum clause before the main clause in 3:10 → ,
    **Apply:** `Jer.3.9` la: `lignīsque:` → `lignīsque,`

54. **3:11** (punct) 2.4 no comma before comparative quam
    **Apply:** `Jer.3.11` la: `Isrāēlītis,` → `Isrāēlītis`

55. **3:18** (punct) 2.4 no comma between the two prepositional phrases of venient
    **Apply:** `Jer.3.18` la: `terrā,` → `terrā`

56. **3:19** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.3.19` la: `cōgitāveram,` → `cōgitāveram`

57. **3:23** (punct) 2.2 colon between two contrasting clauses → ;
    **Apply:** `Jer.3.23` la: `montāna:` → `montāna;`

58. **3:24** (punct) 2.4 no comma before -que in the series; the apposition closed before the verb
    **Apply:** `Jer.3.24` la: `fīliōs, fīliāsque` → `fīliōs fīliāsque,`

59. **3:25** (punct) ruling 4B: tum … tum with short members, no comma
    **Apply:** `Jer.3.25` la: `nōs,` → `nōs`

60. **4:1** (punct) 2.4 vocative Isrāēlīta marked off; 2.2 colon leads nowhere → ;
    **Apply:** `Jer.4.1` la: `redieris` → `redieris,`
    **Apply:** `Jer.4.1` la: `redībis:` → `redībis;`

61. **4:2** (punct) 2.4 no comma before -que closing the series
    **Apply:** `Jer.4.2` la: `jūre,` → `jūre`

62. **4:3** (punct) 2.2 sīc monet introduces the speech: colon
    **Apply:** `Jer.4.3` la: `Hierosolymītānōs.` → `Hierosolymītānōs:`

63. **4:4** (punct) 2.4 no comma before et joining two vocatives
    **Apply:** `Jer.4.4` la: `Jūdæī,` → `Jūdæī`

64. **4:6** (punct) 2.2 colons between commands → ; and ,; ; before nam
    **Apply:** `Jer.4.6` la: `versus:` → `versus;`
    **Apply:** `Jer.4.6` la: `corrōborāminī:` → `corrōborāminī,`
    **Apply:** `Jer.4.6` la: `stāte:` → `stāte;`

65. **4:11** (punct) 2.4 no comma before et joining two datives
    **Apply:** `Jer.4.11` la: `populō,` → `populō`

66. **4:12** (punct) 2.4 no comma before comparative quam (no verb follows) nor between subject and verb; 2.2 colon leads nowhere → ;
    **Apply:** `Jer.4.12` la: `plēnior,` → `plēnior`
    **Apply:** `Jer.4.12` la: `tālia,` → `tālia`
    **Apply:** `Jer.4.12` la: `venit:` → `venit;`

67. **4:14** (punct) 2.2 colon before a new sentence (a question) → .; capital
    **Apply:** `Jer.4.14` la: `cōnservēris:` → `cōnservēris.`
    **Apply:** `Jer.4.14` la: `quousque` → `Quousque`

68. **4:19** (punct) 2.2 colon before the dependent quippe cum clause → ,
    **Apply:** `Jer.4.19` la: `nequeam:` → `nequeam,`

69. **4:21** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Jer.4.21` la: `quousque` → `Quousque`

70. **4:22** (punct) 2.2 the quoniam clause leads into the main clause videō (4:23): colon → ,
    **Apply:** `Jer.4.22` la: `indoctī:` → `indoctī,`

71. **4:23** (punct) 2.4 no comma before et joining two adjectives
    **Apply:** `Jer.4.23` la: `squālentem,` → `squālentem`

72. **4:26** (punct) 2.4 no comma before et joining two ablatives of agent/cause
    **Apply:** `Jer.4.26` la: `Jōvā,` → `Jōvā`

73. **4:29** (punct) 2.2 colon between two main clauses → ;
    **Apply:** `Jer.4.29` la: `scandunt:` → `scandunt;`

74. **4:30** (punct) 2.4 vocative perdita marked off; 2.5 capital after ? (a new sentence); 2.2 colon leads nowhere → ;
    **Apply:** `Jer.4.30` la: `vērō perdita` → `vērō, perdita,`
    **Apply:** `Jer.4.30` la: `coccum` → `Coccum`
    **Apply:** `Jer.4.30` la: `faciēs:` → `faciēs;`

75. **5:1** (punct) 2.2 colon closing the sī clause before the apodosis → ,
    **Apply:** `Jer.5.1` la: `studeat:` → `studeat,`

76. **5:2** (punct) 2.3 ; after the sī clause → ,
    **Apply:** `Jer.5.2` la: `dīcunt;` → `dīcunt,`

77. **5:3** (punct) 2.5 capital after ? (a new sentence); 2.2 colon leads nowhere → ;
    **Apply:** `Jer.5.3` la: `verberās` → `Verberās`
    **Apply:** `Jer.5.3` la: `dolent:` → `dolent;`

78. **5:5** (punct) 2.2 ; before nam
    **Apply:** `Jer.5.5` la: `adloquar:` → `adloquar;`

79. **5:7** (punct) 2.5 capital after ? (a new sentence)
    **Apply:** `Jer.5.7` la: `tuī` → `Tuī`

80. **5:9** (punct) 2.2 the colon after the tag leads into the alternative question (aut): → ,
    **Apply:** `Jer.5.9` la: `Jōva:` → `Jōva,`

81. **5:10** (punct) 2.2 colon between commands → ;
    **Apply:** `Jer.5.10` la: `agātis:` → `agātis;`

82. **5:11** (punct) 2.4 no comma before -que joining two subjects
    **Apply:** `Jer.5.11` la: `Isrāēlītæ,` → `Isrāēlītæ`

83. **5:12** (punct) 2.4 no comma before aut joining the accusative-and-infinitive objects nor between them and negant
    **Apply:** `Jer.5.12` la: `esse,` → `esse`
    **Apply:** `Jer.5.12` la: `ēventūrum,` → `ēventūrum`
    **Apply:** `Jer.5.12` la: `vīsūrōs,` → `vīsūrōs`

84. **5:15** (punct) 2.2 colon before the relative clause of 5:16 → ,
    **Apply:** `Jer.5.15` la: `intellegēs:` → `intellegēs,`

85. **5:17** (punct) 2.2 colons in a series of parallel clauses → ;
    **Apply:** `Jer.5.17` la: `vīctum:` → `vīctum;`
    **Apply:** `Jer.5.17` la: `fīliās:` → `fīliās;`
    **Apply:** `Jer.5.17` la: `bovēs:` → `bovēs;`

86. **5:21** (punct) 2.2 colon inside the relative clause → ,
    **Apply:** `Jer.5.21` la: `cernitis:` → `cernitis,`

87. **5:23** (punct) 2.4 participle phrase marked off after the subject
    **Apply:** `Jer.5.23` la: `hī` → `hī,`

88. **5:27** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.5.27` la: `fraudibus:` → `fraudibus;`

89. **5:28** (punct) 2.2 colon after the quantō clause before the main tantō clause → ,
    **Apply:** `Jer.5.28` la: `nitēscuntque:` → `nitēscuntque,`

90. **5:29** (punct) 2.2 the colon after the tag leads into the alternative question (aut): → ,
    **Apply:** `Jer.5.29` la: `Jōva:` → `Jōva,`

91. **5:31** (punct) 2.2 colon before a new sentence (a question) → .; capital
    **Apply:** `Jer.5.31` la: `amat:` → `amat.`
    **Apply:** `Jer.5.31` la: `quid` → `Quid`

92. **6:1** (punct) 2.4 vocative marked off; ; before nam; no comma before et joining two subjects of ingruit
    **Apply:** `Jer.6.1` la: `Ēluctāminī` → `Ēluctāminī,`
    **Apply:** `Jer.6.1` la: `signum:` → `signum;`
    **Apply:** `Jer.6.1` la: `septentriōnibus,` → `septentriōnibus`

93. **6:4** (punct) 2.2 colon between commands → ;; 2.4 no comma after the conjunction quod before the ablative absolute
    **Apply:** `Jer.6.4` la: `bellum:` → `bellum;`
    **Apply:** `Jer.6.4` la: `quod,` → `quod`

94. **6:7** (punct) 2.3 ; after the dependent ut clause → ,; 2.2 colon leads nowhere → ;
    **Apply:** `Jer.6.7` la: `scatūrit;` → `scatūrit,`
    **Apply:** `Jer.6.7` la: `ēbullit:` → `ēbullit;`

95. **6:8** (punct) 2.4 vocative marked off
    **Apply:** `Jer.6.8` la: `Ēmendāre` → `Ēmendāre,`

96. **6:9** (punct) 2.3 two main clauses (statement, command) joined by a bare comma → ;
    **Apply:** `Jer.6.9` la: `Isrāēlītārum,` → `Isrāēlītārum;`

97. **6:11** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.6.11` la: `vīcātim,` → `vīcātim`

98. **6:13** (punct) 2.2 colon between two parallel clauses → ;
    **Apply:** `Jer.6.13` la: `sunt:` → `sunt;`

99. **6:15** (punct) 2.2 colons between main clauses → ;
    **Apply:** `Jer.6.15` la: `sciunt:` → `sciunt;`
    **Apply:** `Jer.6.15` la: `eōs:` → `eōs;`

100. **6:18** (punct) 2.4 vocative gentēs marked off; 2.2 the colon leads into a further command (6:19) → ;
    **Apply:** `Jer.6.18` la: `audīte` → `audīte,`
    **Apply:** `Jer.6.18` la: `multitūdō:` → `multitūdō;`

101. **6:19** (punct) 2.4 vocative marked off
    **Apply:** `Jer.6.19` la: `audī` → `audī,`

102. **6:20** (punct) 2.5 capital after ? (a statement begins); 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.6.20` la: `nōn litant` → `Nōn litant`
    **Apply:** `Jer.6.20` la: `vestræ:` → `vestræ;`

103. **6:25** (punct) 2.2 ; before nam
    **Apply:** `Jer.6.25` la: `facite:` → `facite;`

104. **6:26** (punct) 2.4 no comma inside perinde ac sī, nor after et before the nested clause; 2.2 colon before the dependent quoniam clause → ,
    **Apply:** `Jer.6.26` la: `perinde,` → `perinde`
    **Apply:** `Jer.6.26` la: `mærē:` → `mærē,`

105. **6:27** (punct) 2.2 verse-final colon where 6:28 begins a new sentence → .
    **Apply:** `Jer.6.27` la: `probēs:` → `probēs.`

106. **6:28** (punct) 2.5 capital at the new sentence
    **Apply:** `Jer.6.28` la: `omnēs dēgenerēs` → `Omnēs dēgenerēs`

107. **6:29** (punct) 2.2 colons between main clauses → ;
    **Apply:** `Jer.6.29` la: `follis:` → `follis;`
    **Apply:** `Jer.6.29` la: `plumbum:` → `plumbum;`

108. **7:4** (punct) 2.2 a speech that no inquit introduces takes a colon (after dīcentēs)
    **Apply:** `Jer.7.4` la: `dīcentēs,` → `dīcentēs:`

109. **7:6** (punct) 2.2 colon closing the sī clauses before the main clause in 7:7 → ,
    **Apply:** `Jer.7.6` la: `secūtī:` → `secūtī,`

110. **7:13** (punct) 2.2 colon closing the quoniam clause before the main clause faciam (7:14) → ,
    **Apply:** `Jer.7.13` la: `audītis:` → `audītis,`

111. **7:16** (punct) 2.2 ; before enim
    **Apply:** `Jer.7.16` la: `compellā:` → `compellā;`

112. **7:18** (punct) 2.4 no comma before -que joining the two gerundive phrases under ad
    **Apply:** `Jer.7.18` la: `placentās,` → `placentās`

113. **7:22** (punct) 2.4 no comma before aut joining two genitives
    **Apply:** `Jer.7.22` la: `sacrificiī,` → `sacrificiī`

114. **7:23** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.7.23` la: `eritis:` → `eritis;`

115. **7:26** (punct) 2.4 no comma after the conjunction quīn before the ablative absolute
    **Apply:** `Jer.7.26` la: `quīn,` → `quīn`

116. **7:28** (punct) 2.2 a speech after sīc adloquēris takes a colon
    **Apply:** `Jer.7.28` la: `adloquēris.` → `adloquēris:`

117. **7:33** (punct) 2.4 no comma before -que joining two datives
    **Apply:** `Jer.7.33` la: `volucribus,` → `volucribus`

118. **7:34** (punct) 2.4 no comma before -que joining two phrases under ex, nor between the phrase and its verb
    **Apply:** `Jer.7.34` la: `Jūdææ,` → `Jūdææ`
    **Apply:** `Jer.7.34` la: `compitīs,` → `compitīs`

119. **8:1** (punct) ruling 4B: et … et list of short members, no commas
    **Apply:** `Jer.8.1` la: `Jūdææ,` → `Jūdææ`
    **Apply:** `Jer.8.1` la: `sacerdōtum,` → `sacerdōtum`
    **Apply:** `Jer.8.1` la: `vātum,` → `vātum`

120. **8:2** (punct) 2.4 no comma before -que joining words sharing a verb (twice); 2.2 colon leads nowhere → ;
    **Apply:** `Jer.8.2` la: `lūnæ,` → `lūnæ`
    **Apply:** `Jer.8.2` la: `incondita,` → `incondita`
    **Apply:** `Jer.8.2` la: `stercorent:` → `stercorent;`

121. **8:4** (punct) 2.2 colon before the oracle (Sīc dīcit Jōva: convention), not ;
    **Apply:** `Jer.8.4` la: `Jōva;` → `Jōva:`

122. **8:6** (punct) 2.2 colon leads nowhere → ;; speech with no inquit takes a colon; 2.5 capital after ?
    **Apply:** `Jer.8.6` la: `loquuntur:` → `loquuntur;`
    **Apply:** `Jer.8.6` la: `dīcat,` → `dīcat:`
    **Apply:** `Jer.8.6` la: `omnēs` → `Omnēs`

123. **8:7** (punct) ruling 4B: short -que/et list, no comma
    **Apply:** `Jer.8.7` la: `hirundō,` → `hirundō`

124. **8:8** (punct) 2.4 no comma inside the accusative and infinitive; 2.5 capital after ? (affirmative nē begins a sentence); 2.2 colon → ;
    **Apply:** `Jer.8.8` la: `sapientēs,` → `sapientēs`
    **Apply:** `Jer.8.8` la: `nē` → `Nē`
    **Apply:** `Jer.8.8` la: `fēcit:` → `fēcit;`

125. **8:13** (punct) ruling 4B: nec … nec short phrases, no comma
    **Apply:** `Jer.8.13` la: `vītibus,` → `vītibus`

126. **8:14** (punct) 2.5 capital after ?; 2.2 colon before the dependent quandoquidem clause → ,
    **Apply:** `Jer.8.14` la: `coeātur,` → `Coeātur,`
    **Apply:** `Jer.8.14` la: `quiētūrī:` → `quiētūrī,`

127. **8:15** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.8.15` la: `bonum:` → `bonum;`

128. **8:19** (punct) 2.4 no comma before the phrase it modifies; a speech no inquit introduces takes a colon; 2.5 capital after ? (God answers)
    **Apply:** `Jer.8.19` la: `populī,` → `populī`
    **Apply:** `Jer.8.19` la: `terrā.` → `terrā:`
    **Apply:** `Jer.8.19` la: `cūr mē` → `Cūr mē`

129. **8:20** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.8.20` la: `æstās:` → `æstās;`

130. **8:21** (punct) 2.4 no comma before et joining two participles
    **Apply:** `Jer.8.21` la: `pullātus,` → `pullātus`

131. **8:22** (punct) 2.5 capital after ?
    **Apply:** `Jer.8.22` la: `quī` → `Quī`

132. **9:2** (punct) 2.2 colon before the dependent quandoquidem clause → ,
    **Apply:** `Jer.9.2` la: `discēdam:` → `discēdam,`

133. **9:4** (punct) 2.2 verse-final colon, 9:5 goes on with -que → ;
    **Apply:** `Jer.9.4` la: `agit:` → `agit;`

134. **9:5** (punct) 2.2 colon → ;; 2.4 participle phrase nēquitiā lassātī marked off
    **Apply:** `Jer.9.5` la: `loquuntur:` → `loquuntur;`
    **Apply:** `Jer.9.5` la: `loquī` → `loquī,`

135. **9:7** (punct) 2.2 colon before the oracle; ; before enim
    **Apply:** `Jer.9.7` la: `Jōva;` → `Jōva:`
    **Apply:** `Jer.9.7` la: `explōrābō:` → `explōrābō;`

136. **9:8** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.9.8` la: `loquuntur:` → `loquuntur;`

137. **9:9** (punct) 2.4 inquit Jōva a parenthesis inside the question (aut, alternative, stays lowercase)
    **Apply:** `Jer.9.9` la: `Jōva:` → `Jōva,`

138. **9:10** (punct) ruling 4B: et … et short members
    **Apply:** `Jer.9.10` la: `avēs,` → `avēs`

139. **9:14** (punct) 2.4 no comma before et joining two objects, none after et before the nested clause; 2.3 ; before the main clause (proptereā, 9:15) after the quoniam clause → ,
    **Apply:** `Jer.9.14` la: `perversitātem, et,` → `perversitātem et`
    **Apply:** `Jer.9.14` la: `sunt;` → `sunt,`

140. **9:15** (punct) ruling 4B: et … et short phrases
    **Apply:** `Jer.9.15` la: `comedere,` → `comedere`

141. **9:17** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.9.17` la: `præficās,` → `præficās`

142. **9:23** (punct) 2.2 colons between parallel commands → ; (the last before sed)
    **Apply:** `Jer.9.23` la: `sapientiā:` → `sapientiā;`
    **Apply:** `Jer.9.23` la: `fortitūdine:` → `fortitūdine;`
    **Apply:** `Jer.9.23` la: `dīvitiīs:` → `dīvitiīs;`

143. **9:26** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Jer.9.26` la: `Mōabītās,` → `Mōabītās`

144. **10:3** (punct) 2.2 ; before enim
    **Apply:** `Jer.10.3` la: `sunt:` → `sunt;`

145. **10:5** (punct) ruling 4B: neque … neque short members
    **Apply:** `Jer.10.5` la: `sit,` → `sit`

146. **10:7** (punct) 2.5 capital after ? (relative connective begins a sentence); 2.4 no comma before -que, none after the phrase inside the ut clause
    **Apply:** `Jer.10.7` la: `cujus` → `Cujus`
    **Apply:** `Jer.10.7` la: `sapientibus,` → `sapientibus`
    **Apply:** `Jer.10.7` la: `rēgnīs,` → `rēgnīs`

147. **10:10** (punct) 2.4 no comma before et joining two predicates
    **Apply:** `Jer.10.10` la: `vīvēns,` → `vīvēns`

148. **10:14** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.10.14` la: `īnscītiā:` → `īnscītiā;`

149. **10:19** (punct) 2.1 ! after exclamatory quantus/quam (after Hei mihi); 2.5 capitals
    **Apply:** `Jer.10.19` la: `calamitāte?` → `calamitāte!`
    **Apply:** `Jer.10.19` la: `quam` → `Quam`
    **Apply:** `Jer.10.19` la: `habeō?` → `habeō!`
    **Apply:** `Jer.10.19` la: `quem` → `Quem`

150. **10:20** (punct) 2.2 colons leading nowhere → ;
    **Apply:** `Jer.10.20` la: `fūnibus:` → `fūnibus;`
    **Apply:** `Jer.10.20` la: `adsunt:` → `adsunt;`

151. **10:23** (punct) 2.4 no comma before et joining two infinitives
    **Apply:** `Jer.10.23` la: `ingredī,` → `ingredī`

152. **10:24** (punct) 2.4 vocative marked off
    **Apply:** `Jer.10.24` la: `mē Jōva,` → `mē, Jōva,`

153. **11:1** (punct) 2.4 relative clause marked off; a speech no inquit introduces takes a colon
    **Apply:** `Jer.11.1` la: `Sermō` → `Sermō,`
    **Apply:** `Jer.11.1` la: `modum,` → `modum:`

154. **11:2** (punct) 2.2 the colon announces the words (as 7:2, 11:6), not ;
    **Apply:** `Jer.11.2` la: `adloquiminī”;` → `adloquiminī”:`

155. **11:8** (punct) 2.4 no comma after the conjunction before the nested clause
    **Apply:** `Jer.11.8` la: `quoniam,` → `quoniam`

156. **11:10** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.11.10` la: `grātiā:` → `grātiā;`

157. **11:13** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.11.13` la: `deōs:` → `deōs;`

158. **11:14** (punct) 2.4 no comma before aut joining infinitives; ; before enim
    **Apply:** `Jer.11.14` la: `populō,` → `populō`
    **Apply:** `Jer.11.14` la: `utī:` → `utī;`

159. **11:15** (punct) 2.5 capital after ?
    **Apply:** `Jer.11.15` la: `facessant` → `Facessant`

160. **11:16** (punct) 2.4 no comma before -que joining two attributes
    **Apply:** `Jer.11.16` la: `frondentem,` → `frondentem`

161. **11:21** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.11.21` la: `vetantēs,` → `vetantēs`

162. **11:22** (punct) ruling 4B: et … et short members
    **Apply:** `Jer.11.22` la: `ferrō,` → `ferrō`

163. **12:1** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Jer.12.1` la: `cūr` → `Cūr`

164. **12:2** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Jer.12.2` la: `cumque` → `Cumque`

165. **12:5** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Jer.12.5` la: `et` → `Et`

166. **12:9** (punct) 2.5 capital after ?
    **Apply:** `Jer.12.9` la: `agite,` → `Agite,`

167. **12:13** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.12.13` la: `metunt:` → `metunt;`

168. **12:14** (punct) 2.2 verse-final colon, 12:15 goes on with ac → ;
    **Apply:** `Jer.12.14` la: `ēvellam:` → `ēvellam;`

169. **12:15** (punct) 2.4 no comma after the conjunction before the nested clause
    **Apply:** `Jer.12.15` la: `ac,` → `ac`

170. **12:16** (punct) 2.2 colon closing the sī clause before the main clause → ,
    **Apply:** `Jer.12.16` la: `docuērunt:` → `docuērunt,`

171. **13:7** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Jer.13.7` la: `Ego` → `Ego,`

172. **13:11** (punct) ruling 4B: et … et list of single words
    **Apply:** `Jer.13.11` la: `populus,` → `populus`
    **Apply:** `Jer.13.11` la: `fāmæ,` → `fāmæ`
    **Apply:** `Jer.13.11` la: `laudī,` → `laudī`

173. **13:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.13.12` la: `nesciāmus,` → `nesciāmus`

174. **13:14** (punct) ruling 4B: neque … neque single words
    **Apply:** `Jer.13.14` la: `parcēns,` → `parcēns`
    **Apply:** `Jer.13.14` la: `temperāns,` → `temperāns`

175. **13:18** (punct) 2.2 ; before nam
    **Apply:** `Jer.13.18` la: `humiliter:` → `humiliter;`

176. **13:23** (punct) 2.4 no comma before aut joining words sharing a verb; 2.3 ; before the main clause after sī → ,
    **Apply:** `Jer.13.23` la: `cutem,` → `cutem`
    **Apply:** `Jer.13.23` la: `maculās;` → `maculās,`

177. **14:2** (punct) 2.4 no comma between subject and verb
    **Apply:** `Jer.14.2` la: `portæ,` → `portæ`

178. **14:3** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.14.3` la: `aquam:` → `aquam;`

179. **14:7** (punct) 2.3 ; after the sī clause → ,; 2.2 colon before the dependent clause → ,; 2.4 no comma after the conjunction before the nested dum clause
    **Apply:** `Jer.14.7` la: `Jōva;` → `Jōva,`
    **Apply:** `Jer.14.7` la: `grātiā:` → `grātiā,`
    **Apply:** `Jer.14.7` la: `quandoquidem,` → `quandoquidem`

180. **14:13** (para,punct) 2.7 change of speaker (NRSVue breaks too); inquam a parenthesis: comma; 2.4 no commas round the accusative and infinitive; 4B vel … vel
    **Apply:** `Jer.14.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Jer.14.13` la: `inquam:` → `inquam,`
    **Apply:** `Jer.14.13` la: `vātēs,` → `vātēs`
    **Apply:** `Jer.14.13` la: `vīsūrōs,` → `vīsūrōs`
    **Apply:** `Jer.14.13` la: `passūrōs,` → `passūrōs`

181. **14:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.14.15` la: `negantēs,` → `negantēs`

182. **14:16** (punct) ruling 4B: tum … tum short members; no comma before atque
    **Apply:** `Jer.14.16` la: `ipsī,` → `ipsī`
    **Apply:** `Jer.14.16` la: `uxōrēs,` → `uxōrēs`

183. **14:17** (punct) brief: ; before quippe
    **Apply:** `Jer.14.17` la: `indēsinenter:` → `indēsinenter;`

184. **14:18** (punct) 2.3 ; after the sī/sīn clause → ,; 2.2 colons → ;
    **Apply:** `Jer.14.18` la: `exeō;` → `exeō,`
    **Apply:** `Jer.14.18` la: `cæsōs:` → `cæsōs;`
    **Apply:** `Jer.14.18` la: `ingredior;` → `ingredior,`
    **Apply:** `Jer.14.18` la: `languentēs:` → `languentēs;`

185. **14:22** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Jer.14.22` la: `nōnne` → `Nōnne`

186. **15:1** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.15.1` la: `cordī:` → `cordī;`

187. **15:3** (punct) 2.2 colon before the list of four; items with commas of their own → ;; no comma before -que joining words sharing a verb; verse-final colon → ;
    **Apply:** `Jer.15.3` la: `Jōva,` → `Jōva:`
    **Apply:** `Jer.15.3` la: `necandō:` → `necandō;`
    **Apply:** `Jer.15.3` la: `laniandō:` → `laniandō;`
    **Apply:** `Jer.15.3` la: `avibus,` → `avibus`
    **Apply:** `Jer.15.3` la: `corrumpendō:` → `corrumpendō;`

188. **15:4** (punct) 2.4 detached apposition marked off on both sides
    **Apply:** `Jer.15.4` la: `Manassis` → `Manassis,`

189. **15:5** (punct) 2.5 capital after ? (three questions)
    **Apply:** `Jer.15.5` la: `quis tuā` → `Quis tuā`
    **Apply:** `Jer.15.5` la: `quis tibi` → `Quis tibi`

190. **15:6** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.15.6` la: `abīs:` → `abīs;`

191. **15:8** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Jer.15.8` la: `arēnā:` → `arēnā;`

192. **15:14** (punct) 2.3 colon before a dependent clause → ,
    **Apply:** `Jer.15.14` la: `subjiciam:` → `subjiciam,`

193. **15:15** (punct) 2.2 colons leading nowhere → ;; no comma before the accusative and infinitive
    **Apply:** `Jer.15.15` la: `Jōva:` → `Jōva;`
    **Apply:** `Jer.15.15` la: `tollere:` → `tollere;`
    **Apply:** `Jer.15.15` la: `cognōsce,` → `cognōsce`

194. **15:16** (punct) 2.4 no comma before et joining two datives sharing a verb
    **Apply:** `Jer.15.16` la: `lætitiæ,` → `lætitiæ`

195. **15:17** (punct) 2.2 colon (contrast) → ;
    **Apply:** `Jer.15.17` la: `dēgō:` → `dēgō;`

196. **15:19** (punct) 2.2 colons leading nowhere → ;; 2.3 ; after the sī clause before its main clause → ,
    **Apply:** `Jer.15.19` la: `mihi:` → `mihi;`
    **Apply:** `Jer.15.19` la: `discernēs;` → `discernēs,`
    **Apply:** `Jer.15.19` la: `ōs:` → `ōs;`

197. **15:20** (punct) colon → ; before quippe (indicative, not quippe quī + subjunctive)
    **Apply:** `Jer.15.20` la: `vincant:` → `vincant;`

198. **16:4** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.16.4` la: `volucrēs,` → `volucrēs`

199. **16:10** (punct) 2.2/2.3 verse-final colon before the main clause dīcēs (16:11) → ,
    **Apply:** `Jer.16.10` la: `peccātum:` → `peccātum,`

200. **16:15** (punct) 2.4 no comma before -que joining two phrases sharing a verb
    **Apply:** `Jer.16.15` la: `terrā,` → `terrā`

201. **16:16** (punct) 2.2 colon leading nowhere → ;; 2.4 no comma before the -que closing a series
    **Apply:** `Jer.16.16` la: `eōs:` → `eōs;`
    **Apply:** `Jer.16.16` la: `collibus,` → `collibus`

202. **16:17** (punct) 2.2 verse-final colon before the main clause pēnsābō (16:18) → ,
    **Apply:** `Jer.16.17` la: `oculōs:` → `oculōs,`

203. **16:21** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.16.21` la: `scientque,` → `scientque`

204. **17:1** (punct) 2.4 no comma before -que joining phrases sharing a verb; verse-final colon before the relative quī (17:2) → ,
    **Apply:** `Jer.17.1` la: `tabulā,` → `tabulā`
    **Apply:** `Jer.17.1` la: `cornibus:` → `cornibus,`

205. **17:3** (punct) 2.2 colon leading nowhere → ;
    **Apply:** `Jer.17.3` la: `complānābitur:` → `complānābitur;`

206. **17:4** (punct) 2.4 participle phrase marked off on both sides; 2.3 colon before quandoquidem → ,
    **Apply:** `Jer.17.4` la: `vōsque` → `vōsque,`
    **Apply:** `Jer.17.4` la: `ignōtā:` → `ignōtā,`

207. **17:6** (punct) 2.4 no comma after sed before the participle phrase (ruling 5A)
    **Apply:** `Jer.17.6` la: `sed,` → `sed`

208. **17:14** (punct) 2.4 vocative and relative clause marked off; 2.2 colon leading nowhere → ;
    **Apply:** `Jer.17.14` la: `mē Jōva,` → `mē, Jōva,`
    **Apply:** `Jer.17.14` la: `erō:` → `erō;`
    **Apply:** `Jer.17.14` la: `tū` → `tū,`

209. **17:15** (punct) 2.5 capital after ?
    **Apply:** `Jer.17.15` la: `ēveniat` → `Ēveniat`

210. **17:16** (punct) 2.2 colon leading nowhere → ;
    **Apply:** `Jer.17.16` la: `cupiō:` → `cupiō;`

211. **17:17** (punct) 2.4 relative clause marked off
    **Apply:** `Jer.17.17` la: `tū` → `tū,`

212. **17:18** (punct) 2.2 colons leading nowhere → ;
    **Apply:** `Jer.17.18` la: `frūstrer ego: \q1` → `frūstrer ego; \q1`
    **Apply:** `Jer.17.18` la: `paveam ego: \q1` → `paveam ego; \q1`

213. **17:24** (punct) 2.2 verse-final colon before the main clause ingredientur (17:25) → ,
    **Apply:** `Jer.17.24` la: `faciātis:` → `faciātis,`

214. **17:27** (punct) 2.3 colon after the sīn clause before its main clause → ,
    **Apply:** `Jer.17.27` la: `ingrediendō:` → `ingrediendō,`

215. **18:3** (punct) 2.4 participle phrase marked off
    **Apply:** `Jer.18.3` la: `ego` → `ego,`

216. **18:7** (punct) 2.2 verse-final colon leading nowhere → ;
    **Apply:** `Jer.18.7` la: `interitum:` → `interitum;`

217. **18:9** (punct) 2.2 verse-final colon leading nowhere → ;
    **Apply:** `Jer.18.9` la: `stabilitātem:` → `stabilitātem;`

218. **18:11** (punct) 2.2 colon leading nowhere → ;
    **Apply:** `Jer.18.11` la: `cōgitō:` → `cōgitō;`

219. **18:15** (punct) 2.4 no comma after the conjunction before the participle phrase (ruling 5A)
    **Apply:** `Jer.18.15` la: `Atquī,` → `Atquī`

220. **18:16** (punct) 2.4 no comma between subject and verb
    **Apply:** `Jer.18.16` la: `eōrum,` → `eōrum`

221. **18:18** (punct) 2.2 ; before nam; colon leading nowhere → ;
    **Apply:** `Jer.18.18` la: `Jēremīam:` → `Jēremīam;`
    **Apply:** `Jer.18.18` la: `ōrāculum:` → `ōrāculum;`

222. **18:19** (punct) 2.4 vocative marked off
    **Apply:** `Jer.18.19` la: `mē` → `mē,`

223. **18:20** (punct) 2.4 no comma before the accusative and infinitive (cavent: see report)
    **Apply:** `Jer.18.20` la: `Mementō,` → `Mementō`

224. **18:22** (punct) 2.3 colon before quoniam → ,
    **Apply:** `Jer.18.22` la: `imprōvīsō:` → `imprōvīsō,`

225. **18:23** (punct) 2.4 vocative marked off
    **Apply:** `Jer.18.23` la: `vērō` → `vērō,`

226. **19:3** (punct) 2.3 verse-final colon before quoniam (19:4) → ,
    **Apply:** `Jer.19.3` la: `attonitus:` → `attonitus,`

227. **19:4** (punct) ruling 5A no comma after quoniam before the ablative absolute; 4B nec … nec short members
    **Apply:** `Jer.19.4` la: `quoniam,` → `quoniam`
    **Apply:** `Jer.19.4` la: `ipsī,` → `ipsī`
    **Apply:** `Jer.19.4` la: `majōrēs,` → `majōrēs`

228. **19:8** (punct) ruling 5A no comma after ut before the nested clause
    **Apply:** `Jer.19.8` la: `ut,` → `ut`

229. **19:15** (punct) 2.4 apposition marked off, as 19:3 and 16:9
    **Apply:** `Jer.19.15` la: `Jōva` → `Jōva,`

230. **20:1** (punct) 2.3 verse-final colon before the main clause verberāvit (20:2) → ,
    **Apply:** `Jer.20.1` la: `gerēbat:` → `gerēbat,`

231. **20:3** (punct) 2.2 colon before the speech that no inquit introduces
    **Apply:** `Jer.20.3` la: `est.` → `est:`

232. **20:6** (punct) 2.4 vocative marked off; no comma between subject and verb
    **Apply:** `Jer.20.6` la: `vērō Phassūr` → `vērō, Phassūr,`
    **Apply:** `Jer.20.6` la: `domesticī,` → `domesticī`

233. **20:9** (punct) 2.4 no comma before neque joining two infinitives sharing a verb
    **Apply:** `Jer.20.9` la: `commemorāre,` → `commemorāre`

234. **20:11** (punct) 2.2 colon (consequence) → ;
    **Apply:** `Jer.20.11` la: `adest:` → `adest;`

235. **20:13** (punct) 2.2 verse-final colon leading nowhere → . (20:14 begins a new stanza and sentence)
    **Apply:** `Jer.20.13` la: `nocentium:` → `nocentium.`

236. **20:14** (punct) 2.5 capital at the sentence's start; 2.2 colon leading nowhere → ;
    **Apply:** `Jer.20.14` la: `īnfēlīx` → `Īnfēlīx`
    **Apply:** `Jer.20.14` la: `nātālis:` → `nātālis;`

237. **20:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.20.15` la: `nūntiāvit,` → `nūntiāvit`

238. **20:16** (punct) ruling 4B et … et short members, no comma
    **Apply:** `Jer.20.16` la: `māne,` → `māne`

239. **21:1** (punct) 2.4 no comma before et joining two objects
    **Apply:** `Jer.21.1` la: `Melchīæ,` → `Melchīæ`

240. **21:2** (punct) 2.4 parenthetical quæsō marked off
    **Apply:** `Jer.21.2` la: `“Cōnsule quæsō` → `“Cōnsule, quæsō,`

241. **21:3** (punct) ruling 2026-12-12: the comma round an inquit phrase, not a colon (as Exod 5:17 Quibus Pharaō, “…,” inquit)
    **Apply:** `Jer.21.3` la: `Jēremīās:` → `Jēremīās,`

242. **21:4** (punct) 2.4 apposition marked off; no comma before et joining two objects of cum
    **Apply:** `Jer.21.4` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.21.4` la: `rēge,` → `rēge`

243. **21:5** (punct) 2.4 ablative phrase closed before the asyndetic adverbs
    **Apply:** `Jer.21.5` la: `lacertō` → `lacertō,`

244. **21:10** (punct) 2.2 colon leading nowhere → ;
    **Apply:** `Jer.21.10` la: `Jōva:` → `Jōva;`

245. **22:3** (punct) 2.2 colon leading nowhere → ;
    **Apply:** `Jer.22.3` la: `premite:` → `premite;`

246. **22:10** (punct) 2.2 colon (contrast) → ;; 2.4 no comma before et joining two participles that share nōn sit
    **Apply:** `Jer.22.10` la: `dolēte:` → `dolēte;`
    **Apply:** `Jer.22.10` la: `reversūrus,` → `reversūrus`

247. **22:11** (punct) verse-final colon before nam (22:12) → ;
    **Apply:** `Jer.22.11` la: `amplius:` → `amplius;`

248. **22:14** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.22.14` la: `ædēs,` → `ædēs`

249. **22:17** (punct) 2.4 no comma before et/-que joining phrases that share intendis
    **Apply:** `Jer.22.17` la: `intendis,` → `intendis`
    **Apply:** `Jer.22.17` la: `hauriendum,` → `hauriendum`

250. **22:18** (punct) apposition marked off; a speech with no inquit takes a colon; colon between the two laments → ;
    **Apply:** `Jer.22.18` la: `Jōācimō` → `Jōācimō,`
    **Apply:** `Jer.22.18` la: `Nōn plangētur, \q2` → `Nōn plangētur: \q2`
    **Apply:** `Jer.22.18` la: `soror”:` → `soror”;`
    **Apply:** `Jer.22.18` la: `nōn plangētur, \q2` → `nōn plangētur: \q2`

251. **22:20** (punct) ; before nam
    **Apply:** `Jer.22.20` la: `regiōnēs:` → `regiōnēs;`

252. **22:21** (punct) no comma before the accusative and infinitive; colon before the relative clause → ,
    **Apply:** `Jer.22.21` la: `negāstī,` → `negāstī`
    **Apply:** `Jer.22.21` la: `obtemperātūram:` → `obtemperātūram,`

253. **23:2** (punct) 2.2 second colon leading nowhere → ;
    **Apply:** `Jer.23.2` la: `cūrantēs:` → `cūrantēs;`

254. **23:4** (punct) 4B neque … neque short members
    **Apply:** `Jer.23.4` la: `terreantur,` → `terreantur`

255. **23:7** (punct) verse-final colon before sed (23:8) → , (always a comma before sed)
    **Apply:** `Jer.23.7` la: `Ægyptō”:` → `Ægyptō,”`

256. **23:8** (punct) 2.4 no comma before -que joining phrases sharing the verb
    **Apply:** `Jer.23.8` la: `terrā,` → `terrā`

257. **23:10** (punct) ; before nam
    **Apply:** `Jer.23.10` la: `est:` → `est;`

258. **23:11** (punct) 4B tum … tum single words
    **Apply:** `Jer.23.11` la: `vātēs,` → `vātēs`

259. **23:15** (punct) colon before quandoquidem (dependent) → ,
    **Apply:** `Jer.23.15` la: `felleā:` → `felleā,`

260. **23:17** (punct) no comma before the accusative and infinitive
    **Apply:** `Jer.23.17` la: `dīcunt,` → `dīcunt`

261. **23:19** (punct) verse-final colon leading nowhere → ;
    **Apply:** `Jer.23.19` la: `incumbet:` → `incumbet;`

262. **23:21** (punct) colon leading nowhere → ;
    **Apply:** `Jer.23.21` la: `currunt:` → `currunt;`

263. **23:26** (punct) no comma before the infinitive
    **Apply:** `Jer.23.26` la: `vātēs,` → `vātēs`

264. **23:27** (punct) no comma before the infinitive
    **Apply:** `Jer.23.27` la: `cōgitant,` → `cōgitant`

265. **23:28** (punct) colons leading nowhere → ;
    **Apply:** `Jer.23.28` la: `narret: quī` → `narret; quī`
    **Apply:** `Jer.23.28` la: `narret: quid` → `narret; quid`

266. **23:32** (punct) colon leading nowhere → ;
    **Apply:** `Jer.23.32` la: `dēcipientibus:` → `dēcipientibus;`

267. **23:38** (punct) ; before the main clause (23:39 ideō … tollam) → ,
    **Apply:** `Jer.23.38` la: `dīcerētis;` → `dīcerētis,`

268. **23:40** (punct) no comma before -que joining two ablatives
    **Apply:** `Jer.23.40` la: `ignōminiā,` → `ignōminiā`

269. **24:2** (punct) colon (contrast) → ;
    **Apply:** `Jer.24.2` la: `fīcūs:` → `fīcūs;`

270. **24:3** (para,punct) \p at the change of speaker; colon → ;
    **Apply:** `Jer.24.3` la: `Jēremīā?”` → `Jēremīā?” \p`
    **Apply:** `Jer.24.3` la: `sunt:` → `sunt;`

271. **24:4** (punct) no comma between subject and verb
    **Apply:** `Jer.24.4` la: `Jōva,` → `Jōva`

272. **24:5** (punct) paren flag: brackets round a relative clause → commas
    **Apply:** `Jer.24.5` la: `(quōs` → `quōs`
    **Apply:** `Jer.24.5` la: `mīsī,)` → `mīsī,`

273. **24:6** (punct) colons leading nowhere → ;
    **Apply:** `Jer.24.6` la: `ēvertam:` → `ēvertam;`
    **Apply:** `Jer.24.6` la: `ēruam:` → `ēruam;`

274. **24:8** (punct) no comma before -que or et joining objects
    **Apply:** `Jer.24.8` la: `rēgem, prīncipēsque,` → `rēgem prīncipēsque`

275. **24:9** (punct) no comma before et closing a series; verse-final colon leading nowhere → ;
    **Apply:** `Jer.24.9` la: `fābulæ,` → `fābulæ`
    **Apply:** `Jer.24.9` la: `prōflīgāverō:` → `prōflīgāverō;`

276. **24:10** (punct) comma before the ut clause (eō usque, ut, as 27:8)
    **Apply:** `Jer.24.10` la: `usque` → `usque,`

277. **25:9** (punct) no comma before -que/et joining phrases that share inveham
    **Apply:** `Jer.25.9` la: `istam,` → `istam`
    **Apply:** `Jer.25.9` la: `incolās,` → `incolās`

278. **25:10** (punct) 4B neque … neque short members
    **Apply:** `Jer.25.10` la: `lætitia,` → `lætitia`
    **Apply:** `Jer.25.10` la: `spōnsa,` → `spōnsa`

279. **25:13** (punct) verse-final colon before quandoquidem (dependent, 25:14) → ,
    **Apply:** `Jer.25.13` la: `omnēs:` → `omnēs,`

280. **25:14** (punct) second colon leading nowhere → ;
    **Apply:** `Jer.25.14` la: `rēgēs:` → `rēgēs;`

281. **25:17** (punct) ablative absolute marked off
    **Apply:** `Jer.25.17` la: `ego` → `ego,`

282. **25:18** (punct) no comma before -que/atque/et joining objects or adjectives
    **Apply:** `Jer.25.18` la: `Hierosolymam,` → `Hierosolymam`
    **Apply:** `Jer.25.18` la: `cīvitātēs,` → `cīvitātēs`
    **Apply:** `Jer.25.18` la: `rēgēs,` → `rēgēs`
    **Apply:** `Jer.25.18` la: `stupendam,` → `stupendam`

283. **25:19** (punct) no comma before et closing a series
    **Apply:** `Jer.25.19` la: `procerēs,` → `procerēs`

284. **25:20** (punct) no comma before et/-que joining the last members
    **Apply:** `Jer.25.20` la: `Hūsæ,` → `Hūsæ`
    **Apply:** `Jer.25.20` la: `Accarōnem,` → `Accarōnem`

285. **25:22** (punct) no comma before -que/et joining objects
    **Apply:** `Jer.25.22` la: `Tyriōs,` → `Tyriōs`
    **Apply:** `Jer.25.22` la: `rēgēs,` → `rēgēs`

286. **25:23** (punct) no comma before -que closing a series
    **Apply:** `Jer.25.23` la: `Būzam,` → `Būzam`

287. **25:25** (punct) no comma before -que joining two genitives
    **Apply:** `Jer.25.25` la: `Zambriōrum,` → `Zambriōrum`

288. **25:29** (punct) colon before sīquidem (dependent) → ,
    **Apply:** `Jer.25.29` la: `ferētis:` → `ferētis,`

289. **25:30** (punct) second colon leading nowhere → ;
    **Apply:** `Jer.25.30` la: `ēdet:` → `ēdet;`

290. **25:33** (punct) 4B neque … neque single words
    **Apply:** `Jer.25.33` la: `plangentur,` → `plangentur`
    **Apply:** `Jer.25.33` la: `colligentur,` → `colligentur`

291. **25:34** (punct) vocative marked off; colon before sīquidem (dependent) → ,; no comma after a conjunction before the ablative absolute or the tamquam phrase (no verb of its own)
    **Apply:** `Jer.25.34` la: `Ejulāte` → `Ejulāte,`
    **Apply:** `Jer.25.34` la: `magistrī:` → `magistrī,`
    **Apply:** `Jer.25.34` la: `sīquidem,` → `sīquidem`
    **Apply:** `Jer.25.34` la: `et,` → `et`
    **Apply:** `Jer.25.34` la: `supellex,` → `supellex`

292. **25:36** (punct) colon before quoniam → ,
    **Apply:** `Jer.25.36` la: `ovium:` → `ovium,`

293. **26:2** (punct) colon before the relative clause → ,
    **Apply:** `Jer.26.2` la: `cīvitātēs:` → `cīvitātēs,`

294. **26:5** (punct) paren flag: brackets round a concessive clause the sentence needs → commas; verse-final colon before the main clause reddam (26:6) → ,
    **Apply:** `Jer.26.5` la: `(quamvīs` → `quamvīs`
    **Apply:** `Jer.26.5` la: `audiātis,)` → `audiātis,`
    **Apply:** `Jer.26.5` la: `mittō:` → `mittō,`

295. **26:7** (punct) no comma between the subjects joined by et/-que, nor before the object
    **Apply:** `Jer.26.7` la: `vātēs,` → `vātēs`
    **Apply:** `Jer.26.7` la: `populus,` → `populus`

296. **26:9** (punct) participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `Jer.26.9` la: `quī` → `quī,`
    **Apply:** `Jer.26.9` la: `dīxisset,` → `dīxisset`

297. **26:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Jer.26.11` la: `populō,` → `populō`

298. **26:14** (punct) colon leading nowhere → ;
    **Apply:** `Jer.26.14` la: `manū:` → `manū;`

299. **26:15** (punct) no comma before the infinitive fore
    **Apply:** `Jer.26.15` la: `scītōte,` → `scītōte`

300. **26:17** (punct) a speech no inquit introduces takes a colon (26:18 opens the quotation)
    **Apply:** `Jer.26.17` la: `fēcērunt.` → `fēcērunt:`

301. **26:18** (punct) no comma before the accusative and infinitive or the infinitive fore
    **Apply:** `Jer.26.18` la: `dīxit,` → `dīxit`
    **Apply:** `Jer.26.18` la: `dīcere,` → `dīcere`

302. **26:19** (punct) after-? flags: Nōnne and Et begin new questions (capital)
    **Apply:** `Jer.26.19` la: `nōnne` → `Nōnne`
    **Apply:** `Jer.26.19` la: `et` → `Et`

303. **26:20** (punct) apposition marked off
    **Apply:** `Jer.26.20` la: `Ūrīās` → `Ūrīās,`

304. **26:21** (punct) no comma before et joining subjects; colon before a new action → full stop
    **Apply:** `Jer.26.21` la: `Jōācimus,` → `Jōācimus`
    **Apply:** `Jer.26.21` la: `necāre: quō` → `necāre. Quō`

305. **26:22** (punct) apposition marked off
    **Apply:** `Jer.26.22` la: `Elnāthanem` → `Elnāthanem,`

306. **26:24** (punct) apposition marked off on both sides
    **Apply:** `Jer.26.24` la: `quoque` → `quoque,`

307. **27:3** (punct) no comma before -que closing the series, nor between object and the phrase per lēgātōs
    **Apply:** `Jer.27.3` la: `Tyrī,` → `Tyrī`
    **Apply:** `Jer.27.3` la: `rēgēs,` → `rēgēs`

308. **27:5** (punct) 4B et … et short members; no comma before the ablatives; no comma after et before the nested relative
    **Apply:** `Jer.27.5` la: `terram,` → `terram`
    **Apply:** `Jer.27.5` la: `hominēs,` → `hominēs`
    **Apply:** `Jer.27.5` la: `bēstiās,` → `bēstiās`
    **Apply:** `Jer.27.5` la: `fēcī,` → `fēcī`

309. **27:6** (punct) colon leading nowhere → ;
    **Apply:** `Jer.27.6` la: `dedī:` → `dedī;`

310. **27:7** (punct) 4B et … et; colon → ;; no comma before -que joining subjects
    **Apply:** `Jer.27.7` la: `nātō,` → `nātō`
    **Apply:** `Jer.27.7` la: `veniat:` → `veniat;`
    **Apply:** `Jer.27.7` la: `gentēs,` → `gentēs`

311. **27:8** (punct) ; after the relative clauses before the main clause → ,
    **Apply:** `Jer.27.8` la: `subdiderit;` → `subdiderit,`

312. **27:9** (punct) no comma before the accusative and infinitive
    **Apply:** `Jer.27.9` la: `negant,` → `negant`

313. **27:11** (punct) ; after the relative clause before the main clause → ,
    **Apply:** `Jer.27.11` la: `servierit;` → `servierit,`

314. **27:12** (punct) verse-final colon before nē (27:13, dependent) → ,
    **Apply:** `Jer.27.12` la: `vīvētis:` → `vīvētis,`

315. **27:13** (punct) no comma before -que joining subjects
    **Apply:** `Jer.27.13` la: `tū,` → `tū`

316. **27:14** (punct) no comma before the accusative and infinitive; verse-final colon → ; (27:15 nec enim)
    **Apply:** `Jer.27.14` la: `negant,` → `negant`
    **Apply:** `Jer.27.14` la: `vāticinantur:` → `vāticinantur;`

317. **27:15** (punct) 4B et … et
    **Apply:** `Jer.27.15` la: `vōs,` → `vōs`

318. **27:16** (punct) speech with no inquit takes a colon (as 27:12); no comma before the infinitive; ; before nam
    **Apply:** `Jer.27.16` la: `ita.` → `ita:`
    **Apply:** `Jer.27.16` la: `vāticinantur,` → `vāticinantur`
    **Apply:** `Jer.27.16` la: `reportentur:` → `reportentur;`

319. **27:17** (punct) colons leading nowhere → ;
    **Apply:** `Jer.27.17` la: `audīre:` → `audīre;`
    **Apply:** `Jer.27.17` la: `vīvētis:` → `vīvētis;`

320. **27:18** (punct) no comma before et/-que joining phrases sharing restant
    **Apply:** `Jer.27.18` la: `æde,` → `æde`
    **Apply:** `Jer.27.18` la: `rēgiā,` → `rēgiā`

321. **27:19** (punct) 4B et … et; no comma before -que
    **Apply:** `Jer.27.19` la: `columnīs,` → `columnīs`
    **Apply:** `Jer.27.19` la: `lacū,` → `lacū`
    **Apply:** `Jer.27.19` la: `basibus,` → `basibus`

322. **27:20** (punct) apposition inside the apposition marked off (as 22:11); verse-final colon before the resumed sīc, inquam (27:21) → ;
    **Apply:** `Jer.27.20` la: `rēgis` → `rēgis,`
    **Apply:** `Jer.27.20` la: `trānstulit:` → `trānstulit;`

323. **27:21** (punct) no comma before -que joining phrases sharing supersunt
    **Apply:** `Jer.27.21` la: `Jōvæ,` → `Jōvæ`

324. **28:3** (punct) participle phrase istinc ablāta marked off (the apposition's commas with it)
    **Apply:** `Jer.28.3` la: `Nabūchodonosor` → `Nabūchodonosor,`
    **Apply:** `Jer.28.3` la: `rēx` → `rēx,`

325. **28:4** (punct) appositions marked off
    **Apply:** `Jer.28.4` la: `quoque` → `quoque,`
    **Apply:** `Jer.28.4` la: `fīlium` → `fīlium,`
    **Apply:** `Jer.28.4` la: `rēgem` → `rēgem,`

326. **28:8** (punct) no comma before -que/aut joining words sharing the verb; verse-final ; ends the relative clause before its main clause (28:9 eōrum vātum … appārēbat) → ,
    **Apply:** `Jer.28.8` la: `regiōnēs,` → `regiōnēs`
    **Apply:** `Jer.28.8` la: `rēgna, bellum,` → `rēgna bellum`
    **Apply:** `Jer.28.8` la: `malum,` → `malum`
    **Apply:** `Jer.28.8` la: `sunt;` → `sunt,`

327. **28:11** (punct) no comma after et before the ablative absolute; verse-final colon leading nowhere → ;
    **Apply:** `Jer.28.11` la: `et,` → `et`
    **Apply:** `Jer.28.11` la: `est:` → `est;`

328. **28:12** (punct) no comma between subject and verb
    **Apply:** `Jer.28.12` la: `vinculum,` → `vinculum`

329. **28:15** (punct) speech with no inquit takes a colon; vocative marked off
    **Apply:** `Jer.28.15` la: `sententiam.` → `sententiam:`
    **Apply:** `Jer.28.15` la: `sānē` → `sānē,`

330. **28:16** (punct) second colon leading nowhere → ;
    **Apply:** `Jer.28.16` la: `āmandābō:` → `āmandābō;`

331. **29:3** (punct) paren: brackets round a needed relative → commas; no comma between subject and the rest
    **Apply:** `Jer.29.3` la: `(quōs` → `quōs`
    **Apply:** `Jer.29.3` la: `rēx,` → `rēx`
    **Apply:** `Jer.29.3` la: `mittēbat,)` → `mittēbat,`

332. **29:4** (punct) 2.2 speech after Sīc dīcit with no inquit takes a colon (as 29:8)
    **Apply:** `Jer.29.4` la: `relēgāvit.` → `relēgāvit:`

333. **29:5** (punct) 2.5 God's speech after the colon (29:4) lowercase, the book's convention
    **Apply:** `Jer.29.5` la: `Ædificāte,` → `ædificāte,`

334. **29:7** (punct) 2.2 ; before nam
    **Apply:** `Jer.29.7` la: `ōrāte:` → `ōrāte;`

335. **29:12** (punct) 2.4 no comma before et joining two participles
    **Apply:** `Jer.29.12` la: `mē,` → `mē`

336. **29:14** (punct) 2.4 no comma after the conjunction before the nested clause
    **Apply:** `Jer.29.14` la: `ac,` → `ac`

337. **29:15** (punct) 2.4 no comma before acc. and inf.
    **Apply:** `Jer.29.15` la: `dīcitis,` → `dīcitis`

338. **29:17** (punct) 2.4 no comma before -que in a series
    **Apply:** `Jer.29.17` la: `famem,` → `famem`

339. **29:18** (punct) 2.4 series A, B et C; verse-final colon before quoniam (29:19) → ,
    **Apply:** `Jer.29.18` la: `sībilandī,` → `sībilandī`
    **Apply:** `Jer.29.18` la: `sint:` → `sint,`

340. **29:21** (punct) apposition marked as 29:4/29:8; the oracle after Sīc dīcit … dē … takes a colon, lowercase
    **Apply:** `Jer.29.21` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.29.21` la: `Isrāēlītārum` → `Isrāēlītārum,`
    **Apply:** `Jer.29.21` la: `falsō. Ego` → `falsō: ego`

341. **29:22** (punct) 2.4 no comma before et joining two names
    **Apply:** `Jer.29.22` la: `Sedecīam,` → `Sedecīam`

342. **29:25** (punct) apposition marked; colon before the quoted letter (29:26)
    **Apply:** `Jer.29.25` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.29.25` la: `verba.` → `verba:`

343. **29:26** (punct) 2.4 no comma before et; colon after the Cum clause before its main clause (29:27) → ,
    **Apply:** `Jer.29.26` la: `lymphātōs,` → `lymphātōs`
    **Apply:** `Jer.29.26` la: `conjiciās:` → `conjiciās,`

344. **29:32** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `Jer.29.32` la: `Nehelamitam,` → `Nehelamitam`
    **Apply:** `Jer.29.32` la: `prōgeniem,` → `prōgeniem`

345. **30:5** (punct) 2.4 no comma before et joining two genitives of vōcem
    **Apply:** `Jer.30.5` la: `audīmus,` → `audīmus`

346. **30:6** (punct) after-? flag: num pariat (subjunctive after vidēte) is indirect, loses ?; Cūr begins a sentence; quæsō parenthetical
    **Apply:** `Jer.30.6` la: `Scīscitāminī` → `Scīscitāminī,`
    **Apply:** `Jer.30.6` la: `mās?` → `mās.`
    **Apply:** `Jer.30.6` la: `cūr` → `Cūr`

347. **30:9** (punct) 2.4 no comma before -que joining two datives of servient
    **Apply:** `Jer.30.9` la: `servient,` → `servient`

348. **30:11** (punct) colon after the cum clause before its main clause → ,; no comma after the conjunction before the participle phrase
    **Apply:** `Jer.30.11` la: `perditūrus:` → `perditūrus,`
    **Apply:** `Jer.30.11` la: `tametsī,` → `tametsī`

349. **30:12** (punct) 2.2 colon joining parallel clauses → ;
    **Apply:** `Jer.30.12` la: `est:` → `est;`

350. **30:13** (punct) 2.2 colon → ;
    **Apply:** `Jer.30.13` la: `agat:` → `agat;`

351. **30:15** (punct) after-? flag: new sentence, capital
    **Apply:** `Jer.30.15` la: `ob` → `Ob`

352. **30:16** (punct) 2.2 colon → ;
    **Apply:** `Jer.30.16` la: `cōnficientur:` → `cōnficientur;`

353. **30:19** (punct) 2.4 no comma before -que joining two subjects
    **Apply:** `Jer.30.19` la: `āctiō,` → `āctiō`

354. **30:20** (punct) 2.2 colon → ;
    **Apply:** `Jer.30.20` la: `ōlim:` → `ōlim;`

355. **30:21** (punct) 2.4 ablative absolute marked off both sides
    **Apply:** `Jer.30.21` la: `iī` → `iī,`

356. **31:4** (punct) 2.2 colons between the parallel aliquandō clauses → ;
    **Apply:** `Jer.31.4` la: `Isrāēl:` → `Isrāēl;`
    **Apply:** `Jer.31.4` la: `chorīs:` → `chorīs;`

357. **31:9** (punct) 2.2 colon before the quoniam clause → ,
    **Apply:** `Jer.31.9` la: `impingant:` → `impingant,`

358. **31:13** (punct) 4B et … et short members; no comma before et joining two participles
    **Apply:** `Jer.31.13` la: `chorīs,` → `chorīs`
    **Apply:** `Jer.31.13` la: `cōnsōlāns,` → `cōnsōlāns`

359. **31:16** (punct) 4B et … et
    **Apply:** `Jer.31.16` la: `plōrātū,` → `plōrātū`

360. **31:18** (punct) 2.2 colon → ;
    **Apply:** `Jer.31.18` la: `vitulus:` → `vitulus;`

361. **31:19** (punct) 2.2 colon → ;
    **Apply:** `Jer.31.19` la: `mē:` → `mē;`

362. **31:21** (punct) 2.2 colon → ;
    **Apply:** `Jer.31.21` la: `cumulōs:` → `cumulōs;`

363. **31:23** (punct) apposition marked; the colon after the quotation leads into nothing (31:24 goes on) → ;
    **Apply:** `Jer.31.23` la: `Jōva Deus` → `Jōva, Deus`
    **Apply:** `Jer.31.23` la: `sānctitātis”:` → `sānctitātis”;`

364. **31:24** (punct) 2.4 no comma before et joining two appositives
    **Apply:** `Jer.31.24` la: `agricolæ,` → `agricolæ`

365. **31:28** (punct) 2.2 colon after the quemadmodum clause before its main clause → ,
    **Apply:** `Jer.31.28` la: `invigilāverō:` → `invigilāverō,`

366. **31:29** (punct) no comma before acc. and inf.; verse-final colon before sed (31:30) → ;
    **Apply:** `Jer.31.29` la: `dīcētur,` → `dīcētur`
    **Apply:** `Jer.31.29` la: `stupēre:` → `stupēre;`

367. **31:30** (punct) 2.3 ; after the quisquis clause before its main clause → ,
    **Apply:** `Jer.31.30` la: `immātūram;` → `immātūram,`

368. **31:31** (punct) verse-final colon; 31:32 nōn quāle … continues the sentence → ,
    **Apply:** `Jer.31.31` la: `fœdus:` → `fœdus,`

369. **31:35** (punct) 4B et … et; the oracle after Sīc dīcit Jōva takes a colon (as 31:37)
    **Apply:** `Jer.31.35` la: `diurnō,` → `diurnō`
    **Apply:** `Jer.31.35` la: `Jōva.` → `Jōva:`

370. **31:36** (punct) lowercase after the colon of 31:35, as 31:37 sī
    **Apply:** `Jer.31.36` la: `Sī` → `sī`

371. **31:38** (punct) no comma between ā … and ad … (one phrase)
    **Apply:** `Jer.31.38` la: `Hananeēlis,` → `Hananeēlis`

372. **32:4** (punct) 4B et … et
    **Apply:** `Jer.32.4` la: `adloquētur,` → `adloquētur`

373. **32:7** (punct) ; before nam; no comma before the infinitive
    **Apply:** `Jer.32.7` la: `emerem:` → `emerem;`
    **Apply:** `Jer.32.7` la: `esse,` → `esse`

374. **32:8** (punct) ; before enim; colon → ;
    **Apply:** `Jer.32.8` la: `Benjamītide:` → `Benjamītide;`
    **Apply:** `Jer.32.8` la: `jūs:` → `jūs;`

375. **32:9** (punct) participle phrase marked off both sides; no comma before et joining two items
    **Apply:** `Jer.32.9` la: `ego` → `ego,`
    **Apply:** `Jer.32.9` la: `siclōs,` → `siclōs`

376. **32:13** (punct) no comma between the prepositional phrase and its verb
    **Apply:** `Jer.32.13` la: `præsentiā,` → `præsentiā`

377. **32:14** (punct) apposition marked
    **Apply:** `Jer.32.14` la: `Jōva` → `Jōva,`

378. **32:15** (punct) no comma before the prepositional phrase
    **Apply:** `Jer.32.15` la: `vīneās,` → `vīneās`

379. **32:17** (punct) no comma before et joining two ablatives; verse-final colon before the relative quī (32:18) → ,
    **Apply:** `Jer.32.17` la: `vī,` → `vī`
    **Apply:** `Jer.32.17` la: `ardua:` → `ardua,`

380. **32:18** (punct) colon before the vocative → ,
    **Apply:** `Jer.32.18` la: `ulcīsceris:` → `ulcīsceris,`

381. **32:19** (punct) verse-final colon before the relative quī (32:20) → ,
    **Apply:** `Jer.32.19` la: `præmia:` → `præmia,`

382. **32:20** (punct) no comma before -que joining two objects of apud
    **Apply:** `Jer.32.20` la: `Isrāēlītās,` → `Isrāēlītās`

383. **32:22** (punct) no comma round the acc. and inf.
    **Apply:** `Jer.32.22` la: `majōribus,` → `majōribus`
    **Apply:** `Jer.32.22` la: `datūrum,` → `datūrum`

384. **32:23** (punct) colon after the cum clause before its main clause → ,
    **Apply:** `Jer.32.23` la: `facientēs:` → `facientēs,`

385. **32:24** (punct) colons joining clauses → ;; no comma before the gerundive phrase
    **Apply:** `Jer.32.24` la: `urbī,` → `urbī`
    **Apply:** `Jer.32.24` la: `capiendam:` → `capiendam;`
    **Apply:** `Jer.32.24` la: `datur:` → `datur;`
    **Apply:** `Jer.32.24` la: `vidēs:` → `vidēs;`

386. **32:28** (punct) no comma between dative and phrase; colon → ;
    **Apply:** `Jer.32.28` la: `rēgī,` → `rēgī`
    **Apply:** `Jer.32.28` la: `capiat:` → `capiat;`

387. **32:29** (punct) paren: the relative is needed → commas; no comma before et joining two subjects
    **Apply:** `Jer.32.29` la: `(quārum` → `quārum`
    **Apply:** `Jer.32.29` la: `Baalī,` → `Baalī`
    **Apply:** `Jer.32.29` la: `grātiā,)` → `grātiā,`

388. **32:30** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.32.30` la: `ætāte:` → `ætāte;`

389. **32:32** (punct) series: no comma before ac
    **Apply:** `Jer.32.32` la: `Jūdæī,` → `Jūdæī`

390. **32:33** (punct) no comma before et inside the cum clause; verse-final colon before sed → ;
    **Apply:** `Jer.32.33` la: `docērentur, et` → `docērentur et`
    **Apply:** `Jer.32.33` la: `admitterent:` → `admitterent;`

391. **32:35** (punct) no comma before the purpose phrase; colon before id quod (apposition to the clause) → ,
    **Apply:** `Jer.32.35` la: `cōnstrūxērunt,` → `cōnstrūxērunt`
    **Apply:** `Jer.32.35` la: `trājiciendōs:` → `trājiciendōs,`

392. **32:36** (punct) no comma before the acc. and inf. (the phrase was opened and never closed)
    **Apply:** `Jer.32.36` la: `dīcitis,` → `dīcitis`

393. **32:39** (punct) no comma before -que joining two objects
    **Apply:** `Jer.32.39` la: `ūnam,` → `ūnam`

394. **32:40** (punct) no comma before the acc. and inf.
    **Apply:** `Jer.32.40` la: `æternō,` → `æternō`

395. **32:42** (punct) ; after the quemadmodum clause before its main clause → ,
    **Apply:** `Jer.32.42` la: `malum;` → `malum,`

396. **32:43** (punct) no comma before the infinitive
    **Apply:** `Jer.32.43` la: `dērelictam,` → `dērelictam`

397. **33:2** (punct) apposition marked both sides
    **Apply:** `Jer.33.2` la: `dīcit Jōva ejus` → `dīcit Jōva, ejus`

398. **33:3** (punct) participle phrase marked off both sides
    **Apply:** `Jer.33.3` la: `ego` → `ego,`

399. **33:4** (punct) apposition marked
    **Apply:** `Jer.33.4` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.33.4` la: `Isrāēlītārum` → `Isrāēlītārum,`

400. **33:5** (punct) no comma before et joining two purpose phrases of veniunt
    **Apply:** `Jer.33.5` la: `Chaldæīs,` → `Chaldæīs`

401. **33:9** (punct) no comma after the relative before the nested ablative absolute (as after a conjunction); no comma before -que
    **Apply:** `Jer.33.9` la: `quæ,` → `quæ`
    **Apply:** `Jer.33.9` la: `beneficiīs,` → `beneficiīs`

402. **33:10** (punct) paren: a needed relative → commas; no comma before -que
    **Apply:** `Jer.33.10` la: `(quem` → `quem`
    **Apply:** `Jer.33.10` la: `dīcitis,)` → `dīcitis,`
    **Apply:** `Jer.33.10` la: `oppidīs,` → `oppidīs`

403. **33:11** (punct) the colon after the quotation leads into the parallel participle adferentium → ,
    **Apply:** `Jer.33.11` la: `clēmentiæ’:` → `clēmentiæ’,`

404. **33:12** (punct) 4B tum … tum; no comma between the adverbial and the subject
    **Apply:** `Jer.33.12` la: `hominibus,` → `hominibus`
    **Apply:** `Jer.33.12` la: `oppidīs,` → `oppidīs`

405. **33:16** (punct) colon before the name, as 23:6 hōc nōmine: Jōva jūstitia nostra
    **Apply:** `Jer.33.16` la: `vocābitur,` → `vocābitur:`

406. **33:17** (punct) verse-final colon before itemque → ;
    **Apply:** `Jer.33.17` la: `soliō:` → `soliō;`

407. **33:20** (punct) colon after the sī clause before its main clause (33:21) → ,
    **Apply:** `Jer.33.20` la: `tempore:` → `tempore,`

408. **33:21** (punct) no comma after etiam before the nested relative
    **Apply:** `Jer.33.21` la: `etiam,` → `etiam`

409. **33:22** (punct) no comma before et sharing sunt; 4B et … et
    **Apply:** `Jer.33.22` la: `cōpiæ,` → `cōpiæ`
    **Apply:** `Jer.33.22` la: `prōgeniem,` → `prōgeniem`

410. **33:25** (punct) colon after the sī clauses before their main clause (33:26) → ,
    **Apply:** `Jer.33.25` la: `posuī:` → `posuī,`

411. **33:26** (punct) no comma before -que in a series
    **Apply:** `Jer.33.26` la: `Isaacī,` → `Isaacī`

412. **34:1** (punct) no comma before -que; none between the ablative phrase and the object
    **Apply:** `Jer.34.1` la: `cōpiīs,` → `cōpiīs`
    **Apply:** `Jer.34.1` la: `populīs,` → `populīs`

413. **34:2** (punct) apposition marked
    **Apply:** `Jer.34.2` la: `Jōva Deus` → `Jōva, Deus`

414. **34:4** (punct) colon before the acc. and inf. that explains hoc (no comma before it); verse-final colon → ;
    **Apply:** `Jer.34.4` la: `Jōva,` → `Jōva:`
    **Apply:** `Jer.34.4` la: `moritūrum:` → `moritūrum;`

415. **34:5** (punct) ; after the quemadmodum clause before its main clause → ,
    **Apply:** `Jer.34.5` la: `odōrēs;` → `odōrēs,`

416. **34:6** (punct) no comma before the locative; colon before the cum clause (34:7) → ,
    **Apply:** `Jer.34.6` la: `rēs, Hierosolymīs:` → `rēs Hierosolymīs,`

417. **34:7** (punct) no comma before et joining two objects; ; before nam
    **Apply:** `Jer.34.7` la: `Hierosolymam,` → `Hierosolymam`
    **Apply:** `Jer.34.7` la: `Azēcam:` → `Azēcam;`

418. **34:10** (punct) 4B tum … tum; the bare participle fused with its clause
    **Apply:** `Jer.34.10` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `Jer.34.10` la: `obœdissent,` → `obœdissent`
    **Apply:** `Jer.34.10` la: `obsecūtī,` → `obsecūtī`

419. **34:13** (punct) speech with no inquit takes a colon; domō servitūtis an apposition marked off both sides
    **Apply:** `Jer.34.13` la: `Jōva,` → `Jōva:`
    **Apply:** `Jer.34.13` la: `Ægyptō` → `Ægyptō,`

420. **34:17** (punct) colon after the quandoquidem clause before its main clause → ,
    **Apply:** `Jer.34.17` la: `vocārētis:` → `vocārētis,`

421. **34:18** (punct) paren: the relative is needed → commas; no comma before et joining two participles
    **Apply:** `Jer.34.18` la: `(quī` → `quī`
    **Apply:** `Jer.34.18` la: `vitulum,` → `vitulum`
    **Apply:** `Jer.34.18` la: `trānseuntēs,)` → `trānseuntēs,`

422. **34:20** (punct) no comma before et/-que joining two datives
    **Apply:** `Jer.34.20` la: `hostibus,` → `hostibus`
    **Apply:** `Jer.34.20` la: `cupientibus,` → `cupientibus`
    **Apply:** `Jer.34.20` la: `volucribus,` → `volucribus`

423. **34:21** (punct) no comma before et joining two objects, none between object and dative, none before -que
    **Apply:** `Jer.34.21` la: `rēgem,` → `rēgem`
    **Apply:** `Jer.34.21` la: `procerēs,` → `procerēs`
    **Apply:** `Jer.34.21` la: `studentibus,` → `studentibus`

424. **35:3** (punct) filiation marked off both sides (as 32:12)
    **Apply:** `Jer.35.3` la: `Jezonīam` → `Jezonīam,`

425. **35:5** (punct) no comma before et joining two objects
    **Apply:** `Jer.35.5` la: `plēnōs,` → `plēnōs`

426. **35:6** (punct) no comma round the acc. and inf.
    **Apply:** `Jer.35.6` la: `illī,` → `illī`
    **Apply:** `Jer.35.6` la: `bibere,` → `bibere`

427. **35:7** (punct) colon before the ut clause → ,
    **Apply:** `Jer.35.7` la: `vītam:` → `vītam,`

428. **35:8** (punct) filiation and apposition marked off
    **Apply:** `Jer.35.8` la: `Jōnādābō` → `Jōnādābō,`
    **Apply:** `Jer.35.8` la: `fīliō` → `fīliō,`
    **Apply:** `Jer.35.8` la: `nostrō` → `nostrō,`

429. **35:9** (punct) colon → ;; no comma before aut joining single words
    **Apply:** `Jer.35.9` la: `ædificandō:` → `ædificandō;`
    **Apply:** `Jer.35.9` la: `ūllam,` → `ūllam`
    **Apply:** `Jer.35.9` la: `agrum,` → `agrum`

430. **35:13** (punct) apposition marked
    **Apply:** `Jer.35.13` la: `Jōva Deus` → `Jōva, Deus`

431. **35:15** (punct) colon after the cum clause before its main clause → ,
    **Apply:** `Jer.35.15` la: `dedissem:` → `dedissem,`

432. **35:17** (punct) apposition marked; colon before quoniam → ,
    **Apply:** `Jer.35.17` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.35.17` la: `sum:` → `sum,`

433. **35:19** (punct) filiation marked off
    **Apply:** `Jer.35.19` la: `Jōnādābō` → `Jōnādābō,`

434. **36:6** (punct) 2.2 verse-final colon before the dependent sī forte (36:7) → ,
    **Apply:** `Jer.36.6` la: `recitābis:` → `recitābis,`

435. **36:7** (punct) no comma after sī forte before the ablative absolute; colon before nam → ;
    **Apply:** `Jer.36.7` la: `forte,` → `forte`
    **Apply:** `Jer.36.7` la: `īnstitūtō:` → `īnstitūtō;`

436. **36:9** (punct) 2.2 verse-final colon after the cum clause, main clause lēgit (36:10) follows → ,
    **Apply:** `Jer.36.9` la: `jejūnium:` → `jejūnium,`

437. **36:11** (punct) 2.4 filiation marked off (opening comma)
    **Apply:** `Jer.36.11` la: `Michæās` → `Michæās,`

438. **36:14** (punct) 2.4 filiations marked off (Judim, Bārūchus); no comma between ad Bārūchum and the object Judim
    **Apply:** `Jer.36.14` la: `Bārūchum, Judim` → `Bārūchum Judim,`
    **Apply:** `Jer.36.14` la: `Bārūchus` → `Bārūchus,`

439. **36:15** (punct) 2.4 no comma before ac joining the ut clause's verbs, none after ac before the ablative absolute (closed, not opened)
    **Apply:** `Jer.36.15` la: `sedēret, ac,` → `sedēret ac`

440. **36:16** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.36.16` la: `dīxērunt,` → `dīxērunt`

441. **36:23** (punct) 2.4 ablative absolute marked off (opening comma)
    **Apply:** `Jer.36.23` la: `Is` → `Is,`

442. **36:26** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `Jer.36.26` la: `notārium,` → `notārium`

443. **36:29** (punct) 2.4 no commas round the accusative and infinitive; et … et of single words without comma (4B)
    **Apply:** `Jer.36.29` la: `eō,` → `eō`
    **Apply:** `Jer.36.29` la: `rēgem,` → `rēgem`
    **Apply:** `Jer.36.29` la: `sublātūrum,` → `sublātūrum`

444. **36:30** (punct) 2.2 the oracle after sīc prōnūntiat … dē … takes a colon, lowercase (as r5 29:21); et … et short phrases without comma (4B)
    **Apply:** `Jer.36.30` la: `rēge. Nōn` → `rēge: nōn`
    **Apply:** `Jer.36.30` la: `interdiū,` → `interdiū`

445. **37:1** (punct) 2.4 filiation closed
    **Apply:** `Jer.37.1` la: `fīlius` → `fīlius,`

446. **37:2** (punct) 2.4 no comma before aut joining subjects of one verb, none between subject and complement
    **Apply:** `Jer.37.2` la: `ipse,` → `ipse`
    **Apply:** `Jer.37.2` la: `servī,` → `servī`
    **Apply:** `Jer.37.2` la: `populus,` → `populus`

447. **37:3** (punct) 2.4 no comma before et joining two objects; the apposition closed. Name flag Maaseiæ: harmonized, no change
    **Apply:** `Jer.37.3` la: `Selemīæ,` → `Selemīæ`
    **Apply:** `Jer.37.3` la: `pontificem` → `pontificem,`

448. **37:7** (punct) 2.4 Jōva, Deus Isrāēlītārum, as apposition (book convention); 2.2 colon before the quoted message, not a full stop
    **Apply:** `Jer.37.7` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.37.7` la: `mīsit.` → `mīsit:`

449. **37:9** (punct) 2.4 no comma before the accusative and infinitive; colon before enim → ;
    **Apply:** `Jer.37.9` la: `arbitrantēs,` → `arbitrantēs`
    **Apply:** `Jer.37.9` la: `Chaldæōs:` → `Chaldæōs;`

450. **37:10** (punct) 2.4 no comma between object and verb; 2.2 colon after the concessive licet clause → ,
    **Apply:** `Jer.37.10` la: `gerentēs,` → `gerentēs`
    **Apply:** `Jer.37.10` la: `hominēs:` → `hominēs,`

451. **37:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.37.13` la: `dīcēns,` → `dīcēns`

452. **37:14** (punct) 2.4 one participle phrase (dīcentī … negantī) marked off as a whole; no comma before -que or before the participle
    **Apply:** `Jer.37.14` la: `dīcentī,` → `dīcentī`
    **Apply:** `Jer.37.14` la: `trānsfugere,` → `trānsfugere`

453. **37:18** (punct) 2.4 no comma before aut joining phrases of one question
    **Apply:** `Jer.37.18` la: `tuōs,` → `tuōs`

454. **37:19** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.37.19` la: `vāticinābantur,` → `vāticinābantur`

455. **37:21** (punct) 2.4 no comma before the infinitive; 2.2 colon leading into nothing → ;
    **Apply:** `Jer.37.21` la: `Sedecīās,` → `Sedecīās`
    **Apply:** `Jer.37.21` la: `pānis:` → `pānis;`

456. **38:1** (punct) 2.4 no serial comma before et; no comma between subject and object
    **Apply:** `Jer.38.1` la: `Selemīæ,` → `Selemīæ`
    **Apply:** `Jer.38.1` la: `fīlius,` → `fīlius`

457. **38:2** (punct) 2.3 ; before the main clause after a relative → ,; colon between the two contrasted sentences → ;
    **Apply:** `Jer.38.2` la: `urbe;` → `urbe,`
    **Apply:** `Jer.38.2` la: `moriētur:` → `moriētur;`
    **Apply:** `Jer.38.2` la: `exīverit;` → `exīverit,`

458. **38:3** (punct) 2.4 no comma before the accusative and infinitive or before -que joining its second infinitive
    **Apply:** `Jer.38.3` la: `Jōva,` → `Jōva`
    **Apply:** `Jer.38.3` la: `potestātem,` → `potestātem`

459. **38:4** (punct) 2.4 no comma before -que joining two genitives
    **Apply:** `Jer.38.4` la: `mīlitum,` → `mīlitum`

460. **38:5** (para,punct) 2.7 change of speaker: the king answers the officials; colon after inquit before nec enim (reason) → ;
    **Apply:** `Jer.38.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Jer.38.5` la: `inquit:` → `inquit;`

461. **38:6** (punct) 2.2 colon leading into nothing, a new sentence (relative connective) → . Quā
    **Apply:** `Jer.38.6` la: `dēmīsērunt: quā` → `dēmīsērunt. Quā`

462. **38:9** (punct) 2.2 colon before the dependent quippe cum → ,
    **Apply:** `Jer.38.9` la: `moritūrum:` → `moritūrum,`

463. **38:10** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `Jer.38.10` la: `ut,` → `ut`

464. **38:11** (punct) 2.4 no comma between the object and its verb. Name flag Abdemelechus: harmonized, no change
    **Apply:** `Jer.38.11` la: `pannōs,` → `pannōs`

465. **38:12** (punct) 2.2 colon leading into nothing → . Quod (relative connective opening the next sentence)
    **Apply:** `Jer.38.12` la: `suppōneret: quod` → `suppōneret. Quod`

466. **38:13** (punct) 2.2 colon leading into nothing → ; (as 37:21)
    **Apply:** `Jer.38.13` la: `fossā:` → `fossā;`

467. **38:15** (para,punct) 2.7 change of speaker; 2.3 ; before the main clause after sī → ,; the colon between the two sentences → ;
    **Apply:** `Jer.38.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Jer.38.15` la: `exposuerō;` → `exposuerō,`
    **Apply:** `Jer.38.15` la: `mē:` → `mē;`
    **Apply:** `Jer.38.15` la: `dederō;` → `dederō,`

468. **38:17** (punct) 2.4 Jōva's appositions marked off; ; before the main clause after sī → ,
    **Apply:** `Jer.38.17` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.38.17` la: `exīveris;` → `exīveris,`

469. **38:18** (punct) 2.3 ; before the main clause after sīn → ,
    **Apply:** `Jer.38.18` la: `exīveris;` → `exīveris,`

470. **38:19** (punct) 2.2 colon before the dependent nē clause (of fearing) → ,
    **Apply:** `Jer.38.19` la: `trānsfūgērunt:` → `trānsfūgērunt,`

471. **38:22** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.38.22` la: `objicient,` → `objicient`

472. **38:25** (punct) 2.4 no commas round the accusative and infinitive
    **Apply:** `Jer.38.25` la: `prīmātēs,` → `prīmātēs`
    **Apply:** `Jer.38.25` la: `locūtum,` → `locūtum`

473. **38:26** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.38.26` la: `iīs,` → `iīs`

474. **38:27** (punct) 2.2 colon leading into nothing → ;. Trace flag abstinuērunt documented (draft-fixes 23)
    **Apply:** `Jer.38.27` la: `rēx:` → `rēx;`

475. **39:1** (punct) paren flag: the long aside keeps its brackets (commas would pile up); the commas stand outside them
    **Apply:** `Jer.39.1` la: `captā,` → `captā`
    **Apply:** `Jer.39.1` la: `obsēdisset,)` → `obsēdisset),`

476. **39:3** (punct) 2.4 no comma between subject and verb; no serial comma before et
    **Apply:** `Jer.39.3` la: `procerēs,` → `procerēs`
    **Apply:** `Jer.39.3` la: `Rabamagus,` → `Rabamagus`

477. **39:4** (punct) 2.4 apposition Jūdææ rēx marked off on both sides; 2.2 colon leading into nothing → ;
    **Apply:** `Jer.39.4` la: `Sedecīās` → `Sedecīās,`
    **Apply:** `Jer.39.4` la: `aufūgērunt:` → `aufūgērunt;`

478. **39:6** (punct) 2.4 no comma after et before the ablative absolute; none before et joining two objects
    **Apply:** `Jer.39.6` la: `et,` → `et`
    **Apply:** `Jer.39.6` la: `fīliōs,` → `fīliōs`

479. **39:13** (punct) 2.4 no comma before nec nōn joining subjects, none between the subjects and the verb's complement
    **Apply:** `Jer.39.13` la: `equitum,` → `equitum`
    **Apply:** `Jer.39.13` la: `Rabamagus,` → `Rabamagus`
    **Apply:** `Jer.39.13` la: `optimātēs,` → `optimātēs`

480. **39:14** (punct) 2.4 filiation marked off (opening comma)
    **Apply:** `Jer.39.14` la: `Godolīæ` → `Godolīæ,`

481. **39:15** (punct) 2.4 participle phrase marked off (opening comma)
    **Apply:** `Jer.39.15` la: `autem` → `autem,`

482. **39:16** (punct) 2.2 the oracle after Sīc dīcit takes a colon; apposition marked off; no comma before the accusative and infinitive
    **Apply:** `Jer.39.16` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.39.16` la: `Isrāēlītārum, scītō,` → `Isrāēlītārum: scītō`

483. **39:17** (punct) 2.2 colon leading into nothing (quīn, 39:18) → ;
    **Apply:** `Jer.39.17` la: `exhorrēs:` → `exhorrēs;`

484. **39:18** (punct) 2.2 colon before the dependent quoniam → ,
    **Apply:** `Jer.39.18` la: `cōnsulētur:` → `cōnsulētur,`

485. **40:2** (punct) 2.4 Jōva's apposition marked off (book convention)
    **Apply:** `Jer.40.2` la: `“Jōva` → `“Jōva,`
    **Apply:** `Jer.40.2` la: `tuus` → `tuus,`

486. **40:3** (punct) 2.4 no comma after et before the nested clause
    **Apply:** `Jer.40.3` la: `et,` → `et`

487. **40:4** (punct) 2.2 colons leading into nothing (no speech, list or explanation) → ;
    **Apply:** `Jer.40.4` la: `venī:` → `venī;`
    **Apply:** `Jer.40.4` la: `omitte:` → `omitte;`
    **Apply:** `Jer.40.4` la: `patet:` → `patet;`

488. **40:5** (punct) 2.2 colon between the alternatives → ;; the speech ends a sentence and the narrative begins a new one (ītō.” Eīque)
    **Apply:** `Jer.40.5` la: `manētō:` → `manētō;`
    **Apply:** `Jer.40.5` la: `ītō”: eīque` → `ītō.” Eīque`

489. **40:7** (punct) 2.4 filiation marked off; no serial comma before et
    **Apply:** `Jer.40.7` la: `Godolīam` → `Godolīam,`
    **Apply:** `Jer.40.7` la: `parvulōs,` → `parvulōs`

490. **40:8** (punct) 2.4 filiations marked off (Ismaēl, Jōhannēs et Jonathān); no comma between the genitive Ephai and fīliī (the sons of Ephai the Netophathite)
    **Apply:** `Jer.40.8` la: `Ismaēl` → `Ismaēl,`
    **Apply:** `Jer.40.8` la: `Jonathān` → `Jonathān,`
    **Apply:** `Jer.40.8` la: `Ephai,` → `Ephai`

491. **40:9** (punct) 2.4 filiation marked off; 2.2 colon between two commands → ;
    **Apply:** `Jer.40.9` la: `Godolīās` → `Godolīās,`
    **Apply:** `Jer.40.9` la: `Chaldæīs:` → `Chaldæīs;`

492. **40:10** (punct) 2.2 colon between contrasted clauses (ego … vōs quoque) → ;
    **Apply:** `Jer.40.10` la: `vēnerint:` → `vēnerint;`

493. **40:11** (punct) 2.4 no comma before the accusative and infinitive, none before -que joining its second member
    **Apply:** `Jer.40.11` la: `intellēxērunt,` → `intellēxērunt`
    **Apply:** `Jer.40.11` la: `Jūdæōs,` → `Jūdæōs`

494. **40:13** (punct) 2.4 filiation marked off (opening comma)
    **Apply:** `Jer.40.13` la: `vērō` → `vērō,`

495. **40:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.40.14` la: `fēcērunt,` → `fēcērunt`

496. **40:15** (punct) after-? flag: Nē begins a new sentence, capital; 2.4 filiation marked off, comma before ut. Trace flag adlocūtus documented (draft-fixes 24)
    **Apply:** `Jer.40.15` la: `Jōhannēs` → `Jōhannēs,`
    **Apply:** `Jer.40.15` la: `fīlius` → `fīlius,`
    **Apply:** `Jer.40.15` la: `“Vīs` → `“Vīs,`
    **Apply:** `Jer.40.15` la: `nē ille` → `Nē ille`

497. **40:16** (para,punct) 2.7 change of speaker; colon before nam → ;
    **Apply:** `Jer.40.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Jer.40.16` la: `inquit:` → `inquit;`

498. **41:1** (punct) 2.4 filiation marked off; 2.2 colon leading into nothing → . (a new action), no comma after the conjunction before the nested cum
    **Apply:** `Jer.41.1` la: `Ismaēl` → `Ismaēl,`
    **Apply:** `Jer.41.1` la: `fīlium: atque` → `fīlium. Atque`

499. **41:2** (punct) 2.4 filiation marked off
    **Apply:** `Jer.41.2` la: `Ismaēl` → `Ismaēl,`

500. **41:6** (punct) 2.2 colon leading into nothing → ;; filiation marked off
    **Apply:** `Jer.41.6` la: `eundum:` → `eundum;`
    **Apply:** `Jer.41.6` la: `Godolīam` → `Godolīam,`
    **Apply:** `Jer.41.6` la: `fīlium` → `fīlium,`

501. **41:8** (punct) colon before enim → ;; colon leading into nothing → ;; no comma inside the gerundive phrase ab iīs … perimendīs
    **Apply:** `Jer.41.8` la: `interficeret:` → `interficeret;`
    **Apply:** `Jer.41.8` la: `mel:` → `mel;`
    **Apply:** `Jer.41.8` la: `iīs,` → `iīs`

502. **41:10** (punct) 2.4 no serial comma before et
    **Apply:** `Jer.41.10` la: `fīliās,` → `fīliās`

503. **41:15** (punct) 2.4 participle phrase marked off (opening comma)
    **Apply:** `Jer.41.15` la: `autem` → `autem,`

504. **41:16** (punct) 2.4 no comma between the participle and its verb; no serial comma before et
    **Apply:** `Jer.41.16` la: `abāctōs,` → `abāctōs`
    **Apply:** `Jer.41.16` la: `parvulōs,` → `parvulōs`

505. **42:1** (punct) 4B: tum … tum of single words without comma
    **Apply:** `Jer.42.1` la: `parvī,` → `parvī`

506. **42:2** (punct) 2.4 comma before the ut (as) clause
    **Apply:** `Jer.42.2` la: `multīs` → `multīs,`

507. **42:3** (punct) 2.4 Jōva's apposition marked off; vel … vel short without comma (4B)
    **Apply:** `Jer.42.3` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.42.3` la: `īnsistāmus,` → `īnsistāmus`

508. **42:6** (punct) 4B: sīve … sīve short members without comma
    **Apply:** `Jer.42.6` la: `bonum,` → `bonum`

509. **42:8** (punct) 2.4 no comma between the objects and the verb
    **Apply:** `Jer.42.8` la: `maximum,` → `maximum`

510. **42:9** (punct) 2.4 apposition marked off; 2.2 the oracle (42:10) after Sīc dīcit takes a colon
    **Apply:** `Jer.42.9` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.42.9` la: `præsentārem.` → `præsentārem:`

511. **42:10** (punct) 2.5 the oracle after the colon lowercase (book convention); colon between parallel clauses → ;, before the dependent quoniam → ,
    **Apply:** `Jer.42.10` la: `Sī` → `sī`
    **Apply:** `Jer.42.10` la: `dīruam:` → `dīruam;`
    **Apply:** `Jer.42.10` la: `ēvertam:` → `ēvertam,`

512. **42:11** (punct) colons leading into nothing → ;, before nam → ;; no comma before et joining two gerundives under one ad
    **Apply:** `Jer.42.11` la: `metuitis:` → `metuitis;`
    **Apply:** `Jer.42.11` la: `Jōva:` → `Jōva;`
    **Apply:** `Jer.42.11` la: `cōnservandōs,` → `cōnservandōs`

513. **42:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.42.13` la: `negātis,` → `negātis`

514. **42:14** (punct) 2.2 verse-final colon ends the sī clause; the main clause audīte (42:15) follows → ,
    **Apply:** `Jer.42.14` la: `ēsuriātis:` → `ēsuriātis,`

515. **42:15** (punct) 2.1 the oracle formula begins a new sentence after the vocative; Jōva's apposition marked off
    **Apply:** `Jer.42.15` la: `Jūdæī, sīc` → `Jūdæī. Sīc`
    **Apply:** `Jer.42.15` la: `Jōva` → `Jōva,`

516. **42:16** (punct) 2.4 no comma after ut before the nested relative
    **Apply:** `Jer.42.16` la: `ut,` → `ut`

517. **42:17** (punct) 2.4 bare participle fused with its clause; colon leading into nothing → ;. Trace flag malōrum documented (draft-fixes 26)
    **Apply:** `Jer.42.17` la: `profectī,` → `profectī`
    **Apply:** `Jer.42.17` la: `ēvādet:` → `ēvādet;`

518. **42:19** (punct) colon leading into nothing → ;; no comma before the accusative and infinitive
    **Apply:** `Jer.42.19` la: `eātis: cognōscite,` → `eātis; cognōscite`

519. **42:20** (punct) no comma after ac before the nested clause; verse-final colon in a running sentence (the cum clause of 42:21 follows) → ,
    **Apply:** `Jer.42.20` la: `ac,` → `ac`
    **Apply:** `Jer.42.20` la: `factūrōs:` → `factūrōs,`

520. **42:22** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.42.22` la: `scītōte,` → `scītōte`

521. **43:2** (punct) 2.4 filiation marked off (Jōhannēs)
    **Apply:** `Jer.43.2` la: `Jōhannēs` → `Jōhannēs,`

522. **43:3** (punct) 2.4 filiation marked off; 4B vel … vel short phrases without comma
    **Apply:** `Jer.43.3` la: `Bārūchus` → `Bārūchus,`
    **Apply:** `Jer.43.3` la: `fīlius` → `fīlius,`
    **Apply:** `Jer.43.3` la: `interficiant,` → `interficiant`

523. **43:4** (punct) 2.4 filiation marked off; 4B tum … tum short phrases without comma
    **Apply:** `Jer.43.4` la: `Jōhannēs` → `Jōhannēs,`
    **Apply:** `Jer.43.4` la: `ducēs,` → `ducēs`

524. **43:6** (punct) 2.4 filiation marked off (Bārūchum)
    **Apply:** `Jer.43.6` la: `Bārūchum` → `Bārūchum,`

525. **44:1** (punct) 2.4 no comma before et in a list A, B, C et D
    **Apply:** `Jer.44.1` la: `Memphis,` → `Memphis`

526. **44:2** (punct) 2.3 verse-final ; before the dependent phrase propter illōrum scelera (44:3) → ,
    **Apply:** `Jer.44.2` la: `incolīs;` → `incolīs,`

527. **44:3** (punct) 4B nec … nec … nec of single words without commas
    **Apply:** `Jer.44.3` la: `ipsī,` → `ipsī`
    **Apply:** `Jer.44.3` la: `vōs,` → `vōs`

528. **44:4** (punct) 2.4 no comma before et joining two adjectives; 2.2 verse-final colon after the cum clause, main clause in 44:5 → ,
    **Apply:** `Jer.44.4` la: `rem, et` → `rem et`
    **Apply:** `Jer.44.4` la: `facerētis:` → `facerētis,`

529. **44:7** (punct) Jōva, Deus armipotēns marked as apposition (as r1–r6); 4B et … et list without commas; verse-final ; before the dependent dum clause (44:8) → ,
    **Apply:** `Jer.44.7` la: `Jōva` → `Jōva,`
    **Apply:** `Jer.44.7` la: `fēminæ,` → `fēminæ`
    **Apply:** `Jer.44.7` la: `fīat;` → `fīat,`

530. **44:9** (punct) 2.4 no comma before -que joining two phrases of one verb
    **Apply:** `Jer.44.9` la: `Jūdæā,` → `Jūdæā`

531. **44:11** (punct) 2.4 participle phrase marked off (opening comma)
    **Apply:** `Jer.44.11` la: `ego` → `ego,`

532. **44:12** (punct) 2.4 no comma before et ending a series
    **Apply:** `Jer.44.12` la: `dētestābilēs,` → `dētestābilēs`

533. **44:13** (punct) 2.4 no comma before ac ending a series
    **Apply:** `Jer.44.13` la: `famē,` → `famē`

534. **44:14** (punct) 2.4 no comma inside the accusative and infinitive; colon before enim → ;
    **Apply:** `Jer.44.14` la: `esse,` → `esse`
    **Apply:** `Jer.44.14` la: `persuādent:` → `persuādent;`

535. **44:17** (punct) 4B et nōs et majōrēs without comma (cum … tum keeps its comma)
    **Apply:** `Jer.44.17` la: `nōs,` → `nōs`

536. **44:18** (punct) 2.4 no comma before et joining two infinitives of one verb
    **Apply:** `Jer.44.18` la: `adolēre,` → `adolēre`

537. **44:19** (punct) 2.3 ; closing the sī clause before its main question → ,
    **Apply:** `Jer.44.19` la: `lībāmus;` → `lībāmus,`

538. **44:21** (punct) 4B et … et list without commas; no comma between subject and verb; none before -que joining phrases of one verb
    **Apply:** `Jer.44.21` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `Jer.44.21` la: `vestrī,` → `vestrī`
    **Apply:** `Jer.44.21` la: `Jūdææ,` → `Jūdææ`

539. **44:22** (punct) 5A no comma after et before the nested relative, none before et joining two objects; the relative closed by a comma
    **Apply:** `Jer.44.22` la: `prāvitātem, et,` → `prāvitātem et`

540. **44:23** (punct) no comma before -que ending a series; colon leading into nothing (consequence) → ;
    **Apply:** `Jer.44.23` la: `īnstitūtīs,` → `īnstitūtīs`
    **Apply:** `Jer.44.23` la: `gerentēs:` → `gerentēs;`

541. **44:25** (punct) no comma between subject and verb; 4B et … et short phrases without comma
    **Apply:** `Jer.44.25` la: `vōs,` → `vōs`
    **Apply:** `Jer.44.25` la: `vestræ,` → `vestræ`
    **Apply:** `Jer.44.25` la: `dīcitis,` → `dīcitis`

542. **44:27** (punct) 2.2 verse-final colon leading into nothing (44:28 ac …) → ;
    **Apply:** `Jer.44.27` la: `interneciōnem:` → `interneciōnem;`

543. **44:29** (punct) 2.4 no comma before the accusative and infinitive after intellegātis
    **Apply:** `Jer.44.29` la: `intellegātis,` → `intellegātis`

544. **45:1** (punct) 2.4 filiations marked off (as r6 36:9)
    **Apply:** `Jer.45.1` la: `Bārūchum` → `Bārūchum,`
    **Apply:** `Jer.45.1` la: `Jōācimī` → `Jōācimī,`

545. **45:2** (punct) Jōva, Deus Isrāēlītārum marked as apposition (as r1–r6)
    **Apply:** `Jer.45.2` la: `Jōva` → `Jōva,`

546. **45:3** (punct) 2.4 no comma before the accusative and infinitive; participle phrase marked off; 2.2 verse-final colon → . (45:4 begins a new sentence)
    **Apply:** `Jer.45.3` la: `miserābiliter,` → `miserābiliter`
    **Apply:** `Jer.45.3` la: `tēque` → `tēque,`
    **Apply:** `Jer.45.3` la: `requiem:` → `requiem.`

547. **46:2** (punct) 2.4 filiation marked off (as r6 36:9)
    **Apply:** `Jer.46.2` la: `Jōācimī` → `Jōācimī,`

548. **46:4** (punct) vocative equitēs marked off (Hebrew “mount, O horsemen”); colon between commands → ;
    **Apply:** `Jer.46.4` la: `ascendite` → `ascendite,`
    **Apply:** `Jer.46.4` la: `cōnsistite:` → `cōnsistite;`

549. **46:6** (punct) colon leading into nothing → ;
    **Apply:** `Jer.46.6` la: `ēvādant:` → `ēvādant;`

550. **46:10** (punct) no comma between subject and verb
    **Apply:** `Jer.46.10` la: `diēs,` → `diēs`

551. **46:11** (punct) colon leading into nothing → ;
    **Apply:** `Jer.46.11` la: `Ægypte:` → `Ægypte;`

552. **46:13** (punct) 2.4 apposition closed
    **Apply:** `Jer.46.13` la: `rēge` → `rēge,`

553. **46:14** (punct) colon leading into nothing → ;; ; before nam
    **Apply:** `Jer.46.14` la: `Taphnis:` → `Taphnis;`
    **Apply:** `Jer.46.14` la: `compōne,` → `compōne;`

554. **46:16** (punct) colon → ; (the speech has its inquiunt); no comma after et
    **Apply:** `Jer.46.16` la: `alium:` → `alium;`
    **Apply:** `Jer.46.16` la: `et,` → `et`

555. **46:17** (punct) a speech no inquit introduces takes a colon (ruling 2026-12-12)
    **Apply:** `Jer.46.17` la: `ibi,` → `ibi:`

556. **46:18** (punct) no comma before et joining two subjects of one verb
    **Apply:** `Jer.46.18` la: `montānus,` → `montānus`

557. **46:19** (punct) ; before nam; no comma between subject and verb
    **Apply:** `Jer.46.19` la: `puella:` → `puella;`
    **Apply:** `Jer.46.19` la: `Memphis,` → `Memphis`

558. **46:21** (punct) quippe quibus + subjunctive: comma, not colon
    **Apply:** `Jer.46.21` la: `stent:` → `stent,`

559. **46:22** (punct) colon before the dependent quandoquidem clause → ,
    **Apply:** `Jer.46.22` la: `anguinea:` → `anguinea,`

560. **46:23** (punct) no comma before et joining two predicates (trace flag documented, no word change)
    **Apply:** `Jer.46.23` la: `lōcustīs,` → `lōcustīs`

561. **46:26** (punct) no comma before et/ac joining datives of one verb; colon leading into nothing → ;
    **Apply:** `Jer.46.26` la: `cupientibus,` → `cupientibus`
    **Apply:** `Jer.46.26` la: `rēgī,` → `rēgī`
    **Apply:** `Jer.46.26` la: `trādam:` → `trādam;`

562. **46:27** (punct) ; before nam
    **Apply:** `Jer.46.27` la: `Isrāēlīta:` → `Isrāēlīta;`

563. **46:28** (punct) ; before nam; colon before at (contrast) → ;
    **Apply:** `Jer.46.28` la: `Jōva:` → `Jōva;`
    **Apply:** `Jer.46.28` la: `dēlēbō:` → `dēlēbō;`

564. **47:3** (punct) colon leading into nothing → ;
    **Apply:** `Jer.47.3` la: `līberōs:` → `līberōs;`

565. **47:5** (punct) colons leading into nothing → ; and . (the question is a new sentence)
    **Apply:** `Jer.47.5` la: `Gazam:` → `Gazam;`
    **Apply:** `Jer.47.5` la: `eōrum:` → `eōrum.`
    **Apply:** `Jer.47.5` la: `quousque` → `Quousque`

566. **48:1** (punct) ; before nam; colons leading into nothing → ;
    **Apply:** `Jer.48.1` la: `Nabō,` → `Nabō;`
    **Apply:** `Jer.48.1` la: `periit:` → `periit;`
    **Apply:** `Jer.48.1` la: `Cariathaimam:` → `Cariathaimam;`
    **Apply:** `Jer.48.1` la: `Misgabam:` → `Misgabam;`

567. **48:2** (punct) vocative Madmena marked off
    **Apply:** `Jer.48.2` la: `quoque Madmena` → `quoque, Madmena,`

568. **48:4** (punct) colon leading into nothing → ;
    **Apply:** `Jer.48.4` la: `est:` → `est;`

569. **48:7** (punct) 5A no comma after the conjunction before the nested quoniam clause
    **Apply:** `Jer.48.7` la: `Etenim,` → `Etenim`

570. **48:8** (punct) ; before nam
    **Apply:** `Jer.48.8` la: `vāstābuntur,` → `vāstābuntur;`

571. **48:10** (punct) colon between parallel clauses → ;
    **Apply:** `Jer.48.10` la: `fraudulenter:` → `fraudulenter;`

572. **48:14** (punct) no comma before the accusative and infinitive, none before et joining its predicates
    **Apply:** `Jer.48.14` la: `dīcere,` → `dīcere`
    **Apply:** `Jer.48.14` la: `fortēs,` → `fortēs`

573. **48:17** (punct) vocative marked off
    **Apply:** `Jer.48.17` la: `vicem` → `vicem,`

574. **48:18** (punct) ; before nam
    **Apply:** `Jer.48.18` la: `Dībōnēnsis:` → `Dībōnēnsis;`

575. **48:19** (punct) colon leading into nothing → ;
    **Apply:** `Jer.48.19` la: `incolis:` → `incolis;`

576. **48:20** (punct) statement and commands joined by ;; no comma before the accusative and infinitive
    **Apply:** `Jer.48.20` la: `Mōabītam, \q2` → `Mōabītam; \q2`
    **Apply:** `Jer.48.20` la: `Arnōnem,` → `Arnōnem`

577. **48:24** (punct) 4B tum … tum single words without comma
    **Apply:** `Jer.48.24` la: `remōtīs,` → `remōtīs`

578. **48:33** (punct) no comma before et joining phrases of one verb, none between verb and subject; colon leading into nothing → ;
    **Apply:** `Jer.48.33` la: `cultō, \q2` → `cultō`
    **Apply:** `Jer.48.33` la: `terrā,` → `terrā`
    **Apply:** `Jer.48.33` la: `abstulī:` → `abstulī;`

579. **48:34** (punct) colon leading into nothing → ;
    **Apply:** `Jer.48.34` la: `trīmam:` → `trīmam;`

580. **48:35** (punct) no comma before et joining two objects; verse-final colon → . (48:36 Ergō begins a sentence)
    **Apply:** `Jer.48.35` la: `sacellīs,` → `sacellīs`
    **Apply:** `Jer.48.35` la: `adolentēs:` → `adolentēs.`

581. **48:37** (punct) 4B et … et short phrases without comma; colons leading into nothing → ;
    **Apply:** `Jer.48.37` la: `tōnsum,` → `tōnsum`
    **Apply:** `Jer.48.37` la: `est:` → `est;`
    **Apply:** `Jer.48.37` la: `sunt:` → `sunt;`

582. **48:38** (punct) colon before the dependent quoniam clause → ,
    **Apply:** `Jer.48.38` la: `omnēs:` → `omnēs,`

583. **48:39** (punct) after-? flag: ululāte begins a new sentence → capital (its colon announces the wail)
    **Apply:** `Jer.48.39` la: `ululāte:` → `Ululāte:`

584. **48:43** (punct) 4B et … et single words without commas
    **Apply:** `Jer.48.43` la: `Pavor,` → `Pavor`
    **Apply:** `Jer.48.43` la: `fovea,` → `fovea`

585. **48:44** (punct) colon between parallel clauses → ;; colon before the dependent quandoquidem → ,
    **Apply:** `Jer.48.44` la: `foveam:` → `foveam;`
    **Apply:** `Jer.48.44` la: `laqueō:` → `laqueō,`

586. **48:45** (punct) colon before the dependent quoniam clause → ,
    **Apply:** `Jer.48.45` la: `profugī:` → `profugī,`

587. **49:4** (punct) 2.5 capital after ? (new sentence)
    **Apply:** `Jer.49.4` la: `efflūxit` → `Efflūxit`

588. **49:7** (punct) 2.5 capital after ? (new question)
    **Apply:** `Jer.49.7` la: `periitne` → `Periitne`

589. **49:9** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.49.9` la: `racēmōs:` → `racēmōs;`

590. **49:10** (punct) 4B short et … et list without commas
    **Apply:** `Jer.49.10` la: `prōgeniē,` → `prōgeniē`
    **Apply:** `Jer.49.10` la: `cognātīs,` → `cognātīs`

591. **49:12** (punct) 2.5 capital after ? (the answer is a new sentence)
    **Apply:** `Jer.49.12` la: `nōn` → `Nōn`

592. **49:14** (punct) 2.2 speech with no inquit takes a colon
    **Apply:** `Jer.49.14` la: `est.` → `est:`

593. **49:18** (punct) no comma before et joining genitives of one noun; colon leading into nothing → ;
    **Apply:** `Jer.49.18` la: `Gomorræque,` → `Gomorræque`
    **Apply:** `Jer.49.18` la: `dēget:` → `dēget;`

594. **49:19** (punct) 2.2 colon → ;; 2.5 capitals after ? (separate questions)
    **Apply:** `Jer.49.19` la: `currat:` → `currat;`
    **Apply:** `Jer.49.19` la: `quis mēcum` → `Quis mēcum`
    **Apply:** `Jer.49.19` la: `quisnam` → `Quisnam`

595. **49:26** (punct) verse-final colon leading into nothing (27 incendamque) → ;
    **Apply:** `Jer.49.26` la: `Jōva:` → `Jōva;`

596. **49:30** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Jer.49.30` la: `Fugite:` → `Fugite;`
    **Apply:** `Jer.49.30` la: `magnopere:` → `magnopere;`

597. **49:32** (punct) verse-final colon (33 eritque) → ;
    **Apply:** `Jer.49.32` la: `Jōva:` → `Jōva;`

598. **49:36** (punct) verse-final colon (37 obteramque) → ;
    **Apply:** `Jer.49.36` la: `Elamītæ:` → `Elamītæ;`

599. **50:2** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Jer.50.2` la: `Bel:` → `Bel;`
    **Apply:** `Jer.50.2` la: `obtrītus:` → `obtrītus;`

600. **50:3** (punct) 4B tum … tum single words without comma
    **Apply:** `Jer.50.3` la: `hominibus,` → `hominibus`

601. **50:7** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.50.7` la: `hostēs,` → `hostēs`

602. **50:9** (punct) colon before the dependent relative → ,; verse-final colon (10 eritque) → ;
    **Apply:** `Jer.50.9` la: `ipsa:` → `ipsa,`
    **Apply:** `Jer.50.9` la: `rē:` → `rē;`

603. **50:11** (punct) 2.4 participle phrase marked off
    **Apply:** `Jer.50.11` la: `vōs` → `vōs,`

604. **50:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.50.14` la: `sagittāriī:` → `sagittāriī;`

605. **50:15** (punct) 2.2 colon → ; (the quoniam clause closed, a new command)
    **Apply:** `Jer.50.15` la: `est:` → `est;`

606. **50:16** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.50.16` la: `ūtentēs:` → `ūtentēs;`

607. **50:18** (punct) 2.2 colon before the oracle; no comma before -que/et joining objects of one verb
    **Apply:** `Jer.50.18` la: `Isrāēlītārum;` → `Isrāēlītārum:`
    **Apply:** `Jer.50.18` la: `rēgem, ejusque terram,` → `rēgem ejusque terram`
    **Apply:** `Jer.50.18` la: `rēgem, et` → `rēgem et`

608. **50:19** (punct) no comma before et joining two places of one verb
    **Apply:** `Jer.50.19` la: `montānīs,` → `montānīs`

609. **50:20** (punct) 2.3 ; before dependent quod → ,
    **Apply:** `Jer.50.20` la: `invenientur;` → `invenientur,`

610. **50:21** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Jer.50.21` la: `grassāre:` → `grassāre;`
    **Apply:** `Jer.50.21` la: `exscinde:` → `exscinde;`

611. **50:23** (punct) 2.4 no comma before the accusative and infinitive (as 49:25)
    **Apply:** `Jer.50.23` la: `est, ēlīsum` → `est ēlīsum`
    **Apply:** `Jer.50.23` la: `est, in` → `est in`

612. **50:25** (punct) 2.4 ablative absolute marked off; ; before nam
    **Apply:** `Jer.50.25` la: `suō` → `suō,`
    **Apply:** `Jer.50.25` la: `dēprōmpsit:` → `dēprōmpsit;`

613. **50:26** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `Jer.50.26` la: `fīnibus:` → `fīnibus;`
    **Apply:** `Jer.50.26` la: `vīvāria:` → `vīvāria;`

614. **50:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.50.27` la: `laniēnam:` → `laniēnam;`

615. **50:29** (punct) 2.2 colons leading into nothing → ;; the summons closed before the commands
    **Apply:** `Jer.50.29` la: `sagittāriī,` → `sagittāriī;`
    **Apply:** `Jer.50.29` la: `circuitum:` → `circuitum;`
    **Apply:** `Jer.50.29` la: `ēvādat:` → `ēvādat;`
    **Apply:** `Jer.50.29` la: `factīs:` → `factīs;`

616. **50:31** (punct) colon before dependent sīquidem → ,
    **Apply:** `Jer.50.31` la: `Jōva:` → `Jōva,`

617. **50:33** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.50.33` la: `injūria:` → `injūria;`

618. **50:35** (punct) verse-final colon in the gladiī series → ;
    **Apply:** `Jer.50.35` la: `sapientibus:` → `sapientibus;`

619. **50:36** (punct) 2.2 series of clauses → ;
    **Apply:** `Jer.50.36` la: `īnfatuandīs:` → `īnfatuandīs;`
    **Apply:** `Jer.50.36` la: `obterendīs:` → `obterendīs;`

620. **50:37** (punct) 2.2 series of clauses → ;
    **Apply:** `Jer.50.37` la: `effēminandō:` → `effēminandō;`
    **Apply:** `Jer.50.37` la: `dīripiendīs:` → `dīripiendīs;`

621. **50:38** (punct) colon before dependent quoniam → ,
    **Apply:** `Jer.50.38` la: `exsiccandīs:` → `exsiccandīs,`

622. **50:40** (punct) no comma before -que joining subjects; colon closing the ut clause → ,
    **Apply:** `Jer.50.40` la: `Gomorra,` → `Gomorra`
    **Apply:** `Jer.50.40` la: `Jōva:` → `Jōva,`

623. **50:43** (punct) 2.4 ablative absolute marked off
    **Apply:** `Jer.50.43` la: `fāmā` → `fāmā,`

624. **50:44** (punct) 2.2 colon → ;; 2.5 capitals after ? (as 49:19)
    **Apply:** `Jer.50.44` la: `currant:` → `currant;`
    **Apply:** `Jer.50.44` la: `quis mēcum` → `Quis mēcum`
    **Apply:** `Jer.50.44` la: `quisnam` → `Quisnam`

625. **51:6** (punct) colon before dependent quandoquidem → ,
    **Apply:** `Jer.51.6` la: `dēleāminī:` → `dēleāminī,`

626. **51:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.51.8` la: `est:` → `est;`

627. **51:9** (punct) 2.2 colon → ;; colon before dependent quoniam → ,
    **Apply:** `Jer.51.9` la: `est:` → `est;`
    **Apply:** `Jer.51.9` la: `proficīscāmur:` → `proficīscāmur,`

628. **51:10** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.51.10` la: `nostram:` → `nostram;`

629. **51:11** (punct) colon before dependent quoniam → ,
    **Apply:** `Jer.51.11` la: `animō:` → `animō,`

630. **51:14** (punct) 2.4 no comma before the accusative and infinitive (fore ut)
    **Apply:** `Jer.51.14` la: `ipsum,` → `ipsum`

631. **51:17** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.51.17` la: `īnscītiā:` → `īnscītiā;`

632. **51:24** (punct) 2.4 no comma between the indirect and direct object of one verb
    **Apply:** `Jer.51.24` la: `Chaldææ,` → `Chaldææ`

633. **51:25** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.51.25` la: `corrumpis:` → `corrumpis;`

634. **51:27** (punct) 2.4 no serial comma before et
    **Apply:** `Jer.51.27` la: `Minææ,` → `Minææ`

635. **51:28** (punct) colon inside a list of objects → ,; no comma before -que
    **Apply:** `Jer.51.28` la: `rēgēs:` → `rēgēs,`
    **Apply:** `Jer.51.28` la: `omnēs,` → `omnēs`

636. **51:31** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jer.51.31` la: `rēgī,` → `rēgī`

637. **51:33** (punct) apposition marked off (as r6–r7)
    **Apply:** `Jer.51.33` la: `Jōva` → `Jōva,`

638. **51:34** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Jer.51.34` la: `rēx:` → `rēx;`
    **Apply:** `Jer.51.34` la: `reddidit:` → `reddidit;`
    **Apply:** `Jer.51.34` la: `dēvorāvit:` → `dēvorāvit;`
    **Apply:** `Jer.51.34` la: `ingluviem:` → `ingluviem;`

639. **51:39** (punct) verse-final colon (40 dēdūcam) → ;
    **Apply:** `Jer.51.39` la: `Jōva:` → `Jōva;`

640. **51:41** (punct) 2.5 capital after ? (a second question)
    **Apply:** `Jer.51.41` la: `ergōne` → `Ergōne`

641. **51:49** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Jer.51.49` la: `Isrāēlītæ:` → `Isrāēlītæ;`

642. **51:50** (punct) vocative marked off; colon leading into nothing → ;
    **Apply:** `Jer.51.50` la: `armīs` → `armīs,`
    **Apply:** `Jer.51.50` la: `restantēs:` → `restantēs;`

643. **51:56** (punct) colon before dependent quandoquidem → ,
    **Apply:** `Jer.51.56` la: `arcubus:` → `arcubus,`

644. **51:59** (punct) 2.4 filiation marked off
    **Apply:** `Jer.51.59` la: `Saraiæ` → `Saraiæ,`

645. **51:62** (punct) quippe quī + subjunctive keeps a comma, not a colon
    **Apply:** `Jer.51.62` la: `dēgat:` → `dēgat,`

646. **52:1** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.52.1` la: `iniit:` → `iniit;`

647. **52:2** (punct) verse-final colon before dependent quoniam (52:3) → ,
    **Apply:** `Jer.52.2` la: `Jōācimus:` → `Jōācimus,`

648. **52:10** (punct) verse-final colon (11 tum) → ;
    **Apply:** `Jer.52.10` la: `trucīdāvit:` → `trucīdāvit;`

649. **52:13** (punct) 4B et … et short list without commas (as 2 Kgs 25:9)
    **Apply:** `Jer.52.13` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `Jer.52.13` la: `rēgiam,` → `rēgiam`

650. **52:22** (punct) no comma before et joining two ablatives of ōrnātō; colon leading into nothing → ;
    **Apply:** `Jer.52.22` la: `opere,` → `opere`
    **Apply:** `Jer.52.22` la: `æreīs:` → `æreīs;`

651. **52:33** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Jer.52.33` la: `vestīmentīs:` → `vestīmentīs;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

652. **1:11** (para) 2.7 change of speaker: \p before Cui ego
    **Apply:** `Jer.1.11` la: `“Jēremīā?”` → `“Jēremīā?” \p`

653. **1:13** (para) 2.7 change of speaker: \p before Cui ego
    **Apply:** `Jer.1.13` la: `inquit.` → `inquit. \p`

654. **1:14** (para) 2.7 change of speaker (God answers Jeremiah): \p
    **Apply:** `Jer.1.14` la: `\v 14` → `\p \v 14`

655. **11:5** (para) 2.7 change of speaker: \p before Jeremiah's reply
    **Apply:** `Jer.11.5` la: `est.` → `est. \p`

656. **14:14** (para) 2.7 change of speaker: God answers
    **Apply:** `Jer.14.14` la: `\v 14` → `\p \v 14`

657. **36:18** (para) 2.7 change of speaker: Baruch's direct reply to the officials' reported question (36:17)
    **Apply:** `Jer.36.18` la: `\v 18` → `\p \v 18`

658. **36:19** (para) 2.7 change of speaker: the officials answer Baruch
    **Apply:** `Jer.36.19` la: `\v 19` → `\p \v 19`

659. **37:17** (para) 2.7 change of speaker: Jeremiah's direct reply to the king's reported question
    **Apply:** `Jer.37.17` la: `effātum.` → `effātum. \p`

660. **38:16** (para) 2.7 change of speaker
    **Apply:** `Jer.38.16` la: `\v 16` → `\p \v 16`

661. **42:5** (para) 2.7 change of speaker
    **Apply:** `Jer.42.5` la: `\v 5` → `\p \v 5`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

**Recommendation (Claude, 2026-12-16):** accept all 85. They follow the patterns accepted in Psalms–Isaiah: brackets round clauses the sentence needs become commas; one question where the Hebrew asks one; ! after *heu*, *hei*, *ō quam*, exclamatory *ut* and *quam*; `\m` → `\p` at the chapters' starts (1738's ¶); a paragraph at a change of speaker or where the NRSVue breaks, placed at the start of Castellio's sentence. Names: *Tōphet* throughout (7:31, 7:32, 19:12, 19:14), as 2 Kgs 23:10 settled it, where 1738 prints *Topheth* and *Tophet* by turns; 46:25 *Minoanam* capitalized, as 1554 prints it (canvas 474, image seen).

Words checked and kept: 4:11 *ēvellendum* (1738 *ventilandum aut euellendum*, his rendering); 7:21 *legite* (1750 the same); 10:16 *cum quibus* (1750 the same); 18:20 *cavent* and 20:17 *necāveris* (1750 the same); 38:27 *audīssent*; 48:6 *similēs futūræ* (1554 canvas 475, image seen). The 10:11 note's *ex ejus annotātiōne* is right: 1738's Latin is Castellio's annotation (phase-2 notes §E.1). Slips corrected from 1554's page images (`data/review/audit/Jer/rz.md`): 19:11 *istum* (1738 *iustum*; canvas 458) and 32:38 *ipsī* (1738 *ipse*; canvas 466); `text/orig/` keeps 1738's misprints.

662. **2:10** (punct) 2.3 ; before the dependent an-clause (second indirect question after vidēte) → , (or none, as before an?)
    **Apply:** `Jer.2.10` la: `hujusmodī;` → `hujusmodī,`

663. **2:11** (punct) paren: brackets round the concessive clause → commas; ; before et tamen, where the indirect question ends and the main clause (indicative permūtāvit) begins
    **Apply:** `Jer.2.11` la: `(quamvīs` → `quamvīs`
    **Apply:** `Jer.2.11` la: `sint,)` → `sint;`

664. **2:35** (punct) 2.1 īramque … āvertendam continues the same question (dīcis): one ?; alternative: keep two and capitalize Īramque
    **Apply:** `Jer.2.35` la: `īnsontem?` → `īnsontem,`

665. **3:1** (punct) 2.2 Sīc accipe leads up to the case that follows: comma → colon; the colon closing the sī clause → ,; the colon closing the cum clauses → ,
    **Apply:** `Jer.3.1` la: `accipe,` → `accipe:`
    **Apply:** `Jer.3.1` la: `virī:` → `virī,`
    **Apply:** `Jer.3.1` la: `sīs:` → `sīs,`

666. **3:7** (punct) paren: brackets round the postquam clause nested in the ablative absolute mē … hortante → commas
    **Apply:** `Jer.3.7` la: `(postquam` → `postquam`
    **Apply:** `Jer.3.7` la: `omnia,)` → `omnia,`

667. **3:13** (punct) 2.2 colon leads nowhere: neque … estis goes on with the acknowledgement (dum clause) → ,; or ; as a main clause
    **Apply:** `Jer.3.13` la: `arboribus:` → `arboribus,`

668. **3:14** (punct) 2.4 vocative marked off; ; before nam; apposition marītus vester marked off; no comma before et joining the two objects or between object and verb
    **Apply:** `Jer.3.14` la: `Redīte` → `Redīte,`
    **Apply:** `Jer.3.14` la: `Jōva:` → `Jōva;`
    **Apply:** `Jer.3.14` la: `ego` → `ego,`
    **Apply:** `Jer.3.14` la: `cīvitātibus,` → `cīvitātibus`
    **Apply:** `Jer.3.14` la: `bīnōs,` → `bīnōs`
    **Apply:** `Jer.3.14` la: `nātiōnibus,` → `nātiōnibus`

669. **3:16** (punct) ruling 4B: nec … nec list of short verb phrases without commas (edge: they are clauses)
    **Apply:** `Jer.3.16` la: `veniet,` → `veniet`
    **Apply:** `Jer.3.16` la: `recolētur,` → `recolētur`
    **Apply:** `Jer.3.16` la: `dēsīderābitur,` → `dēsīderābitur`

670. **3:22** (punct) 2.4 vocative marked off; two asyndetic main clauses → ;; the colon before the people's reply (a change of speaker, after \b) → .
    **Apply:** `Jer.3.22` la: `Redīte` → `Redīte,`
    **Apply:** `Jer.3.22` la: `dēfectōrēs,` → `dēfectōrēs;`
    **Apply:** `Jer.3.22` la: `dēfectiōnēs:` → `dēfectiōnēs.`

671. **4:13** (punct) 2.2 colon before the cry → .; 2.1 ! after the exclamation opened by hei (edge)
    **Apply:** `Jer.4.13` la: `aquilæ:` → `aquilæ.`
    **Apply:** `Jer.4.13` la: `hei` → `Hei`
    **Apply:** `Jer.4.13` la: `periimus.` → `periimus!`

672. **4:31** (punct) 2.1 ! for the cry opened by hei (edge)
    **Apply:** `Jer.4.31` la: `interfectōribus.”` → `interfectōribus!”`

673. **5:19** (punct,quote) paren: dīcēs iīs as the speech tag, quotation closed round it (no conjunction-comma before the ablative absolute after Quemadmodum); the colon after the sī clause → , as the tag introduces the speech
    **Apply:** `Jer.5.19` la: `vester: “Quemadmodum,` → `vester, “Quemadmodum`
    **Apply:** `Jer.5.19` la: `mē, (dīcēs iīs) diīs` → `mē,” dīcēs iīs, “diīs`

674. **5:22** (punct) 2.1 the relative quī … superāre belongs to the question (mē … quī posuī): one ? at its end (alternative: Quī as a new sentence, but it has no main verb)
    **Apply:** `Jer.5.22` la: `tremētis?` → `tremētis,`
    **Apply:** `Jer.5.22` la: `superāre.` → `superāre?`

675. **6:10** (punct) 2.1 the cum clauses have no main clause of their own: the question runs to the verse end (one ?); no comma after cum before the participle phrases; colon between them → ,
    **Apply:** `Jer.6.10` la: `audiant?` → `audiant,`
    **Apply:** `Jer.6.10` la: `cum, aurēs` → `cum aurēs`
    **Apply:** `Jer.6.10` la: `nequeant:` → `nequeant,`
    **Apply:** `Jer.6.10` la: `cum, Jōvæ` → `cum Jōvæ`
    **Apply:** `Jer.6.10` la: `iīs.` → `iīs?`

676. **7:9** (punct) 2.2 verse-final colon before et posteā venītis (the question 7:9–10 goes on) → ,
    **Apply:** `Jer.7.9` la: `ignōtōs:` → `ignōtōs,`

677. **7:11** (punct) paren: brackets round the aside ut sciātis → commas
    **Apply:** `Jer.7.11` la: `(ut sciātis,)` → `ut sciātis,`

678. **7:14** (punct) paren: brackets round the two relative clauses (clauses the sentence holds) → commas
    **Apply:** `Jer.7.14` la: `(quæ` → `quæ`
    **Apply:** `Jer.7.14` la: `cōnfīditis,)` → `cōnfīditis,`
    **Apply:** `Jer.7.14` la: `(quem` → `quem`
    **Apply:** `Jer.7.14` la: `majōribus,)` → `majōribus,`

679. **7:29** (punct) 2.2 colon before the dependent quoniam clause → ,; the verse-final ; before 7:30's second quoniam clause → ,
    **Apply:** `Jer.7.29` la: `næniam:` → `næniam,`
    **Apply:** `Jer.7.29` la: `sævit;` → `sævit,`

680. **7:30** (para,punct) 2.7 the \p falls inside Castellio's sentence (7:29–31, the quoniam clauses hang on 7:29): removed (the NRSVue breaks at 30, but the sentence decides; 7:32 keeps its \p); 2.4 attributive participle ā mē dēnōminātā without commas (as 7:10)
    **Apply:** `Jer.7.30` la: `\p \v 30` → `\v 30`
    **Apply:** `Jer.7.30` la: `æde,` → `æde`
    **Apply:** `Jer.7.30` la: `dēnōminātā,` → `dēnōminātā`

681. **7:31** (punct,form) ruling 4B: neque … neque with two short clauses, no comma (edge: clauses); name: one form for the name, as 2 Kgs 23:10 *Tōphet* (names reader, 2026-11-23; Jeremiah's names in 2 Kings' forms); 1738 prints *Topheth*/*Tophet* by turns (7:31–32 *Topheth*, 19:6, 19:11, 19:13 *Tophet-*, 19:12, 19:14 *Topheth-*), 1554 19:11 *Tophetho* (Claude)
    **Apply:** `Jer.7.31` la: `Tōpheth,` → `Tōphet,`
    **Apply:** `Jer.7.31` la: `jussī,` → `jussī`

682. **7:32** (punct,form) 2.4 no comma before aut joining two names; 2.2 colon leads nowhere → ;; name: one form for the name, as 2 Kgs 23:10 *Tōphet* (names reader, 2026-11-23; Jeremiah's names in 2 Kings' forms); 1738 prints *Topheth*/*Tophet* by turns (7:31–32 *Topheth*, 19:6, 19:11, 19:13 *Tophet-*, 19:12, 19:14 *Topheth-*), 1554 19:11 *Tophetho* (Claude)
    **Apply:** `Jer.7.32` la: `Tōpheth,` → `Tōphet`
    **Apply:** `Jer.7.32` la: `cædis:` → `cædis;`
    **Apply:** `Jer.7.32` la: `Tōpheth pēnūriā` → `Tōphet pēnūriā`

683. **8:16** (punct) 2.4 no comma before et joining the two objects of comēsūrī (the headless relative closed by the comma after eā)
    **Apply:** `Jer.8.16` la: `regiōnem,` → `regiōnem`

684. **9:12** (punct) 2.4 no comma after et before the nested quod clause (high); edge: quamobrem perierit is an indirect question hanging on ēnūntiet (subjunctive), so one question to the verse end
    **Apply:** `Jer.9.12` la: `et,` → `et`
    **Apply:** `Jer.9.12` la: `ēnūntiet?` → `ēnūntiet,`
    **Apply:** `Jer.9.12` la: `peragret.` → `peragret?`

685. **9:19** (punct) colon before speech (high); edge: ut = how! exclamations (rule 2.1), the causal quī relīquerimus attached to the second
    **Apply:** `Jer.9.19` la: `vōx;` → `vōx:`
    **Apply:** `Jer.9.19` la: `periimus?` → `periimus!`
    **Apply:** `Jer.9.19` la: `ut` → `Ut`
    **Apply:** `Jer.9.19` la: `ignōminiā?` → `ignōminiā,`
    **Apply:** `Jer.9.19` la: `exāctī?”` → `exāctī!”`

686. **11:4** (punct) paren: brackets round the cum clause → commas
    **Apply:** `Jer.11.4` la: `(cum` → `cum`
    **Apply:** `Jer.11.4` la: `ēdūxissem,)` → `ēdūxissem,`

687. **11:19** (punct) 2.4 no comma before the accusative and infinitive (high); edge: the plotters' speech, introduced by nothing, takes a colon
    **Apply:** `Jer.11.19` la: `intellegēbam,` → `intellegēbam`
    **Apply:** `Jer.11.19` la: `mōlīrī.` → `mōlīrī:`

688. **12:4** (punct) 2.4 no comma before the accusative and infinitive (high); edge: the quoniam clause gives the cause inside the question, one ? at the verse end
    **Apply:** `Jer.12.4` la: `cōnsūmptīs?` → `cōnsūmptīs,`
    **Apply:** `Jer.12.4` la: `negant,` → `negant`
    **Apply:** `Jer.12.4` la: `exitum.` → `exitum?`

689. **13:20** (punct) 2.1 tuī decoris ovēs is in apposition to grex, the same question: one ? (alternative: capital Tuī)
    **Apply:** `Jer.13.20` la: `grex?` → `grex,`

690. **13:21** (punct) 2.1 the causal relative quæ … docuerīs belongs to the question Quid dīcēs: one ?, then Nōnne begins a new question
    **Apply:** `Jer.13.21` la: `animadvertet?` → `animadvertet,`
    **Apply:** `Jer.13.21` la: `præcipuōs:` → `præcipuōs?`
    **Apply:** `Jer.13.21` la: `nōnne` → `Nōnne`

691. **13:27** (punct) vocative marked off (high); edge: ! after the hei cry, colons leading nowhere become sentence ends
    **Apply:** `Jer.13.27` la: `videō:` → `videō.`
    **Apply:** `Jer.13.27` la: `hei tibi Hierosolyma:` → `Hei tibi, Hierosolyma!`
    **Apply:** `Jer.13.27` la: `deinceps` → `Deinceps`

692. **14:8** (punct) 2.4 no comma before et joining two vocative nouns (high); edge: quasique … viātor continues the same question, one ?
    **Apply:** `Jer.14.8` la: `spēs,` → `spēs`
    **Apply:** `Jer.14.8` la: `terrā?` → `terrā,`

693. **14:9** (punct) 2.1 the cum tamen clause belongs to the question: one ? at its end
    **Apply:** `Jer.14.9` la: `mīles?` → `mīles,`
    **Apply:** `Jer.14.9` la: `dēnōminātōs.` → `dēnōminātōs?`

694. **14:10** (punct) paren: brackets round the relative clause → commas
    **Apply:** `Jer.14.10` la: `(cui` → `cui`
    **Apply:** `Jer.14.10` la: `placent,)` → `placent,`

695. **14:19** (punct) 2.5 capital after ? (high); edge: the subjunctives cōnsequāmur, sit continue the ut clause, one question to the verse end; no comma after the phrase
    **Apply:** `Jer.14.19` la: `cūr` → `Cūr`
    **Apply:** `Jer.14.19` la: `careāmus?` → `careāmus,`
    **Apply:** `Jer.14.19` la: `cōnsequāmur?` → `cōnsequāmur,`
    **Apply:** `Jer.14.19` la: `tempore,` → `tempore`

696. **14:21** (punct) 2.4 no comma after ut before the nested clause (high); edge: brackets round tuī nōminis grātiā → commas
    **Apply:** `Jer.14.21` la: `(tuī` → `tuī`
    **Apply:** `Jer.14.21` la: `grātiā,)` → `grātiā,`
    **Apply:** `Jer.14.21` la: `ut,` → `ut`

697. **15:9** (punct) 2.2 colons → ; (high); edge: ; before et eōrum reliquiās, where the subject turns from the mother to God (or a full stop and Et)
    **Apply:** `Jer.15.9` la: `exhālat:` → `exhālat;`
    **Apply:** `Jer.15.9` la: `diē:` → `diē;`
    **Apply:** `Jer.15.9` la: `turpiter,` → `turpiter;`

698. **15:10** (punct) edge: ! after the Hei mihi exclamation (as r2 10:19), the colon leading nowhere, Quī then a capital; 4B neque … neque short members (high)
    **Apply:** `Jer.15.10` la: `peperistī:` → `peperistī!`
    **Apply:** `Jer.15.10` la: `quī` → `Quī`
    **Apply:** `Jer.15.10` la: `sim,` → `sim`

699. **15:18** (punct) edge, after-? flags: adeōque … renuat goes on with the cūr question (the Hebrew asks one question) and dum … es is a dependent clause that cannot stand alone, so one ? at the end; the alternative is capitals Adeōque and Dum
    **Apply:** `Jer.15.18` la: `continuō?` → `continuō,`
    **Apply:** `Jer.15.18` la: `renuat?` → `renuat,`
    **Apply:** `Jer.15.18` la: `es.` → `es?`

700. **16:19** (punct) edge: the colon after the vocative address leads into nothing → , (a vocative is marked off by commas); alternatively ;
    **Apply:** `Jer.16.19` la: `perfugium:` → `perfugium,`

701. **17:22** (punct) edge: ; before the relative quī (17:23) → , (2.3); the alternative is a full stop and Quī as a connective, as the NRSVue begins a new sentence
    **Apply:** `Jer.17.22` la: `majōribus;` → `majōribus,`

702. **18:1** (para,punct) 2.4 relative clause marked off, as 21:1 (high); edge: \m → \p at the chapter's start (1738 ¶; 16:1, 19:1, 21:1 begin \p)
    **Apply:** `Jer.18.1` la: `\m \v 1 Sermō` → `\p \v 1 Sermō,`

703. **18:6** (punct) edge, after-? flag: the vocative and inquit belong to the question (as the Hebrew), so ? after Jōva and Quī quidem begins the next sentence; relative quod … crēta marked off; the alternative keeps ? after iste and capitalizes Domus
    **Apply:** `Jer.18.6` la: `iste?` → `iste,`
    **Apply:** `Jer.18.6` la: `Jōva: quī quidem` → `Jōva? Quī quidem,`

704. **18:13** (punct) edge: ! after the exclamatory quam (how wickedly) clause (2.1)
    **Apply:** `Jer.18.13` la: `Isrāēl.` → `Isrāēl!`

705. **19:12** (form) name: one form for the name, as 2 Kgs 23:10 *Tōphet* (names reader, 2026-11-23; Jeremiah's names in 2 Kings' forms); 1738 prints *Topheth*/*Tophet* by turns (7:31–32 *Topheth*, 19:6, 19:11, 19:13 *Tophet-*, 19:12, 19:14 *Topheth-*), 1554 19:11 *Tophetho*
    **Apply:** `Jer.19.12` la: `Tōphethī,` → `Tōphetī,`

706. **19:14** (form) name: one form for the name, as 2 Kgs 23:10 *Tōphet* (names reader, 2026-11-23; Jeremiah's names in 2 Kings' forms); 1738 prints *Topheth*/*Tophet* by turns (7:31–32 *Topheth*, 19:6, 19:11, 19:13 *Tophet-*, 19:12, 19:14 *Topheth-*), 1554 19:11 *Tophetho*
    **Apply:** `Jer.19.14` la: `Tōphethō` → `Tōphetō`

707. **21:9** (punct) 2.2 colon (contrast) → ; (high); edge, paren flag: the brackets round the relative clause become commas
    **Apply:** `Jer.21.9` la: `moriētur:` → `moriētur;`
    **Apply:** `Jer.21.9` la: `(quī` → `quī`
    **Apply:** `Jer.21.9` la: `obsident,)` → `obsident,`

708. **22:16** (punct) no comma before the infinitive (high); edge: colon → ; (or a full stop and Hoc)
    **Apply:** `Jer.22.16` la: `erat:` → `erat;`
    **Apply:** `Jer.22.16` la: `est,` → `est`

709. **22:23** (punct) edge: ō quam exclaims (ironic), ! for ?
    **Apply:** `Jer.22.23` la: `dolor?` → `dolor!`

710. **22:26** (punct) 4B et … et; no comma after et before the nested relative, closed by a comma; verse-final colon → , (22:27 nec … reditūrōs pairs with moritūrōs); edge: the comma after peperit reads oddly before mātrem (alternative: keep Castellio's commas round quæ tē peperit)
    **Apply:** `Jer.22.26` la: `tē, et,` → `tē et`
    **Apply:** `Jer.22.26` la: `mātrem,` → `mātrem`
    **Apply:** `Jer.22.26` la: `moritūrōs:` → `moritūrōs,`

711. **22:28** (punct) after-? flag: aut (alternative) stays lowercase; edge: Ut begins an indignant question of its own (capital), or it hangs on the question before (one ? after displiceat removed)
    **Apply:** `Jer.22.28` la: `ut trānsferātur` → `Ut trānsferātur`

712. **23:1** (punct) edge: ! after the heu exclamation, inquit lowercase as a tag
    **Apply:** `Jer.23.1` la: `dissipātis,` → `dissipātis!`

713. **23:18** (punct) after-? flags: Quis takes a capital (high); edge: adfuit … audīvit one question with one subject (the Hebrew's one question), so one ?; alternative Ejusque with a capital
    **Apply:** `Jer.23.18` la: `cōnsiliō?` → `cōnsiliō,`
    **Apply:** `Jer.23.18` la: `quis` → `Quis`

714. **23:23** (punct) edge: one question (-ne … ac nōn), inquit inside it; the colon leading nowhere goes
    **Apply:** `Jer.23.23` la: `ego?` → `ego,`
    **Apply:** `Jer.23.23` la: `Jōva:` → `Jōva,`

715. **23:24** (punct) edge: colon after the tag leads nowhere → full stop, Quasi vērō a new (ironic) sentence; alternative ;
    **Apply:** `Jer.23.24` la: `Jōva: quasi` → `Jōva. Quasi`

716. **23:33** (punct) after-? flag 1: ecquæ sint is an indirect question (subjunctive after quæsierit), loses ? (high); flag 2, edge: Cum with a capital (an elliptical answer of its own)
    **Apply:** `Jer.23.33` la: `minæ? dīcēs` → `minæ, dīcēs`
    **Apply:** `Jer.23.33` la: `cum` → `Cum`

717. **24:1** (punct) 4B et … et (high); edge: verse-final colon before the relative quārum (24:2) → , (alternative: full stop and Quārum)
    **Apply:** `Jer.24.1` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `Jer.24.1` la: `fabrōs,` → `fabrōs`
    **Apply:** `Jer.24.1` la: `dēportāvit:` → `dēportāvit,`

718. **25:1** (para,punct) apposition marked off (high); edge: \m → \p at the chapter's start (1738 ¶, NRSVue 1; as r3 18:1)
    **Apply:** `Jer.25.1` la: `\m \v 1` → `\p \v 1`
    **Apply:** `Jer.25.1` la: `Jōācimī` → `Jōācimī,`

719. **25:32** (para) edge: \m → \p at the new oracle formula (NRSVue breaks at 32; 25:31 ends with inquit Jōva)
    **Apply:** `Jer.25.32` la: `\m \v 32` → `\p \v 32`

720. **26:1** (para,punct) apposition marked off (high); edge: \m → \p at the chapter's start (1738 ¶, NRSVue 1)
    **Apply:** `Jer.26.1` la: `\m \v 1` → `\p \v 1`
    **Apply:** `Jer.26.1` la: `Jōācimī` → `Jōācimī,`

721. **27:1** (note,para,punct) note flags: the note moves before the comma, at its word (high); edge: \m → \p at the chapter's start (1738 ¶, NRSVue 1)
    **Apply:** `Jer.27.1` la: `\m \v 1` → `\p \v 1`
    **Apply:** `Jer.27.1` la: `Jōācimī,\f` → `Jōācimī\f`
    **Apply:** `Jer.27.1` la: `28:1.\f*` → `28:1.\f*,`

722. **27:4** (punct) edge: the full stops run the frame into the message; colons announce it (dēs: sīc dīcit …: vōs …), the oracle lowercase by the book's convention
    **Apply:** `Jer.27.4` la: `dēs. Sīc` → `dēs: sīc`
    **Apply:** `Jer.27.4` la: `Isrāēlītārum. Vōs` → `Isrāēlītārum: vōs`

723. **29:2** (punct) verse-final colon before the relative quam epistulam (29:3) → , (the heading noun with two relatives); or . and Quam
    **Apply:** `Jer.29.2` la: `ēmigrāverant:` → `ēmigrāverant,`

724. **29:28** (punct) after ? (29:27) the relative begins a new sentence (relative connective; NRSVue new sentence), edge; no comma before the infinitive (high)
    **Apply:** `Jer.29.28` la: `quī` → `Quī`
    **Apply:** `Jer.29.28` la: `significāverit,` → `significāverit`

725. **29:31** (punct) paren: Castellio brackets the gentilic the Hebrew lacks here; commas as an apposition (edge; or keep his brackets); colon after the quoniam clause before its main clause (29:32) → , (high)
    **Apply:** `Jer.29.31` la: `Semeiās (Nehelamita,)` → `Semeiās, Nehelamita,`
    **Apply:** `Jer.29.31` la: `fīdūciam:` → `fīdūciam,`

726. **30:7** (punct) after-? flag: Heu quanta quamque … exclaims → !; Ex quō a new sentence (relative connective, the Hebrew's new clause); no comma before et (shared est)
    **Apply:** `Jer.30.7` la: `diēs,` → `diēs`
    **Apply:** `Jer.30.7` la: `Jācōbēō?` → `Jācōbēō!`
    **Apply:** `Jer.30.7` la: `ex` → `Ex`

727. **31:25** (punct) God's speech ends here; 31:26 is the prophet's own remark (NRSVue new paragraph at 26)
    **Apply:** `Jer.31.25` la: `replēbō,` → `replēbō.`

728. **31:26** (punct,para) the prophet's remark as its own sentence and paragraph (NRSVue 26), its sum understood
    **Apply:** `Jer.31.26` la: `\v 26 ad` → `\p \v 26 Ad`

729. **32:6** (punct) no comma before the acc. and inf. of 32:7; ita … announces it: colon (or nothing)
    **Apply:** `Jer.32.6` la: `est,` → `est:`

730. **33:14** (quote) the speech (opened 33:2, reopened 33:12) runs on to 33:18; a new stanza after prose reopens “ (edge; 33:17 \m left)
    **Apply:** `Jer.33.14` la: `Tempus` → `“Tempus`

731. **33:24** (punct) after-? flag: one question (Vidēsne … ?) whose content is what they say; utque … continues the indirect question; the final ? stays
    **Apply:** `Jer.33.24` la: `dictitent?` → `dictitent:`
    **Apply:** `Jer.33.24` la: `repudiāsse:` → `repudiāsse,`

732. **35:14** (form,punct) S (high): Jōnādābī as Jōnādābus 35:6, Jōnādābō 35:8, and 2 Sam/2 Kgs; edge: the question et vōs …? as its own sentence; no comma before et sharing mihi
    **Apply:** `Jer.35.14` la: `Jōnādabī,` → `Jōnādābī,`
    **Apply:** `Jer.35.14` la: `obsequentēs: et` → `obsequentēs. Et`
    **Apply:** `Jer.35.14` la: `admonentī, et` → `admonentī et`

733. **38:20** (para,punct) 2.7 change of speaker (high); edge: a new sentence after inquit, the first sentence complete (else inquit Jēremīās, “audī)
    **Apply:** `Jer.38.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Jer.38.20` la: `Jēremīās: “audī` → `Jēremīās. “Audī`

734. **42:4** (para,punct) 2.7 change of speaker and colon before ac → ; (high); edge: a new sentence after inquit (else inquit, “ego)
    **Apply:** `Jer.42.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Jer.42.4` la: `inquit: “ego,` → `inquit. “Ego,`
    **Apply:** `Jer.42.4` la: `ōrābō:` → `ōrābō;`

735. **42:18** (para,punct) 2.3 ; before ita after the quemadmodum clause → , (high); edge: a paragraph at the NRSVue's break, the speech reopening with “ (42:17 left open)
    **Apply:** `Jer.42.18` la: `\v 18 Sīc` → `\p \v 18 “Sīc`
    **Apply:** `Jer.42.18` la: `Hierosolymītānōs;` → `Hierosolymītānōs,`

736. **43:7** (para) 2.7 NRSVue breaks at 43:8 (the word at Tahpanhes); the break goes to the start of Castellio's sentence in 43:7 (inline \p)
    **Apply:** `Jer.43.7` la: `obœdientēs.` → `obœdientēs. \p`

737. **44:15** (punct) paren flag: brackets round a relative clause the sentence needs → commas; no comma before the accusative and infinitive
    **Apply:** `Jer.44.15` la: `(quī sciēbant,` → `quī sciēbant`
    **Apply:** `Jer.44.15` la: `diīs,)` → `diīs,`

738. **45:4** (punct,quote) capital after 45:3's full stop; colons → ; and , (vidēlicet apposition) and verse-final .; edge: inner ‘…’ added for the message to be said (NRSVue quotes 45:4–5; as 43:10 ‘Sīc dīcit …’), closing at 45:5
    **Apply:** `Jer.45.4` la: `sīc eī` → `Sīc eī`
    **Apply:** `Jer.45.4` la: `sīc dīcit` → `‘Sīc dīcit`
    **Apply:** `Jer.45.4` la: `dēstruam:` → `dēstruam;`
    **Apply:** `Jer.45.4` la: `ēruam;` → `ēruam,`
    **Apply:** `Jer.45.4` la: `terram:` → `terram.`

739. **45:5** (punct,quote) capital after 45:4's full stop; ; before nam; participle phrase marked off; edge: inner quotation closed (with 45:4)
    **Apply:** `Jer.45.5` la: `et tū` → `Et tū`
    **Apply:** `Jer.45.5` la: `pete,` → `pete;`
    **Apply:** `Jer.45.5` la: `ego` → `ego,`
    **Apply:** `Jer.45.5` la: `vādēs.”` → `vādēs.’”`

740. **46:5** (punct) after-? flags: one question under videō, one ? at its end (edge); no comma before the infinitive capessere
    **Apply:** `Jer.46.5` la: `pavidōs?` → `pavidōs,`
    **Apply:** `Jer.46.5` la: `cēdentēs?` → `cēdentēs,`
    **Apply:** `Jer.46.5` la: `cæsōs,` → `cæsōs`

741. **46:25** (punct,form) 4B tum … tum short phrases without comma; no comma between the complements and the verb; *Minoanam* capital, an adjective of the place No (Hebrew מִנֹּא, "from No"): 1554 prints *turbam Minoanam* (canvas 474, page image seen, crop jer46_25-1554.jpg); 1738 lowercase; macrons left unmarked, no source knows the form (Claude)
    **Apply:** `Jer.46.25` la: `minoanam,` → `Minoanam,`
    **Apply:** `Jer.46.25` la: `Pharaōnem,` → `Pharaōnem`
    **Apply:** `Jer.46.25` la: `eī,` → `eī`

742. **48:26** (punct) verse-final colon → . ; 48:27's ironic nisi forte begins a sentence (edge, with 48:27)
    **Apply:** `Jer.48.26` la: `lūdibriō:` → `lūdibriō.`

743. **48:27** (punct) capital after 48:26's full stop; ; before the dependent quasi phrase → , (edge, with 48:26)
    **Apply:** `Jer.48.27` la: `nisi` → `Nisi`
    **Apply:** `Jer.48.27` la: `lūdibriō;` → `lūdibriō,`

744. **48:46** (punct) colon before quoniam → ,; 4B et … et without comma; edge: ! after the exclamation Hei tibi and a new sentence (a comma splice now)
    **Apply:** `Jer.48.46` la: `Mōabīta,` → `Mōabīta!`
    **Apply:** `Jer.48.46` la: `periit` → `Periit`
    **Apply:** `Jer.48.46` la: `populus:` → `populus,`
    **Apply:** `Jer.48.46` la: `captīvī,` → `captīvī`

745. **51:5** (punct) edge: Deō suō Jōvā armipotente is the ablative of separation completing viduātī (not an ablative absolute): no comma between verb and complement?
    **Apply:** `Jer.51.5` la: `Jūdæī,` → `Jūdæī`

746. **52:17** (para,punct) no comma before -que/et in a list (as 2 Kgs 25:13), high; edge: paragraph at the temple's bronze, where the NRSVue breaks
    **Apply:** `Jer.52.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Jer.52.17` la: `aēneās, basēsque,` → `aēneās basēsque`
