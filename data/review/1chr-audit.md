# 1Chr: the final audit's changes

Built by `python -m pipeline audit 1Chr --proposals` from the readers' verses (`data/review/audit/1Chr/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **11:43** (slip,punct) S: -ēnsis lacks its macron (every other gentilic in the list has -ēnsis); list pattern X, Y fīlius,
    **Apply:** `1Chr.11.43` la: `Hānān` → `Hānān,`
    **Apply:** `1Chr.11.43` la: `Mathaniensis,` → `Mathaniēnsis,`

2. **17:25** (slip,punct) S: causā → causa, the nominative (1738 leaf 479 col 0 line 30 quæ caussa fuit; 2 Sam 7:27 quæ causa fuit); 2.4 no comma before the accusative and infinitive; colon → ; (as 2 Sam 7:27)
    **Apply:** `1Chr.17.25` la: `tū mihi,` → `tū,`
    **Apply:** `1Chr.17.25` la: `indicāstī,` → `indicāstī`
    **Apply:** `1Chr.17.25` la: `īnstrūctūrum:` → `īnstrūctūrum;`
    **Apply:** `1Chr.17.25` la: `causā` → `causa`

3. **18:10** (slip,punct) S (note): idem → īdem, masculine (2 Sam 8:10's note īdem Adōrāmus); 2.4 no comma before atque in A, B atque C; colon → , (18:11 is a relative quæ); bracket kept (a whole clause with nam, as 2 Sam 8:10)
    **Apply:** `1Chr.18.10` la: `idem` → `īdem`
    **Apply:** `1Chr.18.10` la: `argentea,` → `argentea`
    **Apply:** `1Chr.18.10` la: `ærea:` → `ærea,`

4. **24:19** (slip) S: ablative hōc (with ōrdine) needs its macron, as hōc modō/tempore throughout; printed Hoc (leaf 484 col 1 line 93)
    **Apply:** `1Chr.24.19` la: `Hoc` → `Hōc`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

5. **2:24** (note) note before the closing punctuation, at its word
    **Apply:** `1Chr.2.24` la: `est.\f` → `est\f`
    **Apply:** `1Chr.2.24` la: `Vulgāta.\f*` → `Vulgāta.\f*.`

6. **3:10** (note) note before the closing punctuation, at its word
    **Apply:** `1Chr.3.10` la: `Ābīam.\f` → `Ābīam\f`
    **Apply:** `1Chr.3.10` la: `14:31–15:8).\f*` → `14:31–15:8).\f*.`

7. **3:15** (punct,note) 2.4 no comma between verb and complement; 2.2 colons between list items → commas; note before the closing punctuation
    **Apply:** `1Chr.3.15` la: `fuēre,` → `fuēre`
    **Apply:** `1Chr.3.15` la: `Jōhannēs:` → `Jōhannēs,`
    **Apply:** `1Chr.3.15` la: `Jōācimus:` → `Jōācimus,`
    **Apply:** `1Chr.3.15` la: `Sedecīās:` → `Sedecīās,`
    **Apply:** `1Chr.3.15` la: `Sellumus.\f` → `Sellumus\f`
    **Apply:** `1Chr.3.15` la: `22:11).\f*` → `22:11).\f*.`

8. **4:13** (note) note before the closing punctuation, at its word
    **Apply:** `1Chr.4.13` la: `Hathathus.\f` → `Hathathus\f`
    **Apply:** `1Chr.4.13` la: `est.\f*` → `est.\f*.`

9. **6:22** (note) note before the closing full stop, at its word; note accurate
    **Apply:** `1Chr.6.22` la: `Ammīnādābus.\f` → `Ammīnādābus\f`
    **Apply:** `1Chr.6.22` la: `6:21).\f*` → `6:21).\f*.`

10. **8:33** (note) both notes before the closing full stop, at their words; both accurate
    **Apply:** `1Chr.8.33` la: `Cīm.\f` → `Cīm\f`
    **Apply:** `1Chr.8.33` la: `sunt.\f*` → `sunt.\f*.`
    **Apply:** `1Chr.8.33` la: `Esbaalem.\f` → `Esbaalem\f`
    **Apply:** `1Chr.8.33` la: `2:8).\f*` → `2:8).\f*.`

11. **8:34** (note) note before the closing full stop, at its word; accurate
    **Apply:** `1Chr.8.34` la: `Merībbaal.\f` → `Merībbaal\f`
    **Apply:** `1Chr.8.34` la: `9:6).\f*` → `9:6).\f*.`

12. **9:2** (note,punct) note before the closing full stop; 2.4 no serial comma before et; note accurate (Neh 11:3–19 parallels 9:2–17)
    **Apply:** `1Chr.9.2` la: `Lēvītæ,` → `Lēvītæ`
    **Apply:** `1Chr.9.2` la: `Nathīnæī.\f` → `Nathīnæī\f`
    **Apply:** `1Chr.9.2` la: `Hebraicē.\f*` → `Hebraicē.\f*.`

13. **11:40** (note) note before the verse's closing punctuation
    **Apply:** `1Chr.11.40` la: `Jethrius,\f` → `Jethrius\f`
    **Apply:** `1Chr.11.40` la: `omittit.\f*` → `omittit.\f*,`

14. **20:5** (note) note before the comma, not after it
    **Apply:** `1Chr.20.5` la: `Gethæum,\f` → `Gethæum\f`
    **Apply:** `1Chr.20.5` la: `vincit.\f*` → `vincit.\f*,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

15. **1:16** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.1.16` la: `Samarem,` → `Samarem`

16. **1:19** (punct) 2.2/2.3 colon between list items with their own commas → ;
    **Apply:** `1Chr.1.19` la: `est:` → `est;`

17. **1:23** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.1.23` la: `Hevilam,` → `Hevilam`

18. **1:28** (punct) 2.4 no comma between subject and complement (as 1:5–9, 2:1)
    **Apply:** `1Chr.1.28` la: `fīliī,` → `fīliī`

19. **1:32** (punct) 2.4 no comma between subject and its apposed names (as 1:5–9); same for Jocsānis fīliī
    **Apply:** `1Chr.1.32` la: `fīliī, Zamrān,` → `fīliī Zamrān,`
    **Apply:** `1Chr.1.32` la: `fīliī, Saba` → `fīliī Saba`

20. **1:36** (punct) 2.1 verse-final comma, 1:37 begins a new sentence with a capital → .
    **Apply:** `1Chr.1.36` la: `Amālēcus,` → `Amālēcus.`

21. **1:39** (punct) 2.4 no comma before et joining objects of one verb; verse-final comma before the new sentence of 1:40 → .
    **Apply:** `1Chr.1.39` la: `Hōmāmum,` → `Hōmāmum`
    **Apply:** `1Chr.1.39` la: `Thamnam,` → `Thamnam.`

22. **1:41** (punct) 2.2 colon leading into nothing → . (the list's pattern, 1:9, 1:18)
    **Apply:** `1Chr.1.41` la: `Dīsōn:` → `Dīsōn.`

23. **1:44** (punct) 2.1 verse-final comma, 1:45 begins a new sentence → .
    **Apply:** `1Chr.1.44` la: `Bosrēnsis,` → `Bosrēnsis.`

24. **1:50** (punct) 2.2 colon before a relative clause → comma
    **Apply:** `1Chr.1.50` la: `Hadadus:` → `Hadadus,`

25. **2:16** (punct) 2.3 two main clauses with commas of their own → ;
    **Apply:** `1Chr.2.16` la: `Abīgail,` → `Abīgail;`

26. **2:20** (punct) list pattern: each generation its own sentence (2:10–12, 2:36–41)
    **Apply:** `1Chr.2.20` la: `Ūrim,` → `Ūrim.`

27. **2:30** (punct) 2.2 colon before a relative clause → comma
    **Apply:** `1Chr.2.30` la: `Apphaimus:` → `Apphaimus,`

28. **2:34** (punct) 2.4 cum clause marked off on both sides (Is, … ,); verse-final colon, the sentence runs on into 2:35 → comma
    **Apply:** `1Chr.2.34` la: `Is` → `Is,`
    **Apply:** `1Chr.2.34` la: `Jeraām:` → `Jeraām,`

29. **2:42** (punct) 2.4 no comma between verb and complement; verse-final comma, 2:43 begins a new sentence → .
    **Apply:** `1Chr.2.42` la: `fuēre,` → `fuēre`
    **Apply:** `1Chr.2.42` la: `Hebrōnis,` → `Hebrōnis.`

30. **2:53** (punct) 2.4 no comma between verb and complement
    **Apply:** `1Chr.2.53` la: `fuēre,` → `fuēre`

31. **3:1** (punct) 2.4 no comma between verb and complement; no comma before ex …, as Secundus Daniēl ex Abīgaile (the list's pattern)
    **Apply:** `1Chr.3.1` la: `fuēre,` → `fuēre`
    **Apply:** `1Chr.3.1` la: `Amnōn,` → `Amnōn`

32. **3:3** (punct) list pattern as 3:1 Secundus Daniēl ex Abīgaile: no comma before ex …
    **Apply:** `1Chr.3.3` la: `Saphatīās,` → `Saphatīās`
    **Apply:** `1Chr.3.3` la: `Jethraāmus,` → `Jethraāmus`

33. **3:5** (punct) 2.2 colon leading into nothing (an elliptical clause) → ;
    **Apply:** `1Chr.3.5` la: `Solomōnem:` → `Solomōnem;`

34. **3:16** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Chr.3.16` la: `24:6–15).\f*:` → `24:6–15).\f*;`

35. **3:18** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.3.18` la: `Hōsāma,` → `Hōsāma`

36. **3:20** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.3.20` la: `Hasadīās,` → `Hasadīās`

37. **3:21** (punct) 2.2 colon leading into nothing → ;; colon before a relative clause → comma
    **Apply:** `1Chr.3.21` la: `Ēsāiās:` → `Ēsāiās;`
    **Apply:** `1Chr.3.21` la: `Raphaiās:` → `Raphaiās,`

38. **3:22** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.3.22` la: `Naarīās,` → `Naarīās`

39. **3:23** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.3.23` la: `Ezechīās,` → `Ezechīās`

40. **3:24** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.3.24` la: `Dalaiās,` → `Dalaiās`

41. **4:3** (punct) 2.2 colon before a relative clause → comma
    **Apply:** `1Chr.4.3` la: `Jedebās:` → `Jedebās,`

42. **4:8** (punct) 2.4 no serial comma before et
    **Apply:** `1Chr.4.8` la: `Sōbēbam,` → `Sōbēbam`

43. **4:9** (punct) 2.4 no comma before an accusative and infinitive
    **Apply:** `1Chr.4.9` la: `dīxisset,` → `dīxisset`

44. **4:10** (punct) 2.2 colon leading into nothing, new subject and action → .
    **Apply:** `1Chr.4.10` la: `sineret: ea` → `sineret. Ea`

45. **4:14** (punct) 2.2 colon before nam → ;
    **Apply:** `1Chr.4.14` la: `fabrōrum:` → `fabrōrum;`

46. **4:15** (punct) a new generation, its own sentence (the list's pattern, 4:2 Jahathus Ahūmaim)
    **Apply:** `1Chr.4.15` la: `Naamum,` → `Naamum.`

47. **4:19** (punct) verse-final comma; 4:20 begins a new clause with its own list (Simōnis …), the list's pattern → .
    **Apply:** `1Chr.4.19` la: `Maachātīta,` → `Maachātīta.`

48. **4:27** (punct) 2.4 no comma before et joining two objects of one verb
    **Apply:** `1Chr.4.27` la: `sēdecim,` → `sēdecim`

49. **4:40** (punct) 2.4 no comma before -que/et joining objects of one verb; colon inside the cum clause removed; the cum clause closed by a comma after the aside
    **Apply:** `1Chr.4.40` la: `bonum,` → `bonum`
    **Apply:** `1Chr.4.40` la: `spatiōsam,` → `spatiōsam`
    **Apply:** `1Chr.4.40` la: `fruentem:` → `fruentem`
    **Apply:** `1Chr.4.40` la: `habitāta)` → `habitāta),`

50. **5:1** (punct) 2.2 colon before nam (5:2) → ;
    **Apply:** `1Chr.5.1` la: `cēnsērētur:` → `cēnsērētur;`

51. **5:3** (punct) 2.4 naming apposition (as 5:1 Rūbēnis Isrāēlis prīmōgenitī) without the comma before the verb
    **Apply:** `1Chr.5.3` la: `prīmōgenitī,` → `prīmōgenitī`

52. **5:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Chr.5.4` la: `Samaiās:` → `Samaiās;`

53. **5:9** (punct) 2.2 colon before enim → ;
    **Apply:** `1Chr.5.9` la: `sōlitūdinis:` → `sōlitūdinis;`

54. **5:14** (punct) verse-final colon before the relative clause of 5:15 (quōrum …) → comma
    **Apply:** `1Chr.5.14` la: `trinepōte:` → `trinepōte,`

55. **5:16** (punct) 2.4 no comma before -que/et joining objects of one verb
    **Apply:** `1Chr.5.16` la: `Bāsānam,` → `Bāsānam`
    **Apply:** `1Chr.5.16` la: `colōniās,` → `colōniās`

56. **5:17** (punct) 2.4 no comma before et joining two genitives
    **Apply:** `1Chr.5.17` la: `Jūdææ,` → `Jūdææ`

57. **5:18** (punct) ruling 4B: short et … et list, no comma
    **Apply:** `1Chr.5.18` la: `Gadītārum,` → `Gadītārum`

58. **5:19** (punct) ruling 4B: et … et list of single words, no commas; 2.2 verse-final colon leading into nothing (dēque … obtinuērunt, 5:20) → ;
    **Apply:** `1Chr.5.19` la: `Jetūræōs,` → `Jetūræōs`
    **Apply:** `1Chr.5.19` la: `Nāphīēnsēs,` → `Nāphīēnsēs`
    **Apply:** `1Chr.5.19` la: `habēbant:` → `habēbant;`

