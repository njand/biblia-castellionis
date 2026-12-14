# 1Sam: the final audit's changes

Built by `python -m pipeline audit 1Sam --proposals` from the readers' verses (`data/review/audit/1Sam/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **4:18** (slip,punct) slip: *in deorsum* (1738) → *in dorsum*, backward, as 1573 prints (MDZ search, "de ſella in dorſum delapſus"), Wikisource *in dorsum* and the Hebrew אֲחֹרַנִּית; 1738 alone has *deorsum*, which does not construe after *in* (Claude, 2026-12-13); 2.2 colon before quippe (a reason carried by the particle, as nam/enim) → ;; as before nam/enim
    **Apply:** `1Sam.4.18` la: `deorsum` → `dorsum`
    **Apply:** `1Sam.4.18` la: `est:` → `est;`

2. **17:9** (slip,punct) slip: *vīctum* → *victum*, the participle of *vincō* (short i; the macron tool: victum ← vincō, vīctum ← vīvō), as 23:2 *victūrum* (Claude, 2026-12-13); 2.4 participle phrase marked off both sides
    **Apply:** `1Sam.17.9` la: `vīctum` → `victum`
    **Apply:** `1Sam.17.9` la: `vōs` → `vōs,`

3. **17:50** (slip,note) slip: *vīctum* → *victum*, the participle of *vincō* (short i; the macron tool: victum ← vincō, vīctum ← vīvō), as 23:2 *victūrum* (Claude, 2026-12-13); note before its punctuation
    **Apply:** `1Sam.17.50` la: `vīctum,` → `victum,`
    **Apply:** `1Sam.17.50` la: `necat.\f` → `necat\f`
    **Apply:** `1Sam.17.50` la: `frātrem.\f*` → `frātrem.\f*.`

4. **19:19** (slip) S: nūntiāta → nūntiātā, ablative absolute with Quā rē (1738 nuntiata unmarked)
    **Apply:** `1Sam.19.19` la: `nūntiāta,` → `nūntiātā,`

5. **21:4** (slip,para) S: modō → modo, the adverb (sī modo 24 times in the text; Gaffiot modo); 2.7 change of speaker
    **Apply:** `1Sam.21.4` la: `\v 4` → `\p \v 4`
    **Apply:** `1Sam.21.4` la: `modō` → `modo`

