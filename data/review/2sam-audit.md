# 2Sam: the final audit's changes

Built by `python -m pipeline audit 2Sam --proposals` from the readers' verses (`data/review/audit/2Sam/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **12:10** (punct,slip) 2.3 colon before quoniam → , (high); S? absutūrum: no such form of absum (abfutūrus, as text/ISA and SIR abfutūram); 1738 leaf 368 col 1 lines 75–76 absu-|turum, likely f read as long s: Claude to check the page (edge) Claude, 2026-12-14: read on 1738 leaf 368 l.75: *abfu-*, f; read lines corrected, text/orig by 2sam-orig-fixes.md.
    **Apply:** `2Sam.12.10` la: `absutūrum` → `abfutūrum`
    **Apply:** `2Sam.12.10` la: `bellum:` → `bellum,`

2. **19:23** (slip) S (macron): David speaks *to* Shimei, dative *Semeī* (as 16:13 *Semeī*; nominative *Semeis* 19:16, 18, 21); *Semei* reads as a nominative speaker; 1738 leaf 378 col 1 line 92 *quit Semei*
    **Apply:** `2Sam.19.23` la: `Semei,` → `Semeī,`

3. **19:40** (slip,punct) S (macron): ablative *comite Chamaamō* (phase 2 flagged *Chamaamo* unknown); 2.4 ubi-clause marked off; cum … tum comma kept
    **Apply:** `2Sam.19.40` la: `rēx` → `rēx,`
    **Apply:** `2Sam.19.40` la: `Chamaamo` → `Chamaamō`

4. **20:14** (slip) S (macron): -ēnsis as in *Jemīniēnsis* (phase 2 flagged *Beriensibus* unknown)
    **Apply:** `2Sam.20.14` la: `Beriensibus.` → `Beriēnsibus.`

5. **22:11** (slip) S (macron): ablative *cherubō*, as Ps 18:10 *in cherubō*; 1738 leaf 382 col 0 line 27 *cherubo*
    **Apply:** `2Sam.22.11` la: `cherubo` → `cherubō`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

6. **4:4** (note,punct) note before the closing full stop, at the name; 2.4 indirect question marked off
    **Apply:** `2Sam.4.4` la: `audītō` → `audītō,`
    **Apply:** `2Sam.4.4` la: `Mephībōsethus.\f` → `Mephībōsethus\f`
    **Apply:** `2Sam.4.4` la: `dīcitur.\f*` → `dīcitur.\f*.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **1:1** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Sam.1.1` la: `Dāvīd` → `Dāvīd,`

8. **1:2** (punct) 2.4 no comma before et joining two ablatives; 2.2 colon before a connecting relative → . and capital
    **Apply:** `2Sam.1.2` la: `vestibus,` → `vestibus`
    **Apply:** `2Sam.1.2` la: `cōnspersō: quī` → `cōnspersō. Quī`

9. **1:3** (punct) 2.1 indirect question loses ?; comma closes it
    **Apply:** `2Sam.1.3` la: `adesset?` → `adesset,`

10. **1:4** (para,punct) 2.7 new speaker (David after the man; the man inside the verse); 2.2 colons between clauses → ;
    **Apply:** `2Sam.1.4` la: `\v 4` → `\p \v 4`
    **Apply:** `2Sam.1.4` la: `sit.”` → `sit.” \p`
    **Apply:** `2Sam.1.4` la: `prœliō:` → `prœliō;`
    **Apply:** `2Sam.1.4` la: `occubuērunt:` → `occubuērunt;`

11. **1:5** (para,punct) 2.7 new speaker; 2.4 no comma before accusative and infinitive
    **Apply:** `2Sam.1.5` la: `\v 5` → `\p \v 5`
    **Apply:** `2Sam.1.5` la: `scīs,` → `scīs`

12. **1:9** (punct) 2.2 colon before nam and before quippe → ;
    **Apply:** `2Sam.1.9` la: `interfice:` → `interfice;`
    **Apply:** `2Sam.1.9` la: `discrucior:` → `discrucior;`

13. **1:10** (punct) 2.4 no comma before accusative and infinitive; no comma in a short et … et list; brackets kept round the enim aside
    **Apply:** `2Sam.1.10` la: `enim,` → `enim`
    **Apply:** `2Sam.1.10` la: `corōnam,` → `corōnam`

14. **1:12** (punct) 2.4 no comma before et joining two objects of propter
    **Apply:** `2Sam.1.12` la: `exercitum,` → `exercitum`

15. **1:13** (punct) 2.4 no comma before accusative and infinitive
    **Apply:** `2Sam.1.13` la: `dīxisset,` → `dīxisset`

16. **1:14** (punct) 2.4 no comma before the infinitive
    **Apply:** `2Sam.1.14` la: `veritum,` → `veritum`

17. **1:20** (punct) 2.2 colon between parallel commands → ;
    **Apply:** `2Sam.1.20` la: `indicāre:` → `indicāre;`

18. **1:21** (punct) 2.3 colon before a dependent quandoquidem clause → ,
    **Apply:** `2Sam.1.21` la: `perfundāminī:` → `perfundāminī,`

19. **1:26** (punct) 2.4 no comma before comparative quam
    **Apply:** `2Sam.1.26` la: `esset,` → `esset`

20. **2:2** (punct) 2.2 verse-final colon, the sentence going on with -que → ;
    **Apply:** `2Sam.2.2` la: `conjuge:` → `conjuge;`

21. **2:6** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Sam.2.6` la: `rependat:` → `rependat;`

22. **2:9** (punct) 2.4 no comma before et joining two words
    **Apply:** `2Sam.2.9` la: `Ephrāimītās,` → `Ephrāimītās`

23. **2:10** (punct) 2.4 detached apposition marked off (as 2:8); 2.2 colon between clauses → ;, verse-final colon → . (2:11 begins with a connecting relative)
    **Apply:** `2Sam.2.10` la: `Īsbōsethus` → `Īsbōsethus,`
    **Apply:** `2Sam.2.10` la: `iniit:` → `iniit;`
    **Apply:** `2Sam.2.10` la: `sequentibus:` → `sequentibus.`

24. **2:11** (punct) 2.5 capital: the sentence begins here (2:10 now ends with .)
    **Apply:** `2Sam.2.11` la: `in` → `In`

25. **2:12** (punct) 2.4 detached apposition marked off (as 2:8); no comma between the prepositional phrase and its verb
    **Apply:** `2Sam.2.12` la: `autem` → `autem,`
    **Apply:** `2Sam.2.12` la: `servīs,` → `servīs`

26. **2:15** (punct) 2.4 no comma before et joining two subjects; 2.2 verse-final colon → . (2:16 begins with a connecting relative)
    **Apply:** `2Sam.2.15` la: `Īsbōsethō,` → `Īsbōsethō`
    **Apply:** `2Sam.2.15` la: `Dāvīdicī:` → `Dāvīdicī.`

27. **2:16** (punct) 2.5 capital; 2.4 ablative absolute marked off; 2.2 colon before a connecting relative → .; verse-final colon → ; (2:17 goes on with -que)
    **Apply:** `2Sam.2.16` la: `quī` → `Quī,`
    **Apply:** `2Sam.2.16` la: `occubuērunt: ex` → `occubuērunt. Ex`
    **Apply:** `2Sam.2.16` la: `positus:` → `positus;`

28. **2:18** (punct) 2.4 no serial comma before et
    **Apply:** `2Sam.2.18` la: `Abīsæus,` → `Abīsæus`

29. **2:20** (para,punct) 2.4 no comma after the conjunction before the speech; 2.7 new speaker inside the verse
    **Apply:** `2Sam.2.20` la: `et,` → `et`
    **Apply:** `2Sam.2.20` la: `inquit.` → `inquit. \p`

30. **2:23** (punct) 2.2 colons between main clauses → ; and . (new subject); 2.4 participle phrase marked off
    **Apply:** `2Sam.2.23` la: `trānsadēgit:` → `trānsadēgit;`
    **Apply:** `2Sam.2.23` la: `ille ibi` → `ille, ibi`
    **Apply:** `2Sam.2.23` la: `est: ac` → `est. Ac`

31. **2:24** (punct) 2.4 no comma between subject and the prepositional phrase; 2.3 colon closing the cum clause → ,
    **Apply:** `2Sam.2.24` la: `Abīsæus,` → `Abīsæus`
    **Apply:** `2Sam.2.24` la: `pervēnissent:` → `pervēnissent,`

32. **2:26** (punct) 2.5 lower case for the alternative an (1738 an); 2.4 no comma before accusative and infinitive
    **Apply:** `2Sam.2.26` la: `An ignōrās,` → `an ignōrās`

33. **2:27** (para,punct) 2.7 new speaker; 2.4 no comma before the infinitive
    **Apply:** `2Sam.2.27` la: `\v 27` → `\p \v 27`
    **Apply:** `2Sam.2.27` la: `mīlitēs,` → `mīlitēs`

34. **2:28** (punct) 2.2 colons between main clauses → ;
    **Apply:** `2Sam.2.28` la: `cecinit:` → `cecinit;`
    **Apply:** `2Sam.2.28` la: `dēstitērunt:` → `dēstitērunt;`

35. **2:29** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Sam.2.29` la: `trājēcit:` → `trājēcit;`

36. **2:30** (punct) 2.4 participle phrase marked off; 2.2 verse-final colon → ; (2:31 goes on with an ablative absolute)
    **Apply:** `2Sam.2.30` la: `autem` → `autem,`
    **Apply:** `2Sam.2.30` la: `Asaēlem:` → `Asaēlem;`

37. **2:32** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Sam.2.32` la: `sepeliērunt:` → `sepeliērunt;`

38. **3:1** (punct) 2.4 no comma before et joining two genitives under one noun
    **Apply:** `2Sam.3.1` la: `domum,` → `domum`

39. **3:3** (punct) 2.3 list items with commas of their own: colon → ;
    **Apply:** `2Sam.3.3` la: `conjuge:` → `conjuge;`

40. **3:4** (punct) 2.3 list items: colons → ;
    **Apply:** `2Sam.3.4` la: `fīlius: quīntus` → `fīlius; quīntus`
    **Apply:** `2Sam.3.4` la: `Abītālis fīlius:` → `Abītālis fīlius;`

41. **3:8** (para,punct) 2.7 direct reply to Ishbosheth's reported reproach = change of speaker; 2.4 comma closes the participle phrase, none between subject and verb; brackets kept (commas would pile up)
    **Apply:** `2Sam.3.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Sam.3.8` la: `īrātus Abnēr,` → `īrātus, Abnēr`

42. **3:9** (punct) 2.2 verse-final colon inside the nī clause (præstābō … stabiliam) → ,
    **Apply:** `2Sam.3.9` la: `præstābō:` → `præstābō,`

43. **3:10** (punct) 2.4 ruling 4B: no comma inside a short tum … tum list
    **Apply:** `2Sam.3.10` la: `Isrāēlītās,` → `Isrāēlītās`

44. **3:11** (punct) 2.4 no comma between a prepositional phrase and its clause
    **Apply:** `2Sam.3.11` la: `verba,` → `verba`

45. **3:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.3.12` la: `nūntiārent,` → `nūntiārent`

46. **3:13** (punct) 2.4 no comma before acc. and inf.; 2.2 colon between clauses (contrast) → ;
    **Apply:** `2Sam.3.13` la: `respondit,` → `respondit`
    **Apply:** `2Sam.3.13` la: `percutere:` → `percutere;`

47. **3:14** (punct) 2.4 detached apposition marked off (as 4:4 Jonathān, Saūlī fīlius,)
    **Apply:** `2Sam.3.14` la: `Īsbōsethō` → `Īsbōsethō,`

48. **3:15** (punct) 2.2 verse-final colon before a connecting relative → . (16 Quī)
    **Apply:** `2Sam.3.15` la: `fīliō:` → `fīliō.`

49. **3:16** (punct) 2.5 capital after the new full stop
    **Apply:** `2Sam.3.16` la: `quī` → `Quī`

50. **3:19** (punct) 2.4 no comma before et joining two short phrases with one verb
    **Apply:** `2Sam.3.19` la: `Isrāēlītīs,` → `Isrāēlītīs`

51. **3:21** (punct) 2.2 colon between clauses → ;
    **Apply:** `2Sam.3.21` la: `suō:` → `suō;`

52. **3:23** (punct) 2.4 no comma before acc.+inf.; 2.2 verse-final colon, main clause follows in 24 (rēgem adit) → ,
    **Apply:** `2Sam.3.23` la: `est,` → `est`
    **Apply:** `2Sam.3.23` la: `discessisse:` → `discessisse,`

53. **3:24** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `2Sam.3.24` la: `dēmōnstrat,` → `dēmōnstrat`

54. **3:25** (punct) 2.4 no comma before acc.+inf., before et joining two phrases with one verb, or before the infinitive
    **Apply:** `2Sam.3.25` la: `Scīret,` → `Scīret`
    **Apply:** `2Sam.3.25` la: `dēcipiendum,` → `dēcipiendum`
    **Apply:** `2Sam.3.25` la: `negōtia,` → `negōtia`

55. **3:27** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `2Sam.3.27` la: `et,` → `et`

56. **3:28** (punct) 2.4 no comma before acc.+inf.; 2.2 verse-final colon before atque → ;
    **Apply:** `2Sam.3.28` la: `testor,` → `testor`
    **Apply:** `2Sam.3.28` la: `abesse:` → `abesse;`

57. **3:29** (punct) 2.4 no comma before -que joining two datives with one verb
    **Apply:** `2Sam.3.29` la: `capitī,` → `capitī`

58. **3:31** (punct) 2.4 no comma before et joining the ablative absolute and participle phrase (one verb)
    **Apply:** `2Sam.3.31` la: `vestīmentīs,` → `vestīmentīs`

