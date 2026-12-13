# Judg: the final audit's changes

Built by `python -m pipeline audit Judg --proposals` from the readers' verses (`data/review/audit/Judg/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **5:5** (slip) S: nominative (subject of ille), 1738 Sina; macron tool Sīna nom., Sīnā abl. (cf. Gal 4:25 Sīna)
    **Apply:** `Judg.5.5` la: `Sīnā` → `Sīna`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:27** (form) S: Jeblamenses lacks its macrons (cf. Mageddōnēnsēs, Gazerēnsēs); 1738 Ieblamenses
    **Apply:** `Judg.1.27` la: `Jeblamenses` → `Jeblamēnsēs`

3. **11:1** (form,punct) F: Galaadī → Galaādī, as Galaādō in the same verse (Galaādus everywhere); participle phrase marked off after Jephtha
    **Apply:** `Judg.11.1` la: `Jephtha ā` → `Jephtha, ā`
    **Apply:** `Judg.11.1` la: `Galaadī` → `Galaādī`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **1:3** (punct) verse-final colon leads into no speech or list → ;
    **Apply:** `Judg.1.3` la: `pollicitī:` → `pollicitī;`

5. **1:8** (punct) ablative absolute marked off
    **Apply:** `Judg.1.8` la: `autem` → `autem,`

6. **1:9** (punct) no comma before et joining two objects; colon leads into nothing → ;
    **Apply:** `Judg.1.9` la: `montānōs,` → `montānōs`
    **Apply:** `Judg.1.9` la: `incolās:` → `incolās;`

7. **1:14** (punct) colon leads into no speech (v.15 reported) → ;
    **Apply:** `Judg.1.14` la: `asinō:` → `asinō;`

8. **1:15** (punct) indirect question marked off
    **Apply:** `Judg.1.15` la: `quærentī` → `quærentī,`

9. **1:16** (para,punct) ¶ 1738 and NRSVue; no comma between subject and verb phrase
    **Apply:** `Judg.1.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Judg.1.16` la: `fīliī,` → `fīliī`

10. **1:18** (punct) no comma before et in the list; colon leads into nothing → ;
    **Apply:** `Judg.1.18` la: `Ascalōnem,` → `Ascalōnem`
    **Apply:** `Judg.1.18` la: `fīnēs:` → `fīnēs;`

11. **1:19** (punct) no comma after a conjunction an ablative absolute follows
    **Apply:** `Judg.1.19` la: `et,` → `et`

12. **1:22** (punct) colon leads into nothing → ;
    **Apply:** `Judg.1.22` la: `Lūza:` → `Lūza;`

13. **1:23** (punct) participle phrase marked off (closed at verse end)
    **Apply:** `Judg.1.23` la: `custōdēs` → `custōdēs,`

14. **1:24** (punct) comma before the ut clause completing jussērunt; colon → ;
    **Apply:** `Judg.1.24` la: `jussērunt` → `jussērunt,`
    **Apply:** `Judg.1.24` la: `misertūrōs:` → `misertūrōs;`

15. **1:25** (punct) colon leads into nothing → ;
    **Apply:** `Judg.1.25` la: `dīmissō:` → `dīmissō;`

16. **1:26** (punct) participle phrase marked off
    **Apply:** `Judg.1.26` la: `quī` → `quī,`

17. **1:29** (para,punct) ¶ 1738 and NRSVue; colon → ;
    **Apply:** `Judg.1.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Judg.1.29` la: `ējēcērunt:` → `ējēcērunt;`

18. **1:33** (para,punct) ¶ 1738 and NRSVue; no comma before neque joining two objects; colon → ;
    **Apply:** `Judg.1.33` la: `\v 33` → `\p \v 33`
    **Apply:** `Judg.1.33` la: `Bēthsemēnsēs,` → `Bēthsemēnsēs`
    **Apply:** `Judg.1.33` la: `Bēthanāthēnsēs:` → `Bēthanāthēnsēs;`

19. **1:35** (punct) colon leads into no explanation → ;
    **Apply:** `Judg.1.35` la: `Salebīm:` → `Salebīm;`

20. **2:1** (punct) verse-final colon inside the speech leads into nothing (v.2 et quidem) → ;
    **Apply:** `Judg.2.1` la: `jūrāveram:` → `jūrāveram;`

21. **2:2** (punct) ablative absolute marked off
    **Apply:** `Judg.2.2` la: `quoque` → `quoque,`
    **Apply:** `Judg.2.2` la: `fœdere` → `fœdere,`

22. **2:12** (punct) colon leads into nothing → ;
    **Apply:** `Judg.2.12` la: `adōrārunt:` → `adōrārunt;`

23. **2:16** (punct) ablative absolute after the conjunction closed by a comma
    **Apply:** `Judg.2.16` la: `pressīs` → `pressīs,`

24. **2:17** (punct) no comma before atque joining two phrases on one participle
    **Apply:** `Judg.2.17` la: `mōribus,` → `mōribus`

25. **2:18** (punct) colon before the main clause (v.19 tamen …) → ,
    **Apply:** `Judg.2.18` la: `exprimeret:` → `exprimeret,`

26. **2:22** (punct) no comma before an
    **Apply:** `Judg.2.22` la: `vīverent,` → `vīverent`

27. **3:7** (punct) no comma after a conjunction an ablative absolute follows; no comma before et joining two participles on one noun
    **Apply:** `Judg.3.7` la: `et,` → `et`
    **Apply:** `Judg.3.7` la: `offēnsō,` → `offēnsō`

28. **3:10** (punct) participle phrase marked off; no comma after et before the participle phrase
    **Apply:** `Judg.3.10` la: `Is Jōvæ` → `Is, Jōvæ`

29. **3:11** (punct) no comma after a conjunction an ablative absolute follows
    **Apply:** `Judg.3.11` la: `Sed,` → `Sed`

30. **3:12** (punct) participle phrase marked off; colon leads into nothing → ;
    **Apply:** `Judg.3.12` la: `quī` → `quī,`
    **Apply:** `Judg.3.12` la: `cōnfirmāvit:` → `cōnfirmāvit;`

31. **3:21** (punct) no comma between the object and its complement ex dextrō femore
    **Apply:** `Judg.3.21` la: `sīcam,` → `sīcam`

32. **3:25** (punct) no comma after a conjunction a nested clause or ablative absolute follows
    **Apply:** `Judg.3.25` la: `Sed,` → `Sed`
    **Apply:** `Judg.3.25` la: `et, apertā` → `et apertā`

33. **3:26** (para,punct) ¶ 1738 and NRSVue; colon leads into nothing → ;
    **Apply:** `Judg.3.26` la: `\v 26` → `\p \v 26`
    **Apply:** `Judg.3.26` la: `sonat:` → `sonat;`

34. **3:27** (punct) colon before enim giving a reason → ;
    **Apply:** `Judg.3.27` la: `sequantur:` → `sequantur;`

35. **4:3** (punct) participle phrase marked off on both sides
    **Apply:** `Judg.4.3` la: `enim` → `enim,`

36. **4:6** (punct) verse-final colon before 4:7's enim (reason) → ;
    **Apply:** `Judg.4.6` la: `comparēs:` → `comparēs;`

37. **4:8** (punct) colon between contrasting clauses → ;
    **Apply:** `Judg.4.8` la: `“ībō:` → `“ībō;`

38. **4:9** (punct) colon before nam → ;
    **Apply:** `Judg.4.9` la: `decus:` → `decus;`

39. **4:12** (punct) no comma before accusative and infinitive
    **Apply:** `Judg.4.12` la: `est,` → `est`

40. **4:18** (punct) participle phrase marked off; verse-final colon leading to no speech (4:19 goes on with -que) → ;
    **Apply:** `Judg.4.18` la: `Jāēl` → `Jāēl,`
    **Apply:** `Judg.4.18` la: `operuit:` → `operuit;`

41. **4:19** (punct) ablative absolute marked off
    **Apply:** `Judg.4.19` la: `illa` → `illa,`

42. **4:20** (punct) ; before the second (dependent) ut-clause → ,
    **Apply:** `Judg.4.20` la: `adstāret;` → `adstāret,`

43. **4:21** (punct) detached apposition marked off
    **Apply:** `Judg.4.21` la: `Jāēl` → `Jāēl,`
    **Apply:** `Judg.4.21` la: `uxor` → `uxor,`

44. **4:22** (punct) participle phrase (ad eam ingressus) marked off
    **Apply:** `Judg.4.22` la: `ille` → `ille,`

45. **5:1** (punct) detached apposition marked off, as at 4:6 and 4:12
    **Apply:** `Judg.5.1` la: `Baracus` → `Baracus,`
    **Apply:** `Judg.5.1` la: `fīlius` → `fīlius,`

46. **5:4** (punct) colons leading into nothing → ;
    **Apply:** `Judg.5.4` la: `concutiēbātur:` → `concutiēbātur;`
    **Apply:** `Judg.5.4` la: `dēstīllābant:` → `dēstīllābant;`
    **Apply:** `Judg.5.4` la: `effundēbant:` → `effundēbant;`

47. **5:6** (punct) detached apposition marked off; verse-final colon leading into nothing → ;
    **Apply:** `Judg.5.6` la: `Samgaris` → `Samgaris,`
    **Apply:** `Judg.5.6` la: `iter:` → `iter;`

48. **5:8** (punct) ruling 4B: no comma in a neque … neque list of short members
    **Apply:** `Judg.5.8` la: `exstāret,` → `exstāret`

49. **5:9** (punct) colon leading into no speech, list or explanation → ;
    **Apply:** `Judg.5.9` la: `Isrāēlītārum:` → `Isrāēlītārum;`

50. **5:10** (punct) verse-final colon leading into nothing → ;
    **Apply:** `Judg.5.10` la: `strepitū:` → `strepitū;`

51. **5:12** (punct) colon → ;; verse-final colon → . since 5:13 can begin a sentence
    **Apply:** `Judg.5.12` la: `carmen:` → `carmen;`
    **Apply:** `Judg.5.12` la: `fīlī:` → `fīlī.`