6. **23:2** (slip,punct) S: vīctūrum → victūrum (vincō, Gaffiot victum; the text's victī, victus, victōria); 2.2 colon before enim → ;
    **Apply:** `1Sam.23.2` la: `īret: vīctūrum` → `īret; victūrum`

7. **25:10** (slip,punct) S: is nē → Isne (enclitic -ne of the question, 1738 is ne; Wikisource Isne; not the negative nē); 2.5 capitals after ?
    **Apply:** `1Sam.25.10` la: `quis` → `Quis`
    **Apply:** `1Sam.25.10` la: `is nē,` → `Isne,`

8. **25:12** (slip,punct) S: repetitō → repetītō (participle of repetō, Gaffiot repĕtītus; the macron-less form is the imperative); 2.4 participle phrase marked off
    **Apply:** `1Sam.25.12` la: `nūntiī repetitō` → `nūntiī, repetītō`

9. **26:7** (slip) S?: ostendunt ('they show') makes no sense with Saūlum … cubantem; Wikisource offendunt ('they find'), Hebrew וְהִנֵּה; reader read 1738 osten-/dunt (leaf 352, col 0, l. 26; vote re-): ſt vs ff, check the page Claude, 2026-12-13: read on 1738 leaf 352 (enlarged): *offen-|dunt*, ff ligature; 1573 *offendunt* (MDZ search); the read lines corrected, text/orig by 1sam-orig-fixes.md.
    **Apply:** `1Sam.26.7` la: `ostendunt` → `offendunt`

10. **28:14** (slip,para,punct) S: pænula → pænulā (ablative with amictus, "wrapped in a cloak"; macron lookup paenulā abl.); 2.7 change of speaker; 2.4 participle phrase marked off
    **Apply:** `1Sam.28.14` la: `\v 14` → `\p \v 14`
    **Apply:** `1Sam.28.14` la: `speciē?”` → `speciē?” \p`
    **Apply:** `1Sam.28.14` la: `pænula.”` → `pænulā.”`
    **Apply:** `1Sam.28.14` la: `Saūlus` → `Saūlus,`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

11. **14:51** (note) note opening flag: the note straight after its word, before the full stop (brief, notes)
    **Apply:** `1Sam.14.51` la: `fīlius.\f` → `fīlius\f`
    **Apply:** `1Sam.14.51` la: `genuit.\f*` → `genuit.\f*.`

12. **17:12** (note,punct) note before its punctuation; 2.4 no comma before et joining two predicates
    **Apply:** `1Sam.17.12` la: `habēbat,\f` → `habēbat\f`
    **Apply:** `1Sam.17.12` la: `septimus.\f*` → `septimus.\f*,`
    **Apply:** `1Sam.17.12` la: `senex,` → `senex`

13. **22:20** (note,punct) note before its punctuation (as 14:51, 17:12, 17:50); 2.4 participle phrase marked off
    **Apply:** `1Sam.22.20` la: `Abiāthāre,\f` → `Abiāthāre\f`
    **Apply:** `1Sam.22.20` la: `est.\f* quī` → `est.\f*, quī,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

14. **1:3** (punct) 2.4 no comma before -que joining two gerundive phrases under one ad
    **Apply:** `1Sam.1.3` la: `venerandum,` → `venerandum`

15. **1:4** (punct) 2.4 ablative absolute marked off; no comma before -que in the list of datives
    **Apply:** `1Sam.1.4` la: `Elcāna` → `Elcāna,`
    **Apply:** `1Sam.1.4` la: `suæ,` → `suæ`
    **Apply:** `1Sam.1.4` la: `omnibus, fīliābusque,` → `omnibus fīliābusque`

16. **1:7** (punct) 2.4 no comma after Ac before the nested cum clause
    **Apply:** `1Sam.1.7` la: `Ac,` → `Ac`

17. **1:9** (punct) 2.2 colon leads into nothing → ;; 2.4 no comma after et before the ablative absolute
    **Apply:** `1Sam.1.9` la: `surrēxit: et,` → `surrēxit; et`

18. **1:13** (punct) 2.2 verse-final colon leads into no speech (1:14 has its own inquit) → ;
    **Apply:** `1Sam.1.13` la: `est:` → `est;`

19. **1:15** (para,punct) 2.7 change of speaker (Hannah answers Eli); 2.4 no comma before aut joining two nouns
    **Apply:** `1Sam.1.15` la: `\v 15` → `\p \v 15`
    **Apply:** `1Sam.1.15` la: `pōta,` → `pōta`

20. **1:16** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.1.16` la: `numerō:` → `numerō;`

21. **1:17** (para,punct) 2.7 change of speaker; 2.2 colon joining two clauses → ;
    **Apply:** `1Sam.1.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Sam.1.17` la: `pāce:` → `pāce;`

22. **1:18** (para,punct) 2.7 change of speaker; 2.4 no comma between subject (mulier) and verb
    **Apply:** `1Sam.1.18` la: `\v 18` → `\p \v 18`
    **Apply:** `1Sam.1.18` la: `mulier,` → `mulier`

23. **1:21** (punct) 2.4 no comma before -que joining two gerundive phrases under one ad
    **Apply:** `1Sam.1.21` la: `faciendum,` → `faciendum`

24. **1:23** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `1Sam.1.23` la: `ablactāsset:` → `ablactāsset;`

25. **1:24** (punct) 2.4 no commas before et/atque joining short phrases under one verb; 2.2 verse-final colon → ; (1:25 mactāruntque)
    **Apply:** `1Sam.1.24` la: `taurīs,` → `taurīs`
    **Apply:** `1Sam.1.24` la: `farīnæ,` → `farīnæ`
    **Apply:** `1Sam.1.24` la: `puerum:` → `puerum;`

26. **1:26** (punct) 2.2 verse-final colon joins the next clause (1:27 hunc puerum ōrābam), announces nothing → ;
    **Apply:** `1Sam.1.26` la: `adstābam:` → `adstābam;`

27. **2:1** (punct) 2.2 colons between parallel clauses → ; (as Exod 15:2)
    **Apply:** `1Sam.2.1` la: `mēns:` → `mēns;`
    **Apply:** `1Sam.2.1` la: `cornū:` → `cornū;`

28. **2:2** (punct) 2.2/2.4 colon inside nōn modo … sed → comma before sed
    **Apply:** `1Sam.2.2` la: `Jōva:` → `Jōva,`

29. **2:3** (punct) 2.2 colons between parallel clauses → ; (; before nam); 2.4 no comma after nam before the nested cum clause
    **Apply:** `1Sam.2.3` la: `loquī:` → `loquī;`
    **Apply:** `1Sam.2.3` la: `ferōcia:` → `ferōcia;`
    **Apply:** `1Sam.2.3` la: `nam,` → `nam`

30. **2:6** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Sam.2.6` la: `revocat:` → `revocat;`

31. **2:7** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Sam.2.7` la: `dītat:` → `dītat;`

32. **2:8** (punct) 2.2 three colons between parallel clauses → ;; note kept unchanged
    **Apply:** `1Sam.2.8` la: `suscitat:` → `suscitat;`
    **Apply:** `1Sam.2.8` la: `potentiā:` → `potentiā;`
    **Apply:** `1Sam.2.8` la: `dīvitiīs:` → `dīvitiīs;`

33. **2:9** (punct) 2.3 colon before a dependent clause (quandoquidem) → ,
    **Apply:** `1Sam.2.9` la: `tenebrīs:` → `tenebrīs,`

34. **2:13** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `1Sam.2.13` la: `ut,` → `ut`

35. **2:14** (punct) 2.4 no commas before aut joining single nouns under one preposition
    **Apply:** `1Sam.2.14` la: `lebētem,` → `lebētem`
    **Apply:** `1Sam.2.14` la: `ahēnum,` → `ahēnum`
    **Apply:** `1Sam.2.14` la: `caccabum,` → `caccabum`

36. **2:15** (punct) 2.2 colon before an enim reason → ;
    **Apply:** `1Sam.2.15` la: `pontificī:` → `pontificī;`

37. **2:18** (punct) 2.2 verse-final colon leads into nothing (2:19 eīque) → ;
    **Apply:** `1Sam.2.18` la: `ēphōdō:` → `ēphōdō;`

38. **2:21** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Sam.2.21` la: `fīliōs,` → `fīliōs`

39. **2:22** (punct) 2.7 brackets round a relative clause the sentence needs → commas (paren flag); 2.3 ; before the main verb (2:23 commonefēcit) of the same sentence → ,
    **Apply:** `1Sam.2.22` la: `mulieribus (quæ` → `mulieribus, quæ`
    **Apply:** `1Sam.2.22` la: `excubābant)` → `excubābant,`
    **Apply:** `1Sam.2.22` la: `habērent;` → `habērent,`

40. **2:24** (punct) 2.2 colon before an enim reason → ;
    **Apply:** `1Sam.2.24` la: `fīliī:` → `fīliī;`

41. **2:25** (punct) 2.2 colon before at (contrast) → ;
    **Apply:** `1Sam.2.25` la: `arbitrī:` → `arbitrī;`

42. **2:28** (punct) 2.2 verse-final colon after the cum clauses, before their main clause (2:29 cūr …?) → ,
    **Apply:** `1Sam.2.28` la: `dederim:` → `dederim,`

43. **2:30** (punct) 2.2 colon before sed → ;; 2.4 no comma after ut / et before the nested relative clauses
    **Apply:** `1Sam.2.30` la: `perpetuum:` → `perpetuum;`
    **Apply:** `1Sam.2.30` la: `‘ut,` → `‘ut`
    **Apply:** `1Sam.2.30` la: `et,` → `et`

44. **2:31** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon → ; (2:32 spectābisque)
    **Apply:** `1Sam.2.31` la: `“‘Scītō,` → `“‘Scītō`
    **Apply:** `1Sam.2.31` la: `senex:` → `senex;`

45. **2:33** (punct) 2.2 colon joining two main clauses → ;
    **Apply:** `1Sam.2.33` la: `contābēscat:` → `contābēscat;`

46. **2:35** (punct) 2.2 verse-final colon announces nothing (2:36 quem pontificem … veniet, a connecting relative) → ;
    **Apply:** `1Sam.2.35` la: `versētur:` → `versētur;`

47. **2:36** (punct) 2.4 no comma before -que joining two phrases under one verb
    **Apply:** `1Sam.2.36` la: `argenteum,` → `argenteum`

48. **3:2** (para,punct) 2.7 new scene (Accidit autem quōdam diē) and NRSVue break; 2.4 no comma before -que joining two participles
    **Apply:** `1Sam.3.2` la: `\v 2` → `\p \v 2`
    **Apply:** `1Sam.3.2` la: `cæcūtientibus,` → `cæcūtientibus`

49. **3:5** (para,punct) 2.2 colon leads into nothing → ;; 2.7 change of speaker (Eli)
    **Apply:** `1Sam.3.5` la: `cucurrit:` → `cucurrit;`
    **Apply:** `1Sam.3.5` la: `tē.”` → `tē.” \p`

50. **3:6** (para,punct) 2.7 changes of speaker (Samuel, then Eli); 2.4 participle phrase marked off; 2.2 colon → ;; comma splice inside Eli's speech → ;
    **Apply:** `1Sam.3.6` la: `\v 6 Deinde` → `\p \v 6 Deinde,`
    **Apply:** `1Sam.3.6` la: `Jōvā` → `Jōvā,`
    **Apply:** `1Sam.3.6` la: `surrēxit:` → `surrēxit;`
    **Apply:** `1Sam.3.6` la: `vocāstī.”` → `vocāstī.” \p`
    **Apply:** `1Sam.3.6` la: `fīlī,` → `fīlī;`

51. **3:8** (para,punct) 2.4 participle phrases marked off, no comma before the accusative and infinitive; 2.2 colon → ;; 2.7 Eli's direct reply to Samuel's reported words
    **Apply:** `1Sam.3.8` la: `Igitur` → `Igitur,`
    **Apply:** `1Sam.3.8` la: `vocātus surgit:` → `vocātus, surgit;`
    **Apply:** `1Sam.3.8` la: `dīcit.` → `dīcit. \p`
    **Apply:** `1Sam.3.8` la: `Ēlis intellegēns,` → `Ēlis, intellegēns`

52. **3:9** (punct) 2.2 comma before nam → ;; 2.4 participle phrase marked off
    **Apply:** `1Sam.3.9` la: `Jōva,` → `Jōva;`
    **Apply:** `1Sam.3.9` la: `Igitur` → `Igitur,`
    **Apply:** `1Sam.3.9` la: `reversus` → `reversus,`

53. **3:11** (para,punct) 2.7 change of speaker (Jōva); 2.4 no comma before the accusative and infinitive (mē … factūrum esse)
    **Apply:** `1Sam.3.11` la: `\v 11` → `\p \v 11`
    **Apply:** `1Sam.3.11` la: `“Scītō,` → `“Scītō`

54. **3:12** (punct) 2.2 colon announces nothing → ;
    **Apply:** `1Sam.3.12` la: `prædīxī:` → `prædīxī;`

55. **3:13** (punct) 2.4 no comma before the accusative and infinitive; 2.3 colon before a relative clause → ,
    **Apply:** `1Sam.3.13` la: `eī,` → `eī`
    **Apply:** `1Sam.3.13` la: `culpam:` → `culpam,`

56. **3:14** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.3.14` la: `jūrāvī,` → `jūrāvī`

57. **3:15** (punct) 2.2 colon announces nothing → ;
    **Apply:** `1Sam.3.15` la: `aperuit:` → `aperuit;`

58. **3:20** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.3.20` la: `Bersabam,` → `Bersabam`

59. **3:21** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.3.21` la: `Sīlūnte:` → `Sīlūnte;`

60. **4:1** (punct) 2.2 verse-final colon leading into nothing (4:2 goes on with -que) → ;
    **Apply:** `1Sam.4.1` la: `Aphēc:` → `Aphēc;`

61. **4:3** (punct) 2.4 participle phrase conquestī … victōs marked off, no comma before its acc. and inf.; no comma before the infinitive arcessere after statuērunt
    **Apply:** `1Sam.4.3` la: `Isrāēlītæ conquestī,` → `Isrāēlītæ, conquestī`
    **Apply:** `1Sam.4.3` la: `statuērunt,` → `statuērunt`

62. **4:4** (punct) 2.2 colon leading into nothing (a connecting relative, a new statement) → ;
    **Apply:** `1Sam.4.4` la: `attulērunt:` → `attulērunt;`

63. **4:6** (punct) 2.1 true indirect question (vellet) loses ?; 2.4 cum clause opened by a comma after its subject; no comma before the acc. and inf. after intellēxērunt
    **Apply:** `1Sam.4.6` la: `Palæstīnī` → `Palæstīnī,`
    **Apply:** `1Sam.4.6` la: `sonitus?` → `sonitus,`
    **Apply:** `1Sam.4.6` la: `intellēxērunt,` → `intellēxērunt`

64. **4:7** (punct) 2.4 no comma before the acc. and inf. after dīcerent; 2.2 colon before enim → ;
    **Apply:** `1Sam.4.7` la: `dīcerent,` → `dīcerent`
    **Apply:** `1Sam.4.7` la: `sē:` → `sē;`

65. **4:9** (punct) 2.2 colon leading into nothing (a second exhortation) → ;
    **Apply:** `1Sam.4.9` la: `servīssent:` → `servīssent;`

66. **4:10** (punct) 2.4 no comma between the subject (victī Isrāēlītæ) and its verb
    **Apply:** `1Sam.4.10` la: `Isrāēlītæ,` → `Isrāēlītæ`

67. **4:14** (punct) 2.1 true indirect question (quis esset) loses ?: full stop
    **Apply:** `1Sam.4.14` la: `tumultus?` → `tumultus.`

68. **4:17** (para,punct) 2.7 change of speaker (the messenger answers); 2.4 detached apposition Hophnis et Phīnees marked off
    **Apply:** `1Sam.4.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Sam.4.17` la: `tuī` → `tuī,`
    **Apply:** `1Sam.4.17` la: `Phīnees` → `Phīnees,`

69. **5:3** (punct) 2.2 colon leading into nothing (connecting relative, a new step) → ;
    **Apply:** `1Sam.5.3` la: `prōlāpsum:` → `prōlāpsum;`

70. **5:4** (punct) 2.4 no comma before et joining two participles of one ablative absolute; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `1Sam.5.4` la: `āvulsīs,` → `āvulsīs`
    **Apply:** `1Sam.5.4` la: `relictō:` → `relictō;`

71. **5:7** (punct) 2.4 no comma before the acc. and inf. after negārunt
    **Apply:** `1Sam.5.7` la: `negārunt,` → `negārunt`

72. **5:10** (punct) 2.4 no comma before the acc. and inf. after clāmāre
    **Apply:** `1Sam.5.10` la: `clāmāre,` → `clāmāre`

73. **5:11** (punct) 2.4 no comma after the conjunction before the ablative absolute (ruling 5A); 2.2 verse-final colon leading into nothing (5:12 goes on with et) → ;
    **Apply:** `1Sam.5.11` la: `Ergō,` → `Ergō`
    **Apply:** `1Sam.5.11` la: `urgēbat:` → `urgēbat;`

74. **6:1** (punct) 2.4 no comma after the conjunction before the nested cum clause (ruling 5A)
    **Apply:** `1Sam.6.1` la: `Igitur,` → `Igitur`

75. **6:2** (punct) 2.1 true indirect questions (foret) lose ?: full stop
    **Apply:** `1Sam.6.2` la: `foret?` → `foret.`

76. **6:4** (punct) 2.1 true indirect question (foret) loses ?, comma closing it; 2.4 no comma between respondērunt and its objects, none before et joining the two objects
    **Apply:** `1Sam.6.4` la: `foret? respondērunt,` → `foret, respondērunt`
    **Apply:** `1Sam.6.4` la: `aureōs, et` → `aureōs et`
    **Apply:** `1Sam.6.4` la: `aureōs, prō` → `aureōs prō`

77. **6:5** (punct) 2.4 no comma before et joining two genitives under simulācra
    **Apply:** `1Sam.6.5` la: `pōdicum,` → `pōdicum`

78. **6:6** (punct) 2.5 capital after ? (a new sentence, connecting relative); 2.4 no comma before the infinitive after coāctī sint
    **Apply:** `1Sam.6.6` la: `quī` → `Quī`
    **Apply:** `1Sam.6.6` la: `sint,` → `sint`

79. **6:7** (punct) 2.2 colon leading into nothing (the next instruction) → ;
    **Apply:** `1Sam.6.7` la: `adligāte:` → `adligāte;`

80. **6:9** (punct) 2.2 colon before sīn → ; (as Ruth 4:4); 2.4 no comma before the acc. and inf. after sciāmus
    **Apply:** `1Sam.6.9` la: `adfēcit:` → `adfēcit;`
    **Apply:** `1Sam.6.9` la: `sciāmus,` → `sciāmus`

81. **6:11** (punct) 2.4 no commas in the short et … et list (ruling 4B)
    **Apply:** `1Sam.6.11` la: `capsāque,` → `capsāque`
    **Apply:** `1Sam.6.11` la: `aureīs,` → `aureīs`

82. **6:14** (punct) 2.2 verse-final colon leading into nothing (6:15 goes on with et) → ;
    **Apply:** `1Sam.6.14` la: `immolārunt:` → `immolārunt;`

83. **6:15** (punct) 2.4 no comma before -que joining the two objects of dēposuērunt
    **Apply:** `1Sam.6.15` la: `Jōvæ,` → `Jōvæ`

84. **6:18** (punct) 2.4 no commas inside the ab … ad … et ad range modifying continentur
    **Apply:** `1Sam.6.18` la: `mūnītā,` → `mūnītā`
    **Apply:** `1Sam.6.18` la: `mūrātum,` → `mūrātum`

85. **6:19** (punct) 2.2 colon leading into nothing → ;; 2.4 ablative absolute quā … inlātā closed by a comma
    **Apply:** `1Sam.6.19` la: `mīllia:` → `mīllia;`
    **Apply:** `1Sam.6.19` la: `inlātā` → `inlātā,`

86. **6:21** (punct) 2.4 no comma before the acc. and inf. after dīcerent; 2.2 colon leading into nothing (the reported command follows the reported statement) → ;
    **Apply:** `1Sam.6.21` la: `dīcerent,` → `dīcerent`
    **Apply:** `1Sam.6.21` la: `Jōvæ:` → `Jōvæ;`

87. **7:3** (punct) 2.4 no comma after ut before the nested sī clause; 2.2 colon before enim → ;
    **Apply:** `1Sam.7.3` la: `ut,` → `ut`
    **Apply:** `1Sam.7.3` la: `servīrent:` → `servīrent;`

88. **7:6** (punct) 2.2 colon leading into nothing (atque ita, a consequence) → ;
    **Apply:** `1Sam.7.6` la: `sunt:` → `sunt;`

89. **7:7** (punct) 2.4 no commas round the acc. and inf. inside the ubi clause; 2.2 colon → . (new action, connecting relative Quō); participle phrase sibi metuentēs … marked off
    **Apply:** `1Sam.7.7` la: `Palæstīnīs, Isrāēlītās` → `Palæstīnīs Isrāēlītās`
    **Apply:** `1Sam.7.7` la: `convēnisse,` → `convēnisse`
    **Apply:** `1Sam.7.7` la: `fēcērunt: quō` → `fēcērunt. Quō`
    **Apply:** `1Sam.7.7` la: `Isrāēlītæ` → `Isrāēlītæ,`

90. **7:10** (punct) 2.4 ablative absolute cōnfertō … prœliō marked off on both sides
    **Apply:** `1Sam.7.10` la: `Palæstīnī` → `Palæstīnī,`

91. **7:11** (punct) 2.4 participle phrase Masphā ēgressī marked off on both sides
    **Apply:** `1Sam.7.11` la: `Isrāēlītæ` → `Isrāēlītæ,`

92. **7:13** (punct) 2.4 no comma between subject and verb (Ita domitī fused with its subject)
    **Apply:** `1Sam.7.13` la: `Palæstīnī,` → `Palæstīnī`

93. **7:15** (punct) 2.2 verse-final colon before the cum clause of 7:16 (dependent) → ,
    **Apply:** `1Sam.7.15` la: `vīxit:` → `vīxit,`

94. **8:5** (punct) 2.2 colon before the dependent ut clause → ,; 2.4 no comma after ut before the nested postquam clause
    **Apply:** `1Sam.8.5` la: `petīvērunt: ut,` → `petīvērunt, ut`

95. **8:6** (punct) 2.4 participle phrase closed by a comma; no comma between subject Samuēl and verb
    **Apply:** `1Sam.8.6` la: `offēnsus Samuēl,` → `offēnsus, Samuēl`

96. **8:7** (punct) 2.2 verse-final colon leading into nothing (8:8 goes on with ac) → ;
    **Apply:** `1Sam.8.7` la: `dēpellunt:` → `dēpellunt;`

97. **8:8** (punct) 2.4 no comma after dum before the ablative absolute; 2.3 the quālēs clause is dependent on tālēs: ; → ,
    **Apply:** `1Sam.8.8` la: `dum,` → `dum`
    **Apply:** `1Sam.8.8` la: `aliēnīs;` → `aliēnīs,`

98. **8:9** (punct) 2.2 colon before a dependent sī clause → ,
    **Apply:** `1Sam.8.9` la: `illīs:` → `illīs,`

99. **8:11** (punct) 2.4 no comma before et joining objects of one verb; 2.2 verse-final colon (8:12 continues the list of his acts) → ;
    **Apply:** `1Sam.8.11` la: `equitēs,` → `equitēs`
    **Apply:** `1Sam.8.11` la: `dēliget:` → `dēliget;`

100. **8:12** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Sam.8.12` la: `creābit:` → `creābit;`

101. **8:13** (punct) 2.2 verse-final colon leading into nothing (8:14 lowercase, parallel) → ;
    **Apply:** `1Sam.8.13` la: `faciet:` → `faciet;`

102. **8:16** (punct) 2.2 verse-final colon leading into nothing (8:17 parallel) → ;
    **Apply:** `1Sam.8.16` la: `ūtātur:` → `ūtātur;`

103. **8:19** (punct) 2.4 participle phrase closed by a comma, none between subject and verb; 2.3 ; before the dependent quō clause of 8:20 → ,
    **Apply:** `1Sam.8.19` la: `nōlentēs Isrāēlītæ,` → `nōlentēs, Isrāēlītæ`
    **Apply:** `1Sam.8.19` la: `creārētur;` → `creārētur,`

104. **9:1** (punct) 2.2 verse-final colon before the relative quī of 9:2 → ,
    **Apply:** `1Sam.9.1` la: `mīles:` → `mīles,`

105. **9:3** (punct) 2.4 no comma after ut before the ablative absolute
    **Apply:** `1Sam.9.3` la: `ut,` → `ut`

106. **9:4** (punct) 2.4 no comma after cum before the ablative absolute; none before -que/et joining the places of one participle
    **Apply:** `1Sam.9.4` la: `cum,` → `cum`
    **Apply:** `1Sam.9.4` la: `Ephrāimītārum,` → `Ephrāimītārum`
    **Apply:** `1Sam.9.4` la: `Sālisā,` → `Sālisā`

107. **9:6** (para,punct) 2.7 change of speaker (the servant); 2.2 colon before a proposal (consequence, not explanation) → ;
    **Apply:** `1Sam.9.6` la: `\v 6` → `\p \v 6`
    **Apply:** `1Sam.9.6` la: `ēvenit:` → `ēvenit;`

108. **9:11** (punct) 2.1 true indirect question (numnam sit) loses ?
    **Apply:** `1Sam.9.11` la: `vidēns?` → `vidēns.`

109. **9:12** (para,punct) 2.7 direct reply to the reported question of 9:11 (change of speaker); 2.2 colon before nam → ;; 2.3 ; before the dependent quoniam clause → ,
    **Apply:** `1Sam.9.12` la: `\v 12` → `\p \v 12`
    **Apply:** `1Sam.9.12` la: `properētis:` → `properētis;`
    **Apply:** `1Sam.9.12` la: `oppidum;` → `oppidum,`

110. **9:13** (punct) 2.3 ; before the dependent proptereā quod clause → ,; 2.4 no comma between est and its infinitive; 2.2 colon → ; (tum dēmum, a sequel) and colon before enim → ;
    **Apply:** `1Sam.9.13` la: `epulās;` → `epulās,`
    **Apply:** `1Sam.9.13` la: `est, super` → `est super`
    **Apply:** `1Sam.9.13` la: `precārī:` → `precārī;`
    **Apply:** `1Sam.9.13` la: `ascendite:` → `ascendite;`

111. **9:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.9.14` la: `ascendunt:` → `ascendunt;`

112. **9:17** (punct) 2.4 no comma before an acc. and inf. (illum esse; rēctōrem fore)
    **Apply:** `1Sam.9.17` la: `Jōva,` → `Jōva`
    **Apply:** `1Sam.9.17` la: `prædīxisset,` → `prædīxisset`

113. **9:19** (para,punct) 2.7 change of speaker (Samuel); 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.9.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Sam.9.19` la: `dīmittam:` → `dīmittam;`

114. **9:24** (punct) 2.2 colon before et (no announcing) → ;; colon before nam → ;; 2.4 no comma before the acc. and inf. mē invītāsse; brackets kept (an aside the sentence can lose)
    **Apply:** `1Sam.9.24` la: `apposuit:` → `apposuit;`
    **Apply:** `1Sam.9.24` la: `vēscere:` → `vēscere;`
    **Apply:** `1Sam.9.24` la: `dīcerem,` → `dīcerem`

115. **9:27** (punct) 2.4 no comma before atque joining two infinitives; 2.2 colon leading into nothing (a second reported command, autem) → ;
    **Apply:** `1Sam.9.27` la: `prævertere,` → `prævertere`
    **Apply:** `1Sam.9.27` la: `antecēdere:` → `antecēdere;`

116. **10:2** (punct) 2.4 no comma before the acc. and inf. or before et joining predicates sharing esse; colon inside the reported message (second acc. and inf.) → comma closing the relative
    **Apply:** `1Sam.10.2` la: `nūntiābunt,` → `nūntiābunt`
    **Apply:** `1Sam.10.2` la: `es:` → `es,`
    **Apply:** `1Sam.10.2` la: `sollicitum,` → `sollicitum`

117. **10:3** (punct) 2.3 colon before the relative clause → comma
    **Apply:** `1Sam.10.3` la: `ascendentēs:` → `ascendentēs,`

118. **10:7** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.10.7` la: `vēnerit:` → `vēnerit;`

119. **10:8** (punct) 2.4 no comma before et joining two phrases with one verb
    **Apply:** `1Sam.10.8` la: `sacrificia,` → `sacrificia`

120. **10:9** (punct) 2.4 participle phrase after the conjunction closed by a comma; no comma between subject and verb (as 8:6, 8:19)
    **Apply:** `1Sam.10.9` la: `Samuēle Saūlus,` → `Samuēle, Saūlus`

121. **10:10** (punct) 2.4 participle phrase marked off
    **Apply:** `1Sam.10.10` la: `ipse` → `ipse,`

122. **10:13** (punct) 2.4 the ubi clause marked off (after the adverb Deinde, as elsewhere)
    **Apply:** `1Sam.10.13` la: `Deinde` → `Deinde,`

123. **10:14** (punct) 2.1 true indirect question: ? → comma; 2.4 no comma before the reported answer (elliptical acc. and inf.); 2.2 colons → ; (the next verse begins petentīque)
    **Apply:** `1Sam.10.14` la: `fuissent? respondit,` → `fuissent, respondit`
    **Apply:** `1Sam.10.14` la: `asinās:` → `asinās;`
    **Apply:** `1Sam.10.14` la: `Samuēlem:` → `Samuēlem;`

124. **10:15** (punct) 2.1 true indirect question: ? removed; comma before respondit (10:16)
    **Apply:** `1Sam.10.15` la: `dīxisset?` → `dīxisset,`

125. **10:16** (punct) 2.4 no comma before the acc. and inf.; relative marked off; 2.2 colon before sed → ;
    **Apply:** `1Sam.10.16` la: `Saūlus,` → `Saūlus`
    **Apply:** `1Sam.10.16` la: `indicāsse,` → `indicāsse`
    **Apply:** `1Sam.10.16` la: `asinās:` → `asinās;`
    **Apply:** `1Sam.10.16` la: `rēgnō` → `rēgnō,`

126. **10:22** (punct) 2.1 true indirect question: ? → comma; 2.4 no comma between the acc. and inf. object and respondit
    **Apply:** `1Sam.10.22` la: `homō?` → `homō,`
    **Apply:** `1Sam.10.22` la: `latēre,` → `latēre`

127. **10:23** (punct) 2.4 no comma before et joining two participles sharing est
    **Apply:** `1Sam.10.23` la: `illinc,` → `illinc`

128. **10:27** (punct) 2.5 capital after Quid? (a new question)
    **Apply:** `1Sam.10.27` la: `nōsne` → `Nōsne`

129. **11:1** (punct) 2.2 verse-final colon before the main verb respondit (11:2) → comma
    **Apply:** `1Sam.11.1` la: `servīrent:` → `servīrent,`

130. **11:2** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `1Sam.11.2` la: `respondit,` → `respondit`

131. **11:3** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `1Sam.11.3` la: `petīvērunt,` → `petīvērunt`

132. **11:4** (punct) 2.2 colon → ;; 2.4 no comma after unde before the nested cum clause
    **Apply:** `1Sam.11.4` la: `exposuērunt: unde,` → `exposuērunt; unde`

133. **11:5** (punct) 2.3 colon before the dependent ubi clause → comma
    **Apply:** `1Sam.11.5` la: `plōrāret:` → `plōrāret,`

134. **11:9** (punct) 2.4 no comma before the acc. and inf. (sē understood)
    **Apply:** `1Sam.11.9` la: `renūntiārent,` → `renūntiārent`

135. **11:10** (punct) 2.4 no comma before the acc. and inf. or before -que joining its two infinitives
    **Apply:** `1Sam.11.10` la: `Ammonītīs,` → `Ammonītīs`
    **Apply:** `1Sam.11.10` la: `factūrōs,` → `factūrōs`

136. **11:11** (punct) 2.4 participle phrase after -que closed by a comma, none between subject and object (as 10:9); 2.2 colon → ;
    **Apply:** `1Sam.11.11` la: `adortī Saūlīnī,` → `adortī, Saūlīnī`
    **Apply:** `1Sam.11.11` la: `occīdērunt:` → `occīdērunt;`

137. **11:12** (punct) 2.4 no comma before the acc. and inf. or before atque joining its two infinitives; 2.2 verse-final colon → ; (11:13 begins sed)
    **Apply:** `1Sam.11.12` la: `petīvit,` → `petīvit`
    **Apply:** `1Sam.11.12` la: `dedī,` → `dedī`
    **Apply:** `1Sam.11.12` la: `interficī:` → `interficī;`

138. **11:13** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `1Sam.11.13` la: `Saūlus,` → `Saūlus`

139. **12:1** (punct) 2.2 verse-final colon leads into nothing (12:2 et nunc) → ;
    **Apply:** `1Sam.12.1` la: `rēgem:` → `rēgem;`

140. **12:4** (para,punct) 2.7 change of speaker (the people); 2.4 no comma before aut joining verbs sharing an object
    **Apply:** `1Sam.12.4` la: `\v 4` → `\p \v 4`
    **Apply:** `1Sam.12.4` la: `fraudāstī,` → `fraudāstī`

141. **12:5** (para,punct) 2.7 changes of speaker (Samuel, then the people); 2.4 no comma before the acc. and inf.
    **Apply:** `1Sam.12.5` la: `\v 5` → `\p \v 5`
    **Apply:** `1Sam.12.5` la: `testāminī,` → `testāminī`
    **Apply:** `1Sam.12.5` la: `expostulētis.”` → `expostulētis.” \p`

142. **12:8** (punct) 2.4 participle phrase closed by a comma, none between subject and object; none between object and verb (illōs … ēductōs conlocārunt)
    **Apply:** `1Sam.12.8` la: `vestrīs Jōva,` → `vestrīs, Jōva`
    **Apply:** `1Sam.12.8` la: `ēductōs,` → `ēductōs`

143. **12:9** (punct) 2.4 no comma before et joining two participles sharing essent
    **Apply:** `1Sam.12.9` la: `oblītī,` → `oblītī`

144. **12:10** (punct) 2.2 colon → ;; 2.4 no comma between the acc. and inf. object and spopondērunt
    **Apply:** `1Sam.12.10` la: `coluissent:` → `coluissent;`
    **Apply:** `1Sam.12.10` la: `servītūrōs,` → `servītūrōs`

145. **12:11** (punct) ruling 4B: no commas in the et … et list of single names; the comma before the new clause et vōs … conlocāvit kept; note unchanged
    **Apply:** `1Sam.12.11` la: `Jerobaalem,` → `Jerobaalem`
    **Apply:** `1Sam.12.11` la: `Bedānem,\f` → `Bedānem\f`
    **Apply:** `1Sam.12.11` la: `Jephtham,` → `Jephtham`

146. **12:12** (punct) 2.4 no comma before the two acc. and inf.
    **Apply:** `1Sam.12.12` la: `vidērētis,` → `vidērētis`
    **Apply:** `1Sam.12.12` la: `mē,` → `mē`

147. **12:13** (punct) 2.2 colon → ;
    **Apply:** `1Sam.12.13` la: `postulāstis:` → `postulāstis;`

148. **12:17** (punct) 2.2 colon → ;; 2.3 colon before ut → comma
    **Apply:** `1Sam.12.17` la: `est:` → `est;`
    **Apply:** `1Sam.12.17` la: `pluet:` → `pluet,`

149. **12:18** (punct) 2.2 colon → ;
    **Apply:** `1Sam.12.18` la: `Samuēl:` → `Samuēl;`

150. **12:19** (punct) 2.3 colon before quoniam → comma
    **Apply:** `1Sam.12.19` la: `morerentur:` → `morerentur,`

151. **12:20** (para,punct) 2.7 direct reply to the people's reported plea (decision 101); 2.2 two colons → ;
    **Apply:** `1Sam.12.20` la: `\v 20` → `\p \v 20`
    **Apply:** `1Sam.12.20` la: `est:` → `est;`
    **Apply:** `1Sam.12.20` la: `dēficere:` → `dēficere;`

152. **12:21** (punct) ruling 4B: no comma in the short neque … neque pair
    **Apply:** `1Sam.12.21` la: `prōsunt,` → `prōsunt`

153. **12:22** (punct) 2.4 no comma before the prepositional phrase that modifies the verb
    **Apply:** `1Sam.12.22` la: `suum,` → `suum`

154. **12:24** (punct) 2.2 verse-final colon leads into nothing → . (12:25 begins Quod sī)
    **Apply:** `1Sam.12.24` la: `fēcerit:` → `fēcerit.`

155. **12:25** (punct) 2.5 capital: a new sentence after 12:24's full stop
    **Apply:** `1Sam.12.25` la: `quod` → `Quod`

156. **13:2** (punct) 2.2 colon before the relative quōrum → comma, and between its two members → comma; colon before the new main clause → ;; 2.4 no comma before -que joining two places with one verb
    **Apply:** `1Sam.13.2` la: `mīllia:` → `mīllia,`
    **Apply:** `1Sam.13.2` la: `Machmās,` → `Machmās`
    **Apply:** `1Sam.13.2` la: `retinuit:` → `retinuit,`
    **Apply:** `1Sam.13.2` la: `Benjamītārum:` → `Benjamītārum;`

157. **13:4** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.13.4` la: `Isrāēlītæ,` → `Isrāēlītæ`

158. **13:5** (punct) 2.2 verse-final colon closing the cum clause, whose main clause is 13:6 → comma
    **Apply:** `1Sam.13.5` la: `Bēthāvenis:` → `Bēthāvenis,`

159. **13:6** (punct) 2.2 verse-final colon before a parallel main clause (13:7 pars Hebræōrum … trājicere) → ;
    **Apply:** `1Sam.13.6` la: `spēluncās:` → `spēluncās;`

160. **13:8** (punct) 2.2 verse-final colon closing the cum clause before its main verb (13:9 jussit) → comma
    **Apply:** `1Sam.13.8` la: `dīlāberētur:` → `dīlāberētur,`

161. **13:9** (punct) 2.4 no comma before the accusative and infinitive or between it and its prepositional phrase
    **Apply:** `1Sam.13.9` la: `jussit,` → `jussit`
    **Apply:** `1Sam.13.9` la: `sibi,` → `sibi`

162. **13:11** (punct) 2.4 no comma before the accusative and infinitive; verse-final colon closing the cum clause (main verb coāctus sum, 13:12) → comma
    **Apply:** `1Sam.13.11` la: `vidērem,` → `vidērem`
    **Apply:** `1Sam.13.11` la: `convēnisse:` → `convēnisse,`

163. **13:13** (para,punct) 2.7 change of speaker (Samuel answers Saul); 2.4 no comma after the relative quī before the nested quod clause (ruling 5A, as et quæ … narrātō)
    **Apply:** `1Sam.13.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Sam.13.13` la: `quī,` → `quī`

164. **13:14** (punct) 2.2 colon before the dependent quoniam clause → comma (the first colon, explaining why the kingdom will not stand, stays)
    **Apply:** `1Sam.13.14` la: `mandet:` → `mandet,`

165. **13:15** (punct) 2.2 verse-final colon leading into nothing (13:16 cumque … mānsit) → ;
    **Apply:** `1Sam.13.15` la: `sescentōs:` → `sescentōs;`

166. **13:16** (punct) 2.4 no comma before et joining two phrases with one verb
    **Apply:** `1Sam.13.16` la: `iīs,` → `iīs`
    **Apply:** `1Sam.13.16` la: `Jonathāne,` → `Jonathāne`

167. **13:17** (punct) 2.2 colon before the relative quōrum → comma; 2.3 the relative's three members (ūna pars … altera … tertia), each with commas of its own, divided by ;
    **Apply:** `1Sam.13.17` la: `dīvīsī:` → `dīvīsī,`
    **Apply:** `1Sam.13.17` la: `habent.\f*:` → `habent.\f*;`

168. **13:18** (punct) 2.3 list members with commas of their own: colon → ;
    **Apply:** `1Sam.13.18` la: `versus:` → `versus;`

169. **13:20** (punct) 2.4 series A, B, C et D: no comma before et
    **Apply:** `1Sam.13.20` la: `secūrēs,` → `secūrēs`

170. **13:21** (punct) 2.2 verse-final colon leading into nothing (13:22 acciditque …) → ;
    **Apply:** `1Sam.13.21` la: `stimulī:` → `stimulī;`

171. **14:1** (punct) 2.2 colon before a new main clause (neque … indicāvit) → ;
    **Apply:** `1Sam.14.1` la: `cōnsēderat:` → `cōnsēderat;`

172. **14:2** (punct) 2.2 verse-final colon before the dependent cum clause (14:3) → comma
    **Apply:** `1Sam.14.2` la: `sescentīs:` → `sescentīs,`

173. **14:4** (punct) 2.2 verse-final colon leading into nothing (14:5 ille … hic … fīxus, a further clause) → ;
    **Apply:** `1Sam.14.4` la: `appellābātur:` → `appellābātur;`

174. **14:6** (para,punct) 2.7 paragraph at Jonathan's speech (NRSVue breaks; the Latin turns from the description of the crags); 2.4 no comma before the infinitive or before comparative quam
    **Apply:** `1Sam.14.6` la: `\v 6` → `\p \v 6`
    **Apply:** `1Sam.14.6` la: `est,` → `est`
    **Apply:** `1Sam.14.6` la: `vincere,` → `vincere`

175. **14:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.14.9` la: `jusserint,` → `jusserint`

176. **14:10** (punct) 2.2 colon before nam → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.14.10` la: `ascendēmus:` → `ascendēmus;`
    **Apply:** `1Sam.14.10` la: `erit,` → `erit`

177. **14:13** (punct) 2.2 verse-final colon where 14:14 begins a sentence (Atque …) → .
    **Apply:** `1Sam.14.13` la: `interficiente:` → `interficiente.`

178. **14:14** (punct) 2.2 verse-final colon before the connecting relative ex quō (a consequence, 14:15) → ;
    **Apply:** `1Sam.14.14` la: `jūgerī:` → `jūgerī;`

179. **14:16** (para,punct) 2.7 paragraph at the watchmen (NRSVue breaks; a new sentence and scene, Saul's camp); 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.14.16` la: `\v 16` → `\p \v 16`
    **Apply:** `1Sam.14.16` la: `animadversum,` → `animadversum`

180. **14:17** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.14.17` la: `inventō,` → `inventō`

181. **14:18** (punct) 2.2 colon before an enim clause → ;
    **Apply:** `1Sam.14.18` la: `adferret:` → `adferret;`

182. **14:19** (punct) 2.2 verse-final colon leading into nothing (14:20 coāctīsque … adit) → ;
    **Apply:** `1Sam.14.19` la: `dēsisteret:` → `dēsisteret;`

183. **14:27** (punct) 2.4 no comma after the relative quī before the nested cum clause (ruling 5A); 2.2 colon before the connecting relative ex quō (consequence) → ;
    **Apply:** `1Sam.14.27` la: `quī,` → `quī`
    **Apply:** `1Sam.14.27` la: `admōvit:` → `admōvit;`

184. **14:32** (punct) 2.4 no comma in an et … atque list of single words sharing one verb
    **Apply:** `1Sam.14.32` la: `caprās,` → `caprās`

185. **14:33** (punct) 2.4 no comma before the three accusatives and infinitives (nūntiātum, præfātus, jubet)
    **Apply:** `1Sam.14.33` la: `nūntiātum,` → `nūntiātum`
    **Apply:** `1Sam.14.33` la: `præfātus,` → `præfātus`
    **Apply:** `1Sam.14.33` la: `jubet,` → `jubet`

186. **14:34** (punct) 2.2 colon before nēve, which continues the ut clause → comma
    **Apply:** `1Sam.14.34` la: `comedant:` → `comedant,`

187. **14:42** (punct) 2.2 verse-final colon closing the cum clause before its main clause (14:43 ille … adloquitur) → comma
    **Apply:** `1Sam.14.42` la: `esset:` → `esset,`

188. **14:45** (para,punct) 2.7 change of speaker (the soldiers); 2.2 colon before nam → ; (the colon after Minimē vērō, which the oath explains, stays)
    **Apply:** `1Sam.14.45` la: `\v 45` → `\p \v 45`
    **Apply:** `1Sam.14.45` la: `āmittet:` → `āmittet;`

189. **14:47** (punct) 2.4 participle phrase marked off; series A, B, C, D et E: no comma before et; 2.2 colon before ac → ;, verse-final colon (14:48 coāctīsque …) → ;
    **Apply:** `1Sam.14.47` la: `autem` → `autem,`
    **Apply:** `1Sam.14.47` la: `rēgēs,` → `rēgēs`
    **Apply:** `1Sam.14.47` la: `Palæstīnōs:` → `Palæstīnōs;`
    **Apply:** `1Sam.14.47` la: `erat:` → `erat;`

190. **14:50** (punct) 2.2 colon between two clauses, the second not explaining the first → ;
    **Apply:** `1Sam.14.50` la: `fīlia:` → `fīlia;`

191. **15:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.15.3` la: `Amālēchītās:` → `Amālēchītās;`

192. **15:4** (punct) 2.2 verse-final colon where the narrative goes on; 15:5 can begin a sentence → . (numbers = Hebrew 200,000 + 10,000)
    **Apply:** `1Sam.15.4` la: `mīllia:` → `mīllia.`

193. **15:5** (punct) 2.5 capital: begins the sentence after 15:4's full stop
    **Apply:** `1Sam.15.5` la: `et` → `Et`

194. **15:7** (punct) 2.2 verse-final colon before 15:8 vīvōque … trucīdāvit (joined by -que) → ;
    **Apply:** `1Sam.15.7` la: `est:` → `est;`

195. **15:9** (punct) 2.2 colon before a contrasting main clause (autem) → ;
    **Apply:** `1Sam.15.9` la: `corrumpere:` → `corrumpere;`

196. **15:11** (punct) 2.3 semicolon before the dependent quoniam clause → comma
    **Apply:** `1Sam.15.11` la: `Saūlī;` → `Saūlī,`

197. **15:15** (para,punct) 2.7 change of speaker; 2.2 colon before a contrasting clause → ;
    **Apply:** `1Sam.15.15` la: `\v 15` → `\p \v 15`
    **Apply:** `1Sam.15.15` la: `tuō:` → `tuō;`

198. **15:18** (punct) 2.4 no comma before ac joining two infinitives that share jussus
    **Apply:** `1Sam.15.18` la: `exscindere,` → `exscindere`

199. **15:21** (punct) 2.4 no comma before -que joining two nouns; the apposition dēvōtōrum prīmitiās marked off on both sides
    **Apply:** `1Sam.15.21` la: `pecora,` → `pecora`
    **Apply:** `1Sam.15.21` la: `prīmitiās` → `prīmitiās,`

200. **15:24** (punct) 2.4 no comma before -que joining two phrases that share fēcerim
    **Apply:** `1Sam.15.24` la: `jussa,` → `jussa`

201. **15:27** (punct) 2.2 colon between clauses that stand as sentences (new action, new subject) → . (as Mark 6:28)
    **Apply:** `1Sam.15.27` la: `discēdēbat: quem` → `discēdēbat. Quem`

202. **15:29** (punct) 2.2 colon before enim → ;
    **Apply:** `1Sam.15.29` la: `mūtābit:` → `mūtābit;`

203. **15:30** (para,punct) 2.7 change of speaker; 2.4 no comma before -que joining two phrases that share concēde
    **Apply:** `1Sam.15.30` la: `\v 30` → `\p \v 30`
    **Apply:** `1Sam.15.30` la: `populārium,` → `populārium`

204. **16:1** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.16.1` la: `Bēthlehemītam:` → `Bēthlehemītam;`

205. **16:2** (para,punct) 2.7 change of speaker at the verse (Samuel answers) and at Et Jōva; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.16.2` la: `\v 2` → `\p \v 2`
    **Apply:** `1Sam.16.2` la: `mē.”` → `mē.” \p`
    **Apply:** `1Sam.16.2` la: `“dīcēsque,` → `“dīcēsque`

206. **16:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.16.3` la: `vocābis:` → `vocābis;`

207. **16:7** (para,punct) 2.7 change of speaker (Samuel's thought → Jova); 2.4 no comma before aut joining two objects; 2.2 colon before nam → ;
    **Apply:** `1Sam.16.7` la: `\v 7` → `\p \v 7`
    **Apply:** `1Sam.16.7` la: `faciem,` → `faciem`
    **Apply:** `1Sam.16.7` la: `prōcēritātem:` → `prōcēritātem;`

208. **16:9** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon closing the ablative absolute before its main clause (16:10 addūxit) → comma
    **Apply:** `1Sam.16.9` la: `dīcente,` → `dīcente`
    **Apply:** `1Sam.16.9` la: `esse:` → `esse,`

209. **16:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.16.10` la: `Samuēl,` → `Samuēl`

210. **16:11** (para,punct) 2.2 colon closing the cum clause before its main clause → comma; 2.4 no comma before the accusative and infinitive; 2.7 Samuel's direct reply to Jesse's reported answer; 2.2 before enim never a comma → ; after inquit
    **Apply:** `1Sam.16.11` la: `puerī:` → `puerī,`
    **Apply:** `1Sam.16.11` la: `Īsæus,` → `Īsæus`
    **Apply:** `1Sam.16.11` la: `pāsceret.` → `pāsceret. \p`
    **Apply:** `1Sam.16.11` la: `inquit,` → `inquit;`

211. **16:12** (para,punct) 2.2 colon between clauses with new subjects → .; comma before nam → ;; 2.7 change of speaker (Samuel → Jova)
    **Apply:** `1Sam.16.12` la: `addūcerent: erat` → `addūcerent. Erat`
    **Apply:** `1Sam.16.12` la: `fōrmā.` → `fōrmā. \p`
    **Apply:** `1Sam.16.12` la: `unge,` → `unge;`

212. **16:13** (punct) 2.4 no comma between subject and verb (bare participle)
    **Apply:** `1Sam.16.13` la: `Samuēl, Rāmātham` → `Samuēl Rāmātham`

213. **16:14** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `1Sam.16.14` la: `autem` → `autem,`

214. **16:15** (punct) 2.4 no comma after ut before the nested quoniam clause (ruling 5A)
    **Apply:** `1Sam.16.15` la: `ut,` → `ut`

215. **16:18** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.16.18` la: `respondit,` → `respondit`

216. **16:20** (punct) 2.4 no serial comma before et; no comma between the objects and the verb
    **Apply:** `1Sam.16.20` la: `utrem,` → `utrem`
    **Apply:** `1Sam.16.20` la: `ūnum,` → `ūnum`

217. **16:22** (punct) 2.2 colon before enim → ;
    **Apply:** `1Sam.16.22` la: `Dāvīd:` → `Dāvīd;`

218. **16:23** (punct) 2.4 no comma before the accusative and infinitive, none after et before the ablative absolute; 2.2 colon → ;
    **Apply:** `1Sam.16.23` la: `accidēbat,` → `accidēbat`
    **Apply:** `1Sam.16.23` la: `Saūlus: et,` → `Saūlus; et`

219. **17:2** (punct) 2.4 no comma between subject (with bare participle) and verb
    **Apply:** `1Sam.17.2` la: `congregātī,` → `congregātī`

220. **17:8** (punct) 2.4 no comma before the accusative and infinitive (verse-final colon kept: the terms follow)
    **Apply:** `1Sam.17.8` la: `est,` → `est`

221. **17:17** (punct) 2.4 no comma before atque joining two objects; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `1Sam.17.17` la: `polentæ,` → `polentæ`
    **Apply:** `1Sam.17.17` la: `curre:` → `curre;`

222. **17:20** (punct) 2.4 no comma after et before the ablative absolute (ruling 5A)
    **Apply:** `1Sam.17.20` la: `et,` → `et`

223. **17:24** (punct) 2.4 participle phrase closed by a comma (none after Atque); no comma between subject and verb
    **Apply:** `1Sam.17.24` la: `perterritī` → `perterritī,`
    **Apply:** `1Sam.17.24` la: `Isrāēlītæ,` → `Isrāēlītæ`

224. **17:28** (para,punct) 2.7 new speaker (Eliab after David's speech in 26), NRSVue breaks; 2.4 ablative absolute closed; no comma before et joining two objects
    **Apply:** `1Sam.17.28` la: `\v 28` → `\p \v 28`
    **Apply:** `1Sam.17.28` la: `audītīs` → `audītīs,`
    **Apply:** `1Sam.17.28` la: `audāciam,` → `audāciam`

225. **17:30** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.17.30` la: `est:` → `est;`

226. **17:32** (punct) 2.2 colon between two clauses, the second not explaining the first → ;
    **Apply:** `1Sam.17.32` la: `dēspondeat:` → `dēspondeat;`

227. **17:36** (punct) 2.2 colon after a sī clause → ,
    **Apply:** `1Sam.17.36` la: `occīdī:` → `occīdī,`

228. **17:37** (para,punct) 2.7 change of speaker inside the verse; 2.2 speech with inquit: comma, not colon (ruling 2026-12-12)
    **Apply:** `1Sam.17.37` la: `est.”` → `est.” \p`
    **Apply:** `1Sam.17.37` la: `Saūlus:` → `Saūlus,`

229. **17:39** (punct) 2.4 participle phrase marked off (Castellio's bracket kept, an aside); no comma before the accusative and infinitive
    **Apply:** `1Sam.17.39` la: `Dāvīd` → `Dāvīd,`
    **Apply:** `1Sam.17.39` la: `adsuēverat) negāvit,` → `adsuēverat), negāvit`

230. **17:41** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Sam.17.41` la: `Palæstīnus` → `Palæstīnus,`

231. **17:43** (para,punct) 2.7 change of speaker twice inside the verse (David, then Goliath again, whose sentence runs into 44); 2.4 no comma before et joining two words
    **Apply:** `1Sam.17.43` la: `baculō,` → `baculō`
    **Apply:** `1Sam.17.43` la: `adgrediāre?”` → `adgrediāre?” \p`
    **Apply:** `1Sam.17.43` la: `addit.\f*.”` → `addit.\f*.” \p`

232. **17:44** (punct) 2.4 no comma after et before the nested speech; no comma before -que joining two phrases
    **Apply:** `1Sam.17.44` la: `et,` → `et`
    **Apply:** `1Sam.17.44` la: `āeriīs,` → `āeriīs`

233. **17:46** (punct) 2.4 no comma before -que joining two phrases
    **Apply:** `1Sam.17.46` la: `āeriīs,` → `āeriīs`

234. **17:47** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.17.47` la: `multitūdō,` → `multitūdō`

235. **17:49** (punct) 2.4 ablative absolutes marked off both sides; no comma before et joining them
    **Apply:** `1Sam.17.49` la: `ille` → `ille,`
    **Apply:** `1Sam.17.49` la: `galeā,` → `galeā`

236. **17:52** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.17.52` la: `Accarōnis:` → `Accarōnis;`

237. **17:53** (punct) 2.4 participle phrase closed by a comma; no comma between subject and verb
    **Apply:** `1Sam.17.53` la: `reversī Isrāēlītæ,` → `reversī, Isrāēlītæ`

238. **17:57** (punct) 2.2 verse-final colon before quærentīque (a new main clause) → ;
    **Apply:** `1Sam.17.57` la: `ferentem:` → `ferentem;`

239. **18:1** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Sam.18.1` la: `accidit,` → `accidit`

240. **18:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.18.5` la: `prūdenter:` → `prūdenter;`

241. **18:14** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Sam.18.14` la: `Dāvīd` → `Dāvīd,`

242. **18:15** (punct) 2.4 no comma before the accusative and infinitive, nor before the second (16 omnibusque … cārum esse)
    **Apply:** `1Sam.18.15` la: `Saūlus,` → `Saūlus`
    **Apply:** `1Sam.18.15` la: `agere,` → `agere`

243. **18:17** (punct) 2.2 colon after the speech leading into narrative → . and capital
    **Apply:** `1Sam.18.17` la: `gerās”: idque` → `gerās.” Idque`

244. **18:20** (punct) 2.2 colon before a connecting relative → . and capital
    **Apply:** `1Sam.18.20` la: `Dāvīdem: quod` → `Dāvīdem. Quod`

245. **18:21** (punct) 2.4 no comma before the object infinitive or the accusative and infinitive; 2.2 verse-final colon before suīsque imperāvit → ;
    **Apply:** `1Sam.18.21` la: `statuitque,` → `statuitque`
    **Apply:** `1Sam.18.21` la: `monuit,` → `monuit`
    **Apply:** `1Sam.18.21` la: `generum:` → `generum;`

246. **18:22** (punct) 2.4 no comma before the accusative and infinitive, none in the short et … et pair (4B); 2.2 colon → ;
    **Apply:** `1Sam.18.22` la: `dēmōnstrārent,` → `dēmōnstrārent`
    **Apply:** `1Sam.18.22` la: `esse,` → `esse`
    **Apply:** `1Sam.18.22` la: `amārī:` → `amārī;`

247. **18:23** (punct) 2.4 no comma before the infinitive; rhetorical ? kept, præsertim continues the same question (flag)
    **Apply:** `1Sam.18.23` la: `dūcerent,` → `dūcerent`

248. **18:25** (punct) 2.4 no comma before the accusative and infinitive (twice) or comparative quam
    **Apply:** `1Sam.18.25` la: `Dāvīdī,` → `Dāvīdī`
    **Apply:** `1Sam.18.25` la: `cupere,` → `cupere`
    **Apply:** `1Sam.18.25` la: `Saūlus,` → `Saūlus`

249. **18:27** (punct) 2.2 verse-final colon before a connecting relative (28 Quæ) → . (200 = Hebrew)
    **Apply:** `1Sam.18.27` la: `locāvit:` → `locāvit.`

250. **18:28** (punct) 2.5 capital after 27's full stop
    **Apply:** `1Sam.18.28` la: `quæ` → `Quæ`

251. **19:1** (punct) 2.4 no comma before -que joining two phrases with one verb, nor between them and the verb
    **Apply:** `1Sam.19.1` la: `suō,` → `suō`
    **Apply:** `1Sam.19.1` la: `omnibus,` → `omnibus`

252. **19:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.19.2` la: `tē:` → `tē;`

253. **19:6** (punct) 2.4 participle phrase marked off; no comma before acc.+inf.; 2.2 verse-final colon → . (19:7 Et)
    **Apply:** `1Sam.19.6` la: `Saūlus` → `Saūlus,`
    **Apply:** `1Sam.19.6` la: `jūrāvit,` → `jūrāvit`
    **Apply:** `1Sam.19.6` la: `moritūrum:` → `moritūrum.`

254. **19:7** (punct) 2.5 Et capital after 19:6's full stop; 2.3 colon before the relative apud quem → ,
    **Apply:** `1Sam.19.7` la: `et` → `Et`
    **Apply:** `1Sam.19.7` la: `addūxit:` → `addūxit,`

255. **19:9** (punct) 2.4 cum clause opened by a comma; participle phrase fidibus lūdentem marked off both sides (not between object and verb)
    **Apply:** `1Sam.19.9` la: `Saūlus` → `Saūlus,`
    **Apply:** `1Sam.19.9` la: `Dāvīdem` → `Dāvīdem,`

256. **19:12** (punct) 2.4 no comma after atque before the ablative absolute
    **Apply:** `1Sam.19.12` la: `atque,` → `atque`

257. **19:13** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `1Sam.19.13` la: `et,` → `et`

258. **19:14** (punct) 2.4 ablative absolute closed by a comma; no comma before acc.+inf.
    **Apply:** `1Sam.19.14` la: `nūntiīs respondit,` → `nūntiīs, respondit`

259. **19:18** (punct) 2.4 participle phrase marked off; no comma between subject ipse et Samuēl and verb
    **Apply:** `1Sam.19.18` la: `autem` → `autem,`
    **Apply:** `1Sam.19.18` la: `Samuēl,` → `Samuēl`

260. **19:20** (punct) 2.3 colon before the relative quī → ,; 2.4 ablative absolutes opened by a comma after the subject
    **Apply:** `1Sam.19.20` la: `Dāvīdem:` → `Dāvīdem,`
    **Apply:** `1Sam.19.20` la: `nūntiī` → `nūntiī,`

261. **19:21** (punct) 2.2 colon → ;
    **Apply:** `1Sam.19.21` la: `sunt:` → `sunt;`

262. **19:22** (punct) 2.4 no comma before acc.+inf. (accēpit … esse)
    **Apply:** `1Sam.19.22` la: `accēpit,` → `accēpit`

263. **19:23** (punct) 2.4 participle phrase marked off
    **Apply:** `1Sam.19.23` la: `ipse` → `ipse,`
    **Apply:** `1Sam.19.23` la: `spīritū` → `spīritū,`

264. **19:24** (punct) 2.3 colon before the relative unde → ,; colon before the saying kept
    **Apply:** `1Sam.19.24` la: `jacuit:` → `jacuit,`

265. **20:1** (punct) 2.5 capital after ? (a new question)
    **Apply:** `1Sam.20.1` la: `quod` → `Quod`

266. **20:3** (para,punct) 2.7 change of speaker; 2.4 no comma before the acc.+inf. (four places)
    **Apply:** `1Sam.20.3` la: `\v 3` → `\p \v 3`
    **Apply:** `1Sam.20.3` la: `tuus,` → `tuus`
    **Apply:** `1Sam.20.3` la: `est, Jōvam,` → `est Jōvam,`
    **Apply:** `1Sam.20.3` la: `est, tē` → `est tē`
    **Apply:** `1Sam.20.3` la: `est, mē` → `est mē`

267. **20:6** (punct) 2.4 no comma before acc.+inf.; 2.2 colon before nam → ;
    **Apply:** `1Sam.20.6` la: `dīcēs,` → `dīcēs`
    **Apply:** `1Sam.20.6` la: `patriam:` → `patriam;`

268. **20:7** (punct) 2.3 ; before the main clauses → , after the sī clauses; colon → ; between the halves; no comma before acc.+inf. or round nisi malum (no verb)
    **Apply:** `1Sam.20.7` la: `laudābit;` → `laudābit,`
    **Apply:** `1Sam.20.7` la: `sum:` → `sum;`
    **Apply:** `1Sam.20.7` la: `succēnsēbit; scītō,` → `succēnsēbit, scītō`
    **Apply:** `1Sam.20.7` la: `eō,` → `eō`
    **Apply:** `1Sam.20.7` la: `malum,` → `malum`

269. **20:8** (punct) 2.4 no comma after ut before the nested sī clause
    **Apply:** `1Sam.20.8` la: `ut,` → `ut`

270. **20:9** (para,punct) 2.7 change of speaker; 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.20.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Sam.20.9` la: `sēnserō,` → `sēnserō`

271. **20:12** (punct) 2.4 no comma before acc.+inf., none before aut joining two adverbs; 2.2 colons → ; (the second leads into 20:13 sīn autem)
    **Apply:** `1Sam.20.12` la: `jūrō,` → `jūrō`
    **Apply:** `1Sam.20.12` la: `tempore,` → `tempore`
    **Apply:** `1Sam.20.12` la: `perendiē,` → `perendiē`
    **Apply:** `1Sam.20.12` la: `patrem:` → `patrem;`
    **Apply:** `1Sam.20.12` la: `certiōrem:` → `certiōrem;`

272. **20:14** (punct) 2.4 no comma after Quod sī before the nested postquam clause (ruling 5A)
    **Apply:** `1Sam.20.14` la: `sī,` → `sī`

273. **20:18** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.20.18` la: `dēsīderāberis:` → `dēsīderāberis;`

274. **20:19** (punct) 2.4 relative ubi clause marked off
    **Apply:** `1Sam.20.19` la: `locum` → `locum,`

275. **20:22** (punct) 2.4 no comma before acc.+inf.; 2.3 ; after the sīn clause → ,; colon before the reason kept
    **Apply:** `1Sam.20.22` la: `dīxerō,` → `dīxerō`
    **Apply:** `1Sam.20.22` la: `ipsum;` → `ipsum,`

276. **20:25** (punct) 2.3 ; inside the cum clause's list → ,
    **Apply:** `1Sam.20.25` la: `surrēxisset;` → `surrēxisset,`

277. **20:26** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.20.26` la: `suspicātus,` → `suspicātus`

278. **20:28** (para,punct) 2.7 direct reply to Saul's reported question; 2.2 verse-final colon before fierī enim → ;
    **Apply:** `1Sam.20.28` la: `\v 28` → `\p \v 28`
    **Apply:** `1Sam.20.28` la: `dīmitterem:` → `dīmitterem;`

279. **20:29** (punct) 2.4 no comma before -que joining two gerunds with one noun
    **Apply:** `1Sam.20.29` la: `cōnferendī,` → `cōnferendī`

280. **20:31** (punct) 4B no comma in neque tū neque tuum rēgnum; 2.2 colon before nam → ;
    **Apply:** `1Sam.20.31` la: `tū,` → `tū`
    **Apply:** `1Sam.20.31` la: `addūcant:` → `addūcant;`

281. **20:32** (para,punct) 2.7 change of speaker; 2.5 the second question a new sentence after the tag
    **Apply:** `1Sam.20.32` la: `\v 32` → `\p \v 32`
    **Apply:** `1Sam.20.32` la: `inquit, “quid` → `inquit. “Quid`

282. **20:33** (punct) 2.4 participle phrase marked off; no comma before acc.+inf. or the infinitive
    **Apply:** `1Sam.20.33` la: `Jonathān vidēns,` → `Jonathān, vidēns`
    **Apply:** `1Sam.20.33` la: `esse,` → `esse`

283. **20:36** (punct) 2.2 colon → ;
    **Apply:** `1Sam.20.36` la: `curreret:` → `curreret;`

284. **20:37** (punct) 2.2 colon inside the speech leading into nothing → ;
    **Apply:** `1Sam.20.37` la: `est:` → `est;`

285. **20:38** (punct) 2.4 ablative absolute marked off
    **Apply:** `1Sam.20.38` la: `puer` → `puer,`

286. **21:1** (punct) 2.3 colon before the relative cujus → ,; no comma between subject and verb
    **Apply:** `1Sam.21.1` la: `dīcitur.\f*:` → `dīcitur.\f*,`
    **Apply:** `1Sam.21.1` la: `Achīmelechus,` → `Achīmelechus`

287. **21:5** (para,punct) 2.7 change of speaker; 2.2 colon → ;
    **Apply:** `1Sam.21.5` la: `\v 5` → `\p \v 5`
    **Apply:** `1Sam.21.5` la: `sum:` → `sum;`

288. **21:8** (punct) 2.5 capital after ?; 4B no comma in the short neque … neque list
    **Apply:** `1Sam.21.8` la: `nam` → `Nam`
    **Apply:** `1Sam.21.8` la: `meum,` → `meum`

289. **21:9** (para,punct) 2.7 two changes of speaker (the priest; David inside the verse); 2.2 colons → ;; 2.5 Trāde a new sentence after the tag
    **Apply:** `1Sam.21.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Sam.21.9` la: `ēphōdum:` → `ēphōdum;`
    **Apply:** `1Sam.21.9` la: `licet:` → `licet;`
    **Apply:** `1Sam.21.9` la: `est.”` → `est.” \p`
    **Apply:** `1Sam.21.9` la: `inquit, “trāde` → `inquit. “Trāde`

290. **21:11** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.21.11` la: `stīpātōrēs,` → `stīpātōrēs`

291. **21:12** (punct) 2.4 no comma before et joining two participle phrases with one verb
    **Apply:** `1Sam.21.12` la: `versāns,` → `versāns`

292. **21:14** (para,punct) 2.7 a new speaker answering the servants' reported words; 2.4 no comma before acc.+inf.; comma splice before the question → . and Cūr
    **Apply:** `1Sam.21.14` la: `\v 14` → `\p \v 14`
    **Apply:** `1Sam.21.14` la: `“vidētis,` → `“vidētis`
    **Apply:** `1Sam.21.14` la: `esse, cūr` → `esse. Cūr`

293. **21:15** (punct) 2.5 capital after ? (a new question)
    **Apply:** `1Sam.21.15` la: `hiccine` → `Hiccine`

294. **22:1** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `1Sam.22.1` la: `frātrēs,` → `frātrēs`

295. **22:2** (punct) 2.2 colon before a connecting relative, leading into nothing → ;
    **Apply:** `1Sam.22.2` la: `ægrī:` → `ægrī;`

296. **22:3** (punct) 2.4 no comma before the infinitive
    **Apply:** `1Sam.22.3` la: `licēret,` → `licēret`

297. **22:6** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.22.6` la: `audīvit,` → `audīvit`

298. **22:7** (punct) 2.5 capital after ? (a second question, not an alternative)
    **Apply:** `1Sam.22.7` la: `numquid` → `Numquid`

299. **22:8** (punct) 2.4 participle phrase marked off, no comma before acc.+inf.; 2.5 aut (alternative) stays lowercase, Quod (new sentence) capital
    **Apply:** `1Sam.22.8` la: `quī meam` → `quī, meam`
    **Apply:** `1Sam.22.8` la: `indicāverit,` → `indicāverit`
    **Apply:** `1Sam.22.8` la: `quod` → `Quod`

300. **22:9** (para,punct) 2.7 change of speaker (Doeg answers Saul); 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.22.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Sam.22.9` la: `“Vīdī,` → `“Vīdī`

301. **22:11** (punct) 2.4 no comma before -que joining two objects; 2.2 colon before the connecting relative → , (book convention)
    **Apply:** `1Sam.22.11` la: `pontificem,` → `pontificem`
    **Apply:** `1Sam.22.11` la: `jussit:` → `jussit,`

302. **22:13** (para,punct) 2.7 change of speaker; 2.5 capital after ? (new sentence)
    **Apply:** `1Sam.22.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Sam.22.13` la: `quæ` → `Quæ`

303. **22:15** (punct) 2.4 comma splice → ;; 2.2 colon before nam → ;
    **Apply:** `1Sam.22.15` la: `mē,` → `mē;`
    **Apply:** `1Sam.22.15` la: `impōnere:` → `impōnere;`

304. **22:17** (punct) 2.2 colon before nam → ;; 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.22.17` la: `sacerdōtēs:` → `sacerdōtēs;`
    **Apply:** `1Sam.22.17` la: `sciēbantque,` → `sciēbantque`

305. **22:22** (para,punct) 2.7 direct reply to Abiathar's reported news (change of speaker); 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.22.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Sam.22.22` la: `Saūlō:` → `Saūlō;`

306. **22:23** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.22.23` la: `metum:` → `metum;`

307. **23:1** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.23.1` la: `nūntiātum,` → `nūntiātum`

308. **23:3** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.23.3` la: `dīcerent,` → `dīcerent`

309. **23:4** (punct) 2.2 colon before the connecting relative → , (book convention); colon before enim → ;
    **Apply:** `1Sam.23.4` la: `cōnsuluit:` → `cōnsuluit,`
    **Apply:** `1Sam.23.4` la: `proficīscerētur:` → `proficīscerētur;`

310. **23:5** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.23.5` la: `commīsit:` → `commīsit;`

311. **23:7** (punct) 2.4 no comma before acc.+inf. (twice), participle phrase marked off; 2.2 verse-final colon before the main clause (23:8 coēgit) → ,
    **Apply:** `1Sam.23.7` la: `Saūlus,` → `Saūlus`
    **Apply:** `1Sam.23.7` la: `arbitrātus,` → `arbitrātus`
    **Apply:** `1Sam.23.7` la: `quī` → `quī,`
    **Apply:** `1Sam.23.7` la: `conclūsisset:` → `conclūsisset,`

312. **23:9** (punct) 2.4 participle phrase marked off whole, no comma before its acc.+inf.
    **Apply:** `1Sam.23.9` la: `mōlīrī,` → `mōlīrī`

313. **23:11** (para,punct) 2.5 capital after ? (second question); 2.7 change of speaker; 2.2 comma, not colon, where inquit follows
    **Apply:** `1Sam.23.11` la: `estne` → `Estne`
    **Apply:** `1Sam.23.11` la: `tuō.”` → `tuō.” \p`
    **Apply:** `1Sam.23.11` la: `Jōva:` → `Jōva,`

314. **23:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.23.14` la: `Zīphī:` → `Zīphī;`

315. **23:15** (punct) 2.4 participle phrase marked off whole, no comma before its acc.+inf.
    **Apply:** `1Sam.23.15` la: `igitur vidēns,` → `igitur, vidēns`

316. **23:17** (punct) 2.2 colon before etenim → ;
    **Apply:** `1Sam.23.17` la: `sit:` → `sit;`

317. **23:19** (punct) 2.4 participle phrase marked off, no comma before acc.+inf.
    **Apply:** `1Sam.23.19` la: `Zīphæī` → `Zīphæī,`
    **Apply:** `1Sam.23.19` la: `nūntiant,` → `nūntiant`

318. **23:20** (punct) 2.2 colon (contrast) → ;; 2.4 no comma before the infinitive
    **Apply:** `1Sam.23.20` la: `fuerit:` → `fuerit;`
    **Apply:** `1Sam.23.20` la: `autem,` → `autem`

319. **23:22** (punct) comma after the bracket: the sentence goes on (23:23 explōrātīsque); brackets kept round the aside
    **Apply:** `1Sam.23.22` la: `callidum)` → `callidum),`

320. **23:23** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.23.23` la: `proficīscar:` → `proficīscar;`

