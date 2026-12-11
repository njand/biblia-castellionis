# The New Testament audit: the open edge cases (decision 11)

*2026-12-11.* The parts of the NT audit's edge cases that no ruling settled (`data/review/audit/edge-calls.tsv`, call
`open`): single calls on a paragraph at a scene or topic turn, a colon, a comma, a capital, a verse's final mark,
parentheses, a moved ? or !, and three notes (Matt 11:2's removed, Mark 6:20 and 7:19). The lines of these items that
stood as certain were applied earlier today (`nt-audit-edge-rulings.md`). Here are the rest, 531 items and 660 Apply
lines, as the readers proposed them. Claude sampled fourteen across the kinds and found each one right.

**Decision:** accept (Nathan, 2026-12-11, decision 11 on the NT audit: "Accept them", after seeing samples of each kind)

## `1cor-audit.md`, edge cases

1. **1:2** (item 194, lines 2) (punct) colon → ; (list items with own commas); verse-final colon → . (v3 greeting can stand as its own sentence; edge: salutation)
    **Apply:** `1Cor.1.2` la: `nostrō:` → `nostrō.`
2. **3:5** (item 195, lines 1, 2) (punct) edge: nisi ministrī answers inside the question (TR ἀλλ' ἢ): one question, not a stray lower case after ?
    **Apply:** `1Cor.3.5` la: `Apollōs?` → `Apollōs,`
    **Apply:** `1Cor.3.5` la: `Dominus.` → `Dominus?`
3. **3:7** (item 196, lines 1) (punct) edge: comma closing the relative clause quī auget
    **Apply:** `1Cor.3.7` la: `auget` → `auget,`
4. **3:15** (item 197, lines 1) (punct) edge: colon → ; (corrective quamquam with indicative, a main clause)
    **Apply:** `1Cor.3.15` la: `facit:` → `facit;`
5. **5:12** (item 201, lines 1, 2) (punct) flag: the cum clause belongs to the question; one ? at its end rather than a capitalized fragment
    **Apply:** `1Cor.5.12` la: `attinet?` → `attinet,`
    **Apply:** `1Cor.5.12` la: `jūdicandum.` → `jūdicandum?`
6. **6:19** (item 203, lines 2) (punct) flag: neque vōs esse vestrōs is the question's second accusative and infinitive; ? moved to 6:20 rather than a capitalized fragment; no comma before the accusative and infinitive
    **Apply:** `1Cor.6.19` la: `habētis?` → `habētis,`
7. **6:20** (item 204, lines 1) (punct) the question closes here (with 6:19); the command begins a new sentence
    **Apply:** `1Cor.6.20` la: `ēmptōs: honōrāte` → `ēmptōs? Honōrāte`
8. **8:1** (item 205, lines 1) (punct) edge: the fragment Dē iīs … deastrīs. joined to scīmus (ejus reī resumes it), . → ,; high: no comma before the accusative and infinitive
    **Apply:** `1Cor.8.1` la: `deastrīs. Scīmus,` → `deastrīs, scīmus`
9. **8:5** (item 206, lines 1, 2, 3) (punct) edge (paren flag): round brackets → commas round the ut clause; no comma in the et … et list; sentence runs on into 8:6
    **Apply:** `1Cor.8.5` la: `terrā (ut` → `terrā, ut`
    **Apply:** `1Cor.8.5` la: `diī, et` → `diī et`
    **Apply:** `1Cor.8.5` la: `dīcantur)` → `dīcantur,`
10. **8:7** (item 207, lines 1) (punct,para) edge: \p (the Latin turns from knowledge to the weak; NRSVue breaks here); high: participle phrase marked off both sides, colon → ;
    **Apply:** `1Cor.8.7` la: `\v 7` → `\p \v 7`
11. **9:13** (item 208, lines 2) (punct) edge: the second accusative and infinitive still hangs on nescītis (one question in the Greek), so ? → ; rather than a capital; high: no comma before the accusative and infinitive
    **Apply:** `1Cor.9.13` la: `vēscī?` → `vēscī;`
12. **10:31** (item 211, lines 1) (para) paragraph: ergō sums up the section; NRSVue breaks here (edge: no present break)
    **Apply:** `1Cor.10.31` la: `\v 31` → `\p \v 31`
13. **11:4** (item 212, lines 1) (punct) no comma before aut joining two participles; the participle phrase marked off (edge: restrictive, could stand unmarked)
    **Apply:** `1Cor.11.4` la: `vir` → `vir,`
14. **11:5** (item 213, lines 1) (punct) as 11:4; colon → ; before a nam reason (edge, as 10:5)
    **Apply:** `1Cor.11.5` la: `mulier` → `mulier,`
15. **11:23** (item 214, lines 1, 2, 3) (punct) parentheses → commas round the quemadmodum clause; no comma in et … et (edge: parentheses could stay)
    **Apply:** `1Cor.11.23` la: `Nam (quemadmodum` → `Nam, quemadmodum`
    **Apply:** `1Cor.11.23` la: `accēpī,` → `accēpī`
    **Apply:** `1Cor.11.23` la: `trādidī)` → `trādidī,`
16. **12:4** (item 215, lines 1) (para,punct) verse-final colon → .: 12:5 Et discrīmina begins a sentence (high); paragraph at sed: the gifts themselves after the 12:1–3 preface, NRSVue breaks here (edge)
    **Apply:** `1Cor.12.4` la: `\v 4` → `\p \v 4`
17. **12:12** (item 216, lines 2) (punct) cum clause marked off both sides; colon → comma before the correlative main clause sīc (edge: the colon could stand as leading up)
    **Apply:** `1Cor.12.12` la: `est:` → `est,`
18. **12:25** (item 217, lines 1) (punct) verse-final colon → comma: 12:26's subjunctives (condolēscerent, congrātulārentur) continue the purpose clause (edge: could be read as a new sentence)
    **Apply:** `1Cor.12.25` la: `gererent:` → `gererent,`
19. **12:26** (item 218, lines 1) (punct) lower case: continues the purpose clause of 12:25 (edge, with 12:25)
    **Apply:** `1Cor.12.26` la: `Ac` → `ac`
20. **13:11** (item 219, lines 1) (para, punct) colon → ; before sed; edge: \p removed, the child image continues the argument of 8–12 (NRSVue one paragraph 8–13)
    **Apply:** `1Cor.13.11` la: `\p \v 11` → `\v 11`
21. **14:25** (item 220, lines 2) (slip, punct) edge S: sit → fit (long ſ for f; idiom ita fit, ut; Greek καὶ οὕτως), check the 1573 page; colon → ; ; no comma before the acc. + inf. after cōnfitēns
    **Apply:** `1Cor.14.25` la: `sit,` → `fit,`
22. **15:36** (item 221, lines 1) (punct) edge: colon after the vocative Ō dēmēns → , (or !?); relative quod seris marked off; verse-final colon → . (v. 37 begins a sentence)
    **Apply:** `1Cor.15.36` la: `dēmēns: tū` → `dēmēns, tū,`
23. **15:58** (item 222, lines 1) (para) edge: \p for the closing exhortation (Proinde); NRSVue breaks here
    **Apply:** `1Cor.15.58` la: `\v 58` → `\p \v 58`
24. **16:15** (item 223, lines 1, 2) (punct) edge: the scītis-clause interrupts the exhortation, whose content is the ut-clause of 16:16: set in parentheses (as at 14:10) instead of the colon; verse-final colon → , (16:16 cannot begin a sentence)
    **Apply:** `1Cor.16.15` la: `frātrēs: scītis` → `frātrēs (scītis`
    **Apply:** `1Cor.16.15` la: `sānctīs:` → `sānctīs),`
25. **16:16** (item 224, lines 1) (punct) edge: Ut → ut, the ut-clause completes Cohortor (15:15); no commas before et and -que joining the datives of pāreātis
    **Apply:** `1Cor.16.16` la: `Ut` → `ut`
26. **16:17** (item 225, lines 2) (punct) no comma in an et … et list; edge: verse-final colon → , since 16:18 Quippe quī continues the quod-clause
    **Apply:** `1Cor.16.17` la: `supplēvērunt:` → `supplēvērunt,`
27. **16:18** (item 226, lines 1) (punct) edge: Quippe → quippe, continuing 16:17
    **Apply:** `1Cor.16.18` la: `Quippe` → `quippe`

## `1john-audit.md`, edge cases

28. **1:5** (item 53, lines 1) (punct) 2.4 relative clause closed before the acc.+inf. in apposition to hoc nūntium (edge: comma vs colon, and the acc.+inf. may hang on nūntiāmus)
    **Apply:** `1John.1.5` la: `nūntiāmus` → `nūntiāmus,`
29. **5:7** (item 56, lines 2) (punct) 2.5 no comma before et closing the list; 2.2 colon → ; (edge: inside the bracketed TR passage)
    **Apply:** `1John.5.7` la: `Sānctus:` → `Sānctus;`
30. **5:8** (item 57, lines 3) (punct) 2.5 no commas in an et … et list; 2.2 colon → ; (edge: the bracket's edge)
    **Apply:** `1John.5.8` la: `sanguis:` → `sanguis;`

## `1pet-audit.md`, edge cases

31. **1:10** (item 54, lines 1) (para) para: turn to the prophets, new sentence; NRSVue breaks here
    **Apply:** `1Pet.1.10` la: `\v 10` → `\p \v 10`
32. **1:15** (item 55, lines 1) (punct) colon → , before the causal quandoquidem clause (16)
    **Apply:** `1Pet.1.15` la: `præbentēs:` → `præbentēs,`
33. **1:16** (item 56, lines 1) (punct) quandoquidem is subordinate (διότι): lowercase after 15's comma; inside the quotation colon → ; before nam
    **Apply:** `1Pet.1.16` la: `Quandoquidem` → `quandoquidem`
34. **2:4** (item 58, lines 1) (para,punct) new sentence after 3: capital; para (edge): NRSVue breaks here, the Latin turns to the living stone
    **Apply:** `1Pet.2.4` la: `\v 4 ad` → `\p \v 4 Ad`
35. **3:13** (item 59, lines 1) (para) \m → \p, para moved from 14 to 13 (NRSVue): the application of the psalm begins here; 14 Quamquam answers 13
    **Apply:** `1Pet.3.13` la: `\m \v 13` → `\p \v 13`
36. **3:14** (item 60, lines 1) (para) para moved to 13 (one unit; see 13)
    **Apply:** `1Pet.3.14` la: `\p \v 14` → `\v 14`
37. **3:17** (item 61, lines 2) (punct) no comma before comparative quam; verse-final colon → , before the causal sīquidem clause (18)
    **Apply:** `1Pet.3.17` la: `facientēs:` → `facientēs,`
38. **3:18** (item 62, lines 1) (punct) sīquidem subordinate (Greek ὅτι), continues 17: lowercase; verse-final colon → . (19 begins with In quō)
    **Apply:** `1Pet.3.18` la: `Sīquidem` → `sīquidem`
39. **4:11** (item 63, lines 2) (punct) colon → ; between the parallel sī clauses (high); colon → . before Āmēn (edge: the book's convention?)
    **Apply:** `1Pet.4.11` la: `sæcula:` → `sæcula.`
40. **4:16** (item 64, lines 1) (punct) verse-final colon → , before the causal quandoquidem clause (17; Greek ὅτι)
    **Apply:** `1Pet.4.16` la: `condecoret:` → `condecoret,`
41. **4:17** (item 65, lines 1) (punct) quandoquidem subordinate, continues 16: lowercase (as 1:16)
    **Apply:** `1Pet.4.17` la: `Quandoquidem` → `quandoquidem`
42. **5:11** (item 66, lines 1) (punct) colon → . before Āmēn (edge, as 4:11)
    **Apply:** `1Pet.5.11` la: `sæcula:` → `sæcula.`
43. **5:14** (item 67, lines 1) (punct) colon → . before Āmēn, inside the TR bracket (edge, as 4:11)
    **Apply:** `1Pet.5.14` la: `[Jēsū: Āmēn].` → `[Jēsū. Āmēn.]`

## `1thess-audit.md`, edge cases

44. **1:4** (item 33, lines 1, 2) (punct) participle continues the sentence of 1:2: capital off; colon → , before the quandoquidem clause
    **Apply:** `1Thess.1.4` la: `Scientēs,` → `scientēs,`
    **Apply:** `1Thess.1.4` la: `ēlēctōs:` → `ēlēctōs,`
45. **1:5** (item 34, lines 1) (punct) dependent quandoquidem clause, no capital; no comma before -que/et joining words
    **Apply:** `1Thess.1.5` la: `Quandoquidem` → `quandoquidem`
46. **2:5** (item 35, lines 2) (punct) colons → ; and , (testis Deus a parenthesis); verse-final colon → . (2:6 begins a sentence). Edge: comma before testis Deus
    **Apply:** `1Thess.2.5` la: `fēcimus:` → `fēcimus,`
47. **2:10** (item 36, lines 1) (punct) verse-final colon → . (2:11 Quemadmodum scītis can begin a sentence). Edge
    **Apply:** `1Thess.2.10` la: `gesserīmus:` → `gesserīmus.`
48. **4:5** (item 40, lines 1) (punct) verse-final colon → . (4:6 Nē quis … an independent prohibition). Edge: or ; if nē depends on 4:3's ut
    **Apply:** `1Thess.4.5` la: `possidēre:` → `possidēre.`
49. **5:9** (item 41, lines 1) (punct) dependent sīquidem clause after 5:8's colon (explanation): no capital. Edge: or 5:8 colon → ,
    **Apply:** `1Thess.5.9` la: `Sīquidem` → `sīquidem`
50. **5:25** (item 42, lines 1) (para) the closing requests begin (NRSVue breaks here). Edge
    **Apply:** `1Thess.5.25` la: `\v 25` → `\p \v 25`

## `1tim-audit.md`, edge cases

51. **1:6** (item 56, lines 1) (punct) comma moved: participle phrase marked off, none between subject quīdam and verb (edge: participle phrase placement)
    **Apply:** `1Tim.1.6` la: `aberrantēs quīdam,` → `aberrantēs, quīdam`
52. **1:15** (item 58, lines 2) (punct) no comma before et (one verb); comma → colon before the saying it leads up to (edge: colon vs no stop before acc.+inf.)
    **Apply:** `1Tim.1.15` la: `digna,` → `digna:`
53. **2:6** (item 60, lines 3) (punct) colon → . before the relative connective (new subject); no comma before et (one verb); verse-final . → , since v7 is a parenthesis followed by the apposition magister (edge)
    **Apply:** `1Tim.2.6` la: `cōnstitūtus.` → `cōnstitūtus,`
54. **2:7** (item 61, lines 1) (punct) lower case: parenthesis inside v6's sentence, magister in apposition to ego (edge: goes with 2:6)
    **Apply:** `1Tim.2.7` la: `Vērum` → `vērum`
55. **6:6** (item 63, lines 1) (para,punct) no comma before et joining two subjects of Est; \p removed: Est vērō takes up v5's quæstū, no turn, NRSVue none (edge)
    **Apply:** `1Tim.6.6` la: `\p \v 6` → `\v 6`

## `2cor-audit.md`, edge cases

56. **1:13** (item 109, lines 1) (punct) edge: no comma before comparative quam after alia; colon → ;; ut spērō marked off
    **Apply:** `2Cor.1.13` la: `scrībimus,` → `scrībimus`
57. **1:15** (item 110, lines 1) (para,punct) edge para: the travel plan begins (NRSVue breaks here); colon → , (16's infinitives depend on volēbam)
    **Apply:** `2Cor.1.15` la: `\v 15` → `\p \v 15`
58. **1:23** (item 111, lines 1) (para,punct) edge para: the reason for not coming (NRSVue breaks here, through 2:4); no comma before the accusative and infinitive; verse-final colon → .
    **Apply:** `2Cor.1.23` la: `\v 23` → `\p \v 23`
59. **2:10** (item 112, lines 1) (punct) edge: 11's nē clause depends on fēcī, so . → ,
    **Apply:** `2Cor.2.10` la: `Chrīstī.` → `Chrīstī,`
60. **2:11** (item 113, lines 1) (punct) edge: Nē → nē (continues 10); colon before nec enim → ;
    **Apply:** `2Cor.2.11` la: `Nē` → `nē`
61. **3:1** (item 114, lines 1) (punct) edge: parentheses (ut quīdam) → commas; no comma before vel joining phrases that share epistulīs
    **Apply:** `2Cor.3.1` la: `egēmus (ut quīdam)` → `egēmus, ut quīdam,`
62. **3:12** (item 115, lines 1) (para,punct) edge para: igitur opens the veil section (NRSVue breaks here); colon → , (13 Nōn ut … completes ūtimur)
    **Apply:** `2Cor.3.12` la: `\v 12` → `\p \v 12`
63. **4:1** (item 116, lines 2, 3) (punct) edge: parentheses round the relative clause → commas; participle phrase marked off; verse-final colon → . (2 Quīn begins a sentence)
    **Apply:** `2Cor.4.1` la: `administrātiōnem (quæ` → `administrātiōnem, quæ`
    **Apply:** `2Cor.4.1` la: `clēmentiā)` → `clēmentiā,`
64. **4:9** (item 118, lines 3) (punct) Vexāmur → vexāmur (the list goes on); colon → ;; edge: final colon → , before 10's participle phrase, which belongs to the whole list
    **Apply:** `2Cor.4.9` la: `perīmus:` → `perīmus,`
65. **5:6** (item 120, lines 1) (punct) no comma before the acc. + inf.; participle phrase marked off; edge: colon → ; (no speech or explanation follows)
    **Apply:** `2Cor.5.6` la: `cōnfīdimus:` → `cōnfīdimus;`
66. **5:7** (item 121, lines 1) (punct) flag paren: the parenthesis stands inside the sentence 6–8, so nam lowercase (edge)
    **Apply:** `2Cor.5.7` la: `(Nam` → `(nam`
67. **5:8** (item 122, lines 1) (punct) edge: colon → , (resumed cōnfīdimus, no explanation follows); no comma before et joining infinitives that share māllēmus
    **Apply:** `2Cor.5.8` la: `cōnfīdimus:` → `cōnfīdimus,`
68. **5:14** (item 123, lines 1, 2) (note,punct) TR-only εἰ bracketed (decision 52, as [omnia] 5:17); edge: verse-final colon → ; since v15 continues the acc. + inf. under jūdicantēs
    **Apply:** `2Cor.5.14` la: `sī` → `[sī]`
    **Apply:** `2Cor.5.14` la: `mortuōs:` → `mortuōs;`
69. **5:15** (item 124, lines 1, 2) (punct) edge: lowercase ideōque, the infinitive still depends on jūdicantēs (14); no comma in et … et
    **Apply:** `2Cor.5.15` la: `Ideōque` → `ideōque`
    **Apply:** `2Cor.5.15` la: `est,` → `est`
70. **7:11** (item 129, lines 1, 2, 3, 4, 5, 6) (punct) flags after ?: Ecce … quantam exclaims (how great!), not a question: one exclamation, the immō items in commas, ! then capital Quibus (edge: alternatively keep ? and capitalize each Immō)
    **Apply:** `2Cor.7.11` la: `dēfēnsiōnem?` → `dēfēnsiōnem,`
    **Apply:** `2Cor.7.11` la: `indignātiōnem?` → `indignātiōnem,`
    **Apply:** `2Cor.7.11` la: `metum?` → `metum,`
    **Apply:** `2Cor.7.11` la: `dēsīderium?` → `dēsīderium,`
    **Apply:** `2Cor.7.11` la: `studium?` → `studium,`
    **Apply:** `2Cor.7.11` la: `vindictam? quibus` → `vindictam! Quibus`
71. **8:6** (item 130, lines 2) (punct) quemadmodum clause marked off both sides; edge: verse-final colon → ; with v7 utque lowercase (its ut-clause hangs on hortātī sumus)
    **Apply:** `2Cor.8.6` la: `beneficium:` → `beneficium;`
72. **8:7** (item 131, lines 1) (punct) no commas in the et … et list; edge: utque lowercase (see v6)
    **Apply:** `2Cor.8.7` la: `Utque` → `utque`
73. **8:14** (item 132, lines 1, 3) (punct) sed lowercase (one sentence with 13); colon → , before the dependent ut clause; edge: verse-final colon → , as v15 quemadmodum hangs on this sentence
    **Apply:** `2Cor.8.14` la: `Sed` → `sed`
    **Apply:** `2Cor.8.14` la: `æquālitās:` → `æquālitās,`
74. **8:15** (item 133, lines 1) (punct) colon → ; between the parallel lines; edge: quemadmodum lowercase (a dependent clause, no main clause of its own)
    **Apply:** `2Cor.8.15` la: `Quemadmodum` → `quemadmodum`
75. **8:19** (item 134, lines 2) (punct) no comma before -que joining two objects of ad; edge: verse-final colon → , : v20–21's participles (caventēs, prōspicientēs, TR προνοούμενοι) hang on Mīsimus (18)
    **Apply:** `2Cor.8.19` la: `vestram:` → `vestram,`
76. **8:20** (item 135, lines 1, 2) (punct) edge: lowercase hoc and final colon → , (participle phrase continuing 18–19)
    **Apply:** `2Cor.8.20` la: `Hoc` → `hoc`
    **Apply:** `2Cor.8.20` la: `carpat:` → `carpat,`
77. **8:21** (item 136, lines 1) (punct) edge: lowercase prōspicientēs (participle continuing 18–20)
    **Apply:** `2Cor.8.21` la: `Prōspicientēs,` → `prōspicientēs,`
78. **9:5** (item 138, lines 2) (punct) no comma before infinitive hortārī; colon before verbless sīc tamen phrase → comma (edge)
    **Apply:** `2Cor.9.5` la: `foret:` → `foret,`
79. **10:12** (item 140, lines 1) (para,punct) NRSVue breaks here (comparison with rivals begins); no comma before -que joining infinitives; edge: para
    **Apply:** `2Cor.10.12` la: `\v 12` → `\p \v 12`
80. **11:4** (item 141, lines 1, 2, 3) (punct) no comma before comparative quam (alium … quam); edge: quam introduces a relative clause
    **Apply:** `2Cor.11.4` la: `prædicāret,` → `prædicāret`
    **Apply:** `2Cor.11.4` la: `acciperētis,` → `acciperētis`
    **Apply:** `2Cor.11.4` la: `euangelium,` → `euangelium`
81. **11:10** (item 142, lines 1) (punct) comma before acc.+inf.; hoc announces it → colon (edge: or no stop)
    **Apply:** `2Cor.11.10` la: `cōnfirmō,` → `cōnfirmō:`
82. **12:5** (item 146, lines 1, 2) (para,note) no turn: NRSVue runs 12:1–10 as one paragraph; meīs = TR-only μου, bracketed; edge: para and pronoun bracket
    **Apply:** `2Cor.12.5` la: `\p \v 5` → `\v 5`
    **Apply:** `2Cor.12.5` la: `meīs` → `[meīs]`
83. **12:20** (item 148, lines 1, 2) (punct) colons between parallel nē-clauses (items with commas of their own) → ;; edge: ; vs , before a dependent clause
    **Apply:** `2Cor.12.20` la: `inveniar:` → `inveniar;`
    **Apply:** `2Cor.12.20` la: `incōnstantiæ:` → `incōnstantiæ;`
84. **13:5** (item 150, lines 3, 4) (punct) colons → ; and . (direct question begins); ? moved past the nisi-tag instead of a lowercase after ?; edge: ? placement
    **Apply:** `2Cor.13.5` la: `Chrīstus?` → `Chrīstus,`
    **Apply:** `2Cor.13.5` la: `estis.` → `estis?`
85. **13:9** (item 151, lines 2) (punct) no comma in et … et; hoc announces the acc.+inf. → colon (edge, as 11.10)
    **Apply:** `2Cor.13.9` la: `optāmus,` → `optāmus:`
86. **13:14** (item 152, lines 1) (para,punct) NRSVue sets the benediction as its own paragraph; no comma in et … et list of subjects; edge: para
    **Apply:** `2Cor.13.14` la: `\v 14` → `\p \v 14`

## `2john-audit.md`, edge cases

87. **1:1** (item 3, lines 3) (punct) 2.5 no comma before -que joining the datives (high); colon → , (the relative runs on, high); verse-final . → , since 2 Propter … cannot begin a sentence (edge)
    **Apply:** `2John.1.1` la: `nōvērunt.` → `nōvērunt,`
88. **1:2** (item 4, lines 1, 2) (punct) 2.5 no comma in an et … et pair (high); lowercase propter, continuing 1:1's sentence (edge)
    **Apply:** `2John.1.2` la: `Propter` → `propter`
    **Apply:** `2John.1.2` la: `manet,` → `manet`
89. **1:6** (item 5, lines 1) (punct) 2.2 verse-final colon → . (1:7 begins Quoniam with a capital and a paragraph; edge: its quoniam clause has no main clause of its own)
    **Apply:** `2John.1.6` la: `vīvātis:` → `vīvātis.`

## `2pet-audit.md`, edge cases

90. **1:19** (item 23, lines 2) (punct) comma before quod-clause (high); edge: verse-final colon → , since 1:20 dum tamen is a proviso, not a sentence
    **Apply:** `2Pet.1.19` la: `vestrīs:` → `vestrīs,`
91. **1:20** (item 24, lines 1, 2) (punct) edge: Dum → dum (proviso continues 1:19); no comma before the acc.+inf. (or a colon after hoc prīmum intellegātis?)
    **Apply:** `2Pet.1.20` la: `Dum` → `dum`
    **Apply:** `2Pet.1.20` la: `intellegātis,` → `intellegātis`
92. **2:4** (item 25, lines 1) (punct) edge: protasis continues in 2:5–7; colon → ;
    **Apply:** `2Pet.2.4` la: `custōdiendōs:` → `custōdiendōs;`
93. **2:5** (item 26, lines 1, 4) (punct) edge: Et → et (protasis continues); detached apposition jūstitiæ præcōne marked off; colon → ;
    **Apply:** `2Pet.2.5` la: `Et` → `et`
    **Apply:** `2Pet.2.5` la: `invēxerit:` → `invēxerit;`
94. **2:6** (item 27, lines 1, 2) (punct) edge: Et → et; no comma before -que joining words; colon → ;
    **Apply:** `2Pet.2.6` la: `Et Sodomōrum,` → `et Sodomōrum`
    **Apply:** `2Pet.2.6` la: `futūrī:` → `futūrī;`
95. **2:7** (item 28, lines 1) (punct) edge: Et → et (last member of the protasis)
    **Apply:** `2Pet.2.7` la: `Et` → `et`
96. **2:14** (item 29, lines 1, 2, 3) (punct) edge: semicolons between participle phrases without inner commas → commas
    **Apply:** `2Pet.2.14` la: `plēnōs;` → `plēnōs,`
    **Apply:** `2Pet.2.14` la: `animās;` → `animās,`
    **Apply:** `2Pet.2.14` la: `habentēs;` → `habentēs,`
97. **3:3** (item 30, lines 3) (punct) Hoc → hoc; no comma before the acc.+inf. (high); edge: verse-final colon → , since 3:4 quī dīcant continues
    **Apply:** `2Pet.3.3` la: `obsequentēs:` → `obsequentēs,`
98. **3:4** (item 31, lines 1) (punct) edge: Quī → quī (relative of characteristic continuing 3:3)
    **Apply:** `2Pet.3.4` la: `Quī` → `quī`
99. **3:5** (item 32, lines 1) (punct) edge: no comma before the acc.+inf. (or a colon after præterit)
    **Apply:** `2Pet.3.5` la: `præterit,` → `præterit`
100. **3:18** (item 33, lines 1, 2) (punct) edge: colon before the doxology → . Cui (Greek and NRSVue a new sentence); : Āmēn → . Āmēn as Rom, Gal, Heb
    **Apply:** `2Pet.3.18` la: `Chrīstī: cui` → `Chrīstī. Cui`
    **Apply:** `2Pet.3.18` la: `sempiternam:` → `sempiternam.`

## `2thess-audit.md`, edge cases

101. **3:14** (item 23, lines 1) (para) edge: paragraph; the Latin turns from the idle to the disobedient (Quod sī), NRSVue breaks here
    **Apply:** `2Thess.3.14` la: `\v 14` → `\p \v 14`

## `2tim-audit.md`, edge cases

102. **1:5** (item 37, lines 2, 3) (punct) paren flag: brackets → commas (parenthesis marked off by commas); no comma before et joining Loide/mātre
    **Apply:** `2Tim.1.5` la: `et (quōmodo` → `et, quōmodo`
    **Apply:** `2Tim.1.5` la: `persuāsī)` → `persuāsī,`
103. **1:15** (item 38, lines 1, 2) (punct) paren flag: brackets → commas (as 1:5)
    **Apply:** `2Tim.1.15` la: `mē (hoc` → `mē, hoc`
    **Apply:** `2Tim.1.15` la: `nōstī)` → `nōstī,`
104. **2:23** (item 39, lines 1) (punct) paren flag: brackets → commas (edge); verse-final colon → , since the cum clause of 2:24 depends on dēclīnā (high)
    **Apply:** `2Tim.2.23` la: `quæ (ut scīs)` → `quæ, ut scīs,`
105. **3:1** (item 40, lines 1) (punct) no comma before acc. + inf.: colon, the explanation illud leads up to (edge: colon vs nothing); verse-final colon → . (3:2 Erunt enim begins a sentence)
    **Apply:** `2Tim.3.1` la: `scītō,` → `scītō:`
106. **3:4** (item 41, lines 1) (note,punct) brackets off cæcī: neither SBLGNT nor TR has a word for it (Castellio's double rendering of τετυφωμένοι, puffed up / blinded), so decision 52 does not apply
    **Apply:** `2Tim.3.4` la: `[cæcī]` → `cæcī`
107. **3:8** (item 42, lines 1) (punct) colon → , before a detached apposition (no speech, list or explanation)
    **Apply:** `2Tim.3.8` la: `resistunt:` → `resistunt,`
108. **3:11** (item 43, lines 3) (punct) colons → , before the relative clauses quālia, quālēs; → . before the relative connective Ex quibus (edge: . or ;)
    **Apply:** `2Tim.3.11` la: `sustinuī: ex` → `sustinuī. Ex`
109. **4:1** (item 44, lines 2) (punct) no comma before et joining genitives (high); verse-final comma → : before the charge's imperatives in 4:2 (edge)
    **Apply:** `2Tim.4.1` la: `est,` → `est:`
110. **4:18** (item 45, lines 1) (punct) colon before Āmēn → . (edge: follow the convention of the other letters)
    **Apply:** `2Tim.4.18` la: `sæcula:` → `sæcula.`
111. **4:22** (item 46, lines 1) (para) break before the closing benediction (new section of the letter; NRSVue breaks at 22)
    **Apply:** `2Tim.4.22` la: `\v 22` → `\p \v 22`

## `3john-audit.md`, edge cases

112. **1:2** (item 8, lines 1) (para) the letter's body begins after the one-line salutation (vocative turn); NRSVue breaks at 2
    **Apply:** `3John.1.2` la: `\v 2` → `\p \v 2`

## `acts-audit.md`, edge cases

113. **1:19** (item 452, lines 1) (punct) edge: no comma between verb and predicate noun (appellātus sit … Haceldama)
    **Apply:** `Acts.1.19` la: `linguā,` → `linguā`
114. **1:21** (item 453, lines 1) (punct) edge: parentheses round the relative clause (21–22) → commas, which mark it off
    **Apply:** `Acts.1.21` la: `virōrum (quī` → `virōrum, quī`
115. **1:22** (item 454, lines 1) (punct) edge: closing parenthesis → comma (with 1:21)
    **Apply:** `Acts.1.22` la: `est)` → `est,`
116. **2:5** (item 455, lines 1) (para) edge: break where the Latin turns to the crowd (autem, new subject); NRSVue breaks here
    **Apply:** `Acts.2.5` la: `\v 5` → `\p \v 5`
117. **2:22** (item 456, lines 1) (para,punct,quote) edge (para): \m → \p, new section after the Joel quotation, fresh vocative, NRSVue breaks; speech reopens “; high: ; → , (Jēsum … hunc v.23 one sentence)
    **Apply:** `Acts.2.22` la: `\m \v 22 Virī` → `\p \v 22 “Virī`
118. **2:29** (item 457, lines 1, 2) (para,punct,quote) edge (para): \m → \p, new section with fresh vocative, NRSVue breaks; speech reopens “; high: no comma in et … et
    **Apply:** `Acts.2.29` la: `\m \v 29 Hominēs` → `\p \v 29 “Hominēs`
    **Apply:** `Acts.2.29` la: `obiit,` → `obiit`
119. **2:36** (item 458, lines 1, 2) (para,punct,quote) edge (para): \m → \p, the speech's conclusion (Quārē), NRSVue breaks; speech reopens “; no comma before acc. + inf. (or a colon after posteritās, hoc anticipating?)
    **Apply:** `Acts.2.36` la: `\m \v 36 Quārē` → `\p \v 36 “Quārē`
    **Apply:** `Acts.2.36` la: `posteritās,` → `posteritās`
120. **4:16** (item 459, lines 1, 2) (punct) edge: no comma between the acc.+inf. subject and manifestius est; none before comparative quam
    **Apply:** `Acts.4.16` la: `factum,` → `factum`
    **Apply:** `Acts.4.16` la: `est,` → `est`
121. **5:13** (item 461, lines 1) (punct) edge: inside the parenthesis, colon → ; (and 5.14 lowercased); or . keeping Accēdēbat?
    **Apply:** `Acts.5.13` la: `populus:` → `populus;`
122. **5:14** (item 462, lines 1, 2) (punct) edge: Accēdēbat → accēdēbat after 5.13's ;; comma moved outside the closing parenthesis (5.15 adeō ut continues 5.12)
    **Apply:** `Acts.5.14` la: `Accēdēbat` → `accēdēbat`
    **Apply:** `Acts.5.14` la: `multitūdō,)` → `multitūdō),`
123. **5:27** (item 464, lines 1) (para) edge: the hearing begins; NRSVue breaks; Latin continuous (Ita adductōs)
    **Apply:** `Acts.5.27` la: `\v 27` → `\p \v 27`
124. **6:7** (item 465, lines 1) (para) edge: Luke's summary (Ita …); NRSVue breaks here
    **Apply:** `Acts.6.7` la: `\v 7` → `\p \v 7`
125. **7:15** (item 466, lines 1) (para) paragraph moved from 15 to 17 (Joseph story runs on; NRSVue 9–16 one paragraph)
    **Apply:** `Acts.7.15` la: `\p \v 15 “Ita` → `\v 15 Ita`
126. **7:17** (item 467, lines 1) (para punct) new paragraph at the time turn Intereā (NRSVue 17), speech reopened with “; verse-final colon → , before dōnec
    **Apply:** `Acts.7.17` la: `\v 17 Intereā,` → `\p \v 17 “Intereā,`
127. **7:26** (item 468, lines 1) (punct) comma between a statement and a question → ; (edge: ; or .)
    **Apply:** `Acts.7.26` la: `vōs,` → `vōs;`
128. **7:35** (item 469, lines 1) (para) new paragraph where the narrative turns to Stephen's reflection on Moses (NRSVue 35); speech reopened with “
    **Apply:** `Acts.7.35` la: `\v 35 Hunc` → `\p \v 35 “Hunc`
129. **7:51** (item 470, lines 1) (para punct) new paragraph for the direct accusation (NRSVue 51) instead of \m, speech reopened with “; vocative marked off by comma, not colon
    **Apply:** `Acts.7.51` la: `\m \v 51 Dūrī` → `\p \v 51 “Dūrī`
130. **7:52** (item 471, lines 1) (punct) capital after ? (connective Cujus, not an alternative); no comma before et joining words of one verb; verse-final colon → . (v53 connective Quī)
    **Apply:** `Acts.7.52` la: `cujus` → `Cujus`
131. **8:1** (item 472, lines 1) (punct) paren flag: the ablative absolute marked off by commas, not parentheses
    **Apply:** `Acts.8.1` la: `fīnēs (exceptīs apostolīs)` → `fīnēs, exceptīs apostolīs,`
132. **8:14** (item 473, lines 1) (para punct) new paragraph: new scene in Jerusalem (NRSVue 14); no comma before acc.+inf.
    **Apply:** `Acts.8.14` la: `\v 14` → `\p \v 14`
133. **8:33** (item 474, lines 1, 2) (punct) after-? flag: the cum clause belongs to the question, so ? moves to its end
    **Apply:** `Acts.8.33` la: `ēloquātur?\qt*` → `ēloquātur,\qt*`
    **Apply:** `Acts.8.33` la: `ejus.”\qt*` → `ejus?”\qt*`
134. **9:32** (item 475, lines 1) (para punct) new paragraph: Peter's episode after the summary of v31 (NRSVue 32); participle phrase marked off
    **Apply:** `Acts.9.32` la: `\v 32` → `\p \v 32`
135. **10:30** (item 478, lines 1) (form, punct) edge (form): Nudiūs → Nūdius, Gaffiot nūdĭustertĭus (final -us unmarked); colon before the dependent cum clause → comma
    **Apply:** `Acts.10.30` la: `“Nudiūs` → `“Nūdius`
136. **10:38** (item 479, lines 1) (punct) edge: colon before the relative quī → comma (dependent clause; alternative . Quī as a connecting relative)
    **Apply:** `Acts.10.38` la: `ūnxerit:` → `ūnxerit,`
137. **11:29** (item 480, lines 1) (punct) edge: verse-final colon → comma; 11:30 id quod fēcērunt continues the sentence
    **Apply:** `Acts.11.29` la: `frātribus:` → `frātribus,`
138. **11:30** (item 481, lines 1) (punct) edge: colon between clauses → ;
    **Apply:** `Acts.11.30` la: `fēcērunt:` → `fēcērunt;`
139. **12:24** (item 482, lines 1) (para) edge: summary turning from Herod's death to the mission; NRSVue breaks here; 20–25 is short
    **Apply:** `Acts.12.24` la: `\v 24` → `\p \v 24`
140. **13:11** (item 483, lines 1) (punct) edge: colon before acc+inf after Scītō dropped (no stop before acc+inf)
    **Apply:** `Acts.13.11` la: `Scītō:` → `Scītō`
141. **13:27** (item 485, lines 3, 4) (punct) no comma inside the subject; participle marked off; colon → . (28 Et nūllō new sentence); edge: relative clause in commas instead of parentheses
    **Apply:** `Acts.13.27` la: `vōcēs (quæ` → `vōcēs, quæ`
    **Apply:** `Acts.13.27` la: `leguntur)` → `leguntur,`
142. **13:41** (item 486, lines 1) (punct) edge: ! after the vocative → , (no ! after a vocative; ō here only addresses); colon before nam → ;
    **Apply:** `Acts.13.41` la: `contemptōrēs!` → `contemptōrēs,`
143. **14:9** (item 487, lines 1, 2, 3) (punct) edge: participle phrases marked off as one; no comma before the acc+inf sē servātum īrī (content of fidem)
    **Apply:** `Acts.14.9` la: `Paulus` → `Paulus,`
    **Apply:** `Acts.14.9` la: `intuitus,` → `intuitus`
    **Apply:** `Acts.14.9` la: `habēre,` → `habēre`
144. **14:15** (item 488, lines 5) (punct) capital after ?; no commas in the et … et list; edge: verse-final colon → , (16 is a second relative clause on Deum)
    **Apply:** `Acts.14.15` la: `iīs:` → `iīs,`
145. **14:16** (item 489, lines 1) (punct) edge: Quī → quī, relative clause continuing 15
    **Apply:** `Acts.14.16` la: `Quī` → `quī`
146. **16:19** (item 492, lines 1) (para,punct) para (edge): new scene in the forum, NRSVue breaks here; verse-final colon → . (16:20 begins a sentence)
    **Apply:** `Acts.16.19` la: `\v 19` → `\p \v 19`
147. **17:25** (item 493, lines 2) (punct) colon → , before the dependent cum clause; verse-final colon → . (edge: 17:26 Cumque taken as a new sentence, Castellio's chain of cum clauses having no main verb)
    **Apply:** `Acts.17.25` la: `cōnferat:` → `cōnferat.`
148. **17:26** (item 494, lines 2) (punct) no comma before et inside the ablative absolute; verse-final colon → , (edge: 17:27 Ut is the purpose of creāverit and cannot begin a sentence)
    **Apply:** `Acts.17.26` la: `terminīs:` → `terminīs,`
149. **17:27** (item 495, lines 1) (punct) edge: Ut → ut (continues 17:26); ; → , before the dependent quamquam
    **Apply:** `Acts.17.27` la: `Ut` → `ut`
150. **17:28** (item 496, lines 1) (punct) edge: Cum → cum (continues remōtum, 17:27); no commas in the et … et list
    **Apply:** `Acts.17.28` la: `Cum` → `cum`
151. **18:5** (item 497, lines 1) (para,punct) para (edge): Silas and Timothy arrive, Paul's work turns (NRSVue breaks); participle phrase marked off; note checked, accurate
    **Apply:** `Acts.18.5` la: `\v 5` → `\p \v 5`
152. **19:11** (item 499, lines 1) (para) the miracles turn from the teaching summary of 19:10; NRSVue breaks here, not at 13
    **Apply:** `Acts.19.11` la: `\v 11` → `\p \v 11`
153. **19:13** (item 500, lines 1) (para,punct) edge: \p moved to 11 (NRSVue); no comma before the infinitive nōmināre (high)
    **Apply:** `Acts.19.13` la: `\p \v 13` → `\v 13`
154. **19:24** (item 501, lines 1, 2) (punct) paren flag: the parenthesis is a plain relative clause, set off by commas
    **Apply:** `Acts.19.24` la: `artificibus (quibus` → `artificibus, quibus`
    **Apply:** `Acts.19.24` la: `præstābat)` → `præstābat,`
155. **20:25** (item 502, lines 1) (punct,form) edge: comma → colon after hoc … sciō (the explanation it leads up to); dīvīnum renders the TR's τοῦ Θεοῦ alone, bracketed
    **Apply:** `Acts.20.25` la: `sciō,` → `sciō:`
156. **20:37** (item 504, lines 1) (punct) edge: . → comma, as 20:38's participle dolentēs belongs to deōsculābantur
    **Apply:** `Acts.20.37` la: `deōsculābantur.` → `deōsculābantur,`
157. **20:38** (item 505, lines 1) (punct) edge: continues 20:37 (lower case)
    **Apply:** `Acts.20.38` la: `Eō` → `eō`
158. **21:3** (item 506, lines 1, 2) (punct) paren flag: the enim clause is a main clause joined in sense, ; instead of ", ( … .)"
    **Apply:** `Acts.21.3` la: `sumus, (ibi` → `sumus; ibi`
    **Apply:** `Acts.21.3` la: `onus.)` → `onus.`
159. **21:21** (item 507, lines 1, 2, 3) (punct) edge: no comma before the accusatives and infinitives (tē … docēre; ā Mōse dēficiendum esse; iīs esse …); the commas round ā Mōse dēficiendum esse helped the reader
    **Apply:** `Acts.21.21` la: `accēpērunt, tē,` → `accēpērunt tē`
    **Apply:** `Acts.21.21` la: `esse,` → `esse`
    **Apply:** `Acts.21.21` la: `negantem,` → `negantem`
160. **22:6** (item 508, lines 1) (punct) verse-final colon inside the ut clause (22:7 audīverim still depends on ut) → ,
    **Apply:** `Acts.22.6` la: `circumfulserit:` → `circumfulserit,`
161. **22:7** (item 509, lines 1) (punct) Et → et: continues the ut clause of 22:6
    **Apply:** `Acts.22.7` la: `Et` → `et`
162. **22:12** (item 510, lines 1) (para) new paragraph: Ananias, a new scene (NRSVue breaks here); speech reopens with “
    **Apply:** `Acts.22.12` la: `\v 12 Ananīās` → `\p \v 12 “Ananīās`
163. **22:19** (item 511, lines 1) (punct) verse-final colon → , (22:20 utque continues the indirect question)
    **Apply:** `Acts.22.19` la: `habērent:` → `habērent,`
164. **23:6** (item 513, lines 1) (para,punct) new paragraph: Paul's new move, not an answer (NRSVue); no comma before the accusative and infinitive; colon → ;
    **Apply:** `Acts.23.6` la: `\v 6` → `\p \v 6`
165. **23:7** (item 514, lines 1) (punct) verse-final colon → . (23:8 begins a sentence with enim)
    **Apply:** `Acts.23.7` la: `est:` → `est.`
166. **23:26** (item 515, lines 1) (para) new paragraph: the letter (NRSVue)
    **Apply:** `Acts.23.26` la: `\v 26` → `\p \v 26`
167. **24:8** (item 516, lines 1) (punct) colon before the relative ex quō → ,
    **Apply:** `Acts.24.8` la: `adessent:]` → `adessent,]`
168. **24:17** (item 517, lines 1) (punct) verse-final colon → , (24:18's cum clause belongs to this sentence)
    **Apply:** `Acts.24.17` la: `lībārem:` → `lībārem,`
169. **24:18** (item 518, lines 1) (punct) Cum → cum: continues 24:17
    **Apply:** `Acts.24.18` la: `Cum` → `cum`
170. **25:7** (item 519, lines 1) (punct) verse-final colon → , : 25:8 is an ablative absolute that cannot stand as a sentence (edge: or . and leave 25:8)
    **Apply:** `Acts.25.7` la: `poterant:` → `poterant,`
171. **25:8** (item 520, lines 1) (punct) lower-case after 25:7's comma (edge, with 25:7)
    **Apply:** `Acts.25.8` la: `Illō` → `illō`
172. **26:9** (item 522, lines 1) (para,punct) no comma before acc. + inf. (high); \p where Paul turns to his persecuting (NRSVue breaks; edge)
    **Apply:** `Acts.26.9` la: `\v 9 Equidem statueram,` → `\p \v 9 “Equidem statueram`
173. **26:22** (item 523, lines 1) (punct) verse-final . → : the acc. + inf. of 26:23 (Vidēlicet …) explains ea … quæ dēnūntiārunt and has no verb of its own (edge, with 26:23)
    **Apply:** `Acts.26.22` la: `dēnūntiārunt.` → `dēnūntiārunt:`
174. **26:23** (item 524, lines 1) (punct) lower-case after 26:22's colon (edge, with 26:22)
    **Apply:** `Acts.26.23` la: `Vidēlicet` → `vidēlicet`
175. **27:43** (item 525, lines 2) (punct) participle phrase marked off (high); verse-final colon → . before the elliptical 27:44 Cēterī … (edge: or ; with cēterī)
    **Apply:** `Acts.27.43` la: `ēvāderent:` → `ēvāderent.`

## `col-audit.md`, edge cases

176. **1:6** (item 30, lines 1) (punct) verse-final colon → , : 1:7's quemadmodum clause cannot stand as a sentence
    **Apply:** `Col.1.6` la: `cognōvistis:` → `cognōvistis,`
177. **1:7** (item 31, lines 1) (punct) capital off: continues 1:6
    **Apply:** `Col.1.7` la: `Quemadmodum` → `quemadmodum`
178. **1:18** (item 32, lines 1) (punct) verse-final colon → , : 1:19 quoniam clause cannot stand alone
    **Apply:** `Col.1.18` la: `prīnceps:` → `prīnceps,`
179. **1:19** (item 33, lines 1) (punct) capital off (continues 1:18; edge); no comma before the infinitive (high)
    **Apply:** `Col.1.19` la: `Quoniam` → `quoniam`
180. **1:23** (item 36, lines 1) (punct) capital off: conditional continues 1:22
    **Apply:** `Col.1.23` la: `Sī` → `sī`
181. **2:1** (item 37, lines 1) (punct) . → , : 2:2's tum ut … clauses depend on it
    **Apply:** `Col.2.1` la: `habeam.` → `habeam,`
182. **2:2** (item 38, lines 1) (punct) capital off (continues 2:1); colon → ; between the tum … tum clauses
    **Apply:** `Col.2.2` la: `Tum` → `tum`
183. **2:20** (item 39, lines 1) (punct) ? moved to the end of 2:21 (the question runs through the quoted rules; G and NRSVue); colon before the quotation
    **Apply:** `Col.2.20` la: `placitīs?` → `placitīs:`
184. **2:21** (item 40, lines 1) (punct) the question closes after the quotation; colon → ?
    **Apply:** `Col.2.21` la: `attrectāverīs”:` → `attrectāverīs”?`
185. **2:23** (item 41, lines 1) (punct) colon → . before connecting quæ quidem (edge: or ,); no comma before et joining objects of ob (high)
    **Apply:** `Col.2.23` la: `doctrīnīs: quæ` → `doctrīnīs. Quæ`
186. **3:10** (item 42, lines 2) (punct) capital off (continues 3:9; high); verse-final colon → . before 3:11 Ubi (edge)
    **Apply:** `Col.3.10` la: `suī:` → `suī.`
187. **3:16** (item 43, lines 1) (punct) no comma between verb and object alius alium; none before -que/et in the list; verse-final colon → . (3:17 Ac begins a sentence)
    **Apply:** `Col.3.16` la: `commonefacite,` → `commonefacite`
188. **4:18** (item 46, lines 1) (note,punct) [Deī] unbracketed: not a TR word (TR ἡ χάρις μεθ' ὑμῶν), Castellio's own: paraphrase; colon → . before the bracketed Āmēn
    **Apply:** `Col.4.18` la: `[Deī] grātia:` → `Deī grātia.`

## `eph-audit.md`, edge cases

189. **1:3** (item 45, lines 1) (punct) verse-final colon → , : v4 quemadmodum-clause depends on fēlīcitāvit (edge: colon as explanation?)
    **Apply:** `Eph.1.3` la: `cælestibus:` → `cælestibus,`
190. **1:4** (item 46, lines 1) (punct) lower-case quemadmodum, continuing v3's sentence (edge, with 1.3)
    **Apply:** `Eph.1.4` la: `Quemadmodum` → `quemadmodum`
191. **1:17** (item 47, lines 1) (punct) . → , : v18's ablative absolute and ut sciātis still depend on dōnet; v18 has no main verb (edge)
    **Apply:** `Eph.1.17` la: `cognōscātis.` → `cognōscātis,`
192. **1:18** (item 48, lines 1) (punct) lower-case inlūstrātīs, continuing v17's sentence (edge, with 1.17)
    **Apply:** `Eph.1.18` la: `Inlūstrātīs` → `inlūstrātīs`
193. **1:23** (item 49, lines 1, 2) (punct) paren flag: relative clause marked off by commas, not ( ) (edge: Castellio's parentheses kept?)
    **Apply:** `Eph.1.23` la: `(quæ` → `quæ`
    **Apply:** `Eph.1.23` la: `est)` → `est,`
194. **2:11** (item 50, lines 2, 3) (punct) no comma before the acc. and inf. (high); paren flag: relative clause in commas, not ( ) (edge)
    **Apply:** `Eph.2.11` la: `aliēnigenās (quī` → `aliēnigenās, quī`
    **Apply:** `Eph.2.11` la: `facta)` → `facta,`
195. **3:7** (item 51, lines 1) (para) NRSVue break; the Latin turns from the mystery to Paul's own ministry (edge)
    **Apply:** `Eph.3.7` la: `\v 7` → `\p \v 7`
196. **3:9** (item 52, lines 1, 2) (punct) paren flag: relative clause in commas, not ( ) (edge, as 1:23, 2:11)
    **Apply:** `Eph.3.9` la: `Deum (quī` → `Deum, quī`
    **Apply:** `Eph.3.9` la: `condidit)` → `condidit,`
197. **3:10** (item 53, lines 1) (punct) verse-final colon → , : v11 quemadmodum-clause is dependent (edge, as 1:3)
    **Apply:** `Eph.3.10` la: `sapientia:` → `sapientia,`
198. **3:11** (item 54, lines 1) (punct) lower-case quemadmodum, continuing v10's sentence (edge, with 3.10)
    **Apply:** `Eph.3.11` la: `Quemadmodum` → `quemadmodum`
199. **3:21** (item 55, lines 1) (punct) colon before Āmēn → . (no explanation or speech); edge: the edition's convention for Āmēn
    **Apply:** `Eph.3.21` la: `perpetuitātem:` → `perpetuitātem.`
200. **4:13** (item 57, lines 2) (punct) no comma before -que joining two genitives; edge: verse-final colon → . taking 14 Nē sīmus as hortatory (let us no longer be)
    **Apply:** `Eph.4.13` la: `chrīstiānæ:` → `chrīstiānæ.`
201. **4:14** (item 58, lines 1) (punct) edge: colon → , before sed (15) in the nē … sed construction
    **Apply:** `Eph.4.14` la: `adgrediantur:` → `adgrediantur,`
202. **4:15** (item 59, lines 1) (punct) edge: Sed → sed, continuing 14's sentence after a comma
    **Apply:** `Eph.4.15` la: `Sed` → `sed`
203. **5:3** (item 61, lines 1) (para,punct) edge: \p at the turn to vices (NRSVue section); no comma before aut joining subjects of one verb; colon → ; (4 continues the list)
    **Apply:** `Eph.5.3` la: `\v 3` → `\p \v 3`
204. **5:4** (item 62, lines 1, 3) (punct) edge: Aut → aut continuing 3; no comma before aut; colon → , before sed
    **Apply:** `Eph.5.4` la: `Aut turpitūdō,` → `aut turpitūdō`
    **Apply:** `Eph.5.4` la: `dēdecent:` → `dēdecent,`
205. **5:5** (item 63, lines 1) (punct) no comma before aut joining objects; edge: comma before the acc. + inf. → colon explaining hoc
    **Apply:** `Eph.5.5` la: `scītōte,` → `scītōte:`
206. **5:17** (item 64, lines 1) (punct) edge: colon → ; with 18 nēve continuing (or . and Nēve)
    **Apply:** `Eph.5.17` la: `voluntās:` → `voluntās;`
207. **5:18** (item 65, lines 1) (punct) edge: Nēve → nēve after 17's ;; colon → , before sed (high)
    **Apply:** `Eph.5.18` la: `Nēve` → `nēve`
208. **6:20** (item 67, lines 1) (punct) edge: no comma before comparative quam (though quam dēbeō has its own verb)
    **Apply:** `Eph.6.20` la: `ēloquar,` → `ēloquar`

## `gal-audit.md`, edge cases

209. **1:11** (item 40, lines 1) (para) new section of the letter (the gospel not from man; NRSVue heading here)
    **Apply:** `Gal.1.11` la: `\v 11` → `\p \v 11`
210. **1:15** (item 41, lines 1, 2) (punct) parentheses → commas round the relative clause
    **Apply:** `Gal.1.15` la: `Deō (quī` → `Deō, quī`
    **Apply:** `Gal.1.15` la: `vocāvit)` → `vocāvit,`
211. **3:1** (item 43, lines 1) (punct) capital after ? (relative connective); alternative: one question, ? moved to the end as the Greek
    **Apply:** `Gal.3.1` la: `quibus` → `Quibus`
212. **3:2** (item 44, lines 2) (punct) no comma before an; indirect question (subjunctive after discere): ? → . (edge part)
    **Apply:** `Gal.3.2` la: `fideī?` → `fideī.`
213. **3:13** (item 46, lines 1, 2, 3) (punct) v14's ut clause depends on adseruit: the Scripture citation set in parentheses so no sentence break divides them; no comma before acc.+inf.
    **Apply:** `Gal.3.13` la: `exsecrātiō. Scrīptum` → `exsecrātiō (scrīptum`
    **Apply:** `Gal.3.13` la: `enim,` → `enim`
    **Apply:** `Gal.3.13` la: `pendeat,` → `pendeat),`
214. **3:23** (item 47, lines 1) (para) the Latin turns (before faith came); NRSVue breaks here
    **Apply:** `Gal.3.23` la: `\v 23` → `\p \v 23`
215. **3:26** (item 48, lines 1) (para) enim continues 23–25; NRSVue has no break; moved to 23
    **Apply:** `Gal.3.26` la: `\p \v 26` → `\v 26`
216. **4:7** (item 50, lines 2) (punct) colon → ; (consequence, not explanation); edge: comma after the elliptic sī clause
    **Apply:** `Gal.4.7` la: `fīlius etiam` → `fīlius, etiam`
217. **4:12** (item 51, lines 1) (para) edge: the Latin turns from reproach to personal appeal; NRSVue breaks here
    **Apply:** `Gal.4.12` la: `\v 12` → `\p \v 12`
218. **4:19** (item 52, lines 1) (punct) edge: vocative + relative have no verb of their own; the colon → comma, the sentence goes on in 4:20
    **Apply:** `Gal.4.19` la: `Chrīstus:` → `Chrīstus,`
219. **4:20** (item 53, lines 1) (punct) edge: lower case after 4:19's comma; no comma before -que joining infinitives under one verb (high)
    **Apply:** `Gal.4.20` la: `Vellem` → `vellem`
220. **5:16** (item 54, lines 1) (punct) edge: colon before the command that dīcō announces (as 4:1 Sīc autem dīcō:)
    **Apply:** `Gal.5.16` la: `autem,` → `autem:`
221. **5:21** (item 55, lines 2, 3, 4) (punct) no comma before et closing the list (high); edge: colon → . (the warning is not an explanation of the list) and the parenthesis set off by commas instead of ( )
    **Apply:** `Gal.5.21` la: `similia: quæ` → `similia. Quæ`
    **Apply:** `Gal.5.21` la: `(hoc` → `hoc`
    **Apply:** `Gal.5.21` la: `prædīxī)` → `prædīxī,`
222. **5:22** (item 56, lines 1) (para) edge: At turns from the flesh's works to the Spirit's fruit; NRSVue breaks here
    **Apply:** `Gal.5.22` la: `\v 22` → `\p \v 22`
223. **6:6** (item 57, lines 1) (para) edge: new precept (support of teachers); NRSVue breaks here
    **Apply:** `Gal.6.6` la: `\v 6` → `\p \v 6`
224. **6:17** (item 58, lines 1) (para) edge: closing plea; NRSVue breaks here
    **Apply:** `Gal.6.17` la: `\v 17` → `\p \v 17`
225. **6:18** (item 59, lines 1) (para) edge: the closing blessing as its own paragraph; NRSVue breaks here
    **Apply:** `Gal.6.18` la: `\v 18` → `\p \v 18`

## `heb-audit.md`, edge cases

226. **2:6** (item 120, lines 1) (punct) edge: capital after ?; Greek ἢ but the Latin has no an/aut, so a second question, not an alternative
    **Apply:** `Heb.2.6` la: `quid` → `Quid`
227. **3:13** (item 121, lines 1) (quote) edge: the quoted word (τὸ Σήμερον) marked as in 4:7 “hodiē” dīcēns
    **Apply:** `Heb.3.13` la: `hodiē` → `“hodiē”`
228. **6:17** (item 123, lines 1, 2, 3) (punct) edge: commas off the dative and object of dēmōnstrāre (no comma between verb and object); participle phrase ends before jūsjūrandum
    **Apply:** `Heb.6.17` la: `Deus,` → `Deus`
    **Apply:** `Heb.6.17` la: `prōmissī,` → `prōmissī`
    **Apply:** `Heb.6.17` la: `cōnsiliī` → `cōnsiliī,`
229. **6:18** (item 124, lines 1, 2) (punct) edge: parentheses kept (paren flag); ut clause inside marked off as in 6.4
    **Apply:** `Heb.6.18` la: `quibus` → `quibus,`
    **Apply:** `Heb.6.18` la: `mentiātur` → `mentiātur,`
230. **7:2** (item 125, lines 1) (punct) edge: colon (not speech, list or explanation) before the relative quī Melchisedechus → , inside the sentence 7.1–3
    **Apply:** `Heb.7.2` la: `Abrāhāmus:` → `Abrāhāmus,`
231. **7:28** (item 126, lines 1) (punct) edge: comma between subject sermō and object Fīlium (verb cōnstituit understood) taken out
    **Apply:** `Heb.7.28` la: `sermō,` → `sermō`
232. **8:13** (item 128, lines 1) (para) edge: \m → \p, the comment after the long quotation turns; NRSVue breaks here
    **Apply:** `Heb.8.13` la: `\m \v 13` → `\p \v 13`
233. **9:8** (item 129, lines 2) (punct) colon → ; (no speech, list or explanation); edge: final . → , since v9 Quō tempore … lībārentur (subjunctive, no main verb through v10) depends on indicāret
    **Apply:** `Heb.9.8` la: `indicāret.` → `indicāret,`
234. **9:9** (item 130, lines 1) (punct) edge: lowercase quō, continuing v8's sentence (vv9–10 have no main verb of their own)
    **Apply:** `Heb.9.9` la: `Quō` → `quō`
235. **9:17** (item 131, lines 1) (punct) colon before the dependent sīquidem clause → comma (edge: . also possible)
    **Apply:** `Heb.9.17` la: `est:` → `est,`
236. **10:7** (item 132, lines 1, 2) (punct) edge: colon after adsum is not before speech; the scroll clause is a parenthesis (Greek: ἥκω … τοῦ ποιῆσαι), ut depends on adsum
    **Apply:** `Heb.10.7` la: `adsum: in` → `adsum (in`
    **Apply:** `Heb.10.7` la: `mē,\qt*` → `mē),\qt*`
237. **10:18** (item 135, lines 1) (para) edge: \m → \p; the argument's conclusion after the quotation; NRSVue breaks here
    **Apply:** `Heb.10.18` la: `\m \v 18` → `\p \v 18`
238. **10:24** (item 137, lines 1) (punct) edge: colon → comma, v25 nēve continuing the ut-clause (alternatively . and keep Nēve)
    **Apply:** `Heb.10.24` la: `prōvocēmus:` → `prōvocēmus,`
239. **10:25** (item 138, lines 1) (punct) colon before sed → comma (high); edge: lowercase nēve continuing v24's ut-clause
    **Apply:** `Heb.10.25` la: `Nēve` → `nēve`
240. **10:39** (item 139, lines 1) (para,punct) colon before sed → comma (high); edge: \m → \p, the application to the readers, NRSVue breaks here
    **Apply:** `Heb.10.39` la: `\m \v 39` → `\p \v 39`
241. **11:4** (item 140, lines 1, 2) (punct) no comma before comparative quam; colon → comma before the relative per quam; colon → ; before the coordinated main clause; edge: dropping quam's commas leaves Caīnus Deō side by side
    **Apply:** `Heb.11.4` la: `Abēl,` → `Abēl`
    **Apply:** `Heb.11.4` la: `Caīnus, Deō:` → `Caīnus Deō,`
242. **12:21** (item 142, lines 1) (punct) verse-final colon before no speech (reported) → . since 22 begins a sentence; the cum clause stays a fragment (edge)
    **Apply:** `Heb.12.21` la: `dīxerit:` → `dīxerit.`
243. **13:18** (item 144, lines 1) (para) new section: the writer's own requests; NRSVue breaks here
    **Apply:** `Heb.13.18` la: `\v 18` → `\p \v 18`

## `jas-audit.md`, edge cases

244. **1:15** (item 38, lines 2) (punct) colon → ;; (edge) comma off between subject with bare participle and verb
    **Apply:** `Jas.1.15` la: `perpetrātum,` → `perpetrātum`
245. **2:8** (item 39, lines 1) (para) (edge) para: the argument turns from the scene to the law; NRSVue breaks here
    **Apply:** `Jas.2.8` la: `\v 8` → `\p \v 8`
246. **3:12** (item 40, lines 1) (slip) S (edge): falsam → salsam, long ſ read as f? Greek ἁλυκόν, set against dulcem; Wikisource and text/orig read falsam; 1573 page to check
    **Apply:** `Jas.3.12` la: `falsam` → `salsam`

## `john-audit.md`, edge cases

247. **1:28** (item 438, lines 1) (para) edge para: closing note of the same scene, no turn; NRSVue none (24–28)
    **Apply:** `John.1.28` la: `\p \v 28` → `\v 28`
248. **1:32** (item 439, lines 1) (para punct) colon before speech (hīs verbīs) high; edge para: \p off, the same day's testimony (NRSVue 29–34 one)
    **Apply:** `John.1.32` la: `\p \v 32` → `\v 32`
249. **1:51** (item 441, lines 3) (punct) 2.5 no comma before the infinitive futūrum esse; ut-clause opened; edge: comma off before et joining two objects of videātis
    **Apply:** `John.1.51` la: `videātis,` → `videātis`
250. **2:6** (item 442, lines 1) (para slip) S: stray soft hyphen (U+00AD) inside ternārumve removed (high); edge para: \p off, the jars are part of the same scene (NRSVue none)
    **Apply:** `John.2.6` la: `\p \v 6` → `\v 6`
251. **2:9** (item 443, lines 1) (para punct) 2.4 indirect question marked off (high); edge para: \p off, the tasting continues the scene (NRSVue none)
    **Apply:** `John.2.9` la: `\p \v 9` → `\v 9`
252. **2:15** (item 444, lines 2, 3) (punct) 2.4 ablative absolute marked off; edge: comma moved from after fānō to after bovēs, so the beasts are driven out (Greek τά τε πρόβατα καὶ τοὺς βόας with ἐξέβαλεν), not poured out with the coins
    **Apply:** `John.2.15` la: `fānō,` → `fānō`
    **Apply:** `John.2.15` la: `bovēs` → `bovēs,`
253. **3:11** (item 445, lines 1) (para punct) edge para: break where the exchange turns into discourse (NRSVue 11), speech reopened with “; colon before the explanation cōnfirmō leads up to; relative clause opened (Castellio's comma before et kept)
    **Apply:** `John.3.11` la: `\v 11 Hoc` → `\p \v 11 “Hoc`
254. **3:33** (item 446, lines 1) (punct) edge: Quippe cum (3:34) cannot stand alone as a sentence; . → , so it hangs on cōnsignat
    **Apply:** `John.3.33` la: `cōnsignat.` → `cōnsignat,`
255. **3:34** (item 447, lines 1) (punct) edge: joined to 3:33 (capital off); 2.4 relative clause marked off
    **Apply:** `John.3.34` la: `Quippe` → `quippe`
256. **4:54** (item 449, lines 1) (para) 2.7 merged: the narrator's closing comment on the episode; the NRSVue keeps it in 46–54 (edge)
    **Apply:** `John.4.54` la: `\p \v 54` → `\v 54`
257. **5:19** (item 451, lines 2, 3) (punct, para) 2.7 break: Jesus' discourse begins after the narrative of 16–18 (NRSVue 19); 2.2 colon before the explanation of Illud, the later colon → ; (edge: the colons)
    **Apply:** `John.5.19` la: `cōnfirmō,` → `cōnfirmō:`
    **Apply:** `John.5.19` la: `vīderit:` → `vīderit;`
258. **6:9** (item 452, lines 3) (slip, punct) S (edge): tamen → tam (for so many, Greek εἰς τοσούτους; tamen makes no sense here), though 1573 and Wikisource both print tamen; 2.5 no comma before et joining objects; colon → , before sed
    **Apply:** `John.6.9` la: `tamen` → `tam`
259. **7:41** (item 454, lines 2) (punct) colon → ; between the two parties; verse-final colon → comma, 42 is a quippe cum clause that cannot stand alone
    **Apply:** `John.7.41` la: `negābant:` → `negābant,`
260. **7:42** (item 455, lines 1, 4, 5) (punct) lower case after 41's comma; no comma before acc+inf nor before et sharing it; parenthesis → commas round the relative clause (flag)
    **Apply:** `John.7.42` la: `Quippe` → `quippe`
    **Apply:** `John.7.42` la: `Bēthlehemā (quō` → `Bēthlehemā, quō`
    **Apply:** `John.7.42` la: `Dāvīd)` → `Dāvīd,`
261. **7:45** (item 456, lines 1) (punct, form) indirect question marked off; Pontificēs → pontificēs as 7:32 (edge: capital)
    **Apply:** `John.7.45` la: `Pontificēs` → `pontificēs`
262. **7:49** (item 457, lines 1, 2) (punct) the attribute ignāra lēgis marked off both sides rather than a comma between subject and verb
    **Apply:** `John.7.49` la: `plēbs` → `plēbs,`
    **Apply:** `John.7.49` la: `est.”` → `est.`
263. **7:53** (item 458, lines 1) (para) the bracketed passage begins (NRSVue heading here); edge: leaves 7:53 a one-verse paragraph before 8:1
    **Apply:** `John.7.53` la: `\v 53` → `\p \v 53`
264. **8:28** (item 459, lines 2, 3) (punct) no comma before acc+inf; inner colon → comma (sed … loquī still hangs on intellegētis); verse-final colon → comma, 29 goes on with adesse
    **Apply:** `John.8.28` la: `nihil:` → `nihil,`
    **Apply:** `John.8.28` la: `loquī:` → `loquī,`
265. **8:29** (item 460, lines 1) (punct, form) lower case, the acc+inf of 28 going on; relative clauses marked off; Pater = TR ὁ πατήρ, which SBLGNT omits → bracketed (decision 52)
    **Apply:** `John.8.29` la: `Eumque` → `eumque,`
266. **10:39** (item 462, lines 1, 2) (para,punct) \p inside the verse removed (\p only before \v); sentence closed so v.40 can open a paragraph
    **Apply:** `John.10.39` la: `\p Sed` → `Sed`
    **Apply:** `John.10.39` la: `manū,` → `manū.`
267. **10:40** (item 463, lines 1) (para,punct) paragraph moved here from inside v.39 (new place, as NRSVue); Abiitque begins the sentence
    **Apply:** `John.10.40` la: `\v 40 abiitque` → `\p \v 40 Abiitque`
268. **11:40** (item 464, lines 1) (form) printed Dixi ne: the interrogative -ne (short), joined as Gaffiot writes it (cf. 10:21 potestne); nē with a macron is the affirmative particle
    **Apply:** `John.11.40` la: `“Dīxī nē` → `“Dīxīne`
269. **11:54** (item 465, lines 1) (para) paragraph: new place (withdrawal to Ephraim); NRSVue breaks here
    **Apply:** `John.11.54` la: `\v 54` → `\p \v 54`
270. **13:20** (item 467, lines 1) (punct) relative clauses marked off; colon between the clauses → ; (edge: dīcō, → dīcō: before the saying it announces)
    **Apply:** `John.13.20` la: `dīcō,` → `dīcō:`
271. **14:16** (item 470, lines 2) (slip, punct) S: 1573 prints verè (accented adverb), edited vērō does not trace; vērē. Final . → , since 14:17 is in apposition (1573 lowercase scilicet)
    **Apply:** `John.14.16` la: `maneat.` → `maneat,`
272. **15:26** (item 471, lines 1) (para, punct) verse-final colon; 15:27 begins a sentence → . (edge: \p with “ reopened, the turn to the Spirit's witness, NRSVue's start)
    **Apply:** `John.15.26` la: `\v 26 Cum` → `\p \v 26 “Cum`
273. **16:12** (item 472, lines 1) (para) paragraph: the Spirit of truth's section begins (NRSVue breaks here); speech reopens with “
    **Apply:** `John.16.12` la: `\v 12 Adhūc` → `\p \v 12 “Adhūc`
274. **16:14** (item 473, lines 1) (punct) colon before a causal sīquidem clause → comma
    **Apply:** `John.16.14` la: `inlūstrābit:` → `inlūstrābit,`
275. **16:17** (item 474, lines 2) (punct) flag: one question, internal ? before itemque → comma; no comma before acc. + inf. after dīcit
    **Apply:** `John.16.17` la: `sē?` → `sē,`
276. **16:25** (item 475, lines 1) (punct,para) colon → ; (contrast) [high]; paragraph: closing section on plain speech (NRSVue breaks here), speech reopens with “ [edge]
    **Apply:** `John.16.25` la: `\v 25 Hæc` → `\p \v 25 “Hæc`
277. **16:32** (item 476, lines 1) (punct) colon → ; (corrective quamquam with a main clause)
    **Apply:** `John.16.32` la: `relinquētis:` → `relinquētis;`
278. **17:22** (item 479, lines 1) (punct) relative clause marked off on its left too [edge: Castellio's interlaced order]
    **Apply:** `John.17.22` la: `quoque` → `quoque,`
279. **17:25** (item 480, lines 1) (punct,para) colon → ; (contrast) [high]; paragraph: the prayer's closing address (NRSVue breaks here), “ reopens [edge]
    **Apply:** `John.17.25` la: `\v 25 Pater` → `\p \v 25 “Pater`
280. **18:12** (item 481, lines 1) (punct,para) no commas between the subjects and their verb [high]; paragraph: the arrest and the hearing before Annas (NRSVue breaks here) [edge]
    **Apply:** `John.18.12` la: `\v 12` → `\p \v 12`
281. **18:33** (item 482, lines 1) (punct,para) participle phrase marked off [high]; paragraph: Pilate goes back inside, a new scene (NRSVue breaks here) [edge]
    **Apply:** `John.18.33` la: `\v 33` → `\p \v 33`
282. **18:38** (item 483, lines 1) (punct) ! → ? : a direct question, no exclamatory word (Greek and NRSVue a question) [edge: Castellio's ! may be meant as scorn]
    **Apply:** `John.18.38` la: `vēritās!”` → `vēritās?”`
283. **19:23** (item 486, lines 1) (punct) edge: colon (no explanation or list) → ; before itemque tunicam (or a comma?)
    **Apply:** `John.19.23` la: `ūnam:` → `ūnam;`
284. **19:24** (item 487, lines 2) (punct) no comma before acc+inf; edge: colon before the ut purpose clause → , (no ; or : before a dependent clause); relative quod … habētur marked off
    **Apply:** `John.19.24` la: `esset:` → `esset,`
285. **19:35** (item 488, lines 3) (punct) relative quī vīdit marked off; edge: colon (no explanation) → ;
    **Apply:** `John.19.35` la: `testimōnium:` → `testimōnium;`
286. **20:8** (item 489, lines 1) (punct) edge: colon (no explanation) → ; before vīditque
    **Apply:** `John.20.8` la: `monumentum:` → `monumentum;`
287. **20:31** (item 490, lines 1) (punct) colon before the dependent utque clause → ,; no comma after the bare participle crēdentēs; edge: Deī Fīlium set off as apposition
    **Apply:** `John.20.31` la: `Chrīstum` → `Chrīstum,`
288. **21:9** (item 491, lines 1) (para, punct) no commas in an et … et list; edge: \p (landing, the meal scene; NRSVue breaks here)?
    **Apply:** `John.21.9` la: `\v 9` → `\p \v 9`
289. **21:23** (item 492, lines 1) (punct, quote) dōnec clause marked off; edge: before the quotation, comma before sed and colon before the quoted words (was : sed, “)
    **Apply:** `John.21.23` la: `moritūrum: sed,` → `moritūrum, sed:`

## `luke-audit.md`, edge cases

290. **1:20** (item 442, lines 1) (punct) edge: hoc anticipates the acc.+inf. → colon (explanation); no comma before et joining mūtum/impotem (one fore); comma before dōnec
    **Apply:** `Luke.1.20` la: `habētō,` → `habētō:`
291. **1:23** (item 443, lines 1) (para) edge: break moved to 24 (Post id tempus = new time); NRSVue 21–23 one paragraph, new at 24
    **Apply:** `Luke.1.23` la: `\p \v 23` → `\v 23`
292. **1:24** (item 444, lines 1) (para) edge: new time (Post id tempus); NRSVue breaks here
    **Apply:** `Luke.1.24` la: `\v 24` → `\p \v 24`
293. **1:70** (item 445, lines 1, 2) (punct) edge: paren flag; the quemadmodum clause is an ordinary subordinate clause, marked off by commas, no brackets
    **Apply:** `Luke.1.70` la: `(quemadmodum` → `quemadmodum`
    **Apply:** `Luke.1.70` la: `vātum),` → `vātum,`
294. **2:20** (item 447, lines 1, 2, 3, 4) (punct) edge: participle phrase (with its propter phrase) marked off; relative quæ marked off; et … et without comma; quemadmodum clause marked off
    **Apply:** `Luke.2.20` la: `pāstōrēs` → `pāstōrēs,`
    **Apply:** `Luke.2.20` la: `conlaudantēs,` → `conlaudantēs`
    **Apply:** `Luke.2.20` la: `omnia` → `omnia,`
    **Apply:** `Luke.2.20` la: `audierant, et` → `audierant et,`
295. **2:29** (item 448, lines 1) (punct) edge: v30's Quandoquidem clause has no main clause of its own (Greek ὅτι): . → , and lower case in v30
    **Apply:** `Luke.2.29` la: `placidē.` → `placidē,`
296. **2:30** (item 449, lines 1) (punct) edge: see 2:29 (Quandoquidem → quandoquidem)
    **Apply:** `Luke.2.30` la: `Quandoquidem` → `quandoquidem`
297. **2:49** (item 451, lines 1, 2) (para,punct) answer in the running exchange: no break (NRSVue none); no comma before the acc.+inf.; edge: an continues the question as its alternative after the tag (, “an) rather than . “An
    **Apply:** `Luke.2.49` la: `\p \v 49` → `\v 49`
    **Apply:** `Luke.2.49` la: `iīs. “An nesciēbātis,` → `iīs, “an nesciēbātis`
298. **3:3** (item 452, lines 1) (punct) edge: v4's Quemadmodum clause has no main clause of its own (Greek ὡς continues v3): . → ,
    **Apply:** `Luke.3.3` la: `veniam.` → `veniam,`
299. **3:4** (item 453, lines 1) (punct) edge: see 3:3 (Quemadmodum → quemadmodum)
    **Apply:** `Luke.3.4` la: `Quemadmodum` → `quemadmodum`
300. **3:9** (item 454, lines 1) (punct) edge: the participle phrase is restrictive (every tree that does not bear), so no comma between it and the verb rather than marking it off
    **Apply:** `Luke.3.9` la: `ēdēns,` → `ēdēns`
301. **4:16** (item 456, lines 1, 2) (punct) paren flag: ut-clause in commas, not parentheses
    **Apply:** `Luke.4.16` la: `ingressus (ut` → `ingressus, ut`
    **Apply:** `Luke.4.16` la: `mōs)` → `mōs,`
302. **4:28** (item 458, lines 1) (punct) īrā plēnī marked off both sides, as 4:1 (no lone comma between subject and verb)
    **Apply:** `Luke.4.28` la: `plēnī` → `plēnī,`
303. **4:29** (item 459, lines 1, 2) (punct) paren flag: relative clause in commas, not parentheses
    **Apply:** `Luke.4.29` la: `cacūmen (in` → `cacūmen, in`
    **Apply:** `Luke.4.29` la: `oppidum)` → `oppidum,`
304. **5:2** (item 461, lines 1, 2) (punct) paren flag: relative clause in commas, not parentheses
    **Apply:** `Luke.5.2` la: `stantia (dē` → `stantia, dē`
    **Apply:** `Luke.5.2` la: `lavābant)` → `lavābant,`
305. **6:3** (item 465, lines 1, 2) (punct, para) \p off: answer in a running exchange, NRSVue no break (high); question runs on into 6:4's ut-clause (Greek ends it at 6:4), ? moved there (edge)
    **Apply:** `Luke.6.3` la: `\p \v 3` → `\v 3`
    **Apply:** `Luke.6.3` la: `comitēs?` → `comitēs,`
306. **6:4** (item 466, lines 1, 2) (punct) ut-clause (how) belongs to 6:3's question: lowercase, ? at its end
    **Apply:** `Luke.6.4` la: `Ut` → `ut`
    **Apply:** `Luke.6.4` la: `sacerdōtibus.` → `sacerdōtibus?`
307. **6:21** (item 467, lines 1, 2) (punct) relative clauses marked off (in the Beatitudes' lines)
    **Apply:** `Luke.6.21` la: `21 Beātī quī` → `21 Beātī, quī`
    **Apply:** `Luke.6.21` la: `\q1 Beātī quī` → `\q1 Beātī, quī`
308. **6:25** (item 468, lines 1, 2) (punct) relative clauses marked off (in the woes' lines)
    **Apply:** `Luke.6.25` la: `Væ vōbīs quī plēnī` → `Væ vōbīs, quī plēnī`
    **Apply:** `Luke.6.25` la: `Væ vōbīs quī nunc` → `Væ vōbīs, quī nunc`
309. **7:19** (item 470, lines 1) (punct) edge: comma off between subject/object participle phrase and verb; 2.4 relative marked off
    **Apply:** `Luke.7.19` la: `discipulōrum,` → `discipulōrum`
310. **7:38** (item 471, lines 4) (punct) edge: no comma before et/ac joining infinitives of cœpit; verse-final comma → . (37–39 one sentence of 80 words; 39 a new subject)
    **Apply:** `Luke.7.38` la: `ungere,` → `ungere.`
311. **7:39** (item 472, lines 1, 2) (punct) edge: new sentence after 38 (capital), ablative absolute marked off; 2.4 indirect question marked off
    **Apply:** `Luke.7.39` la: `quō vīsō` → `Quō vīsō,`
    **Apply:** `Luke.7.39` la: `cognōsceret` → `cognōsceret,`
312. **7:47** (item 476, lines 1) (punct) edge: no comma before the accusative and infinitive after habētō; 2.4 comma before quoniam
    **Apply:** `Luke.7.47` la: `habētō,` → `habētō`
313. **8:8** (item 477, lines 1) (para) edge: same scene and speaker, no turn (NRSVue none)
    **Apply:** `Luke.8.8` la: `\p Hæc` → `Hæc`
314. **8:49** (item 484, lines 2) (punct) relative clause marked off; edge: verse-final comma → . before 50's new subject (NRSVue ends the sentence)
    **Apply:** `Luke.8.49` la: `facesseret,` → `facesseret.`
315. **8:50** (item 485, lines 1) (punct) edge: capital after 49's new full stop
    **Apply:** `Luke.8.50` la: `quō` → `Quō`
316. **9:14** (item 487, lines 1) (para,punct) edge: Jesus' order continues the exchange; 2.4 ut clause marked off
    **Apply:** `Luke.9.14` la: `\p Tum` → `Tum`
317. **9:27** (item 490, lines 1) (punct) edge: colon before the accusative and infinitive that Hoc leads up to (no comma before it); 2.4 relative marked off
    **Apply:** `Luke.9.27` la: `dīcō,` → `dīcō:`
318. **12:24** (item 498, lines 1) (punct) contrast after the relative clause: , → ; (edge)
    **Apply:** `Luke.12.24` la: `habent,` → `habent;`
319. **12:39** (item 499, lines 1) (punct, para) indirect question marked off (high); \p at a new illustration, NRSVue 39 (edge)
    **Apply:** `Luke.12.39` la: `\v 39` → `\p \v 39`
320. **12:45** (item 500, lines 3) (punct) no comma before the accusative and infinitive or et/-que joining words; verse-final . → , (the apodosis is 46) (edge: pulsāre epulārīque now unbroken)
    **Apply:** `Luke.12.45` la: `pulsāre, epulārīque,` → `pulsāre epulārīque`
321. **13:11** (item 501, lines 1) (punct) participle phrase with words of its own marked off (edge: attributive)
    **Apply:** `Luke.13.11` la: `mulier` → `mulier,`
322. **13:24** (item 503, lines 1, 2, 3) (para,punct) edge para: answer to 13:23's question, no break (NRSVue none); parenthesis (paren flag) by commas, relative quī marked off
    **Apply:** `Luke.13.24` la: `\p \v 24` → `\v 24`
    **Apply:** `Luke.13.24` la: `multī (ut` → `multī, ut`
    **Apply:** `Luke.13.24` la: `sciātis)` → `sciātis,`
323. **13:34** (item 507, lines 1, 2) (punct) edge: ! moved from the vocative to the exclamation quotiēns … voluistis (NRSVue exclaims there)
    **Apply:** `Luke.13.34` la: `lapidās! Quotiēns` → `lapidās, quotiēns`
    **Apply:** `Luke.13.34` la: `voluistis.` → `voluistis!`
324. **14:10** (item 509, lines 1, 2, 3) (punct) edge: cum and relative clauses marked off (the relative is vēnerit's subject)
    **Apply:** `Luke.14.10` la: `ut` → `ut,`
    **Apply:** `Luke.14.10` la: `vēnerit` → `vēnerit,`
    **Apply:** `Luke.14.10` la: `eōs` → `eōs,`
325. **15:17** (item 510, lines 1) (punct) after-? flag: quam multī exclaims (how many!), ? → !, capital Et (edge: or one exclamation, circumfluunt, et ego famē pereō!)
    **Apply:** `Luke.15.17` la: `circumfluunt? et` → `circumfluunt! Et`
326. **15:18** (item 511, lines 2) (punct) et … et without comma; edge: verse-final colon → , since 15:19 ita, ut is its consequence (as 15:21)
    **Apply:** `Luke.15.18` la: `peccāvī:` → `peccāvī,`
327. **15:19** (item 512, lines 1, 3) (punct) edge: ita lower case after 15:18; dignus, quī; colon before a new command → .
    **Apply:** `Luke.15.19` la: `Ita,` → `ita,`
    **Apply:** `Luke.15.19` la: `fīlius: ūtere` → `fīlius. Ūtere`
328. **17:7** (item 514, lines 1) (para) edge: new parable (servant) after the mustard-seed saying, NRSVue breaks; v6 already left open, so “ reopens
    **Apply:** `Luke.17.7` la: `\v 7 Quis` → `\p \v 7 “Quis`
329. **17:8** (item 515, lines 3) (punct) relative marked off; colon → ; edge: Ac nōn potius … dīcat is a direct question (Greek ends ;), so ? after the closing quote
    **Apply:** `Luke.17.8` la: `tū.’` → `tū’?`
330. **18:11** (item 516, lines 2) (punct) comma after the vocative; edge: colon before aut etiam quālis → , (no finite verb, not an explanation)
    **Apply:** `Luke.18.11` la: `adulterī:` → `adulterī,`
331. **19:17** (item 519, lines 1) (punct) colon after the vocative → ; (edge: or .)
    **Apply:** `Luke.19.17` la: `serve:` → `serve;`
332. **19:26** (item 520, lines 1) (punct) colon after inquit → ; (contrast, not speech; edge)
    **Apply:** `Luke.19.26` la: `inquit:` → `inquit;`
333. **19:29** (item 521, lines 1) (para punct) new place: \p (NRSVue 29; edge, 19:28 left a one-sentence paragraph); relative marked off
    **Apply:** `Luke.19.29` la: `\v 29` → `\p \v 29`
334. **19:38** (item 522, lines 1) (punct) colon → ; between two acclamations (edge)
    **Apply:** `Luke.19.38` la: `Dominī:\qt*` → `Dominī;\qt*`
335. **19:42** (item 523, lines 1) (punct) ō exclaims: colon → ! and capital (edge)
    **Apply:** `Luke.19.42` la: `forent: sed` → `forent! Sed`
336. **19:47** (item 524, lines 1) (para punct) \p: summary turns (NRSVue 47; edge); verse-final colon → . (19:48 Sed begins a sentence)
    **Apply:** `Luke.19.47` la: `\v 47` → `\p \v 47`
337. **20:14** (item 526, lines 2) (punct) no comma between subject and verb (bare ablative absolute); colon → ; (consequence; edge)
    **Apply:** `Luke.20.14` la: `hērēs:` → `hērēs;`
338. **20:20** (item 527, lines 1) (para) new episode (the tribute question): \p, NRSVue 20 (edge)
    **Apply:** `Luke.20.20` la: `\v 20` → `\p \v 20`
339. **20:23** (item 528, lines 2) (punct) participle phrase marked off; colon before the bracket removed so the verse reads without it (edge)
    **Apply:** `Luke.20.23` la: `intellegēns:` → `intellegēns,`
340. **20:46** (item 529, lines 1, 2, 3) (punct) no commas in the et … et list; verse-final colon → . (20:47 Quī begins a sentence; edge)
    **Apply:** `Luke.20.46` la: `salūtātiōnēs,` → `salūtātiōnēs`
    **Apply:** `Luke.20.46` la: `sessiōnēs,` → `sessiōnēs`
    **Apply:** `Luke.20.46` la: `amant:` → `amant.`
341. **21:3** (item 530, lines 1) (punct) no comma before acc. + inf.; colon since Hoc leads up to it (edge: or no stop)
    **Apply:** `Luke.21.3` la: `dīcō,` → `dīcō:`
342. **21:12** (item 533, lines 1) (para quote) new section (persecutions before the end): \p reopened with “, NRSVue 12 (edge); verse-final colon → . (21:13 Id quod begins a sentence)
    **Apply:** `Luke.21.12` la: `\v 12 Sed` → `\p \v 12 “Sed`
343. **21:32** (item 535, lines 1) (punct) no comma before acc. + inf.; colon as in 21:3 (edge)
    **Apply:** `Luke.21.32` la: `cōnfirmō,` → `cōnfirmō:`
344. **21:37** (item 536, lines 1) (para punct) the discourse ends, narrative summary: \p (NRSVue 37; edge); colon → ; (contrast)
    **Apply:** `Luke.21.37` la: `\v 37` → `\p \v 37`
345. **22:8** (item 537, lines 1) (form) pascha → Pascha as in 22:1, 7, 11, 13 (edge: Castellio may print lowercase)
    **Apply:** `Luke.22.8` la: `pascha,` → `Pascha,`
346. **22:16** (item 538, lines 1) (punct) comma before acc. + inf. → colon, hoc anticipating it (edge: or no stop)
    **Apply:** `Luke.22.16` la: `habētōte,` → `habētōte:`
347. **22:27** (item 539, lines 1, 2) (punct) capitals after ? (edge: Quī accumbit … could instead join the first question with a comma, as the Greek)
    **Apply:** `Luke.22.27` la: `quī accumbit,` → `Quī accumbit,`
    **Apply:** `Luke.22.27` la: `nōnne` → `Nōnne`
348. **22:35** (item 541, lines 1) (para) new turn (Cēterum, new topic after Peter's exchange); NRSVue breaks here (edge)
    **Apply:** `Luke.22.35` la: `\v 35` → `\p \v 35`
349. **22:64** (item 542, lines 1, 2) (punct) indirect question marked off (edge: quis sit quī may read as one phrase)
    **Apply:** `Luke.22.64` la: `“Dīvīnā` → `“Dīvīnā,`
    **Apply:** `Luke.22.64` la: `sit quī` → `sit, quī`
350. **23:8** (item 543, lines 2, 3) (punct) ablative absolute marked off; parentheses → commas round the quod clause (edge: the parentheses could stay)
    **Apply:** `Luke.23.8` la: `cuperet (quod` → `cuperet, quod`
    **Apply:** `Luke.23.8` la: `audiēbat)` → `audiēbat,`
351. **23:30** (item 544, lines 1, 2) (punct) colon before each quotation (edge: Castellio's commas may stay in so short a frame)
    **Apply:** `Luke.23.30` la: `montibus,` → `montibus:`
    **Apply:** `Luke.23.30` la: `collibus,` → `collibus:`
352. **23:39** (item 546, lines 1, 2) (slip,para) S: subject ūnus and dīcēns singular, Greek ἐβλασφήμει; 1573 and Wikisource maledicebant (edge: 1573 prints it); new paragraph for the thieves' exchange, as the NRSVue (edge)
    **Apply:** `Luke.23.39` la: `\v 39` → `\p \v 39`
    **Apply:** `Luke.23.39` la: `maledīcēbant,` → `maledīcēbat,`
353. **23:48** (item 548, lines 1, 2) (punct) relative clause and participle phrase marked off (edge: heavy; quæ facta forent is the object)
    **Apply:** `Luke.23.48` la: `videntēs` → `videntēs,`
    **Apply:** `Luke.23.48` la: `pectora` → `pectora,`
354. **24:5** (item 550, lines 2) (punct) no comma before et joining the two participles; capital after ? (edge: Castellio splits the one Greek question; could be one: Quid quæritis vīventem inter mortuōs?)
    **Apply:** `Luke.24.5` la: `vīventem` → `Vīventem`
355. **24:22** (item 551, lines 1) (punct) colon → ; before the connecting relative (edge: or . Quæ)
    **Apply:** `Luke.24.22` la: `nōs:` → `nōs;`
356. **24:44** (item 552, lines 1) (punct,para) relative clause marked off; no commas before -que/et in the list; new paragraph (a new speech, NRSVue breaks here) (edge)
    **Apply:** `Luke.24.44` la: `\v 44` → `\p \v 44`

## `mark-audit.md`, edge cases

357. **1:24** (item 304, lines 1) (punct) edge: 2.1 exclamation after an interjection that opens a sentence (Heu!), 2.5 capital after it; high: 2.4 comma before the indirect question quis sīs
    **Apply:** `Mark.1.24` la: `“Heu, quid` → `“Heu! Quid`
358. **5:11** (item 305, lines 1) (para,punct) edge: \p off (same exchange, v12 the demons ask again; NRSVue none); relative clause marked off
    **Apply:** `Mark.5.11` la: `\p \v 11` → `\v 11`
359. **5:32** (item 306, lines 1) (para) edge: \p off, same exchange 30–34 (NRSVue none)
    **Apply:** `Mark.5.32` la: `\p \v 32` → `\v 32`
360. **5:40** (item 308, lines 1) (para,punct) edge: mid-verse \p off, same scene (NRSVue none); ubi clause opened
    **Apply:** `Mark.5.40` la: `\p Ipse,` → `Ipse,`
361. **5:42** (item 309, lines 1) (punct) edge: unde begins a new clause after the parenthesis; ; added
    **Apply:** `Mark.5.42` la: `duodecim)` → `duodecim);`
362. **6:6** (item 310, lines 1) (para,punct) edge: \p moved to 6b where the Latin turns (NRSVue there); verse-final colon → .
    **Apply:** `Mark.6.6` la: `īnfīdentiam.` → `īnfīdentiam. \p`
363. **6:7** (item 311, lines 1) (para,punct) edge: \p moved to 6b; verse-final colon → . (v8 begins a sentence)
    **Apply:** `Mark.6.7` la: `\p \v 7` → `\v 7`
364. **6:17** (item 312, lines 1) (para,punct) edge: \p where the story turns back to John's arrest (NRSVue there); detached apposition marked off
    **Apply:** `Mark.6.17` la: `\v 17` → `\p \v 17`
365. **6:19** (item 313, lines 2) (punct) colon → ; (contrast); edge: verse end . → , since v20 is a proptereā quod clause with no main verb
    **Apply:** `Mark.6.19` la: `poterat.` → `poterat,`
366. **6:20** (item 314, lines 1, 3) (punct,note) edge: lower case, continues v19; no comma before atque joining two adjectives; R note (TR ἐποίει: Herod obeyed John in many things, older text: much perplexed)
    **Apply:** `Mark.6.20` la: `Proptereā` → `proptereā`
    **Apply:** `Mark.6.20` la: `auscultābat,` → `auscultābat\f + \fr 6:20 \ft Cōdicēs antīquiōrēs habent πολλὰ ἠπόρει, ‘multum hæsitābat’.\f*,`
367. **6:47** (item 315, lines 1) (para) edge: \p at the new time (evening), NRSVue there
    **Apply:** `Mark.6.47` la: `\v 47` → `\p \v 47`
368. **6:54** (item 316, lines 1, 2) (punct) edge: comma off the bare participle appulsī; ablative absolute marked off
    **Apply:** `Mark.6.54` la: `appulsī,` → `appulsī`
    **Apply:** `Mark.6.54` la: `incolæ` → `incolæ,`
369. **7:4** (item 317, lines 1) (punct) edge: colon before the list; no commas in et … et list
    **Apply:** `Mark.7.4` la: `accēpērunt,` → `accēpērunt:`
370. **7:9** (item 318, lines 1) (para) edge: a new speech (inquit; Greek Καὶ ἔλεγεν), NRSVue breaks here
    **Apply:** `Mark.7.9` la: `\v 9` → `\p \v 9`
371. **7:18** (item 319, lines 2) (punct) no comma before acc. + inf.; relative clause marked off; edge: ? → , since the question runs on through v19's utpote cum clause
    **Apply:** `Mark.7.18` la: `coinquināre?` → `coinquināre,`
372. **7:19** (item 320, lines 1, 2) (punct,note) edge: lower case and ? (the question of v18 ends here); R note: TR καθαρίζον (the body purges the food), older text Jesus declares all foods clean, a point of teaching
    **Apply:** `Mark.7.19` la: `Utpote` → `utpote`
    **Apply:** `Mark.7.19` la: `cibōs.”` → `cibōs\f + \fr 7:19 \ft Cōdicēs antīquiōrēs habent καθαρίζων, ‘pūrōs dēclārāns’ (Jēsūs).\f*?”`
373. **8:11** (item 321, lines 1) (punct) comma off the participle phrase, not between subject and verb (edge: comma moved)
    **Apply:** `Mark.8.11` la: `profectī Pharisæī,` → `profectī, Pharisæī`
374. **8:17** (item 322, lines 2) (punct) ablative absolute marked off, no comma subject–verb; capital after ? (Adhūc); edge: "Quid cōgitātis? vōs nōn habēre pānēs?" joined as one question (acc. + inf. cannot stand alone; Greek one question)
    **Apply:** `Mark.8.17` la: `cōgitātis?` → `cōgitātis`
375. **9:9** (item 324, lines 1) (para) new place (coming down the mountain) and new talk; NRSVue breaks here; edge: no break at present
    **Apply:** `Mark.9.9` la: `\v 9` → `\p \v 9`
376. **10:14** (item 329, lines 1) (punct) no comma between subject and verb (edge: removes Castellio's comma after Jēsūs)
    **Apply:** `Mark.10.14` la: `Jēsūs,` → `Jēsūs`
377. **10:21** (item 330, lines 2) (punct) participle phrase marked off; colon → ; ; edge: relative quidquid habēs marked off
    **Apply:** `Mark.10.21` la: `vēnditum` → `vēnditum,`
378. **10:27** (item 331, lines 1) (punct) participle phrase marked off, no comma between subject and verb (edge: comma moved)
    **Apply:** `Mark.10.27` la: `eōs Jēsūs,` → `eōs, Jēsūs`
379. **10:38** (item 333, lines 2) (punct) indirect question marked off; edge: the two infinitives on one Potestis joined as one question (lower-case et after ? otherwise needs a capital)
    **Apply:** `Mark.10.38` la: `sum?` → `sum,`
380. **10:41** (item 334, lines 1) (para) the ten's anger turns the scene to a new teaching; NRSVue breaks here; edge: no break at present
    **Apply:** `Mark.10.41` la: `\v 41` → `\p \v 41`
381. **11:4** (item 335, lines 1, 2) (punct) participle phrases marked off as one, comma before et dropped
    **Apply:** `Mark.11.4` la: `illī profectī,` → `illī, profectī`
    **Apply:** `Mark.11.4` la: `nactī` → `nactī,`
382. **11:23** (item 337, lines 1) (punct) Hoc … cōnfirmō leads up to what follows: comma → colon; verse-final colon → . (11:24 begins a sentence)
    **Apply:** `Mark.11.23` la: `cōnfirmō,` → `cōnfirmō:`
383. **12:15** (item 338, lines 2) (punct) no comma before an (high); new sentence after the tag inquit iīs (edge)
    **Apply:** `Mark.12.15` la: `iīs, “adferte` → `iīs. “Adferte`
384. **12:23** (item 339, lines 1) (punct) ? before the dependent cum clause → , (one question)
    **Apply:** `Mark.12.23` la: `uxor?` → `uxor,`
385. **12:26** (item 340, lines 1, 4) (punct) no commas in an et … et list (high); quotation inside the question: ? moved after it, colon before it (edge)
    **Apply:** `Mark.12.26` la: `Deus?` → `Deus:`
    **Apply:** `Mark.12.26` la: `Jācōbī.’\qt*` → `Jācōbī’?\qt*`
386. **12:33** (item 342, lines 1) (punct) no comma before nec nōn joining the infinitives, none between the infinitive subject and plūs est
    **Apply:** `Mark.12.33` la: `amāre, nec` → `amāre nec`
387. **13:3** (item 343, lines 1) (para,punct) new place and scene (Mount of Olives; NRSVue breaks): \p (edge); et … et list without commas (high)
    **Apply:** `Mark.13.3` la: `\v 3` → `\p \v 3`
388. **13:14** (item 346, lines 1, 2) (punct) ubi clause and the relative in the parenthesis marked off
    **Apply:** `Mark.13.14` la: `vidēbitis` → `vidēbitis,`
    **Apply:** `Mark.13.14` la: `legit` → `legit,`
389. **13:17** (item 347, lines 2) (punct) no comma before et (high); hei exclaims like vae: . → ! (edge)
    **Apply:** `Mark.13.17` la: `tempore.` → `tempore!`
390. **13:30** (item 348, lines 1) (punct) no comma before accusative and infinitive; Hoc leads up to it: colon (as 11:23)
    **Apply:** `Mark.13.30` la: `cōnfirmō,` → `cōnfirmō:`
391. **13:35** (item 350, lines 6) (punct) colon → ;; indirect question marked off; no comma before an; verse-final colon → , before the dependent nē clause of 13:36
    **Apply:** `Mark.13.35` la: `māne:` → `māne,`
392. **14:8** (item 352, lines 1) (punct) colon → ; (second clause not led up to by the first)
    **Apply:** `Mark.14.8` la: `fēcit:` → `fēcit;`
393. **14:16** (item 353, lines 2) (punct) no comma subject/verb; colon → , (two verbs one subject); relative clause marked off
    **Apply:** `Mark.14.16` la: `urbem:` → `urbem,`
394. **14:22** (item 354, lines 1) (punct,para) new scene (the bread), NRSVue breaks here; comma splice → ;
    **Apply:** `Mark.14.22` la: `\v 22` → `\p \v 22`
395. **14:41** (item 355, lines 1, 2) (punct) comma splices between main clauses → ;
    **Apply:** `Mark.14.41` la: `est,` → `est;`
    **Apply:** `Mark.14.41` la: `hōra,` → `hōra;`
396. **14:65** (item 356, lines 1) (punct,quote) colon before the speech, ; after it (new subject)
    **Apply:** `Mark.14.65` la: `dīcere, “Dīvīnā”:` → `dīcere: “Dīvīnā”;`
397. **15:40** (item 358, lines 1, 2, 3, 4) (punct,para) the Latin turns to the women watching, NRSVue breaks; no commas in an et … et list
    **Apply:** `Mark.15.40` la: `\v 40` → `\p \v 40`
    **Apply:** `Mark.15.40` la: `Magdalēna,` → `Magdalēna`
    **Apply:** `Mark.15.40` la: `minōris,` → `minōris`
    **Apply:** `Mark.15.40` la: `māter,` → `māter`
398. **15:44** (item 359, lines 1) (punct) participle phrase and sī-clause marked off (many commas)
    **Apply:** `Mark.15.44` la: `Pīlātus mīrātus` → `Pīlātus, mīrātus,`
399. **16:17** (item 360, lines 2, 3) (punct) relative clause marked off; colon before the list kept, its items separated by ; (list runs on into v18)
    **Apply:** `Mark.16.17` la: `ējicient:` → `ējicient;`
    **Apply:** `Mark.16.17` la: `novīs:` → `novīs;`
400. **16:18** (item 361, lines 1, 2) (punct) list items (from 17) separated by ; , so lower-case serpentēs
    **Apply:** `Mark.16.18` la: `Serpentēs tollent:` → `serpentēs tollent;`
    **Apply:** `Mark.16.18` la: `nocēbit:` → `nocēbit;`

## `matt-audit.md`, edge cases

401. **3:10** (item 345, lines 1) (punct) participle phrase marked off both sides (edge: it restricts arbor omnis; or drop the comma instead)
    **Apply:** `Matt.3.10` la: `omnis` → `omnis,`
402. **4:17** (item 349, lines 2) (punct) no comma before et joining infinitives (high); comma → ; between main clauses (edge)
    **Apply:** `Matt.4.17` la: `vōs,` → `vōs;`
403. **5:12** (item 352, lines 1) (punct) comma → ; between main clauses (Greek ·)
    **Apply:** `Matt.5.12` la: `est,` → `est;`
404. **5:21** (item 353, lines 1, 2) (quote punct) the second part is reported (accusative and infinitive): close the quotation after occīditō; relative quī occīderit marked off
    **Apply:** `Matt.5.21` la: `occīditō,\qt* quod` → `occīditō,’\qt* quod,`
    **Apply:** `Matt.5.21` la: `jūdiciō.’` → `jūdiciō.`
405. **6:1** (item 354, lines 1) (punct) comma → ; before the main clause aliōquī … (Greek ·)
    **Apply:** `Matt.6.1` la: `ostentātiōnem,` → `ostentātiōnem;`
406. **6:23** (item 356, lines 1) (punct) quantæ = how great!: ? → ! (SBLGNT no question; NRSVue exclaims)
    **Apply:** `Matt.6.23` la: `tenebræ?` → `tenebræ!`
407. **7:9** (item 359, lines 1) (para,quote) para: 9–11 argue 7–8 (one unit, NRSVue no break); “ goes with the \p
    **Apply:** `Matt.7.9` la: `\p \v 9 “Jam` → `\v 9 Jam`
408. **7:12** (item 360, lines 1) (para,quote,punct) para: igitur sums up the teaching (NRSVue breaks here); 2.4 ut-clause completing vultis marked off
    **Apply:** `Matt.7.12` la: `\v 12 Quidquid` → `\p \v 12 “Quidquid`
409. **8:10** (item 362, lines 2) (punct) no comma between subject and verb (mīrātus alone); edge: no comma before acc.+inf., colon after proleptic hoc
    **Apply:** `Matt.8.10` la: `cōnfirmō,` → `cōnfirmō:`
410. **8:11** (item 363, lines 1) (punct) edge: no comma before acc.+inf.; colon after sīc, which leads up to it
    **Apply:** `Matt.8.11` la: `habētōte,` → `habētōte:`
411. **9:16** (item 364, lines 1) (para,quote) para: the same answer goes on (NRSVue no break); “ goes with the \p
    **Apply:** `Matt.9.16` la: `\p \v 16 “Neque` → `\v 16 Neque`
412. **10:3** (item 366, lines 1) (slip,punct) S: stray soft hyphen (U+00AD) inside cognōminātus; no comma before et joining the pair (edge)
    **Apply:** `Matt.10.3` la: `Alphæī,` → `Alphæī`
413. **10:15** (item 368, lines 1) (punct) colon before the statement hoc leads up to (edge); no comma before comparative quam
    **Apply:** `Matt.10.15` la: `habēte,` → `habēte:`
414. **10:23** (item 369, lines 1) (punct) colon before the statement Hoc leads up to (edge, as 10:15)
    **Apply:** `Matt.10.23` la: `cōnfirmō,` → `cōnfirmō:`
415. **11:2** (item 370, lines 1) (note) note removed? TR δύο, older codices διὰ: a number, not the story (edge)
    **Apply:** `Matt.11.2` la: `duōs\f + \fr 11:2 \ft Cōdicēs antīquiōrēs habent διὰ τῶν μαθητῶν αὐτοῦ, ‘per discipulōs suōs’.\f*,` → `duōs,`
416. **11:3** (item 371, lines 1) (punct) relative clause marked off (comma before an only as its close; edge)
    **Apply:** `Matt.11.3` la: `es quī` → `es, quī`
417. **11:22** (item 372, lines 1) (punct) colon before what sīc leads up to (edge); no comma before comparative quam
    **Apply:** `Matt.11.22` la: `habētōte,` → `habētōte:`
418. **12:10** (item 374, lines 2, 3) (punct,quote) cum clause marked off (high); flag: direct question (indicative licet) in narrative takes “…”, capital An (edge)
    **Apply:** `Matt.12.10` la: `‘an` → `“An`
    **Apply:** `Matt.12.10` la: `licet?’` → `licet?”`
419. **12:25** (item 375, lines 1, 2, 3) (punct) participle phrases marked off both sides, no lone comma between subject and verb (edge: or none, as attributive)
    **Apply:** `Matt.12.25` la: `intellegēns Jēsūs,` → `intellegēns, Jēsūs`
    **Apply:** `Matt.12.25` la: `rēgnum` → `rēgnum,`
    **Apply:** `Matt.12.25` la: `familia` → `familia,`
420. **12:44** (item 376, lines 1) (punct) Postquam … ubi … has no main clause; it runs into 12:45 vādit (edge)
    **Apply:** `Matt.12.44` la: `nancīscitur.` → `nancīscitur,`
421. **12:45** (item 377, lines 1) (punct) main clause of 12:44's Postquam (edge, with 12:44)
    **Apply:** `Matt.12.45` la: `Vādit` → `vādit`
422. **13:38** (item 381, lines 1) (punct) no comma between subject and verb (edge: Castellio's comma marks the resumption)
    **Apply:** `Matt.13.38` la: `sēmen,` → `sēmen`
423. **13:47** (item 382, lines 1) (punct) ēverriculō … colligentī is the dative after simile, not an ablative absolute: its commas off (edge)
    **Apply:** `Matt.13.47` la: `rēgnum,` → `rēgnum`
424. **14:13** (item 383, lines 2) (punct) comma closes the ablative absolute; new subject and action after seorsum: , → . (edge: ; possible)
    **Apply:** `Matt.14.13` la: `seorsum, quō` → `seorsum. Quō`
425. **16:1** (item 384, lines 1) (punct) no comma between subject and verb (edge: or mark off the participle, Tum, eum adgressī, …)
    **Apply:** `Matt.16.1` la: `Saddūcæī,` → `Saddūcæī`
426. **17:6** (item 386, lines 1) (punct) no comma between subject and verb (edge: participle phrase contains the subject)
    **Apply:** `Matt.17.6` la: `discipulī,` → `discipulī`
427. **17:17** (item 387, lines 1) (punct) exclamation with ō: . → ! (edge: also a vocative)
    **Apply:** `Matt.17.17` la: `nātiō.` → `nātiō!`
428. **17:19** (item 388, lines 1) (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.17.19` la: `seorsum,` → `seorsum`
429. **18:27** (item 389, lines 1) (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.18.27` la: `dominus,` → `dominus`
430. **18:31** (item 390, lines 1) (punct) no comma between subject and verb (edge, as 16.1)
    **Apply:** `Matt.18.31` la: `cōnservī,` → `cōnservī`
431. **18:34** (item 391, lines 1) (punct) dōnec clause marked off (high); subject–verb comma dropped (edge, as 16.1)
    **Apply:** `Matt.18.34` la: `dominus,` → `dominus`
432. **19:5** (item 393, lines 1) (punct) the direct question begun 19:4 (Nōn lēgistis …) ends with ?, Greek ;
    **Apply:** `Matt.19.5` la: `carō.’\qt*` → `carō’\qt*?`
433. **19:18** (item 394, lines 1, 2) (quote) quoted commandments in ‘…’ as at 19:5; Illa leads into them: inquit, not inquit.
    **Apply:** `Matt.19.18` la: `inquit.` → `inquit,`
    **Apply:** `Matt.19.18` la: `Nē occīditō.` → `‘Nē occīditō.`
434. **19:19** (item 395, lines 1) (quote) closes the ‘…’ opened at 19:18
    **Apply:** `Matt.19.19` la: `dīligitō.\qt*”` → `dīligitō.’\qt*”`
435. **20:1** (item 396, lines 1) (punct) no comma before comparative ac after perinde (as before comparative quam)
    **Apply:** `Matt.20.1` la: `rēgnō,` → `rēgnō`
436. **20:27** (item 397, lines 1) (punct) dash → comma before sīcut (20:28)
    **Apply:** `Matt.20.27` la: `vester—` → `vester,`
437. **21:32** (item 399, lines 1) (punct) quod … nōn mūtāstis is a new main clause (connecting relative): comma → ;
    **Apply:** `Matt.21.32` la: `crēdiderint,` → `crēdiderint;`
438. **21:45** (item 400, lines 1) (para) the narrative turns after the parable's close at 21:44; NRSVue breaks
    **Apply:** `Matt.21.45` la: `\v 45` → `\p \v 45`
439. **22:4** (item 401, lines 1) (punct) the command veniant is a new main clause: comma → ;
    **Apply:** `Matt.22.4` la: `parāta,` → `parāta;`
440. **22:11** (item 402, lines 1) (para,quote) new scene (the king's inspection), NRSVue breaks here; speech reopens with “
    **Apply:** `Matt.22.11` la: `\v 11 Ingressus` → `\p \v 11 “Ingressus`
441. **23:37** (item 405, lines 1) (punct) quotiēns = how often!: . → ! (Greek and NRSVue ask or exclaim)
    **Apply:** `Matt.23.37` la: `nōluistis.` → `nōluistis!`
442. **24:2** (item 407, lines 1) (punct) hoc leads up to the accusative and infinitive: comma → colon; ut clause completing fore marked off
    **Apply:** `Matt.24.2` la: `cōnfirmō, fore` → `cōnfirmō: fore,`
443. **24:19** (item 408, lines 2) (punct) hei exclaims: . → !; no comma before et joining two datives
    **Apply:** `Matt.24.19` la: `tempore.` → `tempore!`
444. **24:24** (item 409, lines 2, 3) (punct) no comma before -que joining two subjects; parenthesis → commas (a sī clause inside the ut clause)
    **Apply:** `Matt.24.24` la: `dēcipiantur (sī` → `dēcipiantur, sī`
    **Apply:** `Matt.24.24` la: `posset)` → `posset,`
445. **24:34** (item 410, lines 1) (punct) hoc leads up to the accusative and infinitive: comma → colon (as 24:2)
    **Apply:** `Matt.24.34` la: `cōnfirmō,` → `cōnfirmō:`
446. **25:26** (item 413, lines 1) (punct) no ! after a vocative (edge: ! → , since the cum clause runs into dēbuistī 25:27; or . with Cum); no comma before acc. + inf. after scīrēs; ubi clauses marked off
    **Apply:** `Matt.25.26` la: `serve! Cum scīrēs,` → `serve, cum scīrēs`
447. **26:3** (item 414, lines 1) (para punct) no comma before et joining subjects that share coiērunt (the comma after populī went with them); edge: \p, the scene turns from Jesus' words to the plot (NRSVue breaks here)
    **Apply:** `Matt.26.3` la: `\v 3` → `\p \v 3`
448. **26:73** (item 415, lines 1, 2) (punct) edge: headless relative quī aderant (the subject) marked off, as 25:10
    **Apply:** `Matt.26.73` la: `post` → `post,`
    **Apply:** `Matt.26.73` la: `aderant` → `aderant,`
449. **27:55** (item 417, lines 1) (para) new subject (the women watching); NRSVue breaks here
    **Apply:** `Matt.27.55` la: `\v 55` → `\p \v 55`

## `phil-audit.md`, edge cases

450. **1:7** (item 44, lines 4, 5) (punct) 2.5 no comma before acc.+inf. (æquum est mē … sentīre); et … et list; edge: colon → , before the resumptive vōs omnēs; inquam marked off
    **Apply:** `Phil.1.7` la: `cōnfirmātiōne:` → `cōnfirmātiōne,`
    **Apply:** `Phil.1.7` la: `omnēs` → `omnēs,`
451. **1:21** (item 45, lines 1) (para) 2.6 Nam continues the thought; NRSVue no break; remove \p
    **Apply:** `Phil.1.21` la: `\p \v 21` → `\v 21`
452. **2:5** (item 46, lines 1) (para) 2.6 Nam continues the exhortation of 1–4; NRSVue no break; remove \p
    **Apply:** `Phil.2.5` la: `\p \v 5` → `\v 5`
453. **2:25** (item 50, lines 4) (punct) 2.5 no comma before acc.+inf., before -que and et joining nouns; edge: verse-final . → , (v. 26 Quandoquidem is subordinate)
    **Apply:** `Phil.2.25` la: `mittere.` → `mittere,`
454. **2:26** (item 51, lines 1) (punct) 2.1 edge: lower case, the quandoquidem-clause depends on v. 25 (Greek ἐπειδή after a comma)
    **Apply:** `Phil.2.26` la: `Quandoquidem` → `quandoquidem`
455. **2:27** (item 52, lines 1) (punct) 2.2 edge: colon → , (an extension, not an explanation)
    **Apply:** `Phil.2.27` la: `est:` → `est,`
456. **4:2** (item 55, lines 1) (para) 2.6 new section: the appeal to Euodia and Syntyche after the closing charge of v. 1; NRSVue breaks
    **Apply:** `Phil.4.2` la: `\v 2` → `\p \v 2`
457. **4:10** (item 56, lines 1) (punct) 2.2 edge: colon → , before the tametsī-clause (dependent; no ; allowed)
    **Apply:** `Phil.4.10` la: `cūra:` → `cūra,`
458. **4:18** (item 57, lines 1) (punct) 2.2 edge: colon → ; (an intensification, not an explanation)
    **Apply:** `Phil.4.18` la: `abundō:` → `abundō;`

## `phlm-audit.md`, edge cases

459. **1:15** (item 12, lines 1) (punct) edge: colon → comma, 1:16 continues the sentence (or keep the colon as explanation, lowercase nōn)
    **Apply:** `Phlm.1.15` la: `æternum:` → `æternum,`
460. **1:16** (item 13, lines 1) (punct) edge: lowercase, continues 1:15
    **Apply:** `Phlm.1.16` la: `Nōn` → `nōn`

## `rev-audit.md`, edge cases

461. **1:3** (item 193, lines 1) (para,punct) edge (para): the beatitude turns from the title, NRSVue breaks; colon before nam → ;
    **Apply:** `Rev.1.3` la: `\v 3` → `\p \v 3`
462. **1:6** (item 194, lines 1) (punct) edge: colon before Āmēn (no speech, list or explanation) → . ; note kept
    **Apply:** `Rev.1.6` la: `sæcula:` → `sæcula.`
463. **1:7** (item 195, lines 1) (para) edge: the oracle of his coming turns from the doxology; NRSVue breaks
    **Apply:** `Rev.1.7` la: `\v 7` → `\p \v 7`
464. **2:9** (item 196, lines 1, 2) (punct) edge (paren flag): the cum-clause marked off by commas instead of parentheses
    **Apply:** `Rev.2.9` la: `pauperiem (cum` → `pauperiem, cum`
    **Apply:** `Rev.2.9` la: `sīs)` → `sīs,`
465. **4:1** (item 197, lines 1, 2) (punct) edge (paren flag): the relative clause marked off by commas instead of parentheses, its perinde ac sī clause by commas both sides
    **Apply:** `Rev.4.1` la: `prīma (quam` → `prīma, quam,`
    **Apply:** `Rev.4.1` la: `audieram)` → `audieram,`
466. **5:6** (item 198, lines 1) (para,punct) new sighting (the Lamb), NRSVue breaks here; no comma between subject and verb (ego aspiciēns animadvertī, as 6:2), before et/-que joining words (soliī et; cornua septemque)
    **Apply:** `Rev.5.6` la: `\v 6` → `\p \v 6`
467. **7:16** (item 202, lines 1) (punct) verse-final colon: 17's quoniam clause depends on 16 (no main clause of its own) → ,
    **Apply:** `Rev.7.16` la: `feriet:` → `feriet,`
468. **7:17** (item 203, lines 1) (punct) quoniam lower case, continuing 16's sentence
    **Apply:** `Rev.7.17` la: `Quoniam` → `quoniam`
469. **8:3** (item 204, lines 1) (para,punct) edge: a new figure (the angel at the altar), NRSVue breaks; verse-final colon → .
    **Apply:** `Rev.8.3` la: `\v 3` → `\p \v 3`
470. **8:10** (item 205, lines 1, 3) (para,form,punct) third trumpet, NRSVue breaks; dēlāpsa → dēlāpsā (ablative absolute with quā, main verb conversa est in 11); no comma before et joining phrases; edge: verse-final colon dropped, the sentence running into 11's parenthesis
    **Apply:** `Rev.8.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Rev.8.10` la: `dēlāpsa:` → `dēlāpsā`
471. **8:11** (item 206, lines 1, 2) (punct) paren flag: parenthesis inside the sentence, est lower case, the ablative absolute's comma after it; edge: or commas instead of parentheses
    **Apply:** `Rev.8.11` la: `(Est` → `(est`
    **Apply:** `Rev.8.11` la: `Absinthium)` → `Absinthium),`
472. **9:7** (item 208, lines 1) (para,punct) edge para: the Latin turns from the plague to the locusts' description (NRSVue breaks here; 9:1–12 near 250 words); colon → ;
    **Apply:** `Rev.9.7` la: `\v 7` → `\p \v 7`
473. **9:19** (item 209, lines 1) (punct) edge: colon → , before the subordinate sīquidem clause (or keep as explanation?)
    **Apply:** `Rev.9.19` la: `erat:` → `erat,`
474. **9:20** (item 210, lines 1) (para,punct) edge para: the Latin turns to the survivors' response (NRSVue breaks here); no comma before et (one verb) or in the nec … nec list; verse-final colon → . (9:21 Nec begins a sentence)
    **Apply:** `Rev.9.20` la: `\v 20` → `\p \v 20`
475. **11:11** (item 213, lines 1) (para) edge para: a new time and turn (Vērum post diēs …), NRSVue breaks here
    **Apply:** `Rev.11.11` la: `\v 11` → `\p \v 11`
476. **11:19** (item 214, lines 1) (para,punct) edge para: \m → \p, a new vision (temple opened), NRSVue breaks here; no commas in the et … et list
    **Apply:** `Rev.11.19` la: `\m \v 19` → `\p \v 19`
477. **13:16** (item 215, lines 1, 2) (para,punct) edge: \p off (same scene, second beast's acts go on; NRSVue no break); verse-final colon → , (ut … nēve continues in 13:17)
    **Apply:** `Rev.13.16` la: `\p \v 16` → `\v 16`
    **Apply:** `Rev.13.16` la: `inūreret:` → `inūreret,`
478. **14:12** (item 216, lines 1) (para,punct) edge: \p added (the angel's speech ends, the narrator comments; NRSVue breaks); colon → ; ; no comma before -que joining two objects
    **Apply:** `Rev.14.12` la: `\v 12` → `\p \v 12`
479. **14:13** (item 217, lines 2, 3) (punct,quote) colon before the quotation to be written; edge: parenthesis (adfirmat Spīritus) set off with commas as inquit; comma before et joining clauses with their own subjects
    **Apply:** `Rev.14.13` la: `deinceps (adfirmat Spīritus)` → `deinceps, adfirmat Spīritus,`
    **Apply:** `Rev.14.13` la: `labōribus` → `labōribus,`
480. **15:2** (item 218, lines 1) (para) edge: \p added (a new sight after 15:1's heading sign; NRSVue breaks)
    **Apply:** `Rev.15.2` la: `\v 2` → `\p \v 2`
481. **15:5** (item 219, lines 1) (punct) edge: . → , since 15:6 et … prōdīre angelōs is a second accusative and infinitive on vīdī
    **Apply:** `Rev.15.5` la: `cælō.` → `cælō,`
482. **15:6** (item 220, lines 1) (punct) edge: lower case, the infinitive depends on 15:5's vīdī
    **Apply:** `Rev.15.6` la: `Et` → `et`
483. **17:9** (item 221, lines 1) (para,punct) para: the interpretation begins (NRSVue breaks), speech reopened; verse-final colon → . (v. 10 Septemque can begin a sentence)
    **Apply:** `Rev.17.9` la: `\v 9 Hīc` → `\p \v 9 “Hīc`
484. **21:25** (item 225, lines 1) (punct) flag paren: the brackets kept (commas would run the nam clause into v. 26); comma after them before v. 26's et with a new subject
    **Apply:** `Rev.21.25` la: `erit)` → `erit),`
485. **22:1** (item 226, lines 1) (punct) v. 2 has no verb (its arborem is mōnstrāvit's object): the sentence runs on, . → ,
    **Apply:** `Rev.22.1` la: `mānantem.` → `mānantem,`
486. **22:2** (item 227, lines 1) (punct) lower case after v. 1's comma (see 22:1); verse-final colon → . (v. 3 begins a sentence)
    **Apply:** `Rev.22.2` la: `Et` → `et`
487. **22:18** (item 228, lines 1) (punct) comma → colon before what is testified (the sī clause belongs to addet, not to testificor)
    **Apply:** `Rev.22.18` la: `audientibus,` → `audientibus:`

## `rom-audit.md`, edge cases

488. **1:6** (item 171, lines 1) (punct) edge: final colon → , so the address in 7 completes the salutation's one sentence
    **Apply:** `Rom.1.6` la: `Chrīstī:` → `Chrīstī,`
489. **1:7** (item 172, lines 1) (punct) edge: Omnibus → omnibus (with 6); no comma before et joining Deō Patre / Dominō
    **Apply:** `Rom.1.7` la: `Omnibus,` → `omnibus,`
490. **1:13** (item 173, lines 1, 2) (punct) edge: parentheses → commas; the ut-clause then follows the sed-clause, which may mislead (keep the parentheses?)
    **Apply:** `Rom.1.13` la: `vōs (sed` → `vōs, sed`
    **Apply:** `Rom.1.13` la: `sum)` → `sum,`
491. **1:21** (item 174, lines 1, 2) (punct) edge: Quoniam → quoniam (continues 20); colon before sed → , ; final colon → . (22 begins a sentence)
    **Apply:** `Rom.1.21` la: `Quoniam,` → `quoniam,`
    **Apply:** `Rom.1.21` la: `tribuērunt:` → `tribuērunt,`
492. **1:25** (item 175, lines 2) (punct) Quod → quod (continues 24); edge: colon before Etiam (= Amen) → . Etiam.
    **Apply:** `Rom.1.25` la: `sempiternum: etiam.` → `sempiternum. Etiam.`
493. **1:28** (item 176, lines 1) (punct) edge: . → , because plēnī (29–31) agrees with the subject of faciant
    **Apply:** `Rom.1.28` la: `faciant.` → `faciant,`
494. **1:29** (item 177, lines 1) (punct) edge: Plēnī → plēnī (with 28); colons between list groups → ;
    **Apply:** `Rom.1.29` la: `Plēnī` → `plēnī`
495. **2:4** (item 178, lines 2) (punct) no comma before ac (shared verb); edge: ? Ignōrāns → , ignōrāns (the participle belongs to contemnis, one question in the Greek); no comma before acc. + inf.
    **Apply:** `Rom.2.4` la: `contemnis? Ignōrāns,` → `contemnis, ignōrāns`
496. **2:15** (item 179, lines 1, 2) (punct) edge: colon before the appositive id quod → , ; second colon → ; ; no comma in vel … vel
    **Apply:** `Rom.2.15` la: `īnscrīptum:` → `īnscrīptum,`
    **Apply:** `Rom.2.15` la: `cōnscientia:` → `cōnscientia;`
497. **2:26** (item 180, lines 1) (punct) edge: verse-final colon → ; (27 Damnābitque continues it; or . with Damnābitque capitalized?)
    **Apply:** `Rom.2.26` la: `habēbitur:` → `habēbitur;`
498. **2:27** (item 181, lines 1, 2) (punct) edge: Damnābitque → damnābitque (with 26); participle phrase marked off on both sides
    **Apply:** `Rom.2.27` la: `Damnābitque,` → `damnābitque,`
    **Apply:** `Rom.2.27` la: `quī litteram` → `quī, litteram`
499. **3:3** (item 182, lines 1) (form) edge: the lookup gives diffidērunt only as diffindō "split"; the sense (ἠπίστησαν, cf. diffīdentia) is diffīdō, so ī (Castellio's perfect diffīdī)
    **Apply:** `Rom.3.3` la: `diffidērunt` → `diffīdērunt`
500. **4:5** (item 183, lines 1) (punct) verse-final colon → , (v6 Quemadmodum is a dependent clause with no main clause of its own)
    **Apply:** `Rom.4.5` la: `dūcitur:` → `dūcitur,`
501. **4:9** (item 184, lines 1) (para punct) para: \m → \p, new question after the psalm (NRSVue breaks here); no comma before an; no comma before the accusative and infinitive
    **Apply:** `Rom.4.9` la: `\m \v 9` → `\p \v 9`
502. **4:11** (item 185, lines 2) (punct) inner colon → , before the relative quæ fidēs; edge: verse-final colon → . since v12 restarts with capital Pater … inquam (resumption)
    **Apply:** `Rom.4.11` la: `circumcīsōrum:` → `circumcīsōrum.`
503. **4:13** (item 186, lines 1) (punct) no comma before aut joining datives of one verb, none before the accusative and infinitive; edge: comma after per lēgem dropped too (subject-verb run)
    **Apply:** `Rom.4.13` la: `lēgem,` → `lēgem`
504. **5:7** (item 187, lines 1) (punct) colon → ; (a qualifying afterthought, not an explanation the clause leads up to)
    **Apply:** `Rom.5.7` la: `moriātur:` → `moriātur;`
505. **5:12** (item 188, lines 2) (punct) no comma before et joining subjects of one verb; colon → , closing the quemadmodum clause (Castellio takes atque ita as its answer); edge: the anacoluthon
    **Apply:** `Rom.5.12` la: `mors:` → `mors,`
506. **5:15** (item 189, lines 1) (para punct) no comma between subject and verb; edge para: Sed turns to the contrast of gift and trespass (NRSVue breaks here)
    **Apply:** `Rom.5.15` la: `\v 15` → `\p \v 15`
507. **6:16** (item 190, lines 1, 2) (punct) one question: the vel … vel pair belongs to it; ? → , and ; → none in the vel … vel pair; edge: Castellio's first ?
    **Apply:** `Rom.6.16` la: `obœdiātis?` → `obœdiātis,`
    **Apply:** `Rom.6.16` la: `mortem;` → `mortem`
508. **6:22** (item 191, lines 2) (punct) participle phrase marked off on both sides; no comma before -que joining the two participles; edge: the -que comma
    **Apply:** `Rom.6.22` la: `līberātī,` → `līberātī`
509. **9:25** (item 193, lines 1, 2) (punct) edge: colons inside the quotation → ; (items with commas of their own) and . (9:26 begins Ac)
    **Apply:** `Rom.9.25` la: `meum:\qt*` → `meum;\qt*`
    **Apply:** `Rom.9.25` la: `amātam:\qt*` → `amātam.\qt*`
510. **10:2** (item 194, lines 1) (punct) no comma before acc.+inf.; hoc leads up to it, so colon (edge: or no stop)
    **Apply:** `Rom.10.2` la: `testor,` → `testor:`
511. **10:18** (item 195, lines 1) (punct) capital after ? (edge: the cum clause hangs on Quidnī; alternative Quidnī, cum …)
    **Apply:** `Rom.10.18` la: `cum` → `Cum`
512. **11:8** (item 196, lines 1) (punct) colon → , before id quod (a summing apposition, not an explanation; edge: or ;)
    **Apply:** `Rom.11.8` la: `audiant:\qt*` → `audiant,\qt*`
513. **11:11** (item 197, lines 1) (punct) no ? after an indirect question (Quærō … an impēgerint, subjunctive); edge: Castellio turned the Greek's direct question into an indirect one, the ? may be kept for the dialogue
    **Apply:** `Rom.11.11` la: `caderent?` → `caderent.`
514. **11:20** (item 198, lines 1, 2, 3) (punct) three colons: Rēctē. (answer); ; for the contrast; . before the new command (edge: the division)
    **Apply:** `Rom.11.20` la: `Rēctē: diffīdentiā` → `Rēctē. Diffīdentiā`
    **Apply:** `Rom.11.20` la: `sunt:` → `sunt;`
    **Apply:** `Rom.11.20` la: `stās: nē` → `stās. Nē`
515. **11:25** (item 200, lines 1) (punct) verse-final colon → , : 11:26 atque … serventur (subjunctive) continues the dōnec clause (edge: or . and read serventur as potential)
    **Apply:** `Rom.11.25` la: `numerus:` → `numerus,`
516. **11:26** (item 201, lines 1) (punct) lower case: continues 11:25's sentence (see there)
    **Apply:** `Rom.11.26` la: `Atque` → `atque`
517. **11:36** (item 202, lines 3, 4) (punct) no commas in the et … et … list (high); colon → . before the doxology (edge: or ;)
    **Apply:** `Rom.11.36` la: `omnia:` → `omnia.`
    **Apply:** `Rom.11.36` la: `eī` → `Eī`
518. **12:16** (item 203, lines 1) (punct) colon → , in the list of participles (edge: not an explanation, though nōn … sed could be read as unpacking animātī)
    **Apply:** `Rom.12.16` la: `animātī:` → `animātī,`
519. **14:6** (item 204, lines 3) (punct) colons → ; ; edge: . before the second Item (parallel to the bracketed item); verse-final colon → . (14:7 begins a sentence)
    **Apply:** `Rom.14.6` la: `grātiās: item` → `grātiās. Item`
520. **15:6** (item 207, lines 2) (punct) lower case: the ut clause continues 15:5's sentence (it ends with a comma); edge: no comma in Deum et Patrem (one God and Father, Greek τὸν θεὸν καὶ πατέρα)
    **Apply:** `Rom.15.6` la: `Deum,` → `Deum`
521. **15:15** (item 208, lines 1) (punct) edge: . → , since 15:16 Ut sim (purpose) continues the sentence
    **Apply:** `Rom.15.15` la: `beneficiō.` → `beneficiō,`
522. **15:16** (item 209, lines 1) (punct) edge: lower case, continuing 15:15
    **Apply:** `Rom.15.16` la: `Ut` → `ut`
523. **15:18** (item 210, lines 1) (punct) edge: . → , since 15:19's ablatives and ut clause have no verb of their own and continue effēcerit
    **Apply:** `Rom.15.18` la: `rē.` → `rē,`
524. **15:19** (item 211, lines 1) (punct) edge: lower case, continuing 15:18; verse-final colon → . (15:20 Idque begins a sentence)
    **Apply:** `Rom.15.19` la: `Tantā` → `tantā`
525. **15:31** (item 212, lines 2) (punct) colon → , before the dependent utque clause; edge: . → , since 15:32 Quō (purpose) continues
    **Apply:** `Rom.15.31` la: `sānctīs.` → `sānctīs,`
526. **15:32** (item 213, lines 1) (punct) edge: lower case, continuing 15:31
    **Apply:** `Rom.15.32` la: `Quō` → `quō`
527. **16:15** (item 214, lines 1, 2, 3) (punct) edge: commas only between the Greek's groups (pairs, then Olympas and those with them)
    **Apply:** `Rom.16.15` la: `Philologum,` → `Philologum`
    **Apply:** `Rom.16.15` la: `Nēreum,` → `Nēreum`
    **Apply:** `Rom.16.15` la: `Olympam,` → `Olympam`
528. **16:26** (item 215, lines 1) (punct) edge: . → , so the dative Eī … (16:25) reaches its predicate in 16:27
    **Apply:** `Rom.16.26` la: `explicātī.` → `explicātī,`
529. **16:27** (item 216, lines 1) (punct) edge: lower case, continuing 16:25–26 (subscription untouched; see report)
    **Apply:** `Rom.16.27` la: `Sōlī` → `sōlī`

## `titus-audit.md`, edge cases

530. **2:1** (item 23, lines 1) (punct) edge: relative clause marked off, though it is loquere's object
    **Apply:** `Titus.2.1` la: `loquere` → `loquere,`
531. **3:15** (item 24, lines 1) (para) edge: closing greetings as their own paragraph (NRSVue; as Phlm 23)
    **Apply:** `Titus.3.15` la: `\v 15` → `\p \v 15`
