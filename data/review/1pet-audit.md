# 1Pet: the final audit's changes

Built by `python -m pipeline audit 1Pet --proposals` from the readers' verses (`data/review/audit/1Pet/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:4** (punct) no comma before et joining the last adjective of a list (as 4:3)
    **Apply:** `1Pet.1.4` la: `impollūtam,` → `impollūtam`

2. **1:7** (punct) no comma in an et … et list
    **Apply:** `1Pet.1.7` la: `laudem,` → `laudem`
    **Apply:** `1Pet.1.7` la: `glōriam,` → `glōriam`

3. **1:8** (punct) colon → ; (two clauses joined, no explanation)
    **Apply:** `1Pet.1.8` la: `amātis:` → `amātis;`

4. **1:11** (punct) no comma in an et … et list
    **Apply:** `1Pet.1.11` la: `supplicia,` → `supplicia`

5. **1:14** (punct) ; → , (participle phrases, not main clauses; sed follows)
    **Apply:** `1Pet.1.14` la: `accommodantēs;` → `accommodantēs,`

6. **1:18** (punct) no comma before an accusative and infinitive
    **Apply:** `1Pet.1.18` la: `scientēs,` → `scientēs`

7. **1:20** (punct) colon → , between two participles (μὲν … δέ)
    **Apply:** `1Pet.1.20` la: `conditum:` → `conditum,`

8. **1:23** (punct) no comma before et joining two participles of one noun
    **Apply:** `1Pet.1.23` la: `Deī,` → `Deī`

9. **1:24** (punct) colon → ; before the contrast at (25)
    **Apply:** `1Pet.1.24` la: `flōs:\qt*` → `flōs;\qt*`

10. **2:1** (punct) no comma before -que or in an et … et list
    **Apply:** `1Pet.2.1` la: `vitiō,` → `vitiō`
    **Apply:** `1Pet.2.1` la: `fallāciā,` → `fallāciā`
    **Apply:** `1Pet.2.1` la: `simulātiōnibus,` → `simulātiōnibus`
    **Apply:** `1Pet.2.1` la: `invidiīs,` → `invidiīs`

11. **2:2** (punct) colon → , before the sī clause (3)
    **Apply:** `1Pet.2.2` la: `salūtem:` → `salūtem,`

12. **2:3** (punct) sī clause continues 2: lowercase; no comma before the accusative and infinitive; sentence ends (Greek .), 4 begins one
    **Apply:** `1Pet.2.3` la: `Sī` → `sī`
    **Apply:** `1Pet.2.3` la: `sēnsistis,` → `sēnsistis`
    **Apply:** `1Pet.2.3` la: `benignum,` → `benignum.`

13. **2:7** (punct) colon → ; before at (contrast)
    **Apply:** `1Pet.2.7` la: `est:` → `est;`

14. **2:9** (punct) verse-final colon → . (10 begins a sentence with Quī)
    **Apply:** `1Pet.2.9` la: `vocāvit:` → `vocāvit.`

15. **2:10** (punct) colon → ; between parallel clauses
    **Apply:** `1Pet.2.10` la: `estis:` → `estis;`

16. **2:11** (punct) 12 has no main verb (participle, Greek ἔχοντες): . → ,
    **Apply:** `1Pet.2.11` la: `mīlitant.` → `mīlitant,`

17. **2:12** (punct) continues 11: lowercase; participle phrase with words of its own marked off
    **Apply:** `1Pet.2.12` la: `Honestē` → `honestē`
    **Apply:** `1Pet.2.12` la: `cōnsīderantēs` → `cōnsīderantēs,`

18. **2:13** (punct) et … et list (εἴτε … εἴτε) runs on into 14: colon → ,
    **Apply:** `1Pet.2.13` la: `pollentī:` → `pollentī,`

19. **2:14** (punct) second member of 13's et … et list: lowercase
    **Apply:** `1Pet.2.14` la: `Et` → `et`

20. **2:17** (punct) colons → , in a list without conjunctions (Greek commas)
    **Apply:** `1Pet.2.17` la: `honōrāte:` → `honōrāte,`
    **Apply:** `1Pet.2.17` la: `amāte:` → `amāte,`
    **Apply:** `1Pet.2.17` la: `Deum:` → `Deum,`

21. **2:20** (punct) comma before the sī clause
    **Apply:** `1Pet.2.20` la: `est` → `est,`

22. **2:22** (punct) verse-final colon → . (23 begins with Quī)
    **Apply:** `1Pet.2.22` la: `dolus:` → `dolus.`

23. **2:23** (punct) verse-final colon → . (24 begins with Quī)
    **Apply:** `1Pet.2.23` la: `committēbat:` → `committēbat.`