321. **23:27** (punct) 2.2 colon before nam → ;
    **Apply:** `1Sam.23.27` la: `monēret:` → `monēret;`

322. **23:28** (punct) 2.2 colon (consequence) → ;
    **Apply:** `1Sam.23.28` la: `īvit:` → `īvit;`

323. **24:1** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.24.1` la: `esset,` → `esset`

324. **24:2** (punct) 2.2 colon after the ablative absolute before the main verb → ,; 2.4 no comma before -que joining two objects
    **Apply:** `1Sam.24.2` la: `sēlēctīs:` → `sēlēctīs,`
    **Apply:** `1Sam.24.2` la: `Dāvīdem,` → `Dāvīdem`

325. **24:4** (punct) 2.4 no comma before acc.+inf. (twice)
    **Apply:** `1Sam.24.4` la: `comitēs,` → `comitēs`
    **Apply:** `1Sam.24.4` la: `prōmīsisset,` → `prōmīsisset`

326. **24:9** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.24.9` la: `dīcunt,` → `dīcunt`

327. **24:10** (punct) 2.2 colon before sed → ;
    **Apply:** `1Sam.24.10` la: `cohortārētur:` → `cohortārētur;`

328. **24:11** (punct) 2.2 colon after the cum clause before the main verb → ,; 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.24.11` la: `interfēcerim:` → `interfēcerim,`
    **Apply:** `1Sam.24.11` la: `intellege,` → `intellege`

329. **24:13** (punct) 2.2 second colon leads into nothing → ;
    **Apply:** `1Sam.24.13` la: `scelus’:` → `scelus’;`

330. **24:14** (punct) 2.5 capitals after ? (new question; the answer)
    **Apply:** `1Sam.24.14` la: `quem` → `Quem`
    **Apply:** `1Sam.24.14` la: `canem` → `Canem`

331. **24:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.24.15` la: `prōvidēbitque:` → `prōvidēbitque;`

