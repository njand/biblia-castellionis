# 1Kgs: the final audit's changes

Built by `python -m pipeline audit 1Kgs --proposals` from the readers' verses (`data/review/audit/1Kgs/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:25** (slip,punct) S: Adōniamque → Adōnīamque, the text's form everywhere else (Adōnīam 5×, Adōnīās); 2.3 colon before the cum-clause of 1:26 → comma
    **Apply:** `1Kgs.1.25` la: `Adōniamque` → `Adōnīamque`
    **Apply:** `1Kgs.1.25` la: `salūtant:` → `salūtant,`

2. **5:9** (slip,punct) S: obsequeris (present) → future obsequēris, parallel to dēvehent, mittam, āvehēs (Hebrew yiqtol); 1738 obsequeris leaf 396 col. 0 line 40; 2.4 participle phrase marked off
    **Apply:** `1Kgs.5.9` la: `ego` → `ego,`
    **Apply:** `1Kgs.5.9` la: `obsequeris.”` → `obsequēris.”`

3. **5:16** (slip) S: operis (genitive of opus) cannot follow præsum; operīs, dative plural of operæ, the workmen (Hebrew: who ruled over the people doing the work); 1738 operis leaf 396 col. 1 line 65
    **Apply:** `1Kgs.5.16` la: `operis.` → `operīs.`

4. **7:9** (slip,punct) S: dēfectīs (dēficiō) makes no sense with serrā; Hebrew מְגֹרָרוֹת בַּמְּגֵרָה "sawn with the saw" = dēsectīs (dēsecō), long ſ read as f; read line leaf 398 col 0 line 39 "serraque defe-" (page and 1573 to check); 2.4 no comma before et/-que joining attributes, tum … tum and et … et without commas (4B) [Claude, 2026-12-14: leaf 398 col 0 line 39 enlarged shows long ſ without a crossbar (*deſe-*, against *funda-* below with its crossbar): 1738 prints desectis; phase 1 misread it. 1573 OCR (search) has defectis, its page not seen. Printed text and read line corrected too: 1kgs-orig-fixes.md.]
    **Apply:** `1Kgs.7.9` la: `lapidibus,` → `lapidibus`
    **Apply:** `1Kgs.7.9` la: `quadrātīs,` → `quadrātīs`
    **Apply:** `1Kgs.7.9` la: `dēfectīs,` → `dēsectīs,`
    **Apply:** `1Kgs.7.9` la: `intus,` → `intus`
    **Apply:** `1Kgs.7.9` la: `mūtulōs,` → `mūtulōs`

5. **11:24** (slip,punct) S: ablative absolute factā manū needs long ā (cf. captā … sēde); 2.2 colon between main clauses → ;
    **Apply:** `1Kgs.11.24` la: `factaque` → `factāque`
    **Apply:** `1Kgs.11.24` la: `vēnerant:` → `vēnerant;`

