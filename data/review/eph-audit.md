# Eph: the final audit's changes

Built by `python -m pipeline audit Eph --proposals` from the readers' verses (`data/review/audit/Eph/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **6:10** (note) decision 52: meī frātrēs = TR ἀδελφοί μου only
    **Apply:** `Eph.6.10` la: `Cēterum,` → `Cēterum[,`
    **Apply:** `Eph.6.10` la: `frātrēs,` → `frātrēs,]`

2. **6:24** (note) decision 52: Āmēn TR only (NRSVue: others add), bracketed as in 1–2 Thess, 1–2 Tim
    **Apply:** `Eph.6.24` la: `amantibus: Āmēn.` → `amantibus[: Āmēn].`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:2** (punct) no comma before et joining words that share ā
    **Apply:** `Eph.1.2` la: `nostrō,` → `nostrō`

4. **1:12** (punct) verse-final colon → . : v13 In quō eōdem begins a sentence
    **Apply:** `Eph.1.12` la: `conlocāvimus:` → `conlocāvimus.`

5. **1:15** (punct) participle phrase marked off both sides
    **Apply:** `Eph.1.15` la: `ego` → `ego,`

6. **1:16** (punct) comma before the ut-clause of v17
    **Apply:** `Eph.1.16` la: `precibus` → `precibus,`

7. **1:21** (punct) no commas in an et … et list sharing suprā
    **Apply:** `Eph.1.21` la: `prīncipātum,` → `prīncipātum`
    **Apply:** `Eph.1.21` la: `potestātem,` → `potestātem`
    **Apply:** `Eph.1.21` la: `potentiam,` → `potentiam`

8. **2:3** (punct) colon → ; (no speech, explanation or list)
    **Apply:** `Eph.2.3` la: `cōgitātiōnēs:` → `cōgitātiōnēs;`

9. **2:5** (punct) cum-clause marked off both sides; paren flag: a true parenthesis (Greek dashes), kept
    **Apply:** `Eph.2.5` la: `ut` → `ut,`

10. **2:10** (punct) participle phrase conditī … facta marked off
    **Apply:** `Eph.2.10` la: `opus` → `opus,`

11. **2:17** (punct) no comma before the first et of an et … et list
    **Apply:** `Eph.2.17` la: `nūntiātum,` → `nūntiātum`

12. **2:19** (punct) no comma before et/-que joining words that share a verb
    **Apply:** `Eph.2.19` la: `estis,` → `estis`
    **Apply:** `Eph.2.19` la: `cīvēs,` → `cīvēs`

13. **2:21** (punct) verse-final colon → . : v22 In quō begins a sentence
    **Apply:** `Eph.2.21` la: `Dominō:` → `Dominō.`

14. **3:6** (punct) no commas in an et … et list sharing esse
    **Apply:** `Eph.3.6` la: `cohērēdēs,` → `cohērēdēs`
    **Apply:** `Eph.3.6` la: `corporis,` → `corporis`

15. **3:12** (punct) no comma before atque joining objects of one verb
    **Apply:** `Eph.3.12` la: `audāciam,` → `audāciam`

16. **3:20** (punct) no comma before comparative quam
    **Apply:** `Eph.3.20` la: `facere,` → `facere`

17. **4:18** (punct) relative clause quā præditī sunt marked off both sides
    **Apply:** `Eph.4.18` la: `eam` → `eam,`

18. **4:25** (punct) colon → , before the dependent quandoquidem clause
    **Apply:** `Eph.4.25` la: `aliō:` → `aliō,`

19. **4:26** (punct) colon → ; between coordinated commands
    **Apply:** `Eph.4.26` la: `peccētis:` → `peccētis;`

20. **4:31** (punct) no commas in an et … et list; colon → . (32 Ac este begins a sentence)
    **Apply:** `Eph.4.31` la: `acerbitās,` → `acerbitās`
    **Apply:** `Eph.4.31` la: `odium,` → `odium`
    **Apply:** `Eph.4.31` la: `īra,` → `īra`
    **Apply:** `Eph.4.31` la: `clāmōsitās,` → `clāmōsitās`
    **Apply:** `Eph.4.31` la: `vōbīs:` → `vōbīs.`

21. **5:1** (punct) verse-final colon → . (2 Et … agite begins a sentence)
    **Apply:** `Eph.5.1` la: `fīliī:` → `fīliī.`

22. **5:6** (punct) colon → . before nam (a reason, not an explanation led up to)
    **Apply:** `Eph.5.6` la: `verbīs: nam` → `verbīs. Nam`

23. **5:8** (punct) colon → ; (consequence)
    **Apply:** `Eph.5.8` la: `Dominō:` → `Dominō;`

24. **5:10** (punct) verse-final colon → . (11 Tantumque absit begins a sentence)
    **Apply:** `Eph.5.10` la: `Deō:` → `Deō.`

25. **5:15** (punct) ; → , before the participle ementēs (16)
    **Apply:** `Eph.5.15` la: `sapientēs;` → `sapientēs,`