332. **24:19** (punct) 2.4 no comma between object and subject
    **Apply:** `1Sam.24.19` la: `factō,` → `factō`

333. **24:20** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.24.20` la: `sciō,` → `sciō`

334. **24:21** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `1Sam.24.21` la: `Jōvam,` → `Jōvam`

335. **25:1** (punct) 2.4 no comma between the object (with its bare participle) and the verb
    **Apply:** `1Sam.25.1` la: `dēflētum,` → `dēflētum`

336. **25:3** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `1Sam.25.3` la: `Nābāl:` → `Nābāl;`
    **Apply:** `1Sam.25.3` la: `fōrmā:` → `fōrmā;`

337. **25:6** (punct) 2.4 no comma before et joining datives of one verb; none before the acc.+inf. that opens 25:7
    **Apply:** `1Sam.25.6` la: `familiæ,` → `familiæ`
    **Apply:** `1Sam.25.6` la: `dīcite,` → `dīcite`

338. **25:7** (punct) 2.4 no comma before the acc.+inf.; verse-final colon before the relative id quod (25:8) → ,
    **Apply:** `1Sam.25.7` la: `audīsse,` → `audīsse`
    **Apply:** `1Sam.25.7` la: `Carmēlō:` → `Carmēlō,`

339. **25:8** (punct) 2.2 colon leading into nothing → . (new sentence Quamobrem); brackets kept (commas would blur ita … ut)
    **Apply:** `1Sam.25.8` la: `fatēbuntur: quamobrem` → `fatēbuntur. Quamobrem`

340. **25:13** (punct) 2.2 colon leading into nothing → ; (numbers 400/200 = Hebrew)
    **Apply:** `1Sam.25.13` la: `accingant:` → `accingant;`

341. **25:14** (punct) 2.4 detached apposition; no comma before the acc.+inf.; colon leading into nothing → ;
    **Apply:** `1Sam.25.14` la: `autem` → `autem,`
    **Apply:** `1Sam.25.14` la: `uxōrī` → `uxōrī,`
    **Apply:** `1Sam.25.14` la: `“Scītō,` → `“Scītō`
    **Apply:** `1Sam.25.14` la: `sunt:` → `sunt;`

342. **25:17** (punct) 2.2 colon → ;; 2.4 no comma before et joining two ablatives
    **Apply:** `1Sam.25.17` la: `sīs:` → `sīs;`
    **Apply:** `1Sam.25.17` la: `nostrō,` → `nostrō`

343. **25:18** (punct) 2.4 no comma before et ending a series; 2.2 colon before a connecting relative → . (numbers = Hebrew)
    **Apply:** `1Sam.25.18` la: `passās,` → `passās`
    **Apply:** `1Sam.25.18` la: `palathās: quæ` → `palathās. Quæ`

344. **25:19** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.25.19` la: `secūtūram:` → `secūtūram;`