59. **5:23** (punct) ruling 4B: et … et list, no commas
    **Apply:** `1Chr.5.23` la: `Baalhermōnem,` → `Baalhermōnem`
    **Apply:** `1Chr.5.23` la: `Sanīr,` → `Sanīr`

60. **5:26** (punct) 2.4 no comma before et joining objects; none between object and verb; no serial comma before et
    **Apply:** `1Chr.5.26` la: `Assyriæ,` → `Assyriæ`
    **Apply:** `1Chr.5.26` la: `Manassēnsem,` → `Manassēnsem`
    **Apply:** `1Chr.5.26` la: `Hāram,` → `Hāram`

61. **6:3** (punct) 2.4 no comma between the elliptical 'Amrāmī [fīliī]' and its names, as 6:2 'Cahathī Amrāmus'
    **Apply:** `1Chr.6.3` la: `Amrāmī,` → `Amrāmī`

62. **6:10** (punct) 2.4 relative clause marked off after its antecedent eum
    **Apply:** `1Chr.6.10` la: `eum` → `eum,`

63. **6:19** (punct) 2.4 no comma after 'Merāris [fīliī]', as 6:18 'Cahathī Amrāmus'
    **Apply:** `1Chr.6.19` la: `Merāris,` → `Merāris`

64. **6:29** (punct) 2.2 colons leading into nothing in a list of clauses → ;
    **Apply:** `1Chr.6.29` la: `Moholis:` → `Moholis;`
    **Apply:** `1Chr.6.29` la: `Lebnis:` → `Lebnis;`
    **Apply:** `1Chr.6.29` la: `Semeis:` → `Semeis;`
    **Apply:** `1Chr.6.29` la: `Oza:` → `Oza;`

65. **6:30** (punct) 2.2 colons in the list of clauses → ;
    **Apply:** `1Chr.6.30` la: `Sammaa:` → `Sammaa;`
    **Apply:** `1Chr.6.30` la: `Haggīās:` → `Haggīās;`

66. **6:32** (punct) 2.4 comma closes the dōnec clause before the participle phrase 'suum mūnus … obeuntēs'
    **Apply:** `1Chr.6.32` la: `Hierosolymīs` → `Hierosolymīs,`

67. **6:33** (punct) 2.4 relative clause marked off after 'sunt' (as 'sunt, quī' in earlier audits)
    **Apply:** `1Chr.6.33` la: `igitur` → `igitur,`

68. **6:34** (punct) 2.2 colon leading into nothing (the genealogy runs on) → ; between groups with commas of their own
    **Apply:** `1Chr.6.34` la: `trinepōs:` → `trinepōs;`

69. **6:36** (punct) 2.2 colon → ; between groups of the chain
    **Apply:** `1Chr.6.36` la: `trinepōtis:` → `trinepōtis;`

70. **6:37** (punct) full stop inside the sentence: 6:38 'Isaāris fīliī …' continues the genitive chain from Cōræ → ;
    **Apply:** `1Chr.6.37` la: `trinepōtis.` → `trinepōtis;`

71. **6:39** (punct) 2.4 relative clause closed by a comma
    **Apply:** `1Chr.6.39` la: `adstābat` → `adstābat,`

72. **6:49** (punct) 2.4 no comma before et joining two phrases with one verb
    **Apply:** `1Chr.6.49` la: `victimāriam,` → `victimāriam`

73. **6:56** (punct) 2.4 no comma before -que joining two subjects, none between subject and verb
    **Apply:** `1Chr.6.56` la: `ager,` → `ager`
    **Apply:** `1Chr.6.56` la: `pāgī,` → `pāgī`

74. **6:60** (punct) list pattern: no comma after 'Ex tribū …' (as 6:72, 74, 76); 2.2 colon before relative quōrum → , (as 2:30); no comma between complement and 'prō …'; note accurate (counts checked)
    **Apply:** `1Chr.6.60` la: `Benjamītārum,` → `Benjamītārum`
    **Apply:** `1Chr.6.60` la: `pōmœriīs:` → `pōmœriīs,`
    **Apply:** `1Chr.6.60` la: `tredecim,\f` → `tredecim\f`

75. **6:62** (punct) ruling 4B: no commas in a short et … et list
    **Apply:** `1Chr.6.62` la: `Issāchariānā,` → `Issāchariānā`
    **Apply:** `1Chr.6.62` la: `Āsēriānā,` → `Āsēriānā`
    **Apply:** `1Chr.6.62` la: `Nephthālēnsī,` → `Nephthālēnsī`

76. **6:63** (punct) ruling 4B; no comma before the complement
    **Apply:** `1Chr.6.63` la: `Rūbēnēnsī,` → `Rūbēnēnsī`
    **Apply:** `1Chr.6.63` la: `Gadēnsī,` → `Gadēnsī`
    **Apply:** `1Chr.6.63` la: `Zabulōniā,` → `Zabulōniā`

77. **6:65** (punct) ruling 4B
    **Apply:** `1Chr.6.65` la: `Jūdæ,` → `Jūdæ`
    **Apply:** `1Chr.6.65` la: `Simeōniōrum,` → `Simeōniōrum`

78. **6:79** (punct) list pattern: comma before 'cum suīs quodque pōmœriīs' as 6:69, 73, 75
    **Apply:** `1Chr.6.79` la: `Mēphāatham` → `Mēphāatham,`

79. **6:80** (punct) list pattern: no comma after 'Ex tribū …'; full stop inside the list (6:81 continues it) → comma
    **Apply:** `1Chr.6.80` la: `Gadēnsī,` → `Gadēnsī`
    **Apply:** `1Chr.6.80` la: `Mahanaimum.` → `Mahanaimum,`

80. **7:3** (punct) 2.3 ; between list items with commas of their own; verse-final colon leads into nothing (7:4 goes on with et) → ;
    **Apply:** `1Chr.7.3` la: `Jezrahia,` → `Jezrahia;`
    **Apply:** `1Chr.7.3` la: `prīncipēs:` → `prīncipēs;`

81. **7:4** (punct) 2.2 colon before nam → ;
    **Apply:** `1Chr.7.4` la: `mīllia:` → `mīllia;`

82. **7:8** (punct) 2.4 no comma after the elliptical 'Bechris fīliī' (as 7:7 'Belæ fīliī Ezbōn')
    **Apply:** `1Chr.7.8` la: `fīliī,` → `fīliī`

83. **7:10** (punct) 2.4 no comma after 'Jedīaēlis fīliī'; 2.2/2.3 colon between list items → ;
    **Apply:** `1Chr.7.10` la: `fīliī, Balān:` → `fīliī Balān;`

84. **7:12** (punct) 2.4 no comma in the elliptical 'Ahēris autem [fīlius] Husimus'
    **Apply:** `1Chr.7.12` la: `autem,` → `autem`

85. **7:15** (punct) 2.2 colon joining clauses, not announcing → ;
    **Apply:** `1Chr.7.15` la: `Maacham:` → `Maacham;`

86. **7:16** (punct) 2.4 detached apposition marked off
    **Apply:** `1Chr.7.16` la: `Maacha` → `Maacha,`
    **Apply:** `1Chr.7.16` la: `uxor` → `uxor,`

87. **7:17** (punct) 2.4 no comma in the elliptical 'Ūlāmī porrō [fīlius] Bedān'
    **Apply:** `1Chr.7.17` la: `porrō,` → `porrō`

88. **7:22** (punct) 2.2 verse-final colon where the sentence goes on (7:23 congressus … sustulit) → , closing the cum clause
    **Apply:** `1Chr.7.22` la: `frātrēs:` → `frātrēs,`

89. **7:23** (punct) 2.2/2.3 colon before the dependent quoniam clause → ,
    **Apply:** `1Chr.7.23` la: `appellāvit:` → `appellāvit,`

90. **7:29** (punct) 2.4 no comma before et in a series (no serial comma)
    **Apply:** `1Chr.7.29` la: `Mageddō,` → `Mageddō`

