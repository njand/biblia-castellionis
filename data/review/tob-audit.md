# Tob: the final audit's changes

Built by `python -m pipeline audit Tob --proposals` from the readers' verses (`data/review/audit/Tob/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:1** (form) Claude: S adparāvissem → apparāvissem (decision 37: ad- assimilated; Gaffiot apparō).
    **Apply:** `Tob.2.1` la: `adparāvissem,` → `apparāvissem,`

2. **12:24** (form) S/form: decision 37 assimilates appāreō (orthography.tsv adparuisse → apparuisse etc.; 12:23 appāruit); this form had no row
    **Apply:** `Tob.12.24` la: `adpāruisset,` → `appāruisset,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:10** (punct) 2.4 no comma after cum before the ablative absolute
    **Apply:** `Tob.1.10` la: `cum,` → `cum`

4. **1:12** (punct) 2.4 detached apposition marked off
    **Apply:** `Tob.1.12` la: `Jōva` → `Jōva,`

5. **1:16** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Tob.1.16` la: `et,` → `et`

6. **1:21** (punct) 2.4 ablative absolute and participle phrase marked off
    **Apply:** `Tob.1.21` la: `rē` → `rē,`
    **Apply:** `Tob.1.21` la: `mē Senacheribus` → `mē, Senacheribus`

7. **1:30** (punct) 2.4 ablative absolute marked off (rēgī is the dative of successit)
    **Apply:** `Tob.1.30` la: `Senacheribō` → `Senacheribō,`

8. **2:8** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Tob.2.8` la: `timēns` → `timēns,`

9. **2:12** (punct) 2.2 2:13 Aquicare … pāscente mē is a second ablative absolute, no sentence of its own: comma
    **Apply:** `Tob.2.12` la: `dolentibus.` → `dolentibus,`

10. **2:17** (punct) 2.2 ; before enim
    **Apply:** `Tob.2.17` la: `loquī,` → `loquī;`

11. **3:2** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.3.2` la: `ratiōnēs:` → `ratiōnēs;`

12. **3:6** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.3.6` la: `ēripe:` → `ēripe;`

13. **3:9** (para,punct) 2.7 the paragraph begins with the words introducing the new speaker (Sara), not after them; 2.4 no comma after et before cum
    **Apply:** `Tob.3.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Tob.3.9` la: `et, cum` → `et cum`

14. **3:14** (punct) 2.2 ; before enim
    **Apply:** `Tob.3.14` la: `reservēs:` → `reservēs;`

15. **3:15** (punct) 2.4 no comma after et before the sī clause
    **Apply:** `Tob.3.15` la: `et,` → `et`

16. **4:9** (punct) 2.4 no comma after et before the participle phrase
    **Apply:** `Tob.4.9` la: `et,` → `et`

17. **4:13** (punct) 2.4 ablative absolute after ut closed by a comma
    **Apply:** `Tob.4.13` la: `tuā flāgitium` → `tuā, flāgitium`

18. **4:16** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.4.16` la: `sinitō:` → `sinitō;`

19. **4:24** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.4.24` la: `habeō:` → `habeō;`

20. **5:2** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.5.2` la: `recuperāre:` → `recuperāre;`

21. **5:9** (para,punct) 2.7 change of speaker (Tobias); 2.2 colon before nam → ;
    **Apply:** `Tob.5.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Tob.5.9` la: `eō:` → `eō;`

22. **5:14** (para,punct) 2.7 change of speaker (Tobit); 2.4 no comma after ut before the participle phrase
    **Apply:** `Tob.5.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Tob.5.14` la: `ut,` → `ut`

23. **5:33** (para,punct) 2.7 change of speaker (Tobit); 2.2 colon before nam → ;
    **Apply:** `Tob.5.33` la: `\v 33` → `\p \v 33`
    **Apply:** `Tob.5.33` la: `soror:` → `soror;`

24. **6:5** (punct) 2.2 ; before enim
    **Apply:** `Tob.6.5` la: `repōnās:` → `repōnās;`

25. **6:8** (para,punct) 2.7 change of speaker (the angel); 2.2 ; before enim
    **Apply:** `Tob.6.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Tob.6.8` la: `spīritus,` → `spīritus;`

26. **6:12** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.6.12` la: `mātrimōnium:` → `mātrimōnium;`

27. **6:16** (punct) 2.4 no comma after ut before the adjective phrase
    **Apply:** `Tob.6.16` la: `ut,` → `ut`

28. **6:17** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Tob.6.17` la: `dūcere:` → `dūcere;`