345. **25:23** (punct) 2.4 ablative absolute marked off
    **Apply:** `1Sam.25.23` la: `Abīgail` → `Abīgail,`

346. **25:25** (punct) 2.4 parenthetical quæsō marked off
    **Apply:** `1Sam.25.25` la: `Nōlī` → `Nōlī,`

347. **25:26** (punct) 2.4 no comma before the acc.+inf. (Jōvam, tē vīvere, tē … absterrērī); none before et joining two subjects; 2.2 colon → ;
    **Apply:** `1Sam.25.26` la: `est, Jōvam,` → `est Jōvam,`
    **Apply:** `1Sam.25.26` la: `certum est, tē vīvere,` → `certum est tē vīvere,`
    **Apply:** `1Sam.25.26` la: `certum est, tē ā` → `certum est tē ā`
    **Apply:** `1Sam.25.26` la: `absterrērī:` → `absterrērī;`
    **Apply:** `1Sam.25.26` la: `tuī,` → `tuī`

348. **25:27** (punct) 2.4 relative clause quod … adferō closed by a comma
    **Apply:** `1Sam.25.27` la: `adferō` → `adferō,`

349. **25:28** (punct) 2.3 colon before the dependent utque clause (25:29) → ,
    **Apply:** `1Sam.25.28` la: `ēveniat:` → `ēveniat,`

350. **25:31** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.25.31` la: `sūmptī:` → `sūmptī;`

351. **25:32** (punct) 2.2 verse-final colon before nec nōn tibi (25:33, continuing the thanks) → ,
    **Apply:** `1Sam.25.32` la: `obviam:` → `obviam,`

352. **25:33** (punct) 2.4 no comma before et joining two ablatives, none between them and the verb
    **Apply:** `1Sam.25.33` la: `faciendō,` → `faciendō`
    **Apply:** `1Sam.25.33` la: `persequendīs,` → `persequendīs`

353. **25:36** (punct) 2.4 no comma before -que joining the predicates of eum
    **Apply:** `1Sam.25.36` la: `habentem,` → `habentem`

354. **25:39** (punct) 2.2 colon → ;; 2.4 no comma between complement and verb
    **Apply:** `1Sam.25.39` la: `retorsisset:` → `retorsisset;`
    **Apply:** `1Sam.25.39` la: `dūcendā,` → `dūcendā`

355. **25:40** (punct) 2.4 no comma before the acc.+inf.; 2.2 verse-final colon closing the cum clause → ,
    **Apply:** `1Sam.25.40` la: `retulissent,` → `retulissent`
    **Apply:** `1Sam.25.40` la: `dūceret:` → `dūceret,`

356. **25:41** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.25.41` la: `respondit,` → `respondit`

357. **26:1** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.26.1` la: `nūntiāvērunt,` → `nūntiāvērunt`

358. **26:3** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.26.3` la: `vidēns,` → `vidēns`

359. **26:4** (punct) 2.4 no comma after cum before the ablative absolute (ruling 5A)
    **Apply:** `1Sam.26.4` la: `cum,` → `cum`

360. **26:5** (punct) 2.2 colon leading into nothing → ;; brackets kept (a true aside, with a comma of its own), the comma before ( moved after ) to close the ablative absolute
    **Apply:** `1Sam.26.5` la: `habēbat:` → `habēbat;`
    **Apply:** `1Sam.26.5` la: `duce,` → `duce`
    **Apply:** `1Sam.26.5` la: `habentibus)` → `habentibus),`

361. **26:6** (punct) 2.4 no comma before et joining two phrases of one verb; detached apposition; no comma before the acc.+inf.
    **Apply:** `1Sam.26.6` la: `Hettæō,` → `Hettæō`
    **Apply:** `1Sam.26.6` la: `Abīsæō` → `Abīsæō,`
    **Apply:** `1Sam.26.6` la: `Abīsæus,` → `Abīsæus`

362. **26:11** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `1Sam.26.11` la: `positam,` → `positam`