91. **7:35** (punct) 2.4 detached apposition marked off; 2.3 ; between list members with commas of their own (7:36 begins Sōpha's sons)
    **Apply:** `1Chr.7.35` la: `autem` → `autem,`
    **Apply:** `1Chr.7.35` la: `ejus` → `ejus,`
    **Apply:** `1Chr.7.35` la: `Āmālem,` → `Āmālem;`

92. **8:7** (punct) 2.4 relative clause marked off after its antecedent is (as 6:10 'eum, quī')
    **Apply:** `1Chr.8.7` la: `is` → `is,`

93. **8:12** (punct) 2.4 no comma between verb and complement (as 8:3 'fuērunt Addār')
    **Apply:** `1Chr.8.12` la: `fuērunt,` → `fuērunt`

94. **8:21** (punct) 2.4 no comma before et in a series
    **Apply:** `1Chr.8.21` la: `Baraiās,` → `Baraiās`

95. **8:38** (punct) 2.2 colon before a list (comma between verb and complement removed)
    **Apply:** `1Chr.8.38` la: `sunt,` → `sunt:`

96. **8:39** (punct) 2.2/2.1 verse-final comma → . (8:40 begins a new sentence, Ūlāmus fīliōs habuit)
    **Apply:** `1Chr.8.39` la: `Elīphāletum,` → `Elīphāletum.`

97. **8:40** (punct) 2.4 no comma before et joining two words that share a verb
    **Apply:** `1Chr.8.40` la: `bellicōsōs,` → `bellicōsōs`

98. **9:11** (punct) 2.3 verse-final colon between list items with commas of their own → ;
    **Apply:** `1Chr.9.11` la: `antistes:` → `antistes;`

99. **9:12** (punct) 2.3 colon between list items → ;
    **Apply:** `1Chr.9.12` la: `pronepōs:` → `pronepōs;`

100. **9:14** (punct) 2.3 verse-final colon between list items → ;
    **Apply:** `1Chr.9.14` la: `Merārēnsibus:` → `Merārēnsibus;`

101. **9:15** (punct) 2.3 colon between list items → ;
    **Apply:** `1Chr.9.15` la: `Gālāl:` → `Gālāl;`

102. **9:16** (punct) 2.3 colon between list items → ;
    **Apply:** `1Chr.9.16` la: `pronepōs:` → `pronepōs;`

103. **9:17** (para,punct) 2.7 paragraph at the gatekeepers (Latin turns; NRSVue); 2.3 colon before a relative clause → ,
    **Apply:** `1Chr.9.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Chr.9.17` la: `Achīman:` → `Achīman,`

104. **9:19** (punct) 2.3 no ; before the relative quōrum that opens 9:20 → ,
    **Apply:** `1Chr.9.19` la: `custōdīvissent;` → `custōdīvissent,`

105. **9:23** (punct) 2.2 verse-final colon leading into nothing (9:24 idque goes on) → ;
    **Apply:** `1Chr.9.23` la: `agēbant:` → `agēbant;`

106. **9:27** (punct) 2.4 ruling 4B: no comma in an et … et pair of short phrases
    **Apply:** `1Chr.9.27` la: `agere,` → `agere`

107. **9:37** (punct) the list ends here; 9:38 Macelōthus genuit begins a new sentence (as 8:31–32) → .
    **Apply:** `1Chr.9.37` la: `Macelōthus,` → `Macelōthus.`

108. **9:44** (punct) 2.2 colon before a list (comma between verb and complement removed), as 8:38
    **Apply:** `1Chr.9.44` la: `sunt,` → `sunt:`

109. **10:1** (punct) 2.4 no comma before et joining two participles of one subject; as audited 1 Sam 31:1
    **Apply:** `1Chr.10.1` la: `Isrāēlītīs` → `Isrāēlītīs,`
    **Apply:** `1Chr.10.1` la: `Isrāēlītæ,` → `Isrāēlītæ`

110. **10:2** (punct) 2.4 no comma between subject and object; detached apposition closed; as 1 Sam 31:2
    **Apply:** `1Chr.10.2` la: `Palæstīnī,` → `Palæstīnī`
    **Apply:** `1Chr.10.2` la: `Malchīsūam` → `Malchīsūam,`
    **Apply:** `1Chr.10.2` la: `fīliōs` → `fīliōs,`

111. **10:3** (punct) 2.4 participle phrase marked off from its subject; no comma before et joining the participles; as 1 Sam 31:3
    **Apply:** `1Chr.10.3` la: `autem` → `autem,`
    **Apply:** `1Chr.10.3` la: `pressus,` → `pressus`
    **Apply:** `1Chr.10.3` la: `dēprehēnsus,` → `dēprehēnsus`

112. **10:4** (punct) 2.3 colon before the dependent nē clause → ,; 2.4 no comma after sed before the ablative absolute, colon closing it → ,; as 1 Sam 31:4
    **Apply:** `1Chr.10.4` la: `trānsadigeret:` → `trānsadigeret,`
    **Apply:** `1Chr.10.4` la: `Sed,` → `Sed`
    **Apply:** `1Chr.10.4` la: `armigerō:` → `armigerō,`

113. **10:5** (punct) 2.4 no comma before vidēns's acc.+inf. object; participle phrase marked off
    **Apply:** `1Chr.10.5` la: `esse,` → `esse`

114. **10:6** (punct) 2.4 no comma between verb and subject; none in the short list; as 1 Sam 31:6
    **Apply:** `1Chr.10.6` la: `sunt, Saūlus,` → `sunt Saūlus`
    **Apply:** `1Chr.10.6` la: `fīliī,` → `fīliī`

115. **10:7** (punct) 2.4 no comma before -que joining two acc.+inf., none between subject and verb; new subject → ;; as 1 Sam 31:7
    **Apply:** `1Chr.10.7` la: `fūgisse,` → `fūgisse`
    **Apply:** `1Chr.10.7` la: `fūgērunt,` → `fūgērunt;`
    **Apply:** `1Chr.10.7` la: `Palæstīnī,` → `Palæstīnī`

116. **10:8** (para,punct) 2.7 paragraph (next day; 1738 ¶, NRSVue, 1 Sam 31:8); 2.3 colon closing the cum clause → ,
    **Apply:** `1Chr.10.8` la: `\v 8` → `\p \v 8`
    **Apply:** `1Chr.10.8` la: `Palæstīnī:` → `Palæstīnī,`

117. **10:9** (punct) 2.4 no comma before atque joining two phrases of one verb; as 1 Sam 31:9
    **Apply:** `1Chr.10.9` la: `eōrum,` → `eōrum`

118. **10:10** (punct) 2.2 colon between parallel clauses → ;; as 1 Sam 31:10
    **Apply:** `1Chr.10.10` la: `posuērunt:` → `posuērunt;`

119. **10:12** (punct) 2.4 no comma between object and verb
    **Apply:** `1Chr.10.12` la: `corpora,` → `corpora`

120. **11:1** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Chr.11.1` la: `dēmōnstrārunt,` → `dēmōnstrārunt`

121. **11:3** (punct) 2.3 ; before the dependent quemadmodum clause → ,
    **Apply:** `1Chr.11.3` la: `est;` → `est,`

122. **11:5** (punct) 2.4 no comma before the infinitive of the ablative absolute's reported speech
    **Apply:** `1Chr.11.5` la: `incolīs,` → `incolīs`

123. **11:6** (punct) 2.2 colon after the cum clause → , (leads into the main clause)
    **Apply:** `1Chr.11.6` la: `fore:` → `fore,`

124. **11:8** (punct) 2.2 verse-final colon, narrative goes on with -que → ;
    **Apply:** `1Chr.11.8` la: `īnstaurāvit:` → `īnstaurāvit;`

125. **11:10** (punct) 2.2 colon before the relative ā quibus → ,
    **Apply:** `1Chr.11.10` la: `Dāvīd:` → `Dāvīd,`

126. **11:13** (punct) 2.4 no comma after cum before the ablative absolute (brackets kept: commas would pile up)
    **Apply:** `1Chr.11.13` la: `cum,` → `cum`

127. **11:14** (punct) 2.4 no comma after et before the ablative absolute; Jōvæ mūnere not cut out of its noun phrase (as 2 Sam 23:12)
    **Apply:** `1Chr.11.14` la: `et,` → `et`
    **Apply:** `1Chr.11.14` la: `nōbilem,` → `nōbilem`
    **Apply:** `1Chr.11.14` la: `mūnere,` → `mūnere`

128. **11:17** (punct) 2.4 no comma before the infinitive
    **Apply:** `1Chr.11.17` la: `dīxitque,` → `dīxitque`

129. **11:20** (punct) 2.4 detached apposition opened (as 2 Sam 23:18)
    **Apply:** `1Chr.11.20` la: `quoque` → `quoque,`

130. **11:21** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `1Chr.11.21` la: `præstantior:` → `præstantior;`

131. **11:23** (punct) 2.2 colon before the connecting relative → ; (as 2 Sam 23:21)
    **Apply:** `1Chr.11.23` la: `spectandum:` → `spectandum;`

132. **11:26** (punct) 2.4 no comma between verb and subject
    **Apply:** `1Chr.11.26` la: `fuērunt,` → `fuērunt`

133. **11:29** (punct) the list runs on to 11:47: . → ,
    **Apply:** `1Chr.11.29` la: `Achojēnsis.` → `Achojēnsis,`

134. **11:31** (punct) list pattern: name and gentilic unseparated (as Heles Phalōniēnsis, 2 Sam 23:30)
    **Apply:** `1Chr.11.31` la: `Banaiās,` → `Banaiās`

135. **11:37** (punct) list pattern: X, Y fīlius, (as 11:28, 11:38)
    **Apply:** `1Chr.11.37` la: `Pharais` → `Pharais,`

136. **11:39** (punct) 2.4 no comma between the genitive and its noun armiger
    **Apply:** `1Chr.11.39` la: `fīliī,` → `fīliī`

137. **11:41** (punct) list pattern: X, Y fīlius,
    **Apply:** `1Chr.11.41` la: `Zābādus` → `Zābādus,`

138. **11:42** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `1Chr.11.42` la: `prīnceps:` → `prīnceps;`

139. **11:44** (punct) 2.2 verse-final colon inside the running list → ,
    **Apply:** `1Chr.11.44` la: `fīliī:` → `fīliī,`

140. **11:45** (punct) list pattern: apposition marked off (as Īra, Accis fīlius, Thecuānus)
    **Apply:** `1Chr.11.45` la: `Jōha` → `Jōha,`
    **Apply:** `1Chr.11.45` la: `frāter` → `frāter,`

141. **11:46** (punct) 2.4 no comma before et joining two names; their apposition marked off (as 11:44 Sama et Jahīēl, …)
    **Apply:** `1Chr.11.46` la: `Jerībais,` → `Jerībais`
    **Apply:** `1Chr.11.46` la: `Jōsavīās` → `Jōsavīās,`

142. **11:47** (punct) ruling 4B: et … et list of single names
    **Apply:** `1Chr.11.47` la: `Elīēl,` → `Elīēl`
    **Apply:** `1Chr.11.47` la: `Ōbēd,` → `Ōbēd`

143. **12:4** (punct) 2.4 detached apposition marked off; no comma before -que joining its two parts
    **Apply:** `1Chr.12.4` la: `Gabaōnēnsis` → `Gabaōnēnsis,`
    **Apply:** `1Chr.12.4` la: `fortissimus,` → `fortissimus`

144. **12:7** (punct) list pattern: apposition marked off (as 12:3)
    **Apply:** `1Chr.12.7` la: `Zabadīās` → `Zabadīās,`

145. **12:16** (punct) 2.2 first colon leads into nothing → ; (the second, before the speech, stays)
    **Apply:** `1Chr.12.16` la: `habentem:` → `habentem;`

146. **12:17** (punct) 2.2 colon between the two conditions → ;; no comma after sīn before its clause; ; before the main clause → ,
    **Apply:** `1Chr.12.17` la: `habēbō: sīn,` → `habēbō; sīn`
    **Apply:** `1Chr.12.17` la: `expertem;` → `expertem,`

147. **12:20** (punct) 2.4 no comma between verb and its complement; colon before the list kept
    **Apply:** `1Chr.12.20` la: `dēfēcērunt,` → `dēfēcērunt`

148. **12:28** (punct) 2.4 detached apposition opened
    **Apply:** `1Chr.12.28` la: `Sadōcus` → `Sadōcus,`

149. **12:33** (punct) 2.4 no comma before et joining two attributes
    **Apply:** `1Chr.12.33` la: `bellicōsī,` → `bellicōsī`

150. **12:38** (punct) 2.4 no comma between verb and its purpose phrase (as 12:31)
    **Apply:** `1Chr.12.38` la: `convēnērunt,` → `convēnērunt`

151. **12:39** (punct) comma moves from before the bracket to after it (12:40); 2.2 colon inside the aside leads into nothing → ;
    **Apply:** `1Chr.12.39` la: `sunt,` → `sunt`
    **Apply:** `1Chr.12.39` la: `cōnsanguineī:` → `cōnsanguineī;`

152. **13:1** (punct) 2.4 no comma before -que joining phrases that share the verb; the \p kept (chapter division and 1738's ¶, the sentence begun at 12:39; as 2 Sam 14:1)
    **Apply:** `1Chr.13.1` la: `centuriōnibus,` → `centuriōnibus`

153. **13:2** (punct) 2.2 colon after the sī clauses leads into the main clause → ,
    **Apply:** `1Chr.13.2` la: `est:` → `est,`

154. **13:4** (punct) 2.3 colon inside the cum clause → none; the comma after the bracket closes the clause before 13:5's main verb; bracket kept (a whole sentence with enim)
    **Apply:** `1Chr.13.4` la: `cōnsentīret:` → `cōnsentīret`
    **Apply:** `1Chr.13.4` la: `omnibus)` → `omnibus),`

155. **13:5** (punct) 2.2 verse-final colon leads into nothing (13:6 cum quibus …) → ;
    **Apply:** `1Chr.13.5` la: `petendam:` → `petendam;`

156. **13:6** (punct) 2.4 no comma between the verb and its purpose phrase (as 12:38)
    **Apply:** `1Chr.13.6` la: `est, ad` → `est ad`

157. **13:9** (punct) 2.3 colon after the ubi clause → , (as 2 Sam 6:6)
    **Apply:** `1Chr.13.9` la: `est:` → `est,`

158. **13:11** (punct) 2.2 colon before a consequence (ideōque) → ;
    **Apply:** `1Chr.13.11` la: `Dāvīd:` → `Dāvīd;`

159. **13:12** (punct) 2.4 participle phrase marked off (as 2 Sam 6:9 audited)
    **Apply:** `1Chr.13.12` la: `Dāvīd` → `Dāvīd,`

160. **13:13** (punct) ; → , before sed: two verbs of one subject inside the running sentence (as 2 Sam 6:10)
    **Apply:** `1Chr.13.13` la: `nōluit;` → `nōluit,`

161. **13:14** (punct) 2.2 colon → ; (as 2 Sam 6:11 audited); 2.4 no comma before atque joining two objects
    **Apply:** `1Chr.13.14` la: `fuit:` → `fuit;`
    **Apply:** `1Chr.13.14` la: `domum,` → `domum`

162. **14:1** (punct) 2.4 no comma before -que joining words; 2.2 verse-final colon → ; (as 2 Sam 5:11 audited)
    **Apply:** `1Chr.14.1` la: `cedrinā,` → `cedrinā`
    **Apply:** `1Chr.14.1` la: `cōnstruerent:` → `cōnstruerent;`

163. **14:2** (punct) 2.4 no comma before the accusative and infinitive (as 2 Sam 5:12 audited)
    **Apply:** `1Chr.14.2` la: `Dāvīd,` → `Dāvīd`

164. **14:8** (punct) 2.4 no comma before the accusative and infinitive; 2.2 colon before a new action → . (as 2 Sam 5:17 audited)
    **Apply:** `1Chr.14.8` la: `intellēxērunt,` → `intellēxērunt`
    **Apply:** `1Chr.14.8` la: `fēcērunt: quō` → `fēcērunt. Quō`

165. **14:10** (punct) 2.4 no comma before et joining two dē phrases of one ablative absolute
    **Apply:** `1Chr.14.10` la: `Palæstīnīs,` → `Palæstīnīs`

166. **14:11** (punct) 2.2 colon after the speech → . (as 2 Sam 5:20 audited)
    **Apply:** `1Chr.14.11` la: `aqua”: atque` → `aqua.” Atque`

167. **14:13** (para,punct) 2.7 \p: the second battle (NRSVue; 2 Sam 5:22); 2.3 colon closing the cum clause → ,
    **Apply:** `1Chr.14.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Chr.14.13` la: `occupāssent:` → `occupāssent,`

168. **14:15** (punct) no comma after the conjunction before the nested clause (ruling 5A); ; before nam
    **Apply:** `1Chr.14.15` la: `Ac,` → `Ac`
    **Apply:** `1Chr.14.15` la: `prœlium:` → `prœlium;`

169. **14:16** (punct) 2.2 colon → ; (consequence); verse-final colon → . (14:17 can begin a sentence)
    **Apply:** `1Chr.14.16` la: `fēcit:` → `fēcit;`
    **Apply:** `1Chr.14.16` la: `Gazer:` → `Gazer.`

170. **14:17** (punct) 2.5 capital: new sentence after 14:16's full stop
    **Apply:** `1Chr.14.17` la: `pervulgātumque` → `Pervulgātumque`

171. **15:3** (punct) 2.4 no comma between the verb and its purpose phrase; 2.2 verse-final colon → ; (15:4 congregāvitque)
    **Apply:** `1Chr.15.3` la: `convocāvit,` → `convocāvit`
    **Apply:** `1Chr.15.3` la: `dēportandam:` → `dēportandam;`

172. **15:5** (punct) 2.4 no comma before et joining two objects; the comma before the number dropped, as in 15:6–10 (one pattern for the list)
    **Apply:** `1Chr.15.5` la: `prīncipem,` → `prīncipem`
    **Apply:** `1Chr.15.5` la: `cōnsanguineōs,` → `cōnsanguineōs`

173. **15:6** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Chr.15.6` la: `prīncipem,` → `prīncipem`

174. **15:7** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Chr.15.7` la: `prīncipem,` → `prīncipem`

175. **15:8** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Chr.15.8` la: `prīncipem,` → `prīncipem`