59. **3:37** (punct) 2.4 no comma before acc.+inf.
    **Apply:** `2Sam.3.37` la: `Isrāēlītæ,` → `Isrāēlītæ`

60. **3:38** (punct) 2.4 no comma before acc.+inf.; 2.2 verse-final colon in a series of reported statements → ;
    **Apply:** `2Sam.3.38` la: `suīs,` → `suīs`
    **Apply:** `2Sam.3.38` la: `occubuisse:` → `occubuisse;`

61. **3:39** (punct) 2.2 colon between reported statements → ;
    **Apply:** `2Sam.3.39` la: `sē:` → `sē;`

62. **4:2** (punct) 2.2 ; before nam; verse-final colon before et (4:3) → ;
    **Apply:** `2Sam.4.2` la: `Benjamītās:` → `Benjamītās;`
    **Apply:** `2Sam.4.2` la: `habentur:` → `habentur;`

63. **4:7** (punct) 2.4 participle phrase marked off both sides; 2.2 colon before connecting relative → . and capital
    **Apply:** `2Sam.4.7` la: `illum` → `illum,`
    **Apply:** `2Sam.4.7` la: `abstulērunt: quod` → `abstulērunt. Quod`

64. **4:8** (punct) 2.4 no comma before -que joining two phrases with one verb
    **Apply:** `2Sam.4.8` la: `Saūlō,` → `Saūlō`

65. **5:1** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.5.1` la: `dēmōnstrant,` → `dēmōnstrant`

66. **5:5** (punct) 2.2/2.3 the two halves of the scīlicet explanation joined by ; (not a new sentence)
    **Apply:** `2Sam.5.5` la: `mēnsēs.` → `mēnsēs;`

67. **5:6** (punct) 2.2 colon leads into nothing: the ablative absolute runs on to cēpit (5:7) → ,
    **Apply:** `2Sam.5.6` la: `arbitrārentur:` → `arbitrārentur,`

68. **5:7** (punct) 2.2 colon before a new main clause (eōque) → ;
    **Apply:** `2Sam.5.7` la: `urbs:` → `urbs;`

69. **5:11** (punct) 2.4 no comma before et/-que joining objects of one verb; 2.2 colon → ; (intellēxitque)
    **Apply:** `2Sam.5.11` la: `lēgātōs,` → `lēgātōs`
    **Apply:** `2Sam.5.11` la: `cedrinam,` → `cedrinam`
    **Apply:** `2Sam.5.11` la: `lignāriōs,` → `lignāriōs`
    **Apply:** `2Sam.5.11` la: `cōnstruerent:` → `cōnstruerent;`

70. **5:12** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.5.12` la: `Dāvīd,` → `Dāvīd`

71. **5:14** (punct) 2.2 colon before the list of names
    **Apply:** `2Sam.5.14` la: `sunt,` → `sunt:`

72. **5:17** (punct) 2.2 colon before a new sentence (connecting relative) → . and capital
    **Apply:** `2Sam.5.17` la: `fēcērunt: quō` → `fēcērunt. Quō`

73. **5:22** (para,punct) 2.7 new episode (second attack), NRSVue's break; 2.2 verse-final colon before et-clause → ;
    **Apply:** `2Sam.5.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Sam.5.22` la: `tetendērunt:` → `tetendērunt;`

74. **5:23** (punct) 2.2 colon before the connecting relative → ;; verse-final colon inside the sentence (ac … invādere, 5:24, still on jussus est) → ,
    **Apply:** `2Sam.5.23` la: `Jōvam:` → `Jōvam;`
    **Apply:** `2Sam.5.23` la: `adīre:` → `adīre,`

75. **5:24** (punct) 2.2 ; before enim
    **Apply:** `2Sam.5.24` la: `invādere:` → `invādere;`

76. **6:4** (punct) 2.3 colon between list members with commas of their own (ablative absolutes) → ;
    **Apply:** `2Sam.6.4` la: `præcēdente:` → `præcēdente;`

77. **6:5** (punct) 2.4 no comma before -que/et joining words with one verb
    **Apply:** `2Sam.6.5` la: `autem,` → `autem`
    **Apply:** `2Sam.6.5` la: `stirpe,` → `stirpe`
    **Apply:** `2Sam.6.5` la: `īnstrūmentīs,` → `īnstrūmentīs`

78. **6:7** (punct) 2.4 no comma between subject and object
    **Apply:** `2Sam.6.7` la: `Deus,` → `Deus`

79. **6:9** (punct) 2.4 participle phrases marked off both sides
    **Apply:** `2Sam.6.9` la: `Dāvīd` → `Dāvīd,`

80. **6:11** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Sam.6.11` la: `fuit:` → `fuit;`

81. **6:12** (punct) 2.2 colon closing the postquam clause → ,; verse-final colon before the dependent cum clause (6:13) → ,
    **Apply:** `2Sam.6.12` la: `esse:` → `esse,`
    **Apply:** `2Sam.6.12` la: `īnfert:` → `īnfert,`

82. **6:15** (punct) 2.4 no comma before -que joining words of one verb; 2.2 colon closing the cum clause → ,
    **Apply:** `2Sam.6.15` la: `Dāvīde,` → `Dāvīde`
    **Apply:** `2Sam.6.15` la: `stirpe,` → `stirpe`
    **Apply:** `2Sam.6.15` la: `clāmōre,` → `clāmōre`
    **Apply:** `2Sam.6.15` la: `dūcerētur:` → `dūcerētur,`

83. **6:16** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Sam.6.16` la: `fīlia` → `fīlia,`

84. **6:19** (punct) 4B no comma in the tum … tum pair; 2.4 no comma before -que joining objects
    **Apply:** `2Sam.6.19` la: `virōs,` → `virōs`
    **Apply:** `2Sam.6.19` la: `collȳridās,` → `collȳridās`

85. **6:21** (punct) 2.4 participle phrase marked off, no comma before -que joining datives, none before the infinitive
    **Apply:** `2Sam.6.21` la: `mē` → `mē,`
    **Apply:** `2Sam.6.21` la: `patrī,` → `patrī`
    **Apply:** `2Sam.6.21` la: `jussit,` → `jussit`

86. **7:1** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Sam.7.1` la: `rēx` → `rēx,`

87. **7:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.7.2` la: `prōposuit,` → `prōposuit`

88. **7:3** (punct) 2.2 ; before enim
    **Apply:** `2Sam.7.3` la: `habēret:` → `habēret;`

89. **7:6** (punct) 2.4 no comma between the adverbial phrase and its verb
    **Apply:** `2Sam.7.6` la: `diem,` → `diem`

90. **7:8** (punct) 2.2 verse-final colon between main clauses (tibique, 7:9) → ;
    **Apply:** `2Sam.7.8` la: `essēs:` → `essēs;`

91. **7:9** (punct) 2.2 verse-final colon between main clauses (meīsque, 7:10) → ;
    **Apply:** `2Sam.7.9` la: `maximī:` → `maximī;`

92. **7:14** (punct) 2.2 colons between main clauses → ;
    **Apply:** `2Sam.7.14` la: `erit:` → `erit;`
    **Apply:** `2Sam.7.14` la: `animadvertam:` → `animadvertam;`

93. **7:16** (punct) 2.4 no comma before et joining subjects of one verb
    **Apply:** `2Sam.7.16` la: `rēgnum,` → `rēgnum`

94. **7:17** (punct) 2.4 no comma before -que joining objects
    **Apply:** `2Sam.7.17` la: `verba,` → `verba`
    **Apply:** `2Sam.7.17` la: `ōrāculum,` → `ōrāculum`

95. **7:18** (punct) 2.2 verse-final colon before the dependent nisi clause (7:19) → ,
    **Apply:** `2Sam.7.18` la: `Jōva:` → `Jōva,`

96. **7:24** (punct) 2.2 colon between main clauses → ;
    **Apply:** `2Sam.7.24` la: `stabilīvistī:` → `stabilīvistī;`

97. **7:25** (punct) 2.4 no comma before -que joining datives
    **Apply:** `2Sam.7.25` la: `tuō,` → `tuō`

98. **7:27** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before a consequence (connecting relative) → ;
    **Apply:** `2Sam.7.27` la: `significāstī,` → `significāstī`
    **Apply:** `2Sam.7.27` la: `īnstrūctūrum:` → `īnstrūctūrum;`

99. **8:2** (punct) 2.3 colon before the relative quārum → ,; 2.2 second colon (a new action, -que) → ;; 2.4 no comma between object and complement (Mōabītās vectīgālēs)
    **Apply:** `2Sam.8.2` la: `dīvīsit:` → `dīvīsit,`
    **Apply:** `2Sam.8.2` la: `cōnservāvit:` → `cōnservāvit;`
    **Apply:** `2Sam.8.2` la: `Mōabītās, vectīgālēs` → `Mōabītās vectīgālēs`

100. **8:4** (punct) 2.4 no comma before et joining two objects of cēpit; ; before the ablative absolute → ,; præter centum not cut from curribus (the relative quōs closes it)
    **Apply:** `2Sam.8.4` la: `cēpit,` → `cēpit`
    **Apply:** `2Sam.8.4` la: `peditum;` → `peditum,`
    **Apply:** `2Sam.8.4` la: `curribus,` → `curribus`

101. **8:6** (punct) 2.4 the two attributive participles of the dative Syriæ share it: no comma before et, none between the indirect object and its verb
    **Apply:** `2Sam.8.6` la: `Damascēnōrum,` → `Damascēnōrum`
    **Apply:** `2Sam.8.6` la: `redāctæ,` → `redāctæ`

102. **8:8** (punct) ruling 4B: no commas in the et … et list of single nouns
    **Apply:** `2Sam.8.8` la: `æreum,` → `æreum`
    **Apply:** `2Sam.8.8` la: `columnās,` → `columnās`
    **Apply:** `2Sam.8.8` la: `lavācra,` → `lavācra`

103. **8:9** (punct) 2.4 no comma before the accusative and infinitive; detached apposition Hemāthæ rēx marked off (else rēx Adarezeri runs together)
    **Apply:** `2Sam.8.9` la: `Thōis` → `Thōis,`

104. **8:10** (punct) 2.2/2.3 verse-final colon before the relative quæ quidem (8:11) → ,; the bracketed nam aside kept (commas cannot take a nam clause)
    **Apply:** `2Sam.8.10` la: `ferret:` → `ferret,`

105. **8:12** (punct) 2.4 no comma before et in a list A, B et C (cum … tum commas kept)
    **Apply:** `2Sam.8.12` la: `Palæstīnīs,` → `Palæstīnīs`

106. **8:14** (punct) 2.4 the parenthesis et quidem ūniversæ closed by a comma
    **Apply:** `2Sam.8.14` la: `ūniversæ` → `ūniversæ,`

107. **8:17** (punct) 2.4 no comma between the predicate Pontificēs and its objects (as 8:16 Exercitūs ducem habuit Jōābum); the comma between the two names with patronymics kept
    **Apply:** `2Sam.8.17` la: `Pontificēs,` → `Pontificēs`

108. **9:2** (punct) 2.3 colon before the relative quem → ,; 2.1 indirect question (an esset) loses its ?
    **Apply:** `2Sam.9.2` la: `Sība:` → `Sība,`
    **Apply:** `2Sam.9.2` la: `Sība?` → `Sība.`

109. **9:3** (punct) 2.4 no comma before the accusative and infinitive (respondit superesse)
    **Apply:** `2Sam.9.3` la: `respondit,` → `respondit`

110. **9:4** (punct) 2.1 indirect question loses its ? and is closed by a comma (no capital); 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.9.4` la: `esset? respondit,` → `esset, respondit`

111. **9:10** (punct) 2.4 no comma before et joining two objects of habēbat
    **Apply:** `2Sam.9.10` la: `quīndecim,` → `quīndecim`

112. **9:11** (para,punct) 2.4 no comma before the accusative and infinitive; 2.7 change of speaker (David, mēnsam meam) → \p before the speech
    **Apply:** `2Sam.9.11` la: `respondit,` → `respondit`
    **Apply:** `2Sam.9.11` la: `jussisset.` → `jussisset. \p`

113. **9:13** (punct) 2.2 colon before nam → ;
    **Apply:** `2Sam.9.13` la: `Hierosolymæ:` → `Hierosolymæ;`

114. **10:1** (punct) 2.4 the ablative absolute with words of its own marked off on both sides
    **Apply:** `2Sam.10.1` la: `Posteā` → `Posteā,`

115. **10:2** (punct) 2.4 no comma between the dative and the prepositional phrase inside the ut clause
    **Apply:** `2Sam.10.2` la: `fīliō,` → `fīliō`

116. **10:3** (punct) 2.4 no comma before the accusative and infinitive (nōn … sed commas kept)
    **Apply:** `2Sam.10.3` la: `suō,` → `suō`

117. **10:6** (punct) 2.4 no comma before the accusative and infinitive; none before et joining the two genitives, nor between them and their head mīllia; none before et joining the last two objects
    **Apply:** `2Sam.10.6` la: `intellegentēs,` → `intellegentēs`
    **Apply:** `2Sam.10.6` la: `Bēthrohōbānōrum,` → `Bēthrohōbānōrum`
    **Apply:** `2Sam.10.6` la: `Sophēnōrum,` → `Sophēnōrum`
    **Apply:** `2Sam.10.6` la: `mīlle,` → `mīlle`

118. **10:9** (punct) 2.4 no comma before the accusative and infinitive; ruling 4B et ā fronte … et ā tergō short phrases, no comma
    **Apply:** `2Sam.10.9` la: `intellegēns,` → `intellegēns`
    **Apply:** `2Sam.10.9` la: `imminēre,` → `imminēre`

119. **10:11** (punct) 2.3 ; before the main clause after a sī clause → ,; 2.2 colon between the two conditions (contrast) → ;
    **Apply:** `2Sam.10.11` la: `prement; tū` → `prement, tū`
    **Apply:** `2Sam.10.11` la: `auxilium:` → `auxilium;`
    **Apply:** `2Sam.10.11` la: `prement; ego` → `prement, ego`

120. **10:12** (punct) 2.4 no comma before -que joining two phrases of one verb
    **Apply:** `2Sam.10.12` la: `nostrō,` → `nostrō`

121. **10:13** (punct) 2.2 colon leads into nothing (the ablative absolute belongs to 10:14's clause) → ;
    **Apply:** `2Sam.10.13` la: `commīsit:` → `commīsit;`

122. **10:15** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `2Sam.10.15` la: `Syrī videntēs,` → `Syrī, videntēs`

123. **10:16** (punct) 2.4 detached apposition (as 10:18 Sōbachō, Adarezeriānī exercitūs duce)
    **Apply:** `2Sam.10.16` la: `Sōbachus` → `Sōbachus,`

124. **10:17** (punct) 2.3 colon before the relative ubi (where) → ,
    **Apply:** `2Sam.10.17` la: `pervēnit:` → `pervēnit,`

125. **10:18** (punct) 2.4 no comma before et joining the two nouns of one ablative absolute
    **Apply:** `2Sam.10.18` la: `quadrīgāriīs,` → `quadrīgāriīs`

126. **10:19** (punct) 2.2 colon (new subject, joined in sense) → ;; 2.4 no comma before the infinitive of metuērunt
    **Apply:** `2Sam.10.19` la: `sunt:` → `sunt;`
    **Apply:** `2Sam.10.19` la: `Syrī,` → `Syrī`

127. **11:4** (punct) 2.4 no comma between verb and object (eam … arcessendam)
    **Apply:** `2Sam.11.4` la: `cūrāvit,` → `cūrāvit`

128. **11:5** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.11.5` la: `nūntiātum,` → `nūntiātum`