52. **5:13** (punct) capital after 5:12's new full stop; colon → ;
    **Apply:** `Judg.5.13` la: `jam` → `Jam`
    **Apply:** `Judg.5.13` la: `hominēs:` → `hominēs;`

53. **5:14** (punct) colon leading into nothing → ;
    **Apply:** `Judg.5.14` la: `populāribus:` → `populāribus;`

54. **5:17** (punct) participle phrase marked off; the lower case after ? is a run of questions, kept
    **Apply:** `Judg.5.17` la: `Āsēriānī` → `Āsēriānī,`

55. **5:19** (punct) no comma after a conjunction before a nested clause
    **Apply:** `Judg.5.19` la: `Ergō,` → `Ergō`

56. **5:21** (punct) colon → ;; verse-final colon → . since 5:22 can begin a sentence
    **Apply:** `Judg.5.21` la: `abripuit:` → `abripuit;`
    **Apply:** `Judg.5.21` la: `fortiter:` → `fortiter.`

57. **5:22** (punct) capital after 5:21's new full stop; the colon (explanation) kept
    **Apply:** `Judg.5.22` la: `ibi` → `Ibi`

58. **5:25** (punct) colon leading into nothing → ;
    **Apply:** `Judg.5.25` la: `nōbilī:` → `nōbilī;`

59. **5:26** (punct) colon leading into nothing → ;
    **Apply:** `Judg.5.26` la: `fabrīlī:` → `fabrīlī;`

60. **5:27** (punct) colon leading into nothing → ;
    **Apply:** `Judg.5.27` la: `cecidit:` → `cecidit;`

61. **5:31** (punct) colon before a contrast (autem) → ;
    **Apply:** `Judg.5.31` la: `Jōva:` → `Jōva;`

62. **6:1** (punct) participle phrase marked off, no comma between subject and object; verse-final colon before the relative quī (6:2) → ,
    **Apply:** `Judg.6.1` la: `Deinde` → `Deinde,`
    **Apply:** `Judg.6.1` la: `Isrāēlītīs Jōva,` → `Isrāēlītīs, Jōva`
    **Apply:** `Judg.6.1` la: `subjūnxit:` → `subjūnxit,`

63. **6:3** (punct) no commas before et/atque joining subjects of one verb; colon leads into nothing → ;
    **Apply:** `Judg.6.3` la: `Madiānītæ,` → `Madiānītæ`
    **Apply:** `Judg.6.3` la: `Amālēchītæ,` → `Amālēchītæ`
    **Apply:** `Judg.6.3` la: `orientālēs:` → `orientālēs;`

64. **6:4** (punct) 4B: no commas in a neque … neque list of short phrases
    **Apply:** `Judg.6.4` la: `fīnibus,` → `fīnibus`
    **Apply:** `Judg.6.4` la: `pecus,` → `pecus`
    **Apply:** `Judg.6.4` la: `bovēs,` → `bovēs`

65. **6:6** (punct) verse-final colon leads into no speech → ; (6:7 goes on with the connective quibus)
    **Apply:** `Judg.6.6` la: `invocārunt:` → `invocārunt;`

66. **6:8** (punct) no comma before -que joining two genitives
    **Apply:** `Judg.6.8` la: `Ægyptiōrum,` → `Ægyptiōrum`

67. **6:10** (punct) colon before sed (contrast, no speech) → ;
    **Apply:** `Judg.6.10` la: `habitārent:` → `habitārent;`

68. **6:11** (punct) colon leading into no speech → ;; detached apposition illīus fīliō marked off, so the participle phrase is too; speech with no inquit takes a colon (sīc est adlocūtus:)
    **Apply:** `Judg.6.11` la: `positā:` → `positā;`
    **Apply:** `Judg.6.11` la: `Gedeōnī` → `Gedeōnī,`
    **Apply:** `Judg.6.11` la: `fīliō` → `fīliō,`
    **Apply:** `Judg.6.11` la: `adlocūtus,` → `adlocūtus:`

69. **6:13** (para,punct) change of speaker (angel → Gideon) → \p; no comma before acc.+inf.; colon before the cum clause → ,
    **Apply:** `Judg.6.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Judg.6.13` la: `dīcentibus,` → `dīcentibus`
    **Apply:** `Judg.6.13` la: `Ægyptō:` → `Ægyptō,`

70. **6:14** (para,punct) change of speaker → \p; participle phrase ad eum conversus marked off
    **Apply:** `Judg.6.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Judg.6.14` la: `Jōva` → `Jōva,`

71. **6:19** (punct) no comma between subject and object (ingressus has no words of its own); no comma before et joining objects of parat or ablatives of one ablative absolute
    **Apply:** `Judg.6.19` la: `ingressus,` → `ingressus`
    **Apply:** `Judg.6.19` la: `parat,` → `parat`
    **Apply:** `Judg.6.19` la: `carne,` → `carne`

72. **6:21** (punct) ablative absolute and participle phrase dē rūpe exortus marked off
    **Apply:** `Judg.6.21` la: `angelus prōtentā,` → `angelus, prōtentā,`
    **Apply:** `Judg.6.21` la: `ignis` → `ignis,`
    **Apply:** `Judg.6.21` la: `exortus` → `exortus,`

73. **6:22** (punct) speech with no inquit takes a colon
    **Apply:** `Judg.6.22` la: `dīxit,` → `dīxit:`

74. **6:27** (punct) colon leading into nothing → ;
    **Apply:** `Judg.6.27` la: `obtemperat:` → `obtemperat;`

75. **6:29** (punct) indirect question closed by a comma; detached apposition Jōæ fīlium marked off (as 7:14); verse-final colon before et postulant (6:30) → ;
    **Apply:** `Judg.6.29` la: `fēcisset` → `fēcisset,`
    **Apply:** `Judg.6.29` la: `Gedeōnem` → `Gedeōnem,`
    **Apply:** `Judg.6.29` la: `fīlium` → `fīlium,`
    **Apply:** `Judg.6.29` la: `esse:` → `esse;`

76. **6:31** (para,punct) direct reply to the townsmen's reported demand → \p; speech with no inquit takes a colon
    **Apply:** `Judg.6.31` la: `\v 31` → `\p \v 31`
    **Apply:** `Judg.6.31` la: `respondit,` → `respondit:`

77. **6:32** (punct) quotation with no inquit takes a colon
    **Apply:** `Judg.6.32` la: `verbīs,` → `verbīs:`

78. **6:33** (punct) no comma before -que joining subjects
    **Apply:** `Judg.6.33` la: `Amālēchītæ,` → `Amālēchītæ`

79. **6:34** (punct) participle phrase Jōvæ spīritū circumfūsus marked off
    **Apply:** `Judg.6.34` la: `Gedeōn` → `Gedeōn,`

80. **6:36** (punct) verse-final colon leads into no explanation (6:37 quod sī goes on) → ;
    **Apply:** `Judg.6.36` la: `pōnam:` → `pōnam;`

81. **6:37** (punct) colon between the sī clause and its main clause → ,
    **Apply:** `Judg.6.37` la: `sicca:` → `sicca,`

82. **6:38** (punct) colon leading into nothing → ;
    **Apply:** `Judg.6.38` la: `ēvēnit:` → `ēvēnit;`

83. **6:39** (punct) speech with no inquit takes a colon
    **Apply:** `Judg.6.39` la: `adloquitur,` → `adloquitur:`

84. **7:6** (punct) colon (contrast, no explanation) → ;
    **Apply:** `Judg.7.6` la: `trecentī:` → `trecentī;`

85. **7:7** (punct) colon → ;; comma moved to open the unde clause
    **Apply:** `Judg.7.7` la: `dēditūrum:` → `dēditūrum;`
    **Apply:** `Judg.7.7` la: `reliquī, eō` → `reliquī eō,`

86. **7:9** (punct) colon before a reason → ;
    **Apply:** `Judg.7.9` la: `dēscenderet:` → `dēscenderet;`

87. **7:11** (punct) ablative absolute marked off
    **Apply:** `Judg.7.11` la: `armātōrum` → `armātōrum,`
    **Apply:** `Judg.7.11` la: `suō` → `suō,`

88. **7:12** (punct) no commas before -que/et joining subjects; brackets kept (aside the sentence could lose)
    **Apply:** `Judg.7.12` la: `Madiānītæ, Amālēchītæque,` → `Madiānītæ Amālēchītæque`

89. **7:13** (punct) speech with no inquit takes a colon
    **Apply:** `Judg.7.13` la: `verbīs,` → `verbīs:`

90. **7:15** (punct) participle phrases marked off; comma before the ut clause; colon before nam → ;
    **Apply:** `Judg.7.15` la: `Gedeōn` → `Gedeōn,`
    **Apply:** `Judg.7.15` la: `hortātur` → `hortātur,`
    **Apply:** `Judg.7.15` la: `surgant:` → `surgant;`

91. **7:16** (punct) no commas before -que/et joining objects of dat
    **Apply:** `Judg.7.16` la: `dat,` → `dat`
    **Apply:** `Judg.7.16` la: `vacuās,` → `vacuās`

92. **7:17** (punct) relative clause quod faciam ego marked off
    **Apply:** `Judg.7.17` la: `imitāminī` → `imitāminī,`

93. **7:18** (punct) quoted cry with no inquit takes a colon
    **Apply:** `Judg.7.18` la: `dīcitōte,` → `dīcitōte:`

94. **7:20** (punct) no comma between subject and (historic) infinitive; cry with no inquit takes a colon
    **Apply:** `Judg.7.20` la: `trēs,` → `trēs`
    **Apply:** `Judg.7.20` la: `exclāmāre,` → `exclāmāre:`

95. **7:22** (punct) no comma before et joining two phrases of one verb
    **Apply:** `Judg.7.22` la: `Bēthsetam,` → `Bēthsetam`

96. **7:23** (punct) no commas before -que/et in the list
    **Apply:** `Judg.7.23` la: `Nephthālēnsibus, Āsēriānīsque,` → `Nephthālēnsibus Āsēriānīsque`