176. **15:9** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Chr.15.9` la: `prīncipem,` → `prīncipem`

177. **15:10** (punct) 2.4 no comma before et joining two objects
    **Apply:** `1Chr.15.10` la: `prīncipem,` → `prīncipem`

178. **15:14** (punct) 2.2 verse-final colon leads into nothing (15:15 eamque …) → ;
    **Apply:** `1Chr.15.14` la: `portandam:` → `portandam;`

179. **15:17** (punct) 2.2 verse-final colon leads into nothing (15:18 continues the objects) → ;
    **Apply:** `1Chr.15.17` la: `fīlium:` → `fīlium;`

180. **15:20** (punct) ruling 4B: et … et list of single names without commas
    **Apply:** `1Chr.15.20` la: `autem,` → `autem`
    **Apply:** `1Chr.15.20` la: `Ozīēl,` → `Ozīēl`
    **Apply:** `1Chr.15.20` la: `Semīrāmōthus,` → `Semīrāmōthus`
    **Apply:** `1Chr.15.20` la: `Jehīēl,` → `Jehīēl`
    **Apply:** `1Chr.15.20` la: `Unnis,` → `Unnis`
    **Apply:** `1Chr.15.20` la: `Elīābus,` → `Elīābus`
    **Apply:** `1Chr.15.20` la: `Maaseiās,` → `Maaseiās`

181. **15:25** (punct) 2.4 no comma before -que joining words
    **Apply:** `1Chr.15.25` la: `senātōribus,` → `senātōribus`

182. **15:26** (punct) 2.3 colon closing the cum clause → ,; 2.4 no comma before -que joining subjects
    **Apply:** `1Chr.15.26` la: `adjuvārentur:` → `adjuvārentur,`
    **Apply:** `1Chr.15.26` la: `taurī,` → `taurī`

183. **15:27** (punct) 2.2 colon before sed → ;
    **Apply:** `1Chr.15.27` la: `præfectus:` → `præfectus;`

184. **15:29** (para,punct) 2.7 \p: Michal, a new scene (NRSVue; new sentence); 2.4 participle phrase marked off
    **Apply:** `1Chr.15.29` la: `\v 29` → `\p \v 29`
    **Apply:** `1Chr.15.29` la: `fīlia` → `fīlia,`

185. **16:1** (punct) 2.4 no comma before et joining two participles of one ablative absolute (solida sacrificia, et prō salūte kept as 2 Sam 6:17)
    **Apply:** `1Chr.16.1` la: `dīvīnā,` → `dīvīnā`

186. **16:2** (punct) 2.3 colon closing the postquam clause → ,
    **Apply:** `1Chr.16.2` la: `Dāvīd:` → `Dāvīd,`

187. **16:3** (punct) ruling 4B tum … tum short; 2.4 no comma before et joining objects (as 2 Sam 6:19 audited)
    **Apply:** `1Chr.16.3` la: `virōs,` → `virōs`
    **Apply:** `1Chr.16.3` la: `offāsque,` → `offāsque`

188. **16:4** (punct) 2.3 verse-final colon before a relative clause (16:5 quōrum) → ,
    **Apply:** `1Chr.16.4` la: `conlaudārent:` → `conlaudārent,`

189. **16:10** (punct) 2.2 colon before a wish, not an explanation → ;
    **Apply:** `1Chr.16.10` la: `jactāte:` → `jactāte;`

190. **16:11** (punct) 2.2 colons in a series of imperatives (as 16:8–9) → ,
    **Apply:** `1Chr.16.11` la: `potentiam:` → `potentiam,`
    **Apply:** `1Chr.16.11` la: `expetite:` → `expetite,`

191. **16:13** (punct) 2.2 colon after the vocatives leads into a statement → , (vocative marked off)
    **Apply:** `1Chr.16.13` la: `ēlēctī:` → `ēlēctī,`

192. **16:16** (punct) 2.3 colon before a relative clause (16:17 quod quidem) → ,
    **Apply:** `1Chr.16.16` la: `intercēdit:` → `intercēdit,`

193. **16:20** (punct) 2.3 colon closing the cum clause before tamen's main clause → ,
    **Apply:** `1Chr.16.20` la: `nātiōnem:` → `nātiōnem,`

194. **16:23** (punct) vocative marked off; 2.2 colon between imperatives → ;
    **Apply:** `1Chr.16.23` la: `Jōvam` → `Jōvam,`
    **Apply:** `1Chr.16.23` la: `diēs:` → `diēs;`

195. **16:26** (punct) 2.3 colon closing the cum clause → ,; ; before the participle phrases of 16:27 → ,
    **Apply:** `1Chr.16.26` la: `sint:` → `sint,`
    **Apply:** `1Chr.16.26` la: `fēcit;` → `fēcit,`

196. **16:29** (punct) 2.2 colons between imperatives and before 16:30's jussive → ;
    **Apply:** `1Chr.16.29` la: `cōnspectum:` → `cōnspectum;`
    **Apply:** `1Chr.16.29` la: `sānctē:` → `sānctē;`

197. **16:31** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Chr.16.31` la: `prædicētur,` → `prædicētur`

198. **16:32** (punct) 2.4 no comma before et joining two subjects of one verb; 2.2 colons between jussives → ;
    **Apply:** `1Chr.16.32` la: `mare,` → `mare`
    **Apply:** `1Chr.16.32` la: `continētur:` → `continētur;`
    **Apply:** `1Chr.16.32` la: `agrī,` → `agrī`
    **Apply:** `1Chr.16.32` la: `iīs:` → `iīs;`

199. **16:35** (punct) 2.2 colon after the vocative between two imperatives → ;
    **Apply:** `1Chr.16.35` la: `nostræ:` → `nostræ;`

200. **16:37** (punct) 2.4 no comma before -que joining objects
    **Apply:** `1Chr.16.37` la: `Āsāphum,` → `Āsāphum`

201. **16:39** (punct) 2.4 no comma before -que joining objects, nor between the objects and their place
    **Apply:** `1Chr.16.39` la: `pontificem,` → `pontificem`
    **Apply:** `1Chr.16.39` la: `sacerdōtēs,` → `sacerdōtēs`