24. **2:24** (punct) colon → ; (Greek ·)
    **Apply:** `1Pet.2.24` la: `vīvāmus:` → `vīvāmus;`

25. **2:25** (punct) colon → ; before sed; no comma before et joining two objects
    **Apply:** `1Pet.2.25` la: `ovēs:` → `ovēs;`
    **Apply:** `1Pet.2.25` la: `vōs,` → `vōs`

26. **3:1** (punct) relative clause marked off on both sides
    **Apply:** `1Pet.3.1` la: `ut` → `ut,`

27. **3:3** (punct) no comma before et/aut joining words that share a verb; colon → , before the contrasting sed (4)
    **Apply:** `1Pet.3.3` la: `cincinnīs,` → `cincinnīs`
    **Apply:** `1Pet.3.3` la: `circumpositū,` → `circumpositū`
    **Apply:** `1Pet.3.3` la: `positus:` → `positus,`

28. **3:4** (punct) sed continues 3's nōn … (Greek ἀλλʼ): lowercase
    **Apply:** `1Pet.3.4` la: `Sed` → `sed`

29. **3:6** (punct) colon → ; (Greek ·)
    **Apply:** `1Pet.3.6` la: `appellāns:` → `appellāns;`

30. **3:7** (punct) vocative marked off (as uxōrēs, 3:1)
    **Apply:** `1Pet.3.7` la: `Virī` → `Virī,`

31. **3:9** (punct) no comma before aut joining objects of one verb; colon → , between participles; no comma before the accusative and infinitive
    **Apply:** `1Pet.3.9` la: `malō,` → `malō`
    **Apply:** `1Pet.3.9` la: `precantēs: scientēs,` → `precantēs, scientēs`

32. **3:10** (punct) colon → ; (no explanation follows; Greek ,)
    **Apply:** `1Pet.3.10` la: `fraudulenter:\qt*` → `fraudulenter;\qt*`

33. **3:11** (punct) colon → ; between joined commands
    **Apply:** `1Pet.3.11` la: `bene:\qt*` → `bene;\qt*`

34. **3:12** (punct) colon → ; before the contrast (autem)
    **Apply:** `1Pet.3.12` la: `implōrātiōnem:\qt*` → `implōrātiōnem;\qt*`

35. **3:16** (punct) cum clause marked off on both sides
    **Apply:** `1Pet.3.16` la: `ut cum` → `ut, cum`

36. **3:20** (punct) colon → ; before the relative in quā
    **Apply:** `1Pet.3.20` la: `arca:` → `arca;`

37. **3:22** (punct) no comma before et joining nouns of one ablative absolute
    **Apply:** `1Pet.3.22` la: `eī,` → `eī`

38. **4:1** (punct) colon → , before the causal sīquidem clause (Greek ὅτι); relative clause marked off on both sides
    **Apply:** `1Pet.4.1` la: `armāminī: sīquidem` → `armāminī, sīquidem,`

39. **4:3** (punct) no comma before et joining the last of a list governed by one preposition
    **Apply:** `1Pet.4.3` la: `pōtātiōnibus,` → `pōtātiōnibus`

40. **4:4** (punct) 5 is a participle phrase without a verb of its own: verse-final colon → ,
    **Apply:** `1Pet.4.4` la: `maledīcunt:` → `maledīcunt,`

41. **4:5** (punct) continues 4: lowercase
    **Apply:** `1Pet.4.5` la: `Redditūrī` → `redditūrī`

42. **4:7** (punct) no comma before et joining two predicates of one verb
    **Apply:** `1Pet.4.7` la: `frūgī,` → `frūgī`

43. **4:8** (punct) colon → ; before nam
    **Apply:** `1Pet.4.8` la: `habēte:` → `habēte;`

44. **4:12** (punct) verse-final colon → , before the contrasting sed (13; Greek ἀλλὰ)
    **Apply:** `1Pet.4.12` la: `admīrārī:` → `admīrārī,`

45. **4:13** (punct) sed continues 12's nōlīte: lowercase
    **Apply:** `1Pet.4.13` la: `Sed` → `sed`

46. **4:15** (punct) no comma in an aut … aut list; verse-final colon → . (16 begins a sentence with At)
    **Apply:** `1Pet.4.15` la: `homicīda,` → `homicīda`
    **Apply:** `1Pet.4.15` la: `fūr,` → `fūr`
    **Apply:** `1Pet.4.15` la: `facinorōsus,` → `facinorōsus`
    **Apply:** `1Pet.4.15` la: `appetēns:` → `appetēns.`

47. **5:2** (punct) 3 continues the list of manners (Greek μηδʼ): verse-final colon → ; like the one before it
    **Apply:** `1Pet.5.2` la: `alacriter:` → `alacriter;`