97. **7:24** (punct) no comma before et joining two phrases of incitāvit; no comma between subject and object
    **Apply:** `Judg.7.24` la: `Madiānītīs,` → `Madiānītīs`
    **Apply:** `Judg.7.24` la: `Ephrāimītæ,` → `Ephrāimītæ`

98. **7:25** (punct) apposition Ōrēbum et Zēbum closed; participle phrase marked off
    **Apply:** `Judg.7.25` la: `Zēbum` → `Zēbum,`
    **Apply:** `Judg.7.25` la: `capita` → `capita,`

99. **8:1** (punct) colon leading into nothing → ;
    **Apply:** `Judg.8.1` la: `vocāsset:` → `vocāsset;`

100. **8:2** (punct) colon before a speech no inquit introduces; no commas round comparative quam
    **Apply:** `Judg.8.2` la: `respondit,` → `respondit:`
    **Apply:** `Judg.8.2` la: `racēmātiō,` → `racēmātiō`
    **Apply:** `Judg.8.2` la: `vīndēmia,` → `vīndēmia`

101. **8:3** (punct) colon before a new sentence (capital Ecquid) → .
    **Apply:** `Judg.8.3` la: `Zēbum:` → `Zēbum.`

102. **8:5** (punct) comma before the ut clause
    **Apply:** `Judg.8.5` la: `Socōthēnsibus` → `Socōthēnsibus,`

103. **8:7** (para,punct) new speaker; colon before a speech no inquit introduces
    **Apply:** `Judg.8.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Judg.8.7` la: `Gedeōn,` → `Gedeōn:`

104. **8:8** (punct) colon leading into nothing → ;
    **Apply:** `Judg.8.8` la: `postulat:` → `postulat;`

105. **8:9** (punct) no comma before the accusative and infinitive
    **Apply:** `Judg.8.9` la: `Phanuēlēnsibus,` → `Phanuēlēnsibus`

106. **8:12** (punct) no comma before -que joining words; detached apposition closed
    **Apply:** `Judg.8.12` la: `Zebam, Salmanamque` → `Zebam Salmanamque,`

107. **8:14** (punct) no comma inside the numeral (77 = Hebrew); verse-final colon → ; (next verse et …)
    **Apply:** `Judg.8.14` la: `septem,` → `septem`
    **Apply:** `Judg.8.14` la: `cūrat:` → `cūrat;`

108. **8:15** (punct) colon before a speech no inquit introduces
    **Apply:** `Judg.8.15` la: `adloquitur,` → `adloquitur:`

109. **8:21** (punct) colon before a speech no inquit introduces; colon before nam → ;
    **Apply:** `Judg.8.21` la: `dīcunt,` → `dīcunt:`
    **Apply:** `Judg.8.21` la: `nōs:` → `nōs;`

110. **8:23** (punct) no comma before the accusative and infinitive
    **Apply:** `Judg.8.23` la: `respondit,` → `respondit`

111. **8:25** (punct) colon leading into nothing → ;
    **Apply:** `Judg.8.25` la: `concessērunt:` → `concessērunt;`

112. **8:30** (punct) colon before nam → ; (seventy = Hebrew)
    **Apply:** `Judg.8.30` la: `prōcreātōs:` → `prōcreātōs;`

113. **9:1** (punct) detached apposition closed; colon leading into nothing → ;
    **Apply:** `Judg.9.1` la: `Abimelechus` → `Abimelechus,`
    **Apply:** `Judg.9.1` la: `vēnit:` → `vēnit;`

114. **9:2** (punct) no comma before an infinitive or accusative and infinitive; parenthesis kept (an aside)
    **Apply:** `Judg.9.2` la: `melius,` → `melius`
    **Apply:** `Judg.9.2` la: `meminissent,` → `meminissent`

115. **9:9** (punct) no comma before the accusative and infinitive
    **Apply:** `Judg.9.9` la: `respondit,` → `respondit`

116. **9:11** (punct) no comma before the (accusative and) infinitive; none before -que joining words
    **Apply:** `Judg.9.11` la: `negāre,` → `negāre`
    **Apply:** `Judg.9.11` la: `dulcēdine,` → `dulcēdine`

117. **9:12** (punct) verse-final colon → ; before sed (9:13)
    **Apply:** `Judg.9.12` la: `susciperet:` → `susciperet;`

118. **9:15** (punct) colon before sīn → ;
    **Apply:** `Judg.9.15` la: `cōnsīderent:` → `cōnsīderent;`

119. **9:19** (punct) no comma before -que joining words; verse end , → ; before sīn autem (contrast)
    **Apply:** `Judg.9.19` la: `Jerobaale,` → `Jerobaale`
    **Apply:** `Judg.9.19` la: `fruātur,` → `fruātur;`

120. **9:20** (punct) no comma before -que joining words; colon → ;
    **Apply:** `Judg.9.20` la: `Sichemītās,` → `Sichemītās`
    **Apply:** `Judg.9.20` la: `combūrat:` → `combūrat;`
    **Apply:** `Judg.9.20` la: `Sichemītīs,` → `Sichemītīs`

121. **9:21** (punct) participle phrase marked off, not the subject from its verb
    **Apply:** `Judg.9.21` la: `locūtus Jōthamus,` → `locūtus, Jōthamus`

122. **9:23** (punct) ablative absolute marked off
    **Apply:** `Judg.9.23` la: `Deus` → `Deus,`

123. **9:24** (punct) no commas round -que joining genitives; colon between tum members with commas of their own → ;
    **Apply:** `Judg.9.24` la: `crūdēlitātis,` → `crūdēlitātis`
    **Apply:** `Judg.9.24` la: `sanguinis,` → `sanguinis`
    **Apply:** `Judg.9.24` la: `occīderat:` → `occīderat;`

124. **9:25** (punct) ablative absolute marked off; colon → ;
    **Apply:** `Judg.9.25` la: `Sichemītæ` → `Sichemītæ,`
    **Apply:** `Judg.9.25` la: `dīripere:` → `dīripere;`

125. **9:28** (punct) colon before a speech no inquit introduces; aut/annōn alternatives stay lower case (flag: no change)
    **Apply:** `Judg.9.28` la: `dictitāre,` → `dictitāre:`

126. **9:31** (punct) no comma before the accusative and infinitive, nor before -que joining words
    **Apply:** `Judg.9.31` la: `doceant,` → `doceant`
    **Apply:** `Judg.9.31` la: `fīlium,` → `fīlium`

127. **9:34** (para,punct) 1738 ¶ and NRSVue break; participle phrase marked off
    **Apply:** `Judg.9.34` la: `\v 34` → `\p \v 34`
    **Apply:** `Judg.9.34` la: `Abimelechus` → `Abimelechus,`

128. **9:35** (punct) no comma before et joining the two participles of one ablative absolute
    **Apply:** `Judg.9.35` la: `Gaale,` → `Gaale`

129. **9:36** (para,punct) colon before a speech no inquit introduces; new speaker at Et Zebul
    **Apply:** `Judg.9.36` la: `Zebuli,` → `Zebuli:`
    **Apply:** `Judg.9.36` la: `dēscendentēs.”` → `dēscendentēs.” \p`

130. **9:38** (para,punct) new speaker; colon before a quotation no inquit introduces; relative clause marked off; colon → ;
    **Apply:** `Judg.9.38` la: `\v 38` → `\p \v 38`
    **Apply:** `Judg.9.38` la: `dīcēbās,` → `dīcēbās:`
    **Apply:** `Judg.9.38` la: `nīmīrum` → `nīmīrum,`
    **Apply:** `Judg.9.38` la: `dēspicābāre:` → `dēspicābāre;`

131. **9:41** (punct) colon leading into nothing → ;
    **Apply:** `Judg.9.41` la: `cōnsēdit:` → `cōnsēdit;`

132. **9:42** (punct) no comma before the accusative and infinitive
    **Apply:** `Judg.9.42` la: `esset,` → `esset`

133. **9:43** (punct) colons leading into nothing → ; (trace flag piuisas: 1738 misprint, edited text right)
    **Apply:** `Judg.9.43` la: `īnsidiīs:` → `īnsidiīs;`
    **Apply:** `Judg.9.43` la: `cædit:` → `cædit;`

134. **9:44** (punct) ; before the main clause after a dum clause → ,
    **Apply:** `Judg.9.44` la: `cædunt;` → `cædunt,`

135. **9:46** (para,punct) 1738 ¶ and NRSVue break; relative clause marked off both sides
    **Apply:** `Judg.9.46` la: `\v 46` → `\p \v 46`
    **Apply:** `Judg.9.46` la: `omnēs` → `omnēs,`

136. **9:49** (punct) participle phrase closed by a comma (a thousand = Hebrew)
    **Apply:** `Judg.9.49` la: `secūtī` → `secūtī,`

137. **9:51** (punct) colon leading into nothing → ;; detached apposition closed
    **Apply:** `Judg.9.51` la: `turris:` → `turris;`
    **Apply:** `Judg.9.51` la: `fēminæque` → `fēminæque,`

138. **9:53** (punct) ablative absolute marked off
    **Apply:** `Judg.9.53` la: `quædam` → `quædam,`

139. **9:55** (punct) participle phrase marked off; no comma before the accusative and infinitive
    **Apply:** `Judg.9.55` la: `Isrāēlītæ videntēs,` → `Isrāēlītæ, videntēs`

140. **10:1** (punct) 2.4 detached apposition marked off (Thōla, Phūæ fīlius,)
    **Apply:** `Judg.10.1` la: `Thōla` → `Thōla,`

141. **10:8** (punct) no comma inside the participle phrase after octōdecim (1738 has none)
    **Apply:** `Judg.10.8` la: `octōdecim,` → `octōdecim`