363. **26:12** (punct) 2.4 ablative absolute marked off; no comma before et joining its two nouns
    **Apply:** `1Sam.26.12` la: `illī` → `illī,`
    **Apply:** `1Sam.26.12` la: `hastā,` → `hastā`

364. **26:13** (punct) 2.4 participle phrase marked off
    **Apply:** `1Sam.26.13` la: `Dāvīd` → `Dāvīd,`

365. **26:14** (punct,para) 2.7 change of speaker inside the verse (Abner answers); 2.4 detached apposition, as 26:5
    **Apply:** `1Sam.26.14` la: `Abnērem` → `Abnērem,`
    **Apply:** `1Sam.26.14` la: `fīlium` → `fīlium,`
    **Apply:** `1Sam.26.14` la: `respondēs?”` → `respondēs?” \p`

366. **26:17** (para,punct) 2.7 change of speaker (Saul; then David, inside the verse), NRSVue breaks at 17; 2.4 participle phrase marked off
    **Apply:** `1Sam.26.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Sam.26.17` la: `Saūlus` → `Saūlus,`
    **Apply:** `1Sam.26.17` la: `fīlī?”` → `fīlī?” \p`

367. **26:18** (punct) 2.5 capital after ? (Nam); aut stays lowercase (alternative question)
    **Apply:** `1Sam.26.18` la: `nam` → `Nam`

368. **26:19** (punct) 2.3 ; after a sī/sīn clause before its main clause → ,; 2.2 colon between the two conditions → ;
    **Apply:** `1Sam.26.19` la: `īnfestum;` → `īnfestum,`
    **Apply:** `1Sam.26.19` la: `lītēs:` → `lītēs;`
    **Apply:** `1Sam.26.19` la: `sunt;` → `sunt,`

369. **26:20** (punct) 2.3 colon before the dependent quamvīs clause → ,
    **Apply:** `1Sam.26.20` la: `cadere:` → `cadere,`

370. **26:24** (punct) 2.3 ; after the dependent quemadmodum clause → ,
    **Apply:** `1Sam.26.24` la: `fuit;` → `fuit,`

371. **26:25** (para,punct) 2.7 change of speaker (Saul); 2.2 colon leading into nothing → ;; colon between main clauses with their own subjects → , before et
    **Apply:** `1Sam.26.25` la: `\v 25` → `\p \v 25`
    **Apply:** `1Sam.26.25` la: `fīlī:` → `fīlī;`
    **Apply:** `1Sam.26.25` la: `Dāvīd:` → `Dāvīd,`

372. **27:2** (punct) 2.4 detached apposition Māōchī fīlium marked off
    **Apply:** `1Sam.27.2` la: `Achim` → `Achim,`

373. **27:3** (punct) 2.4 no comma before -que/et joining words of one verb; the wives' names as apposition marked off
    **Apply:** `1Sam.27.3` la: `comitibus,` → `comitibus`
    **Apply:** `1Sam.27.3` la: `uxōribus` → `uxōribus,`
    **Apply:** `1Sam.27.3` la: `Jezrælānā,` → `Jezrælānā`

374. **27:6** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.27.6` la: `dedit:` → `dedit;`

375. **27:7** (punct) 2.3 ; before the dependent cum clause (27:8) → ,
    **Apply:** `1Sam.27.7` la: `mēnsēs;` → `mēnsēs,`

376. **27:8** (punct) 2.4 no comma after the conjunction before the ablative absolute; none before et in A, B et C; verse-final colon → , (the cum clause runs on with -que); brackets kept (commas would pile up)
    **Apply:** `1Sam.27.8` la: `intereā,` → `intereā`
    **Apply:** `1Sam.27.8` la: `Gerzæōs,` → `Gerzæōs`
    **Apply:** `1Sam.27.8` la: `faciēbat:` → `faciēbat,`

377. **27:9** (punct) 2.2 verse-final colon → ; (the long cum clause's main joint, 2.4 end)
    **Apply:** `1Sam.27.9` la: `redībat:` → `redībat;`

378. **27:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.27.11` la: `patefacerent:` → `patefacerent;`

379. **27:12** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.27.12` la: `Achis,` → `Achis`

380. **28:1** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.28.1` la: `“Scītō,` → `“Scītō`

381. **28:4** (punct) 2.4 no comma before et joining the two participles of one ablative absolute; the nested ablative absolute after quī closed, not opened
    **Apply:** `1Sam.28.4` la: `Palæstīnīs,` → `Palæstīnīs`
    **Apply:** `1Sam.28.4` la: `Isrāēlītīs` → `Isrāēlītīs,`

382. **28:6** (punct) 2.4 ruling 4B: no commas in a neque … neque list of short phrases
    **Apply:** `1Sam.28.6` la: `somnia,` → `somnia`
    **Apply:** `1Sam.28.6` la: `clāritātem,` → `clāritātem`

383. **28:7** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.28.7` la: `intellēxisset,` → `intellēxisset`

384. **28:12** (para,punct) 2.7 change of speaker; 2.4 participle phrase marked off; the book's convention: colon before a speech with inquit → , (1sam1-31-edition.md §6)
    **Apply:** `1Sam.28.12` la: `\v 12` → `\p \v 12`
    **Apply:** `1Sam.28.12` la: `mulier` → `mulier,`
    **Apply:** `1Sam.28.12` la: `adloquēns:` → `adloquēns,`

385. **28:15** (para,punct) 2.7 change of speaker; 2.2 colons leading into nothing → ;; ruling 4B neque … neque
    **Apply:** `1Sam.28.15` la: `inquiētās?”` → `inquiētās?” \p`
    **Apply:** `1Sam.28.15` la: `petunt:` → `petunt;`
    **Apply:** `1Sam.28.15` la: `vātēs,` → `vātēs`
    **Apply:** `1Sam.28.15` la: `somnia:` → `somnia;`

386. **28:21** (punct) 2.2 verse-final colon closing the sī clause before its main clause obsequere (28:22) → ,
    **Apply:** `1Sam.28.21` la: `objēcī:` → `objēcī,`

387. **28:23** (punct) 2.2 colon before sed → ;; ruling 4B tum … tum
    **Apply:** `1Sam.28.23` la: `negāvit:` → `negāvit;`
    **Apply:** `1Sam.28.23` la: `famulīs,` → `famulīs`

388. **28:24** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.28.24` la: `mactat:` → `mactat;`

389. **28:25** (punct) 2.2 colon before a new action and subject → . (as Mark 6:28 Quod puella)
    **Apply:** `1Sam.28.25` la: `appōnit: quī` → `appōnit. Quī`

390. **29:1** (punct) 2.3 ; between two coordinated cum clauses → ,
    **Apply:** `1Sam.29.1` la: `habentibus;` → `habentibus,`

391. **29:2** (punct) 2.2 verse-final colon closing the cum clauses before quæsīvērunt (29:3) → ,
    **Apply:** `1Sam.29.2` la: `incēdēbant:` → `incēdēbant,`

392. **29:3** (para,punct) 2.1 no ? after an indirect question; 2.7 a direct reply to reported speech is a change of speaker
    **Apply:** `1Sam.29.3` la: `Hebræī?` → `Hebræī. \p`

393. **29:4** (para,punct) 2.7 change of speaker; 2.4 no comma between subject and verb, none after nē before the nested sī clause, none before comparative quam
    **Apply:** `1Sam.29.4` la: `\v 4` → `\p \v 4`
    **Apply:** `1Sam.29.4` la: `prīncipēs,` → `prīncipēs`
    **Apply:** `1Sam.29.4` la: `nē,` → `nē`
    **Apply:** `1Sam.29.4` la: `possit,` → `possit`

394. **29:6** (punct) 2.4 no comma before the acc.+inf., none before -que joining its two subjects
    **Apply:** `1Sam.29.6` la: `testor,` → `testor`
    **Apply:** `1Sam.29.6` la: `mihi,` → `mihi`
    **Apply:** `1Sam.29.6` la: `cōnsuētūdinem,` → `cōnsuētūdinem`

395. **29:8** (para,punct) 2.7 change of speaker; 2.1 the ut clause belongs to the question: ? after vēnī → , (flag)
    **Apply:** `1Sam.29.8` la: `\v 8` → `\p \v 8`
    **Apply:** `1Sam.29.8` la: `vēnī?` → `vēnī,`

396. **29:9** (para,punct) 2.7 change of speaker; 2.4 no comma before the acc.+inf.
    **Apply:** `1Sam.29.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Sam.29.9` la: `equidem,` → `equidem`

397. **29:11** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.29.11` la: `reverterētur:` → `reverterētur;`

398. **30:1** (punct) 2.4 ablative absolute marked off; 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.30.1` la: `Amālēchītæ` → `Amālēchītæ,`
    **Apply:** `1Sam.30.1` la: `expugnāverant:` → `expugnāverant;`

399. **30:2** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.30.2` la: `cēperant:` → `cēperant;`

400. **30:3** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `1Sam.30.3` la: `combustum,` → `combustum`

401. **30:5** (punct) 2.4 no comma before et in a two-member list; verse-final colon leading into nothing → ;
    **Apply:** `1Sam.30.5` la: `Jezrælēnsis,` → `Jezrælēnsis`
    **Apply:** `1Sam.30.5` la: `Carmēlītæ:` → `Carmēlītæ;`

402. **30:8** (punct) 2.2 colon before enim → ; (ruling 3); verse-final colon closing the cum clause before proficīscitur (30:9) → ,
    **Apply:** `1Sam.30.8` la: `persequerētur:` → `persequerētur;`
    **Apply:** `1Sam.30.8` la: `līberātūrum:` → `līberātūrum,`

403. **30:11** (punct) 2.2 colon before a new sentence (relative connective) → .; 2.4 no comma before et joining two subjects of one verb
    **Apply:** `1Sam.30.11` la: `adductus: cui` → `adductus. Cui`
    **Apply:** `1Sam.30.11` la: `edendum,` → `edendum`

404. **30:12** (punct) 2.4 no comma before et/-que joining words, none in neque … neque (4B); the comma moved from before the bracket to after it, closing the postquam clause before quæsīvit (30:13); brackets kept round the nam aside (flag)
    **Apply:** `1Sam.30.12` la: `palatha,` → `palatha`
    **Apply:** `1Sam.30.12` la: `recēpit,` → `recēpit`
    **Apply:** `1Sam.30.12` la: `diēs,` → `diēs`
    **Apply:** `1Sam.30.12` la: `noctēs,` → `noctēs`
    **Apply:** `1Sam.30.12` la: `sūmpserat,` → `sūmpserat`
    **Apply:** `1Sam.30.12` la: `pōtiōnem)` → `pōtiōnem),`

405. **30:13** (para,punct) 2.1 no ? after an indirect question; 2.7 a direct reply to reported speech is a change of speaker
    **Apply:** `1Sam.30.13` la: `esset?` → `esset. \p`

406. **30:14** (punct) 2.4 ruling 4B: no commas in the et … et list of short phrases; the comma before the second clause kept
    **Apply:** `1Sam.30.14` la: `Cerēthēnsēs,` → `Cerēthēnsēs`
    **Apply:** `1Sam.30.14` la: `Jūdææ,` → `Jūdææ`

407. **30:15** (para,punct) 2.7 change of speaker, twice; 4B neque … neque
    **Apply:** `1Sam.30.15` la: `\v 15` → `\p \v 15`
    **Apply:** `1Sam.30.15` la: `dūcere?”` → `dūcere?” \p`
    **Apply:** `1Sam.30.15` la: `mē,` → `mē`

408. **30:18** (punct) 2.3 ; before the dependent ita ut clause (30:19) → ,
    **Apply:** `1Sam.30.18` la: `suās;` → `suās,`

409. **30:19** (punct) 2.4 ruling 4B: no commas in an aut … aut list of single words
    **Apply:** `1Sam.30.19` la: `ætātis,` → `ætātis`
    **Apply:** `1Sam.30.19` la: `sexūs,` → `sexūs`

410. **30:20** (punct) 2.4 no comma before atque joining objects of one verb
    **Apply:** `1Sam.30.20` la: `omnēs,` → `omnēs`

411. **30:21** (punct) 2.2 colon closing the ubi clause → ,; colon leading into nothing → ;; 2.4 no comma before -que joining datives
    **Apply:** `1Sam.30.21` la: `remānserant:` → `remānserant,`
    **Apply:** `1Sam.30.21` la: `Dāvīdī,` → `Dāvīdī`
    **Apply:** `1Sam.30.21` la: `mīlitibus:` → `mīlitibus;`

412. **30:22** (punct) 2.4 no comma between subject and verb, none before the acc.+inf.; 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.30.22` la: `improbissimī, negābant,` → `improbissimī negābant`
    **Apply:** `1Sam.30.22` la: `prædam:` → `prædam;`

413. **30:23** (para,punct) 2.7 a direct reply to reported speech (30:22) is a change of speaker; 2.3 colon inside the cum clause → ,
    **Apply:** `1Sam.30.23` la: `\v 23` → `\p \v 23`
    **Apply:** `1Sam.30.23` la: `dederit:` → `dederit,`

414. **30:25** (punct) 2.4 participle phrase marked off on both sides (the comma after it was splitting subject from verb)
    **Apply:** `1Sam.30.25` la: `rēs` → `rēs,`

415. **30:31** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.30.31` la: `Hebrōnēnsibus:` → `Hebrōnēnsibus;`

416. **31:1** (punct) 2.4 no comma before et joining two participles of one subject; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `1Sam.31.1` la: `Isrāēlītæ,` → `Isrāēlītæ`
    **Apply:** `1Sam.31.1` la: `occubuērunt:` → `occubuērunt;`

417. **31:2** (punct) 2.4 no comma between subject and object; detached apposition fīliōs ejus closed
    **Apply:** `1Sam.31.2` la: `Palæstīnī,` → `Palæstīnī`
    **Apply:** `1Sam.31.2` la: `ejus occīdērunt.` → `ejus, occīdērunt.`

418. **31:3** (punct) 2.4 participle phrase marked off from its subject; no comma before et joining the participles
    **Apply:** `1Sam.31.3` la: `Saūlus` → `Saūlus,`
    **Apply:** `1Sam.31.3` la: `pressus,` → `pressus`
    **Apply:** `1Sam.31.3` la: `dēprehēnsus,` → `dēprehēnsus`

419. **31:4** (punct) 2.4 no comma after nē or sed before the nested clause or ablative absolute
    **Apply:** `1Sam.31.4` la: `nē,` → `nē`
    **Apply:** `1Sam.31.4` la: `Sed,` → `Sed`

420. **31:5** (punct) 2.4 participle phrase marked off; no comma before the acc.+inf.
    **Apply:** `1Sam.31.5` la: `armiger vidēns,` → `armiger, vidēns`

421. **31:6** (punct) 2.4 ruling 4B: no commas in the et list of short members
    **Apply:** `1Sam.31.6` la: `Saūlus,` → `Saūlus`
    **Apply:** `1Sam.31.6` la: `fīliī,` → `fīliī`
    **Apply:** `1Sam.31.6` la: `armiger,` → `armiger`

422. **31:7** (punct) 2.4 no comma before -que joining phrases, none before the acc.+inf., none between subject and verb; 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.31.7` la: `vallem,` → `vallem`
    **Apply:** `1Sam.31.7` la: `videntēs,` → `videntēs`
    **Apply:** `1Sam.31.7` la: `fūgisse,` → `fūgisse`
    **Apply:** `1Sam.31.7` la: `fūgērunt:` → `fūgērunt;`
    **Apply:** `1Sam.31.7` la: `Palæstīnī,` → `Palæstīnī`

423. **31:9** (punct) 2.4 no comma before atque joining two phrases of one verb
    **Apply:** `1Sam.31.9` la: `eōrum,` → `eōrum`

424. **31:12** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Sam.31.12` la: `auferunt:` → `auferunt;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

425. **3:10** (para) 2.7 change of speaker (Samuel answers)
    **Apply:** `1Sam.3.10` la: `Samuēl.”` → `Samuēl.” \p`

426. **3:16** (para) 2.7 change of speaker (Samuel)
    **Apply:** `1Sam.3.16` la: `fīlī.”` → `fīlī.” \p`

427. **3:18** (para) 2.7 Eli's direct reply to Samuel's reported telling
    **Apply:** `1Sam.3.18` la: `patefacit.` → `patefacit. \p`

