# Mark: the final audit's changes

Built by `python -m pipeline audit Mark --proposals` from the readers' verses (`data/review/audit/Mark/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:13** (form) form: a soft hyphen (U+00AD) inside quadrā­gintā removed; the word itself unchanged
    **Apply:** `Mark.1.13` la: `quadrā­gintā,` → `quadrāgintā,`

2. **2:7** (form) form: Qui → Quī (the adverb "how", as at 2:16, 2:18, 4:40; latin macron quī); comma before ut kept (2.4)
    **Apply:** `Mark.2.7` la: `“Qui` → `“Quī`

## Quotation marks

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **3:34** (quote) 2.6 the speech tag inquit stood inside the quotation; the quotation closed before it and reopened after
    **Apply:** `Mark.3.34` la: `māter,` → `māter,”`
    **Apply:** `Mark.3.34` la: `meīque` → `“meīque`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **1:5** (punct) 2.4 no comma before ac joining two subjects of one verb
    **Apply:** `Mark.1.5` la: `regiō,` → `regiō`

5. **1:7** (punct) 2.4 comma before the relative clause quī … solvam
    **Apply:** `Mark.1.7` la: `dignus` → `dignus,`

6. **1:9** (punct) 2.4 comma before the ut-clause
    **Apply:** `Mark.1.9` la: `autem` → `autem,`

7. **1:10** (punct) 2.4 comma before simul ac (note stays before it); no comma before et joining two accusative-and-infinitive objects of vīdit
    **Apply:** `Mark.1.10` la: `nōmine.\f*` → `nōmine.\f*,`
    **Apply:** `Mark.1.10` la: `findī,` → `findī`

8. **1:15** (punct) 2.4 no comma before the accusative and infinitive object of dīcēns, nor before et joining the two accusative-and-infinitive clauses
    **Apply:** `Mark.1.15` la: `dīcēns,` → `dīcēns`
    **Apply:** `Mark.1.15` la: `tempus,` → `tempus`

9. **1:16** (punct) 2.4 apposition ejus frātrem marked off
    **Apply:** `Mark.1.16` la: `Andrēam` → `Andrēam,`

10. **1:17** (punct) 2.4 comma before the ut-clause
    **Apply:** `Mark.1.17` la: `efficiam` → `efficiam,`