142. **10:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Judg.10.11` la: `objicere,` → `objicere`

143. **10:12** (punct) colon leading into no explanation (contrast ipsōs vērō) → ;
    **Apply:** `Judg.10.12` la: `dēfendisse:` → `dēfendisse;`

144. **10:13** (punct) colons (consequence; next reported clause) → ;
    **Apply:** `Judg.10.13` la: `servīsse:` → `servīsse;`
    **Apply:** `Judg.10.13` la: `esse:` → `esse;`

145. **10:15** (punct) participle phrase marked off from its subject; no comma before -que joining the participles; comma before the ut clause
    **Apply:** `Judg.10.15` la: `Isrāēlītæ` → `Isrāēlītæ,`
    **Apply:** `Judg.10.15` la: `cōnfessī,` → `cōnfessī`
    **Apply:** `Judg.10.15` la: `precātī` → `precātī,`

146. **11:2** (punct) colon leading into no explanation → ;
    **Apply:** `Judg.11.2` la: `cōnsēderat:` → `cōnsēderat;`

147. **11:11** (para,punct) \p: 1738's ¶ (the dialogue ends, Jephthah goes); participle phrase marked off after Jephtha
    **Apply:** `Judg.11.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Judg.11.11` la: `Jephtha` → `Jephtha,`

148. **11:13** (punct) no comma before the accusative and infinitive (eam … reddī)
    **Apply:** `Judg.11.13` la: `sē,` → `sē`

149. **11:16** (punct) colon after the cum clause before its main clause (11:17 mīsērunt) → ,
    **Apply:** `Judg.11.16` la: `pervēnissent:` → `pervēnissent,`

150. **11:17** (punct) comma closing the ablative absolute after the parenthesis (flag: brackets kept, an aside the sentence could lose)
    **Apply:** `Judg.11.17` la: `mīsērunt)` → `mīsērunt),`

151. **11:18** (punct) colon before nam → ;
    **Apply:** `Judg.11.18` la: `vēnērunt:` → `vēnērunt;`

152. **11:19** (punct) colon before the dependent cumque clause (11:20) → ,
    **Apply:** `Judg.11.19` la: `sēdēs:` → `sēdēs,`

153. **11:20** (punct) colon after the cum clause before its main clause (11:21 trādidit) → ,
    **Apply:** `Judg.11.20` la: `peteret:` → `peteret,`

154. **11:21** (punct) ablative absolute marked off on both sides (quī is no conjunction; 1738 qui, cæsis illis,)
    **Apply:** `Judg.11.21` la: `quī` → `quī,`

155. **11:26** (punct) colon after the cum clause before its main clause → ,
    **Apply:** `Judg.11.26` la: `Isrāēlītæ:` → `Isrāēlītæ,`

156. **11:29** (punct) participle phrase marked off after its subject
    **Apply:** `Judg.11.29` la: `Jephtha` → `Jephtha,`

157. **11:34** (punct) ruling 4B: no comma in a neque … neque list of short phrases
    **Apply:** `Judg.11.34` la: `ūllum,` → `ūllum`

158. **11:35** (punct) colon before a speech no inquit introduces (dīxit; 1738 dixit:); ablative absolute marked off (1738 ille, scissis vestimentis,)
    **Apply:** `Judg.11.35` la: `ille` → `ille,`
    **Apply:** `Judg.11.35` la: `vestīmentīs dīxit,` → `vestīmentīs, dīxit:`

159. **11:36** (para,punct) change of speaker; ; before the dependent postquam clause → ,
    **Apply:** `Judg.11.36` la: `\v 36` → `\p \v 36`
    **Apply:** `Judg.11.36` la: `prōmissiō;` → `prōmissiō,`

160. **11:38** (punct) colon before the relative quibus → ,; participle phrase marked off; verse-final colon leading into nothing → ;
    **Apply:** `Judg.11.38` la: `dīmittit:` → `dīmittit,`
    **Apply:** `Judg.11.38` la: `illa` → `illa,`
    **Apply:** `Judg.11.38` la: `dēflēvit:` → `dēflēvit;`

161. **12:1** (punct) no comma between subject and verb (bare participle); colon leading into nothing → ;
    **Apply:** `Judg.12.1` la: `Ephrāimītæ,` → `Ephrāimītæ`
    **Apply:** `Judg.12.1` la: `septentriōnēs:` → `septentriōnēs;`

162. **12:2** (punct) no comma before the accusative and infinitive; colon before the dependent clause (ā quibus cum vidēret) → ,
    **Apply:** `Judg.12.2` la: `respondit,` → `respondit`
    **Apply:** `Judg.12.2` la: `vocāvisse:` → `vocāvisse,`

163. **12:3** (punct) colon leading into a consequence, no explanation → ;
    **Apply:** `Judg.12.3` la: `reportāsse:` → `reportāsse;`

164. **12:4** (punct) relative clause marked off (1738 Ephraimitis, qui); no comma before the accusative and infinitive
    **Apply:** `Judg.12.4` la: `Ephrāimītīs quī` → `Ephrāimītīs, quī`
    **Apply:** `Judg.12.4` la: `objiciēbant,` → `objiciēbant`

165. **12:5** (punct) colon leading into no explanation → ;
    **Apply:** `Judg.12.5` la: `est:` → `est;`

166. **12:6** (punct) comma before the ut clause (1738 iubebant, vt)
    **Apply:** `Judg.12.6` la: `jubēbant` → `jubēbant,`

167. **12:9** (punct) cum clause marked off on both sides (1738 Is, quum)
    **Apply:** `Judg.12.9` la: `Is cum` → `Is, cum`

168. **12:13** (para,punct) new judge (NRSVue 12:13); detached apposition marked off
    **Apply:** `Judg.12.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Judg.12.13` la: `Abdōn` → `Abdōn,`

169. **12:14** (punct) postquam clause marked off on both sides
    **Apply:** `Judg.12.14` la: `Hic` → `Hic,`

170. **13:5** (punct) no comma before acc.+inf.; colon before enim → ;
    **Apply:** `Judg.13.5` la: `scītō,` → `scītō`
    **Apply:** `Judg.13.5` la: `admovenda:` → `admovenda;`

171. **13:6** (punct) no comma before acc.+inf.; colon leads into no speech or explanation (reported speech runs on) → ;
    **Apply:** `Judg.13.6` la: `nūntiat,` → `nūntiat`
    **Apply:** `Judg.13.6` la: `terribilem:` → `terribilem;`

172. **13:7** (punct) no comma before acc.+inf.; colon before enim → ;
    **Apply:** `Judg.13.7` la: `dīxisse,` → `dīxisse`
    **Apply:** `Judg.13.7` la: `vēscerētur:` → `vēscerētur;`

173. **13:8** (punct) speech with no inquit takes a colon
    **Apply:** `Judg.13.8` la: `est,` → `est:`

174. **13:10** (punct) no comma before acc.+inf.
    **Apply:** `Judg.13.10` la: `nūntiatque,` → `nūntiatque`

175. **13:11** (punct) participle phrase marked off
    **Apply:** `Judg.13.11` la: `Manōa` → `Manōa,`

176. **13:13** (para,punct) change of speaker (angel); speech with no inquit takes a colon
    **Apply:** `Judg.13.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Judg.13.13` la: `angelus,` → `angelus:`

177. **13:15** (para,punct) change of speaker (NRSVue break too); colon, no inquit; no comma before et joining infinitives under volumus
    **Apply:** `Judg.13.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Judg.13.15` la: `Manōa,` → `Manōa:`
    **Apply:** `Judg.13.15` la: `retinēre,` → `retinēre`

178. **13:20** (punct) colon leads into no speech or explanation; new action and subject → .
    **Apply:** `Judg.13.20` la: `ascendit: quō` → `ascendit. Quō`

179. **13:23** (para,punct) change of speaker (wife); colon, no inquit
    **Apply:** `Judg.13.23` la: `\v 23` → `\p \v 23`
    **Apply:** `Judg.13.23` la: `uxor,` → `uxor:`

180. **14:2** (punct) colon leads into no speech or explanation (reported speech runs on) → ;; ut clause marked off
    **Apply:** `Judg.14.2` la: `Palæstīnam: petere` → `Palæstīnam; petere,`

181. **14:3** (punct) colon before enim → ;
    **Apply:** `Judg.14.3` la: `adscīscat:` → `adscīscat;`

182. **14:4** (punct) no comma before acc.+inf.
    **Apply:** `Judg.14.4` la: `parentēs,` → `parentēs`

183. **14:6** (punct) participle phrase marked off both sides; colon → ; (1738 prints ;)
    **Apply:** `Judg.14.6` la: `quem` → `quem,`
    **Apply:** `Judg.14.6` la: `habēret:` → `habēret;`

184. **14:8** (punct) verse-final colon leads into no speech or list → ;
    **Apply:** `Judg.14.8` la: `melle:` → `melle;`

185. **14:9** (punct) participle phrase marked off; colons → ;; no comma before acc.+inf.
    **Apply:** `Judg.14.9` la: `mel volā` → `mel, volā`
    **Apply:** `Judg.14.9` la: `comedere:` → `comedere;`
    **Apply:** `Judg.14.9` la: `impertīvit:` → `impertīvit;`
    **Apply:** `Judg.14.9` la: `indicāvit,` → `indicāvit`

186. **14:10** (para,punct) 1738 ¶ and NRSVue break (the feast); verse-final colon → ;
    **Apply:** `Judg.14.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Judg.14.10` la: `adulēscentum:` → `adulēscentum;`

187. **14:11** (punct) ablative absolute marked off
    **Apply:** `Judg.14.11` la: `quī` → `quī,`

188. **14:12** (punct) speech with no inquit takes a colon; no comma before -que joining objects of dabō
    **Apply:** `Judg.14.12` la: `Samsōn,` → `Samsōn:`
    **Apply:** `Judg.14.12` la: `lintea,` → `lintea`

189. **14:13** (punct) no comma before -que joining objects of dabitis
    **Apply:** `Judg.14.13` la: `lintea,` → `lintea`

190. **14:15** (punct) both colons lead into no speech or explanation (reported speech runs on) → ;
    **Apply:** `Judg.14.15` la: `indicāret:` → `indicāret;`
    **Apply:** `Judg.14.15` la: `cremātūrōs:` → `cremātūrōs;`

191. **14:17** (punct) no comma before acc.+inf.; cum clause marked off both sides
    **Apply:** `Judg.14.17` la: `dēmōnstrābat,` → `dēmōnstrābat`
    **Apply:** `Judg.14.17` la: `illa` → `illa,`

192. **14:19** (para,punct) 1738 ¶ and NRSVue break: \m → \p; participle phrases marked off (closed after atque … accēnsus, not opened)
    **Apply:** `Judg.14.19` la: `\m \v 19 Deinde` → `\p \v 19 Deinde,`
    **Apply:** `Judg.14.19` la: `accēnsus` → `accēnsus,`

193. **15:2** (punct) colon leads into no speech or explanation (contrast, tamen) → ;
    **Apply:** `Judg.15.2` la: `locāsse:` → `locāsse;`

194. **15:3** (punct) participle phrase marked off; no comma before acc.+inf.; verse-final colon → ;
    **Apply:** `Judg.15.3` la: `Samsōn` → `Samsōn,`
    **Apply:** `Judg.15.3` la: `præfātus,` → `præfātus`
    **Apply:** `Judg.15.3` la: `discēdit:` → `discēdit;`

195. **15:9** (punct) ablative absolute closed by a comma
    **Apply:** `Judg.15.9` la: `castrīs` → `castrīs,`

196. **15:10** (punct) no comma before acc.+inf.
    **Apply:** `Judg.15.10` la: `respondent,` → `respondent`

197. **15:11** (punct) indirect question: ? → .; no comma after cūr before the nested cum clause
    **Apply:** `Judg.15.11` la: `cūr,` → `cūr`
    **Apply:** `Judg.15.11` la: `esset?` → `esset.`

198. **15:12** (punct) no comma before acc.+inf. (twice)
    **Apply:** `Judg.15.12` la: `respondisset,` → `respondisset`
    **Apply:** `Judg.15.12` la: `dēmōnstrant,` → `dēmōnstrant`

199. **15:15** (punct) speech (15:16) with no inquit → colon
    **Apply:** `Judg.15.15` la: `loquitur,` → `loquitur:`

200. **15:18** (para,punct) 1738 ¶ and NRSVue break; participle phrase marked off; speech with no inquit → colon
    **Apply:** `Judg.15.18` la: `\v 18 Deinde` → `\p \v 18 Deinde,`
    **Apply:** `Judg.15.18` la: `invocāvit,` → `invocāvit:`

201. **15:19** (punct) colon leads into a consequence, not an explanation → ;
    **Apply:** `Judg.15.19` la: `ēvāsit:` → `ēvāsit;`

202. **16:2** (punct) no comma before acc.+inf.
    **Apply:** `Judg.16.2` la: `intellēxērunt,` → `intellēxērunt`

203. **16:3** (punct) colon leads into no speech or explanation (next action) → ;
    **Apply:** `Judg.16.3` la: `prehendit:` → `prehendit;`

204. **16:5** (punct) ut clause marked off; no comma before et joining infinitives under possint; colon → ; (no speech or explanation). 1,100 each = Hebrew
    **Apply:** `Judg.16.5` la: `persuādentque` → `persuādentque,`
    **Apply:** `Judg.16.5` la: `vincere,` → `vincere`
    **Apply:** `Judg.16.5` la: `cōnstringere:` → `cōnstringere;`

205. **16:9** (punct) speech with no inquit takes a colon
    **Apply:** `Judg.16.9` la: `dīcit,` → `dīcit:`

206. **16:10** (punct) participle phrase marked off
    **Apply:** `Judg.16.10` la: `Dalila` → `Dalila,`

207. **16:13** (para,punct) third attempt: NRSVue break, Latin turns → \p; participle phrase and ut clause marked off; direct reply to her reported request = change of speaker → inline \p
    **Apply:** `Judg.16.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Judg.16.13` la: `Dalila` → `Dalila,`
    **Apply:** `Judg.16.13` la: `petit` → `petit,`
    **Apply:** `Judg.16.13` la: `valēret.` → `valēret. \p`

208. **16:14** (punct) colon → ; ; participle phrase marked off; 4B: no commas in et … et list of single words
    **Apply:** `Judg.16.14` la: `cōnsōpīvit:` → `cōnsōpīvit;`
    **Apply:** `Judg.16.14` la: `ille` → `ille,`
    **Apply:** `Judg.16.14` la: `clāvum,` → `clāvum`
    **Apply:** `Judg.16.14` la: `textum,` → `textum`

209. **16:18** (para,punct) NRSVue break; Latin turns to the lords' summons → \p; participle phrase marked off; comma before nam → ;
    **Apply:** `Judg.16.18` la: `\v 18` → `\p \v 18`
    **Apply:** `Judg.16.18` la: `Dalila` → `Dalila,`
    **Apply:** `Judg.16.18` la: `veniant,` → `veniant;`

210. **16:20** (punct) participle phrase marked off
    **Apply:** `Judg.16.20` la: `Ille` → `Ille,`
    **Apply:** `Judg.16.20` la: `experrēctus` → `experrēctus,`

211. **16:24** (punct) ablative absolute marked off (comma stood between subject and verb)
    **Apply:** `Judg.16.24` la: `vulgus` → `vulgus,`

212. **16:28** (para,punct) 1738 ¶ and NRSVue break (the prayer); speech with no inquit takes a colon
    **Apply:** `Judg.16.28` la: `\v 28` → `\p \v 28`
    **Apply:** `Judg.16.28` la: `invocat,` → `invocat:`

213. **16:30** (punct) relative quī aderant marked off; no comma before et joining phrases under one verb
    **Apply:** `Judg.16.30` la: `prīmātēs,` → `prīmātēs`
    **Apply:** `Judg.16.30` la: `omnēs` → `omnēs,`

214. **16:31** (punct) no comma before -que joining subjects of one verb. Twenty years = Hebrew
    **Apply:** `Judg.16.31` la: `frātrēs,` → `frātrēs`

215. **17:2** (punct) no comma before acc.+inf. 1,100 = Hebrew
    **Apply:** `Judg.17.2` la: `est,` → `est`

216. **17:7** (punct) verse-final colon leads into no speech or list; 17:8 can begin a sentence → .
    **Apply:** `Judg.17.7` la: `peregrīnus:` → `peregrīnus.`

217. **17:8** (punct) capital after 17:7's new full stop; participle phrase marked off
    **Apply:** `Judg.17.8` la: `is` → `Is,`

218. **17:9** (punct) indirect question marked off
    **Apply:** `Judg.17.9` la: `interrogātus` → `interrogātus,`

219. **17:10** (punct) ut clause and relative quā sit opus marked off. Ten pieces a year = Hebrew
    **Apply:** `Judg.17.10` la: `hortātur` → `hortātur,`
    **Apply:** `Judg.17.10` la: `vestemque` → `vestemque,`

220. **18:3** (punct) colon leads into no speech or explanation → ;
    **Apply:** `Judg.18.3` la: `dīvertērunt:` → `dīvertērunt;`

221. **18:5** (punct) indirect question marked off
    **Apply:** `Judg.18.5` la: `sciant` → `sciant,`

222. **18:7** (punct) no comma before et/aut joining words that share one verb or subject
    **Apply:** `Judg.18.7` la: `sēcūrē,` → `sēcūrē`
    **Apply:** `Judg.18.7` la: `facessente,` → `facessente`
    **Apply:** `Judg.18.7` la: `remōtōs,` → `remōtōs`

223. **18:8** (punct) indirect question and ut clause marked off; verse-final colon before enim (18:9) → ;
    **Apply:** `Judg.18.8` la: `interrogātī` → `interrogātī,`
    **Apply:** `Judg.18.8` la: `hortantur` → `hortantur,`
    **Apply:** `Judg.18.8` la: `invādant:` → `invādant;`

224. **18:9** (punct) colon leads into a consequence, not an explanation → ;
    **Apply:** `Judg.18.9` la: `bonam:` → `bonam;`

225. **18:11** (punct) verse-final colon before the relative unde (18:12), a dependent clause → ,. 600 = Hebrew
    **Apply:** `Judg.18.11` la: `Jūdæā:` → `Jūdæā,`

226. **18:14** (punct) relative clause and indirect question marked off
    **Apply:** `Judg.18.14` la: `quīnque` → `quīnque,`
    **Apply:** `Judg.18.14` la: `vidērent` → `vidērent,`

227. **18:17** (punct) 4B: no commas in et … et list of short items; verse-final colon leads into no speech → ;
    **Apply:** `Judg.18.17` la: `signum,` → `signum`
    **Apply:** `Judg.18.17` la: `ēphōdum,` → `ēphōdum`
    **Apply:** `Judg.18.17` la: `penetrālēs,` → `penetrālēs`
    **Apply:** `Judg.18.17` la: `capiunt:` → `capiunt;`

228. **18:19** (punct) ut clause marked off; no comma before the infinitive subject or before an
    **Apply:** `Judg.18.19` la: `jubent` → `jubent,`
    **Apply:** `Judg.18.19` la: `esse, ūnīus` → `esse ūnīus`
    **Apply:** `Judg.18.19` la: `esse, an` → `esse an`

229. **18:20** (punct) participle phrase marked off; comma between subject and object removed
    **Apply:** `Judg.18.20` la: `dēlectātus sacerdōs,` → `dēlectātus, sacerdōs`

230. **18:21** (para,punct) 1738 ¶ and NRSVue break; participle phrase marked off
    **Apply:** `Judg.18.21` la: `\v 21 Illī` → `\p \v 21 Illī,`

231. **18:22** (punct) ablative absolute closed by a comma; participle phrase marked off; verse-final colon leads into no speech (18:23 goes on with -que) → ;
    **Apply:** `Judg.18.22` la: `absentibus hominēs` → `absentibus, hominēs,`
    **Apply:** `Judg.18.22` la: `revocant:` → `revocant;`

232. **18:23** (punct) no comma before et joining the two participles; indirect question marked off
    **Apply:** `Judg.18.23` la: `conversīsque,` → `conversīsque`
    **Apply:** `Judg.18.23` la: `Micham` → `Micham,`
    **Apply:** `Judg.18.23` la: `habēret` → `habēret,`

233. **18:24** (punct) ablative absolute marked off (opening comma after Vōs); indirect question marked off; flag: ? et continues the run of questions, kept lower case
    **Apply:** `Judg.18.24` la: `“Vōs` → `“Vōs,`
    **Apply:** `Judg.18.24` la: `quæritis` → `quæritis,`

234. **18:26** (punct) participle phrase marked off
    **Apply:** `Judg.18.26` la: `Micha` → `Micha,`

235. **18:27** (punct) participle phrase and relative quæ fēcerat Micha marked off; colon → ; ; verse-final colon before proptereā quod (dependent) → ,
    **Apply:** `Judg.18.27` la: `Illī ea` → `Illī, ea,`
    **Apply:** `Judg.18.27` la: `adgrediuntur:` → `adgrediuntur;`
    **Apply:** `Judg.18.27` la: `dēfēnsōre:` → `dēfēnsōre,`

236. **18:29** (punct) verse-final colon leads into no speech or explanation (18:30 a new main clause) → ;
    **Apply:** `Judg.18.29` la: `vocārētur:` → `vocārētur;`

237. **18:30** (punct) no comma between subject and complement sacerdōtēs; verse-final colon → ;
    **Apply:** `Judg.18.30` la: `fīliī,` → `fīliī`
    **Apply:** `Judg.18.30` la: `gentis:` → `gentis;`

238. **19:1** (punct) participle phrase marked off; verse-final colon leads into no speech or explanation → ;
    **Apply:** `Judg.19.1` la: `quīdam` → `quīdam,`
    **Apply:** `Judg.19.1` la: `Jūdææ:` → `Jūdææ;`

239. **19:5** (punct) cum clause and ut clause marked off (1738 prints both commas)
    **Apply:** `Judg.19.5` la: `māne` → `māne,`
    **Apply:** `Judg.19.5` la: `socer` → `socer,`

240. **19:6** (punct) comma before ut clause
    **Apply:** `Judg.19.6` la: `socer` → `socer,`

241. **19:8** (punct) comma before ut clause
    **Apply:** `Judg.19.8` la: `socer` → `socer,`

242. **19:9** (punct) no comma before et joining two nouns; colon → ;
    **Apply:** `Judg.19.9` la: `concubīnā,` → `concubīnā`
    **Apply:** `Judg.19.9` la: `famulō:` → `famulō;`

243. **19:13** (punct) comma before ut clause
    **Apply:** `Judg.19.13` la: `jussitque` → `jussitque,`

244. **19:17** (punct) participle phrase marked off; indirect question marked off (1738 prints the comma)
    **Apply:** `Judg.19.17` la: `senex` → `senex,`
    **Apply:** `Judg.19.17` la: `eō` → `eō,`

245. **19:21** (punct) colon leads into no speech or explanation → ;
    **Apply:** `Judg.19.21` la: `abdūcit:` → `abdūcit;`

246. **19:22** (punct) ablative absolute obsessā domō marked off
    **Apply:** `Judg.19.22` la: `domō` → `domō,`

247. **19:23** (punct) participle phrase marked off; colon before a parallel command → ;
    **Apply:** `Judg.19.23` la: `paterfamiliās` → `paterfamiliās,`
    **Apply:** `Judg.19.23` la: `meam:` → `meam;`

248. **19:24** (punct) no comma before et joining two gerundives of one verb; second colon → ;
    **Apply:** `Judg.19.24` la: `stuprandās,` → `stuprandās`
    **Apply:** `Judg.19.24` la: `prōdūcam:` → `prōdūcam;`

249. **19:27** (para,punct) 1738 ¶ and NRSVue break here (morning); ubi clause marked off
    **Apply:** `Judg.19.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Judg.19.27` la: `dominus` → `dominus,`

250. **19:30** (punct) no comma before aut joining infinitives; colon before a consequence → ;
    **Apply:** `Judg.19.30` la: `exstitisse,` → `exstitisse`
    **Apply:** `Judg.19.30` la: `diem:` → `diem;`

251. **20:3** (punct) verse-final colon closes an ablative absolute before respondit (20:4) → ,
    **Apply:** `Judg.20.3` la: `fuisset:` → `fuisset,`

252. **20:10** (punct) no comma before et joining two gerundives under one ad
    **Apply:** `Judg.20.10` la: `gerendās,` → `gerendās`

253. **20:14** (punct) verse-final colon leads into no explanation → ;
    **Apply:** `Judg.20.14` la: `exīrent:` → `exīrent;`

254. **20:22** (punct) ablative absolute marked off
    **Apply:** `Judg.20.22` la: `cōpiæ` → `cōpiæ,`

255. **20:24** (punct) verse-final colon before a relative continuation (adversum quōs) → ;
    **Apply:** `Judg.20.24` la: `secundō:` → `secundō;`

256. **20:28** (punct) apposition marked off; indirect question (quæsīvērunt, 20:27) takes no ? → .; ; before nam
    **Apply:** `Judg.20.28` la: `Phīnees` → `Phīnees,`
    **Apply:** `Judg.20.28` la: `contrā?` → `contrā.`
    **Apply:** `Judg.20.28` la: `īrent:` → `īrent;`

257. **20:29** (punct) ablative absolute marked off
    **Apply:** `Judg.20.29` la: `Isrāēlītæ` → `Isrāēlītæ,`

258. **20:30** (punct) verse-final colon before a relative continuation → ;
    **Apply:** `Judg.20.30` la: `ōrdinārunt:` → `ōrdinārunt;`

259. **20:34** (punct) colon → ;; ablative absolute closed by a comma before Jōva (20:35)
    **Apply:** `Judg.20.34` la: `dēlēcta:` → `dēlēcta;`
    **Apply:** `Judg.20.34` la: `prœliō` → `prœliō,`

260. **20:39** (punct) comma opens the ubi clause of 20:40 (closed after vīdērunt, 20:41)
    **Apply:** `Judg.20.39` la: `fēcerant)` → `fēcerant),`

261. **20:42** (punct) colon before a relative continuation → ;
    **Apply:** `Judg.20.42` la: `petīvērunt:` → `petīvērunt;`

262. **20:43** (punct) no comma before et joining two participles of one verb (sunt)
    **Apply:** `Judg.20.43` la: `Benjamītæ,` → `Benjamītæ`

263. **20:47** (punct) participle phrase marked off; colon → ;
    **Apply:** `Judg.20.47` la: `Reliquī` → `Reliquī,`
    **Apply:** `Judg.20.47` la: `sescentī:` → `sescentī;`

264. **20:48** (punct) participle phrase marked off; colon → ;
    **Apply:** `Judg.20.48` la: `autem` → `autem,`
    **Apply:** `Judg.20.48` la: `dēlēvērunt:` → `dēlēvērunt;`

265. **21:2** (punct) no comma before the accusative and infinitive (21:3 Isrāēlītīs accidisse)
    **Apply:** `Judg.21.2` la: `sunt,` → `sunt`

266. **21:4** (punct) verse-final colon leads into no explanation (ac … quæsīvērunt) → ;
    **Apply:** `Judg.21.4` la: `fēcērunt:` → `fēcērunt;`

267. **21:7** (punct) indirect question marked off; no comma before the accusative and infinitive
    **Apply:** `Judg.21.7` la: `sollicitī` → `sollicitī,`
    **Apply:** `Judg.21.7` la: `jūrāssent,` → `jūrāssent`

268. **21:8** (punct) indirect question marked off
    **Apply:** `Judg.21.8` la: `quærēbant` → `quærēbant,`

269. **21:12** (punct) no comma before et joining two predicates of puellæ
    **Apply:** `Judg.21.12` la: `virginēs,` → `virginēs`

270. **21:13** (punct) verse-final colon leads into no explanation → ;
    **Apply:** `Judg.21.13` la: `offerrent:` → `offerrent;`

271. **21:22** (punct) comma before ut clause
    **Apply:** `Judg.21.22` la: `rogābimus` → `rogābimus,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