26. **5:19** (punct) no comma before -que, et joining words sharing a verb
    **Apply:** `Eph.5.19` la: `carminibus,` → `carminibus`
    **Apply:** `Eph.5.19` la: `laudātiōnibus,` → `laudātiōnibus`

27. **5:20** (punct) verse-final colon → , : 21 obœdientēs is another participle of the same sentence
    **Apply:** `Eph.5.20` la: `Chrīstī:` → `Chrīstī,`

28. **5:21** (punct) Alius → alius, continuing 20's sentence; note kept
    **Apply:** `Eph.5.21` la: `Alius` → `alius`

29. **5:26** (punct) verse-final colon → , before the purpose clause ut (27)
    **Apply:** `Eph.5.26` la: `verbīs:` → `verbīs,`

30. **5:27** (punct) Ut → ut (dependent on 26); no comma before aut
    **Apply:** `Eph.5.27` la: `Ut` → `ut`
    **Apply:** `Eph.5.27` la: `rūgā,` → `rūgā`

31. **5:29** (punct) verse-final colon → . (30 Cujus, a connecting relative, begins a sentence)
    **Apply:** `Eph.5.29` la: `ecclēsiam:` → `ecclēsiam.`

32. **6:1** (punct) colon → . before the reason (enim)
    **Apply:** `Eph.6.1` la: `Dominō: id` → `Dominō. Id`

33. **6:5** (punct) verse-final colon → , : 6 continues the sentence
    **Apply:** `Eph.6.5` la: `Dominō:` → `Dominō,`

34. **6:6** (punct) Nōn → nōn, continuing 5
    **Apply:** `Eph.6.6` la: `Nōn` → `nōn`

35. **6:7** (punct) verse-final colon → , : 8 scientēs is a participle of the same sentence
    **Apply:** `Eph.6.7` la: `hominibus:` → `hominibus,`

36. **6:8** (punct) Scientēs → scientēs; relative clause quod … fēcerit marked off both sides
    **Apply:** `Eph.6.8` la: `Scientēs` → `scientēs`
    **Apply:** `Eph.6.8` la: `ut` → `ut,`

37. **6:9** (punct) no comma before the acc. + inf. after scientēs
    **Apply:** `Eph.6.9` la: `scientēs,` → `scientēs`

38. **6:11** (punct) verse-final colon → . (12 Nec enim begins a sentence)
    **Apply:** `Eph.6.11` la: `diabolī:` → `diabolī.`

39. **6:13** (punct) no comma before et joining infinitives of possītis
    **Apply:** `Eph.6.13` la: `resistere,` → `resistere`

40. **6:14** (punct) verse-final . → , : 15–16 are ablative absolutes of this sentence
    **Apply:** `Eph.6.14` la: `indūtī.` → `indūtī,`

41. **6:15** (punct) Pedibus → pedibus; ; → , before the ablative absolute adsūmptō (16)
    **Apply:** `Eph.6.15` la: `Pedibus` → `pedibus`
    **Apply:** `Eph.6.15` la: `pācis;` → `pācis,`

42. **6:17** (punct) no comma before et joining objects of sūmite
    **Apply:** `Eph.6.17` la: `sūmite,` → `sūmite`

43. **6:21** (punct) detached apposition marked off, no comma before -que; colon → . (22 Quem begins a sentence)
    **Apply:** `Eph.6.21` la: `Tychicus` → `Tychicus,`
    **Apply:** `Eph.6.21` la: `cārissimus,` → `cārissimus`
    **Apply:** `Eph.6.21` la: `negōtiō:` → `negōtiō.`

44. **6:23** (para,punct) \p at the benediction (NRSVue); no comma before et joining ā Deō … Dominō
    **Apply:** `Eph.6.23` la: `\v 23` → `\p \v 23`
    **Apply:** `Eph.6.23` la: `Patre,` → `Patre`

## Edge cases, for Nathan

**Decision:** 

45. **1:3** (punct) verse-final colon → , : v4 quemadmodum-clause depends on fēlīcitāvit (edge: colon as explanation?)
    **Apply:** `Eph.1.3` la: `cælestibus:` → `cælestibus,`

46. **1:4** (punct) lower-case quemadmodum, continuing v3's sentence (edge, with 1.3)
    **Apply:** `Eph.1.4` la: `Quemadmodum` → `quemadmodum`

47. **1:17** (punct) . → , : v18's ablative absolute and ut sciātis still depend on dōnet; v18 has no main verb (edge)
    **Apply:** `Eph.1.17` la: `cognōscātis.` → `cognōscātis,`

48. **1:18** (punct) lower-case inlūstrātīs, continuing v17's sentence (edge, with 1.17)
    **Apply:** `Eph.1.18` la: `Inlūstrātīs` → `inlūstrātīs`