29. **6:22** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.6.22` la: `abjice:` → `abjice;`

30. **7:6** (para,punct) 2.7 change of speaker (Raguel); 2.2 colon before nam (7:7) → ;
    **Apply:** `Tob.7.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Tob.7.6` la: `“fīlī:` → `“fīlī;`

31. **7:10** (punct) 2.4 no comma after et before the nē clause
    **Apply:** `Tob.7.10` la: `et, nē` → `et nē`

32. **8:1** (punct) 2.4 no comma after postquam before the ablative absolute
    **Apply:** `Tob.8.1` la: `Postquam,` → `Postquam`

33. **8:2** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Tob.8.2` la: `Raphaēlis` → `Raphaēlis,`

34. **8:12** (punct) 2.4 no comma after ut before the sī clause
    **Apply:** `Tob.8.12` la: `ut,` → `ut`

35. **9:8** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Tob.9.8` la: `mēnsæ` → `mēnsæ,`

36. **9:10** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.9.10` la: `operam:` → `operam;`

37. **10:8** (punct) 2.2 colon before nam (10:9, reported) → ;
    **Apply:** `Tob.10.8` la: `dīmittat:` → `dīmittat;`

38. **10:12** (punct) 2.4 participle phrase marked off
    **Apply:** `Tob.10.12` la: `Tōbīā` → `Tōbīā,`

39. **11:1** (punct) 2.4 participle phrase marked off
    **Apply:** `Tob.11.1` la: `Tōbīās` → `Tōbīās,`

40. **11:24** (punct) 2.4 detached apposition marked off
    **Apply:** `Tob.11.24` la: `Saræ` → `Saræ,`
    **Apply:** `Tob.11.24` la: `fīliæ` → `fīliæ,`

41. **11:27** (punct) 2.4 / ruling 4B: no comma in a short tum … tum list
    **Apply:** `Tob.11.27` la: `ipsī,` → `ipsī`

42. **12:18** (punct) 2.4 / ruling 4B: no comma in a short neque … neque pair
    **Apply:** `Tob.12.18` la: `comēssem,` → `comēssem`

43. **13:4** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.13.4` la: `præbēte:` → `præbēte;`

44. **13:5** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.13.5` la: `Dominum:` → `Dominum;`

45. **14:8** (punct) 2.4 participle phrase closed by a comma
    **Apply:** `Tob.14.8` la: `eōs` → `eōs,`

46. **14:12** (punct) 2.2 colon before nam → ;
    **Apply:** `Tob.14.12` la: `Nīnivē:` → `Nīnivē;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

47. **2:16** (para) 2.7 change of speaker (Tobit answers)
    **Apply:** `Tob.2.16` la: `sepeliēbās?”` → `sepeliēbās?” \p`

48. **2:19** (para) 2.7 change of speaker (Anna)
    **Apply:** `Tob.2.19` la: `\v 19` → `\p \v 19`

49. **2:20** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.2.20` la: `\v 20` → `\p \v 20`

50. **2:21** (para) 2.7 change of speaker (Anna)
    **Apply:** `Tob.2.21` la: `\v 21` → `\p \v 21`

51. **3:10** (para) 2.7 break moved to 3:9, before Sara's prayer is introduced (as 3:1 keeps Tobit's intro and prayer together)
    **Apply:** `Tob.3.10` la: `\p \v 10` → `\v 10`

52. **5:3** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.5.3` la: `\v 3` → `\p \v 3`

53. **5:7** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.5.7` la: `“adulēscēns?”` → `“adulēscēns?” \p`

54. **5:12** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.5.12` la: `\v 12` → `\p \v 12`

55. **5:13** (para) 2.7 change of speaker (the angel)
    **Apply:** `Tob.5.13` la: `\v 13` → `\p \v 13`

56. **5:15** (para) 2.7 change of speaker (the angel)
    **Apply:** `Tob.5.15` la: `\v 15` → `\p \v 15`

57. **5:18** (para) 2.7 changes of speaker (Tobit; the angel)
    **Apply:** `Tob.5.18` la: `\v 18` → `\p \v 18`
    **Apply:** `Tob.5.18` la: `cīvitātis?”` → `cīvitātis?” \p`

58. **5:20** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.5.20` la: `\v 20` → `\p \v 20`

59. **5:21** (para) 2.7 change of speaker (the angel)
    **Apply:** `Tob.5.21` la: `\v 21` → `\p \v 21`

60. **5:22** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.5.22` la: `\v 22` → `\p \v 22`

61. **5:29** (para) 2.7 change of speaker (the parents)
    **Apply:** `Tob.5.29` la: `ōsculātur.` → `ōsculātur. \p`

62. **6:4** (para) 2.7 change of speaker (the angel)
    **Apply:** `Tob.6.4` la: `\v 4` → `\p \v 4`

63. **6:7** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.6.7` la: `\v 7` → `\p \v 7`