11. **1:19** (punct) 2.4 comma after the participle phrase; appositions Zebedæī fīlium and ejus frātrem marked off (the rule's own example)
    **Apply:** `Mark.1.19` la: `prōgressus` → `prōgressus,`
    **Apply:** `Mark.1.19` la: `Jācōbum` → `Jācōbum,`
    **Apply:** `Mark.1.19` la: `Jōhannem` → `Jōhannem,`

12. **1:20** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Mark.1.20` la: `illī` → `illī,`

13. **1:21** (punct) 2.4 participle with words of its own marked off
    **Apply:** `Mark.1.21` la: `ille` → `ille,`
    **Apply:** `Mark.1.21` la: `collēgium` → `collēgium,`

14. **1:29** (punct) 2.4 no comma between vēnērunt and its prepositional phrase cum Jācōbō et Jōhanne
    **Apply:** `Mark.1.29` la: `Andrēæ,` → `Andrēæ`

15. **1:31** (punct) 2.4 participle phrases (eam adgressus; prōtinus līberāta febre) and the three-word ablative absolute marked off
    **Apply:** `Mark.1.31` la: `ipse` → `ipse,`
    **Apply:** `Mark.1.31` la: `prehēnsā` → `prehēnsā,`
    **Apply:** `Mark.1.31` la: `eaque` → `eaque,`

16. **1:32** (punct) 2.4 no comma before ac joining two subjects of one verb
    **Apply:** `Mark.1.32` la: `adfectī,` → `adfectī`

17. **1:34** (punct) 2.4 no comma before the accusative and infinitive object of dīcere
    **Apply:** `Mark.1.34` la: `dæmonia,` → `dæmonia`

18. **1:41** (para,punct) 2.7 merged: the answer to the leper's plea, one exchange; the NRSVue runs 40–45 as one paragraph; 2.4 no comma between the subject (with its bare participle) and tetigit
    **Apply:** `Mark.1.41` la: `\p \v 41` → `\v 41`
    **Apply:** `Mark.1.41` la: `miseritus,` → `miseritus`

19. **1:44** (punct) 2.4 no comma after et (no syntactic ground); comma before the relative clause quæ præcēpit Mōsēs
    **Apply:** `Mark.1.44` la: `et,` → `et`
    **Apply:** `Mark.1.44` la: `pūrgātiōnem` → `pūrgātiōnem,`

20. **1:45** (punct) 2.4 no comma between the subject (bare participle) and cœpit, nor before et joining two infinitives of cœpit
    **Apply:** `Mark.1.45` la: `ēgressus,` → `ēgressus`
    **Apply:** `Mark.1.45` la: `prædicāre,` → `prædicāre`

21. **2:4** (punct) 2.4 the relative clauses ubi erat ille and in quō jacēbat sīderātus marked off
    **Apply:** `Mark.2.4` la: `tēctum` → `tēctum,`
    **Apply:** `Mark.2.4` la: `grabātum` → `grabātum,`

22. **2:9** (punct) 2.4 comma before et joining a third main clause with its own verb (ambulā), as before et tolle
    **Apply:** `Mark.2.9` la: `tuum` → `tuum,`

23. **2:12** (punct) 2.4 comma before the ut-clause completing adeō (pilot: a clause completing the word before; as 3:20 adeō, ut)
    **Apply:** `Mark.2.12` la: `adeō` → `adeō,`

24. **2:14** (punct) 2.4 apposition Alphæī fīlium marked off (as Zebedæī fīlium, 1:19)
    **Apply:** `Mark.2.14` la: `Lēvim` → `Lēvim,`

25. **2:15** (punct) 2.4 comma before the ut-clause (pilot: Accidit autem, ut); no comma before -que joining the two objects of cum; comma before the relative clause quī … fuerant
    **Apply:** `Mark.2.15` la: `autem` → `autem,`
    **Apply:** `Mark.2.15` la: `eō,` → `eō`
    **Apply:** `Mark.2.15` la: `multī quī` → `multī, quī`

26. **2:16** (punct) 2.4 comma before the ut-clause completing fieret (pilot: Accidit autem, ut)
    **Apply:** `Mark.2.16` la: `fieret` → `fieret,`

27. **2:18** (punct) 2.4 comma before the ut-clause completing fit (as 2:7)
    **Apply:** `Mark.2.18` la: `fit` → `fit,`

28. **2:19** (para,punct) 2.7 merged: the answer to 2:18 in one exchange; the NRSVue runs 18–20 as one paragraph; 2.4 comma closing the dum-clause before jejūnāre (1573 has it)
    **Apply:** `Mark.2.19` la: `\p \v 19` → `\v 19`
    **Apply:** `Mark.2.19` la: `adest` → `adest,`

29. **2:23** (punct) 2.4 comma before the ut-clause; participle with a word of its own (iter facientēs) marked off
    **Apply:** `Mark.2.23` la: `autem` → `autem,`
    **Apply:** `Mark.2.23` la: `discipulī` → `discipulī,`
    **Apply:** `Mark.2.23` la: `facientēs` → `facientēs,`

30. **3:5** (punct) 2.4 the participle phrase eōs īrātē circum intuitus marked off on both sides (opening comma after ille)
    **Apply:** `Mark.3.5` la: `ille eōs` → `ille, eōs`

31. **3:6** (punct) 2.4 no comma between the subject (with its bare participle) and its verb (as the pilot's 1:41, 1:45)
    **Apply:** `Mark.3.6` la: `ēgressī,` → `ēgressī`

32. **3:7** (punct) 2.4 no comma before et joining phrases that share one verb (ā Galilæā … et ā Jūdæā, the list running into 3:8)
    **Apply:** `Mark.3.7` la: `est,` → `est`
    **Apply:** `Mark.3.7` la: `Jūdæā,` → `Jūdæā`

33. **3:8** (punct) 2.4 no comma before et in the list of places sharing secūta est; comma before the indirect question quæ faceret
    **Apply:** `Mark.3.8` la: `Hierosolymīs,` → `Hierosolymīs`
    **Apply:** `Mark.3.8` la: `Idūmæā,` → `Idūmæā`
    **Apply:** `Mark.3.8` la: `audīssent` → `audīssent,`

34. **3:9** (punct) 2.4 no comma before the prepositional phrase propter turbam, which modifies esset
    **Apply:** `Mark.3.9` la: `nāvicula,` → `nāvicula`

35. **3:10** (punct) 2.3 semicolon between two main clauses, the second a consequence (itaque); a comma alone cannot join them (1573 a colon)
    **Apply:** `Mark.3.10` la: `sānāverat,` → `sānāverat;`

36. **3:15** (punct) 2.4 no comma before et joining two gerunds of one noun (potestātem)
    **Apply:** `Mark.3.15` la: `morbōs,` → `morbōs`

37. **3:17** (punct) 2.4 appositions Zebedæī fīlium and Jācōbī frātrem marked off (the rule's own example)
    **Apply:** `Mark.3.17` la: `Jācōbum` → `Jācōbum,`
    **Apply:** `Mark.3.17` la: `Jōhannem` → `Jōhannem,`

38. **3:18** (punct) 2.4 no comma before et joining the objects of one verb (Latin's polysyndeton takes none); the apposition Alphæī fīlium marked off
    **Apply:** `Mark.3.18` la: `Andrēam,` → `Andrēam`
    **Apply:** `Mark.3.18` la: `Philippum,` → `Philippum`
    **Apply:** `Mark.3.18` la: `Bartholomæum,` → `Bartholomæum`
    **Apply:** `Mark.3.18` la: `Matthæum,` → `Matthæum`
    **Apply:** `Mark.3.18` la: `Thōmam,` → `Thōmam`
    **Apply:** `Mark.3.18` la: `Jācōbum` → `Jācōbum,`
    **Apply:** `Mark.3.18` la: `Thaddæum,` → `Thaddæum`

39. **3:19** (punct) 2.4 comma before the relative clause ā quō prōditus est
    **Apply:** `Mark.3.19` la: `eum` → `eum,`

40. **3:21** (punct) 2.4 no comma before the accusative and infinitive object of dīcēbant
    **Apply:** `Mark.3.21` la: `enim,` → `enim`

41. **3:22** (punct) 2.4 no comma before et joining the two infinitives of one accusative and infinitive (as the pilot's 1:15)
    **Apply:** `Mark.3.22` la: `Beelzebūlem,` → `Beelzebūlem`

42. **3:28** (punct) 2.4 no comma between scītōte and its accusative and infinitive object; the relative clause quæcumque … dīxerint stays marked off
    **Apply:** `Mark.3.28` la: `scītōte,` → `scītōte`

43. **3:30** (punct) 2.4 no comma before the accusative and infinitive object of dīcēbant
    **Apply:** `Mark.3.30` la: `dīcēbant,` → `dīcēbant`

44. **3:32** (punct) 2.4 no comma before the accusative and infinitive object of dīxissent, nor before et joining its two subjects; comma before the relative clause quī eum quærerent
    **Apply:** `Mark.3.32` la: `dīxissent,` → `dīxissent`
    **Apply:** `Mark.3.32` la: `mātrem,` → `mātrem`
    **Apply:** `Mark.3.32` la: `frātrēs` → `frātrēs,`

45. **3:33** (punct) 2.4 no comma before -que joining two subjects of one verb
    **Apply:** `Mark.3.33` la: `māter,` → `māter`

46. **3:35** (punct) 2.4 no comma before et joining the three predicates of one verb (polysyndeton, as 3:18)
    **Apply:** `Mark.3.35` la: `frāter,` → `frāter`
    **Apply:** `Mark.3.35` la: `soror,` → `soror`

47. **4:1** (punct) 2.4 participle with words of its own (nāvem ingressus) closed by a comma, as the rules' own 2:26 ut Deī domum ingressus …, comēderit
    **Apply:** `Mark.4.1` la: `ingressus` → `ingressus,`

48. **4:3** (punct) 2.1 no exclamation mark after a command (1573 Audite.)
    **Apply:** `Mark.4.3` la: `“Audīte!` → `“Audīte.`

49. **4:10** (punct) 2.4 no commas around the prepositional phrase cum duodecim, which goes with suī
    **Apply:** `Mark.4.10` la: `suī,` → `suī`
    **Apply:** `Mark.4.10` la: `duodecim,` → `duodecim`

50. **4:11** (punct) 2.2 semicolon for two clauses joined by a contrast (at; 1573 a colon), as the rule's volēbat; sed
    **Apply:** `Mark.4.11` la: `nōsse. At` → `nōsse; at`

51. **4:15** (punct) 2.4 the relative clauses ubi seritur sermō and quī … marked off (as 4:16 iī sunt, quī cum)
    **Apply:** `Mark.4.15` la: `autem` → `autem,`
    **Apply:** `Mark.4.15` la: `sunt` → `sunt,`

52. **4:17** (punct) 2.4 no comma before aut joining two nouns of one ablative absolute
    **Apply:** `Mark.4.17` la: `calamitāte,` → `calamitāte`

53. **4:18** (punct) 2.4 comma before the relative clause (as 4:16)
    **Apply:** `Mark.4.18` la: `sunt` → `sunt,`

54. **4:19** (punct) 2.4 no comma before et and -que joining the three subjects of one verb
    **Apply:** `Mark.4.19` la: `cūræ,` → `cūræ`
    **Apply:** `Mark.4.19` la: `fallācia,` → `fallācia`

55. **4:20** (punct) 2.4 comma before the relative clause; no comma between the object sermōnem and its verbs, nor between et audiunt et admittunt (one object); the comma before et frūctum ferunt (own object) kept
    **Apply:** `Mark.4.20` la: `sunt` → `sunt,`
    **Apply:** `Mark.4.20` la: `sermōnem,` → `sermōnem`

56. **4:21** (punct) 2.4 no comma before aut joining two phrases of one verb
    **Apply:** `Mark.4.21` la: `pōnātur,` → `pōnātur`

57. **4:22** (punct) 2.4 comma before the relative clause quod nōn sit patefaciendum (as its twin quod nōn palam futūrum sit)
    **Apply:** `Mark.4.22` la: `occultum` → `occultum,`

58. **4:24** (punct) 2.4 comma before the indirect question quid audiātis
    **Apply:** `Mark.4.24` la: `“Vidēte` → `“Vidēte,`

59. **4:25** (punct) 2.3 semicolon between the two contrasting sentences (a comma alone joined them)
    **Apply:** `Mark.4.25` la: `dabitur,` → `dabitur;`

60. **4:28** (punct) 2.4 no comma between the subject and its verb (sponte suā is not an ablative absolute)
    **Apply:** `Mark.4.28` la: `terra,` → `terra`

61. **4:30** (punct) 2.5 lowercase aut after ?: an alternative within the same question (the rule's Job 6:5 example; 1573 aut)
    **Apply:** `Mark.4.30` la: `Aut` → `aut`

62. **4:38** (punct) 2.2 no colon after et: the speech's verb is inquiunt, inside it (as the pilot's 1:44 et before a quotation)
    **Apply:** `Mark.4.38` la: `et:` → `et`

63. **4:39** (para,punct) 2.7 merged: the same scene; the NRSVue runs 35–41 as one paragraph; 2.4 no comma between the subject (bare participle) and the verb; 2.1 no exclamation marks after the commands (1573 Tace, obmutesce.)
    **Apply:** `Mark.4.39` la: `\p \v 39` → `\v 39`
    **Apply:** `Mark.4.39` la: `expergēfactus,` → `expergēfactus`
    **Apply:** `Mark.4.39` la: `“Tacē! Obmūtēsce!”` → `“Tacē, obmūtēsce.”`

64. **4:40** (para,punct) 2.7 merged: the same scene; the NRSVue runs 35–41 as one paragraph; 2.4 comma before the ut-clause completing fit (as 2:7, 2:18)
    **Apply:** `Mark.4.40` la: `\p \v 40` → `\v 40`
    **Apply:** `Mark.4.40` la: `fit` → `fit,`

65. **4:41** (para,punct) 2.7 merged: the same scene; the NRSVue runs 35–41 as one paragraph; 2.4 participle phrase marked off (the rule's own example)
    **Apply:** `Mark.4.41` la: `\p \v 41` → `\v 41`
    **Apply:** `Mark.4.41` la: `vērō` → `vērō,`

66. **5:2** (punct) simul ac clause marked off both sides
    **Apply:** `Mark.5.2` la: `eīque` → `eīque,`

67. **5:8** (para,punct) one exchange (enim explains v7): \p off; vocative marked off
    **Apply:** `Mark.5.8` la: `\p \v 8` → `\v 8`
    **Apply:** `Mark.5.8` la: `“Exī` → `“Exī,`
    **Apply:** `Mark.5.8` la: `spīritus` → `spīritus,`

68. **5:9** (para,punct) indirect question marked off; answer in a running exchange: mid-verse \p off
    **Apply:** `Mark.5.9` la: `interrogābat` → `interrogābat,`
    **Apply:** `Mark.5.9` la: `\p Cui` → `Cui`

69. **5:14** (punct) no comma in et … et; indirect question marked off
    **Apply:** `Mark.5.14` la: `urbe,` → `urbe`
    **Apply:** `Mark.5.14` la: `videndum` → `videndum,`

70. **5:18** (punct) relative clause marked off both sides
    **Apply:** `Mark.5.18` la: `rogābat` → `rogābat,`

71. **5:19** (punct) indirect question opened; participle phrase marked off both sides
    **Apply:** `Mark.5.19` la: `nūntiātō` → `nūntiātō,`
    **Apply:** `Mark.5.19` la: `miseritus` → `miseritus,`

72. **5:21** (punct) verse-final colon → . (v22 begins a sentence)
    **Apply:** `Mark.5.21` la: `multitūdō:` → `multitūdō.`

73. **5:22** (punct) capital after 5:21's new stop
    **Apply:** `Mark.5.22` la: `cumque` → `Cumque`

74. **5:23** (punct) no comma before acc. + inf.; ut clause opened
    **Apply:** `Mark.5.23` la: `dīcēns,` → `dīcēns`
    **Apply:** `Mark.5.23` la: `impōneret` → `impōneret,`

75. **5:26** (punct) the sentence's main verb is vēnit (v27): . → , (mulier has no verb otherwise)
    **Apply:** `Mark.5.26` la: `vēnerat.` → `vēnerat,`

76. **5:27** (punct) lower case, the sentence runs on from v25
    **Apply:** `Mark.5.27` la: `Cum` → `cum`

77. **5:30** (punct) participle phrases marked off
    **Apply:** `Mark.5.30` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.5.30` la: `turbā` → `turbā,`

78. **5:31** (para,punct) answer in a running exchange: \p off; indirect question opened
    **Apply:** `Mark.5.31` la: `\p \v 31` → `\v 31`
    **Apply:** `Mark.5.31` la: `quæris` → `quæris,`

79. **5:33** (punct) indirect question marked off
    **Apply:** `Mark.5.33` la: `sciēns` → `sciēns,`

80. **5:35** (punct) statement and direct question: comma → . (Greek ·)
    **Apply:** `Mark.5.35` la: `est, quid` → `est. Quid`

81. **5:37** (punct) no commas in et … et list; detached apposition
    **Apply:** `Mark.5.37` la: `Petrum,` → `Petrum`
    **Apply:** `Mark.5.37` la: `Jācōbum,` → `Jācōbum`
    **Apply:** `Mark.5.37` la: `Jōhannem` → `Jōhannem,`

82. **5:38** (punct) no comma before et/-que joining objects of one verb
    **Apply:** `Mark.5.38` la: `tumultum,` → `tumultum`
    **Apply:** `Mark.5.38` la: `plōrantēs,` → `plōrantēs`

83. **6:2** (punct) capital after ? (et is no alternative); relative clause marked off
    **Apply:** `Mark.6.2` la: `hæc? et quæ est quæ` → `hæc? Et quæ est, quæ`
    **Apply:** `Mark.6.2` la: `est sapientia,` → `est, sapientia,`

84. **6:3** (punct) no commas in et … et list; ? after the first direct question (Greek two questions)
    **Apply:** `Mark.6.3` la: `Jācōbī,` → `Jācōbī`
    **Apply:** `Mark.6.3` la: `Jōsis,` → `Jōsis`
    **Apply:** `Mark.6.3` la: `Jūdæ,` → `Jūdæ`
    **Apply:** `Mark.6.3` la: `frāter, et` → `frāter? Et`

85. **6:4** (punct) no comma before acc. + inf.; none before et joining phrases
    **Apply:** `Mark.6.4` la: `iīs,` → `iīs`
    **Apply:** `Mark.6.4` la: `patriā,` → `patriā`
    **Apply:** `Mark.6.4` la: `cōnsanguineōs,` → `cōnsanguineōs`

86. **6:5** (punct) ablative absolute closed
    **Apply:** `Mark.6.5` la: `manibus` → `manibus,`

87. **6:8** (punct) nē clause opened
    **Apply:** `Mark.6.8` la: `Præcēpitque` → `Præcēpitque,`

88. **6:11** (punct) no comma before acc. + inf. or comparative quam
    **Apply:** `Mark.6.11` la: `cōnfirmō,` → `cōnfirmō`
    **Apply:** `Mark.6.11` la: `jūdiciī,` → `jūdiciī`

89. **6:14** (punct) cum clause closed after the parenthesis; no comma before acc. + inf.
    **Apply:** `Mark.6.14` la: `nōmen) dīcēbat,` → `nōmen), dīcēbat`

90. **6:18** (punct) no comma before acc. + inf.
    **Apply:** `Mark.6.18` la: `Hērōdī,` → `Hērōdī`

91. **6:21** (punct) verse-final colon → . (v22 begins a sentence)
    **Apply:** `Mark.6.21` la: `dabat:` → `dabat.`

92. **6:25** (punct) ut clause opened; no comma between verb and object
    **Apply:** `Mark.6.25` la: `“Volō` → `“Volō,`
    **Apply:** `Mark.6.25` la: `catīnō,` → `catīnō`

93. **6:26** (punct) verse-final colon → . (v27 begins a sentence)
    **Apply:** `Mark.6.26` la: `dēnegāre:` → `dēnegāre.`

94. **6:28** (punct) colon → ; (new action, no explanation)
    **Apply:** `Mark.6.28` la: `trādidit:` → `trādidit;`

95. **6:30** (punct) relative clauses marked off both sides
    **Apply:** `Mark.6.30` la: `omnia` → `omnia,`

96. **6:32** (punct) verse-final colon → . (v33 begins a sentence)
    **Apply:** `Mark.6.32` la: `seorsum:` → `seorsum.`

97. **6:36** (punct) colon → ; (reason, not an explanation led up to)
    **Apply:** `Mark.6.36` la: `comparent:` → `comparent;`

98. **6:38** (punct) no comma before et joining objects
    **Apply:** `Mark.6.38` la: `quīnque,` → `quīnque`

99. **6:41** (punct) ablative absolute marked off; no comma before et inside it
    **Apply:** `Mark.6.41` la: `ille` → `ille,`
    **Apply:** `Mark.6.41` la: `pānibus,` → `pānibus`

100. **6:43** (punct) verse-final colon → . (v44 begins a sentence)
    **Apply:** `Mark.6.43` la: `piscibus:` → `piscibus.`

101. **6:48** (punct) colon before a dependent clause → ,
    **Apply:** `Mark.6.48` la: `vexārī:` → `vexārī,`

102. **6:49** (punct) participle phrases marked off; verse-final colon → . (no speech follows; v50 begins a sentence)
    **Apply:** `Mark.6.49` la: `illī` → `illī,`
    **Apply:** `Mark.6.49` la: `cōnspicātī,` → `cōnspicātī`
    **Apply:** `Mark.6.49` la: `exclāmāre:` → `exclāmāre.`

103. **6:51** (punct) colon → ;
    **Apply:** `Mark.6.51` la: `posuit:` → `posuit;`

104. **6:53** (punct) verse-final colon → . (v54 begins a sentence)
    **Apply:** `Mark.6.53` la: `Gennezarethānum:` → `Gennezarethānum.`

105. **6:55** (punct) verse-final colon → . (v56 begins a sentence)
    **Apply:** `Mark.6.55` la: `audiēbant:` → `audiēbant.`

106. **6:56** (punct) colon → ;; relative clause closed
    **Apply:** `Mark.6.56` la: `tangerent:` → `tangerent;`
    **Apply:** `Mark.6.56` la: `tangēbant` → `tangēbant,`

107. **7:1** (punct) no comma before et joining subjects; verse-final colon → . (v2 begins a sentence)
    **Apply:** `Mark.7.1` la: `Pharisæī,` → `Pharisæī`
    **Apply:** `Mark.7.1` la: `vēnerant:` → `vēnerant.`

108. **7:3** (punct) no comma before -que joining subjects
    **Apply:** `Mark.7.3` la: `Pharisæī,` → `Pharisæī`

109. **7:5** (punct) no comma before et joining subjects
    **Apply:** `Mark.7.5` la: `Pharisæī,` → `Pharisæī`

110. **7:8** (punct) colon → ;
    **Apply:** `Mark.7.8` la: `lōtiōnēs:` → `lōtiōnēs;`

111. **7:15** (punct) colon → ; (contrast); relative clause opened
    **Apply:** `Mark.7.15` la: `inquināre:` → `inquināre;`
    **Apply:** `Mark.7.15` la: `sunt` → `sunt,`

112. **7:24** (punct) colon → ; (contrast)
    **Apply:** `Mark.7.24` la: `quemquam:` → `quemquam;`

113. **7:27** (punct) no comma before et joining infinitives of one verb
    **Apply:** `Mark.7.27` la: `pānem,` → `pānem`

114. **7:31** (punct) no comma before -que; participle phrase closed
    **Apply:** `Mark.7.31` la: `Tyriīs,` → `Tyriīs`
    **Apply:** `Mark.7.31` la: `fīnibus` → `fīnibus,`

115. **7:33** (punct) ablative absolute marked off; verse end , → . (v34 begins Et with a capital)
    **Apply:** `Mark.7.33` la: `ille` → `ille,`
    **Apply:** `Mark.7.33` la: `tetigit,` → `tetigit.`

116. **7:35** (punct) no comma between illīus and its noun phrase
    **Apply:** `Mark.7.35` la: `illīus,` → `illīus`

117. **8:1** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.8.1` la: `Jēsūs` → `Jēsūs,`

118. **8:6** (punct) colon → ; (new action, not speech or explanation)
    **Apply:** `Mark.8.6` la: `discumbere:` → `discumbere;`

119. **8:7** (punct) ablative absolute marked off both sides (as 8:6 āctīs grātiīs)
    **Apply:** `Mark.8.7` la: `ille` → `ille,`

120. **8:9** (punct) verse-final colon → . (10 begins a sentence)
    **Apply:** `Mark.8.9` la: `mīlia:` → `mīlia.`

121. **8:12** (punct) no comma before acc. + inf.
    **Apply:** `Mark.8.12` la: `habētōte,` → `habētōte`

122. **8:15** (punct) ut-clause marked off
    **Apply:** `Mark.8.15` la: `vidērent` → `vidērent,`

123. **8:16** (punct) no comma before acc. + inf.
    **Apply:** `Mark.8.16` la: `dīcēbant,` → `dīcēbant`

124. **8:18** (punct) capitals after ? (not an alternative)
    **Apply:** `Mark.8.18` la: `et` → `Et`
    **Apply:** `Mark.8.18` la: `neque` → `Neque`

125. **8:20** (punct) capital after ?
    **Apply:** `Mark.8.20` la: `quot` → `Quot`

126. **8:23** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.8.23` la: `ille` → `ille,`

127. **8:25** (punct) ut-clause completing effēcit marked off
    **Apply:** `Mark.8.25` la: `effēcitque` → `effēcitque,`

128. **8:26** (form punct) nē-clause marked off; decision 52: the TR's μηδὲ εἴπῃς τινὶ ἐν τῇ κώμῃ, absent from SBLGNT (NRSVue footnote), bracketed
    **Apply:** `Mark.8.26` la: `vetāns` → `vetāns,`
    **Apply:** `Mark.8.26` la: `ingrederētur,` → `ingrederētur[,`
    **Apply:** `Mark.8.26` la: `dīceret.` → `dīceret].`

129. **8:30** (punct) verse-final colon → . (31 begins a paragraph and sentence)
    **Apply:** `Mark.8.30` la: `indicārent:` → `indicārent.`

130. **8:33** (punct) vocative marked off
    **Apply:** `Mark.8.33` la: `mē` → `mē,`

131. **8:35** (punct) colon → ; (contrast)
    **Apply:** `Mark.8.35` la: `perdet:` → `perdet;`

132. **9:1** (punct) relative clause marked off both sides
    **Apply:** `Mark.9.1` la: `eōrum` → `eōrum,`

133. **9:3** (punct) no comma before comparative quam; verse-final colon → . (4 begins a sentence)
    **Apply:** `Mark.9.3` la: `alba,` → `alba`
    **Apply:** `Mark.9.3` la: `possit:` → `possit.`

134. **9:5** (punct) colon → ; (consequence, itaque)
    **Apply:** `Mark.9.5` la: `esse:` → `esse;`

135. **9:10** (punct) indirect question marked off; no comma between esset and its subject infinitive
    **Apply:** `Mark.9.10` la: `quærentēs` → `quærentēs,`
    **Apply:** `Mark.9.10` la: `esset,` → `esset`

136. **9:11** (punct) relative marked off; no comma before acc. + inf.
    **Apply:** `Mark.9.11` la: `eō` → `eō,`
    **Apply:** `Mark.9.11` la: `scrībæ,` → `scrībæ`

137. **9:14** (punct) verse-final colon → . (15 begins a sentence)
    **Apply:** `Mark.9.14` la: `scrībās:` → `scrībās.`

138. **9:15** (punct) simul ac clause marked off both sides
    **Apply:** `Mark.9.15` la: `vulgō` → `vulgō,`
    **Apply:** `Mark.9.15` la: `vīdērunt` → `vīdērunt,`

139. **9:17** (punct) verse-final colon → . (18 Quī … begins a sentence)
    **Apply:** `Mark.9.17` la: `spīritum:` → `spīritum.`

140. **9:18** (punct) ubi-clause marked off both sides
    **Apply:** `Mark.9.18` la: `Quī` → `Quī,`

141. **9:19** (punct) capital after ?
    **Apply:** `Mark.9.19` la: `erō? quousque tandem` → `erō? Quousque tandem`

142. **9:20** (punct) simul ac clause marked off both sides
    **Apply:** `Mark.9.20` la: `et` → `et,`

143. **9:22** (punct) no comma in an et … et pair
    **Apply:** `Mark.9.22` la: `jēcit,` → `jēcit`

144. **9:31** (punct) no comma before acc. + inf.
    **Apply:** `Mark.9.31` la: `dīcēbat,` → `dīcēbat`

145. **9:33** (punct) colon → . (new action); indirect question marked off
    **Apply:** `Mark.9.33` la: `Capharnaum: atque` → `Capharnaum. Atque`
    **Apply:** `Mark.9.33` la: `iīs` → `iīs,`

146. **9:34** (punct) cum-clause closed by a comma after the parenthesis
    **Apply:** `Mark.9.34` la: `maximus)` → `maximus),`

147. **9:37** (punct) colon → ; ; relative marked off
    **Apply:** `Mark.9.37` la: `accipit:` → `accipit;`
    **Apply:** `Mark.9.37` la: `eum` → `eum,`

148. **9:39** (punct) relative marked off (est, quī)
    **Apply:** `Mark.9.39` la: `est` → `est,`

149. **9:41** (punct) no comma before acc. + inf.
    **Apply:** `Mark.9.41` la: `scītōte,` → `scītōte`

150. **9:42** (punct) no comma before acc. + inf.
    **Apply:** `Mark.9.42` la: `eī,` → `eī`

151. **9:43** (punct) no comma before comparative quam
    **Apply:** `Mark.9.43` la: `ingredī,` → `ingredī`

152. **9:47** (punct) colon → ; ; no colon/comma before comparative quam
    **Apply:** `Mark.9.47` la: `eum:` → `eum;`
    **Apply:** `Mark.9.47` la: `ingredī:` → `ingredī`

153. **9:50** (punct) colon → ; (contrast, sed)
    **Apply:** `Mark.9.50` la: `sāl:` → `sāl;`

154. **10:1** (punct) colon → ;
    **Apply:** `Mark.10.1` la: `agrum:` → `agrum;`

155. **10:13** (punct) colon → ; ; relative marked off; verse-final colon → . (14 begins a sentence)
    **Apply:** `Mark.10.13` la: `tangeret:` → `tangeret;`
    **Apply:** `Mark.10.13` la: `eōs ā` → `eōs, ā`
    **Apply:** `Mark.10.13` la: `objūrgābant:` → `objūrgābant.`

156. **10:17** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.10.17` la: `eum flexīs` → `eum, flexīs`

157. **10:19** (punct) colons inside a list → commas (list without conjunctions)
    **Apply:** `Mark.10.19` la: `adulterātō:` → `adulterātō,`
    **Apply:** `Mark.10.19` la: `occīditō:` → `occīditō,`
    **Apply:** `Mark.10.19` la: `fūrātor:` → `fūrātor,`
    **Apply:** `Mark.10.19` la: `dīcitō:` → `dīcitō,`
    **Apply:** `Mark.10.19` la: `fraudātō:` → `fraudātō,`

158. **10:22** (punct) colon before a dependent clause (quippe quī) → ,
    **Apply:** `Mark.10.22` la: `dolēns:` → `dolēns,`

159. **10:23** (punct) exclamation (ō quam), ? → !
    **Apply:** `Mark.10.23` la: `ingredientur?”` → `ingredientur!”`

160. **10:24** (punct) exclamation (quam = how), ? → !; no comma before the subject infinitive
    **Apply:** `Mark.10.24` la: `est,` → `est`
    **Apply:** `Mark.10.24` la: `ingredī?` → `ingredī!`

161. **10:25** (punct) no comma before comparative quam
    **Apply:** `Mark.10.25` la: `trājicī,` → `trājicī`

162. **10:30** (punct) no commas in an et … et list
    **Apply:** `Mark.10.30` la: `domōs,` → `domōs`
    **Apply:** `Mark.10.30` la: `frātrēs,` → `frātrēs`
    **Apply:** `Mark.10.30` la: `sorōrēs,` → `sorōrēs`
    **Apply:** `Mark.10.30` la: `mātrēs,` → `mātrēs`
    **Apply:** `Mark.10.30` la: `līberōs,` → `līberōs`

163. **10:32** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.10.32` la: `Jēsūs adsūmptīs` → `Jēsūs, adsūmptīs`

164. **10:35** (punct) ut-clause and the relative inside it marked off
    **Apply:** `Mark.10.35` la: `velimus ut` → `velimus, ut,`

165. **10:36** (punct) ut-clause marked off
    **Apply:** `Mark.10.36` la: `vultis` → `vultis,`

166. **10:40** (punct) no comma before -que joining words
    **Apply:** `Mark.10.40` la: `dextrā,` → `dextrā`

167. **10:42** (punct) ablative absolute marked off; no comma between the acc. subject and its infinitive
    **Apply:** `Mark.10.42` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.10.42` la: `iīs` → `iīs,`
    **Apply:** `Mark.10.42` la: `quōsque,` → `quōsque`

168. **10:43** (punct) colon → ; before sed; verse-final colon → . (44 begins a sentence)
    **Apply:** `Mark.10.43` la: `fīet:` → `fīet;`
    **Apply:** `Mark.10.43` la: `famulus:` → `famulus.`

169. **10:46** (punct) colon → . (new action)
    **Apply:** `Mark.10.46` la: `Hierichūntem: eōque` → `Hierichūntem. Eōque`

170. **10:50** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.10.50` la: `ille` → `ille,`
    **Apply:** `Mark.10.50` la: `suā` → `suā,`

171. **11:1** (punct) no comma before et joining words sharing a verb
    **Apply:** `Mark.11.1` la: `Bēthphage,` → `Bēthphage`

172. **11:2** (punct) relative clause marked off; colon → ;
    **Apply:** `Mark.11.2` la: `vīcum` → `vīcum,`
    **Apply:** `Mark.11.2` la: `īnsēdit:` → `īnsēdit;`

173. **11:3** (punct) colon → ; (consequence)
    **Apply:** `Mark.11.3` la: `egēre:` → `egēre;`

174. **11:5** (punct) relative clause marked off
    **Apply:** `Mark.11.5` la: `quīdam` → `quīdam,`

175. **11:6** (punct) quemadmodum clause marked off; verse-final colon → . (11:7 begins a sentence)
    **Apply:** `Mark.11.6` la: `dīxērunt` → `dīxērunt,`
    **Apply:** `Mark.11.6` la: `Jēsūs:` → `Jēsūs.`

176. **11:8** (punct) colon → ; (contrast); verse-final colon → . (11:9 begins a sentence)
    **Apply:** `Mark.11.8` la: `īnsternēbant:` → `īnsternēbant;`
    **Apply:** `Mark.11.8` la: `sternere:` → `sternere.`

177. **11:9** (punct) colon inside the acclamation → . (11:10 begins with a capital)
    **Apply:** `Mark.11.9` la: `Dominī:\qt*` → `Dominī.\qt*`

178. **11:11** (punct) no comma before et sharing the verb; colon → ;
    **Apply:** `Mark.11.11` la: `Dominus,` → `Dominus`
    **Apply:** `Mark.11.11` la: `templum:` → `templum;`

179. **11:12** (punct) ablative absolute marked off
    **Apply:** `Mark.11.12` la: `Postrīdiē` → `Postrīdiē,`
    **Apply:** `Mark.11.12` la: `ēgressīs` → `ēgressīs,`

180. **11:13** (punct) participle phrase marked off; colon → ;
    **Apply:** `Mark.11.13` la: `cōnspicātus` → `cōnspicātus,`
    **Apply:** `Mark.11.13` la: `folia:` → `folia;`

181. **11:17** (punct) capital after ? (new statement)
    **Apply:** `Mark.11.17` la: `et` → `Et`

182. **11:18** (punct) colon before a dependent quippe cujus clause → ,
    **Apply:** `Mark.11.18` la: `eum:` → `eum,`

183. **11:20** (punct) verse-final colon → . (11:21 begins a sentence)
    **Apply:** `Mark.11.20` la: `fīcum:` → `fīcum.`

184. **11:22** (punct) colon → . (11:23 begins a sentence)
    **Apply:** `Mark.11.22` la: `Deō:` → `Deō.`

185. **11:25** (punct) colon before a dependent ut clause → ,
    **Apply:** `Mark.11.25` la: `expostulētis:` → `expostulētis,`

186. **11:28** (punct) capital after ? (et, not an alternative an/aut)
    **Apply:** `Mark.11.28` la: `et` → `Et`

187. **11:29** (punct) indirect question marked off
    **Apply:** `Mark.11.29` la: `vōbīs` → `vōbīs,`

188. **11:30** (punct) no comma before an; capital after ?
    **Apply:** `Mark.11.30` la: `erat,` → `erat`
    **Apply:** `Mark.11.30` la: `respondēte` → `Respondēte`

189. **11:32** (punct) colon → ;
    **Apply:** `Mark.11.32` la: `populum:` → `populum;`

190. **11:33** (punct) no comma before accusative and infinitive
    **Apply:** `Mark.11.33` la: `respondērunt,` → `respondērunt`

191. **12:7** (punct) two sentences joined by a comma → ;
    **Apply:** `Mark.12.7` la: `hērēs,` → `hērēs;`

192. **12:12** (punct) colon before sed → ;
    **Apply:** `Mark.12.12` la: `intellegerent:` → `intellegerent;`

193. **12:14** (punct) no comma before a coordinated infinitive; none before an
    **Apply:** `Mark.12.14` la: `tē,` → `tē`
    **Apply:** `Mark.12.14` la: `pendere,` → `pendere`

194. **12:17** (punct) no comma before et sharing the verb
    **Apply:** `Mark.12.17` la: `Cæsarī,` → `Cæsarī`

195. **12:19** (punct) no comma between subject and object
    **Apply:** `Mark.12.19` la: `frāter,` → `frāter`

196. **12:20** (punct) ablative absolute marked off
    **Apply:** `Mark.12.20` la: `prīmus` → `prīmus,`
    **Apply:** `Mark.12.20` la: `uxōre` → `uxōre,`

197. **12:21** (punct) ablative absolute marked off
    **Apply:** `Mark.12.21` la: `secundus` → `secundus,`
    **Apply:** `Mark.12.21` la: `ductā` → `ductā,`

198. **12:24** (punct) no comma before neque sharing the verb
    **Apply:** `Mark.12.24` la: `intellegitis,` → `intellegitis`

199. **12:29** (punct) vocative marked off; colon → . (12:30 begins with a capital)
    **Apply:** `Mark.12.29` la: `‘Audī` → `‘Audī,`
    **Apply:** `Mark.12.29` la: `est:\qt*` → `est.\qt*`

200. **12:32** (punct) vocative marked off; verse-final colon → . (12:33 Quem begins a sentence)
    **Apply:** `Mark.12.32` la: `“Rēctē` → `“Rēctē,`
    **Apply:** `Mark.12.32` la: `nūllus:` → `nūllus.`

201. **12:34** (punct) participle phrase marked off
    **Apply:** `Mark.12.34` la: `Jēsūs` → `Jēsūs,`

202. **12:35** (punct) participle phrase marked off; fit, ut / fore, ut (as 12:6); no comma before the infinitive
    **Apply:** `Mark.12.35` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.12.35` la: `fit` → `fit,`
    **Apply:** `Mark.12.35` la: `scrībæ, fore` → `scrībæ fore,`

203. **12:36** (punct) dōnec clause marked off
    **Apply:** `Mark.12.36` la: `dextram\qt*` → `dextram,\qt*`

204. **12:37** (punct) fit, ut marked off
    **Apply:** `Mark.12.37` la: `fit` → `fit,`

205. **12:38** (punct) relative clause marked off; no comma before et (objects of amant, 12:39)
    **Apply:** `Mark.12.38` la: `scrībīs` → `scrībīs,`
    **Apply:** `Mark.12.38` la: `salūtātiōnēs,` → `salūtātiōnēs`

206. **12:39** (punct) et … et list without commas; verse-final colon → . (12:40 Quī begins a sentence)
    **Apply:** `Mark.12.39` la: `sessiōnēs,` → `sessiōnēs`
    **Apply:** `Mark.12.39` la: `loca:` → `loca.`

207. **12:44** (punct) relative clause marked off; colon → ; before at
    **Apply:** `Mark.12.44` la: `eō` → `eō,`
    **Apply:** `Mark.12.44` la: `contulērunt:` → `contulērunt;`

208. **13:1** (punct) indirect exclamation marked off; no comma before et
    **Apply:** `Mark.13.1` la: `vidē` → `vidē,`
    **Apply:** `Mark.13.1` la: `lapidēs,` → `lapidēs`

209. **13:2** (punct) capital after ?
    **Apply:** `Mark.13.2` la: `ita` → `Ita`

210. **13:4** (punct) indirect question marked off
    **Apply:** `Mark.13.4` la: `nōbīs` → `nōbīs,`

211. **13:5** (punct) participle phrase and nē clause marked off
    **Apply:** `Mark.13.5` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.13.5` la: `“Vidēte` → `“Vidēte,`

212. **13:6** (punct) colon before a participle phrase → ,
    **Apply:** `Mark.13.6` la: `nōmine:` → `nōmine,`

213. **13:7** (punct) no comma before -que sharing the verb; colon → ;
    **Apply:** `Mark.13.7` la: `bella,` → `bella`
    **Apply:** `Mark.13.7` la: `turbārī:` → `turbārī;`

214. **13:9** (punct) colons → ;; no comma before et/-que sharing the verb
    **Apply:** `Mark.13.9` la: `ipsīs:` → `ipsīs;`
    **Apply:** `Mark.13.9` la: `cōnsessūs,` → `cōnsessūs`
    **Apply:** `Mark.13.9` la: `collēgia:` → `collēgia;`
    **Apply:** `Mark.13.9` la: `magistrātūs,` → `magistrātūs`

215. **13:10** (punct) verse-final colon → . (13:11 begins a sentence)
    **Apply:** `Mark.13.10` la: `pūblicārī:` → `pūblicārī.`

216. **13:13** (punct) colon → ; before sed
    **Apply:** `Mark.13.13` la: `meum:` → `meum;`

217. **13:15** (punct) verse-final colon → . (13:16 begins a sentence)
    **Apply:** `Mark.13.15` la: `ædibus:` → `ædibus.`

218. **13:20** (punct) colon → ; before sed
    **Apply:** `Mark.13.20` la: `ēvāderet:` → `ēvāderet;`

219. **13:21** (punct) no comma before accusative and infinitive
    **Apply:** `Mark.13.21` la: `dīxerit,` → `dīxerit`

220. **13:22** (punct) no comma before -que sharing the verb
    **Apply:** `Mark.13.22` la: `Chrīstī,` → `Chrīstī`

221. **13:23** (punct) colon → ;
    **Apply:** `Mark.13.23` la: `prōspicite:` → `prōspicite;`

222. **13:27** (punct) ablative absolute closed by a comma (none after the conjunction)
    **Apply:** `Mark.13.27` la: `nūntiīs` → `nūntiīs,`

223. **13:28** (punct) no capital after an explanatory colon
    **Apply:** `Mark.13.28` la: `Cum` → `cum`

224. **13:29** (punct) cum clause marked off
    **Apply:** `Mark.13.29` la: `vōs` → `vōs,`

225. **13:32** (punct) no comma before et sharing the verb, none between object and verb
    **Apply:** `Mark.13.32` la: `illam,` → `illam`
    **Apply:** `Mark.13.32` la: `hōram,` → `hōram`

226. **13:34** (punct) no comma before et sharing the verb; ut clause marked off
    **Apply:** `Mark.13.34` la: `potestātem,` → `potestātem`
    **Apply:** `Mark.13.34` la: `jānitōrī` → `jānitōrī,`

227. **13:37** (punct) what the clause leads up to: comma → colon
    **Apply:** `Mark.13.37` la: `dīcō, vigilāte.”` → `dīcō: vigilāte.”`

228. **14:1** (punct) verse-final colon → . (v2 Sed begins a sentence)
    **Apply:** `Mark.14.1` la: `interficere:` → `interficere.`

229. **14:4** (punct) relative clause marked off both sides
    **Apply:** `Mark.14.4` la: `quīdam` → `quīdam,`

230. **14:6** (punct) colon → ; ; capital after ?
    **Apply:** `Mark.14.6` la: `eam:` → `eam;`
    **Apply:** `Mark.14.6` la: `bonō` → `Bonō`

231. **14:7** (punct) quandōcumque clause marked off; colon → ; before at
    **Apply:** `Mark.14.7` la: `quibus` → `quibus,`
    **Apply:** `Mark.14.7` la: `possītis:` → `possītis;`

232. **14:12** (punct) ut-clause completing vīs marked off
    **Apply:** `Mark.14.12` la: `vīs` → `vīs,`

233. **14:13** (punct) colons inside speech (no speech/explanation/list) → ;
    **Apply:** `Mark.14.13` la: `urbem:` → `urbem;`
    **Apply:** `Mark.14.13` la: `portāns:` → `portāns;`

234. **14:14** (punct) indirect question marked off
    **Apply:** `Mark.14.14` la: `magister` → `magister,`

235. **14:15** (punct) comma between main clauses → ;
    **Apply:** `Mark.14.15` la: `parātum,` → `parātum;`

236. **14:21** (punct) quemadmodum and per quem clauses marked off; no comma before infinitive
    **Apply:** `Mark.14.21` la: `abit` → `abit,`
    **Apply:** `Mark.14.21` la: `illī per` → `illī, per`
    **Apply:** `Mark.14.21` la: `illī, numquam` → `illī numquam`

237. **14:23** (punct) colon → , (new subject joined by -que); verse-final colon → . (v24 Atque begins a sentence)
    **Apply:** `Mark.14.23` la: `iīs:` → `iīs,`
    **Apply:** `Mark.14.23` la: `omnēs:` → `omnēs.`

238. **14:27** (punct) colon before subordinate sīquidem → ,
    **Apply:** `Mark.14.27` la: `dēserētis:` → `dēserētis,`

239. **14:30** (punct) fore, ut (as 14:18)
    **Apply:** `Mark.14.30` la: `“fore` → `“fore,`

240. **14:32** (punct) ubi-clause marked off both sides
    **Apply:** `Mark.14.32` la: `Deinde` → `Deinde,`

241. **14:33** (punct) no commas in an et … et list
    **Apply:** `Mark.14.33` la: `Petrō,` → `Petrō`
    **Apply:** `Mark.14.33` la: `Jācōbō,` → `Jācōbō`

242. **14:35** (punct) sī-clause marked off; verse-final colon → . (v36 Et begins a sentence)
    **Apply:** `Mark.14.35` la: `ut` → `ut,`
    **Apply:** `Mark.14.35` la: `dēclīnāret:` → `dēclīnāret.`

243. **14:36** (punct) colon → ;
    **Apply:** `Mark.14.36` la: `potes:` → `potes;`

244. **14:37** (punct) vocative comma; capital after ?
    **Apply:** `Mark.14.37` la: `“Simōn` → `“Simōn,`
    **Apply:** `Mark.14.37` la: `nōn` → `Nōn`

245. **14:39** (punct) verse-final colon → . (v40 Ac begins a sentence)
    **Apply:** `Mark.14.39` la: `dīxit:` → `dīxit.`

246. **14:40** (punct) indirect question marked off
    **Apply:** `Mark.14.40` la: `nescīrent` → `nescīrent,`

247. **14:43** (punct) no comma before ac joining words
    **Apply:** `Mark.14.43` la: `scrībīs,` → `scrībīs`

248. **14:44** (punct) colon → ;
    **Apply:** `Mark.14.44` la: `est:` → `est;`

249. **14:47** (punct) relative clause marked off
    **Apply:** `Mark.14.47` la: `eōrum` → `eōrum,`

250. **14:49** (punct) colon before sed → ;
    **Apply:** `Mark.14.49` la: `cēpistis:` → `cēpistis;`

251. **14:53** (punct) no comma before et joining words
    **Apply:** `Mark.14.53` la: `pontificēs,` → `pontificēs`

252. **14:58** (punct) no comma before accusative and infinitive
    **Apply:** `Mark.14.58` la: `dīcentem,` → `dīcentem`

253. **14:60** (punct) capital after ?
    **Apply:** `Mark.14.60` la: `quid` → `Quid`

254. **14:61** (punct) detached apposition
    **Apply:** `Mark.14.61` la: `Chrīstus` → `Chrīstus,`

255. **14:64** (punct) colon → ; ; verse-final colon → . (v65 Cœpēruntque begins a sentence)
    **Apply:** `Mark.14.64` la: `vōcem:` → `vōcem;`
    **Apply:** `Mark.14.64` la: `damnārunt:` → `damnārunt.`

256. **14:68** (punct) indirect question marked off
    **Apply:** `Mark.14.68` la: `intellegō` → `intellegō,`

257. **14:69** (punct) relative clause marked off
    **Apply:** `Mark.14.69` la: `iīs` → `iīs,`

258. **14:70** (punct) relative clause marked off; colon before nam → ;
    **Apply:** `Mark.14.70` la: `rūrsum quī aderant` → `rūrsum, quī aderant,`
    **Apply:** `Mark.14.70` la: `es:` → `es;`

259. **14:71** (punct) no comma before et joining infinitives or before acc.+inf.; verse-final colon → . (v72 Et begins a sentence)
    **Apply:** `Mark.14.71` la: `dētestārī,` → `dētestārī`
    **Apply:** `Mark.14.71` la: `jūrāre,` → `jūrāre`
    **Apply:** `Mark.14.71` la: `dīcerent:` → `dīcerent.`

260. **14:72** (punct) participle phrase, fore, ut and priusquam clause marked off
    **Apply:** `Mark.14.72` la: `Petrus` → `Petrus,`
    **Apply:** `Mark.14.72` la: `fore ut` → `fore, ut,`

261. **15:1** (punct) no comma before et/-que joining words, none between subject and verb
    **Apply:** `Mark.15.1` la: `senātōribus,` → `senātōribus`
    **Apply:** `Mark.15.1` la: `scrībīs,` → `scrībīs`
    **Apply:** `Mark.15.1` la: `cōnsessus,` → `cōnsessus`

262. **15:4** (punct) capital after ?; indirect question marked off
    **Apply:** `Mark.15.4` la: `vidē` → `Vidē,`

263. **15:9** (punct) ut-clause completing vultis marked off
    **Apply:** `Mark.15.9` la: `“Vultis` → `“Vultis,`

264. **15:10** (punct) no comma before accusative and infinitive
    **Apply:** `Mark.15.10` la: `enim,` → `enim`

265. **15:15** (punct) participle phrase marked off
    **Apply:** `Mark.15.15` la: `Pīlātus` → `Pīlātus,`

266. **15:18** (punct) vocative
    **Apply:** `Mark.15.18` la: `“Salvē` → `“Salvē,`

267. **15:20** (punct) postquam clause marked off; colon → ; ; verse-final colon → . (v21 Et begins a sentence)
    **Apply:** `Mark.15.20` la: `Deinde` → `Deinde,`
    **Apply:** `Mark.15.20` la: `induunt:` → `induunt;`
    **Apply:** `Mark.15.20` la: `ēdūcunt:` → `ēdūcunt.`

268. **15:22** (punct) verse-final colon → . (v23 Et begins a sentence)
    **Apply:** `Mark.15.22` la: `significat:` → `significat.`

269. **15:25** (punct) cum-clause marked off
    **Apply:** `Mark.15.25` la: `tertia` → `tertia,`

270. **15:29** (punct) relative clause marked off
    **Apply:** `Mark.15.29` la: `“Vah` → `“Vah,`

271. **15:31** (punct) participle phrase marked off; contrast between main clauses → ;
    **Apply:** `Mark.15.31` la: `pontificēs` → `pontificēs,`
    **Apply:** `Mark.15.31` la: `servāvit,` → `servāvit;`

272. **15:32** (punct) detached apposition; relative clause marked off
    **Apply:** `Mark.15.32` la: `ille` → `ille,`
    **Apply:** `Mark.15.32` la: `Item` → `Item,`

273. **15:34** (punct) doubled vocative (flag): comma as in Mī Deus, mī Deus
    **Apply:** `Mark.15.34` la: `“Eloi` → `“Eloi,`

274. **15:35** (punct) relative clause marked off
    **Apply:** `Mark.15.35` la: `eōrum` → `eōrum,`

275. **15:37** (punct) ablative absolute marked off both sides
    **Apply:** `Mark.15.37` la: `vōce` → `vōce,`

276. **15:41** (punct) dum-clause marked off; no comma before -que joining infinitives; colon → ;
    **Apply:** `Mark.15.41` la: `etiam` → `etiam,`
    **Apply:** `Mark.15.41` la: `sequī,` → `sequī`
    **Apply:** `Mark.15.41` la: `cōnsuēverant:` → `cōnsuēverant;`

277. **15:43** (punct) detached apposition; colon → ;
    **Apply:** `Mark.15.43` la: `Ārimāthæā` → `Ārimāthæā,`
    **Apply:** `Mark.15.43` la: `exspectābat:` → `exspectābat;`

278. **15:46** (punct) ablative absolute marked off; colon → ;
    **Apply:** `Mark.15.46` la: `ille` → `ille,`
    **Apply:** `Mark.15.46` la: `linteō eum` → `linteō, eum`
    **Apply:** `Mark.15.46` la: `erat:` → `erat;`

279. **15:47** (punct) no comma before et joining words
    **Apply:** `Mark.15.47` la: `Magdalēnā,` → `Magdalēnā`

280. **16:1** (punct) no commas in an et … et list
    **Apply:** `Mark.16.1` la: `Magdalēna,` → `Magdalēna`
    **Apply:** `Mark.16.1` la: `māter,` → `māter`

281. **16:4** (punct) verse-final colon → . (v5 Ac begins a sentence)
    **Apply:** `Mark.16.4` la: `permagnum:` → `permagnum.`

282. **16:6** (punct) colons → ; ; ubi-clause marked off
    **Apply:** `Mark.16.6` la: `fīxum:` → `fīxum;`
    **Apply:** `Mark.16.6` la: `hīc:` → `hīc;`
    **Apply:** `Mark.16.6` la: `locus` → `locus,`

283. **16:7** (punct) no comma before et joining words or before acc.+inf.; colon → ;
    **Apply:** `Mark.16.7` la: `discipulīs,` → `discipulīs`
    **Apply:** `Mark.16.7` la: `Petrō,` → `Petrō`
    **Apply:** `Mark.16.7` la: `Galilæam:` → `Galilæam;`

284. **16:8** (punct) participle phrase marked off; no comma before atque joining words; colon → ;
    **Apply:** `Mark.16.8` la: `illæ` → `illæ,`
    **Apply:** `Mark.16.8` la: `correptæ,` → `correptæ`
    **Apply:** `Mark.16.8` la: `attonitæ:` → `attonitæ;`

285. **16:9** (punct) verse-final colon → . (v10 Id quod begins a sentence)
    **Apply:** `Mark.16.9` la: `dæmonia:` → `dæmonia.`

286. **16:11** (punct) participle phrase marked off; no comma before et joining infinitives
    **Apply:** `Mark.16.11` la: `illī` → `illī,`
    **Apply:** `Mark.16.11` la: `vīvere,` → `vīvere`

287. **16:13** (punct) colon before sed → ;
    **Apply:** `Mark.16.13` la: `iērunt:` → `iērunt;`

288. **16:14** (punct) verse-final colon → . (v15 Iīsque begins a sentence)
    **Apply:** `Mark.16.14` la: `crēdidissent:` → `crēdidissent.`

289. **16:15** (punct) verse-final colon → . (v16 begins a sentence)
    **Apply:** `Mark.16.15` la: `creātūræ:` → `creātūræ.`

290. **16:16** (punct) colon (contrast) → ;
    **Apply:** `Mark.16.16` la: `servābitur:` → `servābitur;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

291. **1:25** (para) 2.7 merged: Jesus' answer within one exchange (dialogue in one paragraph); the NRSVue runs 21–28 as one paragraph
    **Apply:** `Mark.1.25` la: `\p \v 25` → `\v 25`

292. **1:26** (para) 2.7 merged: the same scene goes on (the spirit obeys); the NRSVue runs 21–28 as one paragraph; 26 runs into 27 by a comma
    **Apply:** `Mark.1.26` la: `\p \v 26` → `\v 26`

293. **1:38** (para) 2.7 merged: Jesus' answer to 1:37 in one exchange; the NRSVue runs 35–39 as one paragraph
    **Apply:** `Mark.1.38` la: `\p \v 38` → `\v 38`

294. **1:43** (para) 2.7 merged: the same episode; the NRSVue runs 40–45 as one paragraph
    **Apply:** `Mark.1.43` la: `\p \v 43` → `\v 43`

295. **2:6** (para) 2.7 merged: the same scene (the scribes' thoughts on 2:5); the NRSVue runs 1–12 as one paragraph
    **Apply:** `Mark.2.6` la: `\p \v 6` → `\v 6`

296. **2:8** (para) 2.7 merged: Jesus answers the scribes' thoughts in the same scene; the NRSVue runs 1–12 as one paragraph
    **Apply:** `Mark.2.8` la: `\p \v 8` → `\v 8`

297. **2:17** (para) 2.7 merged: Jesus' answer to 2:16 in one exchange; the NRSVue runs 15–17 as one paragraph
    **Apply:** `Mark.2.17` la: `\p \v 17` → `\v 17`

298. **2:25** (para) 2.7 merged: the answer to 2:24 in one exchange; the NRSVue runs 23–28 as one paragraph
    **Apply:** `Mark.2.25` la: `\p \v 25` → `\v 25`

299. **3:23** (para) 2.7 merged: Jesus' answer to the charge of 3:22, one exchange; the NRSVue runs 20–27 as one paragraph
    **Apply:** `Mark.3.23` la: `\p \v 23` → `\v 23`

300. **7:17** (para) new scene (indoors, away from the crowd); NRSVue breaks
    **Apply:** `Mark.7.17` la: `\v 17` → `\p \v 17`

301. **9:2** (para) new scene and time (six days later); NRSVue breaks here
    **Apply:** `Mark.9.2` la: `\v 2` → `\p \v 2`

302. **10:10** (para) new place (in the house); NRSVue breaks here
    **Apply:** `Mark.10.10` la: `\v 10` → `\p \v 10`

## Edge cases, for Nathan

**Decision:** accept 323 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

303. **1:1** (note) R (edge): SBLGNT lacks υἱοῦ θεοῦ (TR has it); the NRSVue now leaves "Son of God" out of its text and gives it in a footnote as an addition; bracketed as decision 52 brackets phrases the critical text omits (NA28 keeps it in brackets, so the four-edition test of mark-notes.md is not met)
    **Apply:** `Mark.1.1` la: `Deī Fīliī,` → `[Deī Fīliī],`

304. **1:24** (punct) edge: 2.1 exclamation after an interjection that opens a sentence (Heu!), 2.5 capital after it; high: 2.4 comma before the indirect question quis sīs
    **Apply:** `Mark.1.24` la: `“Heu, quid` → `“Heu! Quid`
    **Apply:** `Mark.1.24` la: `tē` → `tē,`

305. **5:11** (para,punct) edge: \p off (same exchange, v12 the demons ask again; NRSVue none); relative clause marked off
    **Apply:** `Mark.5.11` la: `\p \v 11` → `\v 11`
    **Apply:** `Mark.5.11` la: `ingēns` → `ingēns,`

306. **5:32** (para) edge: \p off, same exchange 30–34 (NRSVue none)
    **Apply:** `Mark.5.32` la: `\p \v 32` → `\v 32`

307. **5:36** (para) edge: \p off, Jesus answers the report (NRSVue none)
    **Apply:** `Mark.5.36` la: `\p \v 36` → `\v 36`

308. **5:40** (para,punct) edge: mid-verse \p off, same scene (NRSVue none); ubi clause opened
    **Apply:** `Mark.5.40` la: `\p Ipse,` → `Ipse,`
    **Apply:** `Mark.5.40` la: `eō` → `eō,`

309. **5:42** (punct) edge: unde begins a new clause after the parenthesis; ; added
    **Apply:** `Mark.5.42` la: `duodecim)` → `duodecim);`

310. **6:6** (para,punct) edge: \p moved to 6b where the Latin turns (NRSVue there); verse-final colon → .
    **Apply:** `Mark.6.6` la: `īnfīdentiam.` → `īnfīdentiam. \p`
    **Apply:** `Mark.6.6` la: `docēns:` → `docēns.`

311. **6:7** (para,punct) edge: \p moved to 6b; verse-final colon → . (v8 begins a sentence)
    **Apply:** `Mark.6.7` la: `\p \v 7` → `\v 7`
    **Apply:** `Mark.6.7` la: `dedit:` → `dedit.`

312. **6:17** (para,punct) edge: \p where the story turns back to John's arrest (NRSVue there); detached apposition marked off
    **Apply:** `Mark.6.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Mark.6.17` la: `Hērōdiadem` → `Hērōdiadem,`

313. **6:19** (punct) colon → ; (contrast); edge: verse end . → , since v20 is a proptereā quod clause with no main verb
    **Apply:** `Mark.6.19` la: `volēbat:` → `volēbat;`
    **Apply:** `Mark.6.19` la: `poterat.` → `poterat,`

314. **6:20** (punct,note) edge: lower case, continues v19; no comma before atque joining two adjectives; R note (TR ἐποίει: Herod obeyed John in many things, older text: much perplexed)
    **Apply:** `Mark.6.20` la: `Proptereā` → `proptereā`
    **Apply:** `Mark.6.20` la: `jūstum,` → `jūstum`
    **Apply:** `Mark.6.20` la: `auscultābat,` → `auscultābat\f + \fr 6:20 \ft Cōdicēs antīquiōrēs habent πολλὰ ἠπόρει, ‘multum hæsitābat’.\f*,`

315. **6:47** (para) edge: \p at the new time (evening), NRSVue there
    **Apply:** `Mark.6.47` la: `\v 47` → `\p \v 47`

316. **6:54** (punct) edge: comma off the bare participle appulsī; ablative absolute marked off
    **Apply:** `Mark.6.54` la: `appulsī,` → `appulsī`
    **Apply:** `Mark.6.54` la: `incolæ` → `incolæ,`

317. **7:4** (punct) edge: colon before the list; no commas in et … et list
    **Apply:** `Mark.7.4` la: `accēpērunt,` → `accēpērunt:`
    **Apply:** `Mark.7.4` la: `lōtiōnēs,` → `lōtiōnēs`
    **Apply:** `Mark.7.4` la: `urceōrum,` → `urceōrum`
    **Apply:** `Mark.7.4` la: `ærāmentōrum,` → `ærāmentōrum`

318. **7:9** (para) edge: a new speech (inquit; Greek Καὶ ἔλεγεν), NRSVue breaks here
    **Apply:** `Mark.7.9` la: `\v 9` → `\p \v 9`

319. **7:18** (punct) no comma before acc. + inf.; relative clause marked off; edge: ? → , since the question runs on through v19's utpote cum clause
    **Apply:** `Mark.7.18` la: `intellegitis, nihil` → `intellegitis nihil,`
    **Apply:** `Mark.7.18` la: `coinquināre?` → `coinquināre,`

320. **7:19** (punct,note) edge: lower case and ? (the question of v18 ends here); R note: TR καθαρίζον (the body purges the food), older text Jesus declares all foods clean, a point of teaching
    **Apply:** `Mark.7.19` la: `Utpote` → `utpote`
    **Apply:** `Mark.7.19` la: `cibōs.”` → `cibōs\f + \fr 7:19 \ft Cōdicēs antīquiōrēs habent καθαρίζων, ‘pūrōs dēclārāns’ (Jēsūs).\f*?”`

321. **8:11** (punct) comma off the participle phrase, not between subject and verb (edge: comma moved)
    **Apply:** `Mark.8.11` la: `profectī Pharisæī,` → `profectī, Pharisæī`

322. **8:17** (punct) ablative absolute marked off, no comma subject–verb; capital after ? (Adhūc); edge: "Quid cōgitātis? vōs nōn habēre pānēs?" joined as one question (acc. + inf. cannot stand alone; Greek one question)
    **Apply:** `Mark.8.17` la: `cognitō Jēsūs,` → `cognitō, Jēsūs`
    **Apply:** `Mark.8.17` la: `cōgitātis?` → `cōgitātis`
    **Apply:** `Mark.8.17` la: `adhūc` → `Adhūc`

323. **8:31** (punct) no comma before the acc. + inf. (high); edge: commas out of the et … et list of agents
    **Apply:** `Mark.8.31` la: `cœpit,` → `cœpit`
    **Apply:** `Mark.8.31` la: `senātōribus,` → `senātōribus`
    **Apply:** `Mark.8.31` la: `pontificibus,` → `pontificibus`

324. **9:9** (para) new place (coming down the mountain) and new talk; NRSVue breaks here; edge: no break at present
    **Apply:** `Mark.9.9` la: `\v 9` → `\p \v 9`

325. **9:21** (para punct) paragraph break out: one exchange (14–29), NRSVue none (edge); cum-clause marked off
    **Apply:** `Mark.9.21` la: `\p \v 21` → `\v 21`
    **Apply:** `Mark.9.21` la: `esset` → `esset,`

326. **9:24** (form) decision 52: μετὰ δακρύων (NRSVue footnote) and Κύριε are the TR's alone, bracketed; edge: whether these short phrases warrant brackets
    **Apply:** `Mark.9.24` la: `pater,` → `pater[,`
    **Apply:** `Mark.9.24` la: `lacrimīs:` → `lacrimīs]:`
    **Apply:** `Mark.9.24` la: `“Domine,` → `“[Domine,]`

327. **9:38** (para form punct) new speech, new topic, not an answer; NRSVue breaks (edge); decision 52: ὃς οὐκ ἀκολουθεῖ ἡμῖν TR only (NRSVue footnote), bracketed; colon → ; (consequence)
    **Apply:** `Mark.9.38` la: `\v 38` → `\p \v 38`
    **Apply:** `Mark.9.38` la: `dæmonia,` → `dæmonia[,`
    **Apply:** `Mark.9.38` la: `nōs:` → `nōs];`

328. **9:45** (punct form) colon → ; ; no comma before comparative quam; edge: εἰς τὸ πῦρ τὸ ἄσβεστον TR only, bracketed (decision 52)
    **Apply:** `Mark.9.45` la: `eum:` → `eum;`
    **Apply:** `Mark.9.45` la: `ingredī,` → `ingredī`
    **Apply:** `Mark.9.45` la: `conjicī,` → `conjicī[,`
    **Apply:** `Mark.9.45` la: `inexstīnctum,` → `inexstīnctum],`

329. **10:14** (punct) no comma between subject and verb (edge: removes Castellio's comma after Jēsūs)
    **Apply:** `Mark.10.14` la: `Jēsūs,` → `Jēsūs`

330. **10:21** (punct) participle phrase marked off; colon → ; ; edge: relative quidquid habēs marked off
    **Apply:** `Mark.10.21` la: `Jēsūs` → `Jēsūs,`
    **Apply:** `Mark.10.21` la: `vēnditum` → `vēnditum,`
    **Apply:** `Mark.10.21` la: `thēsaurum:` → `thēsaurum;`

331. **10:27** (punct) participle phrase marked off, no comma between subject and verb (edge: comma moved)
    **Apply:** `Mark.10.27` la: `eōs Jēsūs,` → `eōs, Jēsūs`

332. **10:29** (punct form) no comma before aut joining objects of one verb; edge: ἢ γυναῖκα TR only, bracketed (decision 52)
    **Apply:** `Mark.10.29` la: `domum,` → `domum`
    **Apply:** `Mark.10.29` la: `frātrēs,` → `frātrēs`
    **Apply:** `Mark.10.29` la: `sorōrēs,` → `sorōrēs`
    **Apply:** `Mark.10.29` la: `patrem,` → `patrem`
    **Apply:** `Mark.10.29` la: `mātrem,` → `mātrem [aut uxōrem]`
    **Apply:** `Mark.10.29` la: `uxōrem, aut līberōs,` → `līberōs`

333. **10:38** (punct) indirect question marked off; edge: the two infinitives on one Potestis joined as one question (lower-case et after ? otherwise needs a capital)
    **Apply:** `Mark.10.38` la: `“Nescītis` → `“Nescītis,`
    **Apply:** `Mark.10.38` la: `sum?` → `sum,`

334. **10:41** (para) the ten's anger turns the scene to a new teaching; NRSVue breaks here; edge: no break at present
    **Apply:** `Mark.10.41` la: `\v 41` → `\p \v 41`

335. **11:4** (punct) participle phrases marked off as one, comma before et dropped
    **Apply:** `Mark.11.4` la: `illī profectī,` → `illī, profectī`
    **Apply:** `Mark.11.4` la: `nactī` → `nactī,`

336. **11:10** (form,punct) TR alone adds ἐν ὀνόματι Κυρίου: bracketed (decision 52); colon → . before the new acclamation
    **Apply:** `Mark.11.10` la: `in nōmine Dominī` → `[in nōmine Dominī]`
    **Apply:** `Mark.11.10` la: `Dāvīdis:` → `Dāvīdis.`

337. **11:23** (punct) Hoc … cōnfirmō leads up to what follows: comma → colon; verse-final colon → . (11:24 begins a sentence)
    **Apply:** `Mark.11.23` la: `cōnfirmō,` → `cōnfirmō:`
    **Apply:** `Mark.11.23` la: `dīxerit:` → `dīxerit.`

338. **12:15** (punct) no comma before an (high); new sentence after the tag inquit iīs (edge)
    **Apply:** `Mark.12.15` la: `Pendāmus,` → `Pendāmus`
    **Apply:** `Mark.12.15` la: `iīs, “adferte` → `iīs. “Adferte`

339. **12:23** (punct) ? before the dependent cum clause → , (one question)
    **Apply:** `Mark.12.23` la: `uxor?` → `uxor,`

340. **12:26** (punct) no commas in an et … et list (high); quotation inside the question: ? moved after it, colon before it (edge)
    **Apply:** `Mark.12.26` la: `Deus?` → `Deus:`
    **Apply:** `Mark.12.26` la: `Abrāhāmī,` → `Abrāhāmī`
    **Apply:** `Mark.12.26` la: `Isaacī,` → `Isaacī`
    **Apply:** `Mark.12.26` la: `Jācōbī.’\qt*` → `Jācōbī’?\qt*`

341. **12:30** (form) TR alone has Αὕτη πρώτη ἐντολή: bracketed (decision 52)
    **Apply:** `Mark.12.30` la: `Hoc` → `[Hoc`
    **Apply:** `Mark.12.30` la: `præceptum.` → `præceptum.]`

342. **12:33** (punct) no comma before nec nōn joining the infinitives, none between the infinitive subject and plūs est
    **Apply:** `Mark.12.33` la: `amāre, nec` → `amāre nec`
    **Apply:** `Mark.12.33` la: `amāre, plūs` → `amāre plūs`

343. **13:3** (para,punct) new place and scene (Mount of Olives; NRSVue breaks): \p (edge); et … et list without commas (high)
    **Apply:** `Mark.13.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Mark.13.3` la: `Jācōbus,` → `Jācōbus`
    **Apply:** `Mark.13.3` la: `Jōhannēs,` → `Jōhannēs`

344. **13:8** (form,punct) TR alone has καὶ ταραχαί: bracketed (decision 52); no comma before et sharing the verb
    **Apply:** `Mark.13.8` la: `gentem,` → `gentem`
    **Apply:** `Mark.13.8` la: `locīs,` → `locīs`
    **Apply:** `Mark.13.8` la: `et turbæ.` → `[et turbæ].`

345. **13:11** (form,punct) TR alone has μηδὲ μελετᾶτε: bracketed (edge); relative clause marked off (high)
    **Apply:** `Mark.13.11` la: `aut præmeditārī` → `[aut præmeditārī]`
    **Apply:** `Mark.13.11` la: `eritis` → `eritis,`

346. **13:14** (punct) ubi clause and the relative in the parenthesis marked off
    **Apply:** `Mark.13.14` la: `vidēbitis` → `vidēbitis,`
    **Apply:** `Mark.13.14` la: `legit` → `legit,`

347. **13:17** (punct) no comma before et (high); hei exclaims like vae: . → ! (edge)
    **Apply:** `Mark.13.17` la: `ferentibus,` → `ferentibus`
    **Apply:** `Mark.13.17` la: `tempore.` → `tempore!`

348. **13:30** (punct) no comma before accusative and infinitive; Hoc leads up to it: colon (as 11:23)
    **Apply:** `Mark.13.30` la: `cōnfirmō,` → `cōnfirmō:`

349. **13:33** (form,punct) TR alone adds καὶ προσεύχεσθε (NRSVue footnote): bracketed (edge); ut clause and indirect question marked off; colon → ;; verse-final colon → . (13:34 begins a sentence)
    **Apply:** `Mark.13.33` la: `Vidēte` → `Vidēte,`
    **Apply:** `Mark.13.33` la: `vigilētis, et ōrētis:` → `vigilētis [et ōrētis];`
    **Apply:** `Mark.13.33` la: `enim` → `enim,`
    **Apply:** `Mark.13.33` la: `sit:` → `sit.`

350. **13:35** (punct) colon → ;; indirect question marked off; no comma before an; verse-final colon → , before the dependent nē clause of 13:36
    **Apply:** `Mark.13.35` la: `igitur:` → `igitur;`
    **Apply:** `Mark.13.35` la: `enim` → `enim,`
    **Apply:** `Mark.13.35` la: `sērō,` → `sērō`
    **Apply:** `Mark.13.35` la: `nocte,` → `nocte`
    **Apply:** `Mark.13.35` la: `galliciniō,` → `galliciniō`
    **Apply:** `Mark.13.35` la: `māne:` → `māne,`

351. **13:36** (punct) a dependent nē clause: lower case, continuing 13:35; sī clause marked off
    **Apply:** `Mark.13.36` la: `Nē` → `nē,`

352. **14:8** (punct) colon → ; (second clause not led up to by the first)
    **Apply:** `Mark.14.8` la: `fēcit:` → `fēcit;`

353. **14:16** (punct) no comma subject/verb; colon → , (two verbs one subject); relative clause marked off
    **Apply:** `Mark.14.16` la: `discipulī,` → `discipulī`
    **Apply:** `Mark.14.16` la: `urbem:` → `urbem,`
    **Apply:** `Mark.14.16` la: `nactī` → `nactī,`

354. **14:22** (punct,para) new scene (the bread), NRSVue breaks here; comma splice → ;
    **Apply:** `Mark.14.22` la: `\v 22` → `\p \v 22`
    **Apply:** `Mark.14.22` la: `comedite,` → `comedite;`

355. **14:41** (punct) comma splices between main clauses → ;
    **Apply:** `Mark.14.41` la: `est,` → `est;`
    **Apply:** `Mark.14.41` la: `hōra,` → `hōra;`

356. **14:65** (punct,quote) colon before the speech, ; after it (new subject)
    **Apply:** `Mark.14.65` la: `dīcere, “Dīvīnā”:` → `dīcere: “Dīvīnā”;`

357. **15:12** (para) one running exchange (Pilate and the crowd, 9–14); NRSVue no break
    **Apply:** `Mark.15.12` la: `\p \v 12` → `\v 12`

358. **15:40** (punct,para) the Latin turns to the women watching, NRSVue breaks; no commas in an et … et list
    **Apply:** `Mark.15.40` la: `\v 40` → `\p \v 40`
    **Apply:** `Mark.15.40` la: `Magdalēna,` → `Magdalēna`
    **Apply:** `Mark.15.40` la: `minōris,` → `minōris`
    **Apply:** `Mark.15.40` la: `māter,` → `māter`

359. **15:44** (punct) participle phrase and sī-clause marked off (many commas)
    **Apply:** `Mark.15.44` la: `Pīlātus mīrātus` → `Pīlātus, mīrātus,`

360. **16:17** (punct) relative clause marked off; colon before the list kept, its items separated by ; (list runs on into v18)
    **Apply:** `Mark.16.17` la: `eōs` → `eōs,`
    **Apply:** `Mark.16.17` la: `ējicient:` → `ējicient;`
    **Apply:** `Mark.16.17` la: `novīs:` → `novīs;`

361. **16:18** (punct) list items (from 17) separated by ; , so lower-case serpentēs
    **Apply:** `Mark.16.18` la: `Serpentēs tollent:` → `serpentēs tollent;`
    **Apply:** `Mark.16.18` la: `nocēbit:` → `nocēbit;`
