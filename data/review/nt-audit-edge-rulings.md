# The New Testament audit: edge cases settled by Nathan's rulings

*2026-12-11.* The 721 edge cases of the NT audit (the "Edge cases, for Nathan" sections of `data/review/<book>-audit.md`)
sorted against Nathan's rulings of 2026-12-11. The rulings are 1 (a paragraph at each change of speaker), 2C (a single
TR-only word bracketed when it is a content word; verbs count, Nathan: "shouldn't *scrībō* count as a content word?",
and adjectives and adverbs with them), 3 (a semicolon or full stop before *nam*/*enim*), 4B (commas in short lists),
5A (no comma after a conjunction before a nested clause), 7C and 8. The sorting was done by an agent and checked by
Claude (`data/review/audit/edge-calls.tsv`, one row per item with its call and reason). The calls were:

- **accept**, the whole item (every part high or settled by a ruling);
- **split**, its good lines only;
- **speaker**, its non-paragraph lines (the break itself was placed by the speaker pass, `data/review/<book>-speakers.md`);
- **open**, the lines that stand as high-confidence on their own (the doubtful part waits for Nathan, decision 11);
- **reject**, nothing;
- **done**, applied earlier today.

Here: 314 items, 477 Apply lines. Not here: 38 rejected, 38 done, and the open parts of the open items.

**Decision:** accept (Nathan, 2026-12-11: rulings 1, 2C, 3, 4B, 5A on the NT audit; the high-confidence lines under the standing order of 2026-12-09, "Fix anything that you have high confidence in. Present only edge cases to me.")

## `1cor-audit.md`, edge cases

1. **1:2** (item 194, open, lines 1 of 2) open: verse-final colon before greeting; list semicolon high
    **Apply:** `1Cor.1.2` la: `sānctīs:` → `sānctīs;`
2. **5:4** (item 199, accept, whole) R2C: Chrīstī a name, Latin reads
    **Apply:** `1Cor.5.4` la: `Chrīstī,` → `[Chrīstī],`
    **Apply:** `1Cor.5.4` la: `Chrīstī potentiā,` → `[Chrīstī] potentiā,`
3. **5:5** (item 200, accept, whole) R2C: Jēsū a name
    **Apply:** `1Cor.5.5` la: `Jēsū.` → `[Jēsū].`
4. **6:19** (item 203, open, lines 1 of 2) open: ? moved to 6:20; no comma before acc.+inf. high
    **Apply:** `1Cor.6.19` la: `ignōrātis,` → `ignōrātis`
5. **8:7** (item 207, open, lines 2, 3 of 3) open: paragraph at topic turn (not speakers); comma and colon high
    **Apply:** `1Cor.8.7` la: `nōnnūllī` → `nōnnūllī,`
    **Apply:** `1Cor.8.7` la: `comedunt:` → `comedunt;`
6. **9:13** (item 208, open, lines 1 of 2) open: ? → ; ; no comma before acc.+inf. high
    **Apply:** `1Cor.9.13` la: `nescītis,` → `nescītis`
7. **10:5** (item 209, accept, whole) R3: colon → ; before enim
    **Apply:** `1Cor.10.5` la: `fuērunt:` → `fuērunt;`
8. **10:17** (item 210, accept, whole) R3: colon → ; before enim
    **Apply:** `1Cor.10.17` la: `sumus:` → `sumus;`
9. **11:4** (item 212, open, lines 2 of 2) open: marking off restrictive participle; no comma before aut high
    **Apply:** `1Cor.11.4` la: `supplicāns,` → `supplicāns`
10. **11:5** (item 213, open, lines 2, 3 of 3) open: as 11:4; colon → ; before nam settled by R3
    **Apply:** `1Cor.11.5` la: `supplicāns,` → `supplicāns`
    **Apply:** `1Cor.11.5` la: `turpificat:` → `turpificat;`
11. **12:4** (item 215, open, lines 2 of 2) open: paragraph at topic turn; verse-final colon high
    **Apply:** `1Cor.12.4` la: `Spīritus:` → `Spīritus.`
12. **12:12** (item 216, open, lines 1 of 2) open: colon → comma before sīc; cum-clause comma high
    **Apply:** `1Cor.12.12` la: `ūnīus` → `ūnīus,`
13. **13:11** (item 219, open, lines 2 of 2) open: paragraph removal at topic (not speakers); colon → ; before sed high
    **Apply:** `1Cor.13.11` la: `cōgitābam:` → `cōgitābam;`
14. **14:25** (item 220, open, lines 1, 3 of 3) open: sit → fit needs the 1573 page; colon and acc.+inf. comma high
    **Apply:** `1Cor.14.25` la: `perspicua:` → `perspicua;`
    **Apply:** `1Cor.14.25` la: `cōnfitēns,` → `cōnfitēns`
15. **15:36** (item 221, open, lines 2 of 2) open: colon after vocative; line 1 mixes it with relative comma; verse-final colon high
    **Apply:** `1Cor.15.36` la: `sit:` → `sit.`
16. **16:16** (item 224, open, lines 2, 3 of 3) open: Ut → ut; commas before et/-que joining datives high
    **Apply:** `1Cor.16.16` la: `tālibus,` → `tālibus`
    **Apply:** `1Cor.16.16` la: `adjuvantī,` → `adjuvantī`
17. **16:17** (item 225, open, lines 1 of 2) R4B removes comma in et Fortūnātī et Achaicī; verse-final colon → comma open
    **Apply:** `1Cor.16.17` la: `Fortūnātī,` → `Fortūnātī`

## `1john-audit.md`, edge cases

18. **5:7** (item 56, open, lines 1 of 2) open: colon inside bracketed passage; no comma before closing et high
    **Apply:** `1John.5.7` la: `Sermō,` → `Sermō`
19. **5:8** (item 57, open, lines 1, 2 of 3) R4B: Spīritus et aqua et sanguis, no commas; colon at bracket edge open
    **Apply:** `1John.5.8` la: `Spīritus,` → `Spīritus`
    **Apply:** `1John.5.8` la: `aqua,` → `aqua`
20. **5:18** (item 58, split, lines 1 of 2) note part done; colon → ; before nam by R3
    **Apply:** `1John.5.18` la: `peccāre:` → `peccāre;`

## `1pet-audit.md`, edge cases

21. **1:16** (item 56, open, lines 2 of 2) open: capital after 1:15; colon → ; before nam by R3
    **Apply:** `1Pet.1.16` la: `estōte:` → `estōte;`
22. **1:22** (item 57, accept, whole) R2C: pūrā an adjective, a content word (Claude, after Nathan's scrībō question); colon → ;
    **Apply:** `1Pet.1.22` la: `fictum:` → `fictum;`
    **Apply:** `1Pet.1.22` la: `pūrā` → `[pūrā]`
23. **3:17** (item 61, open, lines 1 of 2) open: verse-final colon → comma; no comma before quam high
    **Apply:** `1Pet.3.17` la: `patī,` → `patī`
24. **3:18** (item 62, open, lines 2 of 2) open: lowercase sīquidem with 3:17; verse-final colon → . high
    **Apply:** `1Pet.3.18` la: `revocātus:` → `revocātus.`
25. **4:11** (item 63, open, lines 1 of 2) open: colon → . before Āmēn; parallel sī clauses ; high
    **Apply:** `1Pet.4.11` la: `ōrācula:` → `ōrācula;`

## `1thess-audit.md`, edge cases

26. **1:5** (item 34, open, lines 2, 3 of 3) open: capital with 1:4; no commas before -que/et joining words high
    **Apply:** `1Thess.1.5` la: `potentiā,` → `potentiā`
    **Apply:** `1Thess.1.5` la: `Spīritū,` → `Spīritū`
27. **2:5** (item 35, open, lines 1, 3 of 3) open: comma before testis Deus; other two colons high
    **Apply:** `1Thess.2.5` la: `scītis:` → `scītis;`
    **Apply:** `1Thess.2.5` la: `Deus:` → `Deus.`
28. **2:19** (item 37, accept, whole) R2C: Chrīstō a name; rest high
    **Apply:** `1Thess.2.19` la: `est,` → `est`
    **Apply:** `1Thess.2.19` la: `lætitia,` → `lætitia`
    **Apply:** `1Thess.2.19` la: `nōnne` → `Nōnne`
    **Apply:** `1Thess.2.19` la: `Chrīstō,` → `[Chrīstō],`
29. **3:11** (item 38, accept, whole) R2C: Chrīstus a name; rest high
    **Apply:** `1Thess.3.11` la: `noster,` → `noster`
    **Apply:** `1Thess.3.11` la: `Chrīstus,` → `[Chrīstus]`
    **Apply:** `1Thess.3.11` la: `secundet:` → `secundet.`
30. **3:13** (item 39, accept, whole) R2C: Chrīstī a name; lowercase ut high
    **Apply:** `1Thess.3.13` la: `Ut` → `ut`
    **Apply:** `1Thess.3.13` la: `Chrīstī` → `[Chrīstī]`
31. **5:27** (item 43, accept, whole) R2C: sānctīs an adjective, a content word
    **Apply:** `1Thess.5.27` la: `sānctīs` → `[sānctīs]`

## `1tim-audit.md`, edge cases

32. **1:1** (item 54, accept, whole) R2C: Dominī a title; comma removal high
    **Apply:** `1Tim.1.1` la: `nostrī,` → `nostrī`
    **Apply:** `1Tim.1.1` la: `Dominī` → `[Dominī]`
33. **1:15** (item 58, open, lines 1 of 2) open: comma → colon before the saying; comma before et high
    **Apply:** `1Tim.1.15` la: `est,` → `est`
34. **2:3** (item 59, split, lines 2 of 2) R2C: enim a particle, not bracketed; comma before -que removal high
    **Apply:** `1Tim.2.3` la: `est,` → `est`
35. **2:6** (item 60, open, lines 1, 2 of 3) open: verse-final . → comma; colon → . and et comma high
    **Apply:** `1Tim.2.6` la: `dedit: quam` → `dedit. Quam`
    **Apply:** `1Tim.2.6` la: `sum,` → `sum`
36. **2:15** (item 62, split, lines 2, 3 of 3) R8: 1 Tim 2:15 note not to add; R4B removes et…et commas (short members)
    **Apply:** `1Tim.2.15` la: `fidē,` → `fidē`
    **Apply:** `1Tim.2.15` la: `cāritāte,` → `cāritāte`
37. **6:6** (item 63, open, lines 2 of 2) open: paragraph removal at topic; comma before et high
    **Apply:** `1Tim.6.6` la: `pietās,` → `pietās`

## `2cor-audit.md`, edge cases

38. **1:13** (item 109, open, lines 2 of 2) open: comma before comparative quam with a clause; colon → ; and ut spērō high
    **Apply:** `2Cor.1.13` la: `recognōscitis: et` → `recognōscitis; et,`
39. **1:15** (item 110, open, lines 2 of 2) open: paragraph at travel plan; colon → comma high
    **Apply:** `2Cor.1.15` la: `acciperētis:` → `acciperētis,`
40. **1:23** (item 111, open, lines 2, 3 of 3) open: paragraph at topic turn; comma and colon high
    **Apply:** `2Cor.1.23` la: `Deum,` → `Deum`
    **Apply:** `2Cor.1.23` la: `vēnisse:` → `vēnisse.`
41. **2:11** (item 113, open, lines 2 of 2) open: Nē → nē; colon → ; before nec enim by R3
    **Apply:** `2Cor.2.11` la: `Satanā:` → `Satanā;`
42. **3:1** (item 114, open, lines 2 of 2) open: parentheses → commas; vel comma high
    **Apply:** `2Cor.3.1` la: `vōs,` → `vōs`
43. **3:12** (item 115, open, lines 2 of 2) open: paragraph at veil section; colon → comma high
    **Apply:** `2Cor.3.12` la: `ūtimur:` → `ūtimur,`
44. **4:1** (item 116, open, lines 1, 4 of 4) open: parentheses → commas; participle comma and verse-final colon high
    **Apply:** `2Cor.4.1` la: `Proptereā` → `Proptereā,`
    **Apply:** `2Cor.4.1` la: `dēfetīscimur:` → `dēfetīscimur.`
45. **4:6** (item 117, accept, whole) R2C: Jēsū a name
    **Apply:** `2Cor.4.6` la: `Jēsū` → `[Jēsū]`
46. **4:9** (item 118, open, lines 1, 2 of 3) open: verse-final colon → comma; capital and colon high
    **Apply:** `2Cor.4.9` la: `Vexāmur,` → `vexāmur,`
    **Apply:** `2Cor.4.9` la: `dēserimur:` → `dēserimur;`
47. **4:14** (item 119, split, lines 1 of 2) R5A: no comma after ut, so line 2 (bracket + ut,) not kept though [Dominum] is R2C-good; line 1 high
    **Apply:** `2Cor.4.14` la: `scientēs,` → `scientēs`
48. **5:6** (item 120, open, lines 2 of 2) open: colon → ; ; acc.+inf. comma high
    **Apply:** `2Cor.5.6` la: `sciāmus, nōs` → `sciāmus nōs,`
49. **5:8** (item 122, open, lines 2 of 2) open: colon → comma; comma before et high
    **Apply:** `2Cor.5.8` la: `abesse,` → `abesse`
50. **8:6** (item 130, open, lines 1 of 2) open: verse-final colon → ; with utque; quemadmodum comma high
    **Apply:** `2Cor.8.6` la: `ille` → `ille,`
51. **8:7** (item 131, open, lines 2, 3, 4, 5 of 5) R4B removes commas in fidē et ōrātiōne et scientiā… (short); Utque lowercase open
    **Apply:** `2Cor.8.7` la: `fidē,` → `fidē`
    **Apply:** `2Cor.8.7` la: `ōrātiōne,` → `ōrātiōne`
    **Apply:** `2Cor.8.7` la: `scientiā,` → `scientiā`
    **Apply:** `2Cor.8.7` la: `studiō,` → `studiō`
52. **8:14** (item 132, open, lines 2 of 3) open: verse-final colon → comma; Sed lowercase tied to 8:13; colon before ut high
    **Apply:** `2Cor.8.14` la: `subvenīrī:` → `subvenīrī,`
53. **8:15** (item 133, open, lines 2 of 2) open: quemadmodum lowercase; colon → ; between lines high
    **Apply:** `2Cor.8.15` la: `habēbat:\qt*` → `habēbat;\qt*`
54. **8:19** (item 134, open, lines 1 of 2) open: verse-final colon → comma; -que comma high
    **Apply:** `2Cor.8.19` la: `glōriam,` → `glōriam`
55. **9:4** (item 137, accept, whole) R2C: glōriātiōnis a noun, Latin reads; Nē → nē high
    **Apply:** `2Cor.9.4` la: `Nē,` → `nē,`
    **Apply:** `2Cor.9.4` la: `glōriātiōnis` → `[glōriātiōnis]`
56. **9:5** (item 138, open, lines 1 of 2) open: colon → comma before sīc tamen; infinitive comma high
    **Apply:** `2Cor.9.5` la: `putāvī,` → `putāvī`
57. **10:12** (item 140, open, lines 2 of 2) open: paragraph at topic turn; -que comma high
    **Apply:** `2Cor.10.12` la: `mētīrī,` → `mētīrī`
58. **11:32** (item 145, split, lines 1 of 2) R2C (verbs allowed): but capere mē would not read without volēns; subject-verb comma high
    **Apply:** `2Cor.11.32` la: `Aretæ,` → `Aretæ`
59. **12:11** (item 147, accept, whole) R2C: three-word phrase bracketed as before; colon → ; high
    **Apply:** `2Cor.12.11` la: `quī` → `[quī`
    **Apply:** `2Cor.12.11` la: `sim:` → `sim];`
60. **13:4** (item 149, split, lines 2 of 2) R2C: sī a conjunction, not bracketed; colon → ; before sed high
    **Apply:** `2Cor.13.4` la: `sumus:` → `sumus;`
61. **13:5** (item 150, open, lines 1, 2 of 4) open: ? placement past nisi; the two colons high
    **Apply:** `2Cor.13.5` la: `præditī:` → `præditī;`
    **Apply:** `2Cor.13.5` la: `explōrāte: annōn` → `explōrāte. Annōn`
62. **13:9** (item 151, open, lines 1 of 2) R4B removes comma in et nōs dēbilēs et vōs fortēs; colon after hoc open
    **Apply:** `2Cor.13.9` la: `dēbilēs,` → `dēbilēs`
63. **13:14** (item 152, open, lines 2, 3 of 3) R4B removes commas (short phrases); paragraph for benediction open
    **Apply:** `2Cor.13.14` la: `grātia,` → `grātia`
    **Apply:** `2Cor.13.14` la: `amor,` → `amor`

## `2john-audit.md`, edge cases

64. **1:1** (item 3, open, lines 1, 2 of 3) open: verse-final . → comma; -que comma and colon high
    **Apply:** `2John.1.1` la: `dominæ,` → `dominæ`
    **Apply:** `2John.1.1` la: `amō:` → `amō,`

## `2pet-audit.md`, edge cases

65. **1:19** (item 23, open, lines 1 of 2) open: verse-final colon → comma; quod-clause comma high
    **Apply:** `2Pet.1.19` la: `facitis` → `facitis,`
66. **2:5** (item 26, open, lines 2, 3 of 4) open: Et → et and colon tied to protasis reading; apposition commas high
    **Apply:** `2Pet.2.5` la: `Nōā` → `Nōā,`
    **Apply:** `2Pet.2.5` la: `præcōne` → `præcōne,`
67. **3:3** (item 30, open, lines 1, 2 of 3) open: verse-final colon → comma; hoc and acc.+inf. comma high
    **Apply:** `2Pet.3.3` la: `Hoc` → `hoc`
    **Apply:** `2Pet.3.3` la: `scientēs,` → `scientēs`

## `2thess-audit.md`, edge cases

68. **2:3** (item 21, accept, whole) R3: colon → ; before nam
    **Apply:** `2Thess.2.3` la: `dēcipiat:` → `dēcipiat;`
69. **3:2** (item 22, accept, whole) R3: colon → ; before nec enim
    **Apply:** `2Thess.3.2` la: `hominibus:` → `hominibus;`

## `2tim-audit.md`, edge cases

70. **1:5** (item 37, open, lines 1 of 3) open: parentheses → commas; R5A forbids line 2's et, (comma after conjunction); Loide comma high
    **Apply:** `2Tim.1.5` la: `Loide,` → `Loide`
71. **2:23** (item 39, open, lines 2 of 2) open: parentheses → commas; verse-final colon high
    **Apply:** `2Tim.2.23` la: `gignant:` → `gignant,`
72. **3:1** (item 40, open, lines 2 of 2) open: comma → colon after illud; verse-final colon high
    **Apply:** `2Tim.3.1` la: `tempora:` → `tempora.`
73. **3:11** (item 43, open, lines 1, 2 of 3) open: . or ; before Ex quibus; relative-clause commas high
    **Apply:** `2Tim.3.11` la: `adversās:` → `adversās,`
    **Apply:** `2Tim.3.11` la: `Lystrīs:` → `Lystrīs,`
74. **4:1** (item 44, open, lines 1 of 2) open: verse-final comma → colon; et comma high
    **Apply:** `2Tim.4.1` la: `cōnspectū,` → `cōnspectū`

## `acts-audit.md`, edge cases

75. **2:22** (item 456, open, lines 2 of 2) open: paragraph at new section of one speech; ; → comma high
    **Apply:** `Acts.2.22` la: `scītis;` → `scītis,`
76. **4:34** (item 460, accept, whole) R3: colon → ; before nam
    **Apply:** `Acts.4.34` la: `egēnus:` → `egēnus;`
77. **5:26** (item 463, accept, whole) R3: colon → ; before enim; subject-verb comma high
    **Apply:** `Acts.5.26` la: `ministrīs,` → `ministrīs`
    **Apply:** `Acts.5.26` la: `vī:` → `vī;`
78. **7:17** (item 467, open, lines 2 of 2) open: paragraph at time turn within one speech; colon before dōnec high
    **Apply:** `Acts.7.17` la: `numerō:` → `numerō,`
79. **7:51** (item 470, open, lines 2 of 2) open: paragraph within one speech; vocative comma high
    **Apply:** `Acts.7.51` la: `incircumcīsī:` → `incircumcīsī,`
80. **7:52** (item 471, open, lines 2, 3 of 3) open: capital after ?; comma and verse-final colon high
    **Apply:** `Acts.7.52` la: `fuistis,` → `fuistis`
    **Apply:** `Acts.7.52` la: `interfectōrēs:` → `interfectōrēs.`
81. **8:14** (item 473, open, lines 2 of 2) open: paragraph at scene turn; acc.+inf. comma high
    **Apply:** `Acts.8.14` la: `apostolī,` → `apostolī`
82. **9:32** (item 475, open, lines 2 of 2) open: paragraph at episode turn; participle comma high
    **Apply:** `Acts.9.32` la: `Petrus` → `Petrus,`
83. **10:11** (item 477, accept, whole) R2C as corrected: ligātum a verb form (participle), Latin reads without it
    **Apply:** `Acts.10.11` la: `ligātum,` → `[ligātum,]`
84. **10:30** (item 478, open, lines 2 of 2) open: Nūdius form; colon before cum clause high
    **Apply:** `Acts.10.30` la: `supplicābam:` → `supplicābam,`
85. **13:27** (item 485, open, lines 1, 2, 5 of 5) open: parentheses → commas; subject comma, participle and verse-final colon high
    **Apply:** `Acts.13.27` la: `incolæ,` → `incolæ`
    **Apply:** `Acts.13.27` la: `magistrātūs` → `magistrātūs,`
    **Apply:** `Acts.13.27` la: `comprobārunt:` → `comprobārunt.`
86. **13:41** (item 486, open, lines 2 of 2) open: ! after vocative ō; colon → ; before nam by R3
    **Apply:** `Acts.13.41` la: `obtorpēscite:` → `obtorpēscite;`
87. **14:15** (item 488, open, lines 1, 2, 3, 4 of 5) R4B removes commas in et cælum et terram et mare (single words); verse-final colon → comma open
    **Apply:** `Acts.14.15` la: `nōs` → `Nōs`
    **Apply:** `Acts.14.15` la: `fēcit,` → `fēcit`
    **Apply:** `Acts.14.15` la: `terram,` → `terram`
    **Apply:** `Acts.14.15` la: `mare,` → `mare`
88. **15:16** (item 491, accept, whole) rule card: set-off Scripture in a speech opens “‘; colon before ut high
    **Apply:** `Acts.15.16` la: `‘Posteā` → `“‘Posteā`
    **Apply:** `Acts.15.16` la: `ērigam:\qt*` → `ērigam,\qt*`
89. **16:19** (item 492, open, lines 2 of 2) open: paragraph at scene turn; verse-final colon high
    **Apply:** `Acts.16.19` la: `magistrātūs:` → `magistrātūs.`
90. **17:25** (item 493, open, lines 1 of 2) open: verse-final colon → . (chain of cum clauses); colon before cum high
    **Apply:** `Acts.17.25` la: `egēnus:` → `egēnus,`
91. **17:26** (item 494, open, lines 1 of 2) open: verse-final colon → comma; et comma high
    **Apply:** `Acts.17.26` la: `temporibus,` → `temporibus`
92. **17:27** (item 495, open, lines 2 of 2) open: Ut → ut; ; → comma before quamquam high
    **Apply:** `Acts.17.27` la: `invenīrent;` → `invenīrent,`
93. **17:28** (item 496, open, lines 2, 3 of 3) R4B removes commas in et vīvāmus et moveāmur et sumus; Cum → cum open
    **Apply:** `Acts.17.28` la: `vīvāmus,` → `vīvāmus`
    **Apply:** `Acts.17.28` la: `moveāmur,` → `moveāmur`
94. **18:5** (item 497, open, lines 2 of 2) open: paragraph at scene turn; participle comma high
    **Apply:** `Acts.18.5` la: `Paulus` → `Paulus,`
95. **19:10** (item 498, accept, whole) R2C: Jēsū a name
    **Apply:** `Acts.19.10` la: `Jēsū` → `[Jēsū]`
96. **19:13** (item 500, open, lines 2 of 2) open: paragraph moved (topic); infinitive comma high
    **Apply:** `Acts.19.13` la: `obtestātōribus,` → `obtestātōribus`
97. **20:25** (item 502, open, lines 2 of 2) open: comma → colon after hoc; R2C [dīvīnum] an adjective, a content word: line 2 kept
    **Apply:** `Acts.20.25` la: `dīvīnum` → `[dīvīnum]`
98. **20:32** (item 503, accept, whole) R2C: frātrēs a noun, Latin reads; infinitive comma high
    **Apply:** `Acts.20.32` la: `frātrēs,` → `[frātrēs,]`
    **Apply:** `Acts.20.32` la: `exædificāre,` → `exædificāre`
99. **23:6** (item 513, open, lines 2, 3 of 3) open: paragraph at Paul's new move (same speaker as 23:5); comma and colon high
    **Apply:** `Acts.23.6` la: `Paulus,` → `Paulus`
    **Apply:** `Acts.23.6` la: `fīlius:` → `fīlius;`
100. **27:43** (item 525, open, lines 1 of 2) open: verse-final colon → .; participle comma high
    **Apply:** `Acts.27.43` la: `centuriō` → `centuriō,`

## `col-audit.md`, edge cases

101. **1:19** (item 33, open, lines 2 of 2) open: capital off; infinitive comma high
    **Apply:** `Col.1.19` la: `Patrī,` → `Patrī`
102. **2:2** (item 38, open, lines 2 of 2) open: Tum lowercase; colon → ; between tum clauses high
    **Apply:** `Col.2.2` la: `connexōrum:` → `connexōrum;`
103. **2:23** (item 41, open, lines 2 of 2) open: colon → . before quæ quidem; et comma high
    **Apply:** `Col.2.23` la: `modestiam,` → `modestiam`
104. **3:10** (item 42, open, lines 1 of 2) open: verse-final colon → .; capital off high
    **Apply:** `Col.3.10` la: `Indūtīque` → `indūtīque`
105. **3:16** (item 43, open, lines 2, 3, 4 of 4) open: comma before alius alium (apposition); -que/et commas and verse-final colon high
    **Apply:** `Col.3.16` la: `carminibus,` → `carminibus`
    **Apply:** `Col.3.16` la: `laudātiōnibus,` → `laudātiōnibus`
    **Apply:** `Col.3.16` la: `canentēs:` → `canentēs.`

## `eph-audit.md`, edge cases

106. **2:11** (item 50, open, lines 1 of 3) open: parentheses → commas; acc.+inf. comma high
    **Apply:** `Eph.2.11` la: `mementōte,` → `mementōte`
107. **4:9** (item 56, accept, whole) R2C: prius an adverb, a content word
    **Apply:** `Eph.4.9` la: `prius` → `[prius]`
108. **4:13** (item 57, open, lines 1 of 2) open: verse-final colon → . (hortatory); -que comma high
    **Apply:** `Eph.4.13` la: `fideī,` → `fideī`
109. **4:17** (item 60, accept, whole) R2C: cēterī an adjective, a content word
    **Apply:** `Eph.4.17` la: `cēterī` → `[cēterī]`
110. **5:3** (item 61, open, lines 2, 3, 4 of 4) open: paragraph at topic turn; aut commas and colon high
    **Apply:** `Eph.5.3` la: `obscēnitās,` → `obscēnitās`
    **Apply:** `Eph.5.3` la: `avāritia,` → `avāritia`
    **Apply:** `Eph.5.3` la: `decet:` → `decet;`
111. **5:4** (item 62, open, lines 2 of 3) open: Aut → aut (line 1 mixes it with a comma); colon → comma tied to it; aut comma high
    **Apply:** `Eph.5.4` la: `ōrātiō,` → `ōrātiō`
112. **5:5** (item 63, open, lines 2, 3 of 3) open: comma → colon after hoc; aut commas high
    **Apply:** `Eph.5.5` la: `scortātōrem,` → `scortātōrem`
    **Apply:** `Eph.5.5` la: `impūrum,` → `impūrum`
113. **5:18** (item 65, open, lines 2 of 2) open: Nēve → nēve; colon before sed high
    **Apply:** `Eph.5.18` la: `luxuria:` → `luxuria,`
114. **6:12** (item 66, accept, whole) R2C: two-word phrase hujus sæculī bracketed as before
    **Apply:** `Eph.6.12` la: `hujus sæculī,` → `[hujus sæculī],`

## `gal-audit.md`, edge cases

115. **3:2** (item 44, open, lines 1 of 2) open: ? → . (indirect question); comma before an high
    **Apply:** `Gal.3.2` la: `accēperītis,` → `accēperītis`
116. **3:12** (item 45, accept, whole) R2C: homō a noun, Latin reads
    **Apply:** `Gal.3.12` la: `homō` → `[homō]`
117. **4:7** (item 50, open, lines 1 of 2) open: comma after elliptic sī clause; colon → ; high
    **Apply:** `Gal.4.7` la: `fīlius:` → `fīlius;`
118. **4:20** (item 53, open, lines 2 of 2) open: lowercase with 4:19; -que comma high
    **Apply:** `Gal.4.20` la: `adesse,` → `adesse`
119. **5:21** (item 55, open, lines 1 of 4) open: colon → . and parentheses → commas; comma before closing et high
    **Apply:** `Gal.5.21` la: `cōmessātiōnēs,` → `cōmessātiōnēs`

## `heb-audit.md`, edge cases

120. **1:3** (item 118, split, lines 1 of 2) R2C: nostrōrum a pronoun, not bracketed; comma before et high
    **Apply:** `Heb.1.3` la: `splendor,` → `splendor`
121. **2:4** (item 119, accept, whole) R4B: short polysyndetic list (et mīrāculīs -que prōdigiīs et dōnātiōnibus), commas off
    **Apply:** `Heb.2.4` la: `mīrāculīs,` → `mīrāculīs`
    **Apply:** `Heb.2.4` la: `prōdigiīs,` → `prōdigiīs`
122. **8:11** (item 127, accept, whole) R3: inner colon → ; before nam; verse-final comma before quoniam high
    **Apply:** `Heb.8.11` la: `docēbunt:\qt*` → `docēbunt;\qt*`
    **Apply:** `Heb.8.11` la: `cognōscent:\qt*` → `cognōscent,\qt*`
123. **9:8** (item 129, open, lines 1 of 2) open: verse-final . → comma; colon → ; high
    **Apply:** `Heb.9.8` la: `habente:` → `habente;`
124. **10:25** (item 138, open, lines 2 of 2) open: nēve lowercase; colon before sed high
    **Apply:** `Heb.10.25` la: `nōnnūllī:` → `nōnnūllī,`
125. **10:39** (item 139, open, lines 2 of 2) open: paragraph at application; colon before sed high
    **Apply:** `Heb.10.39` la: `perniciem:` → `perniciem,`
126. **11:4** (item 140, open, lines 3 of 3) open: quam's commas (line 2 mixes it with the relative comma); colon → ; high
    **Apply:** `Heb.11.4` la: `Deō: et` → `Deō; et`
127. **13:9** (item 143, split, lines 1 of 2) R8: Heb 13:9 note not to add; infinitive comma high
    **Apply:** `Heb.13.9` la: `est,` → `est`

## `jas-audit.md`, edge cases

128. **1:15** (item 38, open, lines 1 of 2) open: comma off subject with bare participle; colon → ; high
    **Apply:** `Jas.1.15` la: `peccātum:` → `peccātum;`

## `john-audit.md`, edge cases

129. **1:32** (item 439, open, lines 2 of 2) open: paragraph removal within John's own testimony (no speaker change); colon before speech high
    **Apply:** `John.1.32` la: `Jōhannēs.` → `Jōhannēs:`
130. **1:51** (item 441, open, lines 1, 2 of 3) open: comma before et joining objects; infinitive and ut commas high
    **Apply:** `John.1.51` la: `cōnfirmō,` → `cōnfirmō`
    **Apply:** `John.1.51` la: `esse` → `esse,`
131. **2:6** (item 442, open, lines 2 of 2) open: paragraph removal in one scene, no speaker; soft hyphen high
    **Apply:** `John.2.6` la: `ter­nārumve` → `ternārumve`
132. **2:9** (item 443, open, lines 2 of 2) open: paragraph removal, narrative; indirect question comma high
    **Apply:** `John.2.9` la: `ignārus` → `ignārus,`
133. **2:15** (item 444, open, lines 1 of 3) open: comma moved fānō → bovēs; ablative absolute comma high
    **Apply:** `John.2.15` la: `scuticā` → `scuticā,`
134. **3:11** (item 445, open, lines 2 of 2) open: paragraph inside Jesus' own speech, not a speaker change; colon high
    **Apply:** `John.3.11` la: `cōnfirmō, nōs` → `cōnfirmō: nōs,`
135. **3:34** (item 447, open, lines 2 of 2) open: capital off with 3:33; relative comma high
    **Apply:** `John.3.34` la: `is` → `is,`
136. **5:4** (item 450, open, lines 1 of 1) open: postquam with no verb; colon → ; high
    **Apply:** `John.5.4` la: `turbābat:` → `turbābat;`
137. **5:19** (item 451, open, lines 1 of 3) open: the two colons; paragraph at discourse high
    **Apply:** `John.5.19` la: `\v 19` → `\p \v 19`
138. **6:9** (item 452, open, lines 1, 2 of 3) open: tamen → tam (1573 prints tamen); comma and colon high
    **Apply:** `John.6.9` la: `hordeāceōs,` → `hordeāceōs`
    **Apply:** `John.6.9` la: `piscēs:` → `piscēs,`
139. **7:39** (item 453, accept, whole) R2C: Sānctus part of the title Spīritus Sānctus
    **Apply:** `John.7.39` la: `Sānctus,` → `[Sānctus],`
140. **7:41** (item 454, open, lines 1 of 2) open: verse-final colon → comma; colon between parties high
    **Apply:** `John.7.41` la: `Chrīstum:` → `Chrīstum;`
141. **7:42** (item 455, open, lines 2, 3 of 5) open: capital with 7:41 and parentheses → commas; acc.+inf. commas high
    **Apply:** `John.7.42` la: `habērētur,` → `habērētur`
    **Apply:** `John.7.42` la: `sēmine,` → `sēmine`
142. **7:45** (item 456, open, lines 2 of 2) open: capital Pontificēs; indirect question comma high
    **Apply:** `John.7.45` la: `illīs` → `illīs,`
143. **8:28** (item 459, open, lines 1 of 3) open: inner and verse-final colons → comma; acc.+inf. comma high
    **Apply:** `John.8.28` la: `intellegētis,` → `intellegētis`
144. **8:29** (item 460, open, lines 2, 3, 4 of 4) open: lowercase eumque with 8:28; R2C allows [Pater] (noun); relative commas high
    **Apply:** `John.8.29` la: `Pater,` → `[Pater],`
    **Apply:** `John.8.29` la: `semper` → `semper,`
    **Apply:** `John.8.29` la: `sint` → `sint,`
145. **11:57** (item 466, split, lines 1 of 3) R5A: no comma after ut, none after scīret (ruling's own example); lowercase pontificēs high
    **Apply:** `John.11.57` la: `Pontificēs` → `pontificēs`
146. **13:20** (item 467, open, lines 2, 3, 4, 5 of 5) open: dīcō, → dīcō:; relative commas and colon → ; high
    **Apply:** `John.13.20` la: `eum quem` → `eum, quem`
    **Apply:** `John.13.20` la: `mīserō` → `mīserō,`
    **Apply:** `John.13.20` la: `accipit:` → `accipit;`
    **Apply:** `John.13.20` la: `accipit quī` → `accipit, quī`
147. **14:5** (item 468, split, lines 2, 3, 4 of 4) R1: Thomas's reply keeps its paragraph; vocative, indirect question, ; commas high
    **Apply:** `John.14.5` la: `“Domine nescīmus` → `“Domine, nescīmus,`
    **Apply:** `John.14.5` la: `proficīscāris,` → `proficīscāris;`
    **Apply:** `John.14.5` la: `abest` → `abest,`
148. **14:16** (item 470, open, lines 1 of 2) open: verse-final . → comma; vērē as 1573 prints high
    **Apply:** `John.14.16` la: `vērō` → `vērē`
149. **15:26** (item 471, open, lines 2 of 2) open: paragraph within Jesus' speech; verse-final colon high
    **Apply:** `John.15.26` la: `testābitur:` → `testābitur.`
150. **16:17** (item 474, open, lines 1 of 2) open: one question, internal ? → comma; acc.+inf. comma high
    **Apply:** `John.16.17` la: `dīcit,` → `dīcit`
151. **16:25** (item 475, open, lines 2 of 2) open: paragraph within one speech; colon → ; high
    **Apply:** `John.16.25` la: `sum:` → `sum;`
152. **17:12** (item 477, split, lines 1, 2, 4 of 4) R2C: phrase in mundō bracketed; R5A forbids line 3's ut, ; colon and closing comma high
    **Apply:** `John.17.12` la: `in mundō` → `[in mundō]`
    **Apply:** `John.17.12` la: `custōdīvī:` → `custōdīvī;`
    **Apply:** `John.17.12` la: `est` → `est,`
153. **17:21** (item 478, accept, whole) R2C: ūnum a numeral, Latin reads; lowercase, vocative and comma high
    **Apply:** `John.17.21` la: `Ut` → `ut`
    **Apply:** `John.17.21` la: `tū Pater` → `tū, Pater,`
    **Apply:** `John.17.21` la: `ūnum:` → `[ūnum],`
154. **17:25** (item 480, open, lines 2 of 2) open: paragraph within the prayer; colon → ; high
    **Apply:** `John.17.25` la: `nōvit:` → `nōvit;`
155. **18:12** (item 481, open, lines 2, 3, 4 of 4) open: paragraph at scene turn; subject commas high
    **Apply:** `John.18.12` la: `cohors,` → `cohors`
    **Apply:** `John.18.12` la: `tribūnus,` → `tribūnus`
    **Apply:** `John.18.12` la: `ministrī,` → `ministrī`
156. **18:33** (item 482, open, lines 2 of 2) open: paragraph at scene turn; participle comma high
    **Apply:** `John.18.33` la: `Pīlātus` → `Pīlātus,`
157. **19:6** (item 484, split, lines 2, 3 of 3) R1: the cry answers Pilate, break kept; ablative absolute commas high
    **Apply:** `John.19.6` la: `ministrī` → `ministrī,`
    **Apply:** `John.19.6` la: `vīsō` → `vīsō,`
158. **19:24** (item 487, open, lines 1, 3 of 3) open: colon → comma before ut; acc.+inf. and relative commas high
    **Apply:** `John.19.24` la: `sēsē,` → `sēsē`
    **Apply:** `John.19.24` la: `fieret` → `fieret,`
159. **19:35** (item 488, open, lines 1, 2 of 3) open: colon → ; ; relative commas high
    **Apply:** `John.19.35` la: `idem` → `idem,`
    **Apply:** `John.19.35` la: `vīdit` → `vīdit,`
160. **20:31** (item 490, open, lines 2, 3 of 3) open: apposition comma after Chrīstum; colon before utque and participle comma high
    **Apply:** `John.20.31` la: `Fīlium:` → `Fīlium,`
    **Apply:** `John.20.31` la: `crēdentēs,` → `crēdentēs`
161. **21:9** (item 491, open, lines 2, 3 of 3) R4B removes commas in prūnās et piscem… et pānem (short); paragraph at scene turn open
    **Apply:** `John.21.9` la: `prūnās,` → `prūnās`
    **Apply:** `John.21.9` la: `impositum,` → `impositum`
162. **21:23** (item 492, open, lines 2 of 2) open: comma/colon order before the quotation; dōnec comma high
    **Apply:** `John.21.23` la: `manēre` → `manēre,`

## `luke-audit.md`, edge cases

163. **1:20** (item 442, open, lines 2, 3 of 3) open: comma → colon after hoc; et and dōnec commas high
    **Apply:** `Luke.1.20` la: `mūtum,` → `mūtum`
    **Apply:** `Luke.1.20` la: `impotem` → `impotem,`
164. **2:6** (item 446, split, lines 2 of 2) R5A: no comma after ut before dum clause (line 1 rejected); ablative absolute comma kept
    **Apply:** `Luke.2.6` la: `illa` → `illa,`
165. **2:40** (item 450, accept, whole) R2C: spīritū a noun, Latin reads
    **Apply:** `Luke.2.40` la: `spīritū` → `[spīritū]`
166. **4:23** (item 457, split, lines 2 of 2) R1: Jesus answers the crowd, break kept; vocative comma high
    **Apply:** `Luke.4.23` la: `‘Medice` → `‘Medice,`
167. **6:45** (item 469, accept, whole) R2C: two-word phrase suī cordis bracketed as before
    **Apply:** `Luke.6.45` la: `malā suī cordis` → `malā [suī cordis]`
168. **7:19** (item 470, open, lines 2 of 2) open: participle-phrase comma; relative comma high
    **Apply:** `Luke.7.19` la: `es quī` → `es, quī`
169. **7:38** (item 471, open, lines 1, 2, 3 of 4) R4B: short polysyndetic infinitives lose commas; verse-final comma → . open
    **Apply:** `Luke.7.38` la: `rigāre,` → `rigāre`
    **Apply:** `Luke.7.38` la: `abstergēre,` → `abstergēre`
    **Apply:** `Luke.7.38` la: `deōsculārī,` → `deōsculārī`
170. **7:43** (item 475, split, lines 2 of 3) R1: answers keep their breaks (lines 1, 3); opīnor commas high
    **Apply:** `Luke.7.43` la: `“Is` → `“Is,`
171. **7:47** (item 476, open, lines 2 of 2) open: acc.+inf. comma after habētō; quoniam comma high
    **Apply:** `Luke.7.47` la: `ignōscī` → `ignōscī,`
172. **8:39** (item 480, split, lines 2, 3, 4 of 4) R5A: no comma after et (line 1 rejected); Deus, closes per the ruling's example; indirect question commas
    **Apply:** `Luke.8.39` la: `Deus` → `Deus,`
    **Apply:** `Luke.8.39` la: `oppidō` → `oppidō,`
    **Apply:** `Luke.8.39` la: `fēcisset` → `fēcisset,`
173. **8:45** (item 481, split, lines 2 of 2) R1: Peter's answer keeps its break; indirect question comma high
    **Apply:** `Luke.8.45` la: `quæris` → `quæris,`
174. **8:49** (item 484, open, lines 1 of 2) open: verse-final comma → .; relative comma high
    **Apply:** `Luke.8.49` la: `esse quod` → `esse, quod`
175. **9:13** (item 486, split, lines 3, 4 of 4) R1: breaks before replies kept (lines 1, 2); et comma and populus short o kept
    **Apply:** `Luke.9.13` la: `pānēs,` → `pānēs`
    **Apply:** `Luke.9.13` la: `pōpulum` → `populum`
176. **9:14** (item 487, open, lines 2 of 2) open: break before reported command (not dialogue); jussit, ut high
    **Apply:** `Luke.9.14` la: `jussit` → `jussit,`
177. **9:27** (item 490, open, lines 2 of 2) open: comma → colon after Hoc; relative comma high
    **Apply:** `Luke.9.27` la: `eōrum` → `eōrum,`
178. **9:58** (item 493, split, lines 2 of 2) R1: the answer keeps its break; relative comma high
    **Apply:** `Luke.9.58` la: `habet` → `habet,`
179. **9:59** (item 494, split, lines 2 of 2) R1: the answer keeps its break; ut comma high
    **Apply:** `Luke.9.59` la: `mihi` → `mihi,`
180. **12:39** (item 499, open, lines 2 of 2) open: paragraph at new illustration; indirect question comma high
    **Apply:** `Luke.12.39` la: `paterfamiliās` → `paterfamiliās,`
181. **12:45** (item 500, open, lines 1, 2, 4, 5 of 5) open: pulsāre epulārīque unbroken; other commas and verse-final comma high (R4B for et pōtāre et inēbriārī)
    **Apply:** `Luke.12.45` la: `suō,` → `suō`
    **Apply:** `Luke.12.45` la: `famulōs,` → `famulōs`
    **Apply:** `Luke.12.45` la: `pōtāre,` → `pōtāre`
    **Apply:** `Luke.12.45` la: `inēbriārī.` → `inēbriārī,`
182. **13:27** (item 505, speaker, lines 2 of 2) R1: nested dialogue inside the parable; ! → . after command high
    **Apply:** `Luke.13.27` la: `maleficī!’` → `maleficī.’`
183. **13:32** (item 506, split, lines 2 of 2) R1: answer to the Pharisees keeps its break; acc.+inf. comma high
    **Apply:** `Luke.13.32` la: `vulpī,` → `vulpī`
184. **13:35** (item 508, accept, whole) R2C as corrected: dēserta a verb form (participle), domus vestra reads without it
    **Apply:** `Luke.13.35` la: `dēserta` → `[dēserta]`
185. **15:18** (item 511, open, lines 1 of 2) R4B removes comma in et in cælum et adversum tē; verse-final colon → comma open
    **Apply:** `Luke.15.18` la: `cælum,` → `cælum`
186. **15:19** (item 512, open, lines 2 of 3) open: ita lowercase and colon → .; dignus, quī high
    **Apply:** `Luke.15.19` la: `dignus` → `dignus,`
187. **16:4** (item 513, accept, whole) R5A settles the no-comma-after-ut edge; the two commas high
    **Apply:** `Luke.16.4` la: `Sciō` → `Sciō,`
    **Apply:** `Luke.16.4` la: `sint` → `sint,`
188. **17:8** (item 515, open, lines 1, 2 of 3) open: ? after the quotation; comma and colon high
    **Apply:** `Luke.17.8` la: `‘Parā` → `‘Parā,`
    **Apply:** `Luke.17.8` la: `biberō:` → `biberō;`
189. **18:11** (item 516, open, lines 1 of 2) open: colon → comma before aut etiam; vocative comma high
    **Apply:** `Luke.18.11` la: `‘Deus` → `‘Deus,`
190. **19:4** (item 517, accept, whole) R3: colon → ; before nam
    **Apply:** `Luke.19.4` la: `vidēret:` → `vidēret;`
191. **19:5** (item 518, accept, whole) R3: colon → ; before enim
    **Apply:** `Luke.19.5` la: `properē:` → `properē;`
192. **19:29** (item 521, open, lines 2 of 2) open: paragraph at new place; relative comma high
    **Apply:** `Luke.19.29` la: `montem` → `montem,`
193. **19:47** (item 524, open, lines 2 of 2) open: paragraph at summary; verse-final colon high
    **Apply:** `Luke.19.47` la: `prīmāriī:` → `prīmāriī.`
194. **20:6** (item 525, accept, whole) R3: colon → ; before enim; acc.+inf. comma high
    **Apply:** `Luke.20.6` la: `lapidābit:` → `lapidābit;`
    **Apply:** `Luke.20.6` la: `eī,` → `eī`
195. **20:14** (item 526, open, lines 1 of 2) open: colon → ; (consequence); bare ablative absolute comma high
    **Apply:** `Luke.20.14` la: `vīsō,` → `vīsō`
196. **20:23** (item 528, open, lines 1 of 2) open: colon before bracket removed; participle comma high
    **Apply:** `Luke.20.23` la: `ille` → `ille,`
197. **21:8** (item 531, split, lines 1 of 2) R8: Luke 21:8 note not to add; colon → ; kept
    **Apply:** `Luke.21.8` la: `dīcant:` → `dīcant;`
198. **21:9** (item 532, accept, whole) R3: colon → ; before enim; rule card: speech running into a paragraph with its own inquit leaves ” off
    **Apply:** `Luke.21.9` la: `expavēscere:` → `expavēscere;`
    **Apply:** `Luke.21.9` la: `fierī:` → `fierī,`
    **Apply:** `Luke.21.9` la: `erit.”` → `erit.`
199. **21:12** (item 533, open, lines 2 of 2) open: paragraph within one speech; verse-final colon high
    **Apply:** `Luke.21.12` la: `perdūcēminī:` → `perdūcēminī.`
200. **21:26** (item 534, accept, whole) R3: colon → ; before nam
    **Apply:** `Luke.21.26` la: `exanimentur:` → `exanimentur;`
201. **21:37** (item 536, open, lines 2 of 2) open: paragraph at narrative summary; colon → ; high
    **Apply:** `Luke.21.37` la: `fānō:` → `fānō;`
202. **22:31** (item 540, accept, whole) R2C: speech introduction is a phrase, bracketed as before
    **Apply:** `Luke.22.31` la: `Dīxit` → `[Dīxit`
    **Apply:** `Luke.22.31` la: `Dominus:` → `Dominus:]`
203. **23:8** (item 543, open, lines 1 of 3) open: parentheses → commas; ablative absolute comma high
    **Apply:** `Luke.23.8` la: `Hērōdēs` → `Hērōdēs,`
204. **23:35** (item 545, accept, whole) R2C: two-word phrase cum iīs bracketed as before
    **Apply:** `Luke.23.35` la: `cum iīs` → `[cum iīs]`
205. **23:42** (item 547, accept, whole) R2C: Domine a title, Latin reads
    **Apply:** `Luke.23.42` la: `meī, Domine,”` → `meī[, Domine],”`
206. **24:3** (item 549, accept, whole) R2C: two-word phrase Dominī Jēsū bracketed as before; verse-final colon high
    **Apply:** `Luke.24.3` la: `Dominī Jēsū` → `[Dominī Jēsū]`
    **Apply:** `Luke.24.3` la: `invēnērunt:` → `invēnērunt.`
207. **24:5** (item 550, open, lines 1 of 2) open: capital after ?; et comma high
    **Apply:** `Luke.24.5` la: `perterritās,` → `perterritās`
208. **24:44** (item 552, open, lines 2, 3, 4 of 4) open: paragraph at Jesus' new speech (same speaker, no exchange); commas high
    **Apply:** `Luke.24.44` la: `sunt` → `sunt,`
    **Apply:** `Luke.24.44` la: `lēge, Vātibusque,` → `lēge Vātibusque`
    **Apply:** `Luke.24.44` la: `Psalmīs,` → `Psalmīs`

## `mark-audit.md`, edge cases

209. **1:1** (item 303, accept, whole) R2C: two-word phrase Deī Fīliī bracketed as before
    **Apply:** `Mark.1.1` la: `Deī Fīliī,` → `[Deī Fīliī],`
210. **1:24** (item 304, open, lines 2 of 2) open: Heu! and capital; indirect question comma high
    **Apply:** `Mark.1.24` la: `tē` → `tē,`
211. **5:11** (item 305, open, lines 2 of 2) open: break removal at narrative between the demon's speeches (no speaker change); relative comma high
    **Apply:** `Mark.5.11` la: `ingēns` → `ingēns,`
212. **5:40** (item 308, open, lines 2 of 2) open: inner break removal at narrative, not a speaker change; ubi comma high
    **Apply:** `Mark.5.40` la: `eō` → `eō,`
213. **6:6** (item 310, open, lines 2 of 2) open: paragraph moved to 6b (topic); verse-final colon high
    **Apply:** `Mark.6.6` la: `docēns:` → `docēns.`
214. **6:7** (item 311, open, lines 2 of 2) open: paragraph moved (topic); verse-final colon high
    **Apply:** `Mark.6.7` la: `dedit:` → `dedit.`
215. **6:17** (item 312, open, lines 2 of 2) open: paragraph at story turn; apposition comma high
    **Apply:** `Mark.6.17` la: `Hērōdiadem` → `Hērōdiadem,`
216. **6:19** (item 313, open, lines 1 of 2) open: verse-final . → comma; colon → ; high
    **Apply:** `Mark.6.19` la: `volēbat:` → `volēbat;`
217. **6:20** (item 314, open, lines 2 of 3) open: lowercase with 6:19; 6:20 note not among those ruled; adjectives comma high
    **Apply:** `Mark.6.20` la: `jūstum,` → `jūstum`
218. **7:4** (item 317, open, lines 2, 3, 4 of 4) R4B removes commas in et urceōrum et ærāmentōrum et lectōrum; colon before list open
    **Apply:** `Mark.7.4` la: `lōtiōnēs,` → `lōtiōnēs`
    **Apply:** `Mark.7.4` la: `urceōrum,` → `urceōrum`
    **Apply:** `Mark.7.4` la: `ærāmentōrum,` → `ærāmentōrum`
219. **7:18** (item 319, open, lines 1 of 2) open: ? → comma, question running on; acc.+inf. and relative comma high
    **Apply:** `Mark.7.18` la: `intellegitis, nihil` → `intellegitis nihil,`
220. **8:17** (item 322, open, lines 1, 3 of 3) open: joining the two questions; ablative absolute comma and capital high
    **Apply:** `Mark.8.17` la: `cognitō Jēsūs,` → `cognitō, Jēsūs`
    **Apply:** `Mark.8.17` la: `adhūc` → `Adhūc`
221. **9:21** (item 325, speaker, lines 2 of 2) R1: the father answers inside 9:21; speaker pass places the breaks; cum comma high
    **Apply:** `Mark.9.21` la: `esset` → `esset,`
222. **9:24** (item 326, accept, whole) R2C: Domine a title, cum lacrimīs a phrase
    **Apply:** `Mark.9.24` la: `pater,` → `pater[,`
    **Apply:** `Mark.9.24` la: `lacrimīs:` → `lacrimīs]:`
    **Apply:** `Mark.9.24` la: `“Domine,` → `“[Domine,]`
223. **9:38** (item 327, speaker, lines 2, 3 of 3) R1: John speaks after Jesus; speaker pass places the break; phrase bracket and colon kept
    **Apply:** `Mark.9.38` la: `dæmonia,` → `dæmonia[,`
    **Apply:** `Mark.9.38` la: `nōs:` → `nōs];`
224. **9:45** (item 328, accept, whole) R2C: phrase bracketed as before; colon and quam comma high
    **Apply:** `Mark.9.45` la: `eum:` → `eum;`
    **Apply:** `Mark.9.45` la: `ingredī,` → `ingredī`
    **Apply:** `Mark.9.45` la: `conjicī,` → `conjicī[,`
    **Apply:** `Mark.9.45` la: `inexstīnctum,` → `inexstīnctum],`
225. **10:21** (item 330, open, lines 1, 3 of 3) open: relative quidquid habēs comma; participle comma and colon high
    **Apply:** `Mark.10.21` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.10.21` la: `thēsaurum:` → `thēsaurum;`
226. **10:29** (item 332, accept, whole) R2C: phrase aut uxōrem bracketed as before; aut commas high
    **Apply:** `Mark.10.29` la: `domum,` → `domum`
    **Apply:** `Mark.10.29` la: `frātrēs,` → `frātrēs`
    **Apply:** `Mark.10.29` la: `sorōrēs,` → `sorōrēs`
    **Apply:** `Mark.10.29` la: `patrem,` → `patrem`
    **Apply:** `Mark.10.29` la: `mātrem,` → `mātrem [aut uxōrem]`
    **Apply:** `Mark.10.29` la: `uxōrem, aut līberōs,` → `līberōs`
227. **10:38** (item 333, open, lines 1 of 2) open: two infinitives as one question; indirect question comma high
    **Apply:** `Mark.10.38` la: `“Nescītis` → `“Nescītis,`
228. **11:10** (item 336, accept, whole) R2C: phrase in nōmine Dominī bracketed as before; colon → . high
    **Apply:** `Mark.11.10` la: `in nōmine Dominī` → `[in nōmine Dominī]`
    **Apply:** `Mark.11.10` la: `Dāvīdis:` → `Dāvīdis.`
229. **11:23** (item 337, open, lines 2 of 2) open: comma → colon after cōnfirmō; verse-final colon high
    **Apply:** `Mark.11.23` la: `dīxerit:` → `dīxerit.`
230. **12:15** (item 338, open, lines 1 of 2) open: new sentence after the tag; an comma high
    **Apply:** `Mark.12.15` la: `Pendāmus,` → `Pendāmus`
231. **12:26** (item 340, open, lines 2, 3 of 4) R4B removes commas in Abrāhāmī et Isaacī et Jācōbī; ? after quotation open
    **Apply:** `Mark.12.26` la: `Abrāhāmī,` → `Abrāhāmī`
    **Apply:** `Mark.12.26` la: `Isaacī,` → `Isaacī`
232. **12:30** (item 341, accept, whole) R2C: phrase bracketed as before
    **Apply:** `Mark.12.30` la: `Hoc` → `[Hoc`
    **Apply:** `Mark.12.30` la: `præceptum.` → `præceptum.]`
233. **12:33** (item 342, open, lines 2 of 2) open: comma before nec nōn; subject comma high
    **Apply:** `Mark.12.33` la: `amāre, plūs` → `amāre plūs`
234. **13:3** (item 343, open, lines 2, 3 of 3) R4B removes commas in Petrus et Jācōbus et Jōhannēs et Andrēās; paragraph at new scene open
    **Apply:** `Mark.13.3` la: `Jācōbus,` → `Jācōbus`
    **Apply:** `Mark.13.3` la: `Jōhannēs,` → `Jōhannēs`
235. **13:8** (item 344, accept, whole) R2C: phrase et turbæ bracketed as before; et commas high
    **Apply:** `Mark.13.8` la: `gentem,` → `gentem`
    **Apply:** `Mark.13.8` la: `locīs,` → `locīs`
    **Apply:** `Mark.13.8` la: `et turbæ.` → `[et turbæ].`
236. **13:11** (item 345, accept, whole) R2C: phrase aut præmeditārī bracketed as before; relative comma high
    **Apply:** `Mark.13.11` la: `aut præmeditārī` → `[aut præmeditārī]`
    **Apply:** `Mark.13.11` la: `eritis` → `eritis,`
237. **13:17** (item 347, open, lines 1 of 2) open: hei exclaims, . → !; et comma high
    **Apply:** `Mark.13.17` la: `ferentibus,` → `ferentibus`
238. **13:33** (item 349, accept, whole) R2C: phrase et ōrētis bracketed as before; commas and colons high
    **Apply:** `Mark.13.33` la: `Vidēte` → `Vidēte,`
    **Apply:** `Mark.13.33` la: `vigilētis, et ōrētis:` → `vigilētis [et ōrētis];`
    **Apply:** `Mark.13.33` la: `enim` → `enim,`
    **Apply:** `Mark.13.33` la: `sit:` → `sit.`
239. **13:35** (item 350, open, lines 1, 2, 3, 4, 5 of 6) open: verse-final colon → comma before nē; colon, comma and an commas high
    **Apply:** `Mark.13.35` la: `igitur:` → `igitur;`
    **Apply:** `Mark.13.35` la: `enim` → `enim,`
    **Apply:** `Mark.13.35` la: `sērō,` → `sērō`
    **Apply:** `Mark.13.35` la: `nocte,` → `nocte`
    **Apply:** `Mark.13.35` la: `galliciniō,` → `galliciniō`
240. **14:16** (item 353, open, lines 1, 3 of 3) open: colon → comma (two verbs one subject); subject and relative commas high
    **Apply:** `Mark.14.16` la: `discipulī,` → `discipulī`
    **Apply:** `Mark.14.16` la: `nactī` → `nactī,`
241. **14:22** (item 354, open, lines 2 of 2) open: paragraph at new scene; comma splice → ; high
    **Apply:** `Mark.14.22` la: `comedite,` → `comedite;`
242. **16:17** (item 360, open, lines 1 of 3) open: list semicolons; relative comma high
    **Apply:** `Mark.16.17` la: `eōs` → `eōs,`

## `matt-audit.md`, edge cases

243. **1:24** (item 343, accept, whole) high under 2.4: subject-verb comma off, comparative clause marked off; no ruling needed
    **Apply:** `Matt.1.24` la: `Jōsēphus, fēcit` → `Jōsēphus fēcit,`
244. **2:2** (item 344, accept, whole) high under 2.4: indirect question marked off
    **Apply:** `Matt.2.2` la: `rēx` → `rēx,`
245. **4:17** (item 349, open, lines 1 of 2) open: comma → ; between main clauses; et comma high
    **Apply:** `Matt.4.17` la: `prædicāre,` → `prædicāre`
246. **4:18** (item 350, accept, whole) high under 2.4: detached apposition marked off, no comma joining two names
    **Apply:** `Matt.4.18` la: `Petrum,` → `Petrum`
    **Apply:** `Matt.4.18` la: `Andrēam` → `Andrēam,`
247. **4:21** (item 351, accept, whole) high under 2.4: the brief's own apposition example
    **Apply:** `Matt.4.21` la: `Jācōbum` → `Jācōbum,`
    **Apply:** `Matt.4.21` la: `Jōhannem` → `Jōhannem,`
248. **6:15** (item 355, accept, whole) R2C: two-word phrase sua dēlicta bracketed as before
    **Apply:** `Matt.6.15` la: `sua dēlicta,` → `[sua dēlicta],`
249. **6:24** (item 357, accept, whole) R3: never a comma before an enim reason; → ;
    **Apply:** `Matt.6.24` la: `dominīs,` → `dominīs;`
250. **6:25** (item 358, accept, whole) R2C as corrected: bibitūrīve a verb, Latin reads; quam commas high
    **Apply:** `Matt.6.25` la: `bibitūrīve,` → `[bibitūrīve],`
    **Apply:** `Matt.6.25` la: `sit,` → `sit`
    **Apply:** `Matt.6.25` la: `corpus,` → `corpus`
251. **7:12** (item 360, open, lines 2 of 2) open: paragraph at summing-up within one speech; ut comma high
    **Apply:** `Matt.7.12` la: `vultis` → `vultis,`
252. **8:9** (item 361, accept, whole) high under 2.4/2.3: relative marked off, ; between items with commas
    **Apply:** `Matt.8.9` la: `eōrum` → `eōrum,`
    **Apply:** `Matt.8.9` la: `præsum` → `præsum,`
    **Apply:** `Matt.8.9` la: `jubeō, it, sī` → `jubeō, it; sī`
    **Apply:** `Matt.8.9` la: `venit,` → `venit;`
253. **8:10** (item 362, open, lines 1 of 2) open: comma → colon after hoc; subject comma high
    **Apply:** `Matt.8.10` la: `Jēsūs,` → `Jēsūs`
254. **10:2** (item 365, accept, whole) high under 2.5/2.4: no capital after colon, no comma joining a pair
    **Apply:** `Matt.10.2` la: `Prīmus,` → `prīmus,`
    **Apply:** `Matt.10.2` la: `Petrus,` → `Petrus`
    **Apply:** `Matt.10.2` la: `fīlius,` → `fīlius`
255. **10:3** (item 366, open, lines 2 of 2) open: comma joining the pair; soft hyphen high
    **Apply:** `Matt.10.3` la: `cognōmi­nātus]` → `cognōminātus]`
256. **10:4** (item 367, accept, whole) high under 2.4: no comma joining the pair
    **Apply:** `Matt.10.4` la: `Cananīta,` → `Cananīta`
257. **10:15** (item 368, open, lines 2, 3 of 3) open: comma → colon after hoc; quam commas high
    **Apply:** `Matt.10.15` la: `gente,` → `gente`
    **Apply:** `Matt.10.15` la: `jūdiciī,` → `jūdiciī`
258. **11:22** (item 372, open, lines 2 of 2) open: comma → colon after sīc; quam comma high
    **Apply:** `Matt.11.22` la: `jūdiciī,` → `jūdiciī`
259. **12:6** (item 373, split, lines 1 of 2) R8: Matt 12:6 note not to add; acc.+inf. comma high
    **Apply:** `Matt.12.6` la: `scītōte,` → `scītōte`
260. **12:10** (item 374, open, lines 1 of 3) open: direct question in narrative with “…”; cum comma high
    **Apply:** `Matt.12.10` la: `ubi` → `ubi,`
261. **13:28** (item 379, speaker, lines 3 of 3) R1: nested exchange; speaker pass decides breaks; ut comma high
    **Apply:** `Matt.13.28` la: `igitur` → `igitur,`
262. **14:13** (item 383, open, lines 1 of 2) open: , → . after seorsum; ablative absolute comma high
    **Apply:** `Matt.14.13` la: `audītō Jēsūs` → `audītō, Jēsūs`
263. **16:20** (item 385, accept, whole) R2C: Jēsum a name
    **Apply:** `Matt.16.20` la: `Jēsum` → `[Jēsum]`
264. **18:34** (item 391, open, lines 2 of 2) open: subject-verb comma; dōnec comma high
    **Apply:** `Matt.18.34` la: `tortōribus` → `tortōribus,`
265. **19:3** (item 392, accept, whole) high under 2.4: indirect question (an = whether) marked off
    **Apply:** `Matt.19.3` la: `quærentēs` → `quærentēs,`
266. **21:12** (item 398, accept, whole) R2C: Deī a noun/title, Latin reads; participle comma high
    **Apply:** `Matt.21.12` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Matt.21.12` la: `Deī` → `[Deī]`
267. **22:17** (item 403, accept, whole) high under 2.1: indirect question (subjunctive) takes no ?; comma high
    **Apply:** `Matt.22.17` la: `nōbīs` → `nōbīs,`
    **Apply:** `Matt.22.17` la: `necne?”` → `necne.”`
268. **22:32** (item 404, accept, whole) high under 2.4: no comma between subject and predicate
    **Apply:** `Matt.22.32` la: `Deus, mortuōrum` → `Deus mortuōrum`
269. **23:39** (item 406, accept, whole) high under 2.4/2.2: acc.+inf. comma off, colon before quotation
    **Apply:** `Matt.23.39` la: `habētōte,` → `habētōte`
    **Apply:** `Matt.23.39` la: `dīcātis,` → `dīcātis:`
270. **24:19** (item 408, open, lines 1 of 2) open: hei → !; et comma high
    **Apply:** `Matt.24.19` la: `ferentibus,` → `ferentibus`
271. **24:24** (item 409, open, lines 1 of 3) open: parentheses → commas; -que comma high
    **Apply:** `Matt.24.24` la: `Chrīstī,` → `Chrīstī`
272. **24:48** (item 411, accept, whole) high under 2.4: participle marked off, acc.+inf. comma off
    **Apply:** `Matt.24.48` la: `servus` → `servus,`
    **Apply:** `Matt.24.48` la: `cōgitāns,` → `cōgitāns`
273. **25:26** (item 413, open, lines 2, 3 of 3) open: ! → comma after vocative (line 1 mixes it with the acc.+inf. comma); ubi commas high
    **Apply:** `Matt.25.26` la: `metere` → `metere,`
    **Apply:** `Matt.25.26` la: `colligere` → `colligere,`
274. **26:3** (item 414, open, lines 2, 3, 4 of 4) open: paragraph at scene turn; subject commas high
    **Apply:** `Matt.26.3` la: `pontificēs,` → `pontificēs`
    **Apply:** `Matt.26.3` la: `scrībæ,]` → `scrībæ]`
    **Apply:** `Matt.26.3` la: `populī,` → `populī`
275. **27:22** (item 416, accept, whole) high under 2.2: colon before speech
    **Apply:** `Matt.27.22` la: `omnēs,` → `omnēs:`
276. **27:66** (item 418, accept, whole) high under 2.4: no comma between object and verb
    **Apply:** `Matt.27.66` la: `custōdiam,` → `custōdiam`
277. **28:4** (item 419, accept, whole) high under 2.4: no comma between subject and verb
    **Apply:** `Matt.28.4` la: `custōdēs,` → `custōdēs`

## `phil-audit.md`, edge cases

278. **1:7** (item 44, open, lines 1, 2, 3 of 5) R4B removes commas in et in vinculīs… et in causæ dictiōne… (short); colon → comma and inquam open
    **Apply:** `Phil.1.7` la: `est,` → `est`
    **Apply:** `Phil.1.7` la: `meīs,` → `meīs`
    **Apply:** `Phil.1.7` la: `dictiōne,` → `dictiōne`
279. **2:25** (item 50, open, lines 1, 2, 3 of 4) open: verse-final . → comma; acc.+inf., -que and et commas high
    **Apply:** `Phil.2.25` la: `putāvī,` → `putāvī`
    **Apply:** `Phil.2.25` la: `collēgam,` → `collēgam`
    **Apply:** `Phil.2.25` la: `apostolum,` → `apostolum`

## `rev-audit.md`, edge cases

280. **1:3** (item 193, open, lines 2 of 2) open: paragraph at beatitude; colon → ; before nam by R3
    **Apply:** `Rev.1.3` la: `exsequuntur:` → `exsequuntur;`
281. **5:6** (item 198, open, lines 2, 3, 4 of 4) open: paragraph at new sighting; subject and et/-que commas high
    **Apply:** `Rev.5.6` la: `aspiciēns,` → `aspiciēns`
    **Apply:** `Rev.5.6` la: `soliī,` → `soliī`
    **Apply:** `Rev.5.6` la: `cornua,` → `cornua`
282. **8:3** (item 204, open, lines 2 of 2) open: paragraph at new figure; verse-final colon high
    **Apply:** `Rev.8.3` la: `obmovēret:` → `obmovēret.`
283. **8:10** (item 205, open, lines 2 of 3) open: paragraph; line 3 mixes dēlāpsā with dropping the colon (edge); et comma high
    **Apply:** `Rev.8.10` la: `partem,` → `partem`
284. **9:7** (item 208, open, lines 2 of 2) open: paragraph at locusts' description; colon → ; high
    **Apply:** `Rev.9.7` la: `parātīs:` → `parātīs;`
285. **9:20** (item 210, open, lines 2, 3, 4, 5 of 5) open: paragraph at topic turn; R4B removes nec vidēre… nec audīre nec ingredī commas; et comma and colon high
    **Apply:** `Rev.9.20` la: `venerārentur,` → `venerārentur`
    **Apply:** `Rev.9.20` la: `possunt,` → `possunt`
    **Apply:** `Rev.9.20` la: `audīre,` → `audīre`
    **Apply:** `Rev.9.20` la: `ingredī:` → `ingredī.`
286. **11:8** (item 212, split, lines 2 of 2) R8: Rev 11:8 note not to add; verse-final colon → . high
    **Apply:** `Rev.11.8` la: `est:` → `est.`
287. **11:19** (item 214, open, lines 2, 3, 4, 5 of 5) R4B removes commas in et fulgura et sonitūs… (short); \m → \p open
    **Apply:** `Rev.11.19` la: `fulgura,` → `fulgura`
    **Apply:** `Rev.11.19` la: `sonitūs,` → `sonitūs`
    **Apply:** `Rev.11.19` la: `tonitrua,` → `tonitrua`
    **Apply:** `Rev.11.19` la: `mōtus,` → `mōtus`
288. **14:12** (item 216, open, lines 2, 3 of 3) open: paragraph at narrator's comment; colon and -que comma high
    **Apply:** `Rev.14.12` la: `patientia:` → `patientia;`
    **Apply:** `Rev.14.12` la: `præcepta,` → `præcepta`
289. **14:13** (item 217, open, lines 1 of 3) open: parenthesis as commas and comma before et; colon before quotation high
    **Apply:** `Rev.14.13` la: `“Scrībe,` → `“Scrībe:`
290. **17:9** (item 221, open, lines 2 of 2) open: paragraph within the angel's speech; verse-final colon high
    **Apply:** `Rev.17.9` la: `mulier:` → `mulier.`
291. **18:17** (item 223, accept, whole) high under 2.4 and R5A: no commas joining subjects, quīcumque clause closed only
    **Apply:** `Rev.18.17` la: `nāviculāriī,` → `nāviculāriī`
    **Apply:** `Rev.18.17` la: `nāvālis,` → `nāvālis`
    **Apply:** `Rev.18.17` la: `nautæ,` → `nautæ`
292. **22:2** (item 227, open, lines 2 of 2) open: lowercase with 22:1; verse-final colon high
    **Apply:** `Rev.22.2` la: `pertinent:` → `pertinent.`
293. **22:21** (item 229, accept, whole) R2C: Āmēn bracketed; colon → . high
    **Apply:** `Rev.22.21` la: `omnibus: Āmēn.` → `omnibus. [Āmēn.]`

## `rom-audit.md`, edge cases

294. **1:7** (item 172, open, lines 2 of 2) open: Omnibus lowercase; et comma high
    **Apply:** `Rom.1.7` la: `nostrō,` → `nostrō`
295. **1:21** (item 174, open, lines 3 of 3) open: Quoniam lowercase and colon before sed; verse-final colon high
    **Apply:** `Rom.1.21` la: `animus:` → `animus.`
296. **1:25** (item 175, open, lines 1 of 2) open: colon before Etiam; Quod → quod high
    **Apply:** `Rom.1.25` la: `Quod` → `quod`
297. **1:29** (item 177, open, lines 2, 3 of 3) open: Plēnī lowercase; colons → ; between groups high
    **Apply:** `Rom.1.29` la: `malitiæ:` → `malitiæ;`
    **Apply:** `Rom.1.29` la: `nēquitiā:` → `nēquitiā;`
298. **2:4** (item 178, open, lines 1 of 2) open: ? Ignōrāns → comma; ac comma high
    **Apply:** `Rom.2.4` la: `facilitātem,` → `facilitātem`
299. **2:15** (item 179, open, lines 3 of 3) R4B removes comma in vel accūsābunt vel dēfendent; the two colons open
    **Apply:** `Rom.2.15` la: `accūsābunt,` → `accūsābunt`
300. **4:9** (item 184, open, lines 2, 3 of 3) open: paragraph at new question; an and acc.+inf. commas high
    **Apply:** `Rom.4.9` la: `cadit,` → `cadit`
    **Apply:** `Rom.4.9` la: `enim,` → `enim`
301. **4:11** (item 185, open, lines 1 of 2) open: verse-final colon → .; relative comma high
    **Apply:** `Rom.4.11` la: `fideī:` → `fideī,`
302. **4:13** (item 186, open, lines 2, 3 of 3) open: comma after per lēgem; aut and acc.+inf. commas high
    **Apply:** `Rom.4.13` la: `Abrāhāmō,` → `Abrāhāmō`
    **Apply:** `Rom.4.13` la: `posteritātī,` → `posteritātī`
303. **5:12** (item 188, open, lines 1 of 2) open: colon → comma in the anacoluthon; et comma high
    **Apply:** `Rom.5.12` la: `intrāvit,` → `intrāvit`
304. **5:15** (item 189, open, lines 2 of 2) open: paragraph at contrast; subject comma high
    **Apply:** `Rom.5.15` la: `dōnum,` → `dōnum`
305. **6:22** (item 191, open, lines 1 of 2) open: -que comma; participle comma high
    **Apply:** `Rom.6.22` la: `nunc` → `nunc,`
306. **9:4** (item 192, accept, whole) R4B: polysyndetic single nouns lose commas; verse-final colon high
    **Apply:** `Rom.9.4` la: `adoptiō,` → `adoptiō`
    **Apply:** `Rom.9.4` la: `glōria,` → `glōria`
    **Apply:** `Rom.9.4` la: `fœdera,` → `fœdera`
    **Apply:** `Rom.9.4` la: `lēgislātiō,` → `lēgislātiō`
    **Apply:** `Rom.9.4` la: `cultus,` → `cultus`
    **Apply:** `Rom.9.4` la: `prōmissiōnēs:` → `prōmissiōnēs.`
307. **11:36** (item 202, open, lines 1, 2 of 4) R4B removes et…et commas; colon → . before doxology open
    **Apply:** `Rom.11.36` la: `eō,` → `eō`
    **Apply:** `Rom.11.36` la: `eum,` → `eum`
308. **14:6** (item 204, open, lines 1, 2, 4 of 4) open: . before second Item; colons → ; and verse-final high
    **Apply:** `Rom.14.6` la: `habet[:` → `habet[;`
    **Apply:** `Rom.14.6` la: `vēscitur:` → `vēscitur;`
    **Apply:** `Rom.14.6` la: `agit Deō grātiās:` → `agit Deō grātiās.`
309. **14:9** (item 205, split, lines 2 of 2) R2C: phrase resurrēxit ac bracketed as before; 2.4/R4B keep the comma between two finite verbs
    **Apply:** `Rom.14.9` la: `resurrēxit ac` → `[resurrēxit ac]`
310. **14:14** (item 206, accept, whole) high: acc.+inf. comma off; the edge was only keeping Castellio's other comma
    **Apply:** `Rom.14.14` la: `habeō,` → `habeō`
311. **15:6** (item 207, open, lines 1 of 2) open: comma in Deum et Patrem; lowercase ut high
    **Apply:** `Rom.15.6` la: `Ut` → `ut`
312. **15:19** (item 211, open, lines 2 of 2) open: lowercase with 15:18; verse-final colon high
    **Apply:** `Rom.15.19` la: `replēverim:` → `replēverim.`
313. **15:31** (item 212, open, lines 1 of 2) open: . → comma before Quō; colon before utque high
    **Apply:** `Rom.15.31` la: `contumācēs:` → `contumācēs,`

## `titus-audit.md`, edge cases

314. **1:4** (item 22, accept, whole) R2C: Dominō a title; et comma high
    **Apply:** `Titus.1.4` la: `Patre,` → `Patre`
    **Apply:** `Titus.1.4` la: `Dominō` → `[Dominō]`