49. **1:23** (punct) paren flag: relative clause marked off by commas, not ( ) (edge: Castellio's parentheses kept?)
    **Apply:** `Eph.1.23` la: `(quæ` → `quæ`
    **Apply:** `Eph.1.23` la: `est)` → `est,`

50. **2:11** (punct) no comma before the acc. and inf. (high); paren flag: relative clause in commas, not ( ) (edge)
    **Apply:** `Eph.2.11` la: `mementōte,` → `mementōte`
    **Apply:** `Eph.2.11` la: `aliēnigenās (quī` → `aliēnigenās, quī`
    **Apply:** `Eph.2.11` la: `facta)` → `facta,`

51. **3:7** (para) NRSVue break; the Latin turns from the mystery to Paul's own ministry (edge)
    **Apply:** `Eph.3.7` la: `\v 7` → `\p \v 7`

52. **3:9** (punct) paren flag: relative clause in commas, not ( ) (edge, as 1:23, 2:11)
    **Apply:** `Eph.3.9` la: `Deum (quī` → `Deum, quī`
    **Apply:** `Eph.3.9` la: `condidit)` → `condidit,`

53. **3:10** (punct) verse-final colon → , : v11 quemadmodum-clause is dependent (edge, as 1:3)
    **Apply:** `Eph.3.10` la: `sapientia:` → `sapientia,`

54. **3:11** (punct) lower-case quemadmodum, continuing v10's sentence (edge, with 3.10)
    **Apply:** `Eph.3.11` la: `Quemadmodum` → `quemadmodum`

55. **3:21** (punct) colon before Āmēn → . (no explanation or speech); edge: the edition's convention for Āmēn
    **Apply:** `Eph.3.21` la: `perpetuitātem:` → `perpetuitātem.`

56. **4:9** (note) decision 52: prius = TR πρῶτον, absent from SBLGNT (NRSVue note: others add "first"); bracket a single adverb?
    **Apply:** `Eph.4.9` la: `prius` → `[prius]`

57. **4:13** (punct) no comma before -que joining two genitives; edge: verse-final colon → . taking 14 Nē sīmus as hortatory (let us no longer be)
    **Apply:** `Eph.4.13` la: `fideī,` → `fideī`
    **Apply:** `Eph.4.13` la: `chrīstiānæ:` → `chrīstiānæ.`

58. **4:14** (punct) edge: colon → , before sed (15) in the nē … sed construction
    **Apply:** `Eph.4.14` la: `adgrediantur:` → `adgrediantur,`

59. **4:15** (punct) edge: Sed → sed, continuing 14's sentence after a comma
    **Apply:** `Eph.4.15` la: `Sed` → `sed`

60. **4:17** (note) decision 52: cēterī = TR λοιπὰ, absent from SBLGNT (NRSVue note: others add "other"); bracket?
    **Apply:** `Eph.4.17` la: `cēterī` → `[cēterī]`

61. **5:3** (para,punct) edge: \p at the turn to vices (NRSVue section); no comma before aut joining subjects of one verb; colon → ; (4 continues the list)
    **Apply:** `Eph.5.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Eph.5.3` la: `obscēnitās,` → `obscēnitās`
    **Apply:** `Eph.5.3` la: `avāritia,` → `avāritia`
    **Apply:** `Eph.5.3` la: `decet:` → `decet;`

62. **5:4** (punct) edge: Aut → aut continuing 3; no comma before aut; colon → , before sed
    **Apply:** `Eph.5.4` la: `Aut turpitūdō,` → `aut turpitūdō`
    **Apply:** `Eph.5.4` la: `ōrātiō,` → `ōrātiō`
    **Apply:** `Eph.5.4` la: `dēdecent:` → `dēdecent,`

63. **5:5** (punct) no comma before aut joining objects; edge: comma before the acc. + inf. → colon explaining hoc
    **Apply:** `Eph.5.5` la: `scītōte,` → `scītōte:`
    **Apply:** `Eph.5.5` la: `scortātōrem,` → `scortātōrem`
    **Apply:** `Eph.5.5` la: `impūrum,` → `impūrum`

64. **5:17** (punct) edge: colon → ; with 18 nēve continuing (or . and Nēve)
    **Apply:** `Eph.5.17` la: `voluntās:` → `voluntās;`

65. **5:18** (punct) edge: Nēve → nēve after 17's ;; colon → , before sed (high)
    **Apply:** `Eph.5.18` la: `Nēve` → `nēve`
    **Apply:** `Eph.5.18` la: `luxuria:` → `luxuria,`

66. **6:12** (note) edge: hujus sæculī = TR τοῦ αἰῶνος; SBLGNT τοῦ σκότους τούτου (hujus cannot stay alone with tenebrārum)
    **Apply:** `Eph.6.12` la: `hujus sæculī,` → `[hujus sæculī],`

67. **6:20** (punct) edge: no comma before comparative quam (though quam dēbeō has its own verb)
    **Apply:** `Eph.6.20` la: `ēloquar,` → `ēloquar`