202. **16:40** (punct) 2.3 colon inside the relative clause (omniaque is still facerent's object) → ,
    **Apply:** `1Chr.16.40` la: `vespere:` → `vespere,`

203. **16:41** (punct) 2.4 no comma before -que joining objects
    **Apply:** `1Chr.16.41` la: `Jedūthūnem,` → `Jedūthūnem`

204. **16:42** (punct) 2.4 no comma before et joining two ablatives of one verb
    **Apply:** `1Chr.16.42` la: `cymbalīs,` → `cymbalīs`

205. **16:43** (para,punct) 2.7 \p: the people go home (NRSVue; 2 Sam 6:20); 2.4 colon after the ablative absolute → ,
    **Apply:** `1Chr.16.43` la: `\v 43` → `\p \v 43`
    **Apply:** `1Chr.16.43` la: `dīgressō:` → `dīgressō,`

206. **17:1** (punct) 2.4 no comma before the infinitive; none after ut before the ablative absolute
    **Apply:** `1Chr.17.1` la: `ostendit,` → `ostendit`
    **Apply:** `1Chr.17.1` la: `ut,` → `ut`

207. **17:2** (punct) 2.2 colon before nam → ;
    **Apply:** `1Chr.17.2` la: `animō:` → `animō;`

208. **17:8** (punct) 2.2 colon between coordinated clauses → , (as 2 Sam 7:9); verse-final colon → ; (sentence runs on, as 2 Sam 7:9)
    **Apply:** `1Chr.17.8` la: `adfuī:` → `adfuī,`
    **Apply:** `1Chr.17.8` la: `maximī:` → `maximī;`

209. **17:11** (punct) 2.4 no comma after Ac before the nested cum clause; colon before the main clause → ,
    **Apply:** `1Chr.17.11` la: `Ac,` → `Ac`
    **Apply:** `1Chr.17.11` la: `concesseris:` → `concesseris,`

210. **17:13** (punct) 2.2 colon → ; ; verse-final colon → , (neque … sed runs into 17:14, as 2 Sam 7:15)
    **Apply:** `1Chr.17.13` la: `erit:` → `erit;`
    **Apply:** `1Chr.17.13` la: `prīvāvī:` → `prīvāvī,`

211. **17:15** (punct) 2.4 no comma before -que joining phrases that share the verb; colon before the main clause in 17:16 → , (as 2 Sam 7:17)
    **Apply:** `1Chr.17.15` la: `verba,` → `verba`
    **Apply:** `1Chr.17.15` la: `exposuit:` → `exposuit,`

212. **17:16** (punct) 2.4 no comma after ut, none round the infinitive subject of vīsum fuerit (as 2 Sam 7:18)
    **Apply:** `1Chr.17.16` la: `ut,` → `ut`
    **Apply:** `1Chr.17.16` la: `addūxisse,` → `addūxisse`

213. **17:17** (punct) 2.2 colon before the nisi clause → , (vocative comma; as 2 Sam 7:18)
    **Apply:** `1Chr.17.17` la: `Deus:` → `Deus,`

214. **17:23** (punct) 2.4 vocative marked off; no comma before -que joining words (as 2 Sam 7:25)
    **Apply:** `1Chr.17.23` la: `Quamobrem` → `Quamobrem,`
    **Apply:** `1Chr.17.23` la: `tuō,` → `tuō`

215. **17:26** (punct) 2.2 colon leading into nothing → . (as 2 Sam 7:28)
    **Apply:** `1Chr.17.26` la: `es: prōmīsistī` → `es. Prōmīsistī`

216. **17:27** (punct) 2.2 colon before nam → . (as 2 Sam 7:29)
    **Apply:** `1Chr.17.27` la: `dūret: nam` → `dūret. Nam`

217. **18:1** (punct) 2.4 ablative absolute closed by a comma (as 2 Sam 8:1)
    **Apply:** `1Chr.18.1` la: `subāctīs` → `subāctīs,`

218. **18:4** (punct) ruling 4B: no commas in the short et … et list; colon → ;; no comma before præter (as 2 Sam 8:4)
    **Apply:** `1Chr.18.4` la: `ēripuit,` → `ēripuit`
    **Apply:** `1Chr.18.4` la: `equitum,` → `equitum`
    **Apply:** `1Chr.18.4` la: `mīllia:` → `mīllia;`
    **Apply:** `1Chr.18.4` la: `omnēs,` → `omnēs`

219. **18:5** (punct) 2.2 verse-final colon, 18:6 runs on with -que → ; (as 2 Sam 8:5)
    **Apply:** `1Chr.18.5` la: `mīllia:` → `mīllia;`

220. **18:8** (punct) 2.4 no comma before -que joining objects of one verb
    **Apply:** `1Chr.18.8` la: `æreum,` → `æreum`

221. **18:9** (punct) 2.4 apposition marked off (as 2 Sam 8:9); no comma before the accusative and infinitive other than the apposition's
    **Apply:** `1Chr.18.9` la: `Thōis` → `Thōis,`

222. **18:12** (punct) 2.2 verse-final colon, the sentence runs on with et → ,
    **Apply:** `1Chr.18.12` la: `אֲרָם).\f*:` → `אֲרָם).\f*,`

223. **18:13** (punct) 2.3 no semicolon before an ablative absolute → ,
    **Apply:** `1Chr.18.13` la: `Dāvīdis;` → `Dāvīdis,`

224. **18:16** (punct) 2.4 no comma between Sadōcō and his patronymic; the names with patronymics take a comma before et, as 2 Sam 8:17 audited (printed comma after Sadoco, leaf 479 col 1 line 96)
    **Apply:** `1Chr.18.16` la: `Sadōcō, Achitōbī` → `Sadōcō Achitōbī,`

225. **19:1** (punct) 2.4 ablative absolute marked off (as 2 Sam 10:1); colon before the main clause in 19:2 → ,
    **Apply:** `1Chr.19.1` la: `Posteā` → `Posteā,`
    **Apply:** `1Chr.19.1` la: `successisset:` → `successisset,`

226. **19:2** (punct) 2.2 colons before the main clauses → , (as 2 Sam 10:2)
    **Apply:** `1Chr.19.2` la: `adfectus:` → `adfectus,`
    **Apply:** `1Chr.19.2` la: `pervēnērunt:` → `pervēnērunt,`

227. **19:3** (punct) 2.4 no comma before the accusative and infinitive (as 2 Sam 10:3)
    **Apply:** `1Chr.19.3` la: `Hānōnī,` → `Hānōnī`

228. **19:5** (punct) 2.2 colon before the main clause → ,; no comma before the bracket (bracket kept, a sentence with enim, as 2 Sam 10:5)
    **Apply:** `1Chr.19.5` la: `est:` → `est,`
    **Apply:** `1Chr.19.5` la: `obviam,` → `obviam`

229. **19:6** (punct) 2.4 participle phrase marked off, no comma before its accusative and infinitive (as 2 Sam 10:6); verse-final colon → ; (19:7 runs on with -que)
    **Apply:** `1Chr.19.6` la: `Ammonītæ videntēs,` → `Ammonītæ, videntēs`
    **Apply:** `1Chr.19.6` la: `equitēs:` → `equitēs;`

230. **19:7** (punct) 2.4 no comma before et joining two nouns of one ablative absolute
    **Apply:** `1Chr.19.7` la: `mīllibus,` → `mīllibus`

231. **19:8** (punct) 2.3 no semicolon after the ubi clause before the main clause → ,
    **Apply:** `1Chr.19.8` la: `adesse;` → `adesse,`

232. **19:10** (punct) 2.4 no comma before the accusative and infinitive; colon closing the participle phrase before the main verb → ,
    **Apply:** `1Chr.19.10` la: `vidēns,` → `vidēns`
    **Apply:** `1Chr.19.10` la: `imminēre:` → `imminēre,`

233. **19:12** (punct) 2.2 colon between contrasted clauses → ; (as 2 Sam 10:11)
    **Apply:** `1Chr.19.12` la: `auxilium:` → `auxilium;`

234. **19:13** (punct) 2.4 no comma before -que joining phrases of one verb; colon → ; (as 2 Sam 10:12)
    **Apply:** `1Chr.19.13` la: `populāribus,` → `populāribus`
    **Apply:** `1Chr.19.13` la: `fortiter:` → `fortiter;`

235. **19:15** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Chr.19.15` la: `Ammonītæ,` → `Ammonītæ`

236. **19:16** (punct) 2.4 participle phrase marked off, no comma before its accusative and infinitive (as 2 Sam 10:15)
    **Apply:** `1Chr.19.16` la: `Syrī videntēs,` → `Syrī, videntēs`

237. **19:17** (punct) 2.2 colon before the main clause → ,; colon between main clauses → ;; no comma before -que joining two ablative absolutes
    **Apply:** `1Chr.19.17` la: `est:` → `est,`
    **Apply:** `1Chr.19.17` la: `īnstrūxit:` → `īnstrūxit;`
    **Apply:** `1Chr.19.17` la: `ōrdinātā,` → `ōrdinātā`

238. **19:18** (punct) 2.2 colons leading into nothing → ; (the second keeps the clause apart from the list's commas)
    **Apply:** `1Chr.19.18` la: `Isrāēlītīs:` → `Isrāēlītīs;`
    **Apply:** `1Chr.19.18` la: `mīllia:` → `mīllia;`

239. **19:19** (punct) 2.4 no comma before the accusative and infinitive; colon → ; (as 2 Sam 10:19)
    **Apply:** `1Chr.19.19` la: `Adarezeriānī,` → `Adarezeriānī`
    **Apply:** `1Chr.19.19` la: `serviērunt:` → `serviērunt;`

240. **20:1** (punct) 2.4 ablative absolute and participle phrase marked off; no comma left between subject and verb
    **Apply:** `1Chr.20.1` la: `Jōābus` → `Jōābus,`
    **Apply:** `1Chr.20.1` la: `exercitū` → `exercitū,`

241. **20:3** (punct) 2.2 colon leading into nothing → ; (as 2 Sam 12:31)
    **Apply:** `1Chr.20.3` la: `excruciāvit:` → `excruciāvit;`

242. **20:6** (punct) 2.2 verse-final colon → . ; 20:7 opens Quem, as 2 Sam 21:20–21 audited
    **Apply:** `1Chr.20.6` la: `gigantēā:` → `gigantēā.`

243. **20:7** (punct) 2.5 capital after the full stop set at 20:6 (as 2 Sam 21:21)
    **Apply:** `1Chr.20.7` la: `quem` → `Quem`

244. **20:8** (punct) 2.4 participle phrase marked off, as 2 Sam 21:22 audited
    **Apply:** `1Chr.20.8` la: `hī` → `hī,`

    **Apply:** `1Chr.21.5` la: `possent;` → `possent,`
    **Apply:** `1Chr.21.5` la: `possent:` → `possent;`

246. **21:5** (punct) 2.3 colon between list items with commas → ;; verse-final ; before 21:6's ablative absolute → ,
    **Apply:** `1Chr.21.5` la: `possent:` → `possent;`
    **Apply:** `1Chr.21.5` la: `possent;` → `possent,`

247. **21:7** (punct) 2.4 no comma between subject and object (as 2 Sam 24:4 victī … Jōābus); verse-final colon → ; (21:8 -que)
    **Apply:** `1Chr.21.7` la: `Deus,` → `Deus`
    **Apply:** `1Chr.21.7` la: `intulit:` → `intulit;`

248. **21:8** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `1Chr.21.8` la: `Dāvīd,` → `Dāvīd`

249. **21:10** (punct) 2.3 colon before a relative clause → ,
    **Apply:** `1Chr.21.10` la: `optiōnēs:` → `optiōnēs,`

250. **21:11** (punct) 2.4 no comma between subject and verb
    **Apply:** `1Chr.21.11` la: `Gadus,` → `Gadus`

251. **21:14** (punct) 2.2 verse-final colon → ; (21:15 -que)
    **Apply:** `1Chr.21.14` la: `mīllia:` → `mīllia;`

252. **21:15** (punct) 2.2 colon leading into nothing → ;; no comma after et before the speech
    **Apply:** `1Chr.21.15` la: `supplicium: et,` → `supplicium; et`

253. **21:16** (punct) no comma before et joining two participles of gladium; ruling 4B tum … tum short list
    **Apply:** `1Chr.21.16` la: `strictumque,` → `strictumque`
    **Apply:** `1Chr.21.16` la: `ipse,` → `ipse`

254. **21:20** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Chr.21.20` la: `animadvertit:` → `animadvertit;`

255. **21:21** (punct) 2.4 ablative absolute closed by a comma
    **Apply:** `1Chr.21.21` la: `vultū` → `vultū,`

256. **21:25** (punct) 2.2 verse-final colon → ; (21:26 ibique)
    **Apply:** `1Chr.21.25` la: `sescentōs:` → `sescentōs;`

257. **21:26** (punct) 2.2 colon leading into nothing (new subject) → ;
    **Apply:** `1Chr.21.26` la: `invocāvit:` → `invocāvit;`

258. **21:28** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `1Chr.21.28` la: `Dāvīd vidēns,` → `Dāvīd, vidēns`

259. **21:29** (punct) 2.2 colon after the cum clause (main clause in 21:30) → ,
    **Apply:** `1Chr.21.29` la: `Gabaōne:` → `Gabaōne,`

260. **22:1** (punct) 2.4 participle phrase marked off; no comma before the accusative and infinitive, none before -que
    **Apply:** `1Chr.22.1` la: `Dāvīd statuēns,` → `Dāvīd, statuēns`
    **Apply:** `1Chr.22.1` la: `templum,` → `templum`

261. **22:3** (punct) 2.4 no comma before et/-que joining phrases and objects that share comparāvit
    **Apply:** `1Chr.22.3` la: `adhibendōs,` → `adhibendōs`
    **Apply:** `1Chr.22.3` la: `commissūrās, comparāvit,` → `commissūrās comparāvit`

262. **22:6** (punct) 2.4 ablative absolute closed off from the dative Solomōnī (as printed, leaf 482 col 1 line 87)
    **Apply:** `1Chr.22.6` la: `suō` → `suō,`

263. **22:7** (punct) 2.4 no comma before the infinitive; verse-final colon after the cum clause → , (main clause 22:8)
    **Apply:** `1Chr.22.7` la: `animō,` → `animō`
    **Apply:** `1Chr.22.7` la: `cōnstruere:` → `cōnstruere,`

264. **22:8** (punct) 2.2 colon joining a consequence → ;
    **Apply:** `1Chr.22.8` la: `gessistī:` → `gessistī;`

265. **22:9** (punct) 2.2 colon before nam → ;
    **Apply:** `1Chr.22.9` la: `præstābō:` → `præstābō;`

266. **22:12** (punct) 2.4 no comma between objects sharing dabit, nor between object and verb
    **Apply:** `1Chr.22.12` la: `præcepta,` → `præcepta`
    **Apply:** `1Chr.22.12` la: `lēge,` → `lēge`

267. **22:14** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Chr.22.14` la: `vim:` → `vim;`

268. **22:16** (punct) ruling 4B et … et list of single words
    **Apply:** `1Chr.22.16` la: `argentum,` → `argentum`

269. **22:18** (punct) 2.2 colon before enim → ;
    **Apply:** `1Chr.22.18` la: `undique:` → `undique;`

270. **22:19** (punct) 2.4 no comma before et joining two objects of īnferendam
    **Apply:** `1Chr.22.19` la: `arcam,` → `arcam`

271. **23:4** (punct) 2.3 list items with commas of their own: colons → ;
    **Apply:** `1Chr.23.4` la: `mīllia: magistrātūs` → `mīllia; magistrātūs`
    **Apply:** `1Chr.23.4` la: `sex mīllia:` → `sex mīllia;`

272. **23:5** (punct) 2.3 list items: colon → ;
    **Apply:** `1Chr.23.5` la: `mīllia:` → `mīllia;`

273. **23:10** (punct) verse-final colon before the relative quōrum (23:11) → ,
    **Apply:** `1Chr.23.10` la: `Barīa:` → `Barīa,`

274. **23:11** (punct) 2.2 colon leading into nothing (contrast) → ;
    **Apply:** `1Chr.23.11` la: `fuit:` → `fuit;`

275. **23:20** (punct) 2.4 no comma between verb and complement (as 23:21)
    **Apply:** `1Chr.23.20` la: `fuēre,` → `fuēre`

276. **23:26** (punct) 2.4 no comma before et joining two subjects of one infinitive
    **Apply:** `1Chr.23.26` la: `tabernāculum,` → `tabernāculum`

277. **23:27** (punct) verse-final colon before the relative quī (23:28) → ,
    **Apply:** `1Chr.23.27` la: `majōrēs:` → `majōrēs,`

278. **23:28** (punct) 2.4 participle phrase marked off; 2.3 colon → ; between the duties (items with commas)
    **Apply:** `1Chr.23.28` la: `quī` → `quī,`
    **Apply:** `1Chr.23.28` la: `obeundō:` → `obeundō;`

279. **23:29** (punct) 2.3 colon → ; between the duties
    **Apply:** `1Chr.23.29` la: `dīmēnsiōnēs:` → `dīmēnsiōnēs;`

280. **23:30** (punct) 2.3 colon → ; between the duties
    **Apply:** `1Chr.23.30` la: `vespertīnīs:` → `vespertīnīs;`

281. **23:31** (punct) 2.3 colon → ; between the duties
    **Apply:** `1Chr.23.31` la: `Jōvam:` → `Jōvam;`

282. **23:32** (punct) 2.4 et … et list of genitives sharing cūram: no commas
    **Apply:** `1Chr.23.32` la: `tabernāculī,` → `tabernāculī`
    **Apply:** `1Chr.23.32` la: `sacrāriī,` → `sacrāriī`

283. **24:2** (punct) 2.4 ablative absolutes closed by a comma; colon leading into nothing removed
    **Apply:** `1Chr.24.2` la: `fīliīs:` → `fīliīs,`

284. **24:3** (punct) colon before the relative quōs → ,
    **Apply:** `1Chr.24.3` la: `sunt:` → `sunt,`

285. **24:4** (punct) 2.4 no comma after ut before the nested quoniam clause; none before comparative quam
    **Apply:** `1Chr.24.4` la: `ut,` → `ut`
    **Apply:** `1Chr.24.4` la: `posterī,` → `posterī`

286. **24:5** (punct) 2.4 no comma before -que joining two genitives of prīncipēs
    **Apply:** `1Chr.24.5` la: `\p \v 5` → `\v 5`
    **Apply:** `1Chr.24.5` la: `sacrāriī,` → `sacrāriī`

287. **24:6** (punct) colon before the dependent ita ut clause → ,
    **Apply:** `1Chr.24.6` la: `Lēvītārumque:` → `Lēvītārumque,`

288. **24:28** (punct) colon before the relative quī → ,
    **Apply:** `1Chr.24.28` la: `Eleāzarus:` → `Eleāzarus,`

289. **24:30** (punct) 2.4 no comma between verb and complement
    **Apply:** `1Chr.24.30` la: `fuēre,` → `fuēre`

290. **25:5** (punct) 2.4 no comma before et joining two objects of dedit
    **Apply:** `1Chr.25.5` la: `Hēmānī,` → `Hēmānī`

291. **25:6** (punct) 2.4 participle phrase marked off; colon before the ablative absolute → ,; et … et list of single names without commas (4B)
    **Apply:** `1Chr.25.6` la: `omnēs` → `omnēs,`
    **Apply:** `1Chr.25.6` la: `subditī` → `subditī,`
    **Apply:** `1Chr.25.6` la: `mūnus:` → `mūnus,`
    **Apply:** `1Chr.25.6` la: `rēge,` → `rēge`
    **Apply:** `1Chr.25.6` la: `Āsāphō,` → `Āsāphō`
    **Apply:** `1Chr.25.6` la: `Jedūthūne,` → `Jedūthūne`

292. **25:7** (punct) verse-final colon before the relative quī (25:8) → ,
    **Apply:** `1Chr.25.7` la: `octō:` → `octō,`

293. **25:31** (punct) colon before the relative quī → ,
    **Apply:** `1Chr.25.31` la: `Rōmamthīezerō:` → `Rōmamthīezerō,`

294. **26:4** (punct) 2.4 no comma between verb and complement (as 26:2)
    **Apply:** `1Chr.26.4` la: `fuēre,` → `fuēre`

295. **26:5** (punct) 2.2 colon → ; before enim
    **Apply:** `1Chr.26.5` la: `octāvus:` → `octāvus;`

296. **26:6** (punct) 2.2 colon → ; before enim
    **Apply:** `1Chr.26.6` la: `dominātōrēs:` → `dominātōrēs;`

297. **26:7** (punct) 2.4 no comma verb–complement (as 26:2); colon before relative cujus → ,; verse-final colon before quī (26:8) → ,
    **Apply:** `1Chr.26.7` la: `fīliī,` → `fīliī`
    **Apply:** `1Chr.26.7` la: `Elzābādus:` → `Elzābādus,`
    **Apply:** `1Chr.26.7` la: `Samachīās:` → `Samachīās,`

298. **26:11** (punct) 2.2 colon leading into nothing: the total is a new sentence
    **Apply:** `1Chr.26.11` la: `quārtum: summa` → `quārtum. Summa`

299. **26:14** (punct) 2.2 colon → ; (quidem … autem contrast)
    **Apply:** `1Chr.26.14` la: `Meselemīæ:` → `Meselemīæ;`

300. **26:15** (punct) 2.2 colon → ;
    **Apply:** `1Chr.26.15` la: `merīdiēs:` → `merīdiēs;`

301. **26:18** (punct) 2.2 colon leading into nothing → , as the list's items in 26:17
    **Apply:** `1Chr.26.18` la: `sēmitam:` → `sēmitam,`

302. **26:20** (punct) 2.4 no comma between the prepositional phrase and its word (as 26:29)
    **Apply:** `1Chr.26.20` la: `Lēvītīs,` → `Lēvītīs`

303. **26:21** (punct) 2.2 verse-final colon before relative cujus (26:22) → ,
    **Apply:** `1Chr.26.21` la: `Jehīēlis:` → `Jehīēlis,`

304. **26:26** (punct) 2.4 no commas round -que joining subjects of one verb, none before et joining Dāvīd rēx and prīncipēs; the apposition's commas kept
    **Apply:** `1Chr.26.26` la: `Solōmīthus,` → `Solōmīthus`
    **Apply:** `1Chr.26.26` la: `frātrēs,` → `frātrēs`
    **Apply:** `1Chr.26.26` la: `rēx,` → `rēx`

305. **26:27** (punct) 2.2 verse-final colon leading into nothing → ;
    **Apply:** `1Chr.26.27` la: `templum:` → `templum;`

306. **26:28** (punct) 2.2 colon → ;; 2.4 no comma before et joining two words of one phrase (et-list with appositions keeps its commas)
    **Apply:** `1Chr.26.28` la: `fīliō:` → `fīliō;`
    **Apply:** `1Chr.26.28` la: `Solōmīthō,` → `Solōmīthō`

307. **26:29** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `1Chr.26.29` la: `externō:` → `externō;`

308. **26:30** (punct) 2.4 no comma after the prepositional phrase (as 26:29); verse-final colon before relative quōrum (26:31) → ,
    **Apply:** `1Chr.26.30` la: `Hebrōnēnsibus,` → `Hebrōnēnsibus`
    **Apply:** `1Chr.26.30` la: `pertinēbat:` → `pertinēbat,`

309. **26:31** (punct) 2.2 colon → ; before the new main clause (connective quibus in an ablative absolute)
    **Apply:** `1Chr.26.31` la: `Hebrōnēnsis:` → `Hebrōnēnsis;`

310. **26:32** (punct) 2.4 4B et … et list without commas; no comma between præfēcit and its ad phrase inside the relative clause
    **Apply:** `1Chr.26.32` la: `Rūbēnītīs,` → `Rūbēnītīs`
    **Apply:** `1Chr.26.32` la: `præfēcit,` → `præfēcit`

311. **27:1** (punct) 4B: short et … et genitive list without commas, none before -que
    **Apply:** `1Chr.27.1` la: `familiārum,` → `familiārum`
    **Apply:** `1Chr.27.1` la: `tribūnōrum,` → `tribūnōrum`
    **Apply:** `1Chr.27.1` la: `centuriōnum,` → `centuriōnum`

312. **27:5** (punct) 2.3 ; → , before 27:6's is quī…, an apposition with its relative, not a main clause
    **Apply:** `1Chr.27.5` la: `pontifex;` → `pontifex,`

313. **27:11** (punct) list pattern: name and gentilic together, the clan after a comma (as 27:13, 27:15)
    **Apply:** `1Chr.27.11` la: `Sobochæus, Husāthēnsis` → `Sobochæus Husāthēnsis,`

314. **27:16** (punct) 2.2 colon before the list (not a comma after erant); patronymic without commas as the list's other items (27:18 Amris Michāēlis fīlius)
    **Apply:** `1Chr.27.16` la: `erant,` → `erant:`
    **Apply:** `1Chr.27.16` la: `Eliezer,` → `Eliezer`

315. **27:23** (punct) 2.3 ; → , before the cum clause; 2.4 no comma before the accusative and infinitive; verse-final colon before relative quōs (27:24) → ,
    **Apply:** `1Chr.27.23` la: `minōrēs;` → `minōrēs,`
    **Apply:** `1Chr.27.23` la: `Jōva,` → `Jōva`
    **Apply:** `1Chr.27.23` la: `multiplicātūrum:` → `multiplicātūrum,`

316. **27:24** (punct) 2.3 ; after the cum clause → ,
    **Apply:** `1Chr.27.24` la: `Isrāēlītās;` → `Isrāēlītās,`

317. **27:25** (punct) 2.2 colon → ; (autem)
    **Apply:** `1Chr.27.25` la: `fīlius:` → `fīlius;`

318. **27:26** (punct) 2.2 verse-final colon leading into nothing → ; (the list of overseers goes on)
    **Apply:** `1Chr.27.26` la: `fīlius:` → `fīlius;`

319. **27:34** (punct) 2.4 no comma between verb and subjects, none before et joining them; patronymic without commas as 27:25
    **Apply:** `1Chr.27.34` la: `erant,` → `erant`
    **Apply:** `1Chr.27.34` la: `fīlius,` → `fīlius`

320. **28:1** (punct) 4B no comma in short tum … tum
    **Apply:** `1Chr.28.1` la: `suæ,` → `suæ`

321. **28:2** (punct) 2.4 no comma before et joining phrases with one verb; colon after the cum clause → , (main clause negāvit in 28:3)
    **Apply:** `1Chr.28.2` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `1Chr.28.2` la: `fēcissem:` → `fēcissem,`

322. **28:3** (punct) 2.4 no comma before acc. and inf.; ; before causal quī + subj. → ,
    **Apply:** `1Chr.28.3` la: `Deus,` → `Deus`
    **Apply:** `1Chr.28.3` la: `cōnstrūctūrum;` → `cōnstrūctūrum,`

323. **28:6** (punct) 2.4 no comma before acc. and inf.
    **Apply:** `1Chr.28.6` la: `significāvit,` → `significāvit`

324. **28:7** (punct) 2.3 ; before a sī clause → ,
    **Apply:** `1Chr.28.7` la: `dubiō;` → `dubiō,`

325. **28:8** (punct) 2.2 colon before the purpose clause quō → ,
    **Apply:** `1Chr.28.8` la: `studeātis:` → `studeātis,`

326. **28:9** (punct) 2.4 vocative marked off; 2.2 colons → ;, ; after the sī/sīn clauses → ,
    **Apply:** `1Chr.28.9` la: `tū` → `tū,`
    **Apply:** `1Chr.28.9` la: `perspicit:` → `perspicit;`
    **Apply:** `1Chr.28.9` la: `quæsīveris;` → `quæsīveris,`
    **Apply:** `1Chr.28.9` la: `tibi:` → `tibi;`
    **Apply:** `1Chr.28.9` la: `dēserueris;` → `dēserueris,`

327. **28:10** (punct) 2.4 no comma after ut before the nested cum clause
    **Apply:** `1Chr.28.10` la: `ut,` → `ut`

328. **28:11** (punct) 4B no commas in the short et … et genitive list
    **Apply:** `1Chr.28.11` la: `cellārum,` → `cellārum`
    **Apply:** `1Chr.28.11` la: `cubiculōrum,` → `cubiculōrum`

329. **28:13** (punct) 2.4 no comma before -que joining words
    **Apply:** `1Chr.28.13` la: `opus,` → `opus`

330. **28:14** (punct) 2.4 no comma between verb and its phrase, nor before et joining phrases
    **Apply:** `1Chr.28.14` la: `dedit,` → `dedit`
    **Apply:** `1Chr.28.14` la: `vāsa,` → `vāsa`

331. **28:17** (punct) 2.4 no comma before the phrase that modifies pondus
    **Apply:** `1Chr.28.17` la: `pondus,` → `pondus`

332. **28:20** (punct) 2.2 colon before nam → ;
    **Apply:** `1Chr.28.20` la: `præbē:` → `præbē;`

333. **29:1** (punct) 2.4 participle phrase marked off, no comma between subject and verb; 2.2 colon before enim → ;
    **Apply:** `1Chr.29.1` la: `Deinde` → `Deinde,`
    **Apply:** `1Chr.29.1` la: `loquēns` → `loquēns,`
    **Apply:** `1Chr.29.1` la: `Dāvīd,` → `Dāvīd`
    **Apply:** `1Chr.29.1` la: `opus:` → `opus;`

334. **29:2** (punct) 2.2 colon inside the list → ; (items with commas of their own)
    **Apply:** `1Chr.29.2` la: `opera:` → `opera;`

335. **29:6** (punct) 2.2 the gifts' list (29:7) is the verb's object: comma → colon before a list
    **Apply:** `1Chr.29.6` la: `templī,` → `templī:`

336. **29:8** (punct) 2.4 relative clause marked off on both sides (as 29:3)
    **Apply:** `1Chr.29.8` la: `Prætereā` → `Prætereā,`

337. **29:10** (punct) 2.1 the sentence ends; 29:11 begins a new one (comma splice)
    **Apply:** `1Chr.29.10` la: `nostrī,` → `nostrī.`

338. **29:11** (punct) 2.5 capital; 4B no commas in the et list; 2.2 colon → ; between parallel clauses; no comma before et joining nouns
    **Apply:** `1Chr.29.11` la: `tua est,` → `Tua est,`
    **Apply:** `1Chr.29.11` la: `magnitūdō,` → `magnitūdō`
    **Apply:** `1Chr.29.11` la: `potentia,` → `potentia`
    **Apply:** `1Chr.29.11` la: `majestās,` → `majestās`
    **Apply:** `1Chr.29.11` la: `dignitās,` → `dignitās`
    **Apply:** `1Chr.29.11` la: `auctōritās,` → `auctōritās;`
    **Apply:** `1Chr.29.11` la: `sunt:` → `sunt;`
    **Apply:** `1Chr.29.11` la: `rēgnum,` → `rēgnum`

339. **29:12** (punct) 2.2 colons → ; between parallel clauses; 4B no commas in et … et
    **Apply:** `1Chr.29.12` la: `proficīscuntur,` → `proficīscuntur`
    **Apply:** `1Chr.29.12` la: `glōria:` → `glōria;`
    **Apply:** `1Chr.29.12` la: `omnibus:` → `omnibus;`
    **Apply:** `1Chr.29.12` la: `potentia:` → `potentia;`
    **Apply:** `1Chr.29.12` la: `est,` → `est`
    **Apply:** `1Chr.29.12` la: `facere,` → `facere`

340. **29:13** (punct) 2.4 participle phrase marked off
    **Apply:** `1Chr.29.13` la: `celebrāmus` → `celebrāmus,`

341. **29:15** (punct) 2.4 no comma before et joining words, nor between est and its complement; 2.2 colon → ;
    **Apply:** `1Chr.29.15` la: `tē,` → `tē`
    **Apply:** `1Chr.29.15` la: `nostrī:` → `nostrī;`
    **Apply:** `1Chr.29.15` la: `ætās,` → `ætās`

342. **29:17** (punct) 2.4 no comma before et joining infinitives; colon after the cum clause → ,; 2.2 colon → ;
    **Apply:** `1Chr.29.17` la: `explōrāre,` → `explōrāre`
    **Apply:** `1Chr.29.17` la: `dēlectārī:` → `dēlectārī,`
    **Apply:** `1Chr.29.17` la: `contulī:` → `contulī;`

343. **29:20** (punct) 2.4 no comma between subject and verb (hæc locūtus fused at the head); 2.2 colon → ;
    **Apply:** `1Chr.29.20` la: `Dāvīd,` → `Dāvīd`
    **Apply:** `1Chr.29.20` la: `agerent:` → `agerent;`

344. **29:21** (punct) 2.2 verse-final colon where the narrative goes on → . (29:22 a new sentence)
    **Apply:** `1Chr.29.21` la: `nōmine:` → `nōmine.`

345. **29:23** (punct) 2.2 colon → ;
    **Apply:** `1Chr.29.23` la: `fēlīciter:` → `fēlīciter;`

346. **29:24** (punct) 2.2 colon → ;
    **Apply:** `1Chr.29.24` la: `mīlitēs:` → `mīlitēs;`

347. **29:28** (punct) 2.2 colon before the connecting relative's new main clause → ;
    **Apply:** `1Chr.29.28` la: `glōriæ:` → `glōriæ;`

348. **29:30** (punct) 2.4 no commas before atque/et joining nouns; 4B no comma in short tum … tum
    **Apply:** `1Chr.29.30` la: `rēgnō,` → `rēgnō`
    **Apply:** `1Chr.29.30` la: `potentiā,` → `potentiā`
    **Apply:** `1Chr.29.30` la: `Isrāēlītīs,` → `Isrāēlītīs`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

349. **9:10** (para) 2.7 paragraph at the priests (Latin turns; NRSVue)
    **Apply:** `1Chr.9.10` la: `\v 10` → `\p \v 10`

350. **14:3** (para) 2.7 \p: new topic (David's wives and children); NRSVue, and 2 Sam 5:13 audited
    **Apply:** `1Chr.14.3` la: `\v 3` → `\p \v 3`

351. **15:11** (para) 2.7 \p: from the list to David's charge (NRSVue)
    **Apply:** `1Chr.15.11` la: `\v 11` → `\p \v 11`

352. **24:7** (para) 2.7 the lots begin: Latin turns, NRSVue breaks here
    **Apply:** `1Chr.24.7` la: `\v 7` → `\p \v 7`

353. **25:9** (para) 2.7 the lots begin: Latin turns, NRSVue breaks here (as 24:7)
    **Apply:** `1Chr.25.9` la: `\v 9` → `\p \v 9`

## Edge cases, for Nathan

**Decision:** accept all (Nathan, 2026-12-15: "Accept them", on the recommendation below). Applied 2026-12-15.

Claude's recommendation (2026-12-15): accept all 81. Items 354–431 follow the rulings used in the audited books: paragraphs where the NRSVue breaks (the genealogies' sections, the heroes, the groups of 12), moved to the sentence's start where its break falls inside Castellio's; brackets round a relative clause or aside turned into commas, kept where commas would pile up (16:15, 17:7, 22:5, 26:10, 28:4); ruling 4B in the name lists (4:22, 4:28–31, 16:5); a new sentence after *inquit* (21:13, 21:17, 21:24, as 2 Sam 24 audited); stanza breaks in the psalm where a new sentence begins (16:19, 16:28). 4:20's comma between *Amnōn* and *Rinna* follows the Hebrew's two sons. 6:28's note: the BSB's footnote gives "Joel" to the Syriac and some Septuagint manuscripts, the Clementine has *Vasseni*, so *versiōnēs antīquæ* overstates; the reader's wording fits what was seen. At 17:18–19 and 17:21 the questions are closed where Castellio's subjunctive clauses end; 2 Sam 7:20 and 7:23 were punctuated otherwise in their audit, so accepting these makes the parallels differ in punctuation (not in words). Items 432–434 are three name forms the phase-2 harmonization missed (5:24 *Jiseis*, 7:32 *Japhlētum*, 23:9 *Simeis*); the printed text keeps 1738's forms.

Checked and left (no item): 2:40 printed *Seliumum* (the page, leaf 463 col 0 line 12, enlarged, prints it; a 1738 misprint kept in text/orig; the edited text already has *Sellumum*); 11:32, 11:35, 11:37 the 2 Samuel names (*Heddais*, *Sarari*, *Pharais*), the unifier's decisions of 2026-11-27, not reopened; 4:17–19 *Meredum/Maredus*, *Estemōæ/Asthamōa*, 15:24 *Sechenīās*, 15:13 *dēfectū vestrum*, 6:76 *quamque*, as printed. The 2:50 note's wording (it cites the Vulgate for *fīliī Hūris*, where the Clementine's *filii Caleb filii Hur* is ambiguous) is left for Nathan's later reading.

354. **1:5** (para) 2.7 new paragraph: the table of nations begins (NRSVue)
    **Apply:** `1Chr.1.5` la: `\v 5` → `\p \v 5`

355. **1:8** (para) 2.7 new paragraph: Ham's line (NRSVue)
    **Apply:** `1Chr.1.8` la: `\v 8` → `\p \v 8`

356. **1:17** (para,note) 2.7 new paragraph: Shem's line (NRSVue) [edge]; note before the comma, at its word [high]
    **Apply:** `1Chr.1.17` la: `\v 17` → `\p \v 17`
    **Apply:** `1Chr.1.17` la: `Arāmus,\f` → `Arāmus\f`
    **Apply:** `1Chr.1.17` la: `10:23).\f*` → `10:23).\f*,`

357. **1:24** (para,punct) 2.7 new paragraph: the line from Shem to Abraham (NRSVue) [edge]; verse-final colon in a running list → comma [high]
    **Apply:** `1Chr.1.24` la: `\v 24` → `\p \v 24`
    **Apply:** `1Chr.1.24` la: `Sala:` → `Sala,`

358. **1:34** (para) 2.7 paragraph moves from 1:35 to 1:34: Isaac's line begins (NRSVue; the Latin turns here)
    **Apply:** `1Chr.1.34` la: `\v 34` → `\p \v 34`

359. **1:35** (para) 2.7 paragraph moved to 1:34
    **Apply:** `1Chr.1.35` la: `\p \v 35` → `\v 35`

360. **1:51** (punct) 2.2 colon before the list of chiefs (hī … ducēs announces it)
    **Apply:** `1Chr.1.51` la: `Idūmæī,` → `Idūmæī:`

361. **2:3** (para,punct) 2.7 new paragraph: Judah's line (NRSVue) [edge]; 2.4 no comma between subject and complement [high]
    **Apply:** `1Chr.2.3` la: `\v 3` → `\p \v 3`
    **Apply:** `1Chr.2.3` la: `fīliī,` → `fīliī`

362. **2:6** (punct) 2.2 colon before a summary apposition → comma
    **Apply:** `1Chr.2.6` la: `Dara:` → `Dara,`

363. **2:9** (para) 2.7 new paragraph: Hezron's sons, the line to David (NRSVue)
    **Apply:** `1Chr.2.9` la: `\v 9` → `\p \v 9`

364. **2:18** (para,punct) 2.7 new paragraph: Caleb (NRSVue) [edge]; naming apposition without the unpaired comma (as 2:50 Cālēbus Hūris fīlius) [high]; colon → ; between main clauses [high]
    **Apply:** `1Chr.2.18` la: `\v 18 Cālēbus,` → `\p \v 18 Cālēbus`
    **Apply:** `1Chr.2.18` la: `Jerīōtham:` → `Jerīōtham;`

365. **2:21** (para,punct) 2.7 new paragraph: Hezron again, later (NRSVue) [edge]; 2.4 participle phrase annum agēns sexāgēsimum marked off [high]
    **Apply:** `1Chr.2.21` la: `\v 21` → `\p \v 21`
    **Apply:** `1Chr.2.21` la: `dūxerat` → `dūxerat,`

366. **2:50** (para,note) 2.7 new paragraph: Hur's line (NRSVue) [edge]; note before the comma, at its word [high]
    **Apply:** `1Chr.2.50` la: `\v 50` → `\p \v 50`
    **Apply:** `1Chr.2.50` la: `fīlius,\f` → `fīlius\f`
    **Apply:** `1Chr.2.50` la: `(2:19).\f*` → `(2:19).\f*,`

367. **4:2** (punct) 2.4 no comma between subject (Sōbālis fīlius Raiās) and verb [edge: Castellio may mean an elliptical "Raiās (erat), genuit"]
    **Apply:** `1Chr.4.2` la: `Raiās,` → `Raiās`

368. **4:20** (punct) 2.4 list without conjunction: comma between Amnōn and Rinna (Hebrew אַמְנוֹן וְרִנָּה, two sons; 1738 leaf 464 col 1 lines 64–65 prints no comma) [edge: the print's lack could be read as a construal]
    **Apply:** `1Chr.4.20` la: `Amnōn` → `Amnōn,`

369. **4:22** (punct) ruling 4B: et … et list of single names, no commas (relative clause still marked off) [edge: the list begins in 4:21 with long members]
    **Apply:** `1Chr.4.22` la: `Jōcīmum,` → `Jōcīmum`
    **Apply:** `1Chr.4.22` la: `Cōzēbam,` → `Cōzēbam`
    **Apply:** `1Chr.4.22` la: `Jōam,` → `Jōam`
    **Apply:** `1Chr.4.22` la: `Jasubilahemum,` → `Jasubilahemum`

370. **4:28** (punct) ruling 4B: et … et list of single names (4:28–31) without commas [edge: verse ends left bare]
    **Apply:** `1Chr.4.28` la: `Bersabam,` → `Bersabam`
    **Apply:** `1Chr.4.28` la: `Mōlādam,` → `Mōlādam`
    **Apply:** `1Chr.4.28` la: `Hasersūāl,` → `Hasersūāl`

371. **4:29** (punct) ruling 4B, as 4:28 [edge]
    **Apply:** `1Chr.4.29` la: `Bālam,` → `Bālam`
    **Apply:** `1Chr.4.29` la: `Āsem,` → `Āsem`
    **Apply:** `1Chr.4.29` la: `Eltōlad,` → `Eltōlad`

372. **4:30** (punct) ruling 4B, as 4:28 [edge]
    **Apply:** `1Chr.4.30` la: `Bethūl,` → `Bethūl`
    **Apply:** `1Chr.4.30` la: `Hormam,` → `Hormam`
    **Apply:** `1Chr.4.30` la: `Siceleg,` → `Siceleg`

373. **4:31** (punct) ruling 4B, as 4:28 [edge]
    **Apply:** `1Chr.4.31` la: `Bēthmarcābōtha,` → `Bēthmarcābōtha`
    **Apply:** `1Chr.4.31` la: `Hasersūsīmam,` → `Hasersūsīmam`
    **Apply:** `1Chr.4.31` la: `Bēthbireim,` → `Bēthbireim`

374. **4:34** (para) 2.7 new paragraph: the Simeonite princes and their migration (NRSVue breaks here)
    **Apply:** `1Chr.4.34` la: `\v 34` → `\p \v 34`

375. **4:41** (punct,note) 2.2 colon between main clauses → ; [high]; note was after the comma, now at its word with the comma gone [high]; 2.4 no comma before et joining the two objects or between object and verb (quæ exstābant fused with its antecedent) [edge]
    **Apply:** `1Chr.4.41` la: `rēgis:` → `rēgis;`
    **Apply:** `1Chr.4.41` la: `tabernācula,` → `tabernācula`
    **Apply:** `1Chr.4.41` la: `ædificia,\f` → `ædificia\f`

376. **5:13** (punct) verse-final colon before the relative clause of 5:14 → comma [high]; detached apposition familiārum patrēs closed by a comma [edge: or no commas, as a naming phrase]
    **Apply:** `1Chr.5.13` la: `patrēs` → `patrēs,`
    **Apply:** `1Chr.5.13` la: `Heber:` → `Heber,`

377. **5:22** (punct) 2.4 ablative absolute (with its aside) closed by a comma [edge: -que after a sentence-initial ablative absolute is awkward; see report]
    **Apply:** `1Chr.5.22` la: `est)` → `est),`

378. **5:25** (punct) verse-final colon closing the cum clause before the main clause (5:26) → comma [high]; brackets round a relative clause → commas [edge]
    **Apply:** `1Chr.5.25` la: `incolārum (quōs` → `incolārum, quōs`
    **Apply:** `1Chr.5.25` la: `vāstāverat)` → `vāstāverat,`
    **Apply:** `1Chr.5.25` la: `prōstituissent:` → `prōstituissent,`

379. **6:28** (punct,note) 2.4 no comma between verb and complement [high]; note: 'versiōnēs antīquæ' overstates: the Vulgate has 'Vasseni', Brenton's LXX Σανί; Joel is in the Syriac and some Greek MSS (NRSVue, BSB) [edge]
    **Apply:** `1Chr.6.28` la: `fuērunt,` → `fuērunt`
    **Apply:** `1Chr.6.28` la: `versiōnēs antīquæ` → `Syrus et Græcī quīdam cōdicēs`

380. **6:61** (para) 2.7 NRSVue breaks: the other families' allotments summarized
    **Apply:** `1Chr.6.61` la: `\v 61` → `\p \v 61`

381. **6:71** (para,punct) 2.7 NRSVue breaks at the Gershonites' towns [edge]; list pattern: no comma before the objects (as 6:70) [high]
    **Apply:** `1Chr.6.71` la: `\v 71` → `\p \v 71`
    **Apply:** `1Chr.6.71` la: `Manassis,` → `Manassis`

382. **6:77** (punct) verse-final comma → . : 6:78 opens a new member with 'autem' (Trāns …), verbless like 6:72, 74
    **Apply:** `1Chr.6.77` la: `pōmœriīs,` → `pōmœriīs.`

383. **6:78** (punct) capital after 6:77's new full stop [edge]; list pattern: no comma after 'ex tribū …' [high]
    **Apply:** `1Chr.6.78` la: `trāns` → `Trāns`
    **Apply:** `1Chr.6.78` la: `Rūbēnēnsī,` → `Rūbēnēnsī`

384. **7:40** (punct) edge: comma between the subject 'Hī omnēs Āsēre prōgnātī' and fuērunt removed (prōgnātī taken as 'descendants'; alternative: mark it off both sides, 'Hī omnēs, Āsēre prōgnātī, familiārum'); high: 2.4 relative clause marked off ('eōrum, quī')
    **Apply:** `1Chr.7.40` la: `prōgnātī,` → `prōgnātī`
    **Apply:** `1Chr.7.40` la: `eōrum` → `eōrum,`

385. **8:29** (para,note) high: note before the comma, at its word (note accurate, 9:35 has Jechīēl); edge: paragraph at the turn from Jerusalem to Gibeon (NRSVue 29; Castellio's ¶ at 33, which stays)
    **Apply:** `1Chr.8.29` la: `\v 29` → `\p \v 29`
    **Apply:** `1Chr.8.29` la: `Abīgabaōn,\f` → `Abīgabaōn\f`
    **Apply:** `1Chr.8.29` la: `(9:35).\f*` → `(9:35).\f*,`

386. **9:1** (punct) brackets round a quemadmodum clause the sentence could lose → commas (edge: brackets could stay as an aside)
    **Apply:** `1Chr.9.1` la: `recēnsītī (quemadmodum` → `recēnsītī, quemadmodum`
    **Apply:** `1Chr.9.1` la: `Jūdæōrum)` → `Jūdæōrum,`

387. **9:33** (para) 2.7 paragraph at the singers (NRSVue breaks; edge: a two-verse paragraph)
    **Apply:** `1Chr.9.33` la: `\v 33` → `\p \v 33`

388. **10:11** (punct) 2.2 verse-final colon closing the ablative absolute before profectī sunt (10:12) → ,; edge: the comma after audītō (kept as 1 Sam 31:11)
    **Apply:** `1Chr.10.11` la: `Palæstīnī:` → `Palæstīnī,`

389. **10:13** (para,punct) 2.7 paragraph at the verdict on Saul (NRSVue); 2.4 the contrast nōn Jōvæ closed by a comma (edge both)
    **Apply:** `1Chr.10.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Chr.10.13` la: `Jōvæ ōrāculum` → `Jōvæ, ōrāculum`

390. **11:4** (punct) 2.4 participle phrase (cum omnibus … adgressus Hierosolymam) marked off: comma after Deinde (edge: Deinde could stay bare)
    **Apply:** `1Chr.11.4` la: `Deinde` → `Deinde,`

391. **11:12** (para) 2.7 new hero, NRSVue breaks here (2 Sam 23:9 has none: edge)
    **Apply:** `1Chr.11.12` la: `\v 12` → `\p \v 12`

392. **11:15** (punct) 2.2 verse-final colon → , (cum clause runs on to the main clause in 16–17; edge: Hī trēs is left hanging, anacoluthon)
    **Apply:** `1Chr.11.15` la: `habentibus:` → `habentibus,`

393. **11:22** (para,punct) 2.7 new hero (NRSVue and 2 Sam 23:20 break here; edge); 2.4 apposition opened, no comma before et joining the two attributes (as 2 Sam 23:20)
    **Apply:** `1Chr.11.22` la: `\v 22` → `\p \v 22`
    **Apply:** `1Chr.11.22` la: `etiam` → `etiam,`
    **Apply:** `1Chr.11.22` la: `fortissimī,` → `fortissimī`

394. **12:8** (para,punct) 2.7 new group (the Gadites; NRSVue breaks; edge); 2.4 series A, B et C: no comma before et
    **Apply:** `1Chr.12.8` la: `\v 8` → `\p \v 8`
    **Apply:** `1Chr.12.8` la: `fortissimī,` → `fortissimī`
    **Apply:** `1Chr.12.8` la: `truculentiōrēs,` → `truculentiōrēs`

395. **12:18** (para,punct) change of speaker (Amasai answers David; NRSVue breaks); speech with inquit: colon → comma (ruling 2026-12-12), apposition marked off; colon inside the greeting → ;
    **Apply:** `1Chr.12.18` la: `\v 18` → `\p \v 18`
    **Apply:** `1Chr.12.18` la: `Amāsæus` → `Amāsæus,`
    **Apply:** `1Chr.12.18` la: `præditus:` → `præditus,`
    **Apply:** `1Chr.12.18` la: `comitātū:` → `comitātū;`

396. **12:19** (para,punct) 2.7 new group, after the narrative close of 12:18 (NRSVue breaks; edge); 2.2 colon → ; before the corrective quamquam
    **Apply:** `1Chr.12.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Chr.12.19` la: `comitārētur:` → `comitārētur;`

397. **12:40** (punct) ruling 4B tum … tum short list, apposition closed; series: no comma before et; comma after the bracket closes the postquam clause before 13:1's main clause (edge: the bracket kept, it holds a whole sentence)
    **Apply:** `1Chr.12.40` la: `Issāchariānī,` → `Issāchariānī`
    **Apply:** `1Chr.12.40` la: `Nephthālēnsēs` → `Nephthālēnsēs,`
    **Apply:** `1Chr.12.40` la: `mūlīs,` → `mūlīs`
    **Apply:** `1Chr.12.40` la: `Isrāēlītīs)` → `Isrāēlītīs),`

398. **13:3** (punct) brackets round a relative clause → commas (edge)
    **Apply:** `1Chr.13.3` la: `arcam (unde` → `arcam, unde`
    **Apply:** `1Chr.13.3` la: `petiimus)` → `petiimus,`

399. **15:2** (punct) 2.4 no comma before the infinitive or before quam; brackets round the quippe quōs clause → commas (edge), ; before it → ,; no comma before et joining two ad phrases; final colon → , (15:3's main verb follows)
    **Apply:** `1Chr.15.2` la: `esse,` → `esse`
    **Apply:** `1Chr.15.2` la: `ferre,` → `ferre`
    **Apply:** `1Chr.15.2` la: `Lēvītārum; (quippe` → `Lēvītārum, quippe`
    **Apply:** `1Chr.15.2` la: `arcam,` → `arcam`
    **Apply:** `1Chr.15.2` la: `ēlēgisset:)` → `ēlēgisset,`

400. **15:4** (punct) 2.2 colon before the list of 15:5–10 (verse had no mark; edge)
    **Apply:** `1Chr.15.4` la: `Lēvītās` → `Lēvītās:`

401. **15:16** (para) 2.7 \p: the singers appointed, a new command (NRSVue); edge, the present break at 15:14 stays
    **Apply:** `1Chr.15.16` la: `\v 16` → `\p \v 16`

402. **15:19** (para,punct) 2.7 \p: Castellio's own ¶ (1738), the instruments assigned (edge: NRSVue none); 2.4 no comma before the purpose phrase
    **Apply:** `1Chr.15.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Chr.15.19` la: `æreīs,` → `æreīs`

403. **16:5** (punct) ruling 4B: et … et names without commas; . → ; (edge): ūterentur is still the relative's subjunctive, so the sentence goes on
    **Apply:** `1Chr.16.5` la: `eō.` → `eō;`
    **Apply:** `1Chr.16.5` la: `autem,` → `autem`
    **Apply:** `1Chr.16.5` la: `Semīrāmōthus,` → `Semīrāmōthus`
    **Apply:** `1Chr.16.5` la: `Jehīēl,` → `Jehīēl`
    **Apply:** `1Chr.16.5` la: `Mathathīās,` → `Mathathīās`
    **Apply:** `1Chr.16.5` la: `Elīābus,` → `Elīābus`
    **Apply:** `1Chr.16.5` la: `Banaiās,` → `Banaiās`
    **Apply:** `1Chr.16.5` la: `Ōbēdedōmus,` → `Ōbēdedōmus`

404. **16:15** (punct) bracket kept (commas would pile up); the comma moves from before it to after it, before the relative quod of 16:16 (edge)
    **Apply:** `1Chr.16.15` la: `fœderis,` → `fœderis`
    **Apply:** `1Chr.16.15` la: `dēcrētæ)` → `dēcrētæ),`

405. **16:19** (para) stanza break (\b) where the NRSVue has one and a new sentence begins (edge)
    **Apply:** `1Chr.16.19` la: `\q1 \v 19` → `\b \q1 \v 19`

406. **16:28** (para) stanza break (\b) where the NRSVue has one and a new sentence begins (edge)
    **Apply:** `1Chr.16.28` la: `\q1 \v 28` → `\b \q1 \v 28`

407. **16:36** (para,punct) speech without inquit takes a colon (ruling 2026-12-12); \m → \p at the change of speaker (edge: NRSVue runs the line on as prose)
    **Apply:** `1Chr.16.36` la: `\m Tum` → `\p Tum`
    **Apply:** `1Chr.16.36` la: `respondit,` → `respondit:`

408. **17:7** (punct) paren: colon moved after the bracket as 2 Sam 7:8 audited (bracket kept, an aside); inside it colon leading into nothing → comma before the participle phrase; 2.4 participle phrase marked off
    **Apply:** `1Chr.17.7` la: `Jōva: (inquiēs:` → `Jōva (inquiēs,`
    **Apply:** `1Chr.17.7` la: `adloquēns)` → `adloquēns):`
    **Apply:** `1Chr.17.7` la: `tē ā` → `tē, ā`

409. **17:18** (punct) after ?: the quī clause (causal subjunctive, antecedent tē) belongs to the question → ? moved to the end of 17:19 (alternative: keep ? and capital Quī, as 2 Sam 7:20 Cum)
    **Apply:** `1Chr.17.18` la: `possit?` → `possit,`

410. **17:19** (punct) the question of 17:18 closes here (see 17:18)
    **Apply:** `1Chr.17.19` la: `repræsentārēs.` → `repræsentārēs?`

411. **17:21** (punct) after ?: the relative clause of characteristic (subjunctive) is part of the question, so the first ? → , and Castellio's second ? closes it; capital Quō after it; the full stop before Dum left the dum clause without a main clause → , (2 Sam 7:23 audited capitalised Quam instead)
    **Apply:** `1Chr.17.21` la: `cōnferenda?` → `cōnferenda,`
    **Apply:** `1Chr.17.21` la: `quō` → `Quō`
    **Apply:** `1Chr.17.21` la: `comparārēs. Dum` → `comparārēs, dum`

412. **20:2** (punct) paren: brackets round a relative clause → commas
    **Apply:** `1Chr.20.2` la: `(quam` → `quam`
    **Apply:** `1Chr.20.2` la: `reperit,)` → `reperit,`

413. **21:3** (para,punct) para: Joab answers David's speech (high); edge: colon → . with connecting Quī; ; before the main clause after the cum clause → ,; comma inside the gerund phrase dropped
    **Apply:** `1Chr.21.3` la: `\v 3` → `\p \v 3`
    **Apply:** `1Chr.21.3` la: `centuplicet: quī` → `centuplicet. Quī`
    **Apply:** `1Chr.21.3` la: `potestāte;` → `potestāte,`
    **Apply:** `1Chr.21.3` la: `quærendō,` → `quærendō`

414. **21:12** (punct) colons between the alternatives → , (edge: rule card says no comma before an, but three long members); no comma before et joining two infinitives
    **Apply:** `1Chr.21.12` la: `famem:` → `famem,`
    **Apply:** `1Chr.21.12` la: `superārī,` → `superārī`
    **Apply:** `1Chr.21.12` la: `comprehendī:` → `comprehendī,`

415. **21:13** (para,punct) para: David answers Gad (high, as 2 Sam 24:14); edge: new sentence after inquit, as 2 Sam 24:14 audited
    **Apply:** `1Chr.21.13` la: `\v 13` → `\p \v 13`
    **Apply:** `1Chr.21.13` la: `adloquēns, “malō` → `adloquēns. “Malō`

416. **21:17** (punct) 2.5 capitals after ? (both flags; Hæ as 2 Sam 24:17); edge: new sentence after inquit; no comma before -que joining two objects
    **Apply:** `1Chr.21.17` la: `inquit, “nōnne` → `inquit. “Nōnne`
    **Apply:** `1Chr.21.17` la: `hæ` → `Hæ`
    **Apply:** `1Chr.21.17` la: `ō Jōva` → `Ō Jōva`
    **Apply:** `1Chr.21.17` la: `manū,` → `manū`

417. **21:23** (para,punct) para: Arauna answers David (high); ruling 4B et … et short phrases; edge: colon before the summary omnia dō → ;
    **Apply:** `1Chr.21.23` la: `\v 23` → `\p \v 23`
    **Apply:** `1Chr.21.23` la: `victimās,` → `victimās`
    **Apply:** `1Chr.21.23` la: `ligna,` → `ligna`
    **Apply:** `1Chr.21.23` la: `fertum:` → `fertum;`

418. **21:24** (para,punct) para: David answers Arauna (high); edge: new sentence after inquit, the reason with enim a sentence of its own
    **Apply:** `1Chr.21.24` la: `\v 24` → `\p \v 24`
    **Apply:** `1Chr.21.24` la: `Araunæ, “neque` → `Araunæ. “Neque`

419. **22:4** (punct) colon before quippe with an ablative absolute (dependent) → , as 21:30 quippe … territus; edge
    **Apply:** `1Chr.22.4` la: `innumerābilem:` → `innumerābilem,`

420. **22:5** (punct) paren: brackets kept (commas would pile up); comma before the closing bracket dropped, as the audited books have none
    **Apply:** `1Chr.22.5` la: `celebrārētur,)` → `celebrārētur)`

421. **22:11** (punct) paren: brackets round the wish formula (an aside) → commas
    **Apply:** `1Chr.22.11` la: `(quod` → `quod`
    **Apply:** `1Chr.22.11` la: `Jōva)` → `Jōva,`

422. **23:22** (punct) 2.2 colon → ; (restriction/contrast; a colon of explanation also defensible)
    **Apply:** `1Chr.23.22` la: `fīliīs:` → `fīliīs;`

423. **23:25** (punct) paren: brackets round the quoniam clause → commas
    **Apply:** `1Chr.23.25` la: `(quoniam` → `quoniam`
    **Apply:** `1Chr.23.25` la: `perpetuō,)` → `perpetuō,`

424. **25:1** (punct) 2.4 no comma between the verb's phrase and its object fīliōs; the commas round the added subject et exercitūs ducēs kept (or drop both?)
    **Apply:** `1Chr.25.1` la: `ducēs` → `ducēs,`
    **Apply:** `1Chr.25.1` la: `obeundum,` → `obeundum`

425. **26:8** (punct) 2.4 no comma before -que joining subjects of one verb, nor before et joining the apposition's two adjectives (edge: the -que comma)
    **Apply:** `1Chr.26.8` la: `prōgnātī,` → `prōgnātī`
    **Apply:** `1Chr.26.8` la: `ēgregiī,` → `ēgregiī`

426. **26:10** (punct) paren flag: brackets kept (commas would pile up, sed inside the aside); the list comma moved after the bracket
    **Apply:** `1Chr.26.10` la: `prīmum,` → `prīmum`
    **Apply:** `1Chr.26.10` la: `prīncipātum)` → `prīncipātum),`

427. **27:2** (para) 2.7 the monthly list begins after the introduction (NRSVue breaks at 2); edge
    **Apply:** `1Chr.27.2` la: `\v 2` → `\p \v 2`

428. **28:4** (punct) paren flag: brackets kept (long aside with its own commas); ; before it and : inside it go, comma after it closes the relative before the main clause (28:5); no comma before acc. and inf.
    **Apply:** `1Chr.28.4` la: `perpetuum;` → `perpetuum`
    **Apply:** `1Chr.28.4` la: `eī,` → `eī`
    **Apply:** `1Chr.28.4` la: `cōnstituere:)` → `cōnstituere),`

429. **28:19** (punct,para) 2.4 no comma between the fronted object and the verb (high); para: NRSVue breaks at 19, the list ends and David's statement turns (edge)
    **Apply:** `1Chr.28.19` la: `\v 19` → `\p \v 19`
    **Apply:** `1Chr.28.19` la: `exemplar,` → `exemplar`

430. **29:3** (punct) paren flag: a short ut clause the sentence could lose; brackets → commas
    **Apply:** `1Chr.29.3` la: `(ut` → `ut`
    **Apply:** `1Chr.29.3` la: `animātus,)` → `animātus,`

431. **29:22** (punct,para) 2.5 capital after 29:21's full stop; no comma before et joining objects (high); para: NRSVue breaks inside 22 at Solomon's anointing, moved to the sentence's start (edge)
    **Apply:** `1Chr.29.22` la: `\v 22 eōque` → `\p \v 22 Eōque`
    **Apply:** `1Chr.29.22` la: `ducem,` → `ducem`

432. **5:24** (slip) S (Claude): *Iiseis* is the only consonantal initial I left in the edited text (Hebrew יִשְׁעִי, Yishi; 4:20 *Jeseis*, 4:42 *Jesis*); the i/j rule gives *Jiseis* (printed *Iiseis*, leaf 466 col 0 line 16, kept in text/orig) (edge: a name)
    **Apply:** `1Chr.5.24` la: `Iiseis` → `Jiseis`

433. **7:32** (slip) S (Claude): *Japhlethum* → *Japhlētum*: the decision for 7:33 *Japhlētus* (`data/decisions/1Chr.forms.tsv`) was made "as *Japhlētum* 7:32", but 7:32 kept the printed *Iaphlethum* (leaf 468 col 1 line 101); one man, one form (edge: a name)
    **Apply:** `1Chr.7.32` la: `Japhlethum` → `Japhlētum`

434. **23:9** (slip) S (Claude): *Semeis* → *Simeis*: 1738 prints *Semeis* at 23:7, 9 and 10 (leaf 483 col 1 lines 73–78); the unifier set 23:7 and 23:10 to *Simeis* (Gershon's son, `1Chr.forms.tsv`) and missed 23:9 (edge: a name)
    **Apply:** `1Chr.23.9` la: `Semeis` → `Simeis`