428. **3:19** (para) 2.7 the Latin turns (summary of Samuel's growth) and NRSVue break; no ¶ in 1738
    **Apply:** `1Sam.3.19` la: `\v 19` → `\p \v 19`

429. **4:16** (para) 2.7 change of speaker (Eli) inside the verse
    **Apply:** `1Sam.4.16` la: `effūgī.”` → `effūgī.” \p`

430. **5:6** (para) 2.7 the Latin turns (Dagon's story closed by the aside of 5:5; God's plague begins) and the NRSVue breaks here; 1554 marks H. here too
    **Apply:** `1Sam.5.6` la: `\v 6` → `\p \v 6`

431. **6:3** (para) 2.7 a direct reply to reported speech is a change of speaker (the priests)
    **Apply:** `1Sam.6.3` la: `\v 3` → `\p \v 3`

432. **6:17** (para) 2.7 the Latin turns to an appended account of the offerings (autem) and the NRSVue breaks here
    **Apply:** `1Sam.6.17` la: `\v 17` → `\p \v 17`

433. **9:7** (para) 2.7 change of speaker (Saul)
    **Apply:** `1Sam.9.7` la: `\v 7` → `\p \v 7`

434. **9:8** (para) 2.7 change of speaker (the servant)
    **Apply:** `1Sam.9.8` la: `\v 8` → `\p \v 8`

435. **9:10** (para) 2.7 change of speaker (Saul)
    **Apply:** `1Sam.9.10` la: `\v 10` → `\p \v 10`

436. **9:18** (para) 2.7 the meeting at the gate; a new speaker (Saul) after the LORD's speech of 9:16
    **Apply:** `1Sam.9.18` la: `\v 18` → `\p \v 18`

437. **9:21** (para) 2.7 change of speaker (Saul)
    **Apply:** `1Sam.9.21` la: `\v 21` → `\p \v 21`

438. **10:12** (para) 2.7 change of speaker (a man answers the onlookers of 10:11)
    **Apply:** `1Sam.10.12` la: `\v 12` → `\p \v 12`

439. **11:14** (para) 2.7 a new speech, not an answer (Samuel's call to Gilgal); the NRSVue breaks here
    **Apply:** `1Sam.11.14` la: `\v 14` → `\p \v 14`

440. **14:7** (para) 2.7 change of speaker (the armour-bearer)
    **Apply:** `1Sam.14.7` la: `\v 7` → `\p \v 7`

441. **14:8** (para) 2.7 change of speaker (Jonathan)
    **Apply:** `1Sam.14.8` la: `\v 8` → `\p \v 8`

442. **14:12** (para) 2.7 change of speaker inside the verse (Jonathan answers the garrison)
    **Apply:** `1Sam.14.12` la: `docēbimus.”` → `docēbimus.” \p`

443. **14:36** (para) 2.7 paragraph at the night pursuit and the consulting of God (NRSVue breaks here; a new sentence and action after the altar, 14:35)
    **Apply:** `1Sam.14.36` la: `\v 36` → `\p \v 36`

444. **14:40** (para) 2.7 change of speaker inside the verse (the people answer)
    **Apply:** `1Sam.14.40` la: `alterā.”` → `alterā.” \p`

445. **14:41** (para) 2.7 change of speaker (Saul, after the people's answer)
    **Apply:** `1Sam.14.41` la: `\v 41` → `\p \v 41`

446. **14:43** (para) 2.7 change of speaker inside the verse (Jonathan); the NRSVue's break at 14:43 falls inside Castellio's sentence begun at 14:42 Et cum
    **Apply:** `1Sam.14.43` la: `fēcerīs.”` → `fēcerīs.” \p`

447. **14:44** (para) 2.7 change of speaker (Saul)
    **Apply:** `1Sam.14.44` la: `\v 44` → `\p \v 44`

448. **14:49** (para) 2.7 paragraph at Saul's family (NRSVue breaks; the Latin turns from his wars)
    **Apply:** `1Sam.14.49` la: `\v 49` → `\p \v 49`

449. **15:14** (para) 2.7 change of speaker (Saul → Samuel)
    **Apply:** `1Sam.15.14` la: `\v 14` → `\p \v 14`

450. **15:16** (para) 2.7 change of speaker at the verse and again at Saul's answer
    **Apply:** `1Sam.15.16` la: `\v 16` → `\p \v 16`
    **Apply:** `1Sam.15.16` la: `nocte?”` → `nocte?” \p`

451. **15:20** (para) 2.7 change of speaker
    **Apply:** `1Sam.15.20` la: `\v 20` → `\p \v 20`

452. **15:26** (para) 2.7 change of speaker
    **Apply:** `1Sam.15.26` la: `\v 26` → `\p \v 26`

453. **16:8** (para) 2.7 change of speaker (Jova → Samuel), the paragraph taking Jesse's action that introduces it
    **Apply:** `1Sam.16.8` la: `\v 8` → `\p \v 8`

454. **17:29** (para) 2.7 change of speaker
    **Apply:** `1Sam.17.29` la: `\v 29` → `\p \v 29`

455. **17:33** (para) 2.7 change of speaker
    **Apply:** `1Sam.17.33` la: `\v 33` → `\p \v 33`

456. **17:55** (para) 2.7 change of speaker inside the verse
    **Apply:** `1Sam.17.55` la: `Abnēr?”` → `Abnēr?” \p`

457. **17:56** (para) 2.7 change of speaker
    **Apply:** `1Sam.17.56` la: `\v 56` → `\p \v 56`

458. **18:18** (para) 2.7 change of speaker
    **Apply:** `1Sam.18.18` la: `\v 18` → `\p \v 18`

459. **19:8** (para) 2.7 new episode (the war again); NRSVue breaks here
    **Apply:** `1Sam.19.8` la: `\v 8` → `\p \v 8`

460. **20:2** (para) 2.7 change of speaker (Jonathan answers)
    **Apply:** `1Sam.20.2` la: `\v 2` → `\p \v 2`

461. **20:4** (para) 2.7 change of speaker
    **Apply:** `1Sam.20.4` la: `\v 4` → `\p \v 4`

462. **20:5** (para) 2.7 change of speaker
    **Apply:** `1Sam.20.5` la: `\v 5` → `\p \v 5`

463. **20:11** (para) 2.7 change of speaker
    **Apply:** `1Sam.20.11` la: `\v 11` → `\p \v 11`

464. **22:12** (para) 2.7 change of speaker inside the verse
    **Apply:** `1Sam.22.12` la: `nāte.”` → `nāte.” \p`

465. **22:16** (para) 2.7 change of speaker
    **Apply:** `1Sam.22.16` la: `\v 16` → `\p \v 16`

466. **23:12** (para) 2.7 change of speaker, twice
    **Apply:** `1Sam.23.12` la: `\v 12` → `\p \v 12`
    **Apply:** `1Sam.23.12` la: `dēditūrī?”` → `dēditūrī?” \p`

467. **23:21** (para) 2.7 change of speaker (Saul answers the Ziphites)
    **Apply:** `1Sam.23.21` la: `\v 21` → `\p \v 21`

468. **25:43** (para) 2.7 the text turns to David's wives (summary), NRSVue breaks here
    **Apply:** `1Sam.25.43` la: `\v 43` → `\p \v 43`

469. **26:9** (para) 2.7 change of speaker (David answers Abishai); Hebrew פ
    **Apply:** `1Sam.26.9` la: `\v 9` → `\p \v 9`

470. **26:15** (para) 2.7 change of speaker (David)
    **Apply:** `1Sam.26.15` la: `\v 15` → `\p \v 15`

471. **26:22** (para) 2.7 change of speaker (David answers Saul)
    **Apply:** `1Sam.26.22` la: `\v 22` → `\p \v 22`

472. **28:2** (para) 2.7 a paragraph at each change of speaker
    **Apply:** `1Sam.28.2` la: `\v 2` → `\p \v 2`
    **Apply:** `1Sam.28.2` la: `facinora.”` → `facinora.” \p`

473. **28:9** (para) 2.7 change of speaker
    **Apply:** `1Sam.28.9` la: `\v 9` → `\p \v 9`

474. **28:10** (para) 2.7 change of speaker
    **Apply:** `1Sam.28.10` la: `\v 10` → `\p \v 10`

475. **28:11** (para) 2.7 change of speaker, inside the verse too
    **Apply:** `1Sam.28.11` la: `\v 11` → `\p \v 11`
    **Apply:** `1Sam.28.11` la: `ēliciam?”` → `ēliciam?” \p`

476. **28:13** (para) 2.7 change of speaker, inside the verse too
    **Apply:** `1Sam.28.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Sam.28.13` la: `vidēs?”` → `vidēs?” \p`

477. **28:16** (para) 2.7 change of speaker
    **Apply:** `1Sam.28.16` la: `\v 16` → `\p \v 16`

478. **31:8** (para) 2.7 paragraph at 8 (the next day; 1738 ¶ and the NRSVue)
    **Apply:** `1Sam.31.8` la: `\v 8` → `\p \v 8`

## Edge cases, for Nathan

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-13: "Accept them")

**Claude's recommendation (2026-12-13): accept all 61.** Each was read in its verse.
- **Paragraphs** (1:12, 2:26, 6:13, 7:12, 13:19, 14:52, 15:34, 16:6, 17:19, 17:51, 18:6, 18:8, 18:30, 21:7, 23:13, 25:9, 25:37, 27:5, 30:16; inside a verse at 9:26 and 20:24, where 1738 itself indents; 14:37's break moved to 14:36): each falls where the narrative turns to a new scene or time, mostly where the NRSVue breaks. None separates a speech from its *inquit*.
- **Questions:** 5:8, 12:3 and 19:17 are true indirect questions with subjunctives, so they lose their `?`. 6:20 keeps its `?` (a rhetorical question carried into reported speech, as Judges 11:7). 10:24 and 22:14 join into one question what depends on it. 14:29–30 *Quid sī comēdissent …?* is Jonathan's own question. 29:5 announces the song with a colon and closes the question after it.
- **Brackets → commas** (10:19, 12:6, 14:21, 15:17, 15:22, 23:25, 25:29, 27:1), as at 2:22. Brackets are kept at 17:26, 17:39, 23:22 and 23:26, where commas would pile up or the bracket holds a whole question.
- **New sentence after *inquit*** (3:17, 25:35, 26:21) where the speech's first sentence is complete, as 26:9 already has it. 28:17–18 takes *quoniam … proptereā* together, as the Hebrew's "because … therefore".
- **10:5** carries the slip *cytharā* → *citharā* (Gaffiot *cithara*). Nehemiah 12:27 *cytharīs* is corrected in `data/review/cithara-spelling.md`.
- The rest are commas and colons under the style rules: 2:34, 4:20, 9:20, 15:10, 15:23, 16:21, 17:34, 17:45, 20:21, 20:27, 20:30, 25:4, 26:8, 30:26, 31:11.

**Applied under the standing order (items 1–478)**, among them nine slips:
- **4:18** *in deorsum* → *in dorsum*: 1573 prints *in dorſum*, as does Wikisource; it means "backward", as in the Hebrew.
- **17:9, 17:50, 23:2** *vīct-* → *vict-* (from *vincō*). Every other *vīct-* in the edition is from *vīvō* and right.
- **19:19** *nūntiātā* (an ablative absolute), **21:4** *sī modo*, **25:10** *Isne*, **25:12** *repetītō*, **28:14** *pænulā*.
- **26:7** *ostendunt* → *offendunt*: 1738 prints an *ff* ligature, read on leaf 352, and 1573 has *offendunt*. The printed text's fix is in `data/review/1sam-orig-fixes.md`, for Nathan.

**Checked and kept as Castellio's:** 17:46 *conpingit* (1573 *cōpingit*), 22:8 *servī meī* (1573 *ſerui mei*), 24:10 *fēcerat*, 28:3, 28:6 *clāritātem*. Every existing note was found accurate and kept. The notes at 14:51, 17:12, 17:50 and 22:20 now stand before their punctuation.

479. **1:12** (para) 2.7 NRSVue break; the Latin turns to Eli watching (new sentence after the vow); no ¶ in 1738
    **Apply:** `1Sam.1.12` la: `\v 12` → `\p \v 12`

480. **2:26** (para,punct) 2.7 NRSVue break, the Latin turns back to Samuel (Intereā), no ¶ in 1738; 2.4 no commas in the tum … tum and et … et pairs (ruling 4B lists tum … tum)
    **Apply:** `1Sam.2.26` la: `\v 26` → `\p \v 26`
    **Apply:** `1Sam.2.26` la: `Jōvam,` → `Jōvam`
    **Apply:** `1Sam.2.26` la: `hominēs,` → `hominēs`
    **Apply:** `1Sam.2.26` la: `fīēbat,` → `fīēbat`

481. **2:34** (punct) 2.4 no comma before the accusative and infinitive; 2.2 it explains hoc, so a colon (or no mark)
    **Apply:** `1Sam.2.34` la: `habētō,` → `habētō:`

482. **3:17** (para,punct) 2.7 change of speaker (Eli again); 2.5 the question ends at ?, the tag inquit closes it, Nōlī begins a new sentence (edge: or keep inquit, “nōlī); 2.2 colon → ;
    **Apply:** `1Sam.3.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Sam.3.17` la: `inquit, “nōlī` → `inquit. “Nōlī`
    **Apply:** `1Sam.3.17` la: `cēlāre:` → `cēlāre;`

483. **4:20** (punct) 2.2/2.3 the colon closes the cum clause before the main clause illa nihil respondit → comma (edge: the comma before fīlium enim stays because the reason is inside the cum clause; a ; there would split it)
    **Apply:** `1Sam.4.20` la: `peperisse:` → `peperisse,`

484. **5:8** (punct) 2.1 true indirect question (esset) loses ?: full stop (high); 2.4 colon before a reported acc. and inf. removed (edge: the colon announces no direct speech)
    **Apply:** `1Sam.5.8` la: `esset?` → `esset.`
    **Apply:** `1Sam.5.8` la: `respondērunt:` → `respondērunt`

485. **6:13** (para) 2.7 new place and people (the reapers of Beth-shemesh) and the NRSVue breaks here; edge: 1738 has no indent and the present text none
    **Apply:** `1Sam.6.13` la: `\v 13` → `\p \v 13`

486. **6:20** (punct) 2.4 detached apposition tam augustum Deum marked off; colon before the alternative aut-clause → comma; edge: the final ? kept as a rhetorical question carried into reported speech (who can stand before God?), though the second member is a real question
    **Apply:** `1Sam.6.20` la: `Jōvam` → `Jōvam,`
    **Apply:** `1Sam.6.20` la: `Deum cōnsistere:` → `Deum, cōnsistere,`

487. **7:12** (para) 2.7 paragraph: the memorial stone after the battle, a new act; the NRSVue breaks; 1738 does not (edge)
    **Apply:** `1Sam.7.12` la: `\v 12` → `\p \v 12`

488. **9:20** (punct) 2.2/2.4 comma before the acc. and inf. explaining hoc → colon (edge: or no mark); no comma before et joining two phrases of one verb; colon before repertæ sunt kept (explanation)
    **Apply:** `1Sam.9.20` la: `est,` → `est:`
    **Apply:** `1Sam.9.20` la: `ūnum,` → `ūnum`
    **Apply:** `1Sam.9.20` la: `familiam,` → `familiam`

489. **9:26** (para) 2.7 paragraph inside the verse at Cumque, where 1738 indents (the anointing scene; the NRSVue breaks just after, at 9:27); the break at the verse start kept (edge)
    **Apply:** `1Sam.9.26` la: `dīmittere.”` → `dīmittere.” \p`

490. **10:5** (slip,punct) S: cytharā → citharā (Gaffiot cithara; the macron tool knows no cythara; the text has citharā 9×, cythar- only here and Neh 12:27 cytharīs); colon before the relative ubi → comma (edge: ; would also do for this connecting relative); verse-final colon before the relative cum quibus (10:6) → comma
    **Apply:** `1Sam.10.5` la: `præsidia:` → `præsidia,`
    **Apply:** `1Sam.10.5` la: `cytharā, vāticinantium:` → `citharā, vāticinantium,`

491. **10:19** (punct) paren flag: brackets round a relative clause → commas (rule card, decision 101, as 2:22); edge because the relative is an aside the sentence could lose
    **Apply:** `1Sam.10.19` la: `vestrum (per` → `vestrum, per`
    **Apply:** `1Sam.10.19` la: `dēfēnsī)` → `dēfēnsī,`

492. **10:20** (para,punct) 2.7 paragraph at the casting of lots (the NRSVue breaks; the Latin turns from speech to action; 1738 none); verse-final colon → ; (10:21 begins with the connecting relative quā)
    **Apply:** `1Sam.10.20` la: `\v 20` → `\p \v 20`
    **Apply:** `1Sam.10.20` la: `obvēnit:` → `obvēnit;`

493. **10:24** (punct) after-? flag: the ut clause (how no one equals him) depends on Vidētisne, one question → ? after Jōva becomes a comma (or keep ? and capitalize Ut?)
    **Apply:** `1Sam.10.24` la: `Jōva?` → `Jōva,`

494. **12:3** (punct) after-? flags (3): the questions are indirect (subjunctives after respondēte) → ? removed, commas; ; before et vōbīs satisfaciam (main clause); no comma before -que/aut joining phrases or verbs sharing. Edge: or keep them as direct questions with capitals (Ecquem, Ā quō, Et)?
    **Apply:** `1Sam.12.3` la: `Jōvā,` → `Jōvā`
    **Apply:** `1Sam.12.3` la: `ēripuerim?` → `ēripuerim,`
    **Apply:** `1Sam.12.3` la: `fraudāverim,` → `fraudāverim`
    **Apply:** `1Sam.12.3` la: `oppresserim?` → `oppresserim,`
    **Apply:** `1Sam.12.3` la: `connīvērem?` → `connīvērem;`

495. **12:6** (punct) paren flag: brackets round relative clauses → commas (as 10:19, 2:22); edge as 10:19
    **Apply:** `1Sam.12.6` la: `Jōvam (quī` → `Jōvam, quī`
    **Apply:** `1Sam.12.6` la: `Ægyptō)` → `Ægyptō,`

496. **13:19** (para,punct) 2.7 paragraph at the new topic, the smiths (NRSVue breaks; the Latin turns); 2.2 colon before the connecting relative quod → ; (edge: the colon could stand as announcing the reason)
    **Apply:** `1Sam.13.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Sam.13.19` la: `fīnibus:` → `fīnibus;`

497. **14:21** (punct) paren flag: brackets round the relative that identifies which Hebrews → commas (decision 101, as 10:19); edge
    **Apply:** `1Sam.14.21` la: `Hebræī (quī` → `Hebræī, quī`
    **Apply:** `1Sam.14.21` la: `clauserant)` → `clauserant,`

498. **14:29** (para,punct) 2.7 change of speaker (Jonathan answers the soldier); verse-final colon → . because 14:30 is a separate question (edge, with 14:30)
    **Apply:** `1Sam.14.29` la: `\v 29` → `\p \v 29`
    **Apply:** `1Sam.14.29` la: `gustāvī:` → `gustāvī.`

499. **14:30** (punct) 2.1 quid sī … comēdissent is a direct question (what if they had eaten…?): capital, ? at its end; inner colon before the cum clause → comma. Edge: alternatively keep the colon after gustāvī and a lowercase quid
    **Apply:** `1Sam.14.30` la: `quid` → `Quid`
    **Apply:** `1Sam.14.30` la: `esset:` → `esset,`
    **Apply:** `1Sam.14.30` la: `est.”` → `est?”`

500. **14:37** (para,punct) 2.7 the break moves to 14:36 (the BSB's break here mid-scene, NRSVue none; edge); 2.4 participle phrase marked off
    **Apply:** `1Sam.14.37` la: `\p \v 37` → `\v 37`
    **Apply:** `1Sam.14.37` la: `Deus` → `Deus,`

501. **14:52** (para,punct) 2.7 paragraph at the closing summary (NRSVue sets 14:52 apart; edge, a two-sentence paragraph); 2.4 no comma after the conjunction Itaque before the nested clause (ruling 5A)
    **Apply:** `1Sam.14.52` la: `\v 52` → `\p \v 52`
    **Apply:** `1Sam.14.52` la: `Itaque,` → `Itaque`

502. **15:10** (punct) 2.4 participle phrase closed by a comma (none after Itaque); verse-final colon before the accusative and infinitive of 15:11 (sē pænitēre) removed, as no comma before acc.+inf. (edge: the colon before reported speech)
    **Apply:** `1Sam.15.10` la: `locūtus` → `locūtus,`
    **Apply:** `1Sam.15.10` la: `dīxit:` → `dīxit`

503. **15:17** (punct) flag paren: brackets round the ut clause → commas (edge, as this book's other brackets); verse-final colon closing the cum clause before the main question cūr (15:18) → comma
    **Apply:** `1Sam.15.17` la: `condiciōne (ut` → `condiciōne, ut`
    **Apply:** `1Sam.15.17` la: `vidēbāre)` → `vidēbāre,`
    **Apply:** `1Sam.15.17` la: `sīs:` → `sīs,`

504. **15:22** (para,punct) 2.7 change of speaker; 2.2 the speech has its inquit, so comma after At Samuēl (as 15:15, 15:20, 15:24); colon between parallel lines → ;; flag paren: brackets round ut tū sciās → commas (edge)
    **Apply:** `1Sam.15.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Sam.15.22` la: `Samuēl:` → `Samuēl,`
    **Apply:** `1Sam.15.22` la: `Obœdientia (ut` → `Obœdientia, ut`
    **Apply:** `1Sam.15.22` la: `sciās)` → `sciās,`
    **Apply:** `1Sam.15.22` la: `sacrificiō:` → `sacrificiō;`

505. **15:23** (punct) 2.4 no comma between the infinitive subjects and their verbs; 2.2 colon between parallel lines → ;; edge: no comma before comparative ac after eādem (as before comparative quam)
    **Apply:** `1Sam.15.23` la: `pārēre,` → `pārēre`
    **Apply:** `1Sam.15.23` la: `magicum:` → `magicum;`
    **Apply:** `1Sam.15.23` la: `esse,` → `esse`
    **Apply:** `1Sam.15.23` la: `pōnitur,` → `pōnitur`

506. **15:34** (para) 2.7 new scene (each goes home), the NRSVue breaks here; 1738 does not (edge)
    **Apply:** `1Sam.15.34` la: `\v 34` → `\p \v 34`

507. **16:6** (para) 2.7 the sons arrive: the NRSVue breaks here, 1738 does not (edge)
    **Apply:** `1Sam.16.6` la: `\v 6` → `\p \v 6`

508. **16:21** (punct) 2.4 participle phrases marked off: Dāvīd, … profectus,; the comma after Saūlus (between subject and verb) moved to close ejus … captus amōre (edge: the participle phrase stands before its subject)
    **Apply:** `1Sam.16.21` la: `Dāvīd` → `Dāvīd,`
    **Apply:** `1Sam.16.21` la: `amōre Saūlus,` → `amōre, Saūlus`

509. **17:19** (para,punct) EDGE para: new scene (David sets out), NRSVue breaks, 1738 does not; 2.4 no comma before -que (high)
    **Apply:** `1Sam.17.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Sam.17.19` la: `Saūlō,` → `Saūlō`

510. **17:34** (para,punct) 2.7 change of speaker (high); EDGE: participle phrase marked off as gregem adortus (ūnā cum ursō read with leō)
    **Apply:** `1Sam.17.34` la: `\v 34` → `\p \v 34`
    **Apply:** `1Sam.17.34` la: `ursō` → `ursō,`

511. **17:45** (para,punct) 2.7 change of speaker (high); 2.2 colon before at → ; (high); EDGE: participle phrases gladiō…frētus and frētus nōmine… marked off
    **Apply:** `1Sam.17.45` la: `\v 45` → `\p \v 45`
    **Apply:** `1Sam.17.45` la: `mē` → `mē,`
    **Apply:** `1Sam.17.45` la: `adgrederis:` → `adgrederis;`
    **Apply:** `1Sam.17.45` la: `adgredior` → `adgredior,`

512. **17:51** (para,punct) EDGE para: the rout begins (NRSVue breaks here; 1738 breaks at 54, the present text nowhere); 2.4 no comma after atque before the nested clause (high); 2.2 verse-final colon before the relative quōs → ; (high)
    **Apply:** `1Sam.17.51` la: `atque,` → `atque`
    **Apply:** `1Sam.17.51` la: `perimit.` → `perimit. \p`
    **Apply:** `1Sam.17.51` la: `capessunt:` → `capessunt;`

513. **18:6** (para,punct) EDGE para: new episode (the return), NRSVue breaks, 1738 does not; 2.4 ablative absolutes marked off (Accidit autem, …, ut)
    **Apply:** `1Sam.18.6` la: `\v 6` → `\p \v 6`
    **Apply:** `1Sam.18.6` la: `autem` → `autem,`

514. **18:8** (para) EDGE para: \m → \p, Saul's reaction (NRSVue breaks; 1738 does not); colon before his reported thought kept
    **Apply:** `1Sam.18.8` la: `\m \v 8` → `\p \v 8`

515. **18:30** (para,punct) EDGE para: new turn (the Philistine campaigns), NRSVue breaks; 2.4 no commas round comparative quam without its own verb (high)
    **Apply:** `1Sam.18.30` la: `\v 30` → `\p \v 30`
    **Apply:** `1Sam.18.30` la: `prūdentius,` → `prūdentius`
    **Apply:** `1Sam.18.30` la: `Saūlīnī,` → `Saūlīnī`

516. **19:17** (punct) 2.1 true indirect question after quærentī: ? → , (edge: a reproach, but formally indirect; Wikisource has no ?); no comma before acc.+inf.
    **Apply:** `1Sam.19.17` la: `dīmīsisset?` → `dīmīsisset,`
    **Apply:** `1Sam.19.17` la: `Mīchol,` → `Mīchol`

517. **20:21** (punct) edge: colon before the connecting relative Cui puerō → . (a comma would chain one sentence through 20:20-21); no comma before acc.+inf.; ; after the sī clause → ,; colon before nam → ;; colon before the oath → ;
    **Apply:** `1Sam.20.21` la: `petat: cui` → `petat. Cui`
    **Apply:** `1Sam.20.21` la: `dīxerō,` → `dīxerō`
    **Apply:** `1Sam.20.21` la: `ipsum;` → `ipsum,`
    **Apply:** `1Sam.20.21` la: `venītō:` → `venītō;`
    **Apply:** `1Sam.20.21` la: `perīculum:` → `perīculum;`

518. **20:24** (para) edge: the break moved inside the verse to Igitur, where 1738 indents (the feast begins); Latuit closes the scene of 20:11-23
    **Apply:** `1Sam.20.24` la: `\p \v 24` → `\v 24`
    **Apply:** `1Sam.20.24` la: `agrō.` → `agrō. \p`

519. **20:27** (para,punct) edge: paragraph at the second day (NRSVue breaks at 20:26, inside Castellio's sentence 24-26); 4B no comma in the short neque … neque list
    **Apply:** `1Sam.20.27` la: `\v 27` → `\p \v 27`
    **Apply:** `1Sam.20.27` la: `prīdiē,` → `prīdiē`

520. **20:30** (punct) edge: colon after the ō-address → ! (an exclamation with ō, 2.1; Wikisource !) and Quasi capital; no comma before acc.+inf.; colon before ad tuum → ,
    **Apply:** `1Sam.20.30` la: `prōgeniēs: quasi` → `prōgeniēs! Quasi`
    **Apply:** `1Sam.20.30` la: `nesciam,` → `nesciam`
    **Apply:** `1Sam.20.30` la: `esse:` → `esse,`

521. **21:7** (para) edge: Doeg set apart as the NRSVue does (an aside the story needs for ch. 22); a one-sentence paragraph
    **Apply:** `1Sam.21.7` la: `\v 7` → `\p \v 7`

522. **22:14** (para,punct) 2.7 change of speaker (NRSVue too); edge: ? → , before fidēlī…habitō, datives in apposition to Dāvīde inside the one question (else capital Fidēlī)
    **Apply:** `1Sam.22.14` la: `\v 14` → `\p \v 14`
    **Apply:** `1Sam.22.14` la: `comparandus?` → `comparandus,`

523. **23:13** (para,punct) 2.4 no comma before acc.+inf.; edge: paragraph after the oracle's dialogue (the narrative turns to the departure; NRSVue has none)
    **Apply:** `1Sam.23.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Sam.23.13` la: `est,` → `est`

524. **23:25** (punct) edge: brackets round the relative clause → commas (book convention); 2.2 colon before the connecting relative → . (new action, new subject; as the following Quod ubi)
    **Apply:** `1Sam.23.25` la: `quærendum (quī` → `quærendum, quī`
    **Apply:** `1Sam.23.25` la: `versābātur)` → `versābātur,`
    **Apply:** `1Sam.23.25` la: `est: quod` → `est. Quod`

525. **25:4** (punct) 2.4 Nābālem is the subject of the acc.+inf. inside the cum clause (fronted); no comma before the acc.+inf. nor inside it (= Wikisource); edge: the fronted word sits outside the cum
    **Apply:** `1Sam.25.4` la: `Nābālem,` → `Nābālem`
    **Apply:** `1Sam.25.4` la: `Dāvīd,` → `Dāvīd`

526. **25:9** (para,punct) 2.7 new scene (the men at Nabal's), NRSVue breaks here; 2.4 participle phrase marked off; edge: a further \p before Ac postquam (Nabal answers) would leave a one-sentence paragraph, not done
    **Apply:** `1Sam.25.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Sam.25.9` la: `famulī` → `famulī,`

527. **25:29** (punct) 2.4 no comma after utque before the nested sī clause, none before -que joining two predicates; edge: brackets round the parenthesis ut ita loquar → commas (book convention)
    **Apply:** `1Sam.25.29` la: `utque,` → `utque`
    **Apply:** `1Sam.25.29` la: `tibi,` → `tibi`
    **Apply:** `1Sam.25.29` la: `fasce (ut` → `fasce, ut`
    **Apply:** `1Sam.25.29` la: `loquar)` → `loquar,`

528. **25:35** (punct) 2.4 no comma after et; edge: the command is complete, Ēn begins a new sentence after inquit (as 26:9 inquit. “Quis …)
    **Apply:** `1Sam.25.35` la: `et,` → `et`
    **Apply:** `1Sam.25.35` la: `inquit, “ēn` → `inquit. “Ēn`

529. **25:37** (para,punct) 2.2 colon → ;; 2.4 no comma before et joining two ablatives; edge 2.7: new time (morning), NRSVue breaks at 37 (1738 does not), leaving 25:36 a paragraph of one sentence as in the NRSVue
    **Apply:** `1Sam.25.37` la: `\v 37` → `\p \v 37`
    **Apply:** `1Sam.25.37` la: `narrāvit:` → `narrāvit;`
    **Apply:** `1Sam.25.37` la: `dēfectiōne,` → `dēfectiōne`

530. **26:8** (punct) 2.2 colon leading into nothing → .; edge: . (statement, then a question) rather than ;
    **Apply:** `1Sam.26.8` la: `manum: vīs,` → `manum. Vīs,`

531. **26:21** (punct) edge 2.5: Peccāvī is a complete sentence; Revertere begins a new one after inquit (as 26:9)
    **Apply:** `1Sam.26.21` la: `inquit, “revertere,` → `inquit. “Revertere,`

532. **27:1** (punct) 2.4 no comma before the acc.+inf.; 2.3 ; inside the cum clause → ,; verse-final colon → , (the cum clause closes before contulit, 27:2); edge: brackets round the quō clause → commas (the book's convention; it is a purpose clause the sentence could lose)
    **Apply:** `1Sam.27.1` la: `Dāvīd,` → `Dāvīd`
    **Apply:** `1Sam.27.1` la: `perimerētur;` → `perimerētur,`
    **Apply:** `1Sam.27.1` la: `fīnēs (quō` → `fīnēs, quō`
    **Apply:** `1Sam.27.1` la: `dēsineret)` → `dēsineret,`
    **Apply:** `1Sam.27.1` la: `ēvāderet:` → `ēvāderet,`

533. **27:5** (para,punct) 2.4 no comma after nē before the nested relative; edge: 2.7 paragraph at 5 (David's request, a new step; the NRSVue breaks here; 1738 breaks at 6)
    **Apply:** `1Sam.27.5` la: `\v 5` → `\p \v 5`
    **Apply:** `1Sam.27.5` la: `nē,` → `nē`

534. **28:17** (punct) 2.2 colon → ;; edge: verse-final ; → . because quoniam (28:18) opens the clause that proptereā resumes (Hebrew ka'ăšer … ʿal-kēn)
    **Apply:** `1Sam.28.17` la: `prædīxit:` → `prædīxit;`
    **Apply:** `1Sam.28.17` la: `Dāvīdī;` → `Dāvīdī.`

535. **28:18** (punct) edge: the quoniam clause taken with proptereā (Hebrew "because … therefore"): capital, colon → ,
    **Apply:** `1Sam.28.18` la: `quoniam` → `Quoniam`
    **Apply:** `1Sam.28.18` la: `obtemperāstī:` → `obtemperāstī,`

536. **29:5** (punct) edge: the ? after dēcantātus → : (the song is the carmen announced; the one question closes after it, as 21:11 illud: …)
    **Apply:** `1Sam.29.5` la: `dēcantātus?` → `dēcantātus:`

537. **30:16** (para) edge: 2.7 paragraph at 16 (the camp found; the NRSVue breaks here; a new sentence after the Egyptian's speech)
    **Apply:** `1Sam.30.16` la: `\v 16` → `\p \v 16`

538. **30:26** (punct) 2.4 no comma between subject and verb, none before the acc.+inf.; detached apposition amīcīs suīs; colon before the participle → ,; edge: the participle phrase profectus Siceleg marked off round the subject
    **Apply:** `1Sam.30.26` la: `Deinde` → `Deinde,`
    **Apply:** `1Sam.30.26` la: `Siceleg Dāvīd,` → `Siceleg, Dāvīd`
    **Apply:** `1Sam.30.26` la: `Jūdæīs` → `Jūdæīs,`
    **Apply:** `1Sam.30.26` la: `suīs: significāns,` → `suīs, significāns`

539. **31:11** (punct) 2.4 indirect question marked off; verse-final colon closing the ablative absolute before proficīscuntur (31:12) → ,; edge: the comma after audītō
    **Apply:** `1Sam.31.11` la: `audītō` → `audītō,`
    **Apply:** `1Sam.31.11` la: `Palæstīnī:` → `Palæstīnī,`