272. **1:30** (para) ¶ 1738 and NRSVue (each tribe its paragraph)
    **Apply:** `Judg.1.30` la: `\v 30` → `\p \v 30`

273. **1:34** (para) ¶ 1738 and NRSVue
    **Apply:** `Judg.1.34` la: `\v 34` → `\p \v 34`

274. **6:15** (para) change of speaker → \p
    **Apply:** `Judg.6.15` la: `\v 15` → `\p \v 15`

275. **6:16** (para) change of speaker → \p
    **Apply:** `Judg.6.16` la: `\v 16` → `\p \v 16`

276. **6:17** (para) change of speaker → \p
    **Apply:** `Judg.6.17` la: `\v 17` → `\p \v 17`

277. **6:18** (para) change of speaker inside the verse → inline \p before Et ille
    **Apply:** `Judg.6.18` la: `appōnam.”` → `appōnam.” \p`

278. **6:23** (para) change of speaker (Gideon → Jōva) → \p
    **Apply:** `Judg.6.23` la: `\v 23` → `\p \v 23`

279. **7:14** (para) change of speaker (the dreamer → his companion) → \p
    **Apply:** `Judg.7.14` la: `\v 14` → `\p \v 14`

280. **8:6** (para) new speaker: direct reply to Gideon's reported request
    **Apply:** `Judg.8.6` la: `\v 6` → `\p \v 6`

