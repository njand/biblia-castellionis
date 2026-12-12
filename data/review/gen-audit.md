# Gen: the final audit's changes

Built by `python -m pipeline audit Gen --proposals` from the readers' verses (`data/review/audit/Gen/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:14** (slip,punct) S: 1738 exsisterent (Gen.orig.tsv, read on leaf 61), text's form exsisteret 1:3, 1:6; et … et list of single words without commas
    **Apply:** `Gen.1.14` la: `existerent` → `exsisterent`
    **Apply:** `Gen.1.14` la: `signa,` → `signa`
    **Apply:** `Gen.1.14` la: `tempora,` → `tempora`

2. **3:18** (slip) S: 1738 Quum ipsa (conjunction, Castellio's quum ≠ preposition cum; cf. 3:19 Cum vultus): ipsa nominative, the ground, subject of prōcreābit
    **Apply:** `Gen.3.18` la: `ipsā` → `ipsa`

3. **3:19** (slip) S: ortūs → ortus (participle nom. sg.; as 3:23 ortus erat)
    **Apply:** `Gen.3.19` la: `ortūs` → `ortus`

4. **15:7** (slip) S: 1738 cum (it spells the conjunction quum, 15:2), no ablative, no main verb otherwise; Hebrew אֵלָיו ‘to him’ → eum
    **Apply:** `Gen.15.7` la: `cum` → `eum`

5. **16:5** (slip) edge S: 1738 as read sit (f/long-s look alike); ‘may wrong be done me through you’ is no sense, fit = I am wronged through you (Hebrew ‘my wrong be on you’); checked by Claude: leaf 74 prints fit, the f with its crossbar (crop 1738-gen16-5.jpg)
    **Apply:** `Gen.16.5` la: `sit injūria.` → `fit injūria.`

6. **20:14** (slip,punct) S: dēdit (dēdō, present) for dedit (dō, perfect; 1738 dedit); no comma in an et … et list of single words
    **Apply:** `Gen.20.14` la: `pecora,` → `pecora`
    **Apply:** `Gen.20.14` la: `bovēs,` → `bovēs`
    **Apply:** `Gen.20.14` la: `servōs,` → `servōs`
    **Apply:** `Gen.20.14` la: `dēdit,` → `dedit,`

7. **36:4** (slip,punct) S: ablative Adā (as 36:10, 36:12); colon → ; (parallel clauses)
    **Apply:** `Gen.36.4` la: `Ada` → `Adā`
    **Apply:** `Gen.36.4` la: `Elīphazum:` → `Elīphazum;`

8. **37:25** (slip,para,punct) S: 1738 cætum, Gaffiot cœtus; ¶ in 1738 and NRSVue; no commas in a list of single words joined by et/atque
    **Apply:** `Gen.37.25` la: `\v 25` → `\p \v 25`
    **Apply:** `Gen.37.25` la: `cætum` → `cœtum`
    **Apply:** `Gen.37.25` la: `portābant,` → `portābant`
    **Apply:** `Gen.37.25` la: `rēsīnam,` → `rēsīnam`

9. **40:3** (slip) S: 1738 custodia, the subject of erat; ablative macron makes no sense
    **Apply:** `Gen.40.3` la: `custōdiā` → `custōdia`

10. **44:28** (slip) S: 1738 prints nec (leaf 107, read on the page, crop 1738-gen44-28.jpg); nē was misread (Claude)
    **Apply:** `Gen.44.28` la: `nē` → `nec`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

11. **6:17** (form,punct) 1738 exstinguantur (Gaffiot exstinguō; exstīncta 7.21); relative clause marked off both sides, as 1738
    **Apply:** `Gen.6.17` la: `omnia` → `omnia,`
    **Apply:** `Gen.6.17` la: `terrīs extinguantur.` → `terrīs, exstinguantur.`

12. **24:12** (form) prōsperōs → prosperōs: Gaffiot prospĕr, prospĕrus; the text's prosperē, prosperum elsewhere
    **Apply:** `Gen.24.12` la: `prōsperōs` → `prosperōs`

13. **26:29** (form) bonā ablative, agreeing with ūllā rē (adficere + abl.); print bona unmarked
    **Apply:** `Gen.26.29` la: `bona` → `bonā`

14. **27:44** (form) S: īrā → īra, nominative subject of dēferveat
    **Apply:** `Gen.27.44` la: `īrā` → `īra`

15. **31:27** (form) Gaffiot cithara (the text's form 50 times, cy- 3)
    **Apply:** `Gen.31.27` la: `cytharārum` → `citharārum`

16. **35:7** (form) Gaffiot exstruō (extruō a variant); the text has exstrūx- four times in Genesis (33:20), extrūx- only here
    **Apply:** `Gen.35.7` la: `extrūxit,` → `exstrūxit,`

17. **41:12** (form,punct) Hebræus as 39:17 and the text elsewhere (Claude); verse-final colon → ; (ejusque … comprobāvit goes on)
    **Apply:** `Gen.41.12` la: `ebræus,` → `Hebræus,`
    **Apply:** `Gen.41.12` la: `utrīque:` → `utrīque;`

18. **42:28** (punct,form) no comma before the accusative and infinitive; participle phrase marked off; cūr nam → cūrnam as the text has it elsewhere (2 Sam, 1 Kgs, Jer)
    **Apply:** `Gen.42.28` la: `admonet,` → `admonet`
    **Apply:** `Gen.42.28` la: `illī` → `illī,`
    **Apply:** `Gen.42.28` la: `cūr nam` → `cūrnam`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

19. **1:26** (quote) speech ends here (27 is narrative): close ”; clears the chapter-end flag
    **Apply:** `Gen.1.26` la: `movētur.` → `movētur.”`

20. **3:14** (quote) the speech runs from the prose line into the poetry inside one sentence: no reopening “ (as everywhere else in the edition; Claude)
    **Apply:** `Gen.3.14` la: `“Eris` → `Eris`

21. **3:17** (quote) the speech runs from the prose line into the poetry inside one sentence: no reopening “ (Claude)
    **Apply:** `Gen.3.17` la: `“Erit` → `Erit`

22. **6:21** (quote,punct) God's speech (6.13–21) closes here; no comma inside a short tum … tum pair
    **Apply:** `Gen.6.21` la: `tuum,` → `tuum`
    **Apply:** `Gen.6.21` la: `comportātō.` → `comportātō.”`

23. **9:4** (para,quote) no break inside God's one speech: Tantum continues, no ¶, NRSVue none; “ goes with the \p
    **Apply:** `Gen.9.4` la: `\p \v 4 “Tantum` → `\v 4 Tantum`

24. **9:6** (quote,punct) not a quotation: ut … fundātur (subj.) continues 9.5's sentence; stray “ (never closed) out, capital off, no comma after ut before the nested clause
    **Apply:** `Gen.9.6` la: `ut,` → `ut`
    **Apply:** `Gen.9.6` la: `“Quoniam` → `quoniam`

25. **9:27** (quote) Noah's speech closes at its end (flag: “ open at chapter's end)
    **Apply:** `Gen.9.27` la: `habeat.` → `habeat.”`

26. **13:9** (quote) Abram's speech (opened 13:8) closed; the chapter-end flag
    **Apply:** `Gen.13.9` la: `abitūrus.` → `abitūrus.”`

27. **15:1** (quote) God's oracle closed; 15:2 begins Abram's answer with its own “ (chapter-end flag)
    **Apply:** `Gen.15.1` la: `erō.` → `erō.”`

28. **15:21** (quote) covenant speech (opened 15:18) closed; chapter-end flag
    **Apply:** `Gen.15.21` la: `Jebūsæōs.` → `Jebūsæōs.”`

29. **16:12** (quote) the angel's speech (16:9–12) closed; chapter-end flag
    **Apply:** `Gen.16.12` la: `cōnsistet.` → `cōnsistet.”`

30. **17:17** (quote) speech to himself ends here; 17:18 is a new speech to God with its own inquit
    **Apply:** `Gen.17.17` la: `pariet.` → `pariet.”`

31. **17:18** (quote) new speech (to God) opens “
    **Apply:** `Gen.17.18` la: `Utinam` → `“Utinam`

32. **17:21** (quote) God's speech from 17:19 closes here (flag 17:27: “ still open)
    **Apply:** `Gen.17.21` la: `faciam.` → `faciam.”`

33. **21:7** (quote) flag quote: Sara's speech (6–7) never closed; ” at 7's end
    **Apply:** `Gen.21.7` la: `peperī.` → `peperī.”`

34. **22:18** (quote) flag quote: the oath of 16–18 never closed; ” at 18's end
    **Apply:** `Gen.22.18` la: `fuistī.` → `fuistī.”`

35. **23:9** (quote) flag quote: Abraham's speech (8–9) never closed; ” at 9's end
    **Apply:** `Gen.23.9` la: `sepulcrī.` → `sepulcrī.”`

36. **25:30** (quote,punct) Esau's speech closed before the narrator's aside (quote flag 25.34); ; before nam; the aside a sentence of its own
    **Apply:** `Gen.25.30` la: `istō,` → `istō;`
    **Apply:** `Gen.25.30` la: `sum, (ex` → `sum.” (Ex`

37. **26:5** (quote) quote flag 26.35: Jova's speech from 26.2 closes here
    **Apply:** `Gen.26.5` la: `cōnservāvit.` → `cōnservāvit.”`

38. **45:9** (para,quote) one speaker's speech (vv4–13, Joseph) stays one paragraph; 1738 and NRSVue no break; reopening “ dropped
    **Apply:** `Gen.45.9` la: `\p \v 9 “Festīnāte` → `\v 9 Festīnāte`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

39. **1:5** (punct) no comma before et joining objects that share appellāvit
    **Apply:** `Gen.1.5` la: `“diem,”` → `“diem”`

40. **1:24** (punct) et-joined list of single words: no commas
    **Apply:** `Gen.1.24` la: `pecorum,` → `pecorum`
    **Apply:** `Gen.1.24` la: `serpentium,` → `serpentium`

41. **2:5** (punct) comma moved outside the parenthesis: it closes the ablative absolutes before 2:6's main clause (1738 has the parenthesis, comma misplaced inside)
    **Apply:** `Gen.2.5` la: `exortā,` → `exortā`
    **Apply:** `Gen.2.5` la: `colendam,)` → `colendam),`

42. **2:9** (punct) et … et with short phrases: no comma between the members
    **Apply:** `Gen.2.9` la: `pulchrās,` → `pulchrās`

43. **2:10** (punct) no comma between adverbial phrase and verb; 1738 has none
    **Apply:** `Gen.2.10` la: `autem,` → `autem`

44. **2:17** (punct) before nam: ; not ,
    **Apply:** `Gen.2.17` la: `malī,` → `malī;`

45. **2:19** (para,punct) no break at Nam (explains 18; no ¶, NRSVue none); comma off the indirect question (1738 videret, quomodo); the cum-clause has no main verb until 2:20 (1738 ends : and 2:20 quumque): . → ,
    **Apply:** `Gen.2.19` la: `\p \v 19` → `\v 19`
    **Apply:** `Gen.2.19` la: `vidēret` → `vidēret,`
    **Apply:** `Gen.2.19` la: `nōmen.` → `nōmen,`

46. **2:20** (punct) continues 2:19's sentence (1738 quumque): lower case
    **Apply:** `Gen.2.20` la: `Cumque` → `cumque`

47. **3:3** (punct) no comma before aut joining two infinitives of vetuit
    **Apply:** `Gen.3.3` la: `vēscī,` → `vēscī`

48. **3:6** (punct) et … et … et list of short phrases: no commas
    **Apply:** `Gen.3.6` la: `accommodam,` → `accommodam`
    **Apply:** `Gen.3.6` la: `grātam,` → `grātam`

49. **3:11** (punct) no comma before the accusative and infinitive; nē-clause marked off
    **Apply:** `Gen.3.11` la: `tibi,` → `tibi`
    **Apply:** `Gen.3.11` la: `præcēperam` → `præcēperam,`

50. **3:22** (para,punct) new speech, not an answer (NRSVue para 22); comma before the nē-clause
    **Apply:** `Gen.3.22` la: `\v 22` → `\p \v 22`
    **Apply:** `Gen.3.22` la: `est` → `est,`

51. **3:24** (punct) no comma before et joining two objects of conlocāvit
    **Apply:** `Gen.3.24` la: `Cherūbōs,` → `Cherūbōs`

52. **4:4** (punct) no comma before et joining objects of respexit; 1738 has none
    **Apply:** `Gen.4.4` la: `Abēlem,` → `Abēlem`

53. **4:5** (punct) no comma before -que joining objects of respexit
    **Apply:** `Gen.4.5` la: `Caīnum,` → `Caīnum`

54. **4:8** (punct) no comma between the verb's modifiers (suīs verbīs | rūs sēdūxit)
    **Apply:** `Gen.4.8` la: `verbīs,` → `verbīs`

55. **4:21** (punct) detached apposition marked off both sides (no comma between subject and verb); no comma before et joining two genitives (1738 citharæ et testudinis)
    **Apply:** `Gen.4.21` la: `frāter` → `frāter,`
    **Apply:** `Gen.4.21` la: `citharæ,` → `citharæ`

56. **4:23** (punct) relative clause after et closed by a comma (the card's et quæ … Deus, narrātō); note kept
    **Apply:** `Gen.4.23` la: `dīcam` → `dīcam,`

57. **4:25** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.4.25` la: `dīcēns,` → `dīcēns`

58. **5:8** (punct) 1 the sentence runs from 5.6 (5.7 ends in a comma); capital → lowercase, as 1738 prints ita
    **Apply:** `Gen.5.8` la: `Ita` → `ita`

59. **5:22** (punct) no comma before -que joining words that share a verb
    **Apply:** `Gen.5.22` la: `aliōs,` → `aliōs`

60. **5:29** (punct) no comma before et joining two nouns under one preposition/verb
    **Apply:** `Gen.5.29` la: `nostrīs,` → `nostrīs`

61. **6:13** (punct) sentence runs from 6.12 (ends in a comma); Cum → cum, as 1738 prints
    **Apply:** `Gen.6.13` la: `Cum` → `cum`

62. **6:14** (punct) no comma before et joining two participles sharing the verb
    **Apply:** `Gen.6.14` la: `loculātam,` → `loculātam`

63. **6:16** (punct) no comma before -que joining the list's last word
    **Apply:** `Gen.6.16` la: `alterā,` → `alterā`

64. **7:4** (punct) relative clause quam fēcī marked off, comma after diēs (before the subject) out: both as 1738 prints
    **Apply:** `Gen.7.4` la: `diēs,` → `diēs`
    **Apply:** `Gen.7.4` la: `omnem` → `omnem,`
    **Apply:** `Gen.7.4` la: `fēcī` → `fēcī,`

65. **7:8** (punct) no comma inside a short tum … tum pair
    **Apply:** `Gen.7.8` la: `mundīs, tum` → `mundīs tum`

66. **7:14** (punct) no comma inside a short tum … tum pair
    **Apply:** `Gen.7.14` la: `oscinum,` → `oscinum`

67. **7:23** (punct) no comma before et joining two participles of one ablative absolute
    **Apply:** `Gen.7.23` la: `dēlētā,` → `dēlētā`

68. **8:2** (punct) no comma before -que joining two nouns of one ablative absolute
    **Apply:** `Gen.8.2` la: `fontibus,` → `fontibus`

69. **8:11** (punct) no comma round an accusative and infinitive
    **Apply:** `Gen.8.11` la: `Nōa,` → `Nōa`
    **Apply:** `Gen.8.11` la: `aquīs,` → `aquīs`

70. **8:16** (punct) no comma before et/-que joining nouns under one preposition
    **Apply:** `Gen.8.16` la: `conjuge,` → `conjuge`
    **Apply:** `Gen.8.16` la: `fīliīs,` → `fīliīs`

71. **8:18** (punct) no comma before et ending a list of single words (as 6.18)
    **Apply:** `Gen.8.18` la: `uxōre,` → `uxōre`

72. **9:2** (punct) no comma in a tum … tum pair of short phrases
    **Apply:** `Gen.9.2` la: `bēstiīs,` → `bēstiīs`

73. **9:9** (punct) no comma before et joining two phrases with one verb
    **Apply:** `Gen.9.9` la: `vōbīscum,` → `vōbīscum`

74. **9:10** (punct) no comma in a tum … tum pair of single words
    **Apply:** `Gen.9.10` la: `mānsuētīs,` → `mānsuētīs`

75. **9:11** (punct) no comma before the accusative and infinitive (object of satisdō)
    **Apply:** `Gen.9.11` la: `satisdō,` → `satisdō`

76. **9:15** (punct) no comma before -que joining the objects of inter
    **Apply:** `Gen.9.15` la: `vōs,` → `vōs`

77. **9:20** (punct) participle phrase marked off both sides
    **Apply:** `Gen.9.20` la: `\p \v 20` → `\v 20`
    **Apply:** `Gen.9.20` la: `autem` → `autem,`

78. **9:25** (punct) ! never after a command (estō)
    **Apply:** `Gen.9.25` la: `estō!` → `estō.`

79. **10:29** (punct) no comma before et ending the list (as 10:2, 10:22)
    **Apply:** `Gen.10.29` la: `Hevilam,` → `Hevilam`

80. **10:31** (punct) participle phrase marked off both sides
    **Apply:** `Gen.10.31` la: `quidem` → `quidem,`

81. **11:3** (punct) no comma before et joining two phrases sharing ūsī
    **Apply:** `Gen.11.3` la: `lapidibus,` → `lapidibus`

82. **11:4** (punct) no comma before et joining two objects of ædificāre
    **Apply:** `Gen.11.4` la: `ædificāre,` → `ædificāre`

83. **11:31** (punct) ablative absolute opened by a comma after autem (its members with appositions keep theirs)
    **Apply:** `Gen.11.31` la: `autem` → `autem,`

84. **12:5** (punct) no comma before atque joining two nouns governed by cum
    **Apply:** `Gen.12.5` la: `facultātibus,` → `facultātibus`

85. **12:6** (punct) participle phrase marked off both sides
    **Apply:** `Gen.12.6` la: `Abrāmus` → `Abrāmus,`

86. **12:12** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.12.12` la: `fuerit,` → `fuerit`

87. **12:13** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.12.13` la: `dīcitō,` → `dīcitō`

88. **12:15** (punct) no comma between subject and verb
    **Apply:** `Gen.12.15` la: `procerēs,` → `procerēs`

89. **13:5** (punct) detached apposition marked off; no commas in the et … et list of single words
    **Apply:** `Gen.13.5` la: `quoque` → `quoque,`
    **Apply:** `Gen.13.5` la: `ovibus,` → `ovibus`
    **Apply:** `Gen.13.5` la: `caprīs,` → `caprīs`
    **Apply:** `Gen.13.5` la: `būbus,` → `būbus`

90. **13:10** (punct) participle phrase marked off (closed at 13:10's end before 13:11 eam); no comma before aut joining what shares similem
    **Apply:** `Gen.13.10` la: `Lōtus` → `Lōtus,`
    **Apply:** `Gen.13.10` la: `similem,` → `similem`

91. **13:13** (punct) no comma before et joining predicates sharing erant
    **Apply:** `Gen.13.13` la: `improbissimī,` → `improbissimī`

92. **13:17** (punct) , → ; before nam giving a reason
    **Apply:** `Gen.13.17` la: `peragrā,` → `peragrā;`

93. **14:2** (punct) no comma before the parenthesis (paren flag)
    **Apply:** `Gen.14.2` la: `Balæ,` → `Balæ`

94. **14:5** (punct) no comma inside the compound subject (et joining subjects of one verb); participle phrase domō ēgressī marked off
    **Apply:** `Gen.14.5` la: `quārtō,` → `quārtō`
    **Apply:** `Gen.14.5` la: `ēgressī` → `ēgressī,`

95. **14:8** (punct) participle phrase marked off (as 14:5)
    **Apply:** `Gen.14.8` la: `posteriōrēs` → `posteriōrēs,`

96. **14:11** (punct) no comma before et inside the ablative absolute
    **Apply:** `Gen.14.11` la: `fortūnīs,` → `fortūnīs`

97. **14:12** (punct) detached apposition marked off on both sides
    **Apply:** `Gen.14.12` la: `Lōtum` → `Lōtum,`

98. **14:14** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.14.14` la: `intellēxit,` → `intellēxit`

99. **14:15** (punct) participle phrase eōs noctū adgressus marked off (cf. the brief's example)
    **Apply:** `Gen.14.15` la: `adgressus` → `adgressus,`

100. **14:16** (punct) detached apposition marked off (as 14:12)
    **Apply:** `Gen.14.16` la: `Lōtumque` → `Lōtumque,`
    **Apply:** `Gen.14.16` la: `suum` → `suum,`

101. **14:18** (punct) detached apposition marked off; no comma before et inside it
    **Apply:** `Gen.14.18` la: `quoque` → `quoque,`
    **Apply:** `Gen.14.18` la: `rēx,` → `rēx`

102. **14:19** (punct) participle phrase closed before inquit (no opening comma after -que)
    **Apply:** `Gen.14.19` la: `prōsequēns` → `prōsequēns,`

103. **14:23** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.14.23` la: `dīcās,` → `dīcās`

104. **14:24** (punct) , → ; before nam giving a reason
    **Apply:** `Gen.14.24` la: `Mambræ,` → `Mambræ;`

105. **15:8** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.15.8` la: `sciam,` → `sciam`

106. **15:9** (punct) no commas in an et … et list of short phrases
    **Apply:** `Gen.15.9` la: `juvencam trīmulam, et capram trīmulam, et` → `juvencam trīmulam et capram trīmulam et`
    **Apply:** `Gen.15.9` la: `trīmulum,` → `trīmulum`
    **Apply:** `Gen.15.9` la: `turturem,` → `turturem`

107. **15:12** (punct) no comma before et joining participles sharing Abrāmum
    **Apply:** `Gen.15.12` la: `oppressum,` → `oppressum`

108. **15:13** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.15.13` la: `“Scītō,` → `“Scītō`

109. **16:1** (punct) detached apposition marked off
    **Apply:** `Gen.16.1` la: `autem` → `autem,`

110. **16:4** (punct) participle phrase marked off (as the brief's Atque ipse, eam adgressus,)
    **Apply:** `Gen.16.4` la: `illa` → `illa,`

111. **16:11** (punct) no opening comma after the relative that a nested ubi clause follows
    **Apply:** `Gen.16.11` la: `quem,` → `quem`

112. **17:7** (punct) no comma in a short et … et list
    **Apply:** `Gen.17.7` la: `sim,` → `sim`

113. **17:13** (punct) no comma before comparative quam (tam … quam)
    **Apply:** `Gen.17.13` la: `nātīs,` → `nātīs`

114. **17:19** (punct) parenthesis et quidem sempiternum closed by a comma
    **Apply:** `Gen.17.19` la: `sempiternum` → `sempiternum,`

115. **17:23** (punct) no comma in a tum … tum list of single words
    **Apply:** `Gen.17.23` la: `vernāculōrum,` → `vernāculōrum`

116. **17:27** (punct) no comma in a tum … tum list of short phrases
    **Apply:** `Gen.17.27` la: `vernæ,` → `vernæ`

117. **18:5** (punct) comparative ut-clause marked off
    **Apply:** `Gen.18.5` la: `“Fac` → `“Fac,`

118. **18:19** (punct) no comma before acc. + inf.; participle phrase after ut closed by a comma; no comma before atque joining objects of one verb
    **Apply:** `Gen.18.19` la: `sciō,` → `sciō`
    **Apply:** `Gen.18.19` la: `dīrigentēs` → `dīrigentēs,`
    **Apply:** `Gen.18.19` la: `colant,` → `colant`

119. **18:21** (punct) no comma before et joining infinitives of one verb; none after utrum before the nested clause; none before an
    **Apply:** `Gen.18.21` la: `dēscendere,` → `dēscendere`
    **Apply:** `Gen.18.21` la: `utrum,` → `utrum`
    **Apply:** `Gen.18.21` la: `prōflīgātī,` → `prōflīgātī`

120. **18:30** (punct) vocative Domine marked off
    **Apply:** `Gen.18.30` la: `“Quæsō` → `“Quæsō,`

121. **19:3** (punct) ablative absolute iīs domum dēductīs closed by a comma
    **Apply:** `Gen.19.3` la: `dēductīs` → `dēductīs,`

122. **19:6** (punct) participle phrase and ablative absolute marked off
    **Apply:** `Gen.19.6` la: `Lōtus` → `Lōtus,`
    **Apply:** `Gen.19.6` la: `ōstiō` → `ōstiō,`

123. **19:8** (punct) no comma before comparative quam (mālō … quam)
    **Apply:** `Gen.19.8` la: `prōdūcere,` → `prōdūcere`

124. **19:9** (punct) no comma after ut before the nested relative
    **Apply:** `Gen.19.9` la: `ut,` → `ut`

125. **19:12** (punct) no comma after ut before the nested sī-clause; none before aut joining objects; ; before nam (13) giving the reason
    **Apply:** `Gen.19.12` la: `ut,` → `ut`
    **Apply:** `Gen.19.12` la: `generum,` → `generum`
    **Apply:** `Gen.19.12` la: `ēdūceret,` → `ēdūceret;`

126. **19:14** (punct) no comma between subject and object; ; before enim giving the reason
    **Apply:** `Gen.19.14` la: `ēgressus,` → `ēgressus`
    **Apply:** `Gen.19.14` la: `ēmigrent,` → `ēmigrent;`

127. **19:16** (punct) no comma before atque joining objects of one verb
    **Apply:** `Gen.19.16` la: `conjugem,` → `conjugem`

128. **19:18** (punct) parenthesis quæsō and vocative Domine marked off
    **Apply:** `Gen.19.18` la: `mihi` → `mihi,`
    **Apply:** `Gen.19.18` la: `“remitte` → `“remitte,`

129. **19:22** (punct) before neque enim giving a reason: . (as 1738 prints), never ,
    **Apply:** `Gen.19.22` la: `recipere, neque` → `recipere. Neque`

130. **19:23** (punct) the postquam clause leads into 19:24's main verb (1738 ingressus est: Ioua … depluit): . → ,
    **Apply:** `Gen.19.23` la: `est.` → `est,`

131. **19:25** (punct) no comma before et/-que joining short objects of one verb
    **Apply:** `Gen.19.25` la: `illās,` → `illās`
    **Apply:** `Gen.19.25` la: `tractum,` → `tractum`
    **Apply:** `Gen.19.25` la: `incolās,` → `incolās`

132. **19:30** (punct) participle phrase marked off both sides
    **Apply:** `Gen.19.30` la: `autem` → `autem,`

133. **19:33** (punct) no comma in a neque … neque list of single words
    **Apply:** `Gen.19.33` la: `sēnsit,` → `sēnsit`

134. **19:34** (punct) no comma before acc. + inf.
    **Apply:** `Gen.19.34` la: `jūniōrī,` → `jūniōrī`

135. **20:1** (punct) participle phrase marked off both sides
    **Apply:** `Gen.20.1` la: `autem` → `autem,`

136. **20:6** (punct) no comma after neque before the nested ut-clause
    **Apply:** `Gen.20.6` la: `neque,` → `neque`

137. **20:7** (punct) no comma before acc. + inf.
    **Apply:** `Gen.20.7` la: `sciās,` → `sciās`

138. **20:11** (punct) no comma after nē before the nested sī-clause
    **Apply:** `Gen.20.11` la: `“nē,` → `“nē`

139. **20:13** (punct) no comma after ut before the nested relative
    **Apply:** `Gen.20.13` la: `ut,` → `ut`

140. **20:17** (punct) no comma before -que joining objects of one verb; ; before nam (18) giving the reason
    **Apply:** `Gen.20.17` la: `Deus,` → `Deus`
    **Apply:** `Gen.20.17` la: `restituit,` → `restituit;`

141. **20:18** (punct) detached apposition marked off
    **Apply:** `Gen.20.18` la: `Saram` → `Saram,`
    **Apply:** `Gen.20.18` la: `conjugem` → `conjugem,`

142. **21:10** (punct) comma → ; before neque enim (reason)
    **Apply:** `Gen.21.10` la: `fīlium,` → `fīlium;`

143. **21:12** (punct) comma → ; before nam
    **Apply:** `Gen.21.12` la: `obtemperā,` → `obtemperā;`

144. **21:17** (punct) comma → ; before nam
    **Apply:** `Gen.21.17` la: `animō,` → `animō;`

145. **21:18** (punct) comma → ; before nam
    **Apply:** `Gen.21.18` la: `adlevā,` → `adlevā;`

146. **21:19** (punct) no comma after et before the ablative absolute
    **Apply:** `Gen.21.19` la: `et,` → `et`

147. **21:22** (punct) no comma between subject (with cum-phrase) and object
    **Apply:** `Gen.21.22` la: `Phicōle,` → `Phicōle`

148. **21:23** (punct) no comma before acc.+inf.; none in neque … neque of short phrases
    **Apply:** `Gen.21.23` la: `præsentiā,` → `præsentiā`
    **Apply:** `Gen.21.23` la: `mihi,` → `mihi`

149. **21:30** (punct) no comma before acc.+inf.
    **Apply:** `Gen.21.30` la: `sīs,` → `sīs`

150. **22:1** (punct) . → : before the speech that ad hunc modum leads up to
    **Apply:** `Gen.22.1` la: `modum.` → `modum:`

151. **22:2** (punct) participle phrase after et closed by a comma
    **Apply:** `Gen.22.2` la: `profectus` → `profectus,`

152. **22:3** (punct) no comma after et before the ablatives absolute
    **Apply:** `Gen.22.3` la: `et,` → `et`

153. **22:12** (punct) no comma before aut joining infinitives of one verb
    **Apply:** `Gen.22.12` la: `adferre,` → `adferre`

154. **22:17** (punct) no comma before et joining genitives of one noun
    **Apply:** `Gen.22.17` la: `cælestium,` → `cælestium`

155. **22:20** (punct) no comma before acc.+inf.
    **Apply:** `Gen.22.20` la: `nūntiātur,` → `nūntiātur`

156. **23:6** (punct) comma splice between two main clauses → ;
    **Apply:** `Gen.23.6` la: `dīvīnus,` → `dīvīnus;`

157. **23:8** (punct) detached apposition marked off
    **Apply:** `Gen.23.8` la: `Ephrōne` → `Ephrōne,`
    **Apply:** `Gen.23.8` la: `fīliō` → `fīliō,`

158. **23:12** (punct) ablative absolute with words of its own marked off both sides
    **Apply:** `Gen.23.12` la: `Abrāhāmus` → `Abrāhāmus,`

159. **23:13** (punct) comma splice → ; (consequence)
    **Apply:** `Gen.23.13` la: `accipe,` → `accipe;`

160. **23:15** (punct) comma off the vocative; comma splice across inquit → . and capital
    **Apply:** `Gen.23.15` la: `“Domine` → `“Domine,`
    **Apply:** `Gen.23.15` la: `inquit, “fundus` → `inquit. “Fundus`

161. **23:17** (punct) no comma before et joining words of one preposition
    **Apply:** `Gen.23.17` la: `cavernā, et` → `cavernā et`

162. **24:7** (punct) no comma before acc.+inf.
    **Apply:** `Gen.24.7` la: `jūrāvit,` → `jūrāvit`

163. **24:14** (punct) no comma after ut before the nested clause; none before acc.+inf.
    **Apply:** `Gen.24.14` la: `ut,` → `ut`
    **Apply:** `Gen.24.14` la: `intellegam,` → `intellegam`

164. **24:31** (punct) ; before nam; no comma before et joining objects of one verb
    **Apply:** `Gen.24.31` la: `maneat,` → `maneat;`
    **Apply:** `Gen.24.31` la: `domum,` → `domum`

165. **24:33** (punct) no comma after Et before the ablative absolute
    **Apply:** `Gen.24.33` la: `Et,` → `Et`

166. **24:35** (punct) no comma before -que joining single words
    **Apply:** `Gen.24.35` la: `caprīs,` → `caprīs`

167. **24:38** (punct) no comma after sed before the participle phrase (as 24:4)
    **Apply:** `Gen.24.38` la: `sed,` → `sed`

168. **24:39** (punct) no comma before the infinitive futūrum esse
    **Apply:** `Gen.24.39` la: `dīcerem,` → `dīcerem`

169. **24:40** (punct) no comma before acc.+inf.
    **Apply:** `Gen.24.40` la: `respondēbat,` → `respondēbat`

170. **24:43** (punct) no comma after ut before the ablative absolute
    **Apply:** `Gen.24.43` la: `ut,` → `ut`

171. **24:44** (punct) no commas round the acc.+inf. object of dīceret
    **Apply:** `Gen.24.44` la: `et, camēlōs` → `et camēlōs`
    **Apply:** `Gen.24.44` la: `adaquātūram,` → `adaquātūram`

172. **24:49** (punct) no comma before the infinitive
    **Apply:** `Gen.24.49` la: `habētis,` → `habētis`

173. **24:52** (punct) participle phrase marked off both sides
    **Apply:** `Gen.24.52` la: `Abrāhāmī` → `Abrāhāmī,`

174. **24:55** (punct) no comma before acc.+inf.
    **Apply:** `Gen.24.55` la: `ipsī,` → `ipsī`

175. **24:57** (punct) no commas round acc.+inf.; none before et joining the two infinitives of one verb
    **Apply:** `Gen.24.57` la: `illī,` → `illī`
    **Apply:** `Gen.24.57` la: `ēvocātūrōs, dīcunt,` → `ēvocātūrōs dīcunt`

176. **24:58** (punct) no commas round the infinitive object
    **Apply:** `Gen.24.58` la: `vērō, velle,` → `vērō velle`

177. **24:61** (punct) no comma inside the subject (-que); participle phrase marked off both sides
    **Apply:** `Gen.24.61` la: `Rebecca,` → `Rebecca`
    **Apply:** `Gen.24.61` la: `puellæ` → `puellæ,`

178. **24:65** (punct) comma before the indirect question
    **Apply:** `Gen.24.65` la: `interrogat` → `interrogat,`

179. **25:7** (punct) no comma after the conjunction a nested clause follows
    **Apply:** `Gen.25.7` la: `Ac,` → `Ac`

180. **25:20** (punct) participle phrase marked off both sides
    **Apply:** `Gen.25.20` la: `Isaacus` → `Isaacus,`

181. **25:22** (punct) no comma after the conjunction a nested clause follows
    **Apply:** `Gen.25.22` la: `Sed,` → `Sed`

182. **25:31** (punct) a command, not a question: ? → .; no comma between verb and object
    **Apply:** `Gen.25.31` la: `præsentiā,` → `præsentiā`
    **Apply:** `Gen.25.31` la: `prærogātīvam?”` → `prærogātīvam.”`

183. **26:7** (punct) no comma before acc. and inf.; none after nē, which a nested clause follows
    **Apply:** `Gen.26.7` la: `respondit,` → `respondit`
    **Apply:** `Gen.26.7` la: `nē,` → `nē`

184. **26:8** (punct) participle phrase marked off both sides
    **Apply:** `Gen.26.8` la: `rēx` → `rēx,`

185. **26:11** (punct) no comma before aut joining two objects of one verb
    **Apply:** `Gen.26.11` la: `hominem,` → `hominem`

186. **26:17** (punct) participle phrase marked off both sides
    **Apply:** `Gen.26.17` la: `Isaacus` → `Isaacus,`

187. **26:20** (punct) participle phrase marked off both sides
    **Apply:** `Gen.26.20` la: `pāstōrēs` → `pāstōrēs,`

188. **26:24** (punct) , nam → ; nam
    **Apply:** `Gen.26.24` la: `animō,` → `animō;`

189. **26:27** (punct) indirect question and relative clause marked off; colon before the speech of 26.28
    **Apply:** `Gen.26.27` la: `quærentī` → `quærentī,`
    **Apply:** `Gen.26.27` la: `expulissent` → `expulissent,`
    **Apply:** `Gen.26.27` la: `respondent.` → `respondent:`

190. **26:28** (punct) no comma before the infinitive
    **Apply:** `Gen.26.28` la: `cōnstituimus,` → `cōnstituimus`

191. **26:32** (punct) no comma between acc. and inf. and its verb
    **Apply:** `Gen.26.32` la: `invēnisse,` → `invēnisse`

192. **26:34** (punct) detached apposition marked off both sides
    **Apply:** `Gen.26.34` la: `Elōnis` → `Elōnis,`

193. **27:1** (punct) cum clause marked off both sides
    **Apply:** `Gen.27.1` la: `autem` → `autem,`

194. **27:5** (punct) no comma after the conjunction an ablative absolute follows
    **Apply:** `Gen.27.5` la: `Itaque,` → `Itaque`

195. **27:22** (punct) participle phrase marked off; no comma before the acc. and inf.
    **Apply:** `Gen.27.22` la: `Isaacus` → `Isaacus,`
    **Apply:** `Gen.27.22` la: `contrectāns dīcēbat,` → `contrectāns, dīcēbat`

196. **27:31** (punct) participle phrase closed by a comma (not opened after et)
    **Apply:** `Gen.27.31` la: `appellāns` → `appellāns,`

197. **28:4** (punct) no comma before comparative quam (tam … quam)
    **Apply:** `Gen.28.4` la: `tē,` → `tē`

198. **28:8** (punct) no comma before the acc. and inf.
    **Apply:** `Gen.28.8` la: `vīditque,` → `vīditque`

199. **28:10** (punct) participle phrase marked off both sides
    **Apply:** `Gen.28.10` la: `autem` → `autem,`

200. **28:11** (punct) colon → ; (a new action, no explanation); participle phrase closed by a comma
    **Apply:** `Gen.28.11` la: `pernoctāvit:` → `pernoctāvit;`
    **Apply:** `Gen.28.11` la: `ūsus` → `ūsus,`

201. **28:13** (punct) participle phrase closed by a comma (not opened after atque); colon → . (a new statement, no explanation)
    **Apply:** `Gen.28.13` la: `imminēns` → `imminēns,`
    **Apply:** `Gen.28.13` la: `Isaacī: cui` → `Isaacī. Cui`

202. **28:14** (punct) ablative absolute marked off
    **Apply:** `Gen.28.14` la: `auctā` → `auctā,`

203. **28:15** (punct) quōcumque clause marked off; colon → ; before nec enim
    **Apply:** `Gen.28.15` la: `tēque` → `tēque,`
    **Apply:** `Gen.28.15` la: `concesseris` → `concesseris,`
    **Apply:** `Gen.28.15` la: `redūcam:` → `redūcam;`

204. **28:17** (punct) quam = how!: ? → !; the tag ends that sentence, the next opens with a capital; no comma before comparative quam
    **Apply:** `Gen.28.17` la: `locus?”` → `locus!”`
    **Apply:** `Gen.28.17` la: `territus, “nihil` → `territus. “Nihil`
    **Apply:** `Gen.28.17` la: `est,` → `est`

205. **28:20** (punct) no comma before et joining two objects of one verb
    **Apply:** `Gen.28.20` la: `vēscendum,` → `vēscendum`

206. **28:21** (punct) colon → , closing the sī clauses before the apodosis
    **Apply:** `Gen.28.21` la: `redierō:` → `redierō,`

207. **28:22** (punct) colon → ; (two joined main clauses)
    **Apply:** `Gen.28.22` la: `erit:` → `erit;`

208. **29:2** (punct) colon before nam → ;
    **Apply:** `Gen.29.2` la: `cubantēs:` → `cubantēs;`

209. **29:7** (para,punct) change of speaker; colon before a new command → .
    **Apply:** `Gen.29.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Gen.29.7` la: `pecoris: adaquāte,` → `pecoris. Adaquāte,`

210. **29:8** (para,punct) change of speaker; no comma after nisi before the ablative absolute
    **Apply:** `Gen.29.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Gen.29.8` la: `“nisi,` → `“nisi`

211. **29:9** (para,punct) narrative resumes, Rachel arrives (NRSVue 9); colon before enim → ;
    **Apply:** `Gen.29.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Gen.29.9` la: `Rāchēl:` → `Rāchēl;`

212. **29:10** (punct) colon → ;; no comma after et before the ablative absolute
    **Apply:** `Gen.29.10` la: `accēdit: et,` → `accēdit; et`

213. **29:12** (punct) no comma before et inside one acc. + inf.
    **Apply:** `Gen.29.12` la: `cōnsanguineum,` → `cōnsanguineum`

214. **29:13** (punct) verse-final colon, 14 begins a sentence (\p) → .
    **Apply:** `Gen.29.13` la: `exposuit:` → `exposuit.`

215. **29:15** (punct) no comma before acc. + inf.; colon → ;; no comma after ut before the nested clause
    **Apply:** `Gen.29.15` la: `negat,` → `negat`
    **Apply:** `Gen.29.15` la: `grātīs:` → `grātīs;`
    **Apply:** `Gen.29.15` la: `ut,` → `ut`

216. **29:19** (punct) participle phrase marked off both sides; no comma before inf./acc. + inf. or comparative quam
    **Apply:** `Gen.29.19` la: `Lābān præfātus, præstāre,` → `Lābān, præfātus præstāre`
    **Apply:** `Gen.29.19` la: `illī,` → `illī`

217. **29:20** (punct) first colon (no lead-up) → ;; second kept (explanation)
    **Apply:** `Gen.29.20` la: `annōs:` → `annōs;`

218. **29:26** (punct) no comma before acc. + inf. or before quam; verse-final colon, 27 begins a sentence → .
    **Apply:** `Gen.29.26` la: `respondit,` → `respondit`
    **Apply:** `Gen.29.26` la: `conlocāret,` → `conlocāret`
    **Apply:** `Gen.29.26` la: `grandiōrēs:` → `grandiōrēs.`

219. **29:28** (punct) colon → ;
    **Apply:** `Gen.29.28` la: `Jācōbus:` → `Jācōbus;`

220. **29:29** (punct) paren flag: relative clause in commas
    **Apply:** `Gen.29.29` la: `Balam (quam` → `Balam, quam`
    **Apply:** `Gen.29.29` la: `habēbat)` → `habēbat,`

221. **29:30** (punct) no comma before comparative quam; none after ut before the nested clause
    **Apply:** `Gen.29.30` la: `amāvit,` → `amāvit`
    **Apply:** `Gen.29.30` la: `ut,` → `ut`

222. **29:31** (punct) participle phrase closed; paren flag: ablative absolute in commas
    **Apply:** `Gen.29.31` la: `vidēns eī (Rāchēle sterilī)` → `vidēns, eī, Rāchēle sterilī,`

223. **29:33** (punct) no comma before acc. + inf.
    **Apply:** `Gen.29.33` la: `Jōva,` → `Jōva`

224. **29:34** (punct) colon after the speech → ;
    **Apply:** `Gen.29.34` la: `fīliōs”:` → `fīliōs”;`

225. **29:35** (punct) new main clause after the speech → ; (as 29:34)
    **Apply:** `Gen.29.35` la: `agam,”` → `agam”;`

226. **30:1** (punct) cum clause marked off both sides; colon → ;
    **Apply:** `Gen.30.1` la: `Rāchēl` → `Rāchēl,`
    **Apply:** `Gen.30.1` la: `conciliāret:` → `conciliāret;`

227. **30:4** (punct) verse-final colon, 5 begins a sentence → .
    **Apply:** `Gen.30.4` la: `trādidit:` → `trādidit.`

228. **30:6** (punct) new main clause after the speech → ;
    **Apply:** `Gen.30.6` la: `dedit,”` → `dedit”;`

229. **30:8** (punct) colon after the speech → ;
    **Apply:** `Gen.30.8` la: `vīcī”:` → `vīcī”;`

230. **30:9** (punct) participle phrase marked off both sides
    **Apply:** `Gen.30.9` la: `Līa` → `Līa,`

231. **30:13** (punct) colon after the speech → ;
    **Apply:** `Gen.30.13` la: `mulierēs”:` → `mulierēs”;`

232. **30:16** (para,punct) change of speaker and scene (evening); colon before enim → ;
    **Apply:** `Gen.30.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Gen.30.16` la: `veniēs:` → `veniēs;`

233. **30:17** (punct) participle phrase marked off both sides
    **Apply:** `Gen.30.17` la: `Līa` → `Līa,`

234. **30:18** (punct) colon after the speech → ;
    **Apply:** `Gen.30.18` la: `ancillā”:` → `ancillā”;`

235. **30:22** (punct) no comma between subject and verb
    **Apply:** `Gen.30.22` la: `Deus,` → `Deus`

236. **30:27** (para,punct) change of speaker; paren flag: nested quoniam clause after sī, closed by a comma, not opened
    **Apply:** `Gen.30.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Gen.30.27` la: `(quoniam` → `quoniam`
    **Apply:** `Gen.30.27` la: `secundiōrem)` → `secundiōrem,`

237. **30:31** (para,punct) change of speaker at 31 and inside it (inner \p on its own line); verse-final colon, 32 begins a sentence → .
    **Apply:** `Gen.30.31` la: `\v 31` → `\p \v 31`
    **Apply:** `Gen.30.31` la: `inquit.` → `inquit. \p`
    **Apply:** `Gen.30.31` la: `cūrābō:` → `cūrābō.`

238. **30:32** (punct) verse-final colon, 33 begins a sentence → .
    **Apply:** `Gen.30.32` la: `habēbō:` → `habēbō.`

239. **30:34** (punct) no commas round the acc. + inf.
    **Apply:** `Gen.30.34` la: `Lābān,` → `Lābān`
    **Apply:** `Gen.30.34` la: `perplacēre,` → `perplacēre`

240. **30:35** (punct) no commas in et … et lists of short phrases (the three groups keep theirs)
    **Apply:** `Gen.30.35` la: `notīs,` → `notīs`
    **Apply:** `Gen.30.35` la: `versicolōrēs,` → `versicolōrēs`
    **Apply:** `Gen.30.35` la: `maculōsās,` → `maculōsās`

241. **30:37** (para,punct) new section, Jacob's device (NRSVue 37); no comma in an et … et list of single words
    **Apply:** `Gen.30.37` la: `\v 37` → `\p \v 37`
    **Apply:** `Gen.30.37` la: `colurnīs,` → `colurnīs`

242. **30:38** (punct) no comma after ut before the nested clause; verse-final colon, 39 begins a sentence → .
    **Apply:** `Gen.30.38` la: `ut,` → `ut`
    **Apply:** `Gen.30.38` la: `inīrentur:` → `inīrentur.`

243. **30:39** (punct) no commas in an et … et list; verse-final colon, 40 begins a sentence → .
    **Apply:** `Gen.30.39` la: `variōs,` → `variōs`
    **Apply:** `Gen.30.39` la: `maculōsōs,` → `maculōsōs`
    **Apply:** `Gen.30.39` la: `ēdēbant:` → `ēdēbant.`

244. **30:40** (punct) no comma after et before the nested clause; colon → ; (contrast)
    **Apply:** `Gen.30.40` la: `et,` → `et`
    **Apply:** `Gen.30.40` la: `conlocābat:` → `conlocābat;`

245. **30:43** (punct) no comma before et joining objects of one verb
    **Apply:** `Gen.30.43` la: `servitiaque,` → `servitiaque`

246. **31:1** (punct) no comma before acc. + inf.
    **Apply:** `Gen.31.1` la: `fīliī,` → `fīliī`

247. **31:5** (punct) no comma before acc. + inf.; verse-final colon, 6 (Cui …) begins a sentence → .
    **Apply:** `Gen.31.5` la: `ego,` → `ego`
    **Apply:** `Gen.31.5` la: `antehāc:` → `antehāc.`

248. **31:6** (punct) paren flag: parenthesis in commas, stray comma before the bracket gone
    **Apply:** `Gen.31.6` la: `(ut` → `ut`
    **Apply:** `Gen.31.6` la: `scītis)` → `scītis,`

249. **31:8** (punct) colon → ; (contrast)
    **Apply:** `Gen.31.8` la: `versicolōrēs:` → `versicolōrēs;`

250. **31:10** (punct) no comma before et joining two phrases of one object (as 31:12)
    **Apply:** `Gen.31.10` la: `cīnctōs,` → `cīnctōs`

251. **31:16** (punct) no comma after Nam before the nested clause
    **Apply:** `Gen.31.16` la: `Nam,` → `Nam`

252. **31:25** (punct) verse-final colon, 26 begins a sentence → .
    **Apply:** `Gen.31.25` la: `tetendit:` → `tetendit.`

253. **31:29** (punct) colon before sed → ;
    **Apply:** `Gen.31.29` la: `vōbīs:` → `vōbīs;`

254. **31:33** (punct) colon → ;
    **Apply:** `Gen.31.33` la: `est:` → `est;`

255. **31:35** (punct) colon before enim → ;
    **Apply:** `Gen.31.35` la: `possum:` → `possum;`

256. **31:37** (punct) colon (no lead-up) → ;
    **Apply:** `Gen.31.37` la: `es:` → `es;`

257. **31:38** (punct) first colon kept (leads up to the list); then ;; verse-final colon, 39 begins a sentence → .
    **Apply:** `Gen.31.38` la: `īnfēcundæ:` → `īnfēcundæ;`
    **Apply:** `Gen.31.38` la: `comēdī:` → `comēdī.`

258. **31:39** (punct) colons → ;
    **Apply:** `Gen.31.39` la: `retulī:` → `retulī;`
    **Apply:** `Gen.31.39` la: `imputābās:` → `imputābās;`

259. **31:40** (punct) no comma in an et … et pair of short phrases
    **Apply:** `Gen.31.40` la: `æstū,` → `æstū`

260. **31:41** (punct) no comma before et joining words of one verb
    **Apply:** `Gen.31.41` la: `servīvī,` → `servīvī`

261. **31:43** (punct) colon before nam → ;
    **Apply:** `Gen.31.43` la: `age:` → `age;`

262. **31:45** (para,punct) narrative resumes after Laban's speech (NRSVue 45); verse-final colon, 46 begins a sentence → .
    **Apply:** `Gen.31.45` la: `\v 45` → `\p \v 45`
    **Apply:** `Gen.31.45` la: `ērēxit:` → `ērēxit.`

263. **31:53** (punct) no comma before et joining two subjects of one verb
    **Apply:** `Gen.31.53` la: `Abrāhāmī,` → `Abrāhāmī`

264. **32:4** (punct) no comma before acc. + inf.
    **Apply:** `Gen.32.4` la: `nūntiārent,` → `nūntiārent`

265. **32:6** (para,punct) the messengers return (NRSVue 6); no comma before acc. + inf.
    **Apply:** `Gen.32.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Gen.32.6` la: `retulērunt,` → `retulērunt`

266. **32:7** (punct) no commas in an et … et list of single words
    **Apply:** `Gen.32.7` la: `pecora,` → `pecora`
    **Apply:** `Gen.32.7` la: `bovēs,` → `bovēs`

267. **32:8** (punct) no comma after ut before the nested clause
    **Apply:** `Gen.32.8` la: `ut,` → `ut`

268. **32:9** (para,punct) Jacob's prayer (NRSVue 9); no comma before pollicēns inside its phrase (acc. + inf. object)
    **Apply:** `Gen.32.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Gen.32.9` la: `fore,` → `fore`

269. **32:10** (punct) no comma after cum before the nested clause
    **Apply:** `Gen.32.10` la: `cum,` → `cum`

270. **32:13** (punct) colon (no lead-up) → ;
    **Apply:** `Gen.32.13` la: `ille:` → `ille;`

271. **32:19** (punct) no comma before et joining datives of one verb
    **Apply:** `Gen.32.19` la: `præcipit,` → `præcipit`

272. **32:20** (punct) no comma between the acc. + inf. object and its verb; colon before a new statement → .
    **Apply:** `Gen.32.20` la: `venīre, dīcant: idque` → `venīre dīcant. Idque`

273. **32:22** (punct) no commas in an et … et list of short phrases
    **Apply:** `Gen.32.22` la: `suīs,` → `suīs`
    **Apply:** `Gen.32.22` la: `ancillīs,` → `ancillīs`

274. **32:24** (punct) verse-final colon, 25 begins a sentence → .
    **Apply:** `Gen.32.24` la: `aurōræ:` → `aurōræ.`

275. **32:25** (punct) no comma before acc. + inf.
    **Apply:** `Gen.32.25` la: `vidēret,` → `vidēret`

276. **32:26** (para,punct) dialogue: \p at the man's speech and at Jacob's answer (inner \p on its own line); never , before nam → ;
    **Apply:** `Gen.32.26` la: `\v 26` → `\p \v 26`
    **Apply:** `Gen.32.26` la: `inquit,` → `inquit;`
    **Apply:** `Gen.32.26` la: `aurōra.”` → `aurōra.” \p`

277. **32:29** (punct) participle phrase marked off both sides
    **Apply:** `Gen.32.29` la: `ille` → `ille,`

278. **33:1** (punct) 2.4 participle phrase closed (1738 venientem, vidisset)
    **Apply:** `Gen.33.1` la: `venientem` → `venientem,`

279. **33:14** (punct) colon → ; (no speech, list or explanation; contrast)
    **Apply:** `Gen.33.14` la: `anteeās:` → `anteeās;`

280. **33:18** (punct) verse-final colon → . (19 begins a sentence)
    **Apply:** `Gen.33.18` la: `cōnsēdit:` → `cōnsēdit.`

281. **33:19** (punct) verse-final colon → . (20 Ubi begins a sentence)
    **Apply:** `Gen.33.19` la: `ēmit:` → `ēmit.`

282. **34:3** (punct) 2.4 no comma after the conjunction a participle phrase follows
    **Apply:** `Gen.34.3` la: `et,` → `et`

283. **34:8** (para,punct) ¶ 1738, NRSVue, Hamor's speech begins; asyndetic main clauses , → ;
    **Apply:** `Gen.34.8` la: `\v 8` → `\p \v 8`
    **Apply:** `Gen.34.8` la: `est,` → `est;`

284. **34:9** (punct) verse-final colon → . (10 Tum begins a sentence)
    **Apply:** `Gen.34.9` la: `accipiendō:` → `accipiendō.`

285. **34:12** (punct) colon → ; (consequence, not explanation)
    **Apply:** `Gen.34.12` la: `postulāte:` → `postulāte;`

286. **34:13** (punct) parentheses → commas round the quoniam clause (flag); no comma before the acc.+inf. of 14
    **Apply:** `Gen.34.13` la: `īnsidiōsā (quoniam` → `īnsidiōsā, quoniam`
    **Apply:** `Gen.34.13` la: `fuerat)` → `fuerat,`
    **Apply:** `Gen.34.13` la: `respondērunt,` → `respondērunt`

287. **34:14** (punct) colon before enim → ;
    **Apply:** `Gen.34.14` la: `darent:` → `darent;`

288. **34:19** (punct) colon before enim → ;
    **Apply:** `Gen.34.19` la: `adulēscēns:` → `adulēscēns;`

289. **34:20** (para,punct) ¶ 1738, new scene (the town's council); no comma before the acc.+inf. of 21
    **Apply:** `Gen.34.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Gen.34.20` la: `docent,` → `docent`

290. **34:21** (punct) no comma before -que joining infinitives; , before enim → ;; colon → ; (consequence)
    **Apply:** `Gen.34.21` la: `incolere,` → `incolere`
    **Apply:** `Gen.34.21` la: `ūtī,` → `ūtī;`
    **Apply:** `Gen.34.21` la: `illīs:` → `illīs;`

291. **34:24** (punct) participle phrase closed; no comma between subject and object
    **Apply:** `Gen.34.24` la: `inductī` → `inductī,`
    **Apply:** `Gen.34.24` la: `cīvēs,` → `cīvēs`

292. **34:30** (punct) participle phrase marked off both sides; colon before enim → ;
    **Apply:** `Gen.34.30` la: `Jācōbus` → `Jācōbus,`
    **Apply:** `Gen.34.30` la: `vocātum:` → `vocātum;`

293. **34:31** (punct) no comma before the acc.+inf.
    **Apply:** `Gen.34.31` la: `respondērunt,` → `respondērunt`

294. **35:1** (punct) verse-final colon → , (the main verb imperāvit follows in 2)
    **Apply:** `Gen.35.1` la: `appāruisset:` → `appāruisset,`

295. **35:2** (punct) sentence runs on from 1: lower case
    **Apply:** `Gen.35.2` la: `Domesticīs` → `domesticīs`

296. **35:4** (punct) colon → . before a new action (relative connection Quibus)
    **Apply:** `Gen.35.4` la: `trādunt: quibus` → `trādunt. Quibus`

297. **35:8** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `Gen.35.8` la: `Dēbora` → `Dēbora,`

298. **35:9** (para,punct) new episode (God appears again; NRSVue breaks); verse-final colon → . (10 begins a sentence)
    **Apply:** `Gen.35.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Gen.35.9` la: `fēlīcitāvit:` → `fēlīcitāvit.`

299. **35:10** (punct) parentheses → commas round the relative clause (flag)
    **Apply:** `Gen.35.10` la: `Jācōbum (quō` → `Jācōbum, quō`
    **Apply:** `Gen.35.10` la: `dīcerētur)` → `dīcerētur,`

300. **35:17** (punct) verse-final colon → , (the main clause follows in 18)
    **Apply:** `Gen.35.17` la: `esset:` → `esset,`

301. **35:19** (punct) verse-final colon → . (20 Cujus begins a sentence)
    **Apply:** `Gen.35.19` la: `est:` → `est.`

302. **36:8** (punct) parentheses → commas round the relative clause (flag)
    **Apply:** `Gen.36.8` la: `Ēsāus (quī` → `Ēsāus, quī`
    **Apply:** `Gen.36.8` la: `auctor)` → `auctor,`

303. **36:19** (punct) parentheses → commas round the relative clause (flag)
    **Apply:** `Gen.36.19` la: `Ēsāī (quī` → `Ēsāī, quī`
    **Apply:** `Gen.36.19` la: `Idūmus)` → `Idūmus,`

304. **36:22** (punct) colon → ; (no list, speech or explanation)
    **Apply:** `Gen.36.22` la: `Hēmārem:` → `Hēmārem;`

305. **36:25** (punct) no comma before et joining objects that share habuit
    **Apply:** `Gen.36.25` la: `Dīsōnem,` → `Dīsōnem`

306. **36:33** (punct) no comma between the verb and prō eō
    **Apply:** `Gen.36.33` la: `rēgnāvit,` → `rēgnāvit`

307. **36:34** (punct) verse-final colon → . (35 Cui begins a sentence)
    **Apply:** `Gen.36.34` la: `thēmāniā:` → `thēmāniā.`

308. **36:35** (punct) new sentence after 34: capital
    **Apply:** `Gen.36.35` la: `cui` → `Cui`

309. **36:36** (punct) verse-final colon → . (37 Quō begins a sentence)
    **Apply:** `Gen.36.36` la: `Masrēcā:` → `Masrēcā.`

310. **36:37** (punct) new sentence after 36: capital
    **Apply:** `Gen.36.37` la: `quō` → `Quō`

311. **36:40** (para,punct) new list (NRSVue breaks); no comma before et/-que joining words that share a verb, so the participle phrase is marked off alone
    **Apply:** `Gen.36.40` la: `\v 40` → `\p \v 40`
    **Apply:** `Gen.36.40` la: `ducēs,` → `ducēs`
    **Apply:** `Gen.36.40` la: `locōrum,` → `locōrum`

312. **37:2** (punct) participle phrase and detached apposition marked off both sides
    **Apply:** `Gen.37.2` la: `Jōsēphus` → `Jōsēphus,`
    **Apply:** `Gen.37.2` la: `suī fīliōs` → `suī, fīliōs`

313. **37:8** (punct) capital after ? ending v7
    **Apply:** `Gen.37.8` la: `eōque` → `Eōque`

314. **37:11** (punct) colon before sed (contrast) → ;
    **Apply:** `Gen.37.11` la: `frātrēs:` → `frātrēs;`

315. **37:13** (punct) no comma before acc.+inf. (twice) nor between subject and object; verse-final colon before et → ;
    **Apply:** `Gen.37.13` la: `ostendit,` → `ostendit`
    **Apply:** `Gen.37.13` la: `Ille,` → `Ille`
    **Apply:** `Gen.37.13` la: `dīcit:` → `dīcit;`

316. **37:16** (punct) quæsō parenthesis marked off
    **Apply:** `Gen.37.16` la: `mihi` → `mihi,`

317. **37:27** (punct) colon before nam → ;
    **Apply:** `Gen.37.27` la: `abstineāmus:` → `abstineāmus;`

318. **37:29** (para,punct) ¶ in 1738 and NRSVue; participle phrase marked off
    **Apply:** `Gen.37.29` la: `\v 29` → `\p \v 29`
    **Apply:** `Gen.37.29` la: `Rūbēn` → `Rūbēn,`

319. **37:30** (punct) no comma before acc.+inf.
    **Apply:** `Gen.37.30` la: `dīcit,` → `dīcit`

320. **37:32** (punct) no comma before acc.+inf. nor before necne
    **Apply:** `Gen.37.32` la: `significant,` → `significant`
    **Apply:** `Gen.37.32` la: `tunica,` → `tunica`

321. **37:36** (punct) detached appositions marked off both sides
    **Apply:** `Gen.37.36` la: `Pōtīpharī` → `Pōtīpharī,`
    **Apply:** `Gen.37.36` la: `equitum` → `equitum,`

322. **38:1** (punct) participle phrase marked off; verse-final colon before relative ubi → ;
    **Apply:** `Gen.38.1` la: `autem` → `autem,`
    **Apply:** `Gen.38.1` la: `Hīram:` → `Hīram;`

323. **38:7** (punct) , before itaque (consequence) → ;
    **Apply:** `Gen.38.7` la: `displicuit,` → `displicuit;`

324. **38:9** (punct) no comma before acc.+inf.
    **Apply:** `Gen.38.9` la: `scīret,` → `scīret`

325. **38:12** (punct) colon before et → ;; participle phrase marked off
    **Apply:** `Gen.38.12` la: `uxor:` → `uxor;`
    **Apply:** `Gen.38.12` la: `Jūdās` → `Jūdās,`
    **Apply:** `Gen.38.12` la: `cōnsōlātus` → `cōnsōlātus,`

326. **38:14** (punct) no comma before acc.+inf.
    **Apply:** `Gen.38.14` la: `enim,` → `enim`

327. **38:15** (punct) participle phrase marked off
    **Apply:** `Gen.38.15` la: `Jūdās` → `Jūdās,`

328. **38:16** (para,punct) no comma after et before a nested ut clause, nor before acc.+inf.; change of speaker (Tamar)
    **Apply:** `Gen.38.16` la: `et,` → `et`
    **Apply:** `Gen.38.16` la: `nesciēns,` → `nesciēns`
    **Apply:** `Gen.38.16` la: `nurum.` → `nurum. \p`

329. **38:19** (punct) participle phrase marked off
    **Apply:** `Gen.38.19` la: `Ipsa` → `Ipsa,`

330. **38:21** (punct) no comma before acc.+inf.
    **Apply:** `Gen.38.21` la: `negāssent,` → `negāssent`

331. **38:22** (punct) no comma before acc.+inf.
    **Apply:** `Gen.38.22` la: `negāre,` → `negāre`

332. **38:24** (punct) no comma before acc.+inf.
    **Apply:** `Gen.38.24` la: `nūntiātur,` → `nūntiātur`

333. **38:25** (punct) colon before enim → ;
    **Apply:** `Gen.38.25` la: `sint:` → `sint;`

334. **38:26** (punct) no comma between acc.+inf. object and verb; colon before -que (new action) → ;
    **Apply:** `Gen.38.26` la: `facere,` → `facere`
    **Apply:** `Gen.38.26` la: `locāsset:` → `locāsset;`

335. **39:2** (punct) verse-final colon before the relative quod-clause → ;
    **Apply:** `Gen.39.2` la: `fortūnātus:` → `fortūnātus;`

336. **39:3** (punct) no comma after ut before the nested clause; verse-final colon before the main clause → ,
    **Apply:** `Gen.39.3` la: `ut,` → `ut`
    **Apply:** `Gen.39.3` la: `caderet:` → `caderet,`

337. **39:7** (punct) ablative absolute marked off
    **Apply:** `Gen.39.7` la: `uxor` → `uxor,`
    **Apply:** `Gen.39.7` la: `oculīs` → `oculīs,`

338. **39:10** (punct) verse-final colon closing the dum-clause before its main clause → ,
    **Apply:** `Gen.39.10` la: `cōnsentit:` → `cōnsentit,`

339. **39:13** (punct) no comma before acc.+inf., nor before et joining two that share vīdit
    **Apply:** `Gen.39.13` la: `vīdit,` → `vīdit`
    **Apply:** `Gen.39.13` la: `pallium,` → `pallium`

340. **39:22** (punct) verse-final colon inside the ut-clause before nec → ,
    **Apply:** `Gen.39.22` la: `mandāret:` → `mandāret,`

341. **40:8** (punct) no comma before acc.+inf. nor before et joining two infinitives
    **Apply:** `Gen.40.8` la: `respondent,` → `respondent`
    **Apply:** `Gen.40.8` la: `sē,` → `sē`

342. **40:10** (punct) colon before a new clause (not an explanation) → ;
    **Apply:** `Gen.40.10` la: `palmitēs:` → `palmitēs;`

343. **40:14** (punct) no comma after ut before the nested cum-clause
    **Apply:** `Gen.40.14` la: `ut,` → `ut`

344. **40:15** (punct) colon before neque → ;
    **Apply:** `Gen.40.15` la: `sum:` → `sum;`

345. **40:16** (para,punct) ¶ in 1738 and NRSVue; change of speaker; no comma before acc.+inf. (twice)
    **Apply:** `Gen.40.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Gen.40.16` la: `vidēret,` → `vidēret`
    **Apply:** `Gen.40.16` la: `“somniāvī,` → `“somniāvī`

346. **40:21** (punct) verse-final colon before the contrast hunc autem → ;
    **Apply:** `Gen.40.21` la: `cyathīs:` → `cyathīs;`

347. **41:5** (punct) no comma before the accusative and infinitive; verse-final colon → ; (relative goes on)
    **Apply:** `Gen.41.5` la: `somniāvit,` → `somniāvit`
    **Apply:** `Gen.41.5` la: `ēlegantēs:` → `ēlegantēs;`

348. **41:7** (punct) no comma between subject and verb / before accusative and infinitive
    **Apply:** `Gen.41.7` la: `Pharaō,` → `Pharaō`

349. **41:8** (punct) colon before a new action and subject → . (Quod … prægustātor locūtus est)
    **Apply:** `Gen.41.8` la: `narrat: quod` → `narrat. Quod`

350. **41:14** (punct) colon before a new action → .; participle phrase and ablative absolute marked off
    **Apply:** `Gen.41.14` la: `jubet: quī` → `jubet. Quī,`
    **Apply:** `Gen.41.14` la: `vestīmentīs` → `vestīmentīs,`

351. **41:18** (punct) no comma before et joining two adjectives
    **Apply:** `Gen.41.18` la: `habitæ,` → `habitæ`

352. **41:19** (punct) verse-final colon → ; (relative goes on)
    **Apply:** `Gen.41.19` la: `vīderim:` → `vīderim;`

353. **41:20** (punct) verse-final colon → ; (relative goes on)
    **Apply:** `Gen.41.20` la: `obēsās:` → `obēsās;`

354. **41:23** (punct) no comma in an et … et list of short phrases
    **Apply:** `Gen.41.23` la: `minūtæ,` → `minūtæ`

355. **41:29** (punct) verse-final colon → ; (relative goes on)
    **Apply:** `Gen.41.29` la: `ferācitās:` → `ferācitās;`

356. **41:30** (punct) verse-final colon → ; (tantā, inquam resumes)
    **Apply:** `Gen.41.30` la: `sit:` → `sit;`

357. **41:37** (punct) verse-final colon → ; (iīsque cōnfessus est goes on)
    **Apply:** `Gen.41.37` la: `probāvit:` → `probāvit;`

358. **41:38** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.41.38` la: `est,` → `est`

359. **41:42** (punct) colon between main clauses → ;
    **Apply:** `Gen.41.42` la: `induit:` → `induit;`

360. **41:45** (punct) participle phrase marked off
    **Apply:** `Gen.41.45` la: `Jōsēphus` → `Jōsēphus,`

361. **41:48** (punct) verse-final colon → ; (tantumque … comportāvit goes on)
    **Apply:** `Gen.41.48` la: `contulit:` → `contulit;`

362. **41:49** (punct) no comma after ut before the nested quia clause
    **Apply:** `Gen.41.49` la: `ut,` → `ut`

363. **41:51** (punct) colon before a causal quod clause → comma
    **Apply:** `Gen.41.51` la: `Manassem:` → `Manassem,`

364. **41:54** (punct) colon between main clauses → ;
    **Apply:** `Gen.41.54` la: `Jōsēphus:` → `Jōsēphus;`

365. **41:55** (punct) colon → ;; no comma before the infinitive; verse-final colon before a capital (Jōsēphus) → .
    **Apply:** `Gen.41.55` la: `interpellant:` → `interpellant;`
    **Apply:** `Gen.41.55` la: `jubēns,` → `jubēns`
    **Apply:** `Gen.41.55` la: `obtemperārī:` → `obtemperārī.`

366. **42:1** (punct) colon before a cum clause → comma; no comma before the accusative and infinitive
    **Apply:** `Gen.42.1` la: `conveniēbātur:` → `conveniēbātur,`
    **Apply:** `Gen.42.1` la: `intellegēns,` → `intellegēns`

367. **42:2** (punct) no comma before the accusative and infinitive; colon → ;
    **Apply:** `Gen.42.2` la: `sē,` → `sē`
    **Apply:** `Gen.42.2` la: `cibāria:` → `cibāria;`

368. **42:3** (punct) before nam giving a reason: ;
    **Apply:** `Gen.42.3` la: `cœmendum:` → `cœmendum;`

369. **42:7** (punct) ubi clause marked off both sides; colon before sed → ;; no comma before the accusative and infinitive
    **Apply:** `Gen.42.7` la: `Jōsēphus` → `Jōsēphus,`
    **Apply:** `Gen.42.7` la: `agnōvit:` → `agnōvit;`
    **Apply:** `Gen.42.7` la: `respondent,` → `respondent`

370. **42:13** (para,punct) new speaker (the brothers); colon → ;
    **Apply:** `Gen.42.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Gen.42.13` la: `Chananæā:` → `Chananæā;`

371. **42:15** (punct) paren flag: no comma before the parenthesis; the comma before ut after it
    **Apply:** `Gen.42.15` la: `Pharaō,` → `Pharaō`
    **Apply:** `Gen.42.15` la: `probābiminī)` → `probābiminī),`

372. **42:16** (punct) colon between main clauses → ;
    **Apply:** `Gen.42.16` la: `arcessat:` → `arcessat;`

373. **42:19** (punct) colon before a contrast → ;
    **Apply:** `Gen.42.19` la: `fuistis:` → `fuistis;`

374. **42:20** (punct) verse-final colon → ; (cœpēruntque goes on)
    **Apply:** `Gen.42.20` la: `accēpērunt:` → `accēpērunt;`

375. **42:21** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.42.21` la: `dīcere,` → `dīcere`

376. **42:22** (punct) colon → ;
    **Apply:** `Gen.42.22` la: `obtemperāsse:` → `obtemperāsse;`

377. **42:23** (punct) paren flag: ablative absolute closed by a comma after the parenthesis
    **Apply:** `Gen.42.23` la: `interpres)` → `interpres),`

378. **42:24** (punct) participle phrase marked off
    **Apply:** `Gen.42.24` la: `illīs` → `illīs,`

379. **42:27** (punct) verse-final colon → comma (et frātrēs admonet, same subject)
    **Apply:** `Gen.42.27` la: `saccī:` → `saccī,`

380. **42:30** (punct) colon between items of the list → ;
    **Apply:** `Gen.42.30` la: `habuisset:` → `habuisset;`

381. **42:31** (punct) no comma after utque before the nested cum clause; no comma between the accusative and infinitive and its verb
    **Apply:** `Gen.42.31` la: `utque,` → `utque`
    **Apply:** `Gen.42.31` la: `esse,` → `esse`

382. **42:32** (punct) verse-final colon → comma: closes the cum clause before ille dīxisset
    **Apply:** `Gen.42.32` la: `Chananæā:` → `Chananæā,`

383. **42:33** (punct) no commas before the accusatives and infinitives; no comma after sī before the ablative absolute
    **Apply:** `Gen.42.33` la: `dīxisset,` → `dīxisset`
    **Apply:** `Gen.42.33` la: `scītūrum,` → `scītūrum`
    **Apply:** `Gen.42.33` la: `sī,` → `sī`

384. **42:34** (punct) colon → ;; no comma before the accusative and infinitive
    **Apply:** `Gen.42.34` la: `dūcerent:` → `dūcerent;`
    **Apply:** `Gen.42.34` la: `cognitūrum,` → `cognitūrum`

385. **42:37** (para,punct) new speaker (Reuben); ; between the two sentences of his offer
    **Apply:** `Gen.42.37` la: `\v 37` → `\p \v 37`
    **Apply:** `Gen.42.37` la: `addūxerō,` → `addūxerō;`

386. **42:38** (para,punct) new speaker (Jacob); colon before nam → ;; colon → ;
    **Apply:** `Gen.42.38` la: `\v 38` → `\p \v 38`
    **Apply:** `Gen.42.38` la: `vōbīscum:` → `vōbīscum;`
    **Apply:** `Gen.42.38` la: `est:` → `est;`

387. **43:3** (para,punct) new speaker (Judah); no comma before the accusative and infinitive
    **Apply:** `Gen.43.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Gen.43.3` la: `homō,` → `homō`

388. **43:5** (punct) colon before a quia clause → comma; no comma before the accusative and infinitive
    **Apply:** `Gen.43.5` la: `dēscendēmus:` → `dēscendēmus,`
    **Apply:** `Gen.43.5` la: `ille,` → `ille`

389. **43:6** (para,punct) new speaker (Israel); no comma before the accusative and infinitive
    **Apply:** `Gen.43.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Gen.43.6` la: `dīcerētis,` → `dīcerētis`

390. **43:7** (para,punct) new speaker (the brothers); no comma before an; no commas before the accusatives and infinitives
    **Apply:** `Gen.43.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Gen.43.7` la: `noster,` → `noster`
    **Apply:** `Gen.43.7` la: `poterāmus,` → `poterāmus`
    **Apply:** `Gen.43.7` la: `esse,` → `esse`

391. **43:8** (punct) no comma in a tum … tum list of short phrases
    **Apply:** `Gen.43.8` la: `nōbīs,` → `nōbīs`

392. **43:9** (punct) colon between main clauses → ;
    **Apply:** `Gen.43.9` la: `repetitō:` → `repetitō;`

393. **43:12** (punct) verse-final colon → ; (the commands go on)
    **Apply:** `Gen.43.12` la: `est:` → `est;`

394. **43:13** (punct) verse-final colon → ; (quem … mītiget Deus goes on)
    **Apply:** `Gen.43.13` la: `revertiminī:` → `revertiminī;`

395. **43:16** (punct) before enim giving a reason: ;
    **Apply:** `Gen.43.16` la: `præparet:` → `præparet;`

396. **43:18** (punct) cum clause marked off both sides; no comma before the accusative and infinitive; no comma after ut before the participle phrase; verse-final colon → comma (main verb accēdunt follows in 43:19)
    **Apply:** `Gen.43.18` la: `Illī` → `Illī,`
    **Apply:** `Gen.43.18` la: `arbitrātī,` → `arbitrātī`
    **Apply:** `Gen.43.18` la: `ut,` → `ut`
    **Apply:** `Gen.43.18` la: `retinērentur:` → `retinērentur,`

397. **43:20** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.43.20` la: `dēmōnstrant,` → `dēmōnstrant`

398. **43:21** (punct) colon → ;
    **Apply:** `Gen.43.21` la: `lībram:` → `lībram;`

399. **43:22** (punct) colon → ;
    **Apply:** `Gen.43.22` la: `attulisse:` → `attulisse;`

400. **43:23** (punct) participle phrase marked off both sides
    **Apply:** `Gen.43.23` la: `Ille` → `Ille,`

401. **43:24** (punct) colon between main clauses → ;
    **Apply:** `Gen.43.24` la: `intrōdūcit:` → `intrōdūcit;`

402. **43:25** (punct) paren flag: no comma before the accusative and infinitive; parenthesis kept
    **Apply:** `Gen.43.25` la: `enim,` → `enim`

403. **43:27** (punct) no colon before a speech that inquit follows
    **Apply:** `Gen.43.27` la: `et:` → `et`

404. **43:28** (punct) ablative absolute marked off; no comma between the infinitive object and its verb
    **Apply:** `Gen.43.28` la: `Illī` → `Illī,`
    **Apply:** `Gen.43.28` la: `valēre,` → `valēre`

405. **43:30** (punct) participle phrase closed by a comma
    **Apply:** `Gen.43.30` la: `ingressus` → `ingressus,`

406. **43:31** (punct) no comma before the accusative and infinitive; verse-final colon → ; (relative goes on)
    **Apply:** `Gen.43.31` la: `jussitque,` → `jussitque`
    **Apply:** `Gen.43.31` la: `appōnī:` → `appōnī;`

407. **43:33** (punct) colon (no explanation follows) → ;
    **Apply:** `Gen.43.33` la: `est:` → `est;`

408. **43:34** (punct) no comma before comparative quam
    **Apply:** `Gen.43.34` la: `major,` → `major`

409. **44:1** (punct) verse-final colon → ; (tum autem … continues the order)
    **Apply:** `Gen.44.1` la: `pōnat:` → `pōnat;`

410. **44:5** (punct) colon → ;; no comma after et before the nested indirect question
    **Apply:** `Gen.44.5` la: `persequātur: et,` → `persequātur; et`

411. **44:6** (punct) participle phrase marked off; colon → ;
    **Apply:** `Gen.44.6` la: `Ille` → `Ille,`
    **Apply:** `Gen.44.6` la: `solēret:` → `solēret;`

412. **44:8** (punct) verse-final colon → ;
    **Apply:** `Gen.44.8` la: `subripuerīmus:` → `subripuerīmus;`

413. **44:11** (punct) verse-final colon → ;
    **Apply:** `Gen.44.11` la: `aperiunt:` → `aperiunt;`

414. **44:12** (punct) participle phrase marked off both sides
    **Apply:** `Gen.44.12` la: `ille` → `ille,`

415. **44:13** (para,punct) 1738 ¶ (the return; 44:13–14 one sentence, so not at 44:14 with NRSVue); ablative absolute marked off; colon → ;
    **Apply:** `Gen.44.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Gen.44.13` la: `illī` → `illī,`
    **Apply:** `Gen.44.13` la: `revertuntur:` → `revertuntur;`

416. **44:15** (para,punct) new speaker (Joseph); no comma before the accusative and infinitive
    **Apply:** `Gen.44.15` la: `\v 15` → `\p \v 15`
    **Apply:** `Gen.44.15` la: `nesciēbātis,` → `nesciēbātis`

417. **44:16** (para,punct) new speaker (Judah); colon → ;; no comma in tam … quam
    **Apply:** `Gen.44.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Gen.44.16` la: `Deus:` → `Deus;`
    **Apply:** `Gen.44.16` la: `nōs,` → `nōs`

418. **44:17** (para,punct) new speaker (Joseph); immō begins a new sentence; ; before the contrasting command
    **Apply:** `Gen.44.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Gen.44.17` la: `inquit, “immō` → `inquit. “Immō`
    **Apply:** `Gen.44.17` la: `erit,` → `erit;`

419. **44:19** (punct) no comma before aut joining words; verse-final colon → comma closing the cum clause (respondimus follows)
    **Apply:** `Gen.44.19` la: `pater,` → `pater`
    **Apply:** `Gen.44.19` la: `frāter:` → `frāter,`

420. **44:20** (punct) no comma before et joining two subjects of esse
    **Apply:** `Gen.44.20` la: `senem,` → `senem`

421. **44:22** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.44.22` la: `respondimus,` → `respondimus`

422. **44:26** (punct) no comma before the accusative and infinitive; before enim giving a reason: ;
    **Apply:** `Gen.44.26` la: `respondimus,` → `respondimus`
    **Apply:** `Gen.44.26` la: `comitante:` → `comitante;`

423. **44:30** (punct) detached apposition marked off (as 44:24, 44:27)
    **Apply:** `Gen.44.30` la: `meum` → `meum,`

424. **44:31** (punct) colon (consequence) → ;
    **Apply:** `Gen.44.31` la: `moriētur:` → `moriētur;`

425. **44:33** (punct) before enim (neque enim) giving a reason: ;
    **Apply:** `Gen.44.33` la: `discēdat:` → `discēdat;`

426. **45:3** (punct) participle phrase marked off both sides
    **Apply:** `Gen.45.3` la: `ejus` → `ejus,`

427. **45:5** (punct) no comma before acc. and inf.
    **Apply:** `Gen.45.5` la: `ferte,` → `ferte`

428. **45:15** (punct) colon before connecting relative → ;
    **Apply:** `Gen.45.15` la: `Jōsēphus:` → `Jōsēphus;`

429. **45:16** (punct) participle phrase marked off both sides
    **Apply:** `Gen.45.16` la: `Pharaō eā` → `Pharaō, eā`

430. **45:18** (punct) no comma before acc. and inf.
    **Apply:** `Gen.45.18` la: `dīcatque,` → `dīcatque`

431. **45:20** (punct) colon before nam → ;
    **Apply:** `Gen.45.20` la: `morentur:` → `morentur;`

432. **45:22** (punct) colon before sed → ;
    **Apply:** `Gen.45.22` la: `splendidiōribus:` → `splendidiōribus;`

433. **45:23** (punct) colon → comma closing the participle phrase; second object follows
    **Apply:** `Gen.45.23` la: `portantēs:` → `portantēs,`

434. **45:24** (punct) colon not before speech/explanation/list → comma
    **Apply:** `Gen.45.24` la: `sunt:` → `sunt,`

435. **45:26** (punct) no comma before acc. and inf.
    **Apply:** `Gen.45.26` la: `eī,` → `eī`

436. **45:28** (punct) colon (no explanation) → ;
    **Apply:** `Gen.45.28` la: `Jōsēphus:` → `Jōsēphus;`

437. **46:3** (para,punct) change of speaker (God); colons not before explanation → . ; verse-final colon → . (v4 begins a sentence)
    **Apply:** `Gen.46.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Gen.46.3` la: `patris: nē` → `patris. Nē`
    **Apply:** `Gen.46.3` la: `prōpāgābō:` → `prōpāgābō.`

438. **46:4** (punct) capital after the new full stop at end of v3
    **Apply:** `Gen.46.4` la: `ego tēcum` → `Ego tēcum`

439. **46:7** (punct) verse-final colon → . (v8 Quōrum can begin a sentence)
    **Apply:** `Gen.46.7` la: `Ægyptum:` → `Ægyptum.`

440. **46:12** (punct) colon before sed → ;
    **Apply:** `Gen.46.12` la: `Zara:` → `Zara;`

441. **46:15** (punct) colon → ; before connecting relative; tum … tum single words, no comma
    **Apply:** `Gen.46.15` la: `fīliam:` → `fīliam;`
    **Apply:** `Gen.46.15` la: `fīliōrum,` → `fīliōrum`

442. **46:17** (punct) colon → ;
    **Apply:** `Gen.46.17` la: `Seram:` → `Seram;`

443. **46:20** (punct) detached apposition marked off both sides
    **Apply:** `Gen.46.20` la: `Āsenathā` → `Āsenathā,`

444. **46:21** (punct) no comma before et joining single names (as vv. 9, 11, 13)
    **Apply:** `Gen.46.21` la: `Huppīm,` → `Huppīm`

445. **47:1** (punct) no comma before acc. and inf.
    **Apply:** `Gen.47.1` la: `eī,` → `eī`

446. **47:2** (punct) verse-final colon → . (v3 Quī can begin a sentence)
    **Apply:** `Gen.47.2` la: `cōnstituit:` → `cōnstituit.`

447. **47:4** (punct) colon → ;
    **Apply:** `Gen.47.4` la: `famēs:` → `famēs;`

448. **47:6** (punct) colons between main clauses → ;; no comma after et before the nested sī clause
    **Apply:** `Gen.47.6` la: `terra:` → `terra;`
    **Apply:** `Gen.47.6` la: `conlocā:` → `conlocā;`
    **Apply:** `Gen.47.6` la: `Gōssene: et,` → `Gōssene; et`

449. **47:15** (punct) no comma before acc. and inf.; colon before nam → ;
    **Apply:** `Gen.47.15` la: `velit,` → `velit`
    **Apply:** `Gen.47.15` la: `ēmorī:` → `ēmorī;`

450. **47:16** (punct) no comma after ut before the nested sī clause
    **Apply:** `Gen.47.16` la: `ut,` → `ut`

451. **47:17** (punct) colon → ;; no commas in the et … et list of short phrases
    **Apply:** `Gen.47.17` la: `faciunt:` → `faciunt;`
    **Apply:** `Gen.47.17` la: `equīs,` → `equīs`
    **Apply:** `Gen.47.17` la: `caprīnōque,` → `caprīnōque`
    **Apply:** `Gen.47.17` la: `pecore,` → `pecore`

452. **47:18** (punct) comma moved from before the parenthesis to after it, opening the ablative absolute
    **Apply:** `Gen.47.18` la: `dēmōnstrant,` → `dēmōnstrant`
    **Apply:** `Gen.47.18` la: `appellantēs)` → `appellantēs),`

453. **47:19** (punct) colon → ;
    **Apply:** `Gen.47.19` la: `emat:` → `emat;`

454. **47:21** (punct) colon (contrast, autem) → ;
    **Apply:** `Gen.47.21` la: `est:` → `est;`

455. **47:25** (punct) no commas around the acc. and inf. objects; no comma after et before them
    **Apply:** `Gen.47.25` la: `illī,` → `illī`
    **Apply:** `Gen.47.25` la: `acceptam,` → `acceptam`
    **Apply:** `Gen.47.25` la: `adficī,` → `adficī`
    **Apply:** `Gen.47.25` la: `et,` → `et`
    **Apply:** `Gen.47.25` la: `futūrōs,` → `futūrōs`

456. **47:28** (punct) colon → . (new sentence: the cum clause runs into v29)
    **Apply:** `Gen.47.28` la: `septemdecim: cumque` → `septemdecim. Cumque`

457. **47:29** (punct) verse-final colon → comma: ut … nōn … sepeliās, sed … trānsferās (v30) is one clause
    **Apply:** `Gen.47.29` la: `sepeliās:` → `sepeliās,`

458. **48:1** (punct) no comma before acc. and inf.; verse-final colon → . (v2 Quæ can begin a sentence)
    **Apply:** `Gen.48.1` la: `nūntiātur,` → `nūntiātur`
    **Apply:** `Gen.48.1` la: `adhibet:` → `adhibet.`

459. **48:2** (punct) capital after v1's stop; no comma after et before the participle phrase
    **Apply:** `Gen.48.2` la: `quæ` → `Quæ`
    **Apply:** `Gen.48.2` la: `et,` → `et`

460. **48:3** (punct) no comma before -que joining words that share a verb
    **Apply:** `Gen.48.3` la: `incrēmentum,` → `incrēmentum`

461. **48:13** (punct) colon inside the cum clause → comma (two objects of one verb)
    **Apply:** `Gen.48.13` la: `sinistram:` → `sinistram,`

462. **48:14** (punct) colon → comma (sinistram shares imposuit); comma before nam → ;
    **Apply:** `Gen.48.14` la: `nātū:` → `nātū,`
    **Apply:** `Gen.48.14` la: `compōnēns,` → `compōnēns;`

463. **48:16** (punct) detached apposition marked off (as patrēs meī, Abrāhāmus et Isaacus, in v15)
    **Apply:** `Gen.48.16` la: `patrum` → `patrum,`
    **Apply:** `Gen.48.16` la: `Isaacī` → `Isaacī,`

464. **48:18** (punct) reason clause and command: comma → ;
    **Apply:** `Gen.48.18` la: `est,` → `est;`

465. **48:19** (para,punct) change of speaker (Israel answers); colon before contrast (tamen) → ;
    **Apply:** `Gen.48.19` la: `\v 19` → `\p \v 19`
    **Apply:** `Gen.48.19` la: `ēvādet:` → `ēvādet;`

466. **48:21** (punct) verse-final colon → ; (v22 et ego … a new main clause, no explanation)
    **Apply:** `Gen.48.21` la: `redūcet:` → `redūcet;`

467. **49:3** (punct) colon → ; (contrast, not an explanation)
    **Apply:** `Gen.49.3` la: `initium:` → `initium;`

468. **49:5** (punct) verse-final colon → . (49:6 begins a sentence)
    **Apply:** `Gen.49.5` la: `crūdēlitātis:` → `crūdēlitātis.`

469. **49:6** (punct) capital after 49:5's new full stop; note kept (accurate, at its word)
    **Apply:** `Gen.49.6` la: `eōrum` → `Eōrum`

470. **49:8** (punct) colon → ; (two main clauses joined in sense)
    **Apply:** `Gen.49.8` la: `habentem:` → `habentem;`

471. **49:11** (punct) colon → ; (two main clauses)
    **Apply:** `Gen.49.11` la: `adligābit:` → `adligābit;`

472. **49:13** (punct) no comma before et joining objects of one verb; colon → ;
    **Apply:** `Gen.49.13` la: `accolet,` → `accolet`
    **Apply:** `Gen.49.13` la: `nāvium:` → `nāvium;`

473. **49:24** (punct) colon → ; list of ā-phrases (ā manibus …; ā Deō …; ab Omnipotente …) each with its own commas
    **Apply:** `Gen.49.24` la: `Isrāēlis:` → `Isrāēlis;`

474. **49:25** (punct) colon → ; same list
    **Apply:** `Gen.49.25` la: `tulit:` → `tulit;`

475. **49:28** (punct) colon → . (a new action, not an explanation)
    **Apply:** `Gen.49.28` la: `eōrum: et` → `eōrum. Et`

476. **49:29** (punct) second colon → ; (consequence; the first introduces speech)
    **Apply:** `Gen.49.29` la: `aggregābor:` → `aggregābor;`

477. **49:31** (punct) colons in a series of clauses → ;
    **Apply:** `Gen.49.31` la: `Sara:` → `Sara;`
    **Apply:** `Gen.49.31` la: `Rebecca:` → `Rebecca;`

478. **49:32** (punct) no comma before et joining two genitives of one noun
    **Apply:** `Gen.49.32` la: `fundī,` → `fundī`

479. **50:1** (punct) participle phrases marked off both sides; no comma before et joining the two participles
    **Apply:** `Gen.50.1` la: `Jōsēphus` → `Jōsēphus,`
    **Apply:** `Gen.50.1` la: `inlāpsus,` → `inlāpsus`

480. **50:5** (punct) no comma before the accusative and infinitive (sē … inhumātūrum); none before et joining two infinitives of licēret
    **Apply:** `Gen.50.5` la: `esset,` → `esset`
    **Apply:** `Gen.50.5` la: `īre,` → `īre`

481. **50:11** (punct) participle phrase marked off, no comma between subject and verb nor before the accusative and infinitive; colon → ; (consequence)
    **Apply:** `Gen.50.11` la: `videntēs` → `videntēs,`
    **Apply:** `Gen.50.11` la: `Chananææ, dīcēbant,` → `Chananææ dīcēbant`
    **Apply:** `Gen.50.11` la: `Ægyptiīs:` → `Ægyptiīs;`

482. **50:14** (punct) no comma before et joining two objects of cum
    **Apply:** `Gen.50.14` la: `suīs,` → `suīs`

483. **50:15** (punct) cum clause marked off both sides, no comma before its accusative and infinitive; adjective phrase iīs īnfēnsus marked off
    **Apply:** `Gen.50.15` la: `frātrēs` → `frātrēs,`
    **Apply:** `Gen.50.15` la: `vidērent,` → `vidērent`
    **Apply:** `Gen.50.15` la: `ipse` → `ipse,`

484. **50:16** (punct) no comma before the accusative and infinitive
    **Apply:** `Gen.50.16` la: `faciunt,` → `faciunt`

485. **50:17** (punct) colon → ; (two clauses joined in sense, then/now)
    **Apply:** `Gen.50.17` la: `ignōsceret:` → `ignōsceret;`

486. **50:23** (punct) detached apposition fīliī Manassis marked off
    **Apply:** `Gen.50.23` la: `quoque` → `quoque,`
    **Apply:** `Gen.50.23` la: `Manassis` → `Manassis,`

487. **50:24** (para,punct) para: 1738 ¶ and NRSVue, Joseph's last words; no comma before the accusative and infinitive; colon → ; (contrast autem)
    **Apply:** `Gen.50.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Gen.50.24` la: `commonuit,` → `commonuit`
    **Apply:** `Gen.50.24` la: `moritūrum:` → `moritūrum;`

488. **50:26** (punct) no comma before et joining two participles of one verb
    **Apply:** `Gen.50.26` la: `condītusque,` → `condītusque`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

489. **8:20** (para) new action (the altar), new sentence; 1738 ¶ and NRSVue both break here
    **Apply:** `Gen.8.20` la: `\v 20` → `\p \v 20`

490. **19:24** (para) no break inside Castellio's sentence (begun at 19:22 Atque hanc ob causam …); ¶ not in 1738
    **Apply:** `Gen.19.24` la: `\p \v 24` → `\v 24`

491. **27:38** (para) new speaker: \p before the sentence that introduces Isaac's answer (NRSVue 39)
    **Apply:** `Gen.27.38` la: `pater.”` → `pater.” \p`

492. **28:16** (para) change of speaker (Jova → Jacob): new paragraph
    **Apply:** `Gen.28.16` la: `\v 16` → `\p \v 16`

493. **29:4** (para) new speech after narrative (NRSVue 4); \p at the shepherds' answer (change of speaker; inner \p on its own line)
    **Apply:** `Gen.29.4` la: `\v 4` → `\p \v 4`
    **Apply:** `Gen.29.4` la: `estis?”` → `estis?” \p`

494. **29:5** (para) dialogue: \p at each change of speaker
    **Apply:** `Gen.29.5` la: `\v 5` → `\p \v 5`
    **Apply:** `Gen.29.5` la: `fīlium?”` → `fīlium?” \p`

495. **29:6** (para) dialogue: \p at each change of speaker
    **Apply:** `Gen.29.6` la: `\v 6 “Valetne?”` → `\p \v 6 “Valetne?” \p`

496. **30:3** (para) dialogue: change of speaker (Rachel answers Jacob)
    **Apply:** `Gen.30.3` la: `\v 3` → `\p \v 3`

497. **30:14** (para) new episode, wheat harvest (NRSVue 14)
    **Apply:** `Gen.30.14` la: `\v 14` → `\p \v 14`

498. **30:15** (para) change of speaker inside the verse (inner \p on its own line)
    **Apply:** `Gen.30.15` la: `meī?”` → `meī?” \p`

499. **30:29** (para) change of speaker
    **Apply:** `Gen.30.29` la: `\v 29` → `\p \v 29`

500. **31:17** (para) narrative resumes after the speeches, the departure (NRSVue 17)
    **Apply:** `Gen.31.17` la: `\v 17` → `\p \v 17`

501. **31:31** (para) change of speaker
    **Apply:** `Gen.31.31` la: `\v 31` → `\p \v 31`

502. **31:55** (para) next morning, Laban leaves (NRSVue 55)
    **Apply:** `Gen.31.55` la: `\v 55` → `\p \v 55`

503. **32:3** (para) new episode, the messengers to Esau (NRSVue 3)
    **Apply:** `Gen.32.3` la: `\v 3` → `\p \v 3`

504. **32:27** (para) dialogue: \p at each change of speaker
    **Apply:** `Gen.32.27` la: `\v 27` → `\p \v 27`
    **Apply:** `Gen.32.27` la: `nōmen?”` → `nōmen?” \p`

505. **32:28** (para) dialogue: change of speaker
    **Apply:** `Gen.32.28` la: `\v 28` → `\p \v 28`

506. **33:5** (para) new speaker (Jacob) gets a paragraph
    **Apply:** `Gen.33.5` la: `istī?”` → `istī?” \p`

507. **33:8** (para) new speaker (Jacob), \p before the speech since inquit follows
    **Apply:** `Gen.33.8` la: `occurrī?”` → `occurrī?” \p`

508. **33:9** (para) new speaker (Esau)
    **Apply:** `Gen.33.9` la: `\v 9` → `\p \v 9`

509. **33:10** (para) new speaker (Jacob)
    **Apply:** `Gen.33.10` la: `\v 10` → `\p \v 10`

510. **33:12** (para) new speaker (Jacob) before Cui Jācōbus
    **Apply:** `Gen.33.12` la: `comitābor.”` → `comitābor.” \p`

511. **33:15** (para) new speaker (Jacob)
    **Apply:** `Gen.33.15` la: `relinquam.”` → `relinquam.” \p`

512. **34:11** (para) new speaker (Shechem)
    **Apply:** `Gen.34.11` la: `\v 11` → `\p \v 11`

513. **34:25** (para) new time and episode (NRSVue breaks)
    **Apply:** `Gen.34.25` la: `\v 25` → `\p \v 25`

514. **36:6** (para) new action (Esau leaves Canaan; NRSVue breaks)
    **Apply:** `Gen.36.6` la: `\v 6` → `\p \v 6`

515. **37:7** (para) change of speaker (the brothers)
    **Apply:** `Gen.37.7` la: `venerābantur.”` → `venerābantur.” \p`

516. **38:17** (para) change of speaker twice
    **Apply:** `Gen.38.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Gen.38.17` la: `ille.` → `ille. \p`

517. **40:9** (para) change of speaker (the cupbearer); NRSVue breaks here
    **Apply:** `Gen.40.9` la: `\v 9` → `\p \v 9`

518. **40:18** (para) change of speaker (Joseph)
    **Apply:** `Gen.40.18` la: `\v 18` → `\p \v 18`

519. **40:20** (para) ¶ in 1738 and NRSVue
    **Apply:** `Gen.40.20` la: `\v 20` → `\p \v 20`

520. **41:16** (para) new speaker (Joseph answers)
    **Apply:** `Gen.41.16` la: `\v 16` → `\p \v 16`

521. **41:17** (para) new speaker (Pharaoh)
    **Apply:** `Gen.41.17` la: `\v 17` → `\p \v 17`

522. **41:50** (para) 1738 ¶ and NRSVue both begin a paragraph (Joseph's sons)
    **Apply:** `Gen.41.50` la: `\v 50` → `\p \v 50`

523. **42:10** (para) new speaker (the brothers)
    **Apply:** `Gen.42.10` la: `\v 10` → `\p \v 10`

524. **42:12** (para) new speaker (Joseph)
    **Apply:** `Gen.42.12` la: `\v 12` → `\p \v 12`

525. **42:14** (para) new speaker (Joseph)
    **Apply:** `Gen.42.14` la: `\v 14` → `\p \v 14`

526. **43:11** (para) new speaker (Israel); NRSVue paragraph
    **Apply:** `Gen.43.11` la: `\v 11` → `\p \v 11`

527. **44:3** (para) 1738 ¶: new time (next morning)
    **Apply:** `Gen.44.3` la: `\v 3` → `\p \v 3`

528. **44:10** (para) new speaker (the steward)
    **Apply:** `Gen.44.10` la: `\v 10` → `\p \v 10`

529. **45:21** (para) ¶ in 1738 and NRSVue; new action
    **Apply:** `Gen.45.21` la: `\v 21` → `\p \v 21`

530. **46:2** (para) change of speaker (Jacob answers; inquit follows the speech)
    **Apply:** `Gen.46.2` la: `Jācōbe.”` → `Jācōbe.” \p`

531. **46:5** (para) ¶ in 1738 and NRSVue; new action after the vision
    **Apply:** `Gen.46.5` la: `\v 5` → `\p \v 5`

532. **47:7** (para) ¶ in 1738 and NRSVue; new scene (Jacob before Pharaoh)
    **Apply:** `Gen.47.7` la: `\v 7` → `\p \v 7`

533. **47:30** (para) change of speaker (Joseph answers)
    **Apply:** `Gen.47.30` la: `trānsferās.”` → `trānsferās.” \p`

534. **47:31** (para) change of speaker (Israel)
    **Apply:** `Gen.47.31` la: `\v 31` → `\p \v 31`

535. **48:9** (para) change of speaker twice (Joseph, then Israel)
    **Apply:** `Gen.48.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Gen.48.9` la: `est.”` → `est.” \p`

## Edge cases, for Nathan

*Claude's recommendation (2026-12-12), each item read with its verse:* accept all 88, as decision 11 did for the NT's open items, except item 592 (37:35), which is yours: 1738 prints *cumque pater deplorans* (leaf 99, read on the page), no sense and no verb; *eumque* (Hebrew אֹתוֹ אָבִיו, "his father wept for him") would be the c/e misprint the page shows at 15:7, but no printing has it, so it is a conjecture (Claude recommends it, in the edited text only). Items 611–614 (46:31–34) move words to the Hebrew/KJV verses; the word order was checked unchanged (ruling 7C). Items 537–538 put 2:11–12's parenthesis where 1738 has it.

**Decision:** accept all, item 592 *eumque* included (Nathan, 2026-12-12: "Accept them", on Claude's recommendations)

536. **1:20** (punct) no comma before et joining two objects of ēderet (second carries a relative clause)
    **Apply:** `Gen.1.20` la: `animantēs,` → `animantēs`

537. **2:11** (punct) 1738 opens the parenthesis here and closes it after probatissimum: the sentence runs on into 2:12
    **Apply:** `Gen.2.11` la: `est.` → `est`

538. **2:12** (punct) 1738's parenthesis covers only est … probatissimum; ubi etiam continues 2:11's ubi aurum est (no semicolon before a relative); no comma before et joining two subjects
    **Apply:** `Gen.2.12` la: `(Est` → `(est`
    **Apply:** `Gen.2.12` la: `probātissimum;` → `probātissimum),`
    **Apply:** `Gen.2.12` la: `bdellium,` → `bdellium`
    **Apply:** `Gen.2.12` la: `gemma.)` → `gemma.`

539. **4:2** (form) Hīc → Hic: the pronoun (this Abel), the name just given; 1738 Hic
    **Apply:** `Gen.4.2` la: `Hīc` → `Hic`

540. **4:11** (punct) ut … ea … nōn præbeat, utque … vagēris is one result clause (subjunctive præbeat, utque need the ut): . → ,
    **Apply:** `Gen.4.11` la: `accēperit.` → `accēperit,`

541. **4:12** (punct) continues 4:11's ut-clause: lower case
    **Apply:** `Gen.4.12` la: `Ea` → `ea`

542. **4:19** (form) Hīc → Hic: the pronoun (this Lamech, named last in 4:18); 1738 Hic
    **Apply:** `Gen.4.19` la: `Hīc` → `Hic`

543. **6:2** (punct) no comma between subject and verb; participle phrase marked off after captī (edge: captī may be attributive)
    **Apply:** `Gen.6.2` la: `captī` → `captī,`
    **Apply:** `Gen.6.2` la: `Deī’.\f*,` → `Deī’.\f*`

544. **6:7** (punct) no comma before et/atque joining words; dashes left usque adeō … as a main clause with no stop (1738 colons) → , … ;
    **Apply:** `Gen.6.7` la: `dēlēre—nec` → `dēlēre, nec`
    **Apply:** `Gen.6.7` la: `pecora,` → `pecora`
    **Apply:** `Gen.6.7` la: `rēpentia,` → `rēpentia`
    **Apply:** `Gen.6.7` la: `volucrēs—usque` → `volucrēs; usque`

545. **7:17** (punct) no comma before et joining two participles; the participle phrase marked off from arca (edge: the opening comma is added)
    **Apply:** `Gen.7.17` la: `arca` → `arca,`
    **Apply:** `Gen.7.17` la: `locō,` → `locō`

546. **8:3** (punct) participle phrase marked off on both sides (edge: opening comma added)
    **Apply:** `Gen.8.3` la: `aquæ` → `aquæ,`

547. **8:14** (para) new time and God's command, new sentence; 1738 ¶ (NRSVue none)
    **Apply:** `Gen.8.14` la: `\v 14` → `\p \v 14`

548. **8:21** (punct) no comma before the infinitive (numquam … prōsequī); paren flag: the ut-clause is marked off after the parenthesis, not before it (edge: parentheses kept)
    **Apply:** `Gen.8.21` la: `animō,` → `animō`
    **Apply:** `Gen.8.21` la: `prōsequī,` → `prōsequī`
    **Apply:** `Gen.8.21` la: `puerīs)` → `puerīs),`

549. **10:11** (punct) participle phrase closed by a comma; no commas in the et … et list of single names (the long last member, 10:12 et Resem …, keeps the verse-final comma)
    **Apply:** `Gen.10.11` la: `ortus` → `ortus,`
    **Apply:** `Gen.10.11` la: `condidit,` → `condidit`
    **Apply:** `Gen.10.11` la: `Robōthir,` → `Robōthir`

550. **10:19** (punct) no capital after an explanatory colon (printed a); no commas in the et … et list of single names
    **Apply:** `Gen.10.19` la: `Ā` → `ā`
    **Apply:** `Gen.10.19` la: `Gomorram,` → `Gomorram`
    **Apply:** `Gen.10.19` la: `Adamam,` → `Adamam`

551. **11:29** (punct) colon before the explanation (the verbless clause cannot stand as a sentence); the stop goes outside the parenthesis
    **Apply:** `Gen.11.29` la: `uxōrēs.` → `uxōrēs:`
    **Apply:** `Gen.11.29` la: `Iscam.)` → `Iscam).`

552. **15:18** (punct) edge: dash → colon before the list of peoples (1738 prints Euphratem:; the dash is not on the rule card)
    **Apply:** `Gen.15.18` la: `Euphrātem—` → `Euphrātem:`

553. **16:2** (para) edge: \p before Ad quod removed: reported proposal and consent, no turn; 1738 and NRSVue run on
    **Apply:** `Gen.16.2` la: `\p Ad` → `Ad`

554. **17:22** (punct) participle phrase marked off; no comma between subject and verb
    **Apply:** `Gen.17.22` la: `locūtus Deus,` → `locūtus, Deus`

555. **18:13** (punct) the question runs to cōnsenuit: ? moved from before inquit to the end
    **Apply:** `Gen.18.13` la: `Sara?”` → `Sara,”`
    **Apply:** `Gen.18.13` la: `cōnsenuit.` → `cōnsenuit?`

556. **21:4** (punct) flag paren: parentheses → commas off the clause (edge: parentheses may stand)
    **Apply:** `Gen.21.4` la: `diē (ut` → `diē, ut`
    **Apply:** `Gen.21.4` la: `jussus)` → `jussus,`

557. **23:11** (punct) comma splice after the vocative → : (what he is to hear follows; edge: ; or . possible)
    **Apply:** `Gen.23.11` la: `Domine,` → `Domine:`

558. **24:42** (form,punct) venī → vēnī (perfect); prōsperāre → prosperāre (Gaffiot prospĕrō; 24:21 prosperāret); edge: sī clause read as sī placēret … prosperāre, no comma after ut
    **Apply:** `Gen.24.42` la: `venī,` → `vēnī,`
    **Apply:** `Gen.24.42` la: `ut,` → `ut`
    **Apply:** `Gen.24.42` la: `placēret,` → `placēret`
    **Apply:** `Gen.24.42` la: `prōsperāre,` → `prosperāre,`

559. **24:47** (para,punct) indirect question marked off; \p removed: the servant's own speech goes on, and the break did not reopen “ (edge: or keep \p and reopen “)
    **Apply:** `Gen.24.47` la: `“Quærentīque` → `“Quærentīque,`
    **Apply:** `Gen.24.47` la: `fīlia` → `fīlia,`
    **Apply:** `Gen.24.47` la: `\p Tum` → `Tum`

560. **24:62** (punct) flag paren: the comma closing the participle phrase moves after the parenthesis (with 24:63)
    **Apply:** `Gen.24.62` la: `revertēns,` → `revertēns`

561. **24:63** (punct) flag paren: parenthesis kept, comma after it (with 24:62)
    **Apply:** `Gen.24.63` la: `exierat)` → `exierat),`

562. **25:21** (punct) paren flag: the comma closing the ut clause after the parenthesis, not before it
    **Apply:** `Gen.25.21` la: `conciperet,` → `conciperet`
    **Apply:** `Gen.25.21` la: `sterilis)` → `sterilis),`

563. **27:21** (punct) no comma before necne (as before an); edge: necne treated as an
    **Apply:** `Gen.27.21` la: `Ēsāus,` → `Ēsāus`

564. **27:37** (punct) no comma before atque joining two nouns of one verb; edge: Castellio's afterthought comma
    **Apply:** `Gen.27.37` la: `mūnīvī,` → `mūnīvī`

565. **27:43** (punct) no capital after a colon that is not opening speech; edge: or a full stop
    **Apply:** `Gen.27.43` la: `Aufuge` → `aufuge`

566. **28:5** (punct) detached apposition suæ et Ēsāī mātris marked off; edge: otherwise reads "his Rebecca"
    **Apply:** `Gen.28.5` la: `Rebeccæ` → `Rebeccæ,`
    **Apply:** `Gen.28.5` la: `mātris` → `mātris,`

567. **28:6** (punct) no comma before acc. and inf.; none after et before a nested clause; edge: the verse-final colon inside the ubi clause (6–8) → ; between its long members
    **Apply:** `Gen.28.6` la: `animadvertit,` → `animadvertit`
    **Apply:** `Gen.28.6` la: `et, postquam` → `et postquam`
    **Apply:** `Gen.28.6` la: `et, nē` → `et nē`
    **Apply:** `Gen.28.6` la: `vetuisse:` → `vetuisse;`

568. **28:7** (punct) lower case after 28.6's colon → ; (the same ubi clause goes on)
    **Apply:** `Gen.28.7` la: `Illum` → `illum`

569. **28:12** (punct) participle phrase marked off; colon → , before the relative clause; edge: the relative per quam with a comma, not ; or .
    **Apply:** `Gen.28.12` la: `quæ` → `quæ,`
    **Apply:** `Gen.28.12` la: `innīxa` → `innīxa,`
    **Apply:** `Gen.28.12` la: `pertingeret:` → `pertingeret,`

570. **29:21** (para,punct) edge para: seven years on, a turn (NRSVue 21); no comma after ut before the nested clause
    **Apply:** `Gen.29.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Gen.29.21` la: `ut,` → `ut`

571. **31:19** (para) edge para: Rachel's theft, a new thread (NRSVue 19)
    **Apply:** `Gen.31.19` la: `\v 19` → `\p \v 19`

572. **31:24** (para,punct) edge para: God's warning (NRSVue 24); participle phrase marked off both sides
    **Apply:** `Gen.31.24` la: `\v 24` → `\p \v 24`
    **Apply:** `Gen.31.24` la: `Deus` → `Deus,`

573. **31:26** (para) edge para: Laban's speech begins (new speech, not an answer)
    **Apply:** `Gen.31.26` la: `\v 26` → `\p \v 26`

574. **31:51** (para,quote) edge: Laban's covenant words (Hebrew a new 'Laban said', NRSVue 51); speech reopens with “ in the new paragraph, 50 left open
    **Apply:** `Gen.31.51` la: `\v 51 Vidēs` → `\p \v 51 “Vidēs`

575. **32:17** (punct) no comma after ut; edge: verse-final colon → , since 18's respondeat completes the ut clause
    **Apply:** `Gen.32.17` la: `ut,` → `ut`
    **Apply:** `Gen.32.17` la: `agat:` → `agat,`

576. **32:18** (punct) edge: respondeat is the verb of 17's ut clause → lower case; no comma before acc. + inf.; colon → ;
    **Apply:** `Gen.32.18` la: `Respondeat,` → `respondeat`
    **Apply:** `Gen.32.18` la: `mittātur:` → `mittātur;`

577. **33:11** (punct,para) no comma before acc.+inf. (high); \p before Sīc, the sentence that brings in Esau's next speech (edge: NRSVue breaks at 12)
    **Apply:** `Gen.33.11` la: `patere,` → `patere`
    **Apply:** `Gen.33.11` la: `habeō.”` → `habeō.” \p`

578. **34:7** (punct) no comma before the acc.+inf. after exārserant (edge: long, causal)
    **Apply:** `Gen.34.7` la: `exārserant,` → `exārserant`

579. **35:18** (punct) sentence runs on from 17: lower case (high); parentheses → commas (flag; edge: the nam aside inside the sentence)
    **Apply:** `Gen.35.18` la: `Illa` → `illa,`
    **Apply:** `Gen.35.18` la: `agēns (nam` → `agēns, nam`
    **Apply:** `Gen.35.18` la: `est)` → `est,`

580. **35:22** (para) new section (the list of sons; H's petucha and NRSVue break there)
    **Apply:** `Gen.35.22` la: `displicuit.` → `displicuit. \p`

581. **36:7** (punct) no comma before et joining infinitives that share possent (high); colon → ; (edge: restatement, not explanation)
    **Apply:** `Gen.36.7` la: `habitāre,` → `habitāre`
    **Apply:** `Gen.36.7` la: `possent:` → `possent;`

582. **36:15** (punct) asyndetic main clauses: , → colon (the second clause sets out the list; edge: or ;)
    **Apply:** `Gen.36.15` la: `ducēs,` → `ducēs:`

583. **36:24** (punct) verse-final colon → ; (25 goes on with -que and Ana as subject; edge: or .)
    **Apply:** `Gen.36.24` la: `pāsceret:` → `pāsceret;`

584. **37:5** (para) new episode (first dream); NRSVue breaks here
    **Apply:** `Gen.37.5` la: `\v 5` → `\p \v 5`

585. **37:9** (para) second dream; NRSVue breaks here
    **Apply:** `Gen.37.9` la: `\v 9` → `\p \v 9`

586. **37:10** (para,punct) change of speaker (the father); edge: an lowercase as an alternative question after ?
    **Apply:** `Gen.37.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Gen.37.10` la: `An` → `an`

587. **37:14** (punct) no comma in tam … quam of single words; edge: participle phrase closed by a comma
    **Apply:** `Gen.37.14` la: `ipsī,` → `ipsī`
    **Apply:** `Gen.37.14` la: `Hebrōnis` → `Hebrōnis,`

588. **37:17** (para,punct) change of speaker (the man answers); no comma before acc.+inf.; participle phrase marked off; edge: ; before nam after inquit
    **Apply:** `Gen.37.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Gen.37.17` la: `inquit,` → `inquit;`
    **Apply:** `Gen.37.17` la: `audīvī,` → `audīvī`
    **Apply:** `Gen.37.17` la: `Jōsēphus` → `Jōsēphus,`
    **Apply:** `Gen.37.17` la: `subsecūtus` → `subsecūtus,`

589. **37:19** (punct) no comma before acc.+inf.; edge: colon in running reported speech → ;
    **Apply:** `Gen.37.19` la: `dīcentēs,` → `dīcentēs`
    **Apply:** `Gen.37.19` la: `illum:` → `illum;`

590. **37:20** (punct) no comma before et joining gerundives sharing esse, nor before acc.+inf.; colon before a consequence → ;
    **Apply:** `Gen.37.20` la: `esse, et` → `esse et`
    **Apply:** `Gen.37.20` la: `dīcendumque,` → `dīcendumque`
    **Apply:** `Gen.37.20` la: `dēvorātum:` → `dēvorātum;`

591. **37:21** (punct) verse-final colon before hortābāturque (same subject, -que) → ,
    **Apply:** `Gen.37.21` la: `dēterrēbat:` → `dēterrēbat,`

592. **37:35** (slip) S? 1738 prints cumque (leaf 99, read on the page): no sense, no verb; eumque (Hebrew אֹתוֹ אָבִיו, his father wept for him) as the c/e misprint at 15:7 cum/eum, but no printing has it: a conjecture, for Nathan (Claude recommends eumque, edited text only)
    **Apply:** `Gen.37.35` la: `cumque` → `eumque`

593. **38:6** (para) ¶ in 1738; Tamar's story begins (NRSVue no break)
    **Apply:** `Gen.38.6` la: `\v 6` → `\p \v 6`

594. **38:10** (punct) no comma between subject and verb; participle phrase closed instead
    **Apply:** `Gen.38.10` la: `offēnsus Jōva,` → `offēnsus, Jōva`

595. **38:18** (para,punct) change of speaker twice; colon before et → ;; edge: et … et list of short members without commas, the relative kept marked off
    **Apply:** `Gen.38.18` la: `\v 18` → `\p \v 18`
    **Apply:** `Gen.38.18` la: `arrabōnem?”` → `arrabōnem?” \p`
    **Apply:** `Gen.38.18` la: `tuum,` → `tuum`
    **Apply:** `Gen.38.18` la: `vittam,` → `vittam`
    **Apply:** `Gen.38.18` la: `dat:` → `dat;`

596. **38:20** (para) new scene (the pledge sought); NRSVue breaks here
    **Apply:** `Gen.38.20` la: `\v 20` → `\p \v 20`

597. **39:6** (para,punct) no comma after nisi before ut; edge: break at Joseph's beauty, which sets up the next episode (NRSVue)
    **Apply:** `Gen.39.6` la: `nisi,` → `nisi`
    **Apply:** `Gen.39.6` la: `habēret.` → `habēret. \p`

598. **39:9** (punct) no comma before comparative quam; edge: colon before the indignant question → ;
    **Apply:** `Gen.39.9` la: `major,` → `major`
    **Apply:** `Gen.39.9` la: `uxor:` → `uxor;`

599. **39:17** (form,punct) form: Hebræum as at 39:14 and 40:15 (1738 ebræum); edge: no comma before acc.+inf., colon as it explains eādem
    **Apply:** `Gen.39.17` la: `eādem,` → `eādem:`
    **Apply:** `Gen.39.17` la: `ebræum` → `Hebræum`

600. **39:19** (para) the master's response begins (NRSVue breaks here)
    **Apply:** `Gen.39.19` la: `\v 19` → `\p \v 19`

601. **39:21** (para,punct) ¶ in 1738 (prison phase); colon before -que → ;
    **Apply:** `Gen.39.21` la: `\v 21` → `\p \v 21`
    **Apply:** `Gen.39.21` la: `adfuit:` → `adfuit;`

602. **40:5** (para,punct) ¶ in 1738 (the dreams); postquam-clause marked off both sides
    **Apply:** `Gen.40.5` la: `\v 5 Illī` → `\p \v 5 Illī,`

603. **41:26** (punct) colons → ; and . (neither leads to an explanation); edge: the last could stay a colon as summary
    **Apply:** `Gen.41.26` la: `sunt:` → `sunt;`
    **Apply:** `Gen.41.26` la: `volunt: ūnum` → `volunt. Ūnum`

604. **41:28** (punct) paren flag: no comma before a parenthesis; the short clause marked off by commas (edge: or keep the parentheses without the comma)
    **Apply:** `Gen.41.28` la: `(quemadmodum dīxī)` → `quemadmodum dīxī,`

605. **42:18** (punct) paren flag: no colon before the parenthesis; edge: or move the colon after it to lead into 42:19
    **Apply:** `Gen.42.18` la: `faciētis:` → `faciētis`

606. **42:29** (para) new place (home in Canaan); NRSVue paragraph; edge: no ¶ in 1738
    **Apply:** `Gen.42.29` la: `\v 29` → `\p \v 29`

607. **43:15** (para) 1738 ¶: the departure; edge: the present break at 43:16 (NRSVue) kept too
    **Apply:** `Gen.43.15` la: `\v 15` → `\p \v 15`

608. **44:7** (para) the brothers' direct reply to the steward; edge: his charge in 44:6 is reported speech
    **Apply:** `Gen.44.7` la: `\v 7` → `\p \v 7`

609. **45:6** (punct) neque … neque short members, no comma; verse-final colon → ; (consequence, v7 eamque ob rem) [edge: ; or .]
    **Apply:** `Gen.45.6` la: `fīet,` → `fīet`
    **Apply:** `Gen.45.6` la: `messis:` → `messis;`

610. **46:8** (para,punct) capital after v7's full stop; list of names a new section (NRSVue ¶) [edge: \p]; verse-final colon → comma before v9 relative quōrum [edge]
    **Apply:** `Gen.46.8` la: `\v 8 quōrum` → `\p \v 8 Quōrum`
    **Apply:** `Gen.46.8` la: `fīliī:` → `fīliī,`

611. **46:31** (para,punct,slip) ¶ in 1738 and change of speaker (Joseph after Israel); no comma before acc. and inf.; hominēs … addūxerint moved to v32 (= Hebrew/KJV 46:32) [edge: verse division]
    **Apply:** `Gen.46.31` la: `\v 31` → `\p \v 31`
    **Apply:** `Gen.46.31` la: `Pharaōnī,` → `Pharaōnī`
    **Apply:** `Gen.46.31` la: `mē, hominēs vidēlicet pāstōrēs et pecuāriōs, quī pecorum gregēs et armenta suāsque omnēs cōpiās addūxerint.` → `mē,`

612. **46:32** (slip) words of Hebrew v32 (the men are shepherds … brought their flocks) moved here from v31; present v32 = Hebrew v33 [edge: verse division]
    **Apply:** `Gen.46.32` la: `Quod sī vōs convocāverit Pharaō,` → `hominēs vidēlicet pāstōrēs`
    **Apply:** `Gen.46.32` la: `dē arte vestrā interrogāverit, dīcētis,` → `pecuāriōs, quī pecorum gregēs et armenta suāsque omnēs cōpiās addūxerint.`

613. **46:33** (slip,punct) = Hebrew v33 (when Pharaoh calls you and asks your occupation), moved from v32; no comma before the acc. and inf. that follows [edge: verse division]
    **Apply:** `Gen.46.33` la: `ā tenerīs semper fuisse pecuāriōs, tam vōs, quam patrēs vestrōs,` → `Quod sī vōs convocāverit Pharaō, et dē arte vestrā interrogāverit, dīcētis`

614. **46:34** (slip,punct) = Hebrew v34, joined from v33–34; no comma before comparative quam; colon before nam → ; [edge: verse division]
    **Apply:** `Gen.46.34` la: `34` → `34 ā tenerīs semper fuisse pecuāriōs, tam vōs quam patrēs vestrōs,`
    **Apply:** `Gen.46.34` la: `incolātis:` → `incolātis;`

615. **47:3** (punct) capital after v2's stop; no comma before acc. and inf.; verse-final colon → ; (v4 continues the reported answer) [edge: ; or .]
    **Apply:** `Gen.47.3` la: `quī` → `Quī`
    **Apply:** `Gen.47.3` la: `respondērunt,` → `respondērunt`
    **Apply:** `Gen.47.3` la: `fuisse:` → `fuisse;`

616. **47:11** (para) ¶ in 1738; Jacob has left Pharaoh, new action [edge: NRSVue no break]
    **Apply:** `Gen.47.11` la: `\v 11` → `\p \v 11`

617. **48:17** (para,punct) no comma before acc. and inf.; \m → \p: Joseph's action and speech (v18) after Israel's blessing, change of speaker [edge: NRSVue no break]
    **Apply:** `Gen.48.17` la: `\m \v 17` → `\p \v 17`
    **Apply:** `Gen.48.17` la: `animadvertit,` → `animadvertit`

618. **49:22** (punct) verse-final colon → . (49:23 opens with a connective relative that can begin a sentence)
    **Apply:** `Gen.49.22` la: `gradientibus:` → `gradientibus.`

619. **49:23** (punct) capital after 49:22's new stop (edge); comma off: quem is the object inside the cum clause (high)
    **Apply:** `Gen.49.23` la: `quem,` → `Quem`

620. **49:33** (para,punct) para (edge): 1738 ¶, the speech over and the death narrated, NRSVue runs on from 49:29; comma closes the ablative absolute (high)
    **Apply:** `Gen.49.33` la: `\v 33` → `\p \v 33`
    **Apply:** `Gen.49.33` la: `contractīs` → `contractīs,`

621. **50:3** (punct) colon before nam → ; (high); verse-final colon → . so 50:4 opens a sentence with the connective quibus (edge)
    **Apply:** `Gen.50.3` la: `sunt:` → `sunt;`
    **Apply:** `Gen.50.3` la: `dēflēvērunt:` → `dēflēvērunt.`

622. **50:4** (para,punct) para + capital (edge): the mourning over, a new time; NRSVue breaks here; no comma after ut before the nested sī clause (high)
    **Apply:** `Gen.50.4` la: `\v 4 quibus` → `\p \v 4 Quibus`
    **Apply:** `Gen.50.4` la: `ut,` → `ut`

623. **50:7** (punct) colon → ; before the connective relative cum quō (a new subject; ; rather than . to avoid a sentence-initial Cum)
    **Apply:** `Gen.50.7` la: `paternum:` → `paternum;`