129. **11:7** (punct) 2.4 participle phrase marked off (comma after Dāvīd)
    **Apply:** `2Sam.11.7` la: `Dāvīd ex` → `Dāvīd, ex`

130. **11:8** (punct) 2.4 no comma before the accusative and infinitive nor before -que joining the infinitives; 2.2 colon → ; ; participle phrase marked off, none between object and verb
    **Apply:** `2Sam.11.8` la: `jussit,` → `jussit`
    **Apply:** `2Sam.11.8` la: `dēscendere,` → `dēscendere`
    **Apply:** `2Sam.11.8` la: `lavāre: illumque` → `lavāre; illumque,`

131. **11:10** (punct) 2.4 no comma before the accusative and infinitive; 2.1 indirect question (subjunctive after quæsīvit) loses ?
    **Apply:** `2Sam.11.10` la: `Dāvīd, Ūrīam` → `Dāvīd Ūrīam`
    **Apply:** `2Sam.11.10` la: `dēscendisset?` → `dēscendisset.`

132. **11:11** (para,punct) 2.7 direct reply to David's reported question: change of speaker; 4B no commas in the short et lists; 2.4 none before -que joining two subjects; 2.2 colon → ;
    **Apply:** `2Sam.11.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Sam.11.11` la: `Isrāēlītæ,` → `Isrāēlītæ`
    **Apply:** `2Sam.11.11` la: `Jōābus,` → `Jōābus`
    **Apply:** `2Sam.11.11` la: `habent:` → `habent;`
    **Apply:** `2Sam.11.11` la: `pōtandum,` → `pōtandum`

133. **11:12** (punct) 2.2 colon leading into nothing → ; ; 2.4 no comma before et joining two phrases with one verb
    **Apply:** `2Sam.11.12` la: `diē:` → `diē;`
    **Apply:** `2Sam.11.12` la: `diē,` → `diē`

134. **11:16** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `2Sam.11.16` la: `Jōābus` → `Jōābus,`
    **Apply:** `2Sam.11.16` la: `sciēbat,` → `sciēbat`

135. **11:20** (punct) 2.4 no comma after sī before the nested participle phrase (now after rēx); none before the accusatives and infinitives; the rhetorical question in reported speech keeps ?
    **Apply:** `2Sam.11.20` la: `sī, rēx` → `sī rēx,`
    **Apply:** `2Sam.11.20` la: `dīxisset,` → `dīxisset`
    **Apply:** `2Sam.11.20` la: `nescīrent,` → `nescīrent`

136. **11:23** (punct) 2.3 ; before the main clause (11:24) after the cum clauses → ,
    **Apply:** `2Sam.11.23` la: `īnstitissēmus;` → `īnstitissēmus,`

137. **11:25** (punct) 2.2 colon before enim → ; ; the other two colons lead into nothing → ;
    **Apply:** `2Sam.11.25` la: `ferret:` → `ferret;`
    **Apply:** `2Sam.11.25` la: `faciat:` → `faciat;`
    **Apply:** `2Sam.11.25` la: `ēverteret:` → `ēverteret;`

138. **11:26** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon → . (11:27 opens with the relative connective)
    **Apply:** `2Sam.11.26` la: `intellēxit,` → `intellēxit`
    **Apply:** `2Sam.11.26` la: `lūxit:` → `lūxit.`

139. **11:27** (punct) 2.5 capital: a new sentence after 11:26's full stop
    **Apply:** `2Sam.11.27` la: `quō` → `Quō`

140. **12:1** (punct) 2.4 no comma between subject and verb; the participle phrase closed before Jōva (none after Sed)
    **Apply:** `2Sam.12.1` la: `facinore Jōva,` → `facinore, Jōva`

141. **12:4** (punct) 2.4 no comma between subject and verb (ille parsit) nor between object and verb; 2.2 colon → ;
    **Apply:** `2Sam.12.4` la: `ille,` → `ille`
    **Apply:** `2Sam.12.4` la: `pecoribus:` → `pecoribus;`
    **Apply:** `2Sam.12.4` la: `oviculam,` → `oviculam`