281. **8:10** (para) new scene (autem, the kings' position); NRSVue breaks here. Numbers 15,000 and 120,000 = Hebrew
    **Apply:** `Judg.8.10` la: `\v 10` → `\p \v 10`

282. **8:18** (para) 1738 ¶ and NRSVue break at 18; new speaker at Cui illī
    **Apply:** `Judg.8.18` la: `\v 18` → `\p \v 18`
    **Apply:** `Judg.8.18` la: `perēmistis?”` → `perēmistis?” \p`

283. **8:19** (para) new speaker (Gideon answers)
    **Apply:** `Judg.8.19` la: `\v 19` → `\p \v 19`

284. **8:20** (para) new speaker: the sentence that introduces Zeba and Salmana's speech (8:21) begins at Cumque
    **Apply:** `Judg.8.20` la: `eōs.”` → `eōs.” \p`

285. **8:29** (para) 1738 ¶ and NRSVue break; new section
    **Apply:** `Judg.8.29` la: `\v 29` → `\p \v 29`

286. **9:26** (para) 1738 ¶ and NRSVue break (Gaal episode)
    **Apply:** `Judg.9.26` la: `\v 26` → `\p \v 26`

287. **9:37** (para) new speaker (Gaal)
    **Apply:** `Judg.9.37` la: `\v 37` → `\p \v 37`

288. **11:8** (para) change of speaker: direct reply to Jephthah's reported answer
    **Apply:** `Judg.11.8` la: `\v 8` → `\p \v 8`

289. **11:9** (para) change of speaker
    **Apply:** `Judg.11.9` la: `\v 9` → `\p \v 9`

290. **11:10** (para) change of speaker
    **Apply:** `Judg.11.10` la: `\v 10` → `\p \v 10`

291. **12:11** (para) new judge, as 10:3 and 12:8 (NRSVue 12:11)
    **Apply:** `Judg.12.11` la: `\v 11` → `\p \v 11`

292. **13:18** (para) change of speaker (angel)
    **Apply:** `Judg.13.18` la: `\v 18` → `\p \v 18`

293. **13:24** (para) new episode (birth); NRSVue break
    **Apply:** `Judg.13.24` la: `\v 24` → `\p \v 24`

294. **14:5** (para) 1738 ¶ and NRSVue break; new journey
    **Apply:** `Judg.14.5` la: `\v 5` → `\p \v 5`

295. **14:18** (para) change of speaker: \m → \p before Et ille
    **Apply:** `Judg.14.18` la: `\m Et` → `\p Et`

296. **18:25** (para) change of speaker (the Danites answer Micah)
    **Apply:** `Judg.18.25` la: `\v 25` → `\p \v 25`

297. **19:18** (para) direct reply to the old man's reported question: change of speaker
    **Apply:** `Judg.19.18` la: `\v 18` → `\p \v 18`

298. **19:20** (para) change of speaker
    **Apply:** `Judg.19.20` la: `\v 20` → `\p \v 20`

## Edge cases, for Nathan

**Decision:** accept all, as Claude recommended (Nathan, 2026-12-13: "Accept them")

Claude's recommendation: accept all 47. The verse moves (3:18–19 *Ipse … dīcit:* with its speech, 4:14–15 *Tum Baracus … dēscendit*, 9:7–8 *Audīte mē … audiet*, 9:32–33 *ac māne … invādat*, 20:11–12 *hominēs … mīsērunt*) put the words in the verse where the Hebrew and the KJV have them; each checked against the settled text: the same words in the same order, and no *inquit* parted from its speech. 4:7 *Jābīniī* → *Jābīnis*: Castellio declines the name in the third declension everywhere else (*Iabinem* 4:17, *Iabine*, dative *Iabini* Ps 83:9), and 1738's lower-case *iabinii* looks like a misprint; the genitive is *Jābīnis*. The paragraphs follow 1738's ¶ (9:6, 11:40, 15:6, 16:29, 17:6) or the NRSVue where 1738 has none (2:11, 3:24, 7:2, 7:4, 7:19, 10:10, 10:17, 12:7, 15:14); 3:16 and 6:35 put the NRSVue's break at the nearest end of Castellio's sentence. The colons, commas and the 5:30 list follow the rule card; 1:31's *neque* list follows ruling 4B. 11:7 keeps its `?` (item narrowed: see it). Checked and left: 20:23 *Jōvam audīssent*, which 1573 prints too (*Iouam audiuiſſent*, MDZ search), so Castellio's own; 18:30 *Mōsis nepōs* (the main Hebrew reading); the four trace flags (4:4 the approved *conjūnx* rule; 9:43, 19:9, 20:23 1738 misprints documented in `judg-orig.md`); the notes at 14:15, 15:19 and 18:2. The readers' slips are applied: 5:5 *Sīna* (subject), 1:27 *Jeblamēnsēs*, 11:1 *Galaādī*; the same *Galaadī* in eight settled verses of Numbers, Deuteronomy, Joshua and 1 Chronicles is proposed in `data/review/galaadi-macron.md`.

299. **1:7** (punct) no comma before acc.+inf.; participle phrase marked off; first colon → ; (edge), second colon → . before the new action Dēductusque
    **Apply:** `Judg.1.7` la: `dīxit,` → `dīxit`
    **Apply:** `Judg.1.7` la: `quī` → `quī,`
    **Apply:** `Judg.1.7` la: `colligerent:` → `colligerent;`
    **Apply:** `Judg.1.7` la: `fierī: dēductusque` → `fierī. Dēductusque`

300. **1:31** (para,punct) ¶ 1738 and NRSVue; ruling 4B no commas in a neque … neque list of single words (edge: first member carries the subject); colon → ;
    **Apply:** `Judg.1.31` la: `\v 31` → `\p \v 31`
    **Apply:** `Judg.1.31` la: `Accōnēnsēs,` → `Accōnēnsēs`
    **Apply:** `Judg.1.31` la: `Sīdōniōs,` → `Sīdōniōs`
    **Apply:** `Judg.1.31` la: `Ahalābēnsēs,` → `Ahalābēnsēs`
    **Apply:** `Judg.1.31` la: `Axībēnsēs,` → `Axībēnsēs`
    **Apply:** `Judg.1.31` la: `Helbānōs,` → `Helbānōs`
    **Apply:** `Judg.1.31` la: `Aphecēnsēs,` → `Aphecēnsēs`
    **Apply:** `Judg.1.31` la: `Rohōbēnsēs:` → `Rohōbēnsēs;`

301. **2:11** (para,punct) para: Latin turns (Itaque, the apostasy) and NRSVue, 1738 none (edge); no comma after et before the ablative absolute
    **Apply:** `Judg.2.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Judg.2.11` la: `et,` → `et`

302. **2:14** (punct) participle phrase marked off instead of a comma between subject and verb (edge)
    **Apply:** `Judg.2.14` la: `Quārē` → `Quārē,`
    **Apply:** `Judg.2.14` la: `Isrāēlītās Jōva,` → `Isrāēlītās, Jōva`

303. **2:20** (punct) participle phrase marked off; no comma between subject and verb (edge, as 2:14)
    **Apply:** `Judg.2.20` la: `Quamobrem` → `Quamobrem,`
    **Apply:** `Judg.2.20` la: `Isrāēlītīs Jōva,` → `Isrāēlītīs, Jōva`

304. **3:8** (para,punct) para: ¶ 1738, NRSVue's Othniel section (at 7, inside Castellio's sentence 5–7); participle phrase closed, no comma between subject and verb (edge)
    **Apply:** `Judg.3.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Judg.3.8` la: `Isrāēlītās Jōva,` → `Isrāēlītās, Jōva`