48. **5:3** (punct) continues 2's list: lowercase
    **Apply:** `1Pet.5.3` la: `Neque` → `neque`

49. **5:5** (punct) vocative marked off (as 3:1); colon → ; before nam
    **Apply:** `1Pet.5.5` la: `jūniōrēs` → `jūniōrēs,`
    **Apply:** `1Pet.5.5` la: `ōrnāminī:` → `ōrnāminī;`

50. **5:7** (punct) colon → , before the causal relative clause (quippe cui; Greek ὅτι)
    **Apply:** `1Pet.5.7` la: `rejectā:` → `rejectā,`

51. **5:8** (punct) colon → ; before nam; the comparison ut leō rūgiēns marked off on both sides (else a comma parts subject and verb)
    **Apply:** `1Pet.5.8` la: `vigilāte:` → `vigilāte;`
    **Apply:** `1Pet.5.8` la: `rūgiēns` → `rūgiēns,`

52. **5:9** (punct) no comma before the accusative and infinitive
    **Apply:** `1Pet.5.9` la: `scientēs,` → `scientēs`

53. **5:12** (punct) no comma before the accusative and infinitive
    **Apply:** `1Pet.5.12` la: `testificāns,` → `testificāns`

## Edge cases, for Nathan

**Decision:** 

54. **1:10** (para) para: turn to the prophets, new sentence; NRSVue breaks here
    **Apply:** `1Pet.1.10` la: `\v 10` → `\p \v 10`

55. **1:15** (punct) colon → , before the causal quandoquidem clause (16)
    **Apply:** `1Pet.1.15` la: `præbentēs:` → `præbentēs,`

56. **1:16** (punct) quandoquidem is subordinate (διότι): lowercase after 15's comma; inside the quotation colon → ; before nam
    **Apply:** `1Pet.1.16` la: `Quandoquidem` → `quandoquidem`
    **Apply:** `1Pet.1.16` la: `estōte:` → `estōte;`

57. **1:22** (note,punct) pūrā is the TR's καθαρᾶς alone (SBLGNT ἐκ καρδίας): bracket like [per Spīritum] (decision 52); colon → ;
    **Apply:** `1Pet.1.22` la: `fictum:` → `fictum;`
    **Apply:** `1Pet.1.22` la: `pūrā` → `[pūrā]`

58. **2:4** (para,punct) new sentence after 3: capital; para (edge): NRSVue breaks here, the Latin turns to the living stone
    **Apply:** `1Pet.2.4` la: `\v 4 ad` → `\p \v 4 Ad`

59. **3:13** (para) \m → \p, para moved from 14 to 13 (NRSVue): the application of the psalm begins here; 14 Quamquam answers 13
    **Apply:** `1Pet.3.13` la: `\m \v 13` → `\p \v 13`

60. **3:14** (para) para moved to 13 (one unit; see 13)
    **Apply:** `1Pet.3.14` la: `\p \v 14` → `\v 14`

61. **3:17** (punct) no comma before comparative quam; verse-final colon → , before the causal sīquidem clause (18)
    **Apply:** `1Pet.3.17` la: `patī,` → `patī`
    **Apply:** `1Pet.3.17` la: `facientēs:` → `facientēs,`

62. **3:18** (punct) sīquidem subordinate (Greek ὅτι), continues 17: lowercase; verse-final colon → . (19 begins with In quō)
    **Apply:** `1Pet.3.18` la: `Sīquidem` → `sīquidem`
    **Apply:** `1Pet.3.18` la: `revocātus:` → `revocātus.`

63. **4:11** (punct) colon → ; between the parallel sī clauses (high); colon → . before Āmēn (edge: the book's convention?)
    **Apply:** `1Pet.4.11` la: `ōrācula:` → `ōrācula;`
    **Apply:** `1Pet.4.11` la: `sæcula:` → `sæcula.`

64. **4:16** (punct) verse-final colon → , before the causal quandoquidem clause (17; Greek ὅτι)
    **Apply:** `1Pet.4.16` la: `condecoret:` → `condecoret,`

65. **4:17** (punct) quandoquidem subordinate, continues 16: lowercase (as 1:16)
    **Apply:** `1Pet.4.17` la: `Quandoquidem` → `quandoquidem`

66. **5:11** (punct) colon → . before Āmēn (edge, as 4:11)
    **Apply:** `1Pet.5.11` la: `sæcula:` → `sæcula.`

67. **5:14** (punct) colon → . before Āmēn, inside the TR bracket (edge, as 4:11)
    **Apply:** `1Pet.5.14` la: `[Jēsū: Āmēn].` → `[Jēsū. Āmēn.]`