64. **6:14** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.6.14` la: `\v 14` → `\p \v 14`

65. **7:3** (para) 2.7 changes of speaker (Edna; the travellers)
    **Apply:** `Tob.7.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Tob.7.3` la: `interrogāns.` → `interrogāns. \p`

66. **7:4** (para) 2.7 change of speaker (Edna); the one-word answers inside the verse left (see .md)
    **Apply:** `Tob.7.4` la: `\v 4` → `\p \v 4`

67. **7:5** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.7.5` la: `\v 5` → `\p \v 5`

68. **7:13** (para) 2.7 change of speaker (Raguel)
    **Apply:** `Tob.7.13` la: `\v 13` → `\p \v 13`

69. **7:16** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.7.16` la: `\v 16` → `\p \v 16`

70. **7:17** (para) 2.7 change of speaker (Raguel)
    **Apply:** `Tob.7.17` la: `\v 17` → `\p \v 17`

71. **8:10** (para) 2.7 change of speaker (Sara)
    **Apply:** `Tob.8.10` la: `incumbant.”` → `incumbant.” \p`

72. **10:4** (para) 2.7 change of speaker (Anna)
    **Apply:** `Tob.10.4` la: `\v 4` → `\p \v 4`

73. **11:8** (para) 2.7 change of speaker (the angel)
    **Apply:** `Tob.11.8` la: `\v 8` → `\p \v 8`

74. **12:2** (para) 2.7 change of speaker (Tobias)
    **Apply:** `Tob.12.2` la: `\v 2` → `\p \v 2`

75. **12:5** (para) 2.7 change of speaker (Tobit)
    **Apply:** `Tob.12.5` la: `\v 5` → `\p \v 5`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-18.

Recommendation: accept all 7: 1:23 a comma inside the ablative absolute; 5:8, 5:10, 5:17 and 5:26 a new sentence after *inquit*; 5:31 and 11:7 the bracketed *(inquit …)* written with commas, the usual speech tag (short asides, not the long parentheses decision 93 keeps; `text/orig/` keeps the brackets).

Words checked and kept: 12:24 *appāruisset* and, in Claude's row, 2:1 *apparāvissem* corrected (decision 37); the same leftover in eighteen verses of other books corrected by `adp-assimilation.md`. 9:9 *tē cum hōc virō* (1738 *te cum hoc viro*) kept as printed, though the sense may fit Sara. Left for Nathan's reading, no change: 1:25 a paragraph where the reply turns from reported to direct speech; 7:4 the one-word exchanges in one paragraph; 11:18 and 11:21 new speakers inside Castellio's 11:16–19 parenthesis. Claude's 2:1 row dropped the chapter's `\p`; restored by `tob-audit-p2-1.md`.

76. **1:23** (punct) 2.4 no comma inside the ablative absolute between its noun and the participle's phrase (edge: Castellio's comma)
    **Apply:** `Tob.1.23` la: `Isrāēlītīs,` → `Isrāēlītīs`

77. **5:8** (para,punct) 2.7 change of speaker (the angel); edge: new sentence after inquit, Possum complete
    **Apply:** `Tob.5.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Tob.5.8` la: `angelus, “equidem` → `angelus. “Equidem`

78. **5:10** (para,punct) 2.7 change of speaker (the angel); edge: new sentence after inquit, Ī properē complete
    **Apply:** `Tob.5.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Tob.5.10` la: `inquit, “ego` → `inquit. “Ego`

79. **5:17** (para,punct) 2.7 change of speaker (the angel); edge: new sentence after inquit (not a comma before nam)
    **Apply:** `Tob.5.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Tob.5.17` la: `angelus, “nam` → `angelus. “Nam`

80. **5:26** (para,punct) 2.7 change of speaker (the angel); edge: new sentence after inquit (not a comma before nam)
    **Apply:** `Tob.5.26` la: `\v 26` → `\p \v 26`
    **Apply:** `Tob.5.26` la: `inquit, “nam` → `inquit. “Nam`

81. **5:31** (quote,punct) edge: the bracketed inquit aside inside the speech set as the usual inquit phrase (short aside, not a mark of Castellio's)
    **Apply:** `Tob.5.31` la: `puerum (inquit` → `puerum,” inquit`
    **Apply:** `Tob.5.31` la: `adloquēns) āmandāre` → `adloquēns, “āmandāre`

82. **11:7** (quote,punct) edge: the bracketed inquit aside inside the speech set as the usual inquit phrase (as 5:31)
    **Apply:** `Tob.11.7` la: `Tōbīam (inquit` → `Tōbīam,” inquit`
    **Apply:** `Tob.11.7` la: `suō) advenientem` → `suō, “advenientem`