305. **3:16** (para) ¶ 1738; NRSVue's break at 15 falls inside Castellio's sentence 14–15 (edge)
    **Apply:** `Judg.3.16` la: `\v 16` → `\p \v 16`

306. **3:18** (slip) boundary: Hebrew v.19 begins with his return from the idols; Ipse … dīcit moves to v.19 with its speech (a sentence of its own, inquit kept with the speech)
    **Apply:** `Judg.3.18` la: `attulerant. Ipse ā simulācrīs, quæ erant apud Galgala, reversus, sīc Eglōnī dīcit:` → `attulerant.`

307. **3:19** (slip,punct) boundary move from v.18 (Hebrew); participle phrase marked off (comma after Ipse)
    **Apply:** `Judg.3.19` la: `19` → `19 Ipse, ā simulācrīs, quæ erant apud Galgala, reversus, sīc Eglōnī dīcit:`

308. **3:24** (para,punct) para: NRSVue, new scene (the servants), 1738 none (edge); no comma before acc.+inf.
    **Apply:** `Judg.3.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Judg.3.24` la: `arbitrābantur,` → `arbitrābantur`

309. **4:7** (slip,punct) edge: S? Jābīniī (1738 iabinii, 1750 the same) is the only 2nd-decl. form; the text declines Jābīn, Jābīnem, Jābīne, Jābīnī (dat.), so gen. Jābīnis; also detached apposition opened with a comma
    **Apply:** `Judg.4.7` la: `Sīsaram Jābīniī` → `Sīsaram, Jābīnis`

310. **4:14** (slip,punct) edge: verse boundary: Barak's descent with the ten thousand ends 4:14 in the Hebrew (and KJV), a whole sentence of Castellio's, moved from 4:15 with no word changed; colon before enim → ;
    **Apply:** `Judg.4.14` la: `proficīscerētur:` → `proficīscerētur;`
    **Apply:** `Judg.4.14` la: `præīret.` → `præīret. Tum Baracus dē Thabōre monte dēscendit, decem hominum mīllibus eum subsequentibus.`

311. **4:15** (slip,punct) edge: first sentence moved to 4:14 (Hebrew 4:14b); no comma before -que joining objects of one verb
    **Apply:** `Judg.4.15` la: `Tum Baracus dē Thabōre monte dēscendit, decem hominum mīllibus eum subsequentibus. Et` → `Et`
    **Apply:** `Judg.4.15` la: `Sīsaram,` → `Sīsaram`

312. **5:7** (punct) colons leading into nothing → ;. edge: verse-final ; before 5:8's connecting relative quī (a main clause in sense); , if the relative is taken as dependent
    **Apply:** `Judg.5.7` la: `pāgī:` → `pāgī;`
    **Apply:** `Judg.5.7` la: `Isrāēlītīs:` → `Isrāēlītīs;`