6. **16:31** (slip,punct) S: adverb scelerātē (Gaffiot scĕlĕrātē; the text's scelerātē in Isa, Jer, Jdt), not the vocative scelerāte; apposition fīliam marked off; colon kept (explanation)
    **Apply:** `1Kgs.16.31` la: `scelerāte` → `scelerātē`
    **Apply:** `1Kgs.16.31` la: `Jezabēlem` → `Jezabēlem,`
    **Apply:** `1Kgs.16.31` la: `fīliam` → `fīliam,`

7. **20:21** (slip,punct) 2.4 no comma between subject (bare participle fused) and verb; S: currusque → currūsque, acc. pl. of the 4th declension (20:25 currūs; Gaffiot currūs)
    **Apply:** `1Kgs.20.21` la: `ēgressus,` → `ēgressus`
    **Apply:** `1Kgs.20.21` la: `currusque` → `currūsque`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

8. **8:53** (punct,form) 2.4 no comma between verb and its complement; 2.2 colon before the quemadmodum clause → comma; 2.5 Domine Jōva capitalized as in the text's 27 other places (the only lowercase one)
    **Apply:** `1Kgs.8.53` la: `sēcrēvistī,` → `sēcrēvistī`
    **Apply:** `1Kgs.8.53` la: `nātiōnibus:` → `nātiōnibus,`
    **Apply:** `1Kgs.8.53` la: `domine` → `Domine`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

9. **15:2** (note) note moved before the verse's closing stop; its text checked (Hebrew 15:2, 15:10; 2 Sam 14:27 settled; 2 Chr 13:2 Hebrew) and kept
    **Apply:** `1Kgs.15.2` la: `fīlia.\f` → `fīlia\f`
    **Apply:** `1Kgs.15.2` la: `בַת־אוּרִיאֵל.\f*` → `בַת־אוּרִיאֵל.\f*.`

10. **15:10** (note) note moved before the verse's closing stop; its text checked and kept
    **Apply:** `1Kgs.15.10` la: `fīlia.\f` → `fīlia\f`
    **Apply:** `1Kgs.15.10` la: `est.\f*` → `est.\f*.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

11. **1:1** (punct) 2.2 verse-final colon inside the sentence (main verb suāsērunt in 1:2) → comma
    **Apply:** `1Kgs.1.1` la: `calēsceret:` → `calēsceret,`

12. **1:5** (punct) 2.4 no comma before et in A, B et C
    **Apply:** `1Kgs.1.5` la: `equitēs,` → `equitēs`

13. **1:8** (punct) 2.4 no comma between the subject and its verb
    **Apply:** `1Kgs.1.8` la: `Dāvīdis,` → `Dāvīdis`

14. **1:9** (punct) 2.3 ; before the second cum-clause (10) → comma
    **Apply:** `1Kgs.1.9` la: `vocāsset;` → `vocāsset,`

15. **1:10** (punct) 2.2 colon closing the cum-clause before the main verb admonuit (11) → comma
    **Apply:** `1Kgs.1.10` la: `invītāsset:` → `invītāsset,`

16. **1:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.1.11` la: `audīstī,` → `audīstī`

17. **1:13** (punct) 2.1 indirect question after quære loses ?; 2.4 no comma joining the two infinitives nor before jūrāverit (object/verb)
    **Apply:** `1Kgs.1.13` la: `rēgnātūrum,` → `rēgnātūrum`
    **Apply:** `1Kgs.1.13` la: `soliō,` → `soliō`
    **Apply:** `1Kgs.1.13` la: `Adōnīās?` → `Adōnīās.`

18. **1:15** (punct) 2.4 no comma splitting Abīsagæ … ūtentem ministeriō, none before et joining the two appositive phrases
    **Apply:** `1Kgs.1.15` la: `senem,` → `senem`
    **Apply:** `1Kgs.1.15` la: `Sunamītis,` → `Sunamītis`

19. **1:16** (punct) 2.1 indirect question loses ?; 2.4 marked off by commas
    **Apply:** `1Kgs.1.16` la: `eō` → `eō,`
    **Apply:** `1Kgs.1.16` la: `habēret?` → `habēret,`

20. **1:17** (punct) 2.4 no comma before the accusative and infinitive nor before et joining its infinitives
    **Apply:** `1Kgs.1.17` la: `jūrāstī,` → `jūrāstī`
    **Apply:** `1Kgs.1.17` la: `successūrum,` → `successūrum`

21. **1:18** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.1.18` la: `scītō,` → `scītō`

22. **1:19** (punct) 2.4 et … et list of single words; 2.2 colon leading into nothing → ;; 2.3 colon closing the cum-clause → comma
    **Apply:** `1Kgs.1.19` la: `altilia,` → `altilia`
    **Apply:** `1Kgs.1.19` la: `immolāre:` → `immolāre;`
    **Apply:** `1Kgs.1.19` la: `invītāverit:` → `invītāverit,`

23. **1:22** (para,punct) 2.7 change of speaker (Nathan's entry introduces his speech; NRSVue breaks); 2.2 verse-final colon, no speech follows → . (1:23 Quod)
    **Apply:** `1Kgs.1.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Kgs.1.22` la: `vātēs:` → `vātēs.`

24. **1:23** (punct) 2.5 capital after the new full stop in 1:22; 2.4 no comma after et before the ablative absolute
    **Apply:** `1Kgs.1.23` la: `quod` → `Quod`
    **Apply:** `1Kgs.1.23` la: `et,` → `et`

25. **1:24** (punct) 2.4 no comma before atque joining infinitives
    **Apply:** `1Kgs.1.24` la: `succēdere,` → `succēdere`

26. **1:27** (punct) 2.2 colon inside one question leads into nothing → comma (vocative closed)
    **Apply:** `1Kgs.1.27` la: `rēx:` → `rēx,`

27. **1:30** (punct) 2.4 no comma before the accusative and infinitive or before et joining its infinitives; 2.3 ; after the quemadmodum clause → comma
    **Apply:** `1Kgs.1.30` la: `prōmīsī,` → `prōmīsī`
    **Apply:** `1Kgs.1.30` la: `rēgnātūrum,` → `rēgnātūrum`
    **Apply:** `1Kgs.1.30` la: `sessūrum;` → `sessūrum,`

28. **1:35** (punct) 2.4 no comma before et joining the supine phrases; tum … tum short phrases (4B)
    **Apply:** `1Kgs.1.35` la: `meō,` → `meō`
    **Apply:** `1Kgs.1.35` la: `Isrāēlītās,` → `Isrāēlītās`

29. **1:38** (punct) 2.2 verse-final colon, narrative goes on → ;
    **Apply:** `1Kgs.1.38` la: `dēdūcunt:` → `dēdūcunt;`

30. **1:39** (punct) 2.4 no comma after et before the ablative absolutes; 2.2 colon between clauses → ;; verse-final colon before eumque … sequuntur (1:40) → comma
    **Apply:** `1Kgs.1.39` la: `et, sūmptā` → `et sūmptā`
    **Apply:** `1Kgs.1.39` la: `ungit: et,` → `ungit; et`
    **Apply:** `1Kgs.1.39` la: `salūtant:` → `salūtant,`

31. **1:40** (punct) 2.4 no comma before -que joining two phrases
    **Apply:** `1Kgs.1.40` la: `cantū,` → `cantū`

32. **1:41** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `1Kgs.1.41` la: `Adōnīās,` → `Adōnīās`

33. **1:47** (punct) 2.4 et … et short phrases (4B); no comma before comparative quam
    **Apply:** `1Kgs.1.47` la: `excellentius,` → `excellentius`
    **Apply:** `1Kgs.1.47` la: `efficeret,` → `efficeret`

34. **1:50** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Kgs.1.50` la: `Adōnīās` → `Adōnīās,`

35. **1:52** (punct) 2.2 colon between the two halves of the answer → ;
    **Apply:** `1Kgs.1.52` la: `īrī:` → `īrī;`

36. **1:53** (punct) 2.2 colon leading into nothing → ;; 2.3 ; after the cum-clause → comma
    **Apply:** `1Kgs.1.53` la: `abdūcerent:` → `abdūcerent;`
    **Apply:** `1Kgs.1.53` la: `salūtāvisset;` → `salūtāvisset,`

37. **2:5** (punct) 2.2 colon before a relative connective, leading into nothing → ;
    **Apply:** `1Kgs.2.5` la: `fīliō:` → `fīliō;`

38. **2:8** (punct) 2.2 colon before a relative connective → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.2.8` la: `vēnī:` → `vēnī;`
    **Apply:** `1Kgs.2.8` la: `jūrāvī,` → `jūrāvī`

39. **2:9** (punct) paren flag: brackets kept round the enim aside (as 2 Sam 8:10), the comma before the bracket removed
    **Apply:** `1Kgs.2.9` la: `sinēs,` → `sinēs`

40. **2:15** (para,punct) 2.7 change of speaker; 2.4 no comma before the accusative and infinitive; 2.2 colon before sed → ;
    **Apply:** `1Kgs.2.15` la: `\v 15` → `\p \v 15`
    **Apply:** `1Kgs.2.15` la: `scīs,` → `scīs`
    **Apply:** `1Kgs.2.15` la: `conversōs:` → `conversōs;`

41. **2:20** (para,punct) 2.7 change of speaker inside the verse; 2.2 colon before neque enim → ;
    **Apply:** `1Kgs.2.20` la: `nōlī.”` → `nōlī.” \p`
    **Apply:** `1Kgs.2.20` la: `“māter:` → `“māter;`

42. **2:22** (para,punct) 2.7 change of speaker; paren flag: brackets kept round the nam aside, the comma before the bracket removed
    **Apply:** `1Kgs.2.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Kgs.2.22` la: `eī,` → `eī`

43. **2:23** (punct) 2.4 no comma after At before the nē clause
    **Apply:** `1Kgs.2.23` la: `“At,` → `“At`

44. **2:25** (punct) 2.4 participle phrase marked off; no comma between subject and object
    **Apply:** `1Kgs.2.25` la: `locūtus` → `locūtus,`
    **Apply:** `1Kgs.2.25` la: `rēx,` → `rēx`

45. **2:26** (punct) 2.3 colons before the two quoniam clauses → commas
    **Apply:** `1Kgs.2.26` la: `interfectūrum:` → `interfectūrum,`
    **Apply:** `1Kgs.2.26` la: `prætulisset:` → `prætulisset,`

46. **2:29** (punct) 2.4 no comma before et joining the infinitives; 2.2 colon before the main verb mittit → comma (comma after significātum kept as at 1:51)
    **Apply:** `1Kgs.2.29` la: `perfūgisse,` → `perfūgisse`
    **Apply:** `1Kgs.2.29` la: `esse:` → `esse,`

47. **2:31** (punct) 2.3 colon before the ut clause (2:32) → comma
    **Apply:** `1Kgs.2.31` la: `expiātō:` → `expiātō,`

48. **2:33** (punct) 2.2 colon before an ablative absolute → comma
    **Apply:** `1Kgs.2.33` la: `redundet:` → `redundet,`

49. **2:34** (punct) 2.2 colon leading into nothing → ;; 2.3 ; after the ablative absolute, before the main verb (2:35) → comma
    **Apply:** `1Kgs.2.34` la: `interficit:` → `interficit;`
    **Apply:** `1Kgs.2.34` la: `sepultō;` → `sepultō,`

50. **2:37** (punct) 2.2 colon closing the sī clause → comma; 2.4 no comma before the accusative and infinitive nor before et joining its gerundives
    **Apply:** `1Kgs.2.37` la: `trānsierit: sciat,` → `trānsierit, sciat`
    **Apply:** `1Kgs.2.37` la: `moriendum,` → `moriendum`

51. **2:38** (punct) 2.4 no comma before the accusative and infinitive nor before et joining the two; 2.2 colon → ;
    **Apply:** `1Kgs.2.38` la: `respondit,` → `respondit`
    **Apply:** `1Kgs.2.38` la: `placēre,` → `placēre`
    **Apply:** `1Kgs.2.38` la: `esse:` → `esse;`

52. **2:39** (para,punct) 2.7 new episode after three years (NRSVue breaks); 2.2 colon closing the cum-clause → comma
    **Apply:** `1Kgs.2.39` la: `\v 39` → `\p \v 39`
    **Apply:** `1Kgs.2.39` la: `esset:` → `esset,`

53. **2:41** (punct) 2.4 no comma before atque joining the infinitives; 2.2 colon before the main verb (2:42) → comma
    **Apply:** `1Kgs.2.41` la: `Getham,` → `Getham`
    **Apply:** `1Kgs.2.41` la: `rediisse:` → `rediisse,`

54. **2:42** (punct) 2.4 no comma joining the participles of one fuerim, none before the infinitive after scīrēs; 2.3 colon closing the cum-clause before cūr (2:43) → comma
    **Apply:** `1Kgs.2.42` la: `obtestātus,` → `obtestātus`
    **Apply:** `1Kgs.2.42` la: `scīrēs,` → `scīrēs`
    **Apply:** `1Kgs.2.42` la: `responderīs:` → `responderīs,`

55. **2:43** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Kgs.2.43` la: `jūsjūrandum,` → `jūsjūrandum`

56. **3:1** (punct) 2.3 colon before the dum-clause → comma; 2.4 no comma before -que/et joining objects of one verb
    **Apply:** `1Kgs.3.1` la: `indūxit:` → `indūxit,`
    **Apply:** `1Kgs.3.1` la: `exædificat,` → `exædificat`
    **Apply:** `1Kgs.3.1` la: `Jōvæ,` → `Jōvæ`

57. **3:4** (punct) 2.2 verse-final colon closing the cum-clause (main verb appāruit 3:5) → comma
    **Apply:** `1Kgs.3.4` la: `immolāsset:` → `immolāsset,`

58. **3:6** (punct) 2.4 no comma before et in A, B et C; 2.2 colon between cum … tum → comma
    **Apply:** `1Kgs.3.6` la: `jūstitiā,` → `jūstitiā`
    **Apply:** `1Kgs.3.6` la: `beneficiīs:` → `beneficiīs,`

59. **3:8** (punct) 2.2 verse-final colon before the main clause dā (3:9) → comma
    **Apply:** `1Kgs.3.8` la: `possit:` → `possit,`

60. **3:9** (punct) 2.4 no comma before -que joining two gerundive phrases under one ad
    **Apply:** `1Kgs.3.9` la: `regendum,` → `regendum`

61. **3:11** (punct) 2.2 verse-final colon closing the quoniam-clause (main verb scītō 3:12) → comma
    **Apply:** `1Kgs.3.11` la: `postulāstī:` → `postulāstī,`

62. **3:12** (punct) 2.4 no comma before the accusative and infinitive; ; before sed etiam (3:13, nōn sōlum … sed etiam) → comma
    **Apply:** `1Kgs.3.12` la: `scītō,` → `scītō`
    **Apply:** `1Kgs.3.12` la: `sit;` → `sit,`

63. **3:14** (punct) 2.2 colon after the sī-clause before its main clause → comma
    **Apply:** `1Kgs.3.14` la: `cōnservābis:` → `cōnservābis,`

64. **3:15** (punct) 2.4 no comma between subject and verb; 2.2 colon before a new action → full stop
    **Apply:** `1Kgs.3.15` la: `Solomō,` → `Solomō`
    **Apply:** `1Kgs.3.15` la: `somnium: et` → `somnium. Et`

65. **3:16** (punct) 2.2 colon before the relative connective (new sentence) → full stop, capital
    **Apply:** `1Kgs.3.16` la: `meretrīcēs: quæ` → `meretrīcēs. Quæ`

66. **3:18** (punct) 2.2 verse-final colon closing the cum-clause (main verb surgit 3:20) → comma
    **Apply:** `1Kgs.3.18` la: `duās:` → `duās,`

67. **3:21** (punct) 2.3 ; between the ubi-clause and its main clause → comma, participle phrase marked off; colon before sed → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.3.21` la: `nātum;` → `nātum,`
    **Apply:** `1Kgs.3.21` la: `mortuum:` → `mortuum;`
    **Apply:** `1Kgs.3.21` la: `animadvertī,` → `animadvertī`

68. **3:22** (para,punct) 2.7 changes of speaker (second woman, first woman, the king's sentence begins at Ad hunc modum; NRSVue breaks at 23); 2.2 verse-final colon closing the cum-clause → comma
    **Apply:** `1Kgs.3.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Kgs.3.22` la: `interiit.”` → `interiit.” \p`
    **Apply:** `1Kgs.3.22` la: `vīvit.”` → `vīvit.” \p`
    **Apply:** `1Kgs.3.22` la: `altercārentur:` → `altercārentur,`

69. **3:23** (punct) 2.2 colon that leads into nothing (a new command follows) → full stop (3:24 Cedo capitalized)
    **Apply:** `1Kgs.3.23` la: `vīvum:` → `vīvum.`

70. **3:24** (punct) 2.5 capital after the full stop ending 3:23
    **Apply:** `1Kgs.3.24` la: `cedo` → `Cedo`

71. **3:26** (para,punct) 2.7 changes of speaker (the mother; the other woman); 2.4 quæsō and the vocative marked off; 2.2 speech with inquit takes a comma, not a colon
    **Apply:** `1Kgs.3.26` la: `\v 26` → `\p \v 26`
    **Apply:** `1Kgs.3.26` la: `“Quæsō` → `“Quæsō,`
    **Apply:** `1Kgs.3.26` la: `interficiātur.”` → `interficiātur.” \p`
    **Apply:** `1Kgs.3.26` la: `altera:` → `altera,`

72. **3:27** (para,punct) 2.7 change of speaker; 2.2 speech with inquit takes a comma, not a colon
    **Apply:** `1Kgs.3.27` la: `\v 27` → `\p \v 27`
    **Apply:** `1Kgs.3.27` la: `rēx:` → `rēx,`

73. **4:9** (punct) ruling 4B: no commas in an et … et list of single names
    **Apply:** `1Kgs.4.9` la: `Mācam,` → `Mācam`
    **Apply:** `1Kgs.4.9` la: `Salebīm,` → `Salebīm`
    **Apply:** `1Kgs.4.9` la: `Bēthsemem,` → `Bēthsemem`

74. **4:11** (punct) 2.4 detached apposition marked off (as 4:15 Basematham, Solomōnis fīliam,)
    **Apply:** `1Kgs.4.11` la: `Tāphatham` → `Tāphatham,`
    **Apply:** `1Kgs.4.11` la: `fīliam` → `fīliam,`

75. **4:14** (punct) 2.4 detached apposition marked off, as every other officer in the list
    **Apply:** `1Kgs.4.14` la: `Achīnādābus` → `Achīnādābus,`
    **Apply:** `1Kgs.4.14` la: `fīlius` → `fīlius,`

76. **4:16** (punct) 2.4 detached apposition marked off, as 4:12 Baana, Achīlūdī fīlius,
    **Apply:** `1Kgs.4.16` la: `Baana` → `Baana,`

77. **4:27** (punct) 2.2 colon that leads into nothing → ;
    **Apply:** `1Kgs.4.27` la: `mēnse:` → `mēnse;`

78. **4:28** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `1Kgs.4.28` la: `hordeum,` → `hordeum`

79. **4:29** (punct) 2.4 no comma before -que joining two ablatives under præditus
    **Apply:** `1Kgs.4.29` la: `prūdentiā,` → `prūdentiā`

80. **4:32** (punct) 2.2 colon that leads into nothing → ;
    **Apply:** `1Kgs.4.32` la: `sententiārum:` → `sententiārum;`

81. **4:33** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Kgs.4.33` la: `parietinīs:` → `parietinīs;`

82. **5:1** (punct) 2.2 ; before nam
    **Apply:** `1Kgs.5.1` la: `rēgem:` → `rēgem;`

83. **5:3** (punct) 2.4 no comma before the accusative and infinitive, nor between the verb and its prepositional phrase
    **Apply:** `1Kgs.5.3` la: `scīs,` → `scīs`
    **Apply:** `1Kgs.5.3` la: `cōnstruere,` → `cōnstruere`

84. **5:4** (punct) 2.4 no comma before the accusative and infinitive; the participle phrase marked off on both sides, none before neque joining its two participles
    **Apply:** `1Kgs.5.4` la: `scītō, mē` → `scītō mē,`
    **Apply:** `1Kgs.5.4` la: `nactum,` → `nactum`

85. **5:5** (punct) 2.4 no comma before the infinitive ædificāre or before fore (accusative and infinitive); 2.3 colon before the quemadmodum-clause → comma
    **Apply:** `1Kgs.5.5` la: `habēre,` → `habēre`
    **Apply:** `1Kgs.5.5` la: `ædificāre:` → `ædificāre,`
    **Apply:** `1Kgs.5.5` la: `meō,` → `meō`

86. **5:6** (punct) 2.2 colon that leads into nothing → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.5.6` la: `adsint:` → `adsint;`
    **Apply:** `1Kgs.5.6` la: `enim,` → `enim`

87. **5:7** (punct) 2.4 no comma between subject and verb
    **Apply:** `1Kgs.5.7` la: `Hīrāmus,` → `Hīrāmus`

88. **5:10** (punct) 2.2 colon between et … et main clauses → comma
    **Apply:** `1Kgs.5.10` la: `suppeditābat:` → `suppeditābat,`

89. **5:11** (punct) 2.4 no commas round the second object of one verb; 2.2 verse-final colon → full stop (5:12 can begin a sentence)
    **Apply:** `1Kgs.5.11` la: `familiæ,` → `familiæ`
    **Apply:** `1Kgs.5.11` la: `corōs,` → `corōs`
    **Apply:** `1Kgs.5.11` la: `subministrābat:` → `subministrābat.`

90. **5:12** (punct) 2.5 capital after 5:11's full stop; 2.2 colon that leads into nothing → ;
    **Apply:** `1Kgs.5.12` la: `estque` → `Estque`
    **Apply:** `1Kgs.5.12` la: `prōmissum:` → `prōmissum;`

91. **5:14** (punct) 2.3 colon before ita ut → comma; ruling 5A no comma after ut before the nested cum-clause
    **Apply:** `1Kgs.5.14` la: `mittēbat:` → `mittēbat,`
    **Apply:** `1Kgs.5.14` la: `ut,` → `ut`

92. **5:15** (punct) 2.2 verse-final colon; præter (5:16) continues the sentence → comma
    **Apply:** `1Kgs.5.15` la: `mīllia:` → `mīllia,`

93. **5:17** (punct) 2.2 verse-final colon before the relative connective → full stop
    **Apply:** `1Kgs.5.17` la: `fundāret:` → `fundāret.`

94. **5:18** (punct) 2.5 capital (relative connective after 5:17's full stop); 2.4 no commas between object, subject and verb
    **Apply:** `1Kgs.5.18` la: `quæ` → `Quæ`
    **Apply:** `1Kgs.5.18` la: `lignīs,` → `lignīs`
    **Apply:** `1Kgs.5.18` la: `Hīrāmī, fabrīque,` → `Hīrāmī fabrīque`

95. **6:3** (punct) 2.2 colon joining two parallel clauses → ;
    **Apply:** `1Kgs.6.3` la: `templī:` → `templī;`

96. **6:7** (punct) 2.4 no comma before aut joining subjects of one verb
    **Apply:** `1Kgs.6.7` la: `secūrēs,` → `secūrēs`

97. **6:8** (punct) 2.4 no comma before et: the phrase shares ascendēbātur inside the relative clause
    **Apply:** `1Kgs.6.8` la: `ascendēbātur,` → `ascendēbātur`

98. **6:9** (punct) 2.4 participle phrase closed by a comma; none before atque joining the two participles of one object
    **Apply:** `1Kgs.6.9` la: `exædificāns,` → `exædificāns`
    **Apply:** `1Kgs.6.9` la: `absolvēns` → `absolvēns,`

99. **6:15** (punct) 2.2 verse-final colon leading into nothing (16 et … implēbat) → ;
    **Apply:** `1Kgs.6.15` la: `cōnsternēbat:` → `cōnsternēbat;`

100. **6:16** (punct) 2.2 verse-final colon leading into nothing (17 reliquōs …) → ;
    **Apply:** `1Kgs.6.16` la: `implēbat:` → `implēbat;`

101. **6:18** (punct) 2.4 no comma before et joining two ablatives of one verb
    **Apply:** `1Kgs.6.18` la: `sculptūrā,` → `sculptūrā`

102. **6:20** (punct) 2.4 participle phrase marked off both sides; et … et list of short phrases without commas (4B); 2.2 colon before a contrast → ;
    **Apply:** `1Kgs.6.20` la: `penetrāle` → `penetrāle,`
    **Apply:** `1Kgs.6.20` la: `longitūdinem,` → `longitūdinem`
    **Apply:** `1Kgs.6.20` la: `lātitūdinem,` → `lātitūdinem`
    **Apply:** `1Kgs.6.20` la: `tegēbat:` → `tegēbat;`

103. **6:21** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `1Kgs.6.21` la: `operiēbat:` → `operiēbat;`

104. **6:29** (punct) 2.2 verse-final colon leading into nothing (30 ipsumque …) → ;
    **Apply:** `1Kgs.6.29` la: `ōrnābat:` → `ōrnābat;`

105. **6:31** (punct) 2.2 verse-final colon leading into nothing (32 quās forēs …, a connecting relative) → ;
    **Apply:** `1Kgs.6.31` la: `quīnāria:` → `quīnāria;`

106. **6:32** (punct) 2.4 et … et list of single words without commas (4B)
    **Apply:** `1Kgs.6.32` la: `palmīs,` → `palmīs`

107. **6:33** (punct) 2.2 verse-final colon leading into nothing: 34 valvās is a second object of faciēbat, items with commas of their own → ;
    **Apply:** `1Kgs.6.33` la: `quārtā:` → `quārtā;`

108. **6:36** (punct) 2.4 no comma before et joining two ablatives of one verb
    **Apply:** `1Kgs.6.36` la: `lapidum,` → `lapidum`

109. **7:3** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Kgs.7.3` la: `autem` → `autem,`

110. **7:4** (punct) 2.2 verse-final colon leading into nothing (5 quārum …, a connecting relative) → ;
    **Apply:** `1Kgs.7.4` la: `respondentibus:` → `respondentibus;`

111. **7:5** (punct) 2.4 et … et subjects without a comma (4B; no comma between subject and verb)
    **Apply:** `1Kgs.7.5` la: `omnia,` → `omnia`

112. **7:7** (punct) 2.2 verse-final colon leading into nothing (8 cujusmodī …, a connecting relative) → ;
    **Apply:** `1Kgs.7.7` la: `operuit:` → `operuit;`

113. **7:11** (punct) 2.4 no comma before et joining two subjects of one verb
    **Apply:** `1Kgs.7.11` la: `quadrātī,` → `quadrātī`

114. **7:12** (punct) 2.4 no comma before et joining phrases of one verb (twice); 2.2 colon joining two clauses → ;
    **Apply:** `1Kgs.7.12` la: `ōrdinibus,` → `ōrdinibus`
    **Apply:** `1Kgs.7.12` la: `circumdabātur:` → `circumdabātur;`
    **Apply:** `1Kgs.7.12` la: `interiōrī,` → `interiōrī`

115. **7:17** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Kgs.7.17` la: `capitula` → `capitula,`

116. **7:18** (punct) 2.2 verse-final colon leading into nothing (19 quæ quidem capitula …) → ;
    **Apply:** `1Kgs.7.18` la: `faciēbat:` → `faciēbat;`

117. **7:24** (punct) 2.2 verse-final colon leading into nothing; 25 begins a new sentence (new subject lacus) → .
    **Apply:** `1Kgs.7.24` la: `ambiēbant:` → `ambiēbant.`

118. **7:25** (punct) 2.5 capital after 24's new full stop; 2.2 colon before a connecting relative → ;; 2.4 participle phrase marked off both sides (no comma between subject and verb)
    **Apply:** `1Kgs.7.25` la: `lacus` → `Lacus`
    **Apply:** `1Kgs.7.25` la: `orientem: quī` → `orientem; quī,`

119. **7:26** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `1Kgs.7.26` la: `palmāris:` → `palmāris;`

120. **7:27** (punct) 2.3 ; inside the relative clause → ,; 2.4 no comma before et joining phrases of one verb; 2.2 verse-final colon leading into nothing (28 starts a sentence) → .
    **Apply:** `1Kgs.7.27` la: `longitūdinem,` → `longitūdinem`
    **Apply:** `1Kgs.7.27` la: `patēbant;` → `patēbant,`
    **Apply:** `1Kgs.7.27` la: `trēs:` → `trēs.`

121. **7:28** (punct) 2.5 capital after 27's new full stop
    **Apply:** `1Kgs.7.28` la: `quārum` → `Quārum`

122. **7:30** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `1Kgs.7.30` la: `rotās,` → `rotās`

123. **7:33** (punct) 2.4 no comma before -que closing a series
    **Apply:** `1Kgs.7.33` la: `modiolīs,` → `modiolīs`

124. **7:35** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `1Kgs.7.35` la: `circuitū:` → `circuitū;`

125. **7:36** (punct) 2.4 no comma before -que joining two phrases of one verb (and none after it)
    **Apply:** `1Kgs.7.36` la: `tabulīs,` → `tabulīs`
    **Apply:** `1Kgs.7.36` la: `āreolīs,` → `āreolīs`

126. **7:37** (punct) 2.4 series A, B ac C: no comma before ac
    **Apply:** `1Kgs.7.37` la: `mēnsūrā,` → `mēnsūrā`

127. **7:39** (punct) 2.4 no comma before et joining phrases of one verb; 2.2 colon joining two clauses → ;
    **Apply:** `1Kgs.7.39` la: `parte,` → `parte`
    **Apply:** `1Kgs.7.39` la: `conlocābat:` → `conlocābat;`

128. **7:43** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Kgs.7.43` la: `decem,` → `decem`

129. **7:44** (punct) 2.4 et … et list of short phrases without commas (4B)
    **Apply:** `1Kgs.7.44` la: `ūnum,` → `ūnum`

130. **7:45** (punct) 2.4 et … et list of single words without commas (4B); the colon before the summing-up kept
    **Apply:** `1Kgs.7.45` la: `pēlvēs,` → `pēlvēs`
    **Apply:** `1Kgs.7.45` la: `fuscinās,` → `fuscinās`

131. **7:49** (punct) 2.4 no comma before -que joining two phrases; et … et list of single words without commas (4B)
    **Apply:** `1Kgs.7.49` la: `dextram,` → `dextram`
    **Apply:** `1Kgs.7.49` la: `līlia,` → `līlia`

132. **7:50** (punct) 2.4 et … et list of short phrases without commas (4B); 2.2 colon joining two list members → ;
    **Apply:** `1Kgs.7.50` la: `capidēs,` → `capidēs`
    **Apply:** `1Kgs.7.50` la: `mūsica,` → `mūsica`
    **Apply:** `1Kgs.7.50` la: `phialās,` → `phialās`
    **Apply:** `1Kgs.7.50` la: `lancēs,` → `lancēs`
    **Apply:** `1Kgs.7.50` la: `pūrō:` → `pūrō;`

133. **8:3** (punct) 2.2 colon after the ablative absolute before the main clause → comma
    **Apply:** `1Kgs.8.3` la: `Isrāēlītīs:` → `Isrāēlītīs,`

134. **8:4** (punct) 2.4 no comma before -que joining phrases under one cum; 2.2 verse-final colon → . (8:5 begins Quibus…, a new sentence)
    **Apply:** `1Kgs.8.4` la: `tabernāculō,` → `tabernāculō`
    **Apply:** `1Kgs.8.4` la: `īnstrūmentō:` → `īnstrūmentō.`

135. **8:5** (punct) 2.5 capital (sentence begins with the connecting relative); 2.4 no comma between verb and subject, none before et joining the subjects
    **Apply:** `1Kgs.8.5` la: `quibus` → `Quibus`
    **Apply:** `1Kgs.8.5` la: `congregātī,` → `congregātī`
    **Apply:** `1Kgs.8.5` la: `Solomō,` → `Solomō`

136. **8:7** (punct) 2.4 no comma round et joining objects of tegēbant; 2.2 verse-final colon → . (8:8 Quī vectēs… begins a sentence)
    **Apply:** `1Kgs.8.7` la: `supernē,` → `supernē`
    **Apply:** `1Kgs.8.7` la: `vectēs, tegēbant:` → `vectēs tegēbant.`

137. **8:8** (punct) 2.5 capital (connecting relative); 2.2 colon into nothing → ;, verse-final colon → . (8:9 a new statement)
    **Apply:** `1Kgs.8.8` la: `quī` → `Quī`
    **Apply:** `1Kgs.8.8` la: `appārērent:` → `appārērent;`
    **Apply:** `1Kgs.8.8` la: `sunt:` → `sunt.`

138. **8:9** (punct) 2.5 capital after 8:8's full stop
    **Apply:** `1Kgs.8.9` la: `neque` → `Neque`

139. **8:12** (punct) 2.4 vocative Jōva marked off both sides
    **Apply:** `1Kgs.8.12` la: `tibi` → `tibi,`

140. **8:16** (punct) 2.4 no comma before the accusative and infinitive; colon before sed → comma (it also closes the ubi clause)
    **Apply:** `1Kgs.8.16` la: `enim,` → `enim`
    **Apply:** `1Kgs.8.16` la: `esset:` → `esset,`

141. **8:17** (punct) 2.4 no comma before the infinitive; 2.2 verse-final colon inside the sentence (cum clause, main verb in 8:18) → comma
    **Apply:** `1Kgs.8.17` la: `habēret,` → `habēret`
    **Apply:** `1Kgs.8.17` la: `cōnstruere:` → `cōnstruere,`

142. **8:18** (punct) 2.4 no comma before the infinitive cōnstruere; 2.2 verse-final colon → ; (the sed-clause of 8:19 follows, main joint)
    **Apply:** `1Kgs.8.18` la: `esset,` → `esset`
    **Apply:** `1Kgs.8.18` la: `habēret:` → `habēret;`

143. **8:19** (punct) 2.4 nōn … sed: comma, not ; (8:18 now ends in ;)
    **Apply:** `1Kgs.8.19` la: `ædem;` → `ædem,`

144. **8:22** (punct) 2.4 participle phrase marked off both sides; no comma inside it between its two prepositional phrases
    **Apply:** `1Kgs.8.22` la: `Solomō` → `Solomō,`
    **Apply:** `1Kgs.8.22` la: `Jōvæ,` → `Jōvæ`

145. **8:23** (punct) 2.4 no commas in a short neque … neque pair; 2.3 ; before the dependent quī clause of 8:24 → comma
    **Apply:** `1Kgs.8.23` la: `est,` → `est`
    **Apply:** `1Kgs.8.23` la: `cælīs,` → `cælīs`
    **Apply:** `1Kgs.8.23` la: `obtemperantēs;` → `obtemperantēs,`

146. **8:25** (punct) 2.3 ; before the dependent sī clause → comma
    **Apply:** `1Kgs.8.25` la: `sedēret;` → `sedēret,`

147. **8:28** (punct) 2.2 colon between two imperatives → ;, verse-final colon before the ut clause of 8:29 → comma
    **Apply:** `1Kgs.8.28` la: `Deus:` → `Deus;`
    **Apply:** `1Kgs.8.28` la: `precēs:` → `precēs,`

148. **8:30** (punct) 2.2 colon into nothing → ;
    **Apply:** `1Kgs.8.30` la: `exaudiās:` → `exaudiās;`

149. **8:31** (punct) 2.2 verse-final colon ending the sī clause (apodosis exaudītō in 8:32) → comma
    **Apply:** `1Kgs.8.31` la: `fuerit:` → `fuerit,`

150. **8:32** (punct) 2.4 no comma in a short et … et pair
    **Apply:** `1Kgs.8.32` la: `condemnandō,` → `condemnandō`

151. **8:33** (punct) 2.2 verse-final colon ending the cum clause (main verb in 8:34) → comma
    **Apply:** `1Kgs.8.33` la: `ōrābunt:` → `ōrābunt,`

152. **8:35** (punct) 2.4 no comma before -que joining the two ablatives absolute; 2.2 verse-final colon ending the cum clause → comma
    **Apply:** `1Kgs.8.35` la: `cælō,` → `cælō`
    **Apply:** `1Kgs.8.35` la: `recēdent:` → `recēdent,`

153. **8:36** (punct) 2.4 no comma before et joining two genitives of one noun
    **Apply:** `1Kgs.8.36` la: `servōrum,` → `servōrum`

154. **8:37** (punct) 2.2 verse-final colon ending the sī clauses (apodosis audītō in 8:39) → comma
    **Apply:** `1Kgs.8.37` la: `erit:` → `erit,`

155. **8:41** (punct) 2.4 no comma before et joining two predicates of one subject
    **Apply:** `1Kgs.8.41` la: `extrāneī,` → `extrāneī`

156. **8:42** (punct) 2.4 no commas in the ablative absolute's series (A, B-que et C); 2.3 verse-final ; ending the sī clause (apodosis audītō in 8:43) → comma
    **Apply:** `1Kgs.8.42` la: `nōmine,` → `nōmine`
    **Apply:** `1Kgs.8.42` la: `fortī,` → `fortī`
    **Apply:** `1Kgs.8.42` la: `fuerint;` → `fuerint,`

157. **8:43** (punct) 2.2 colon before the ut clause → comma; 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.8.43` la: `concēditō:` → `concēditō,`
    **Apply:** `1Kgs.8.43` la: `sciātur,` → `sciātur`

158. **8:44** (punct) 2.4 participle phrase marked off both sides (subject tuī stands before it), no comma before -que joining two phrases of one verb; 2.2 verse-final colon ending the sī clause → comma
    **Apply:** `1Kgs.8.44` la: `tuī` → `tuī,`
    **Apply:** `1Kgs.8.44` la: `dēlēctam,` → `dēlēctam`
    **Apply:** `1Kgs.8.44` la: `cōnstrūctam:` → `cōnstrūctam,`

159. **8:48** (punct) 2.2 verse-final colon ending the sī clause (apodosis audītō in 8:49) → comma
    **Apply:** `1Kgs.8.48` la: `ædificāvī:` → `ædificāvī,`

160. **8:54** (punct) 2.2 colon after the ablative absolute → comma
    **Apply:** `1Kgs.8.54` la: `supplicātiōnibus:` → `supplicātiōnibus,`

161. **8:60** (punct) 2.4 no comma before the accusative and infinitive, none before nec joining its two parts; 2.2 verse-final colon into nothing → ;
    **Apply:** `1Kgs.8.60` la: `nātiōnēs,` → `nātiōnēs`
    **Apply:** `1Kgs.8.60` la: `Deum,` → `Deum`
    **Apply:** `1Kgs.8.60` la: `prætereā:` → `prætereā;`

162. **8:61** (punct) 2.4 participle phrase marked off both sides (subject vōs before it)
    **Apply:** `1Kgs.8.61` la: `vōs` → `vōs,`

163. **8:63** (punct) 2.4 no comma before et joining two numbers; 2.2 colon into nothing → ;; 2.4 no comma between object and subject
    **Apply:** `1Kgs.8.63` la: `mīllia,` → `mīllia`
    **Apply:** `1Kgs.8.63` la: `mīllia:` → `mīllia;`
    **Apply:** `1Kgs.8.63` la: `Jōvæ,` → `Jōvæ`

164. **8:64** (punct) 2.4 no commas in A, B-que et C nor in a short et … et list; 2.2 colon before the causal quod clause → comma
    **Apply:** `1Kgs.8.64` la: `sacrificiō, fertōque,` → `sacrificiō fertōque`
    **Apply:** `1Kgs.8.64` la: `fēcit:` → `fēcit,`
    **Apply:** `1Kgs.8.64` la: `hostiās,` → `hostiās`
    **Apply:** `1Kgs.8.64` la: `ferta,` → `ferta`

165. **8:66** (punct) 2.2 colon into nothing → ;
    **Apply:** `1Kgs.8.66` la: `dīmīsit:` → `dīmīsit;`

166. **9:1** (punct) 2.4 no comma before et joining objects of one verb; 2.2 verse-final colon before the main clause (9:2) → comma
    **Apply:** `1Kgs.9.1` la: `rēgiamque,` → `rēgiamque`
    **Apply:** `1Kgs.9.1` la: `absolvit:` → `absolvit,`

167. **9:4** (punct) 2.2 colon after the sī clause before its apodosis (9:5 ego …) → comma
    **Apply:** `1Kgs.9.4` la: `cōnservāveris:` → `cōnservāveris,`

168. **9:5** (punct) 2.3 ; before the dependent quemadmodum clause → comma; 2.4 no comma before the infinitive clause eī nōn dēfore
    **Apply:** `1Kgs.9.5` la: `stabiliam;` → `stabiliam,`
    **Apply:** `1Kgs.9.5` la: `prōmīsī,` → `prōmīsī`

169. **9:6** (punct) 2.2 colon after the sīn clause before its apodosis (9:7 ego …) → comma
    **Apply:** `1Kgs.9.6` la: `contuleritis:` → `contuleritis,`

170. **9:9** (punct) 2.4 no comma after the conjunction quoniam before the ablative absolute
    **Apply:** `1Kgs.9.9` la: `quoniam,` → `quoniam`

171. **9:10** (punct) 2.4 no comma before et inside the apposition; 2.2 verse-final colon before the main clause (9:11 dedit) → comma
    **Apply:** `1Kgs.9.10` la: `ædem,` → `ædem`
    **Apply:** `1Kgs.9.10` la: `ædificāvit:` → `ædificāvit,`

172. **9:13** (punct) 2.5 capital after ? (new sentence; flag after ?); 2.4 no comma between vocantur and its complement terra Chābūl
    **Apply:** `1Kgs.9.13` la: `atque` → `Atque`
    **Apply:** `1Kgs.9.13` la: `displicendō,` → `displicendō`

173. **9:15** (punct) 2.4 ruling 4B: no commas in the et … et list of short phrases
    **Apply:** `1Kgs.9.15` la: `ædem,` → `ædem`
    **Apply:** `1Kgs.9.15` la: `ædēs,` → `ædēs`
    **Apply:** `1Kgs.9.15` la: `Mellōnem,` → `Mellōnem`
    **Apply:** `1Kgs.9.15` la: `Hierosolymæ,` → `Hierosolymæ`
    **Apply:** `1Kgs.9.15` la: `Hāsōr,` → `Hāsōr`
    **Apply:** `1Kgs.9.15` la: `Mageddōnem,` → `Mageddōnem`

174. **9:17** (punct) 2.4 no comma before et joining objects of one verb (verse-final comma kept: it groups the list running into 9:18–19)
    **Apply:** `1Kgs.9.17` la: `ædificāvit,` → `ædificāvit`

175. **9:19** (punct) 2.4 no comma before et / -que joining words under one verb
    **Apply:** `1Kgs.9.19` la: `oppida,` → `oppida`
    **Apply:** `1Kgs.9.19` la: `Libanō,` → `Libanō`

176. **9:21** (punct) 2.4 comma before the relative quod adhūc dūrat
    **Apply:** `1Kgs.9.21` la: `Solomō` → `Solomō,`

177. **9:22** (punct) 2.4 ruling 4B: no commas in the et … et list of short phrases
    **Apply:** `1Kgs.9.22` la: `mīlitibus,` → `mīlitibus`
    **Apply:** `1Kgs.9.22` la: `stīpātōribus,` → `stīpātōribus`
    **Apply:** `1Kgs.9.22` la: `cūrātōribus,` → `cūrātōribus`

178. **9:24** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.9.24` la: `immigrāvit:` → `immigrāvit;`

179. **9:26** (punct) 2.2 verse-final colon before the relative quā in classe (9:27) → comma
    **Apply:** `1Kgs.9.26` la: `Idūmæōrum:` → `Idūmæōrum,`

180. **9:27** (punct) 2.4 no comma before et inside the apposition
    **Apply:** `1Kgs.9.27` la: `nauticōs,` → `nauticōs`

181. **10:1** (punct) 2.2 verse-final colon leading into nothing (10:2 ingressaque … adit) → ;
    **Apply:** `1Kgs.10.1` la: `temptandum:` → `temptandum;`

182. **10:4** (punct) 2.4 participle phrase (running to 10:5 faciēbat) opened by a comma; no comma before -que joining objects
    **Apply:** `1Kgs.10.4` la: `Sabæ` → `Sabæ,`
    **Apply:** `1Kgs.10.4` la: `sapientiam,` → `sapientiam`

183. **10:6** (punct) 2.2 colon leading into nothing (10:7 quibus rēbus …, connecting relative) → ;
    **Apply:** `1Kgs.10.6` la: `audieram:` → `audieram;`

184. **10:7** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.10.7` la: `comperiō,` → `comperiō`

185. **10:12** (punct) 2.4 no comma before et joining objects; 2.2 colon before the relative quālis … → comma
    **Apply:** `1Kgs.10.12` la: `rēgiæque,` → `rēgiæque`
    **Apply:** `1Kgs.10.12` la: `citharās,` → `citharās`
    **Apply:** `1Kgs.10.12` la: `cantōribus:` → `cantōribus,`

186. **10:13** (punct) 2.2 colon before the phrase præter ea → comma; colon before a new action → .
    **Apply:** `1Kgs.10.13` la: `est:` → `est,`
    **Apply:** `1Kgs.10.13` la: `dōnāvit: atque` → `dōnāvit. Atque`

187. **10:14** (punct) 2.1 10:15 Præter ea … has no verb of its own and completes this sentence: . → ,
    **Apply:** `1Kgs.10.14` la: `talenta.` → `talenta,`

188. **10:15** (punct) 2.5 lowercase (continues 10:14); 2.4 no comma before -que / et joining the list's last members
    **Apply:** `1Kgs.10.15` la: `Præter` → `præter`
    **Apply:** `1Kgs.10.15` la: `arōmatāriīs,` → `arōmatāriīs`
    **Apply:** `1Kgs.10.15` la: `rēgulīs,` → `rēgulīs`

189. **10:16** (punct) 2.2 verse-final colon: 10:17 trecentōsque clipeōs is a second object of fēcit → comma
    **Apply:** `1Kgs.10.16` la: `siclīs:` → `siclīs,`

190. **10:18** (punct) 2.2 verse-final colon leading into nothing → . (10:19 begins a sentence with the connecting relative)
    **Apply:** `1Kgs.10.18` la: `operuit:` → `operuit.`

191. **10:19** (punct) 2.5 capital (new sentence after 10:18); 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.10.19` la: `cujus` → `Cujus`
    **Apply:** `1Kgs.10.19` la: `sessiōnis:` → `sessiōnis;`

192. **10:20** (punct) 2.4 no comma between adverbial and verb; 2.2 colon leading into nothing → . (connecting relative)
    **Apply:** `1Kgs.10.20` la: `gradibus,` → `gradibus`
    **Apply:** `1Kgs.10.20` la: `adstābant: cujusmodī` → `adstābant. Cujusmodī`

193. **10:21** (punct) 2.4 no commas between the subject (… -que …) and its verb
    **Apply:** `1Kgs.10.21` la: `pōtōria,` → `pōtōria`
    **Apply:** `1Kgs.10.21` la: `Libanī,` → `Libanī`

194. **10:22** (punct) 2.4 no comma before -que
    **Apply:** `1Kgs.10.22` la: `pāvōs,` → `pāvōs`

195. **10:24** (punct) 2.2 colon inside the ut clauses (10:25 utque) → comma
    **Apply:** `1Kgs.10.24` la: `erat:` → `erat,`

196. **10:27** (punct) 2.4 no comma before comparative quam; 2.2 colon between the et … et members → comma
    **Apply:** `1Kgs.10.27` la: `cōpia,` → `cōpia`
    **Apply:** `1Kgs.10.27` la: `lapidum:` → `lapidum,`
    **Apply:** `1Kgs.10.27` la: `cedrōrum,` → `cedrōrum`

197. **10:29** (punct) 2.2 explanatory colon before hoc est kept; second colon leading into nothing → ;
    **Apply:** `1Kgs.10.29` la: `quīnquāgēnīs:` → `quīnquāgēnīs;`

198. **11:1** (punct) 2.2 verse-final colon before the relative clause of 11:2 (dē quibus) → comma
    **Apply:** `1Kgs.11.1` la: `Hettæās:` → `Hettæās,`

199. **11:3** (punct) 2.4 no comma before et joining two objects of habuit
    **Apply:** `1Kgs.11.3` la: `septingentās,` → `septingentās`

200. **11:4** (punct) 2.2/2.3 colon before the dependent ut clause → comma
    **Apply:** `1Kgs.11.4` la: `deōs:` → `deōs,`

201. **11:5** (punct) 2.4 no comma between object and verb sequerētur; 4B short et … et list of objects
    **Apply:** `1Kgs.11.5` la: `Sīdōniōrum,` → `Sīdōniōrum`
    **Apply:** `1Kgs.11.5` la: `deum,` → `deum`
    **Apply:** `1Kgs.11.5` la: `nefās,` → `nefās`

202. **11:6** (punct) 2.2 verse-final colon before the result clause (11:7 ut) → comma
    **Apply:** `1Kgs.11.6` la: `fēcerat:` → `fēcerat,`

203. **11:12** (punct) 2.2 colon before vērum → ;
    **Apply:** `1Kgs.11.12` la: `tuī:` → `tuī;`

204. **11:13** (punct) 2.2 colon before sed → ;; 2.4 no comma before et joining two propter phrases
    **Apply:** `1Kgs.11.13` la: `ēripiam:` → `ēripiam;`
    **Apply:** `1Kgs.11.13` la: `meum,` → `meum`

205. **11:15** (punct) 2.2 colon inside the sentence (main verb fūgerat in 11:17) removed; the ablative absolute is closed after the bracket of 11:16
    **Apply:** `1Kgs.11.15` la: `maribus:` → `maribus`

206. **11:16** (punct) paren flag: brackets kept (nam aside, commas would pile up); comma after it closes the ablative absolute of 11:15
    **Apply:** `1Kgs.11.16` la: `exscindunt)` → `exscindunt),`

207. **11:18** (punct) 2.4 participle phrase marked off; 2.2 colons between main clauses → ;
    **Apply:** `1Kgs.11.18` la: `Hī` → `Hī,`
    **Apply:** `1Kgs.11.18` la: `vēnerant:` → `vēnerant;`
    **Apply:** `1Kgs.11.18` la: `contulerant:` → `contulerant;`
    **Apply:** `1Kgs.11.18` la: `tribuerat:` → `tribuerat;`

208. **11:20** (punct) 2.4 participle phrase marked off
    **Apply:** `1Kgs.11.20` la: `quī` → `quī,`

209. **11:21** (punct) 2.4 no comma before the acc. and inf. or before et joining the two; colon closing the postquam clause → comma; verse-final colon → ;
    **Apply:** `1Kgs.11.21` la: `intellēxit,` → `intellēxit`
    **Apply:** `1Kgs.11.21` la: `majōribus,` → `majōribus`
    **Apply:** `1Kgs.11.21` la: `esse:` → `esse,`
    **Apply:** `1Kgs.11.21` la: `patriam:` → `patriam;`

210. **11:22** (punct) 2.2 colon closing the participle phrase → comma; 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.11.22` la: `cuperet: respondit,` → `cuperet, respondit`

211. **11:25** (punct) 2.4 participle phrase marked off
    **Apply:** `1Kgs.11.25` la: `Razōn` → `Razōn,`

212. **11:28** (punct) 2.2 colon before a relative connection (no explanation) → ;
    **Apply:** `1Kgs.11.28` la: `rōbustus:` → `rōbustus;`

213. **11:29** (punct) 2.2 verse-final colon closing the cum clause before capit (11:30) → comma
    **Apply:** `1Kgs.11.29` la: `agrīs:` → `agrīs,`

214. **11:31** (punct) 2.4 no comma before et joining two participles sharing sum
    **Apply:** `1Kgs.11.31` la: `extorsūrus,` → `extorsūrus`

215. **11:32** (punct) 2.4 no comma before -que joining two propter phrases; verse-final colon before the dependent quoniam clause (11:33) → comma
    **Apply:** `1Kgs.11.32` la: `Dāvīdem,` → `Dāvīdem`
    **Apply:** `1Kgs.11.32` la: `ēlēctam:` → `ēlēctam,`

216. **11:33** (punct) 2.4 series A, B et C: no comma before et; 2.2 colon between clauses → ;
    **Apply:** `1Kgs.11.33` la: `Mōabītārum,` → `Mōabītārum`
    **Apply:** `1Kgs.11.33` la: `colunt:` → `colunt;`

217. **11:34** (punct) 2.2 colon before a phrase (no explanation clause) → comma; 2.4 participle phrase marked off
    **Apply:** `1Kgs.11.34` la: `concēdam:` → `concēdam,`
    **Apply:** `1Kgs.11.34` la: `quī` → `quī,`

218. **11:38** (punct) 2.2 colon between the sī clause and its apodosis → comma
    **Apply:** `1Kgs.11.38` la: `meus:` → `meus,`

219. **11:40** (punct) 2.2 colon before sed → ;
    **Apply:** `1Kgs.11.40` la: `Jeroboāmum:` → `Jeroboāmum;`

220. **11:41** (punct) 2.4 no comma before et joining words; none between the prepositional phrase and its verb
    **Apply:** `1Kgs.11.41` la: `gestīs,` → `gestīs`
    **Apply:** `1Kgs.11.41` la: `sapientiā,` → `sapientiā`

221. **11:43** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.11.43` la: `obdormīvit:` → `obdormīvit;`

222. **12:1** (punct) 2.4 comma closes the cum clause (main verb adfuit, 12:3); bracket round the nam aside kept
    **Apply:** `1Kgs.12.1` la: `grātiā)` → `grātiā),`

223. **12:2** (punct) 2.4 detached apposition marked off; bracket kept (commas would pile round vītāns)
    **Apply:** `1Kgs.12.2` la: `Jeroboāmus` → `Jeroboāmus,`

224. **12:4** (punct) 2.4 no comma after ut before the nested quoniam clause; no comma before -que joining two objects; 2.2 colon → ; (consequence)
    **Apply:** `1Kgs.12.4` la: `ut,` → `ut`
    **Apply:** `1Kgs.12.4` la: `dūritātem,` → `dūritātem`
    **Apply:** `1Kgs.12.4` la: `levāret:` → `levāret;`

225. **12:6** (punct) 2.1 indirect question loses ?
    **Apply:** `1Kgs.12.6` la: `respondendum?` → `respondendum.`

226. **12:8** (punct) 2.4 ablative absolute marked off; 2.2 verse-final colon before the indirect question of 12:9 → comma
    **Apply:** `1Kgs.12.8` la: `ille` → `ille,`
    **Apply:** `1Kgs.12.8` la: `quærit:` → `quærit,`

227. **12:9** (punct) 2.1 indirect question (cōnsulant) loses ?
    **Apply:** `1Kgs.12.9` la: `aliquid?` → `aliquid.`

228. **12:10** (punct) 2.4 no comma before comparative quam; 2.2 verse-final colon → ; (second, parallel half of the reported answer in 12:11)
    **Apply:** `1Kgs.12.10` la: `esse,` → `esse`
    **Apply:** `1Kgs.12.10` la: `truncum:` → `truncum;`

229. **12:11** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Kgs.12.11` la: `additūrum:` → `additūrum;`

230. **12:12** (punct) 2.2 verse-final colon before the main clause (respondit, 12:13) → comma
    **Apply:** `1Kgs.12.12` la: `revertissent:` → `revertissent,`

231. **12:14** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `1Kgs.12.14` la: `adaugēbō:` → `adaugēbō;`

232. **12:15** (punct) 2.4 detached apposition marked off (as 12:2)
    **Apply:** `1Kgs.12.15` la: `Jeroboāmō` → `Jeroboāmō,`
    **Apply:** `1Kgs.12.15` la: `fīliō` → `fīliō,`

233. **12:16** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before proinde → ; (consequence)
    **Apply:** `1Kgs.12.16` la: `respondērunt,` → `respondērunt`
    **Apply:** `1Kgs.12.16` la: `superesse:` → `superesse;`

234. **12:18** (punct) 2.4 detached apposition marked off (as 2 Chr 10:18); 2.2 colon closing the cum clause → comma; note kept at its word
    **Apply:** `1Kgs.12.18` la: `הֲדֹרָם.\f*` → `הֲדֹרָם.\f*,`
    **Apply:** `1Kgs.12.18` la: `præfectum` → `præfectum,`
    **Apply:** `1Kgs.12.18` la: `Isrāēlītās:` → `Isrāēlītās,`

235. **12:23** (punct) 2.4 appositions marked off; no comma before -que closing the series
    **Apply:** `1Kgs.12.23` la: `Roboāmō` → `Roboāmō,`
    **Apply:** `1Kgs.12.23` la: `fīliō` → `fīliō,`
    **Apply:** `1Kgs.12.23` la: `stirpī,` → `stirpī`

236. **12:24** (punct) 2.2 colon before enim → ;
    **Apply:** `1Kgs.12.24` la: `redīrent:` → `redīrent;`

237. **12:25** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.12.25` la: `habitāvit:` → `habitāvit;`

238. **12:27** (punct) 2.4 detached apposition marked off (as 12:23)
    **Apply:** `1Kgs.12.27` la: `Roboāmum` → `Roboāmum,`
    **Apply:** `1Kgs.12.27` la: `rēgem` → `rēgem,`

239. **12:28** (punct) 2.4 no comma before the accusative and infinitive; colon kept (explanation)
    **Apply:** `1Kgs.12.28` la: `monuit,` → `monuit`

240. **12:29** (punct) 2.2 verse-final colon → . (12:30 begins with the relative connective, capitalized)
    **Apply:** `1Kgs.12.29` la: `conlocāvit:` → `conlocāvit.`

241. **12:30** (punct) 2.5 capital after the full stop (relative connective; cf. 13:34 Quæ rēs)
    **Apply:** `1Kgs.12.30` la: `quæ` → `Quæ`

242. **12:32** (punct) 2.2 colon before the relative clause → comma; colons between main clauses → ;
    **Apply:** `1Kgs.12.32` la: `quīntō:` → `quīntō,`
    **Apply:** `1Kgs.12.32` la: `immolāvit:` → `immolāvit;`
    **Apply:** `1Kgs.12.32` la: `fēcerat:` → `fēcerat;`

243. **13:2** (punct) 2.2 verse-final colon → . (13:3 begins with the relative connective Cujus reī)
    **Apply:** `1Kgs.13.2` la: `crementur:` → `crementur.`

244. **13:3** (punct) 2.5 capital for the new sentence
    **Apply:** `1Kgs.13.3` la: `cujus` → `Cujus`

245. **13:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.13.7` la: `prandeās:` → `prandeās;`

246. **13:9** (punct) 2.2 colon inside the nē clause (vel … vel, long members) → comma
    **Apply:** `1Kgs.13.9` la: `capiam:` → `capiam,`

247. **13:12** (punct) 2.2 verse-final colon closing the cum clause → comma (main verb mandat, 13:13)
    **Apply:** `1Kgs.13.12` la: `vēnerat:` → `vēnerat,`

248. **13:13** (punct) 2.2 colon leading into nothing → . (relative connective with ablative absolute, a new action), capital
    **Apply:** `1Kgs.13.13` la: `īnsternant: quō` → `īnsternant. Quō`

249. **13:14** (punct) 2.2 colon → ;; 2.1 indirect question (num sit) loses ?; verse-final colon closing the cum clause → comma (hortātur, 13:15)
    **Apply:** `1Kgs.13.14` la: `subsequitur:` → `subsequitur;`
    **Apply:** `1Kgs.13.14` la: `vēnerit?` → `vēnerit.`
    **Apply:** `1Kgs.13.14` la: `respondisset:` → `respondisset,`

250. **13:16** (punct) 2.4 no comma before the accusative and infinitive, nor before aut joining two infinitives
    **Apply:** `1Kgs.13.16` la: `respondet,` → `respondet`
    **Apply:** `1Kgs.13.16` la: `revertī,` → `revertī`

251. **13:18** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colons leading into nothing → ;
    **Apply:** `1Kgs.13.18` la: `dīcere,` → `dīcere`
    **Apply:** `1Kgs.13.18` la: `illum:` → `illum;`
    **Apply:** `1Kgs.13.18` la: `sūmeret:` → `sūmeret;`

252. **13:22** (punct) 2.2 colon closing the quoniam clause (13:21) before its main clause → comma
    **Apply:** `1Kgs.13.22` la: `vetuerat:` → `vetuerat,`

253. **13:23** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `1Kgs.13.23` la: `asinum:` → `asinum;`

254. **13:24** (punct) 2.2 verse-final colon closing the cum clause → comma (accidit, 13:25)
    **Apply:** `1Kgs.13.24` la: `leō:` → `leō,`

255. **13:25** (punct) 2.4 no comma before et joining two objects of cōnspicātī
    **Apply:** `1Kgs.13.25` la: `prōjectum,` → `prōjectum`

256. **13:26** (punct) 2.4 ablative absolute marked off; no comma before the accusative and infinitive
    **Apply:** `1Kgs.13.26` la: `audītā` → `audītā,`
    **Apply:** `1Kgs.13.26` la: `dīxit,` → `dīxit`

257. **13:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.13.27` la: `īnsternant:` → `īnsternant;`

258. **13:28** (punct) 2.3 colon before the dependent cum clause → comma
    **Apply:** `1Kgs.13.28` la: `leōne:` → `leōne,`

259. **13:30** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.13.30` la: `condit:` → `condit;`

260. **13:32** (punct) 2.4 no comma before et joining two phrases that share prōnūntiāsset
    **Apply:** `1Kgs.13.32` la: `sitam,` → `sitam`

261. **14:2** (punct) 2.4 no comma before the accusative and infinitive sē fore
    **Apply:** `1Kgs.14.2` la: `didicisset,` → `didicisset`

262. **14:3** (punct) 2.4 no comma between verb and object, nor before et joining objects of one verb
    **Apply:** `1Kgs.14.3` la: `tollat,` → `tollat`
    **Apply:** `1Kgs.14.3` la: `crustula,` → `crustula`

263. **14:5** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon leading into nothing → ;
    **Apply:** `1Kgs.14.5` la: `præmonuit,` → `præmonuit`
    **Apply:** `1Kgs.14.5` la: `ægrōtante:` → `ægrōtante;`

264. **14:6** (punct) 2.4 simul ac clause marked off; no comma before -que joining the two bare ablatives absolute; comma splice of command and question → . with capital
    **Apply:** `1Kgs.14.6` la: `veniente,` → `veniente`
    **Apply:** `1Kgs.14.6` la: `Ahīās` → `Ahīās,`
    **Apply:** `1Kgs.14.6` la: `Jeroboāmī, cūrnam` → `Jeroboāmī. Cūrnam`

265. **14:7** (punct) 2.4 participle phrase ex mediā plēbe dēlēctum marked off
    **Apply:** `1Kgs.14.7` la: `tē` → `tē,`

266. **14:8** (punct) 2.4 comma before the ut clause completing tantum abest; bracket kept (commas would pile)
    **Apply:** `1Kgs.14.8` la: `abest` → `abest,`

267. **14:9** (punct) 2.2 verse-final colon → comma: the Quandoquidem clause ends, its main clause (proptereā) follows in 14:10
    **Apply:** `1Kgs.14.9` la: `fēcerīs:` → `fēcerīs,`

268. **14:13** (punct) 2.3 colon before a dependent quoniam clause → comma
    **Apply:** `1Kgs.14.13` la: `adipīscētur:` → `adipīscētur,`

269. **14:15** (punct) colon before sed → comma; no comma between ēvellet and its ex phrase; verse-final colon → ; (eōsque dēstituet, a main clause)
    **Apply:** `1Kgs.14.15` la: `hoc:` → `hoc,`
    **Apply:** `1Kgs.14.15` la: `ēvellet,` → `ēvellet`
    **Apply:** `1Kgs.14.15` la: `inrītārunt:` → `inrītārunt;`

270. **14:21** (punct) 2.4 apposition marked off; colon before the relative quam urbem → comma
    **Apply:** `1Kgs.14.21` la: `Roboāmus` → `Roboāmus,`
    **Apply:** `1Kgs.14.21` la: `rēgnāvit:` → `rēgnāvit,`

271. **14:22** (punct) verse-final colon leading into nothing → ; (14:23 sibique … cōnstrūxērunt)
    **Apply:** `1Kgs.14.22` la: `inrītāverant:` → `inrītāverant;`

272. **14:23** (punct) 4B: no commas in the short et … et list
    **Apply:** `1Kgs.14.23` la: `sacella,` → `sacella`
    **Apply:** `1Kgs.14.23` la: `statuās,` → `statuās`
    **Apply:** `1Kgs.14.23` la: `collibus,` → `collibus`

273. **14:26** (punct) no comma before atque joining objects of one verb; verse-final colon before the relative prō quibus (14:27) → comma
    **Apply:** `1Kgs.14.26` la: `thēsaurōs,` → `thēsaurōs`
    **Apply:** `1Kgs.14.26` la: `fēcerat:` → `fēcerat,`

274. **14:31** (punct) 2.4 postquam clause marked off both sides (Roboāmus the main subject)
    **Apply:** `1Kgs.14.31` la: `Roboāmus` → `Roboāmus,`

275. **15:3** (punct) 2.4 participle phrase marked off; colon before the sīcut clause → comma
    **Apply:** `1Kgs.15.3` la: `Is` → `Is,`
    **Apply:** `1Kgs.15.3` la: `fuit:` → `fuit,`

276. **15:4** (punct) verse-final colon before the dependent quoniam clause (15:5) → comma
    **Apply:** `1Kgs.15.4` la: `stabilīret:` → `stabilīret,`

277. **15:7** (punct) verse-final colon leading into nothing → ; (15:8 et postquam …)
    **Apply:** `1Kgs.15.7` la: `Jeroboāmō:` → `Jeroboāmō;`

278. **15:12** (punct) colons between the listed acts → ; (15:11's colon kept: it leads into them)
    **Apply:** `1Kgs.15.12` la: `exēgit:` → `exēgit;`
    **Apply:** `1Kgs.15.12` la: `sustulit:` → `sustulit;`

279. **15:13** (punct) colon leading into nothing → ;
    **Apply:** `1Kgs.15.13` la: `lūcō:` → `lūcō;`

280. **15:15** (punct) 2.4 the apposition argentum, aurum et vāsa closed by a comma
    **Apply:** `1Kgs.15.15` la: `vāsa` → `vāsa,`

281. **15:17** (punct) verse-final colon after the cum clause → comma (main clause cēpit, 15:18)
    **Apply:** `1Kgs.15.17` la: `interclūderet:` → `interclūderet,`

282. **15:18** (punct) 2.4 the appositions to Benadadō marked off
    **Apply:** `1Kgs.15.18` la: `Benadadō` → `Benadadō,`

283. **15:19** (punct) no comma before -que joining phrases of one verb; colon leading into nothing → ;
    **Apply:** `1Kgs.15.19` la: `tē,` → `tē`
    **Apply:** `1Kgs.15.19` la: `intercēdit:` → `intercēdit;`

284. **15:20** (punct) 2.4 participle phrase marked off; 4B no commas in the short list of objects
    **Apply:** `1Kgs.15.20` la: `Benadadus` → `Benadadus,`
    **Apply:** `1Kgs.15.20` la: `Danem,` → `Danem`
    **Apply:** `1Kgs.15.20` la: `Ābēlmaacham,` → `Ābēlmaacham`
    **Apply:** `1Kgs.15.20` la: `Cenerōtha,` → `Cenerōtha`

285. **15:22** (punct) colon leading into nothing → ;
    **Apply:** `1Kgs.15.22` la: `congregāvit:` → `congregāvit;`

286. **15:26** (punct) 2.4 participle phrases opened by a comma after Nādābum; bracket kept (commas would pile)
    **Apply:** `1Kgs.15.26` la: `Nādābum` → `Nādābum,`

287. **15:27** (punct) 2.4 apposition marked off
    **Apply:** `1Kgs.15.27` la: `Baasa` → `Baasa,`

288. **15:28** (punct) verse-final colon leading into nothing → ; (15:29 quō rēgnō occupātō … interfēcit)
    **Apply:** `1Kgs.15.28` la: `invāsit:` → `invāsit;`

289. **15:30** (punct) 2.3 colons before relative clauses → commas
    **Apply:** `1Kgs.15.30` la: `scelera:` → `scelera,`
    **Apply:** `1Kgs.15.30` la: `fuerat:` → `fuerat,`

290. **16:2** (punct) 2.4 participle phrases marked off, no comma before -que joining them; verse-final colon after the quoniam clause → comma (main clause 16:3)
    **Apply:** `1Kgs.16.2` la: `tū` → `tū,`
    **Apply:** `1Kgs.16.2` la: `sublātus,` → `sublātus`
    **Apply:** `1Kgs.16.2` la: `offendar:` → `offendar,`

291. **16:3** (punct) no comma before -que joining objects; apposition marked off (as 15:1)
    **Apply:** `1Kgs.16.3` la: `Baasam,` → `Baasam`
    **Apply:** `1Kgs.16.3` la: `Jeroboāmī` → `Jeroboāmī,`
    **Apply:** `1Kgs.16.3` la: `fīliī` → `fīliī,`

292. **16:4** (punct) colon between parallel members → ;
    **Apply:** `1Kgs.16.4` la: `canibus:` → `canibus;`

293. **16:6** (punct) colon after the postquam clause → comma
    **Apply:** `1Kgs.16.6` la: `est:` → `est,`

294. **16:7** (punct) no commas before -que joining the super phrases; verse-final colon in the cum clause → comma (main verb conjūrāvit, 16:9); comma before idem kept (apposition to hoc)
    **Apply:** `1Kgs.16.7` la: `Baasā,` → `Baasā`
    **Apply:** `1Kgs.16.7` la: `stirpe,` → `stirpe`
    **Apply:** `1Kgs.16.7` la: `īrī:` → `īrī,`

295. **16:10** (punct) verse-final colon leading into nothing → ;
    **Apply:** `1Kgs.16.10` la: `occupāvit:` → `occupāvit;`

296. **16:13** (punct) 4B no commas in the short tum … tum pair; none before atque joining two nouns
    **Apply:** `1Kgs.16.13` la: `Baasæ,` → `Baasæ`
    **Apply:** `1Kgs.16.13` la: `Ēlæ, scelera,` → `Ēlæ scelera`

297. **16:16** (punct) no comma before -que joining infinitives; colon after the postquam clause → comma
    **Apply:** `1Kgs.16.16` la: `conjūrāsse,` → `conjūrāsse`
    **Apply:** `1Kgs.16.16` la: `occidisse:` → `occidisse,`

298. **16:17** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Kgs.16.17` la: `omnēs` → `omnēs,`

299. **16:18** (punct) 2.4 participle phrases marked off; no comma before the acc. and inf.; colon → comma
    **Apply:** `1Kgs.16.18` la: `Zambris vidēns,` → `Zambris, vidēns`
    **Apply:** `1Kgs.16.18` la: `expugnārī:` → `expugnārī,`

300. **16:20** (punct) no comma before -que joining two dē phrases
    **Apply:** `1Kgs.16.20` la: `rēbus,` → `rēbus`

301. **16:21** (punct) apposition marked off; colon between parallel members → ;
    **Apply:** `1Kgs.16.21` la: `Thebnim` → `Thebnim,`
    **Apply:** `1Kgs.16.21` la: `fīlium` → `fīlium,`
    **Apply:** `1Kgs.16.21` la: `faceret:` → `faceret;`

302. **16:22** (punct) colon leading into nothing → ;
    **Apply:** `1Kgs.16.22` la: `Thebniānōs:` → `Thebniānōs;`

303. **16:23** (punct) colon before the relative quōrum → comma
    **Apply:** `1Kgs.16.23` la: `duodecim:` → `duodecim,`

304. **16:24** (punct) apposition montis dominō marked off
    **Apply:** `1Kgs.16.24` la: `Semere montis dominō` → `Semere, montis dominō,`

305. **16:25** (punct) verse-final colon leading into nothing → ; (16:26 omnēsque … imitātus est)
    **Apply:** `1Kgs.16.25` la: `antecesserit:` → `antecesserit;`

306. **16:28** (punct) no comma before et joining the two ablatives absolute
    **Apply:** `1Kgs.16.28` la: `dēfūnctō,` → `dēfūnctō`

307. **16:29** (punct) colon leading into nothing → ;
    **Apply:** `1Kgs.16.29` la: `duodēquadrāgēsimō:` → `duodēquadrāgēsimō;`

308. **16:30** (punct) 2.4 participle phrase opened by a comma
    **Apply:** `1Kgs.16.30` la: `Achābus` → `Achābus,`

309. **16:33** (punct) colon leading into nothing → ;; no comma before comparative quam (no verb of its own)
    **Apply:** `1Kgs.16.33` la: `fēcit:` → `fēcit;`
    **Apply:** `1Kgs.16.33` la: `offendit,` → `offendit`

310. **17:1** (punct) 2.4 detached apposition ex incolīs Galaadītidis marked off both sides (no lone comma before the verb); 4B no comma in the short neque … neque pair
    **Apply:** `1Kgs.17.1` la: `Thesbīta` → `Thesbīta,`
    **Apply:** `1Kgs.17.1` la: `erit,` → `erit`

311. **17:5** (punct) 2.4 the participle phrase ē regiōne Jordānis positum closed by a comma
    **Apply:** `1Kgs.17.5` la: `positum` → `positum,`

312. **17:7** (punct) 2.2 verse-final colon closing the cum-clause before the main verb jussit (17:8) → comma
    **Apply:** `1Kgs.17.7` la: `pluēbat:` → `pluēbat,`

313. **17:8** (punct) 2.2 colon before the enim reason (17:9) → ;
    **Apply:** `1Kgs.17.8` la: `manēret:` → `manēret;`

314. **17:10** (punct) 2.4 no comma between subject with bare participle and verb (as 14:17); 2.2 colon between main clauses → ;
    **Apply:** `1Kgs.17.10` la: `dīgressus,` → `dīgressus`
    **Apply:** `1Kgs.17.10` la: `contendit:` → `contendit;`

315. **17:12** (para,punct) 2.7 direct reply to Elijah's reported request (change of speaker); 2.4 no comma before the acc. and inf. mē … habēre, nor before et joining the two objects; no comma after quod before the ablative absolute (5A)
    **Apply:** `1Kgs.17.12` la: `\v 12` → `\p \v 12`
    **Apply:** `1Kgs.17.12` la: `testor,` → `testor`
    **Apply:** `1Kgs.17.12` la: `cadō,` → `cadō`
    **Apply:** `1Kgs.17.12` la: `quod,` → `quod`

316. **17:13** (para,punct) 2.7 change of speaker; 2.2 colon before sed → ;, colon between commands → ;
    **Apply:** `1Kgs.17.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Kgs.17.13` la: `dīxistī:` → `dīxistī;`
    **Apply:** `1Kgs.17.13` la: `adfertō:` → `adfertō;`

317. **17:15** (punct) 2.2 colon between main clauses → ;; 4B no comma in the et … et list; verse-final colon before the cum-clause (17:16) → comma
    **Apply:** `1Kgs.17.15` la: `pāruit:` → `pāruit;`
    **Apply:** `1Kgs.17.15` la: `ipse,` → `ipse`
    **Apply:** `1Kgs.17.15` la: `comēdērunt:` → `comēdērunt,`

318. **17:18** (punct) 2.2 colon before the ut-clause → comma
    **Apply:** `1Kgs.17.18` la: `mē:` → `mē,`

319. **17:23** (punct) 5A no comma after et before the participle phrase
    **Apply:** `1Kgs.17.23` la: `et,` → `et`

320. **17:24** (para,punct) 2.7 change of speaker; 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.17.24` la: `\v 24` → `\p \v 24`
    **Apply:** `1Kgs.17.24` la: `intellegō,` → `intellegō`

321. **18:6** (punct) 2.2 verse-final colon closing the cum-clause before the main verb occurrit (18:7) → comma
    **Apply:** `1Kgs.18.6` la: `īret:` → `īret,`

322. **18:7** (punct) 2.4 participle phrase viam ingressus marked off both sides
    **Apply:** `1Kgs.18.7` la: `Abdīās` → `Abdīās,`

323. **18:8** (para,punct) 2.7 change of speaker; 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.18.8` la: `\v 8` → `\p \v 8`
    **Apply:** `1Kgs.18.8` la: `tuō,` → `tuō`

324. **18:10** (punct) 2.4 no comma before the acc. and inf. tē adesse
    **Apply:** `1Kgs.18.10` la: `negārent,` → `negārent`

325. **18:12** (punct) 2.2 verse-final colon before the nisi-clause (18:13) → comma
    **Apply:** `1Kgs.18.12` la: `puerīs:` → `puerīs,`

326. **18:16** (para,punct) 2.7 change of speaker (Ahab's speech in 18:17) at the start of its sentence, where the NRSVue's 18:17 break falls inside Castellio's sentence; 2.4 participle phrase marked off
    **Apply:** `1Kgs.18.16` la: `nūntiāvit.` → `nūntiāvit. \p`
    **Apply:** `1Kgs.18.16` la: `Achābus` → `Achābus,`

327. **18:18** (para,punct) 2.7 change of speaker; 2.4 no comma before -que joining the two subjects
    **Apply:** `1Kgs.18.18` la: `\v 18` → `\p \v 18`
    **Apply:** `1Kgs.18.18` la: `tū,` → `tū`

328. **18:21** (punct) 2.2 colon between the sī/sīn halves → ;; verse-final colon closing the cum-clause before inquit Ēlīās (18:22) → comma
    **Apply:** `1Kgs.18.21` la: `sequiminī:` → `sequiminī;`
    **Apply:** `1Kgs.18.21` la: `respondēret:` → `respondēret,`

329. **18:23** (punct) 2.2 colon between contrasted main clauses → ;
    **Apply:** `1Kgs.18.23` la: `subjiciant:` → `subjiciant;`

330. **18:24** (punct) 2.2 colon between contrasted main clauses → ;; 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.18.24` la: `appellāte:` → `appellāte;`
    **Apply:** `1Kgs.18.24` la: `respondit,` → `respondit`

331. **18:25** (punct) 2.2 colon between main clauses → ;
    **Apply:** `1Kgs.18.25` la: `estis:` → `estis;`

332. **18:27** (punct) 2.2 ; before nam (ruling 3); colon before sed → ;; colon before the nisi-clause → comma
    **Apply:** `1Kgs.18.27` la: `vōce,` → `vōce;`
    **Apply:** `1Kgs.18.27` la: `est:` → `est;`
    **Apply:** `1Kgs.18.27` la: `habet:` → `habet,`

333. **18:31** (punct) 2.2/2.3 colon before the relative clause → comma
    **Apply:** `1Kgs.18.31` la: `Jācōbī:` → `Jācōbī,`

334. **18:32** (punct) 2.2 verse-final colon, no speech or list (18:33 compositāque …) → ;
    **Apply:** `1Kgs.18.32` la: `caperet:` → `caperet;`

335. **18:33** (punct) 2.4 no comma before -que joining two phrases of one verb
    **Apply:** `1Kgs.18.33` la: `hostiam,` → `hostiam`

336. **18:36** (punct) 2.4 no comma before the acc. and inf.; 4B no commas in the short et … et pair
    **Apply:** `1Kgs.18.36` la: `Isrāēlītās,` → `Isrāēlītās`
    **Apply:** `1Kgs.18.36` la: `Deum,` → `Deum`

337. **18:37** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.18.37` la: `populus,` → `populus`

338. **18:38** (punct) 2.4 no comma between subject and objects; 4B no commas in the et … et list of single words
    **Apply:** `1Kgs.18.38` la: `ignis,` → `ignis`
    **Apply:** `1Kgs.18.38` la: `hostiam,` → `hostiam`
    **Apply:** `1Kgs.18.38` la: `ligna,` → `ligna`
    **Apply:** `1Kgs.18.38` la: `saxa,` → `saxa`

339. **18:40** (punct) 2.2 colon between main clauses → ;
    **Apply:** `1Kgs.18.40` la: `ēlāpsō:` → `ēlāpsō;`

340. **18:41** (punct) 2.2 colon before nam → ; (ruling 3)
    **Apply:** `1Kgs.18.41` la: `cibum:` → `cibum;`

341. **18:43** (punct) 2.4 no comma between subject with bare participle and verb; 2.2 colon closing the cum-clause → comma
    **Apply:** `1Kgs.18.43` la: `speculātus,` → `speculātus`
    **Apply:** `1Kgs.18.43` la: `cernī:` → `cernī,`

342. **18:44** (punct) 2.4 no comma before the acc. and inf. (the participle phrase closed after efferrī); 2.2 verse-final colon, 18:45 a new action → . (Deinde capitalized there)
    **Apply:** `1Kgs.18.44` la: `renūntiantī,` → `renūntiantī`
    **Apply:** `1Kgs.18.44` la: `opprimātur:` → `opprimātur.`

343. **18:45** (punct) 2.5 capital after the full stop at 18:44's end; 2.2 verse-final colon before the relative cui (18:46) → comma
    **Apply:** `1Kgs.18.45` la: `deinde` → `Deinde`
    **Apply:** `1Kgs.18.45` la: `contendit:` → `contendit,`

344. **19:1** (punct) 2.2 verse-final colon closing the postquam-clause before the main verb (19:2 significat) → comma
    **Apply:** `1Kgs.19.1` la: `trucīdāsset:` → `trucīdāsset,`

345. **19:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.19.2` la: `significat,` → `significat`

346. **19:4** (punct) 2.2 colon before neque enim → ;; 2.4 no comma before comparative quam
    **Apply:** `1Kgs.19.4` la: `Jōva:` → `Jōva;`
    **Apply:** `1Kgs.19.4` la: `sum,` → `sum`

347. **19:6** (punct) 2.4 no comma before et joining two objects; 2.2 colon before a new action → . and capital
    **Apply:** `1Kgs.19.6` la: `depsitītium,` → `depsitītium`
    **Apply:** `1Kgs.19.6` la: `guttum: ex` → `guttum. Ex`

348. **19:7** (punct) 2.2 colon before nam → ;
    **Apply:** `1Kgs.19.7` la: `cibum:` → `cibum;`

349. **19:8** (punct) 2.2 verse-final colon before the relative ubi-clause (19:9) → comma
    **Apply:** `1Kgs.19.8` la: `Hōrēbum:` → `Hōrēbum,`

350. **19:10** (para,punct) 2.7 change of speaker; 2.3 colon before the dependent quoniam-clause → comma
    **Apply:** `1Kgs.19.10` la: `\v 10` → `\p \v 10`
    **Apply:** `1Kgs.19.10` la: `præbuī:` → `præbuī,`

351. **19:13** (punct) 2.3 colon after the simul ac clause → comma
    **Apply:** `1Kgs.19.13` la: `Ēlīās:` → `Ēlīās,`

352. **19:14** (para,punct) 2.7 change of speaker; 2.3 colon before quoniam → comma
    **Apply:** `1Kgs.19.14` la: `\v 14` → `\p \v 14`
    **Apply:** `1Kgs.19.14` la: `præbuī:` → `præbuī,`

353. **19:16** (punct) 2.2 colon between two parallel commands → ;
    **Apply:** `1Kgs.19.16` la: `rēgem:` → `rēgem;`

354. **19:17** (punct) 2.2 colon between parallel members → ;
    **Apply:** `1Kgs.19.17` la: `Jēhūs:` → `Jēhūs;`

355. **19:19** (punct) 2.4 no comma before et joining two participles of one object
    **Apply:** `1Kgs.19.19` la: `arantem,` → `arantem`

356. **20:2** (punct) 2.4 ablative absolute closed; apposition marked off (as 20:13 ad Achābum, rēgem Isrāēlītārum,)
    **Apply:** `1Kgs.20.2` la: `Achābum` → `Achābum,`
    **Apply:** `1Kgs.20.2` la: `Isrāēlītārum` → `Isrāēlītārum,`

357. **20:4** (punct) 2.2 verse-final colon closing the cum-clause before rediērunt (20:5) → comma
    **Apply:** `1Kgs.20.4` la: `potestāte:` → `potestāte,`

358. **20:5** (punct) 2.2 speech without inquit takes a colon (. → :); colon after the quod-clause → comma
    **Apply:** `1Kgs.20.5` la: `mandātīs.` → `mandātīs:`
    **Apply:** `1Kgs.20.5` la: `trāderēs:` → `trāderēs,`

359. **20:9** (para,punct) 2.7 Ahab's direct reply (change of speaker); 2.2 colon before sed → ;; verse-final colon closing the postquam-clause before mīsit (20:10) → comma
    **Apply:** `1Kgs.20.9` la: `\v 9` → `\p \v 9`
    **Apply:** `1Kgs.20.9` la: `esse:` → `esse;`
    **Apply:** `1Kgs.20.9` la: `retulērunt:` → `retulērunt,`

360. **20:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.20.10` la: `nūntiārent,` → `nūntiārent`

361. **20:12** (punct) 2.2 colon not announcing → ;
    **Apply:** `1Kgs.20.12` la: `urbem:` → `urbem;`

362. **20:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Kgs.20.13` la: `Scītō,` → `Scītō`

363. **20:15** (punct) 2.2 colon not announcing → ;
    **Apply:** `1Kgs.20.15` la: `duōs:` → `duōs;`

364. **20:17** (punct) 2.4 no comma after postquam before the nested ablative absolute; none before the accusative and infinitive; 2.2 verse-final colon before jussit (20:18) → comma
    **Apply:** `1Kgs.20.17` la: `postquam,` → `postquam`
    **Apply:** `1Kgs.20.17` la: `cognōvit,` → `cognōvit`
    **Apply:** `1Kgs.20.17` la: `ēgrederentur:` → `ēgrederentur,`

365. **20:18** (punct) 2.4 no comma before the accusative and infinitive; 4B none in the short sīve … sīve pair
    **Apply:** `1Kgs.20.18` la: `jussit,` → `jussit`
    **Apply:** `1Kgs.20.18` la: `pācem,` → `pācem`

366. **20:20** (punct) 2.3 asyndetic main clause with a new subject (contrast) → ;
    **Apply:** `1Kgs.20.20` la: `persequuntur,` → `persequuntur;`

367. **20:22** (punct) 2.4 participle phrase marked off both sides; 2.2 colon before nam → ;
    **Apply:** `1Kgs.20.22` la: `vātēs` → `vātēs,`
    **Apply:** `1Kgs.20.22` la: `sit:` → `sit;`

368. **20:27** (punct) 2.4 the two ablatives absolute marked off as one phrase; no comma before -que
    **Apply:** `1Kgs.20.27` la: `Isrāēlītæ` → `Isrāēlītæ,`
    **Apply:** `1Kgs.20.27` la: `habitō,` → `habitō`

369. **20:28** (punct) 2.4 no comma before the accusatives and infinitives; nōn vallium marked off both sides; 2.3 ; before the dependent ut-clause → comma
    **Apply:** `1Kgs.20.28` la: `dīcit,` → `dīcit`
    **Apply:** `1Kgs.20.28` la: `dīxissent,` → `dīxissent`
    **Apply:** `1Kgs.20.28` la: `vallium` → `vallium,`
    **Apply:** `1Kgs.20.28` la: `concessūrum;` → `concessūrum,`
    **Apply:** `1Kgs.20.28` la: `sciant,` → `sciant`

370. **20:29** (punct) 2.3 colon closing the cum-clause → comma
    **Apply:** `1Kgs.20.29` la: `habuissent:` → `habuissent,`

371. **20:31** (punct) 2.4 no commas before the accusatives and infinitives; none before -que joining the two participle phrases
    **Apply:** `1Kgs.20.31` la: `illī,` → `illī`
    **Apply:** `1Kgs.20.31` la: `audīsse,` → `audīsse`
    **Apply:** `1Kgs.20.31` la: `indūtī,` → `indūtī`

372. **20:32** (punct,para) 2.4 no comma before -que joining the participle phrases; 2.7 change of speaker inside the verse
    **Apply:** `1Kgs.20.32` la: `latera,` → `latera`
    **Apply:** `1Kgs.20.32` la: `liceat.”` → `liceat.” \p`

373. **20:33** (para,punct) 2.7 change of speaker; 2.2 colon between the two participle phrases → comma; colon before -que clause → ;
    **Apply:** `1Kgs.20.33` la: `\v 33` → `\p \v 33`
    **Apply:** `1Kgs.20.33` la: `accipientēs:` → `accipientēs,`
    **Apply:** `1Kgs.20.33` la: `jubet:` → `jubet;`

374. **20:35** (punct) 2.2 verse-final colon closing the cum-clause before prædīxit (20:36) → comma
    **Apply:** `1Kgs.20.35` la: `recūsāsset:` → `recūsāsset,`

375. **20:36** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Kgs.20.36` la: `ille` → `ille,`
    **Apply:** `1Kgs.20.36` la: `dīgressus incurrit` → `dīgressus, incurrit`

376. **20:37** (punct) 2.4 participle phrase marked off (no lone comma between subject and verb)
    **Apply:** `1Kgs.20.37` la: `Vātēs` → `Vātēs,`

377. **20:38** (punct) 2.4 no comma after -que before the ablative absolute
    **Apply:** `1Kgs.20.38` la: `ibique,` → `ibique`

378. **20:39** (punct) 2.4 no comma after ut before the nested sī-clause; 4B none in the short vel … vel pair
    **Apply:** `1Kgs.20.39` la: `ut,` → `ut`
    **Apply:** `1Kgs.20.39` la: `illum,` → `illum`

379. **20:42** (punct) 4B no comma in the short et … et pair
    **Apply:** `1Kgs.20.42` la: `vītā,` → `vītā`

380. **21:1** (punct) 2.2 colon after the cum clause (main clause contendit in 21:2) → ,
    **Apply:** `1Kgs.21.1` la: `palātium:` → `palātium,`

381. **21:3** (punct) 2.4 no comma before the acc. and inf.
    **Apply:** `1Kgs.21.3` la: `negat,` → `negat`

382. **21:10** (punct) no comma before the acc. and inf.; colon into nothing → ;
    **Apply:** `1Kgs.21.10` la: `dīcant,` → `dīcant`
    **Apply:** `1Kgs.21.10` la: `dīxisse:` → `dīxisse;`

383. **21:13** (punct) no comma before the acc. and inf.
    **Apply:** `1Kgs.21.13` la: `testantur,` → `testantur`

384. **21:14** (punct) no comma before the acc. and inf.
    **Apply:** `1Kgs.21.14` la: `nūntiet,` → `nūntiet`

385. **21:16** (punct) 2.4 abl. abs. marked off
    **Apply:** `1Kgs.21.16` la: `Achābus` → `Achābus,`

386. **21:17** (punct) 2.4 participle phrase opened after the subject; no comma between jussus and its infinitive obviam īre (21:18)
    **Apply:** `1Kgs.21.17` la: `Thesbīta` → `Thesbīta,`
    **Apply:** `1Kgs.21.17` la: `Jōvā,` → `Jōvā`

387. **21:21** (punct) no comma before the infinitive fore
    **Apply:** `1Kgs.21.21` la: `scītō,` → `scītō`

388. **21:22** (punct) colon before the dependent quia clause → ,
    **Apply:** `1Kgs.21.22` la: `redēgit:` → `redēgit,`

389. **21:25** (punct) quamquam clause opened after Hic; no comma before comparative ut (æquē … ut); no comma after quī before the abl. abs.
    **Apply:** `1Kgs.21.25` la: `Hic` → `Hic,`
    **Apply:** `1Kgs.21.25` la: `dēditus,` → `dēditus`
    **Apply:** `1Kgs.21.25` la: `quī,` → `quī`

390. **21:26** (punct) colon closing the quamquam clause before the main clause (tamen, 21:27) → ,
    **Apply:** `1Kgs.21.26` la: `sustulerat:` → `sustulerat,`

391. **21:27** (punct) 2.4 abl. abs. marked off after the adverb tamen
    **Apply:** `1Kgs.21.27` la: `tamen` → `tamen,`

392. **21:29** (punct) 2.4 indirect question (ut = how) marked off
    **Apply:** `1Kgs.21.29` la: `“Vidēsne` → `“Vidēsne,`

393. **22:2** (punct) colon into nothing → ; (22:3 goes on et rēx)
    **Apply:** `1Kgs.22.2` la: `Isrāēlītārum:` → `Isrāēlītārum;`

394. **22:3** (punct) no comma before the acc. and inf.
    **Apply:** `1Kgs.22.3` la: `dēmōnstrāvit,` → `dēmōnstrāvit`

395. **22:8** (para,punct) 2.7 change of speaker twice; colon before the second relative (sed quem) → ,
    **Apply:** `1Kgs.22.8` la: `\v 8` → `\p \v 8`
    **Apply:** `1Kgs.22.8` la: `percontārī:` → `percontārī,`
    **Apply:** `1Kgs.22.8` la: `fīlius.”` → `fīlius.” \p`

396. **22:10** (punct) colon closing the cum clause before the main clause (22:11) → ,
    **Apply:** `1Kgs.22.10` la: `sedērent:` → `sedērent,`

397. **22:12** (punct) ; before enim
    **Apply:** `1Kgs.22.12` la: `Galaadītārum:` → `Galaadītārum;`

398. **22:13** (punct) 5A no comma after ut before the nested quoniam clause
    **Apply:** `1Kgs.22.13` la: `ut,` → `ut`

399. **22:14** (punct) no comma before the acc. and inf.
    **Apply:** `1Kgs.22.14` la: `est,` → `est`

400. **22:16** (para,punct) 2.7 change of speaker; no comma before comparative quam
    **Apply:** `1Kgs.22.16` la: `\v 16` → `\p \v 16`
    **Apply:** `1Kgs.22.16` la: `aliud,` → `aliud`

401. **22:17** (para,punct) 2.7 change of speaker; two main clauses without conjunction: comma → ;
    **Apply:** `1Kgs.22.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Kgs.22.17` la: `dominōs,` → `dominōs;`

402. **22:21** (punct) 2.4 participle phrase closed after et (as 21:27 indūtus,)
    **Apply:** `1Kgs.22.21` la: `Jōvam` → `Jōvam,`

403. **22:23** (punct) no comma before the acc. and inf.
    **Apply:** `1Kgs.22.23` la: `scītō,` → `scītō`

404. **22:26** (para,punct) 2.7 change of speaker; colon into nothing (22:27 et … jubētō) → ;
    **Apply:** `1Kgs.22.26` la: `\v 26` → `\p \v 26`
    **Apply:** `1Kgs.22.26` la: `dēdūcitō:` → `dēdūcitō;`

405. **22:27** (punct) no comma before atque joining two infinitives of one verb (jubētō)
    **Apply:** `1Kgs.22.27` la: `conclūdī,` → `conclūdī`

406. **22:29** (punct) no comma before et joining two subjects nor between subject and verb; colon closing the cum clause → ,
    **Apply:** `1Kgs.22.29` la: `rēx, et` → `rēx et`
    **Apply:** `1Kgs.22.29` la: `rēx, ad` → `rēx ad`
    **Apply:** `1Kgs.22.29` la: `pervēnissent:` → `pervēnissent,`

407. **22:32** (punct) 2.4 participle phrase arbitrātī marked off
    **Apply:** `1Kgs.22.32` la: `quadrīgāriī` → `quadrīgāriī,`

408. **22:33** (punct) colon after the participle phrase before its main verb → ,
    **Apply:** `1Kgs.22.33` la: `rēgem:` → `rēgem,`

409. **22:34** (punct) 2.4 participle phrase opened; colon into nothing → ; (as Mark 15:20 tum)
    **Apply:** `1Kgs.22.34` la: `quīdam` → `quīdam,`
    **Apply:** `1Kgs.22.34` la: `vulnerāvit:` → `vulnerāvit;`

410. **22:35** (punct) 2.4 participle phrase opened after rēx
    **Apply:** `1Kgs.22.35` la: `rēx` → `rēx,`

411. **22:38** (punct) colon after the cum clause → ,
    **Apply:** `1Kgs.22.38` la: `adluerētur:` → `adluerētur,`

412. **22:39** (punct) no comma between the prep. phrase and its verb (as 22:45)
    **Apply:** `1Kgs.22.39` la: `oppidīs,` → `oppidīs`

413. **22:43** (punct) colon before the dependent quamquam clause → ,
    **Apply:** `1Kgs.22.43` la: `dēgenerāvit:` → `dēgenerāvit,`

414. **22:45** (punct) no comma before -que
    **Apply:** `1Kgs.22.45` la: `factīs,` → `factīs`

415. **22:48** (punct) colon closing the abl. abs. before the main verb (22:49 obtulit) → ,
    **Apply:** `1Kgs.22.48` la: `naufragiō:` → `naufragiō,`

416. **22:49** (punct) colon into nothing → ; before sed
    **Apply:** `1Kgs.22.49` la: `nāvigārent:` → `nāvigārent;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

417. **1:31** (para) 2.7 change of speaker (Bathsheba answers David)
    **Apply:** `1Kgs.1.31` la: `\v 31` → `\p \v 31`

418. **1:36** (para) 2.7 change of speaker (Benaiah answers David)
    **Apply:** `1Kgs.1.36` la: `\v 36` → `\p \v 36`

419. **1:43** (para) 2.7 change of speaker (Jonathan answers Adonijah)
    **Apply:** `1Kgs.1.43` la: `\v 43` → `\p \v 43`

420. **1:49** (para) 2.7 Jonathan's speech over, the scene turns (guests flee); NRSVue breaks
    **Apply:** `1Kgs.1.49` la: `\v 49` → `\p \v 49`

421. **2:14** (para) 2.7 change of speaker inside the verse
    **Apply:** `1Kgs.2.14` la: `paucīs.”` → `paucīs.” \p`

422. **2:16** (para) 2.7 change of speaker inside the verse
    **Apply:** `1Kgs.2.16` la: `nōlī.”` → `nōlī.” \p`

423. **2:17** (para) 2.7 change of speaker; paren flag: brackets kept round the enim aside (commas would open the resumed speech with neque enim)
    **Apply:** `1Kgs.2.17` la: `\v 17` → `\p \v 17`

424. **2:18** (para) 2.7 change of speaker
    **Apply:** `1Kgs.2.18` la: `\v 18` → `\p \v 18`

425. **2:19** (para) 2.7 new scene (Bathsheba before Solomon); NRSVue breaks
    **Apply:** `1Kgs.2.19` la: `\v 19` → `\p \v 19`

426. **2:21** (para) 2.7 change of speaker
    **Apply:** `1Kgs.2.21` la: `\v 21` → `\p \v 21`

427. **3:10** (para) 2.7 change of speaker (Solomon → God); NRSVue breaks here
    **Apply:** `1Kgs.3.10` la: `\v 10` → `\p \v 10`

428. **8:15** (para) 2.7 no break between the words introducing a speech and the speech (same speaker as 8:14; cf. 8:22–23)
    **Apply:** `1Kgs.8.15` la: `\p “Grātēs` → `“Grātēs`

429. **13:6** (para) 2.7 change of speaker (the king, after the man of God's speech of 13:2–3)
    **Apply:** `1Kgs.13.6` la: `\v 6` → `\p \v 6`

430. **13:8** (para) 2.7 change of speaker
    **Apply:** `1Kgs.13.8` la: `\v 8` → `\p \v 8`

431. **18:9** (para) 2.7 change of speaker
    **Apply:** `1Kgs.18.9` la: `\v 9` → `\p \v 9`

432. **18:15** (para) 2.7 change of speaker
    **Apply:** `1Kgs.18.15` la: `\v 15` → `\p \v 15`

433. **19:9** (para) 2.7 new speech (the Lord), NRSVue breaks here too
    **Apply:** `1Kgs.19.9` la: `pernoctāvit.` → `pernoctāvit. \p`

434. **19:15** (para) 2.7 change of speaker
    **Apply:** `1Kgs.19.15` la: `\v 15` → `\p \v 15`

435. **20:34** (para) 2.7 change of speaker at the verse and inside it
    **Apply:** `1Kgs.20.34` la: `\v 34` → `\p \v 34`
    **Apply:** `1Kgs.20.34` la: `Samarīam.”` → `Samarīam.” \p`

436. **20:40** (para) 2.7 change of speaker inside the verse
    **Apply:** `1Kgs.20.40` la: `est.”` → `est.” \p`

437. **20:41** (para) 2.7 change of speaker (the prophet answers the king, 20:42)
    **Apply:** `1Kgs.20.41` la: `\v 41` → `\p \v 41`

438. **21:7** (para) 2.7 change of speaker: Jezebel's direct reply to Ahab's reported speech
    **Apply:** `1Kgs.21.7` la: `\v 7` → `\p \v 7`

439. **21:20** (para) 2.7 change of speaker twice (Ahab, then Elijah); NRSVue breaks at 21:20
    **Apply:** `1Kgs.21.20` la: `\v 20` → `\p \v 20`
    **Apply:** `1Kgs.21.20` la: `mī?”` → `mī?” \p`

440. **22:7** (para) 2.7 change of speaker: Jehoshaphat's direct speech after the prophets' reported answer
    **Apply:** `1Kgs.22.7` la: `\v 7` → `\p \v 7`

441. **22:15** (para) 2.7 new scene (NRSVue 22:15) and change of speaker (Cui ille)
    **Apply:** `1Kgs.22.15` la: `\v 15` → `\p \v 15`
    **Apply:** `1Kgs.22.15` la: `nōn?”` → `nōn?” \p`

442. **22:18** (para) 2.7 change of speaker
    **Apply:** `1Kgs.22.18` la: `\v 18` → `\p \v 18`

443. **22:24** (para) 2.7 change of speaker; NRSVue 22:24
    **Apply:** `1Kgs.22.24` la: `\v 24` → `\p \v 24`

444. **22:25** (para) 2.7 change of speaker
    **Apply:** `1Kgs.22.25` la: `\v 25` → `\p \v 25`

445. **22:28** (para) 2.7 change of speaker
    **Apply:** `1Kgs.22.28` la: `\v 28` → `\p \v 28`

## Edge cases, for Nathan

**Decision:** accept all but 447 (Nathan, 2026-12-15: "Accept them", on the recommendation below; 2:7 *quippe quī* keeps its comma). Applied 2026-12-15.

**Claude's recommendation (2026-12-15): accept 71 of the 72; reject 447.** Each was read in its verse.
- **Paragraphs** where the narrative turns, mostly at the NRSVue's breaks: 4:22, 6:37, 7:6, 7:51, 8:14, 8:27, 8:65, 9:25, 10:11 (moved from 10:10), 10:23, 10:26, 12:21, 14:17, 14:29, 18:20, 19:11, 20:7, 20:16, 20:19, 20:23, 21:5, 21:15, 22:37, 22:47. Where the NRSVue breaks inside Castellio's sentence the break moves to his sentence's start (12:5, 18:29), or stands inline at a full stop (19:3). At changes of speaker: 2:30, 13:20, 17:19, 18:39, 20:14 (three speeches in one verse), 21:28, 22:6. 5:8's paragraph moves back to its introduction *ita rescrīpsit:* in 5:7, against 1738's indent, so the reply is not cut from its lead-in.
- **Brackets to commas** round relative and *sī* clauses the sentence can carry (3:19, 8:29, 8:65, 9:11, 12:33, 16:8, 16:9, 21:2, 21:6, 22:52). **Brackets kept** round the *nam*/*enim* asides (8:39, 8:46, 8:50–51), where commas would put a comma before *nam*/*enim*, and at 11:26 and 18:3–4, where commas would pile up; the comma moved to after the closing bracket.
- **Commas by the rules**, each with the grouping read: 1:51 (the accusative and infinitive in apposition to *Quod*), 4:19 (*rēgis terram* serving both kings, as the Hebrew), 6:12, 9:16, 9:28 and 10:8 (participle phrases after *quī* marked off), 10:5 (ruling 4B), 11:2, 11:7, 14:10, 15:5 (ruling 5A), 18:28, 19:21, 20:30, 21:4, 21:11, 22:4. A colon announcing an oracle's words at 17:14 and 21:23.
- **13:20, a new note**: the Hebrew has the word come to the old prophet who brought the man of God back; Castellio has Jōva speak with the man of God himself (13:26 fits his reading). Worth recording.
- **Reject 447 (2:7)**: *quippe quī* with the subjunctive is a dependent relative, so style-rules 2.3 keeps the comma; the brief's `;` before *quippe* is for the conjunction. Every *quippe quī/quæ* in the books audited so far has a comma (9 places).

Not changed, for the record: 22:6 *dominō dante* stays lowercase (the four hundred prophets' Hebrew *adonai*, not the Name; Castellio's *Jōva* is kept for the Name, and the lowercase leaves their oracle as vague as theirs is). 10:29 (horses brought *from* the Hittite and Syrian kings, the Hebrew *to* them) is Castellio's reading, left without a note as phase 2 left it. 2:46–3:1 (a chapter beginning inside his sentence) stays as phase 2 decided.

Two files go with this: `data/review/1kgs-orig-fixes.md` (7:9 *defectis* → *desectis* in the printed text, read on the page) and `data/review/baales-macron.md` (*Baales* → *Baalēs* in ten places across Judges, 1 Samuel, 1 Kings, 2 Chronicles and Jeremiah). I recommend both.

446. **1:51** (punct) 2.4 no comma between metū and its infinitive, none before the accusative and infinitive after cōnfirmet; 2.2 colon before the main verb respondit (1:52) → comma. Edge: comma kept after nūntiātum (the accusative and infinitive taken as apposition to Quod)
    **Apply:** `1Kgs.1.51` la: `metū,` → `metū`
    **Apply:** `1Kgs.1.51` la: `cōnfirmet,` → `cōnfirmet`
    **Apply:** `1Kgs.1.51` la: `necātūrum:` → `necātūrum,`

447. **2:7** (punct) Edge: the brief's ; before quippe; but quippe quī + subjunctive is a dependent relative (2.3 would keep the comma). Claude to choose
    **Apply:** `1Kgs.2.7` la: `convīctōrum,` → `convīctōrum;`

448. **2:30** (para,punct) 2.2 colon between two verbs of one subject → comma; colon before a speech with inquit (2:31) → comma; 2.7 Solomon's direct reply to Joab's reported answer, the paragraph at the sentence that introduces it. Edge: the inline break and the comma before the speech
    **Apply:** `1Kgs.2.30` la: `renuit:` → `renuit,`
    **Apply:** `1Kgs.2.30` la: `dīcit.` → `dīcit. \p`
    **Apply:** `1Kgs.2.30` la: `retulit:` → `retulit,`

449. **3:19** (punct) brackets round the quod-clause → commas (decision 101 convention; edge)
    **Apply:** `1Kgs.3.19` la: `(quod` → `quod`
    **Apply:** `1Kgs.3.19` la: `incubuerat)` → `incubuerat,`

450. **4:19** (punct) 2.4 rēgis terram serves both genitives (Hebrew: Gilead, the land of Sihon … and Og): comma moved to mark the apposition, none before et (edge: changes the grouping)
    **Apply:** `1Kgs.4.19` la: `Galaadītidem` → `Galaadītidem,`
    **Apply:** `1Kgs.4.19` la: `Amorræōrum,` → `Amorræōrum`

451. **4:22** (para) 2.7 the Latin turns from the extent of his rule to his daily provision; NRSVue breaks here; 1738 not (edge)
    **Apply:** `1Kgs.4.22` la: `\v 22` → `\p \v 22`

452. **5:8** (para) 2.7 the reply's paragraph begins with its introduction (5:7 ita rescrīpsit:); NRSVue 5:7–12 one block; against 1738's indent here (edge)
    **Apply:** `1Kgs.5.8` la: `\p \v 8` → `\v 8`

453. **6:12** (punct) 2.3 ; before the dependent sī clause → , (and after the sī clauses before the main clause); edge: a long sentence, a ; at the main joint (cūrāveris;) would also be allowed
    **Apply:** `1Kgs.6.12` la: `pertinet;` → `pertinet,`
    **Apply:** `1Kgs.6.12` la: `cūrāveris;` → `cūrāveris,`

454. **6:37** (para) 2.7 the dating summary (37–38, one sentence) a paragraph of its own, as the NRSVue; edge: present and 1738 run on from 36
    **Apply:** `1Kgs.6.37` la: `\v 37` → `\p \v 37`

455. **7:6** (para) 2.7 a new building (the hall of pillars), as the NRSVue; edge: 1738 and present run on from 2
    **Apply:** `1Kgs.7.6` la: `\v 6` → `\p \v 6`

456. **7:51** (para,punct) 2.4 series A, B atque C: no comma before atque (high); 2.7 paragraph at the dedicated treasures, a new action, as the NRSVue (edge)
    **Apply:** `1Kgs.7.51` la: `\v 51` → `\p \v 51`
    **Apply:** `1Kgs.7.51` la: `aurum,` → `aurum`

457. **8:14** (punct,para) 2.4 no comma between subject and complement (high); edge: \m → \p, the scene turns after the poem (NRSVue and its heading break here)
    **Apply:** `1Kgs.8.14` la: `\m \v 14` → `\p \v 14`
    **Apply:** `1Kgs.8.14` la: `rēx,` → `rēx`

458. **8:27** (punct,para) 2.5 capital after ? (flag; high); edge: \p where the prayer turns to God's dwelling (NRSVue breaks here), the speech reopening with “ (8:26 left open)
    **Apply:** `1Kgs.8.27` la: `\v 27 Enimvērō` → `\p \v 27 “Enimvērō`
    **Apply:** `1Kgs.8.27` la: `ēn` → `Ēn`

459. **8:29** (punct) edge: brackets round a relative clause → commas (flag)
    **Apply:** `1Kgs.8.29` la: `templum (quem` → `templum, quem`
    **Apply:** `1Kgs.8.29` la: `dēstināstī)` → `dēstināstī,`

460. **8:39** (punct) edge (flag): brackets kept round the nam aside (as commas it would break 2.2's ; before nam, and 8:40's ut clause follows); the comma moved from before the bracket to after it, closing the prout clause before ut
    **Apply:** `1Kgs.8.39` la: `habēbis,` → `habēbis`
    **Apply:** `1Kgs.8.39` la: `perspicis)` → `perspicis),`

461. **8:46** (punct) edge (flag): brackets kept round the enim aside, comma moved after it; 2.4 no comma after Sī before the nested cum clause, comma before the relative quī clause, none between offēnsus and the object, none in a short sīve … sīve pair
    **Apply:** `1Kgs.8.46` la: `“Sī,` → `“Sī`
    **Apply:** `1Kgs.8.46` la: `peccāverint,` → `peccāverint`
    **Apply:** `1Kgs.8.46` la: `enim` → `enim,`
    **Apply:** `1Kgs.8.46` la: `peccet)` → `peccet),`
    **Apply:** `1Kgs.8.46` la: `offēnsus,` → `offēnsus`
    **Apply:** `1Kgs.8.46` la: `remōtiōrem,` → `remōtiōrem`

462. **8:50** (punct) 2.4 no comma before -que joining two objects of ignōscitō (high); edge: final comma moved to after 8:51's bracket
    **Apply:** `1Kgs.8.50` la: `peccātum,` → `peccātum`
    **Apply:** `1Kgs.8.50` la: `misereantur,` → `misereantur`

463. **8:51** (punct) edge (flag): brackets kept round the nam aside (a whole verse; as commas it would break 2.2's ; before nam, and 8:52's ut clause follows); comma after the bracket, closing the ut clause of 8:50
    **Apply:** `1Kgs.8.51` la: `ēductī)` → `ēductī),`

464. **8:65** (punct,para) edge (flag): brackets round the relative clause → commas, no comma inside ab … ad; edge: \p for the festival, a new time (NRSVue breaks here)
    **Apply:** `1Kgs.8.65` la: `\v 65` → `\p \v 65`
    **Apply:** `1Kgs.8.65` la: `Isrāēlītīs (quōrum` → `Isrāēlītīs, quōrum`
    **Apply:** `1Kgs.8.65` la: `cōnfīniō,` → `cōnfīniō`
    **Apply:** `1Kgs.8.65` la: `aderat)` → `aderat,`

465. **9:11** (punct) edge: brackets round the relative clause the sentence needs → commas (flag paren); 2.4 no comma between subject māteria and its verb
    **Apply:** `1Kgs.9.11` la: `rēgī (ā` → `rēgī, ā`
    **Apply:** `1Kgs.9.11` la: `māteria,` → `māteria`
    **Apply:** `1Kgs.9.11` la: `fuisset)` → `fuisset,`

466. **9:16** (punct) edge: colon before the -que clause → comma (it may continue the relative in quā; a ; would cut it off)
    **Apply:** `1Kgs.9.16` la: `cēpit:` → `cēpit,`

467. **9:25** (para,punct) edge: \p (NRSVue; new topic after 9:24's sentence ends); 2.4 no comma before et joining the objects; commas round the relative quam … cōnstrūxerat
    **Apply:** `1Kgs.9.25` la: `\v 25` → `\p \v 25`
    **Apply:** `1Kgs.9.25` la: `sacrificia,` → `sacrificia`
    **Apply:** `1Kgs.9.25` la: `salūte,` → `salūte`
    **Apply:** `1Kgs.9.25` la: `ārā` → `ārā,`

468. **9:28** (punct) edge: participle phrase Ophīr profectī marked off on both sides (quī is a pronoun, not a conjunction)
    **Apply:** `1Kgs.9.28` la: `quī` → `quī,`

469. **10:5** (punct) edge: ruling 4B, no commas among the short et-joined objects; the long last member et quæ … faciēbat keeps its comma
    **Apply:** `1Kgs.10.5` la: `vīctum,` → `vīctum`
    **Apply:** `1Kgs.10.5` la: `accubātiōnem,` → `accubātiōnem`
    **Apply:** `1Kgs.10.5` la: `vestītum,` → `vestītum`

470. **10:8** (punct) edge: participle phrase marked off on both sides (as 9:28)
    **Apply:** `1Kgs.10.8` la: `quī` → `quī,`

471. **10:10** (para,punct) edge: \p moved to 10:11 (NRSVue: 10:10 closes the visit's paragraph, 10:11 turns to Hiram's fleet); 2.4 no comma before -que joining objects
    **Apply:** `1Kgs.10.10` la: `\p \v 10` → `\v 10`
    **Apply:** `1Kgs.10.10` la: `Sabæ,` → `Sabæ`

472. **10:11** (para) edge: \p moved here from 10:10 (NRSVue; Prætereā turns to the fleet)
    **Apply:** `1Kgs.10.11` la: `\v 11` → `\p \v 11`

473. **10:23** (para,punct) edge: \p (NRSVue; summary of his greatness); 2.2 colon before the result clause ut … (10:24) → comma
    **Apply:** `1Kgs.10.23` la: `\v 23` → `\p \v 23`
    **Apply:** `1Kgs.10.23` la: `superāvit:` → `superāvit,`

474. **10:26** (para,punct) edge: \p (NRSVue; chariots and horses); 2.4 no comma before et joining objects; 2.2 colon before the relative quōs → comma; verse-final colon → ; (10:27 fēcitque)
    **Apply:** `1Kgs.10.26` la: `\v 26` → `\p \v 26`
    **Apply:** `1Kgs.10.26` la: `habēret,` → `habēret`
    **Apply:** `1Kgs.10.26` la: `duodecim:` → `duodecim,`
    **Apply:** `1Kgs.10.26` la: `habēbat:` → `habēbat;`

475. **11:2** (punct) 4B no comma in short vel … vel; edge: participle phrase closed after jūnctus, no comma between subject Solomō and verb habuit (11:3)
    **Apply:** `1Kgs.11.2` la: `illās,` → `illās`
    **Apply:** `1Kgs.11.2` la: `jūnctus Solomō,` → `jūnctus, Solomō`

476. **11:7** (punct) 2.4 no comma before et joining two datives of cōnstrūxerit (edge: the second stands after the verb); verse-final colon before the coordinate idemque fēcerit (11:8) → comma
    **Apply:** `1Kgs.11.7` la: `cōnstrūxerit,` → `cōnstrūxerit`
    **Apply:** `1Kgs.11.7` la: `flāgitiō:` → `flāgitiō,`

477. **11:26** (punct) 2.4 detached appositions marked off, comma after the bracket before the verb; edge: bracket kept (commas would pile up) per the paren flag
    **Apply:** `1Kgs.11.26` la: `Jeroboāmus` → `Jeroboāmus,`
    **Apply:** `1Kgs.11.26` la: `fīlius` → `fīlius,`
    **Apply:** `1Kgs.11.26` la: `vidua)` → `vidua),`

478. **12:5** (para) 2.7 NRSVue breaks at 6, inside Castellio's sentence; the break moved to the sentence's start (the consultation of the elders)
    **Apply:** `1Kgs.12.5` la: `reverterentur.` → `reverterentur. \p`

479. **12:21** (para,punct) 2.4 no comma before -que joining two objects (high); edge: \p where the NRSVue breaks and the Latin turns (At Roboāmus, the muster)
    **Apply:** `1Kgs.12.21` la: `\v 21` → `\p \v 21`
    **Apply:** `1Kgs.12.21` la: `stirpem,` → `stirpem`

480. **12:33** (punct) 2.2 verse-final colon closing the cum clause → comma (main verb supervēnit, 13:1) (high); edge: bracket round the relative clause → commas
    **Apply:** `1Kgs.12.33` la: `octāvī (quem` → `octāvī, quem`
    **Apply:** `1Kgs.12.33` la: `erat)` → `erat,`
    **Apply:** `1Kgs.12.33` la: `ascendisset:` → `ascendisset,`

481. **13:20** (para,note) 2.7 \p (high): change of speaker, NRSVue breaks here; edge: note R, the Hebrew has the word come to the old prophet, who then cries out (21); Castellio has Jova speak to the man of God himself (cf. 13:26 sīcut ipse Jōva eī minātus erat): who speaks the oracle matters to the story
    **Apply:** `1Kgs.13.20` la: `\v 20` → `\p \v 20`
    **Apply:** `1Kgs.13.20` la: `retrāxerat,` → `retrāxerat\f + \fr 13:20 \ft Hebraicē אֶל־הַנָּבִיא אֲשֶׁר הֱשִׁיבוֹ, ‘ad vātem, quī eum redūxerat’; Castelliō dē vāte retractō intellegit.\f*,`

482. **14:10** (punct) edge: comma before the acc. and inf. after anticipatory sīc removed (or a colon?); high: no comma between ex Jeroboāmicīs and nihil; short neque…neque list without commas; colon leading into nothing → ;
    **Apply:** `1Kgs.14.10` la: `habētō,` → `habētō`
    **Apply:** `1Kgs.14.10` la: `Jeroboāmicīs,` → `Jeroboāmicīs`
    **Apply:** `1Kgs.14.10` la: `Isrāēlītīs,` → `Isrāēlītīs`
    **Apply:** `1Kgs.14.10` la: `parietis:` → `parietis;`

483. **14:17** (para,punct) edge: \p where the wife goes home after the speech (NRSVue breaks); high: no comma between subject with bare participle and verb; colon → ;; no comma after atque before the ablative absolute
    **Apply:** `1Kgs.14.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Kgs.14.17` la: `dīgressa,` → `dīgressa`
    **Apply:** `1Kgs.14.17` la: `proficīscitur: atque,` → `proficīscitur; atque`

484. **14:29** (para,punct) edge: \p at the closing formula (NRSVue breaks; as 14:19, 15:23); high: no commas between subjects and verb
    **Apply:** `1Kgs.14.29` la: `\v 29` → `\p \v 29`
    **Apply:** `1Kgs.14.29` la: `rēs,` → `rēs`
    **Apply:** `1Kgs.14.29` la: `gesta,` → `gesta`

485. **15:5** (punct) edge: the participle phrase after quoniam closed by a comma, not the subject cut from its verb (ruling 5A)
    **Apply:** `1Kgs.15.5` la: `obsecūtus Dāvīd,` → `obsecūtus, Dāvīd`

486. **16:8** (punct) edge: bracket round the relative → commas; high: verse-final colon in the cum clause → comma
    **Apply:** `1Kgs.16.8` la: `rēgnum (quod` → `rēgnum, quod`
    **Apply:** `1Kgs.16.8` la: `tenuit)` → `tenuit,`
    **Apply:** `1Kgs.16.8` la: `iniisset:` → `iniisset,`

487. **16:9** (punct) edge: bracket round the relative → commas; high: apposition servus ejus marked off
    **Apply:** `1Kgs.16.9` la: `Zambris` → `Zambris,`
    **Apply:** `1Kgs.16.9` la: `Arsæ (quī` → `Arsæ, quī`
    **Apply:** `1Kgs.16.9` la: `erat)` → `erat,`

488. **17:14** (punct) edge: no comma before the acc. and inf. (2.4); colon after ita prōnūntiat as announcing the oracle's content (2.2), rather than no mark at all
    **Apply:** `1Kgs.17.14` la: `Isrāēlītārum,` → `Isrāēlītārum:`

489. **17:19** (para,punct) edge: \p where Elijah answers the woman's speech (his reply reported, then 17:20 his own speech); high: no comma before the acc. and inf.; participle phrase ex illīus sinū exceptum marked off
    **Apply:** `1Kgs.17.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Kgs.17.19` la: `jussit,` → `jussit`
    **Apply:** `1Kgs.17.19` la: `eumque` → `eumque,`

490. **18:3** (punct) edge: the bracket kept (a two-clause aside, commas would pile up); the comma moved from before ( to after ) in 18:4; apposition domūs prōcūrātōrem marked off
    **Apply:** `1Kgs.18.3` la: `Abdīam` → `Abdīam,`
    **Apply:** `1Kgs.18.3` la: `prōcūrātōrem,` → `prōcūrātōrem`

491. **18:4** (punct) edge: comma after the closing bracket (moved from 18:3); high: participle phrase quīnquāgēnōs … abditōs marked off
    **Apply:** `1Kgs.18.4` la: `eōsque` → `eōsque,`
    **Apply:** `1Kgs.18.4` la: `sustentāverat)` → `sustentāverat),`

492. **18:20** (para) edge: new scene on Carmel (NRSVue breaks and heads a section)
    **Apply:** `1Kgs.18.20` la: `\v 20` → `\p \v 20`

493. **18:28** (punct) edge: comma moved from before eō usque (which belongs with secābant) to before the ut-clause (2.4, as efficiam, ut)
    **Apply:** `1Kgs.18.28` la: `secābant,` → `secābant`
    **Apply:** `1Kgs.18.28` la: `usque` → `usque,`

494. **18:29** (para,punct) edge: \p where Elijah takes over, at the start of Castellio's sentence (the NRSVue's 18:30 break falls inside it); high: verse-final colon closing the cum-clause before jussit (18:30) → comma
    **Apply:** `1Kgs.18.29` la: `solet.` → `solet. \p`
    **Apply:** `1Kgs.18.29` la: `attenderet:` → `attenderet,`

495. **18:39** (para) edge: \p at the people's speech (change of speaker after Elijah's prayer, with 18:38's narrative between)
    **Apply:** `1Kgs.18.39` la: `\v 39` → `\p \v 39`

496. **19:3** (punct,para) 2.2 colon between main clauses → . (Ibique begins the sentence that runs into 19:4); edge: inline \p for the NRSVue's break at 19:4 (Elijah alone into the desert); without the \p, ; and lowercase ibique
    **Apply:** `1Kgs.19.3` la: `vēnit: ibique` → `vēnit. \p Ibique`

497. **19:11** (para,punct) 2.2 colon before the relative-connective main clause → ; (high); edge: \p for the Lord's reported reply and the theophany (NRSVue heading and break at 19:11)
    **Apply:** `1Kgs.19.11` la: `\v 11` → `\p \v 11`
    **Apply:** `1Kgs.19.11` la: `perfringeret:` → `perfringeret;`

498. **19:21** (punct) 2.4 no comma between the subject Elisæus and capit; the participle phrase closed after ab illō instead (edge: or no comma at all)
    **Apply:** `1Kgs.19.21` la: `illō Elisæus,` → `illō, Elisæus`

499. **20:7** (punct,para) 4B no commas in the short et … et list (high); edge: \p for the NRSVue's break (Ahab consults the elders)
    **Apply:** `1Kgs.20.7` la: `\v 7` → `\p \v 7`
    **Apply:** `1Kgs.20.7` la: `suīs,` → `suīs`
    **Apply:** `1Kgs.20.7` la: `fīliīs,` → `fīliīs`
    **Apply:** `1Kgs.20.7` la: `argentō,` → `argentō`

500. **20:14** (para) 2.7 change of speaker at each direct speech (Ahab; Ahab's direct reply to the reported answer; the prophet); edge: four speakers in one verse, the NRSVue keeps 20:13–15 one paragraph
    **Apply:** `1Kgs.20.14` la: `\v 14` → `\p \v 14`
    **Apply:** `1Kgs.20.14` la: `Jōva.` → `Jōva. \p`
    **Apply:** `1Kgs.20.14` la: `īnstruet?”` → `īnstruet?” \p`

501. **20:16** (para) 2.7 NRSVue breaks here (the sortie at noon); edge
    **Apply:** `1Kgs.20.16` la: `\v 16` → `\p \v 16`

502. **20:19** (para) 2.7 NRSVue breaks here (the battle); a sentence start; edge
    **Apply:** `1Kgs.20.19` la: `\v 19` → `\p \v 19`

503. **20:23** (punct,para) 2.4 no comma before the accusative and infinitive, none after sed before the nested sī-clause; 2.2 colon before sed → ; (high); edge: \p for the NRSVue's heading and break (the Arameans' council)
    **Apply:** `1Kgs.20.23` la: `\v 23` → `\p \v 23`
    **Apply:** `1Kgs.20.23` la: `suī,` → `suī`
    **Apply:** `1Kgs.20.23` la: `victōs: sed,` → `victōs; sed`

504. **20:30** (punct) 2.4 participle phrase opened as well as closed; edge: Reliquī may be in apposition to the subject mīllia
    **Apply:** `1Kgs.20.30` la: `Reliquī` → `Reliquī,`

505. **21:2** (punct) edge: brackets round the sī clause → commas, none after aut (5A); colon before the reported offer kept
    **Apply:** `1Kgs.21.2` la: `(sī` → `sī`
    **Apply:** `1Kgs.21.2` la: `vidērētur)` → `vidērētur,`

506. **21:4** (punct) edge: comma after Achābus opens the predicate phrase, none before et joining trīstis/ferēns; colon into nothing → ;; no comma after et before the abl. abs.
    **Apply:** `1Kgs.21.4` la: `Achābus` → `Achābus,`
    **Apply:** `1Kgs.21.4` la: `trīstis,` → `trīstis`
    **Apply:** `1Kgs.21.4` la: `dēcubuit: et,` → `dēcubuit; et`

507. **21:5** (para,punct) edge: \p, Jezebel comes (NRSVue 21:5); no comma before et joining two participles
    **Apply:** `1Kgs.21.5` la: `\v 5` → `\p \v 5`
    **Apply:** `1Kgs.21.5` la: `uxōrī,` → `uxōrī`

508. **21:6** (punct) no comma before the acc. and inf. (twice); edge: brackets round the sī clause → commas, none after aut
    **Apply:** `1Kgs.21.6` la: `narrat,` → `narrat`
    **Apply:** `1Kgs.21.6` la: `(sī` → `sī`
    **Apply:** `1Kgs.21.6` la: `placēret)` → `placēret,`
    **Apply:** `1Kgs.21.6` la: `negāsse,` → `negāsse`

509. **21:11** (punct) edge: no comma after the fronted prep. phrase nor before -que; ejusdem … incolæ marked off as an apposition (otherwise a comma stands between subject and verb)
    **Apply:** `1Kgs.21.11` la: `præscrīptum,` → `præscrīptum`
    **Apply:** `1Kgs.21.11` la: `senātōrēs, prīmōrēsque` → `senātōrēs prīmōrēsque,`

510. **21:15** (para,punct) 2.4 abl. abs. marked off; colon into nothing → ;; edge: \p as the NRSVue (Jezebel's news, a new scene)
    **Apply:** `1Kgs.21.15` la: `\v 15 Jezabēl` → `\p \v 15 Jezabēl,`
    **Apply:** `1Kgs.21.15` la: `adit:` → `adit;`

511. **21:23** (punct) edge: comma before the acc. and inf. → colon after sīc (announces the sentence); or simply no mark
    **Apply:** `1Kgs.21.23` la: `prōnūntiat,` → `prōnūntiat:`

512. **21:28** (para) edge: \p, a new speech (the Lord's) after the narrative; the NRSVue runs 21:27–29 on
    **Apply:** `1Kgs.21.28` la: `\v 28` → `\p \v 28`

513. **22:4** (para,punct) \p before the direct reply to the reported question (high); edge: et … et list without commas, et hominibus et equīs set off as explaining meīs
    **Apply:** `1Kgs.22.4` la: `proficīscī.` → `proficīscī. \p`
    **Apply:** `1Kgs.22.4` la: `mē,` → `mē`
    **Apply:** `1Kgs.22.4` la: `hominibus,` → `hominibus`

514. **22:6** (para,punct) flag: indirect question (subjunctive after quærit) loses its ?, new sentence Cui; ; before nam (high); edge: \p, the king turns to the prophets after Jehoshaphat's speech (NRSVue runs on)
    **Apply:** `1Kgs.22.6` la: `\v 6` → `\p \v 6`
    **Apply:** `1Kgs.22.6` la: `necne? cui` → `necne. Cui`
    **Apply:** `1Kgs.22.6` la: `adoriātur:` → `adoriātur;`

515. **22:37** (para) edge: \p as the NRSVue (the burial and the fulfilment)
    **Apply:** `1Kgs.22.37` la: `\v 37` → `\p \v 37`

516. **22:47** (para) edge: \p as the NRSVue (Edom and the ships, 22:47–49)
    **Apply:** `1Kgs.22.47` la: `\v 47` → `\p \v 47`

517. **22:52** (punct) edge: brackets round the relative → commas
    **Apply:** `1Kgs.22.52` la: `fīliī (quī` → `fīliī, quī`
    **Apply:** `1Kgs.22.52` la: `conjēcerat)` → `conjēcerat,`