142. **12:5** (para,punct) 2.7 change of speaker (David answers Nathan's parable); 2.4 participle phrase marked off
    **Apply:** `2Sam.12.5` la: `\v 5` → `\p \v 5`
    **Apply:** `2Sam.12.5` la: `Dāvīd` → `Dāvīd,`

143. **12:7** (para,punct) 2.7 change of speaker (NRSVue breaks here too); 2.2 colons in the anaphora (ego … ego … tibi) lead into nothing → ;
    **Apply:** `2Sam.12.7` la: `\v 7` → `\p \v 7`
    **Apply:** `2Sam.12.7` la: `ūnxī:` → `ūnxī;`
    **Apply:** `2Sam.12.7` la: `dēfendī:` → `dēfendī;`

144. **12:8** (punct) 2.3 colon before a participle phrase → ,
    **Apply:** `2Sam.12.8` la: `dedī:` → `dedī,`

145. **12:11** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.12.11` la: `Scītō,` → `Scītō`

146. **12:12** (punct) 2.2 colon before sed → ;
    **Apply:** `2Sam.12.12` la: `fēcistī:` → `fēcistī;`

147. **12:14** (punct) 2.4 no comma after the conjunction before the nested quoniam clause; 2.3 ; before the main clause → ,
    **Apply:** `2Sam.12.14` la: `tamen,` → `tamen`
    **Apply:** `2Sam.12.14` la: `dedistī;` → `dedistī,`

148. **12:18** (punct) 2.2 colon leading into nothing → . (relative connective opens the sentence); 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.12.18` la: `puer: cujus` → `puer. Cujus`
    **Apply:** `2Sam.12.18` la: `conjicerent,` → `conjicerent`

149. **12:19** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive; 2.1 indirect question (num + subjunctive) loses ?
    **Apply:** `2Sam.12.19` la: `Dāvīd` → `Dāvīd,`
    **Apply:** `2Sam.12.19` la: `intellegēns,` → `intellegēns`
    **Apply:** `2Sam.12.19` la: `esset?` → `esset.`

150. **12:20** (punct) 2.4 participle phrase marked off (comma after ingressus); 2.2 colon → ;
    **Apply:** `2Sam.12.20` la: `ingressus adōrāvit.` → `ingressus, adōrāvit.`
    **Apply:** `2Sam.12.20` la: `poposcit:` → `poposcit;`

151. **12:21** (punct) 2.1 indirect question (subjunctive after quærentibus) loses ?; the sentence runs on to respondit (12:22): comma
    **Apply:** `2Sam.12.21` la: `cēpisset?` → `cēpisset,`

152. **12:22** (punct) 2.4 participle phrase marked off (comma after Jōva)
    **Apply:** `2Sam.12.22` la: `Jōva` → `Jōva,`

153. **12:24** (punct) 2.4 participle phrase marked off
    **Apply:** `2Sam.12.24` la: `Dāvīd` → `Dāvīd,`

154. **12:26** (punct) 2.4 participle phrase marked off; 2.2 verse-final colon leading into nothing → ;
    **Apply:** `2Sam.12.26` la: `Jōābus` → `Jōābus,`
    **Apply:** `2Sam.12.26` la: `cēperat:` → `cēperat;`

155. **12:27** (punct) 2.4 no comma before the accusatives and infinitives nor before -que joining them; 2.2 verse-final colon → ; (12:28 the message's second part, reported)
    **Apply:** `2Sam.12.27` la: `significāvit,` → `significāvit`
    **Apply:** `2Sam.12.27` la: `oppugnāvisse,` → `oppugnāvisse`
    **Apply:** `2Sam.12.27` la: `cēpisse:` → `cēpisse;`

156. **12:31** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.12.31` la: `necāvit:` → `necāvit;`

157. **13:1** (punct) 2.4 detached apposition marked off, as Amnōn's in 13:2
    **Apply:** `2Sam.13.1` la: `Absālōmus` → `Absālōmus,`
    **Apply:** `2Sam.13.1` la: `fīlius` → `fīlius,`

158. **13:3** (punct) 2.4 detached apposition marked off, as 13:32
    **Apply:** `2Sam.13.3` la: `Semaæ` → `Semaæ,`
    **Apply:** `2Sam.13.3` la: `Dāvīdis` → `Dāvīdis,`

159. **13:4** (punct) 2.1 indirect question loses ?; 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.13.4` la: `macrēsceret?` → `macrēsceret,`
    **Apply:** `2Sam.13.4` la: `respondit,` → `respondit`

160. **13:9** (punct) 2.4 no comma after et before the ablative absolute; participle phrase marked off; ablative absolute closed
    **Apply:** `2Sam.13.9` la: `et,` → `et`
    **Apply:** `2Sam.13.9` la: `Amnōn` → `Amnōn,`
    **Apply:** `2Sam.13.9` la: `omnibus` → `omnibus,`

161. **13:13** (punct) 2.5 capital after ?; colon → ; before neque enim
    **Apply:** `2Sam.13.13` la: `et tū` → `Et tū`
    **Apply:** `2Sam.13.13` la: `rēge:` → `rēge;`

162. **13:16** (punct) 2.4 no comma before the accusative and infinitive; colon closing the ablative absolute → ,
    **Apply:** `2Sam.13.16` la: `dīcente,` → `dīcente`
    **Apply:** `2Sam.13.16` la: `fuisset:` → `fuisset,`

163. **13:17** (punct) 2.4 no comma before the accusative and infinitive, nor before et joining two that share jussit
    **Apply:** `2Sam.13.17` la: `jussit,` → `jussit`
    **Apply:** `2Sam.13.17` la: `ēmittī,` → `ēmittī`

164. **13:19** (punct) 2.4 ablative absolutes marked off (opening comma, comma after the bracket closing the relative); the bracketed aside kept
    **Apply:** `2Sam.13.19` la: `Thāmār` → `Thāmār,`
    **Apply:** `2Sam.13.19` la: `induī)` → `induī),`

165. **13:20** (para,punct) 2.7 new speaker (Absalom), NRSVue breaks here; 2.2 colon → ;
    **Apply:** `2Sam.13.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Sam.13.20` la: `est: nōlī` → `est; nōlī`

166. **13:22** (punct) 4B no comma in the short neque … neque
    **Apply:** `2Sam.13.22` la: `loquerētur,` → `loquerētur`

167. **13:24** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.13.24` la: `dēmōnstrāvit,` → `dēmōnstrāvit`

168. **13:26** (punct) 2.2 colon → ;; 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.13.26` la: `suus:` → `suus;`
    **Apply:** `2Sam.13.26` la: `negante,` → `negante`

169. **13:27** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `2Sam.13.27` la: `Amnōnem,` → `Amnōnem`

170. **13:30** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.13.30` la: `fāma,` → `fāma`

171. **13:32** (punct) 2.4 no comma before the accusative and infinitive; colons → ; before enim and nam
    **Apply:** `2Sam.13.32` la: `putāret,` → `putāret`
    **Apply:** `2Sam.13.32` la: `esse: sōlum` → `esse; sōlum`
    **Apply:** `2Sam.13.32` la: `esse: nam` → `esse; nam`

172. **13:33** (punct) 2.4 no comma before the accusative and infinitive; colon → ; before etenim
    **Apply:** `2Sam.13.33` la: `persuādēret,` → `persuādēret`
    **Apply:** `2Sam.13.33` la: `mortuōs:` → `mortuōs;`

173. **13:34** (punct) 2.4 no comma between verb and object
    **Apply:** `2Sam.13.34` la: `animadvertisset,` → `animadvertisset`

174. **13:35** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.13.35` la: `rēgī,` → `rēgī`

175. **13:36** (punct) 2.2 colon announcing nothing → ;
    **Apply:** `2Sam.13.36` la: `fīliī:` → `fīliī;`

176. **14:1** (punct) 2.4 apposition marked off; no comma before the accusative and infinitive
    **Apply:** `2Sam.14.1` la: `Jōābus` → `Jōābus,`
    **Apply:** `2Sam.14.1` la: `intellegēns,` → `intellegēns`

177. **14:2** (punct) 2.2 colon inside the ut clause (adīret, 14:3, still depends on persuāsit) → ,
    **Apply:** `2Sam.14.2` la: `simulāret:` → `simulāret,`

178. **14:3** (punct) 2.2 colon leading into no speech → ;
    **Apply:** `2Sam.14.3` la: `loquerētur:` → `loquerētur;`

179. **14:7** (punct) 2.2 colon inside the ut clause (auferant still depends on ut) → ,
    **Apply:** `2Sam.14.7` la: `perdant:` → `perdant,`

180. **14:9** (para,punct) 2.7 new speaker; 2.4 no comma before -que joining the ablative absolute's two subjects
    **Apply:** `2Sam.14.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Sam.14.9` la: `tē,` → `tē`

181. **14:10** (para,punct) 2.7 new speaker; 2.2 colon (consequence) → ;
    **Apply:** `2Sam.14.10` la: `\v 10` → `\p \v 10`
    **Apply:** `2Sam.14.10` la: `mē:` → `mē;`

182. **14:11** (para,punct) 2.7 new speaker at the verse and inside it; 2.4 quæsō parenthetical marked off
    **Apply:** `2Sam.14.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Sam.14.11` la: `“Mementō` → `“Mementō,`
    **Apply:** `2Sam.14.11` la: `perdant.”` → `perdant.” \p`

183. **14:13** (para,punct) 2.7 new speaker; 2.4 comma before the ut clause after the bracketed aside (kept: it holds a vocative)
    **Apply:** `2Sam.14.13` la: `\v 13` → `\p \v 13`
    **Apply:** `2Sam.14.13` la: `carēs)` → `carēs),`

184. **14:14** (punct) 2.2 colon before sed (contrast) → ;
    **Apply:** `2Sam.14.14` la: `ēripere:` → `ēripere;`

185. **14:15** (punct) 2.4 no comma after the conjunction before the nested ut clause
    **Apply:** `2Sam.14.15` la: `vērō,` → `vērō`

186. **14:16** (punct) 2.2 colon between the sī clause and its apodosis (14:17 tum …) → ,
    **Apply:** `2Sam.14.16` la: `auferāmur:` → `auferāmur,`

187. **14:17** (punct) 2.2 colon → ; before quippe
    **Apply:** `2Sam.14.17` la: `præbeat’:` → `præbeat’;`

188. **14:19** (para,punct) 2.7 new speaker at the verse and inside it; 2.2 verse-final colon announcing nothing → ;
    **Apply:** `2Sam.14.19` la: `\v 19` → `\p \v 19`
    **Apply:** `2Sam.14.19` la: `fēcistī?”` → `fēcistī?” \p`
    **Apply:** `2Sam.14.19` la: `īnstrūxit:` → `īnstrūxit;`

189. **14:20** (punct) 2.2 colon → ;
    **Apply:** `2Sam.14.20` la: `Jōābus:` → `Jōābus;`

190. **14:22** (para,punct) 2.7 new speaker (Joab); 2.4 participle phrase marked off; no comma after et before the speech (as 2:20)
    **Apply:** `2Sam.14.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Sam.14.22` la: `Jōābus` → `Jōābus,`
    **Apply:** `2Sam.14.22` la: `et,` → `et`

191. **14:23** (punct) 2.4 no comma between subject and object (the participle fused at the head)
    **Apply:** `2Sam.14.23` la: `Jōābus,` → `Jōābus`

192. **14:24** (punct) 2.4 no comma before neque joining two infinitives of one verb
    **Apply:** `2Sam.14.24` la: `concēdere,` → `concēdere`

193. **14:26** (punct) 2.4 comma closing the cum clause after the bracketed aside (kept)
    **Apply:** `2Sam.14.26` la: `tondērī)` → `tondērī),`

194. **14:27** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `2Sam.14.27` la: `trēs,` → `trēs`

195. **14:29** (punct) 2.4 no comma after the conjunction before the ablative absolute
    **Apply:** `2Sam.14.29` la: `Atque,` → `Atque`

196. **14:31** (punct) 2.1 indirect question loses ?
    **Apply:** `2Sam.14.31` la: `incendissent?` → `incendissent.`

197. **14:32** (punct) 2.4 no comma before the accusative and infinitive (twice); 2.2 colons between reported clauses → ;
    **Apply:** `2Sam.14.32` la: `respondit,` → `respondit`
    **Apply:** `2Sam.14.32` la: `dīceret,` → `dīceret`
    **Apply:** `2Sam.14.32` la: `vēnisse:` → `vēnisse;`
    **Apply:** `2Sam.14.32` la: `esse:` → `esse;`

198. **14:33** (punct) 2.2 colon (new action) → ;
    **Apply:** `2Sam.14.33` la: `ēvocāvit:` → `ēvocāvit;`

199. **15:1** (punct) 2.4 no comma before -que/et joining objects of one verb
    **Apply:** `2Sam.15.1` la: `currūs, equitātumque,` → `currūs equitātumque`

200. **15:2** (punct) 2.2 colon leading into a new action → ;
    **Apply:** `2Sam.15.2` la: `Absālōmus:` → `Absālōmus;`

201. **15:3** (punct) 2.4 no comma before the accusative and infinitive; relative clause marked off
    **Apply:** `2Sam.15.3` la: `eī,` → `eī`
    **Apply:** `2Sam.15.3` la: `eum` → `eum,`

202. **15:4** (punct) 2.2 ; before enim
    **Apply:** `2Sam.15.4` la: `dēferrentur:` → `dēferrentur;`

203. **15:7** (punct) 2.4 no comma before et joining two infinitives of one verb
    **Apply:** `2Sam.15.7` la: `īre,` → `īre`

204. **15:9** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.15.9` la: `dictitārent,` → `dictitārent`

205. **15:13** (punct) 2.2 verse-final colon closing the postquam clause → , (main clause in 15:14)
    **Apply:** `2Sam.15.13` la: `adjēcisse:` → `adjēcisse,`

206. **15:14** (punct) 2.2 colons joining reported clauses (consequence, new command) → ;
    **Apply:** `2Sam.15.14` la: `fugiant:` → `fugiant;`
    **Apply:** `2Sam.15.14` la: `posse:` → `posse;`

207. **15:15** (punct) 2.4 no comma before the accusative and infinitive; 2.2 verse-final colon, narrative goes on → . (15:16 Itaque)
    **Apply:** `2Sam.15.15` la: `dīxērunt,` → `dīxērunt`
    **Apply:** `2Sam.15.15` la: `esse:` → `esse.`

208. **15:16** (punct) 2.5 capital after 15:15's full stop; 2.2 verse-final colon → ; (15:17 ēgressusque)
    **Apply:** `2Sam.15.16` la: `itaque` → `Itaque`
    **Apply:** `2Sam.15.16` la: `relictīs:` → `relictīs;`

209. **15:19** (para,punct) 2.7 new speech, new scene (NRSVue 19); 2.2 colons leading into nothing → ;
    **Apply:** `2Sam.15.19` la: `\v 19` → `\p \v 19`
    **Apply:** `2Sam.15.19` la: `comitēris:` → `comitēris;`
    **Apply:** `2Sam.15.19` la: `vertistī:` → `vertistī;`

210. **15:23** (punct) 2.4 no comma after the conjunction before the ablative absolute; none before et joining its two participles
    **Apply:** `2Sam.15.23` la: `autem,` → `autem`
    **Apply:** `2Sam.15.23` la: `prætergressīs,` → `prætergressīs`

211. **15:24** (punct) 2.4 no comma before -que joining two objects
    **Apply:** `2Sam.15.24` la: `Sadōcum,` → `Sadōcum`

212. **15:25** (punct) 2.3 ; before the main clause after sī → ,; 2.2 verse-final colon → ; (sīn follows)
    **Apply:** `2Sam.15.25` la: `erit;` → `erit,`
    **Apply:** `2Sam.15.25` la: `exhibēbit:` → `exhibēbit;`

213. **15:26** (punct) 2.3 ; after the sīn clause → ,
    **Apply:** `2Sam.15.26` la: `negāverit;` → `negāverit,`

214. **15:29** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.15.29` la: `Hierosolymam:` → `Hierosolymam;`

215. **15:31** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.15.31` la: `esset,` → `esset`

216. **15:32** (para,punct) 2.7 new scene at the summit (NRSVue 32); 2.4 no comma before et joining two ablative absolutes
    **Apply:** `2Sam.15.32` la: `\v 32` → `\p \v 32`
    **Apply:** `2Sam.15.32` la: `tunicā,` → `tunicā`

217. **15:33** (punct) 2.3 ; after the sī clause → ,; 2.2 verse-final colon → ; (sīn follows)
    **Apply:** `2Sam.15.33` la: `pergēs;` → `pergēs,`
    **Apply:** `2Sam.15.33` la: `onerī:` → `onerī;`

218. **15:34** (punct) 2.3 ; after the sīn clause → ,
    **Apply:** `2Sam.15.34` la: `prōmīseris;` → `prōmīseris,`

219. **15:36** (punct) 2.2 colon before a relative clause → ,
    **Apply:** `2Sam.15.36` la: `Abiāthāris:` → `Abiāthāris,`

220. **15:37** (punct) 2.4 detached apposition marked off, as 16:16
    **Apply:** `2Sam.15.37` la: `Chūsæus` → `Chūsæus,`

221. **16:2** (para,punct) 2.4 no comma after et before the speech (as 2:20, 14:22); 2.7 Ziba answers; 2.3 list of clauses → ;
    **Apply:** `2Sam.16.2` la: `et,` → `et`
    **Apply:** `2Sam.16.2` la: `inquit.` → `inquit. \p`
    **Apply:** `2Sam.16.2` la: `familiam:` → `familiam;`
    **Apply:** `2Sam.16.2` la: `juvenēs,` → `juvenēs;`

222. **16:4** (para,punct) 2.7 change of speaker twice; 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.16.4` la: `\v 4` → `\p \v 4`
    **Apply:** `2Sam.16.4` la: `scītō,` → `scītō`
    **Apply:** `2Sam.16.4` la: `facultātēs.”` → `facultātēs.” \p`

223. **16:5** (punct) 2.2 colon after the ubi clause → ,; 2.4 participle phrase marked off; verse-final colon before the relative → ,
    **Apply:** `2Sam.16.5` la: `Bahūrīm:` → `Bahūrīm,`
    **Apply:** `2Sam.16.5` la: `quīdam` → `quīdam,`
    **Apply:** `2Sam.16.5` la: `fīlius:` → `fīlius,`

224. **16:6** (punct) 2.4 no comma before -que joining two ablatives; none between object and verb
    **Apply:** `2Sam.16.6` la: `turbā,` → `turbā`
    **Apply:** `2Sam.16.6` la: `omnēs,` → `omnēs`

225. **16:8** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.16.8` la: `trādit:` → `trādit;`

226. **16:11** (punct) 2.2 colons joining clauses → ;, ; before nam
    **Apply:** `2Sam.16.11` la: `māchinātur:` → `māchinātur;`
    **Apply:** `2Sam.16.11` la: `maledīcat:` → `maledīcat;`
    **Apply:** `2Sam.16.11` la: `est:` → `est;`

227. **16:14** (punct) 2.4 no comma before et joining two subjects
    **Apply:** `2Sam.16.14` la: `autem,` → `autem`

228. **16:16** (punct) 2.2 colon leading into nothing → ; (the speech is introduced by dīxit); 2.4 vocatives
    **Apply:** `2Sam.16.16` la: `vēnit:` → `vēnit;`
    **Apply:** `2Sam.16.16` la: `“Salvē` → `“Salvē,`
    **Apply:** `2Sam.16.16` la: `salvē` → `salvē,`

229. **16:18** (para,punct) 2.7 direct reply to reported speech; 2.4 no commas in a short et … et … et list, none between subject and verb
    **Apply:** `2Sam.16.18` la: `\v 18` → `\p \v 18`
    **Apply:** `2Sam.16.18` la: `Jōva,` → `Jōva`
    **Apply:** `2Sam.16.18` la: `hī,` → `hī`
    **Apply:** `2Sam.16.18` la: `Isrāēlītæ,` → `Isrāēlītæ`

230. **16:21** (punct) 2.2 colon before a purpose clause → ,; 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.16.21` la: `comprimeret:` → `comprimeret,`
    **Apply:** `2Sam.16.21` la: `Isrāēlītæ,` → `Isrāēlītæ`

231. **16:22** (punct) 2.4 no commas round a prepositional phrase of the verb
    **Apply:** `2Sam.16.22` la: `concubīnās,` → `concubīnās`
    **Apply:** `2Sam.16.22` la: `Isrāēlītārum,` → `Isrāēlītārum`

232. **16:23** (punct) ruling 4B: no commas in a short tum … tum list
    **Apply:** `2Sam.16.23` la: `Dāvīdem,` → `Dāvīdem`
    **Apply:** `2Sam.16.23` la: `Absālōmum,` → `Absālōmum`

233. **17:2** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `2Sam.17.2` la: `et,` → `et`

234. **17:4** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `2Sam.17.4` la: `Absālōmus,` → `Absālōmus`

235. **17:6** (punct) 2.2 colon leading into a new action → ;; no comma before necne (alternative of the indirect question)
    **Apply:** `2Sam.17.6` la: `sententia:` → `sententia;`
    **Apply:** `2Sam.17.6` la: `putet,` → `putet`

236. **17:8** (punct) 2.4 no comma before the acc.+inf.; none before et joining two complements of one esse
    **Apply:** `2Sam.17.8` la: `scīs,` → `scīs`
    **Apply:** `2Sam.17.8` la: `esse,` → `esse`

237. **17:9** (punct) 2.4 no comma before the acc.+inf. (twice), none before aut joining two phrases of one verb; 2.2 verse-final colon before the apodosis (17:10) → ,
    **Apply:** `2Sam.17.9` la: `Scītō,` → `Scītō`
    **Apply:** `2Sam.17.9` la: `antrō,` → `antrō`
    **Apply:** `2Sam.17.9` la: `fuerit,` → `fuerit`
    **Apply:** `2Sam.17.9` la: `Absālōmānōrum:` → `Absālōmānōrum,`

238. **17:10** (punct) 2.4 no comma before et joining two complements of sunt; none before the acc.+inf.
    **Apply:** `2Sam.17.10` la: `sunt,` → `sunt`
    **Apply:** `2Sam.17.10` la: `Isrāēlītæ,` → `Isrāēlītæ`

239. **17:12** (punct) ruling 4B: no comma in a short neque … neque pair
    **Apply:** `2Sam.17.12` la: `ipse,` → `ipse`

240. **17:13** (punct) 2.2 colon after the sī clause → ,
    **Apply:** `2Sam.17.13` la: `recēperit:` → `recēperit,`

241. **17:17** (punct) 2.2 colon before a relative (purpose) clause → ,; the bracketed aside kept (a whole main clause the sentence could lose)
    **Apply:** `2Sam.17.17` la: `īvit:` → `īvit,`

242. **17:18** (punct) 2.2 colon leading into a consequence → ;
    **Apply:** `2Sam.17.18` la: `indicāvit:` → `indicāvit;`

243. **17:20** (punct) 2.4 no comma before the acc.+inf.; none inside the one ablative absolute quæsītīs … neque inventīs
    **Apply:** `2Sam.17.20` la: `respondit,` → `respondit`
    **Apply:** `2Sam.17.20` la: `illīs,` → `illīs`

244. **17:22** (punct) 2.4 participle phrase marked off
    **Apply:** `2Sam.17.22` la: `Dāvīd` → `Dāvīd,`

245. **17:23** (punct) 2.2 colon leading into the next actions → ;
    **Apply:** `2Sam.17.23` la: `proficīscitur:` → `proficīscitur;`

246. **17:24** (punct) 2.4 ablative absolute marked off
    **Apply:** `2Sam.17.24` la: `Absālōmus` → `Absālōmus,`
    **Apply:** `2Sam.17.24` la: `Isrāēlītīs` → `Isrāēlītīs,`

247. **17:29** (punct) 2.4 no comma before et ending a series; 2.2 colon before a participle phrase → ,; no comma before the acc.+inf.
    **Apply:** `2Sam.17.29` la: `ovēs,` → `ovēs`
    **Apply:** `2Sam.17.29` la: `commeātum: suspicātī,` → `commeātum, suspicātī`

248. **18:1** (punct) 2.4 ablative absolutes marked off; 2.3 no ; before the main clause (18:2 tribuit)
    **Apply:** `2Sam.18.1` la: `Dāvīd` → `Dāvīd,`
    **Apply:** `2Sam.18.1` la: `cōnstitūtīs;` → `cōnstitūtīs,`

249. **18:4** (punct) 2.4 participle phrase closed by a comma (none after Ita); 2.3 no ; before the main clause (18:5 mandāvit)
    **Apply:** `2Sam.18.4` la: `obsecūtus` → `obsecūtus,`
    **Apply:** `2Sam.18.4` la: `mīllēnīs;` → `mīllēnīs,`

250. **18:6** (punct) 2.4 no comma after Igitur before the ablative absolute; 2.2 verse-final colon before the relative ubi (18:7) → ,
    **Apply:** `2Sam.18.6` la: `Igitur,` → `Igitur`
    **Apply:** `2Sam.18.6` la: `Ephrāimītārum:` → `Ephrāimītārum,`

251. **18:8** (punct) 2.4 no comma before comparative quam
    **Apply:** `2Sam.18.8` la: `absūmpsit,` → `absūmpsit`

252. **18:10** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.18.10` la: `nūntiāvit,` → `nūntiāvit`

253. **18:11** (punct,para) 2.7 change of speaker (Joab's direct reply to reported speech); 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.18.11` la: `\v 11` → `\p \v 11`
    **Apply:** `2Sam.18.11` la: `fuisset,` → `fuisset`

254. **18:17** (punct) 2.2 colon after an ablative absolute → ,
    **Apply:** `2Sam.18.17` la: `dīlāpsīs:` → `dīlāpsīs,`

255. **18:18** (punct) 2.2 colon before a connecting relative (new statement) → .
    **Apply:** `2Sam.18.18` la: `monumentum: quam` → `monumentum. Quam`

256. **18:19** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.18.19` la: `nūntiandum,` → `nūntiandum`

257. **18:20** (punct,para) 2.7 change of speaker (direct reply to Ahimaaz's reported request); 2.2 colon between contrasted clauses → ;
    **Apply:** `2Sam.18.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Sam.18.20` la: `nūntius:` → `nūntius;`

258. **18:21** (punct) 2.4 participle phrase marked off
    **Apply:** `2Sam.18.21` la: `Chūsis` → `Chūsis,`

259. **18:22** (punct,para) 2.7 change of speaker twice; 2.4 apposition marked off as in 18:19
    **Apply:** `2Sam.18.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Sam.18.22` la: `Achīmaas` → `Achīmaas,`
    **Apply:** `2Sam.18.22` la: `curram?”` → `curram?” \p`

260. **18:25** (punct) 2.4 no comma before the acc.+inf.; none after Atque before the ablative absolute
    **Apply:** `2Sam.18.25` la: `dīxit,` → `dīxit`
    **Apply:** `2Sam.18.25` la: `Atque,` → `Atque`

261. **18:26** (punct) 2.4 no comma before the acc.+inf.; 2.2 colon before the main clause (18:27 subjēcit) → , (the comma before hominem accurrere kept: it explains id)
    **Apply:** `2Sam.18.26` la: `dīxisset,` → `dīxisset`
    **Apply:** `2Sam.18.26` la: `portāre:` → `portāre,`

262. **18:27** (punct) 2.4 no comma before the acc.+inf. (three times); apposition marked off as in 18:19
    **Apply:** `2Sam.18.27` la: `speculātor,` → `speculātor`
    **Apply:** `2Sam.18.27` la: `conjicere,` → `conjicere`
    **Apply:** `2Sam.18.27` la: `Achīmaam` → `Achīmaam,`
    **Apply:** `2Sam.18.27` la: `esse, respondit,` → `esse respondit`

263. **18:29** (punct,para) 2.7 change of speaker twice; 2.2 colon before cēterum (contrast) → ;
    **Apply:** `2Sam.18.29` la: `\v 29` → `\p \v 29`
    **Apply:** `2Sam.18.29` la: `Absālōmus?”` → `Absālōmus?” \p`
    **Apply:** `2Sam.18.29` la: `mitteret:` → `mitteret;`

264. **19:4** (punct) 2.2 colon after the speech where the sentence runs on (*eumque ita admonet*) → comma
    **Apply:** `2Sam.19.4` la: `mī”:` → `mī”,`

265. **19:5** (punct) 2.4 no comma before -que/et joining genitives of one noun; ruling 4B tum … tum list; brackets kept (flag: aside with a list inside)
    **Apply:** `2Sam.19.5` la: `tuam,` → `tuam`
    **Apply:** `2Sam.19.5` la: `līberōrum,` → `līberōrum`
    **Apply:** `2Sam.19.5` la: `jūstārum,` → `jūstārum`
    **Apply:** `2Sam.19.5` la: `concubīnārum,` → `concubīnārum`

266. **19:6** (punct) ruling 4B et … et of single words
    **Apply:** `2Sam.19.6` la: `faciās,` → `faciās`

267. **19:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.19.7` la: `cōmiter:` → `cōmiter;`

268. **19:9** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.19.9` la: `tribūs,` → `tribūs`

269. **19:10** (punct) 2.2 colon before a consequence → ; (rhetorical question kept)
    **Apply:** `2Sam.19.10` la: `esse:` → `esse;`

270. **19:11** (punct) 2.2 colon after a cum-clause before its main clause (19:12) → comma
    **Apply:** `2Sam.19.11` la: `vēnissent:` → `vēnissent,`

271. **19:13** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.19.13` la: `es:` → `es;`

272. **19:14** (punct) 2.2 verse-final colon where the narrative goes on → . (19:15 can begin a sentence)
    **Apply:** `2Sam.19.14` la: `revenīret:` → `revenīret.`

273. **19:15** (punct) 2.5 capital after 19:14's full stop
    **Apply:** `2Sam.19.15` la: `eōque` → `Eōque`

274. **19:17** (punct) 2.4 no comma before et joining two subjects
    **Apply:** `2Sam.19.17` la: `quīndecim,` → `quīndecim`

275. **19:18** (punct) 2.2 colon closing the cum-clause/ablative absolute before the main clause → comma
    **Apply:** `2Sam.19.18` la: `obsequerētur:` → `obsequerētur,`

276. **19:19** (punct) 2.4 no comma before the object infinitive
    **Apply:** `2Sam.19.19` la: `indūcitō,` → `indūcitō`

277. **19:20** (punct) 2.4 no comma before acc.+inf.; 2.2 colon before a consequence → ;
    **Apply:** `2Sam.19.20` la: `sciō,` → `sciō`
    **Apply:** `2Sam.19.20` la: `peccāvisse:` → `peccāvisse;`

278. **19:22** (para,punct) 2.7 change of speaker; 2.4 no comma before acc.+inf.
    **Apply:** `2Sam.19.22` la: `\v 22` → `\p \v 22`
    **Apply:** `2Sam.19.22` la: `nesciam,` → `nesciam`

279. **19:24** (punct) 2.2 verse-final colon before the connecting relative *Cui* → .; brackets kept (flag: long clause, commas would pile up)
    **Apply:** `2Sam.19.24` la: `dēscendit:` → `dēscendit.`

280. **19:25** (punct) 2.5 capital, new sentence
    **Apply:** `2Sam.19.25` la: `cui` → `Cui`

281. **19:26** (para,punct) 2.7 change of speaker; 2.4 no comma before et joining infinitives / after a conjunction before the ablative absolute; 2.2 colon closing the cum-clause → comma
    **Apply:** `2Sam.19.26` la: `\v 26` → `\p \v 26`
    **Apply:** `2Sam.19.26` la: `īnsternere,` → `īnsternere`
    **Apply:** `2Sam.19.26` la: `cōgitārem:` → `cōgitārem,`

282. **19:32** (punct) 2.2 ; before *nam*
    **Apply:** `2Sam.19.32` la: `senex:` → `senex;`

283. **19:35** (punct) 2.2 colon after a cum-clause → comma
    **Apply:** `2Sam.19.35` la: `octōgintā:` → `octōgintā,`

284. **19:37** (punct) 2.4 no comma before et joining infinitives
    **Apply:** `2Sam.19.37` la: `revertī,` → `revertī`

285. **19:39** (punct) 2.4 ubi-clause marked off both sides
    **Apply:** `2Sam.19.39` la: `rēx` → `rēx,`

286. **19:41** (punct) 2.4 no commas before -que/et joining objects
    **Apply:** `2Sam.19.41` la: `rēgem,` → `rēgem`
    **Apply:** `2Sam.19.41` la: `familiam,` → `familiam`

287. **19:42** (punct) 2.4 no comma before acc.+inf.; 2.2 colon → ;
    **Apply:** `2Sam.19.42` la: `respondērunt,` → `respondērunt`
    **Apply:** `2Sam.19.42` la: `proximum:` → `proximum;`

288. **19:43** (punct) 2.4 no comma before acc.+inf.; 2.2 colon closing the cum-clause (main clause 20:1 *accidit*) → comma
    **Apply:** `2Sam.19.43` la: `objiciēbant,` → `objiciēbant`
    **Apply:** `2Sam.19.43` la: `superārent:` → `superārent,`

289. **20:1** (punct) 2.2 colon leading into nothing → ; (line division kept)
    **Apply:** `2Sam.20.1` la: `habēmus:` → `habēmus;`

290. **20:3** (punct) 2.4 participle phrase marked off; 2.2 colon → ;
    **Apply:** `2Sam.20.3` la: `autem` → `autem,`
    **Apply:** `2Sam.20.3` la: `habuit:` → `habuit;`

291. **20:5** (punct) 2.3 no ; before the main clause (20:6): comma closes the cum-clause
    **Apply:** `2Sam.20.5` la: `morārētur;` → `morārētur,`

292. **20:6** (punct) 2.2 colon closing the quoniam-clause → comma
    **Apply:** `2Sam.20.6` la: `Absālōmus:` → `Absālōmus,`

293. **20:7** (punct) ruling 4B et … et list of short phrases
    **Apply:** `2Sam.20.7` la: `mīlitēs,` → `mīlitēs`
    **Apply:** `2Sam.20.7` la: `Phelethæī,` → `Phelethæī`

294. **20:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.20.9` la: `adloquēns:` → `adloquēns;`

295. **20:12** (punct) 2.4 no comma before acc.+inf.; 2.2 colon closing the cum-clause → comma
    **Apply:** `2Sam.20.12` la: `vidēret,` → `vidēret`
    **Apply:** `2Sam.20.12` la: `circumstāre:` → `circumstāre,`

296. **20:15** (punct) 2.2 colon closing the ablative absolute before the main clause (20:16) → comma
    **Apply:** `2Sam.20.15` la: `labefactantibus:` → `labefactantibus,`

297. **20:19** (punct) 2.2 colons leading into nothing → ;
    **Apply:** `2Sam.20.19` la: `fidēlēs:` → `fidēlēs;`
    **Apply:** `2Sam.20.19` la: `cōnāris:` → `cōnāris;`

298. **20:20** (para,punct) 2.7 change of speaker; 2.2 colon leading into nothing → . (20:21 begins *Nōn ita est*)
    **Apply:** `2Sam.20.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Sam.20.20` la: `ēvertam:` → `ēvertam.`

299. **20:21** (punct,para) 2.5 capital; 2.7 change of speaker inside the verse
    **Apply:** `2Sam.20.21` la: `nōn` → `Nōn`
    **Apply:** `2Sam.20.21` la: `discēdam.”` → `discēdam.” \p`

300. **20:24** (punct) 2.3 list items → ;
    **Apply:** `2Sam.20.24` la: `tribūtō:` → `tribūtō;`
    **Apply:** `2Sam.20.24` la: `commentāriīs,` → `commentāriīs;`

301. **20:25** (punct) 2.3 list item → ;; the list ends before 20:26's own sentence (*fuit*)
    **Apply:** `2Sam.20.25` la: `scrība,` → `scrība;`
    **Apply:** `2Sam.20.25` la: `pontificēs:` → `pontificēs.`

302. **21:1** (punct) 2.2 colon leading into nothing → ;; 2.4 no comma between the two subjects of the acc.+inf. joined by et
    **Apply:** `2Sam.21.1` la: `Jōvæ:` → `Jōvæ;`
    **Apply:** `2Sam.21.1` la: `Saūlum,` → `Saūlum`

303. **21:4** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.21.4` la: `respondērunt,` → `respondērunt`

304. **21:5** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.21.5` la: `respondērunt,` → `respondērunt`

305. **21:9** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.21.9` la: `dedit:` → `dedit;`

306. **21:10** (punct) ruling 4B: no comma in a short vel … vel pair
    **Apply:** `2Sam.21.10` la: `avibus,` → `avibus`

307. **21:11** (punct) 2.2 verse-final colon: the postquam clause runs into the main verb *profectus est* (21:12) → comma
    **Apply:** `2Sam.21.11` la: `est:` → `est,`

308. **21:12** (punct) 2.4 no comma before et joining two genitives of one noun
    **Apply:** `2Sam.21.12` la: `Saūlī,` → `Saūlī`

309. **21:13** (punct) 2.4 participle phrase marked off on both sides (subject *ossa* … *sepulta sunt*, 21:14)
    **Apply:** `2Sam.21.13` la: `ossa` → `ossa,`

310. **21:17** (punct) 2.4 no comma before the acc.+inf.
    **Apply:** `2Sam.21.17` la: `jūrāvērunt,` → `jūrāvērunt`

311. **22:3** (punct) 2.2 colons leading into nothing → ;; verse-final colon before the parallel relative *quī mē Jōva … dēfendat* (22:4) → comma
    **Apply:** `2Sam.22.3` la: `cōnfīdam:` → `cōnfīdam;`
    **Apply:** `2Sam.22.3` la: `cornū:` → `cornū;`
    **Apply:** `2Sam.22.3` la: `tueātur:` → `tueātur,`

312. **22:6** (punct) 2.2 colon after the cum clauses before the main clause (22:7) → comma
    **Apply:** `2Sam.22.6` la: `præpedīrent:` → `præpedīrent,`

313. **22:9** (punct) 2.4 no comma before -que joining two objects of *ējaculāns*
    **Apply:** `2Sam.22.9` la: `nāribus,` → `nāribus`

314. **22:10** (punct) 2.2 colon leading into nothing; the -que clause (*cherubo īnsidēbat*) is coordinate → comma
    **Apply:** `2Sam.22.10` la: `dēscendēbat:` → `dēscendēbat,`

315. **22:17** (punct) 2.4 no comma before et joining two gerundives of one verb
    **Apply:** `2Sam.22.17` la: `ēripiendum,` → `ēripiendum`

316. **22:22** (punct) 2.2 colon leading into nothing (*quīn* adds, 22:23) → ;
    **Apply:** `2Sam.22.22` la: `fueram:` → `fueram;`

317. **22:27** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.22.27` la: `præbēs:` → `præbēs;`

318. **22:31** (punct) ruling 4B: no comma in a short et … et pair
    **Apply:** `2Sam.22.31` la: `integra,` → `integra`

319. **22:32** (punct) 2.1 two direct questions: ? after the first, capital after it
    **Apply:** `2Sam.22.32` la: `Jōva:` → `Jōva?`
    **Apply:** `2Sam.22.32` la: `quod` → `Quod`

320. **22:33** (punct) 2.4 relative clause marked off on both sides
    **Apply:** `2Sam.22.33` la: `Deus` → `Deus,`

321. **22:37** (punct) 2.4 no comma after the conjunction before an ablative absolute
    **Apply:** `2Sam.22.37` la: `ut,` → `ut`

322. **22:39** (punct) 2.4 no comma after the conjunction before a participle phrase
    **Apply:** `2Sam.22.39` la: `ut,` → `ut`

323. **22:40** (punct) 2.2 colon leading into nothing (parallel *tū mihi*, 22:41) → ;
    **Apply:** `2Sam.22.40` la: `adversāriōs:` → `adversāriōs;`

324. **22:44** (punct) 2.3 colon before a parallel ut clause (22:45) → comma
    **Apply:** `2Sam.22.44` la: `hominēs:` → `hominēs,`

325. **22:45** (punct) 2.3 colon before a parallel ut clause (22:46) → comma
    **Apply:** `2Sam.22.45` la: `obœdiant:` → `obœdiant,`

326. **22:47** (punct) 2.4 vocatives marked off; 2.2 colons leading into nothing → ;
    **Apply:** `2Sam.22.47` la: `Vīve Jōva:` → `Vīve, Jōva;`
    **Apply:** `2Sam.22.47` la: `agō:` → `agō;`
    **Apply:** `2Sam.22.47` la: `tē Deus,` → `tē, Deus,`
    **Apply:** `2Sam.22.47` la: `nūmen extollō:` → `nūmen, extollō;`

327. **23:9** (punct) 2.2/2.4 colon after the cum clauses before the main clause in 23:10 → ,
    **Apply:** `2Sam.23.9` la: `Isrāēlītæ:` → `Isrāēlītæ,`

328. **23:10** (punct) 2.4 no comma between subject and object
    **Apply:** `2Sam.23.10` la: `reliquī,` → `reliquī`

329. **23:12** (punct) 2.4 no comma after a conjunction before an ablative absolute
    **Apply:** `2Sam.23.12` la: `et,` → `et`

330. **23:13** (punct) 2.4 no comma between subject and verb
    **Apply:** `2Sam.23.13` la: `trīgintā,` → `trīgintā`

331. **23:15** (punct) 2.4 no comma before the (accusative and) infinitive
    **Apply:** `2Sam.23.15` la: `dīxitque,` → `dīxitque`

332. **23:16** (punct) 2.4 no comma between object and verb
    **Apply:** `2Sam.23.16` la: `aquam,` → `aquam`

333. **23:18** (punct) 2.4 detached apposition opened (its closing comma stands); colon before the tametsī clause (23:19) → ,
    **Apply:** `2Sam.23.18` la: `quoque` → `quoque,`
    **Apply:** `2Sam.23.18` la: `fuerit:` → `fuerit,`

334. **24:3** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before the contrast cēterum → ;
    **Apply:** `2Sam.24.3` la: `respondit,` → `respondit`
    **Apply:** `2Sam.24.3` la: `multiplicāret:` → `multiplicāret;`

335. **24:4** (punct) 2.4 no comma after Sed, none between the subject and profectī sunt; 2.2 verse-final colon into the -que clause → ;
    **Apply:** `2Sam.24.4` la: `Sed,` → `Sed`
    **Apply:** `2Sam.24.4` la: `exercitūs,` → `exercitūs`
    **Apply:** `2Sam.24.4` la: `recēnsendōs:` → `recēnsendōs;`

336. **24:8** (punct) 2.2 verse-final colon into the -que clause → ;
    **Apply:** `2Sam.24.8` la: `revertuntur:` → `revertuntur;`

337. **24:13** (punct) 2.4 participle phrase marked off both sides; 2.2 colon leading into nothing → ;
    **Apply:** `2Sam.24.13` la: `Gadus` → `Gadus,`
    **Apply:** `2Sam.24.13` la: `adficī:` → `adficī;`

338. **24:16** (punct) 2.2/2.4 colon after the cum clause → ,; no comma between subject and indirect object
    **Apply:** `2Sam.24.16` la: `intendisset:` → `intendisset,`
    **Apply:** `2Sam.24.16` la: `Jōva,` → `Jōva`

339. **24:19** (punct) 2.2/2.4 colon after the cum clause before the main clause (24:20) → ,
    **Apply:** `2Sam.24.19` la: `ascenderet:` → `ascenderet,`

340. **24:20** (punct) 2.4 no comma after a conjunction before an ablative absolute
    **Apply:** `2Sam.24.20` la: `et,` → `et`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

341. **1:6** (para) 2.7 new speaker (the young man answers)
    **Apply:** `2Sam.1.6` la: `\v 6` → `\p \v 6`

342. **2:21** (para) 2.7 new speaker (Abner after Asahel)
    **Apply:** `2Sam.2.21` la: `\v 21` → `\p \v 21`

343. **3:17** (para) 2.7 new scene (Abner and the elders); NRSVue breaks here
    **Apply:** `2Sam.3.17` la: `\v 17` → `\p \v 17`

344. **5:19** (para) 2.7 new speaker inside the verse (Jōva answers David)
    **Apply:** `2Sam.5.19` la: `trādēs?”` → `trādēs?” \p`

345. **5:20** (para) 2.7 change of speaker (David after Jōva) and the action turns
    **Apply:** `2Sam.5.20` la: `\v 20` → `\p \v 20`

346. **9:6** (para) 2.7 change of speaker inside the verse: \p before Cui ille
    **Apply:** `2Sam.9.6` la: `“Mephībōsethe.”` → `“Mephībōsethe.” \p`

347. **9:8** (para) 2.7 change of speaker (Mephibosheth) → \p
    **Apply:** `2Sam.9.8` la: `\v 8` → `\p \v 8`

348. **9:9** (para) 2.7 change of speaker (David to Siba); the NRSVue begins a paragraph here too
    **Apply:** `2Sam.9.9` la: `\v 9` → `\p \v 9`

349. **12:13** (para) 2.7 change of speaker inside the verse: \p before Et Nāthan
    **Apply:** `2Sam.12.13` la: `inquit.` → `inquit. \p`

350. **13:25** (para) 2.7 the king's direct reply to Absalom's reported request: change of speaker
    **Apply:** `2Sam.13.25` la: `\v 25` → `\p \v 25`

351. **14:5** (para) 2.7 new speaker (the king) and again inside the verse (the woman)
    **Apply:** `2Sam.14.5` la: `\v 5` → `\p \v 5`
    **Apply:** `2Sam.14.5` la: `habēs?”` → `habēs?” \p`

352. **14:12** (para) 2.7 new speaker inside the verse
    **Apply:** `2Sam.14.12` la: `loquī.”` → `loquī.” \p`

353. **14:18** (para) 2.7 new speaker inside the verse
    **Apply:** `2Sam.14.18` la: `rogābō.”` → `rogābō.” \p`

354. **15:21** (para) 2.7 change of speaker
    **Apply:** `2Sam.15.21` la: `\v 21` → `\p \v 21`

355. **16:9** (para) 2.7 new speaker (NRSVue 9)
    **Apply:** `2Sam.16.9` la: `\v 9` → `\p \v 9`

356. **16:10** (para) 2.7 change of speaker
    **Apply:** `2Sam.16.10` la: `\v 10` → `\p \v 10`

357. **18:14** (para) 2.7 change of speaker
    **Apply:** `2Sam.18.14` la: `\v 14` → `\p \v 14`

358. **18:32** (para) 2.7 change of speaker twice
    **Apply:** `2Sam.18.32` la: `\v 32` → `\p \v 32`
    **Apply:** `2Sam.18.32` la: `Absālōmus?”` → `Absālōmus?” \p`

359. **18:33** (para) 2.7 change of speaker; the king's lament a new turn (NRSVue breaks; Hebrew 19:1)
    **Apply:** `2Sam.18.33` la: `\v 33` → `\p \v 33`

360. **19:21** (para) 2.7 change of speaker (Shimei → Abishai)
    **Apply:** `2Sam.19.21` la: `\v 21` → `\p \v 21`

361. **19:29** (para) 2.7 change of speaker
    **Apply:** `2Sam.19.29` la: `\v 29` → `\p \v 29`

362. **19:30** (para) 2.7 change of speaker
    **Apply:** `2Sam.19.30` la: `\v 30` → `\p \v 30`

363. **19:34** (para) 2.7 change of speaker
    **Apply:** `2Sam.19.34` la: `\v 34` → `\p \v 34`

364. **19:38** (para) 2.7 change of speaker
    **Apply:** `2Sam.19.38` la: `\v 38` → `\p \v 38`

365. **20:4** (para) 2.7 new episode (Sheba's pursuit after the concubines); NRSVue breaks
    **Apply:** `2Sam.20.4` la: `\v 4` → `\p \v 4`

366. **20:17** (para) 2.7 change of speaker at each speech (a direct reply to reported speech too)
    **Apply:** `2Sam.20.17` la: `Jōābus.` → `Jōābus. \p`
    **Apply:** `2Sam.20.17` la: `ille.` → `ille. \p`
    **Apply:** `2Sam.20.17` la: `dīcam.”` → `dīcam.” \p`

367. **20:18** (para) 2.7 change of speaker
    **Apply:** `2Sam.20.18` la: `\v 18` → `\p \v 18`

## Edge cases, for Nathan

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-14: "Accept them")

**Claude's recommendation (2026-12-14): accept all 72.** Each was read in its verse.
- **Paragraphs** where the narrative turns to a new scene, mostly at the NRSVue's breaks (2:4, 3:2, 3:26, 5:13, 6:17, 11:2, 11:22, 13:37, 14:4, 14:25, 15:6 at Castellio's sentence start, 17:21, 17:27, 18:9, 19:8, 20:10, 20:23, 21:18, 23:11, 23:20). Also at each untagged change of speaker (18:3, 18:23, 18:30, 24:14). None splits a speech from its *inquit*.
- **A new sentence after *inquit*** where the first sentence is complete (9:7, 13:12, 14:8, 14:21, 15:27, 16:3, 18:28, 24:14), as in 1 Samuel.
- **Brackets → commas**, the convention since 1 Samuel 2:22 (3:6, 4:10, 5:2, 7:7, 7:11, 8:5, 10:8, 14:30, 19:28, 20:8, 21:16, 22:18). Kept at 19:36 and 23:5.
- **Questions**: 16:17 indirect after *quæsīvit*; 12:9 one question to the verse end; 6:20 *Ō quanta …!* as an exclamation.
- **19:2** *victōriā … conversā*: the sentence's verb is *adit* (19:3, Joab), so the nominative has no verb; an ablative absolute, a macron slip.
- The rest are commas and colons under the style rules (1:19, 3:18, 3:34–36, 16:1, 16:13, 18:12, 19:1, 19:3, 20:22, 21:3, 21:15, 21:22, 22:12, 22:16, 22:38, 23:4, 23:21, 24:5–6, 24:17, 24:22–23).

**Applied under the standing order (items 1–367)**, among them five slips: **12:10** *absutūrum* → *abfutūrum*. On leaf 368, 1738 prints *abfu-*, which phase 1 read as *absu-*. The printed text's fix is in `data/review/2sam-orig-fixes.md`, for Nathan. **19:23** *Semeī* (dative), **19:40** *Chamaamō*, **20:14** *Beriēnsibus*, **22:11** *cherubō* (as Ps 18:10).

**Checked and kept as Castellio's:** 4:5 *in cubile meridiabatur* and 23:30 *ā flūmine Gaa*, which 1573 prints too (MDZ search), 15:23 *silvam*, 17:13 *ēverriculābimus*, 14:10 *nē*, 15:7 *quattuor* (weighed without a note in phase 2). Every existing note was found accurate. The notes at 4:4 and others now stand before their punctuation. There is no Wikisource for 2 Samuel, so the readers sent odd words to Claude.

368. **1:19** (punct) 2.3 comma between two main clauses (the added line, then the Hebrew's) → ; (edge: . also possible)
    **Apply:** `2Sam.1.19` la: `est.\f*,` → `est.\f*;`

369. **2:4** (para,punct) 2.7 narrative paragraph at the new episode, as the NRSVue (edge); 2.4 no comma between subject and object (the two-word participle fused at the head)
    **Apply:** `2Sam.2.4` la: `Jūdæī,` → `Jūdæī`
    **Apply:** `2Sam.2.4` la: `ūnxērunt.` → `ūnxērunt. \p`

370. **3:2** (para,punct) EDGE para: NRSVue breaks at the list of sons (1738 runs on); 2.2 colon before connecting relative → . and capital; list items with inner commas → ;
    **Apply:** `2Sam.3.2` la: `\v 2` → `\p \v 2`
    **Apply:** `2Sam.3.2` la: `Hebrōne: quōrum` → `Hebrōne. Quōrum`
    **Apply:** `2Sam.3.2` la: `Jezrælēnsī:` → `Jezrælēnsī;`

371. **3:6** (punct) EDGE brackets round a relative clause → commas (convention)
    **Apply:** `2Sam.3.6` la: `Abnērem (quī` → `Abnērem, quī`
    **Apply:** `2Sam.3.6` la: `tuēbātur)` → `tuēbātur,`

372. **3:18** (punct) EDGE comma before the acc.+inf. → colon (it explains hoc); 4B no comma in tum … tum; no comma before the infinitive
    **Apply:** `2Sam.3.18` la: `Jōvam,` → `Jōvam:`
    **Apply:** `2Sam.3.18` la: `Palæstīnōrum,` → `Palæstīnōrum`
    **Apply:** `2Sam.3.18` la: `hostium,` → `hostium`

373. **3:26** (para,punct) EDGE para: NRSVue breaks (Joab's plot), 1738 not; 2.2 colon before connecting relative → . and capital
    **Apply:** `2Sam.3.26` la: `\v 26` → `\p \v 26`
    **Apply:** `2Sam.3.26` la: `mīsit: per` → `mīsit. Per`

374. **3:34** (punct) EDGE colon between contrasting clauses → ; (could be read as explanation)
    **Apply:** `2Sam.3.34` la: `fuērunt:` → `fuērunt;`

375. **3:35** (punct) EDGE verse-final colon → . with 36 Id quod as a new sentence (or , if id quod is taken as appositional)
    **Apply:** `2Sam.3.35` la: `gustāret:` → `gustāret.`

376. **3:36** (punct) EDGE capital Id (see 35); 2.2 verse-final colon before intellēxitque → ;
    **Apply:** `2Sam.3.36` la: `id` → `Id`
    **Apply:** `2Sam.3.36` la: `laudātum:` → `laudātum;`

377. **4:10** (punct) EDGE brackets round the participle aside → commas (convention)
    **Apply:** `2Sam.4.10` la: `mortem (lætum` → `mortem, lætum`
    **Apply:** `2Sam.4.10` la: `arbitrātus)` → `arbitrātus,`

378. **5:2** (punct) edge: brackets round the ablative absolute → commas; 2.2 colons between the reported items → ; and , (-que joins the last)
    **Apply:** `2Sam.5.2` la: `duce (etiam` → `duce, etiam`
    **Apply:** `2Sam.5.2` la: `Saūlō)` → `Saūlō,`
    **Apply:** `2Sam.5.2` la: `Isrāēlītæ:` → `Isrāēlītæ;`
    **Apply:** `2Sam.5.2` la: `dēstināsse:` → `dēstināsse,`

379. **5:13** (para,punct) edge: paragraph (NRSVue's break; the Latin turns to wives and sons); 4B no commas in the tum … tum pair; 2.2 colon before the connecting relative → . and capital; verse-final colon before the relative quōrum (5:14) → ,
    **Apply:** `2Sam.5.13` la: `\v 13` → `\p \v 13`
    **Apply:** `2Sam.5.13` la: `concubīnās,` → `concubīnās`
    **Apply:** `2Sam.5.13` la: `jūstās,` → `jūstās`
    **Apply:** `2Sam.5.13` la: `vēnit: ex` → `vēnit. Ex`
    **Apply:** `2Sam.5.13` la: `prōcreāvit:` → `prōcreāvit,`

380. **6:17** (para,punct) edge: paragraph (NRSVue's break, the scene turns to the sacrifices; 16 cannot break, Castellio's sentence runs from 15); 2.4 no comma before et joining two participles of one est (the comma before et prō salūte kept for the sense)
    **Apply:** `2Sam.6.17` la: `\v 17` → `\p \v 17`
    **Apply:** `2Sam.6.17` la: `arca,` → `arca`

381. **6:20** (punct) 2.2 colon before the connecting relative → . and capital; 2.4 no comma between subject and object; edge: ō quanta is an exclamation (2.1): ? → !, moved to the end since quī … vulgāverit is its dependent relative (Quī → quī)
    **Apply:** `2Sam.6.20` la: `convertit: cui` → `convertit. Cui`
    **Apply:** `2Sam.6.20` la: `fīlia,` → `fīlia`
    **Apply:** `2Sam.6.20` la: `gravitās? Quī` → `gravitās, quī`
    **Apply:** `2Sam.6.20` la: `nebulōnēs.”` → `nebulōnēs!”`

382. **7:7** (punct) edge: brackets round a relative clause → commas
    **Apply:** `2Sam.7.7` la: `Isrāēlītārum (cui` → `Isrāēlītārum, cui`
    **Apply:** `2Sam.7.7` la: `mandāverim)` → `mandāverim,`

383. **7:11** (punct) edge: brackets round inquiēs → commas (a parenthesis like inquit); 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.7.11` la: `tibi (inquiēs)` → `tibi, inquiēs,`
    **Apply:** `2Sam.7.11` la: `Jōva,` → `Jōva`

384. **8:5** (punct) edge: brackets round the relative clause → commas; 2.2 verse-final colon leads into nothing (8:6 subāctæque…) → ;
    **Apply:** `2Sam.8.5` la: `Damascēnōrum (quī` → `Damascēnōrum, quī`
    **Apply:** `2Sam.8.5` la: `vēnerant)` → `vēnerant,`
    **Apply:** `2Sam.8.5` la: `occīdit:` → `occīdit;`

385. **9:7** (para,punct) high: 2.7 change of speaker (David answers) → \p; edge: new sentence after inquit (the first sentence is complete; a comma may not stand before nam)
    **Apply:** `2Sam.9.7` la: `\v 7` → `\p \v 7`
    **Apply:** `2Sam.9.7` la: `inquit, “nam` → `inquit. “Nam`

386. **10:8** (punct) edge: brackets round the cum clause (the sentence needs no aside marks; Jōābus … intellegēns, 10:9) → commas; high: bare participle prōgressī not cut off; ruling 4B no commas in the et … et list
    **Apply:** `2Sam.10.8` la: `Jōābus (cum` → `Jōābus, cum`
    **Apply:** `2Sam.10.8` la: `prōgressī,` → `prōgressī`
    **Apply:** `2Sam.10.8` la: `Rohōbānī,` → `Rohōbānī`
    **Apply:** `2Sam.10.8` la: `Īstōbus,` → `Īstōbus`
    **Apply:** `2Sam.10.8` la: `Maacha,` → `Maacha`
    **Apply:** `2Sam.10.8` la: `agrīs)` → `agrīs,`

387. **11:2** (para) 2.7 new scene (David at Jerusalem, evening); NRSVue breaks here; 1738 none: edge
    **Apply:** `2Sam.11.2` la: `\v 2` → `\p \v 2`

388. **11:22** (para,punct) 2.7 new scene (the messenger at Jerusalem), NRSVue breaks here: edge; 2.4 participle phrase marked off
    **Apply:** `2Sam.11.22` la: `\v 22 Nūntius` → `\p \v 22 Nūntius,`

389. **12:9** (punct) flag after ?: the dum clause depends on offendistī, so the question runs to the verse end (? moved, comma before dum); edge: alternative is Dum with a capital
    **Apply:** `2Sam.12.9` la: `offendistī?` → `offendistī,`
    **Apply:** `2Sam.12.9` la: `dūxistī.` → `dūxistī?`

390. **13:12** (para,punct) 2.7 new speaker (Tamar); edge: new sentence after inquit (first sentence complete); 2.2 colon → ;
    **Apply:** `2Sam.13.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Sam.13.12` la: `inquit, “hoc` → `inquit. “Hoc`
    **Apply:** `2Sam.13.12` la: `est:` → `est;`

391. **13:37** (para) 2.7 edge: narrative paragraph at Absalom's flight, where the NRSVue breaks (37); 1738 none
    **Apply:** `2Sam.13.37` la: `dēplōrābat.` → `dēplōrābat. \p`

392. **14:4** (para) 2.7 edge: new scene (the woman before the king), NRSVue breaks here; 1738 none
    **Apply:** `2Sam.14.4` la: `\v 4` → `\p \v 4`

393. **14:8** (para,punct) 2.7 new speaker, NRSVue breaks here (high); edge: new sentence after inquit
    **Apply:** `2Sam.14.8` la: `\v 8` → `\p \v 8`
    **Apply:** `2Sam.14.8` la: `inquit, “ego` → `inquit. “Ego`

394. **14:21** (para,punct) 2.7 new speaker, NRSVue breaks here; 2.4 participle phrase marked off (high); edge: new sentence after inquit
    **Apply:** `2Sam.14.21` la: `\v 21` → `\p \v 21`
    **Apply:** `2Sam.14.21` la: `rēx` → `rēx,`
    **Apply:** `2Sam.14.21` la: `inquit, “ī` → `inquit. “Ī`

395. **14:25** (para,punct) 2.4 no comma inside ā … ad (high); edge: paragraph at the description of Absalom, NRSVue breaks here, 1738 none
    **Apply:** `2Sam.14.25` la: `\v 25` → `\p \v 25`
    **Apply:** `2Sam.14.25` la: `pedis,` → `pedis`

396. **14:30** (punct) 2.4 ablative absolute marked off (high); edge: brackets round the relative → commas
    **Apply:** `2Sam.14.30` la: `hordeum (quod` → `hordeum, quod`
    **Apply:** `2Sam.14.30` la: `habēbat)` → `habēbat,`
    **Apply:** `2Sam.14.30` la: `servī lacerātīs` → `servī, lacerātīs`

397. **15:6** (para) 2.7 NRSVue breaks at 7 (four years later); Castellio's sentence begins at Quā ratiōne, so the break goes there (edge)
    **Apply:** `2Sam.15.6` la: `faciēbat.` → `faciēbat. \p`

398. **15:27** (punct) new sentence after inquit, Attende complete (edge); 2.4 apposition marked off, as 15:36
    **Apply:** `2Sam.15.27` la: `inquit, “revertere` → `inquit. “Revertere`
    **Apply:** `2Sam.15.27` la: `vestrīs` → `vestrīs,`

399. **16:1** (punct) 2.4 no comma before -que/et joining objects of one verb (edge: a four-item list, Castellio's commas aid reading); 2.2 verse-final colon → ; (16:2 et)
    **Apply:** `2Sam.16.1` la: `pānēs,` → `pānēs`
    **Apply:** `2Sam.16.1` la: `passās,` → `passās`
    **Apply:** `2Sam.16.1` la: `palathās,` → `palathās`
    **Apply:** `2Sam.16.1` la: `ferēbant:` → `ferēbant;`

400. **16:3** (para,punct) 2.7 change of speaker twice (high); new sentence after inquit before enim (edge); 2.4 no comma before the accusative and infinitive
    **Apply:** `2Sam.16.3` la: `\v 3` → `\p \v 3`
    **Apply:** `2Sam.16.3` la: `rēx.` → `rēx. \p`
    **Apply:** `2Sam.16.3` la: `inquit, “spērat enim,` → `inquit. “Spērat enim`

401. **16:13** (punct) 2.4 no comma between two prepositional phrases of one verb; none before et/-que joining the gerunds (edge: Castellio's commas aid reading)
    **Apply:** `2Sam.16.13` la: `suīs,` → `suīs`
    **Apply:** `2Sam.16.13` la: `convīciandō,` → `convīciandō`
    **Apply:** `2Sam.16.13` la: `jaciendō,` → `jaciendō`

402. **16:17** (punct) flag after ?: indirect questions after quæsīvit lose ? (edge: the first is a rhetorical reproach; alternative keep ? and Cūrnam)
    **Apply:** `2Sam.16.17` la: `rependeret?` → `rependeret,`
    **Apply:** `2Sam.16.17` la: `esset?` → `esset.`

403. **17:21** (punct,para) 2.4 participle phrase marked off; colon → ; ; no comma before the acc.+inf. (high). Edge: \p, new scene (the messengers reach David), NRSVue breaks here, new sentence
    **Apply:** `2Sam.17.21` la: `\v 21` → `\p \v 21`
    **Apply:** `2Sam.17.21` la: `illī` → `illī,`
    **Apply:** `2Sam.17.21` la: `īvērunt: monuēruntque,` → `īvērunt; monuēruntque`

404. **17:27** (punct,para) 2.4 no comma before -que joining two datives (high). Edge: \p, new scene at Mahanaim, NRSVue breaks here, new sentence
    **Apply:** `2Sam.17.27` la: `\v 27` → `\p \v 27`
    **Apply:** `2Sam.17.27` la: `autem,` → `autem`

405. **18:3** (punct,para) 2.2 colon before nam → ; (high). Edge: \p, the soldiers' direct reply to David's reported speech (change of speaker); NRSVue keeps 18:1–5 one paragraph
    **Apply:** `2Sam.18.3` la: `\v 3` → `\p \v 3`
    **Apply:** `2Sam.18.3` la: `interierit:` → `interierit;`

406. **18:9** (punct,para) 2.4 ablative absolute opened after ille (high). Edge: \p, new scene (Absalom in the oak), NRSVue breaks here, new sentence
    **Apply:** `2Sam.18.9` la: `\v 9` → `\p \v 9`
    **Apply:** `2Sam.18.9` la: `ille` → `ille,`

407. **18:12** (punct,para) 2.7 change of speaker (high). Edge: verse-final colon → ; before 18:13 nēdum (it leads into nothing; nēdum continues the refusal)
    **Apply:** `2Sam.18.12` la: `\v 12` → `\p \v 12`
    **Apply:** `2Sam.18.12` la: `cavērētis:` → `cavērētis;`

408. **18:23** (para) edge: 2.7 change of speaker at each untagged speech (Ahimaaz, then Joab); three one-line paragraphs in a row, Nathan to see
    **Apply:** `2Sam.18.23` la: `\v 23` → `\p \v 23`
    **Apply:** `2Sam.18.23` la: `curram?”` → `curram?” \p`

409. **18:28** (punct,para) 2.7 change of speaker; 2.4 participle phrases marked off as one (high). Edge: Salvē, → Salvē. (the greeting a sentence of its own, the Hebrew's shalom before the bow)
    **Apply:** `2Sam.18.28` la: `\v 28` → `\p \v 28`
    **Apply:** `2Sam.18.28` la: `Achīmaas` → `Achīmaas,`
    **Apply:** `2Sam.18.28` la: `adloquēns,` → `adloquēns`
    **Apply:** `2Sam.18.28` la: `“Salvē, grātēs` → `“Salvē. Grātēs`

410. **18:30** (punct,para) 2.7 change of speaker (high); 2.2 colon before the main clause (18:31 ecce aderat) → , (high). Edge: inline \p before Cumque, so the paragraph introducing Chusis starts with his sentence (NRSVue breaks at 18:31)
    **Apply:** `2Sam.18.30` la: `\v 30` → `\p \v 30`
    **Apply:** `2Sam.18.30` la: `istīc.”` → `istīc.” \p`
    **Apply:** `2Sam.18.30` la: `cōnstitisset:` → `cōnstitisset,`

411. **19:1** (punct) 2.4 no comma before the acc.+inf. (edge: it explains *Quod*) nor before -que joining infinitives; 2.2 verse-final colon → comma, the ubi-clause closes and the sentence runs on
    **Apply:** `2Sam.19.1` la: `est,` → `est`
    **Apply:** `2Sam.19.1` la: `plōrāre,` → `plōrāre`
    **Apply:** `2Sam.19.1` la: `lūgēre:` → `lūgēre,`

412. **19:2** (slip,punct) S (edge, macron): the sentence's main verb is *adit* (19:3, subject Joab), so *victōriā … conversā* is an ablative absolute (phase 2 flagged the homograph); no comma before the bracket (closed after it, 19:3); brackets kept (whole clause with nested commas)
    **Apply:** `2Sam.19.2` la: `victōria` → `victōriā`
    **Apply:** `2Sam.19.2` la: `conversa,` → `conversā`

413. **19:3** (punct) 2.4 the ablative absolute of 19:2 closed by a comma after the bracket (goes with 19:2)
    **Apply:** `2Sam.19.3` la: `pudet)` → `pudet),`

414. **19:8** (para,punct) 2.2 colon before the connecting relative → . *Quod*; para (edge): the king's going out stays with Joab's speech, the break moves to *Cēterum* where the NRSVue begins its new section (Israel's debate)
    **Apply:** `2Sam.19.8` la: `\p \v 8` → `\v 8`
    **Apply:** `2Sam.19.8` la: `sēdit: quod` → `sēdit. Quod`
    **Apply:** `2Sam.19.8` la: `rēgis.` → `rēgis. \p`

415. **19:28** (punct) flag: brackets round a relative → commas (edge); 2.2 colon → ;; 2.4 comma before the relative *quod*, vocative *rēx* marked off (edge: *rēx* read as vocative)
    **Apply:** `2Sam.19.28` la: `mē (cujus` → `mē, cujus`
    **Apply:** `2Sam.19.28` la: `commeruerat)` → `commeruerat,`
    **Apply:** `2Sam.19.28` la: `habuerīs:` → `habuerīs;`
    **Apply:** `2Sam.19.28` la: `habeō` → `habeō,`
    **Apply:** `2Sam.19.28` la: `tē rēx` → `tē, rēx,`

416. **19:36** (punct) flag: brackets kept (they hold a whole question); comma moved from before the bracket to after it, the sentence resumed by *liceat, inquam* (edge)
    **Apply:** `2Sam.19.36` la: `prōgressō,` → `prōgressō`
    **Apply:** `2Sam.19.36` la: `beneficiō?)` → `beneficiō?),`

417. **20:8** (punct) 2.2 colon closing the ubi-clause → comma (high); flag: brackets round a relative the sentence needs → commas (edge)
    **Apply:** `2Sam.20.8` la: `pervēnērunt:` → `pervēnērunt,`
    **Apply:** `2Sam.20.8` la: `(quō` → `quō`
    **Apply:** `2Sam.20.8` la: `amictus)` → `amictus,`

418. **20:10** (punct,para) 2.2 colon before the connecting relative → . *Quō* (high); para (edge): the NRSVue starts the pursuit here; 1738's ¶ at 20:13 kept
    **Apply:** `2Sam.20.10` la: `ferit: quō` → `ferit. Quō`
    **Apply:** `2Sam.20.10` la: `est.` → `est. \p`

419. **20:22** (punct) 2.2 colon → ;, participle phrase marked off (high); final colon → . to let the officials' list (20:23) begin a paragraph (edge, with 20:23)
    **Apply:** `2Sam.20.22` la: `canit:` → `canit;`
    **Apply:** `2Sam.20.22` la: `mīlitēs` → `mīlitēs,`
    **Apply:** `2Sam.20.22` la: `redit:` → `redit.`

420. **20:23** (para,punct) para (edge): the NRSVue sets the officials apart; capital after 20:22's stop; 2.3 the list's items, with commas of their own, separated by ; (colons led into nothing)
    **Apply:** `2Sam.20.23` la: `\v 23 fuitque` → `\p \v 23 Fuitque`
    **Apply:** `2Sam.20.23` la: `præfectus,` → `præfectus;`
    **Apply:** `2Sam.20.23` la: `Phelethæīs:` → `Phelethæīs;`

421. **21:3** (punct) 2.4 no comma before aut joining two infinitive questions that share *vellent* (edge: two interrogatives)
    **Apply:** `2Sam.21.3` la: `fierī,` → `fierī`

422. **21:15** (punct) 2.1 the connecting relative begins a new sentence whose main verb is *succurrit* (21:17) (edge)
    **Apply:** `2Sam.21.15` la: `Isrāēlītīs, cum` → `Isrāēlītīs. Cum`

423. **21:16** (punct) brackets round a relative clause → commas (edge, per convention); 2.2 verse-final colon: the cum clause runs into *succurrit* (21:17) → comma (high)
    **Apply:** `2Sam.21.16` la: `gigantum (cujus` → `gigantum, cujus`
    **Apply:** `2Sam.21.16` la: `pendēbat)` → `pendēbat,`
    **Apply:** `2Sam.21.16` la: `cōnārētur:` → `cōnārētur,`

424. **21:18** (para) 2.7 new episode (a new battle; *Posteā*); NRSVue breaks here; 1738 does not (edge)
    **Apply:** `2Sam.21.18` la: `\v 18` → `\p \v 18`

425. **21:22** (punct) 2.4 participle phrase marked off on both sides, no lone comma between subject and verb (edge: *prōgnātī* could be read as attributive, then no comma at all)
    **Apply:** `2Sam.21.22` la: `hī` → `hī,`

426. **22:12** (punct) ruling 4B: no comma in a short et … et pair (edge: members are phrases)
    **Apply:** `2Sam.22.12` la: `nigrōre,` → `nigrōre`

427. **22:16** (punct) 2.4 no comma before -que joining ablatives of one construction (edge: line-end mark in poetry)
    **Apply:** `2Sam.22.16` la: `impetū,` → `impetū`

428. **22:18** (punct) brackets round a relative clause → commas (edge, per convention)
    **Apply:** `2Sam.22.18` la: `inimīcīs (quī` → `inimīcīs, quī`
    **Apply:** `2Sam.22.18` la: `valēbant)` → `valēbant,`

429. **22:38** (punct) 2.4 no comma after *nec* before the nested *nisi* ablative absolute; closing comma dropped as it is fused with *regrediar* (edge)
    **Apply:** `2Sam.22.38` la: `nec,` → `nec`
    **Apply:** `2Sam.22.38` la: `illīs,` → `illīs`

430. **23:4** (punct) 2.4 the quālēs clause closed by a comma before its main clause sīc (23:5); colon → , (poetry line kept)
    **Apply:** `2Sam.23.4` la: `stirpēs:` → `stirpēs,`

431. **23:11** (para) 2.7 new hero (Shammah); the NRSVue breaks here
    **Apply:** `2Sam.23.11` la: `\v 11` → `\p \v 11`

432. **23:20** (para,punct) 2.7 new hero (Benaiah), the NRSVue breaks here (edge); 2.4 apposition opened, no comma before et joining two attributes, none after et before the participle phrase
    **Apply:** `2Sam.23.20` la: `\v 20` → `\p \v 20`
    **Apply:** `2Sam.23.20` la: `etiam` → `etiam,`
    **Apply:** `2Sam.23.20` la: `fortissimī,` → `fortissimī`
    **Apply:** `2Sam.23.20` la: `et,` → `et`

433. **23:21** (punct) 2.2 colon into a connecting relative (narrative goes on) → ;
    **Apply:** `2Sam.23.21` la: `hominem:` → `hominem;`

434. **24:5** (punct) 4B no commas in the short ad … et in … et in list (with 24:6)
    **Apply:** `2Sam.24.5` la: `Jazēr,` → `Jazēr`

435. **24:6** (punct) 4B list commas off (edge, with 24:5); 2.2 colon leading into nothing → ; (high)
    **Apply:** `2Sam.24.6` la: `Galaadītidem,` → `Galaadītidem`
    **Apply:** `2Sam.24.6` la: `Daniaan:` → `Daniaan;`

436. **24:14** (para,punct) 2.7 David replies to Gad's reported offer: change of speaker (high); new sentence after inquit, the first sentence complete (edge); colon before nēve → ; (high)
    **Apply:** `2Sam.24.14` la: `\v 14` → `\p \v 14`
    **Apply:** `2Sam.24.14` la: `inquit, “incidāmus` → `inquit. “Incidāmus`
    **Apply:** `2Sam.24.14` la: `est:` → `est;`

437. **24:17** (punct) 2.4 no comma between subject and object (high); colon before the question → . and capital (edge; ; possible)
    **Apply:** `2Sam.24.17` la: `Dāvīd,` → `Dāvīd`
    **Apply:** `2Sam.24.17` la: `sum: hæ` → `sum. Hæ`

438. **24:22** (punct) 2.2 verse-final colon; the connecting relative of 24:23 begins a sentence (a comma would draw it into Araunah's reported offer)
    **Apply:** `2Sam.24.22` la: `lignīs:` → `lignīs.`

439. **24:23** (punct) 2.5 capital, with 24:22
    **Apply:** `2Sam.24.23` la: `quæ` → `Quæ`