313. **5:16** (punct) edge: colon inside the one question (the refrain apud rīvōs … resumes 5:15b's address) → ,
    **Apply:** `Judg.5.16` la: `bālātum:` → `bālātum,`

314. **5:30** (punct) edge: the list of spoil begun after 5:29's colon: items with no commas of their own take , not ; or :
    **Apply:** `Judg.5.30` la: `Sīsaræ;` → `Sīsaræ,`
    **Apply:** `Judg.5.30` la: `intertextam:` → `intertextam,`

315. **6:35** (para,punct) 4B: no commas in the et … et list (high); speech with no inquit takes a colon (high); edge: . and inline \p before the connective Quibus, so the fleece prayer begins a paragraph (1738 ¶ and NRSVue section at 6:36) without breaking inside Castellio's sentence
    **Apply:** `Judg.6.35` la: `Āsēriānōs,` → `Āsēriānōs`
    **Apply:** `Judg.6.35` la: `Zabulōniōs,` → `Zabulōniōs`
    **Apply:** `Judg.6.35` la: `Nephthālēnsēs, quibus` → `Nephthālēnsēs. \p Quibus`
    **Apply:** `Judg.6.35` la: `adloquitur,` → `adloquitur:`

316. **7:2** (para,punct) no comma before acc.+inf. (twice) or comparative quam (high); edge: \p, Jōva's instruction turns the scene from the camp (NRSVue breaks here; 1738 does not)
    **Apply:** `Judg.7.2` la: `\v 2` → `\p \v 2`
    **Apply:** `Judg.7.2` la: `monuit,` → `monuit`
    **Apply:** `Judg.7.2` la: `habēre,` → `habēre`
    **Apply:** `Judg.7.2` la: `jactārent,` → `jactārent`

317. **7:4** (para,punct) two colons leading into nothing → ; (high); edge: \p at the second test (NRSVue breaks here; 1738 does not)
    **Apply:** `Judg.7.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Judg.7.4` la: `aquās:` → `aquās;`
    **Apply:** `Judg.7.4` la: `probātūrum:` → `probātūrum;`

318. **7:10** (punct) edge: relative clause quæ dīcerentur marked off inside the ablative absolute, no comma between cōnfirmātus and castra invāderet
    **Apply:** `Judg.7.10` la: `audītīs` → `audītīs,`
    **Apply:** `Judg.7.10` la: `cōnfirmātus,` → `cōnfirmātus`

319. **7:19** (para,punct) ablative absolute excitātīs custōdibus marked off; verse-final colon → . (7:20 begins Tum) (high); edge: \p, the attack after Gideon's orders (NRSVue breaks here)
    **Apply:** `Judg.7.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Judg.7.19` la: `custōdibus` → `custōdibus,`
    **Apply:** `Judg.7.19` la: `conlīdunt:` → `conlīdunt.`

320. **8:11** (punct) participle phrase marked off after the subject (Castellio's comma after viā kept)
    **Apply:** `Judg.8.11` la: `Gedeōn` → `Gedeōn,`

321. **8:27** (punct) colon before the connecting relative quæ rēs → ;
    **Apply:** `Judg.8.27` la: `cultus:` → `cultus;`

322. **8:28** (punct) no comma between subject and verb phrase (participle taken as attributive)
    **Apply:** `Judg.8.28` la: `Madiānītæ,` → `Madiānītæ`

323. **8:33** (para,punct) ablative absolute and participle phrase marked off; para: apostasy after his death, NRSVue breaks at 33
    **Apply:** `Judg.8.33` la: `\v 33` → `\p \v 33`
    **Apply:** `Judg.8.33` la: `Gedeōne Isrāēlītæ` → `Gedeōne, Isrāēlītæ,`

324. **9:4** (punct) no comma between object and verb; verse-final colon → , (9:5 -que continues the clause). Seventy = Hebrew
    **Apply:** `Judg.9.4` la: `levēs,` → `levēs`
    **Apply:** `Judg.9.4` la: `indūcit:` → `indūcit,`

325. **9:6** (para,punct) 1738 ¶ (Deinde, new action); no comma before -que joining subjects
    **Apply:** `Judg.9.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Judg.9.6` la: `Sichemītæ,` → `Sichemītæ`

326. **9:7** (slip,para) verse boundary: Hebrew 9:7 holds 'listen to me … God may listen to you'; the sentence moves whole from 9:8, speech stays with its introduction
    **Apply:** `Judg.9.7` la: `modum:` → `modum: “Audīte mē, Sichemītæ, et Deus vōs audiet.`

327. **9:8** (slip) verse boundary: opening sentence of the speech moved to 9:7 (Hebrew)
    **Apply:** `Judg.9.8` la: `“Audīte mē, Sichemītæ, et Deus vōs audiet. Cum` → `Cum`

328. **9:32** (slip) verse boundary: Hebrew 9:33 begins with the morning attack; ac māne … invādat moves to 9:33 (sentence already spans both verses)
    **Apply:** `Judg.9.32` la: `īnsidiīs, ac māne sub ortum sōlis surgat, oppidumque invādat;` → `īnsidiīs,`

329. **9:33** (slip) verse boundary moved from 9:32 (Hebrew)
    **Apply:** `Judg.9.33` la: `33` → `33 ac māne sub ortum sōlis surgat, oppidumque invādat;`

330. **9:47** (punct) no comma inside 'Quod cum' (as 9:7) nor before the accusative and infinitive
    **Apply:** `Judg.9.47` la: `Quod,` → `Quod`
    **Apply:** `Judg.9.47` la: `nūntiātum,` → `nūntiātum`

331. **10:10** (para,punct) edge: \p (new sentence, Israel's cry; NRSVue 10:10; 1738 none); high: ablative absolute marked off inside the relative
    **Apply:** `Judg.10.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Judg.10.10` la: `quī` → `quī,`
    **Apply:** `Judg.10.10` la: `omissō` → `omissō,`

332. **10:17** (para,punct) edge: \p (new scene, the armies gather; NRSVue 10:17; 1738 none); high: no comma before et inside the ablative absolute
    **Apply:** `Judg.10.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Judg.10.17` la: `Ammonītīs,` → `Ammonītīs`

333. **11:7** (punct) no comma before the accusative and infinitive; colon → ;. The reader also took *cūr … veniant?* for an indirect question and dropped its `?`; Claude keeps it: it is Jephthah's own question carried into reported speech (a rhetorical question of oratio obliqua, depending on no verb of asking), not an indirect question, and style-rules.md 1 takes the `?` away only from those
    **Apply:** `Judg.11.7` la: `respondet,` → `respondet`
    **Apply:** `Judg.11.7` la: `fuisse:` → `fuisse;`

334. **11:40** (para) edge: \p at 1738's ¶ (the custom, a coda); NRSVue runs on
    **Apply:** `Judg.11.40` la: `\v 40` → `\p \v 40`

335. **12:7** (para) edge: \p for Jephthah's death notice (NRSVue 12:7; 1738 none)
    **Apply:** `Judg.12.7` la: `\v 7` → `\p \v 7`

336. **13:16** (para,punct) change of speaker; colon → ; (contrast); no comma before acc.+inf.; edge: verse-final comma → . so that 13:17 (Manoah's question) can begin a paragraph
    **Apply:** `Judg.13.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Judg.13.16` la: `gustābō:` → `gustābō;`
    **Apply:** `Judg.13.16` la: `Manōa,` → `Manōa`
    **Apply:** `Judg.13.16` la: `esse,` → `esse.`

337. **13:17** (para,punct) edge, with 13:16: change of speaker (Manoah) → new paragraph, Itaque capitalised
    **Apply:** `Judg.13.17` la: `\v 17 itaque` → `\p \v 17 Itaque`

338. **13:21** (punct) colon → ; ; no comma before acc.+inf. angelum esse; edge: participle phrase marked off round its subject; speech with no inquit (13:22) → colon
    **Apply:** `Judg.13.21` la: `angelus:` → `angelus;`
    **Apply:** `Judg.13.21` la: `tum` → `tum,`
    **Apply:** `Judg.13.21` la: `Manōa,` → `Manōa`
    **Apply:** `Judg.13.21` la: `uxōrī,` → `uxōrī:`

339. **15:6** (para) edge: 1738 ¶ and the Latin turns to the Philistines' revenge; NRSVue has no break
    **Apply:** `Judg.15.6` la: `\v 6` → `\p \v 6`

340. **15:14** (para,punct) simul ac clause marked off after the relative subject Quī (1738 prints Qui,); edge: new paragraph at the arrival at Lehi, NRSVue break, no 1738 ¶
    **Apply:** `Judg.15.14` la: `\v 14 Quī` → `\p \v 14 Quī,`

341. **16:29** (para,punct) edge: 1738 ¶ and the Latin turns from prayer to deed, NRSVue none; speech (16:30) introduced by prōlocūtus, no inquit → colon
    **Apply:** `Judg.16.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Judg.16.29` la: `prōlocūtus,` → `prōlocūtus:`

342. **17:6** (para) edge: 1738 ¶ for the narrator's refrain (as at 18:1); NRSVue keeps it in the 17:1 paragraph
    **Apply:** `Judg.17.6` la: `\v 6` → `\p \v 6`

343. **19:25** (punct) colon → ; (high); edge: the two participles taken as one phrase marked off, no comma before et
    **Apply:** `Judg.19.25` la: `ēdūcit:` → `ēdūcit;`
    **Apply:** `Judg.19.25` la: `eam` → `eam,`
    **Apply:** `Judg.19.25` la: `cōnstuprātam,` → `cōnstuprātam`

344. **20:11** (slip) verse boundary: hominēs … mīsērunt is the Hebrew's 20:12 (the sending); moved to 20:12, no word or order changed
    **Apply:** `Judg.20.11` la: `oppidum, hominēs in omnem Benjamītārum tribum mīsērunt,` → `oppidum,`

345. **20:12** (slip) receives hominēs … mīsērunt from 20:11 (Hebrew 20:12 וַיִּשְׁלְחוּ … אֲנָשִׁים)
    **Apply:** `Judg.20.12` la: `12` → `12 hominēs in omnem Benjamītārum tribum mīsērunt,`
