# 1John: the final audit's changes

Built by `python -m pipeline audit 1John --proposals` from the readers' verses (`data/review/audit/1John/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:7** (note) TR-only ἀπ’ ἀρχῆς (second) bracketed, decision 52
    **Apply:** `1John.2.7` la: `prīncipiō.` → `[prīncipiō].`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:7** (punct) 2.2 colon → ; (coordinated clause, not an explanation)
    **Apply:** `1John.1.7` la: `commūnitās:` → `commūnitās;`

3. **2:1** (punct) 2.2 colon → . (new sentence, as the Greek); verse-final colon → . (2:2 begins Quī with a capital)
    **Apply:** `1John.2.1` la: `peccētis: quod` → `peccētis. Quod`
    **Apply:** `1John.2.1` la: `jūstum:` → `jūstum.`

4. **2:2** (punct) 2.2 colon → ; (no speech, list or explanation)
    **Apply:** `1John.2.2` la: `nostrōrum:` → `nostrōrum;`

5. **2:4** (punct) 2.2 verse-final colon → . (2:5 begins Quī vērō, a new sentence)
    **Apply:** `1John.2.4` la: `vēritās:` → `vēritās.`

6. **2:17** (punct) 2.5 no comma before et joining subjects that share abit
    **Apply:** `1John.2.17` la: `abit,` → `abit`

7. **2:18** (punct) 2.2 two colons → ; (coordinated clause; consequence)
    **Apply:** `1John.2.18` la: `est:` → `est;`
    **Apply:** `1John.2.18` la: `antichrīstī:` → `antichrīstī;`

8. **2:19** (punct) 2.2 colon → ; (contrast); 2.5 no comma before the acc.+inf.
    **Apply:** `1John.2.19` la: `mānsissent:` → `mānsissent;`
    **Apply:** `1John.2.19` la: `fuit,` → `fuit`

9. **2:20** (punct) 2.4 participle phrase marked off both sides (no comma between subject and verb)
    **Apply:** `1John.2.20` la: `vōs` → `vōs,`

10. **2:21** (punct) 2.2 colon → , before sed (nōn … sed one sentence)
    **Apply:** `1John.2.21` la: `nesciātis:` → `nesciātis,`

11. **2:22** (punct) 2.5 no comma before et joining objects of negat
    **Apply:** `1John.2.22` la: `negat,` → `negat`

12. **2:27** (punct) 2.2 two colons → ; (joined main clauses)
    **Apply:** `1John.2.27` la: `maneat:` → `maneat;`
    **Apply:** `1John.2.27` la: `expers:` → `expers;`

13. **2:29** (punct) 2.5 no comma before the acc.+inf. after scītis
    **Apply:** `1John.2.29` la: `scītis,` → `scītis`

14. **3:2** (punct) 2.2 colon → , before the dependent relative (utpote quem)
    **Apply:** `1John.3.2` la: `similēs:` → `similēs,`

15. **3:5** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.3.5` la: `scītis,` → `scītis`

16. **3:6** (punct) 2.2 colon → ; (contrasting main clauses)
    **Apply:** `1John.3.6` la: `peccat:` → `peccat;`

17. **3:8** (punct) 2.2 colon → , before the dependent sīquidem clause
    **Apply:** `1John.3.8` la: `est:` → `est,`

18. **3:9** (punct) 2.2 colon → ; (consequence)
    **Apply:** `1John.3.9` la: `manet:` → `manet;`

19. **3:10** (punct) 2.5 no comma before et joining subjects of sunt
    **Apply:** `1John.3.10` la: `fīliī, et` → `fīliī et`

20. **3:11** (punct) 2.2 verse-final colon → . (3:12 Nōn ut Caīnus can begin a sentence, as it does)
    **Apply:** `1John.3.11` la: `nōs:` → `nōs.`

21. **3:12** (punct) 2.4 cum clause marked off both sides; 2.1 capital after ? (the answer is a new sentence)
    **Apply:** `1John.3.12` la: `quī` → `quī,`
    **Apply:** `1John.3.12` la: `quoniam` → `Quoniam`

22. **3:14** (punct) 2.5 no comma before the acc.+inf.; verse-final colon → . (3:15 begins Quisquis)
    **Apply:** `1John.3.14` la: `scīmus,` → `scīmus`
    **Apply:** `1John.3.14` la: `morte:` → `morte.`

23. **3:15** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.3.15` la: `autem,` → `autem`

24. **3:20** (punct) 2.5 no comma before comparative quam
    **Apply:** `1John.3.20` la: `Deus,` → `Deus`

25. **3:21** (punct) 2.2 verse-final colon → . (3:22 begins Ac quidquid, a new sentence)
    **Apply:** `1John.3.21` la: `Deum:` → `Deum.`

26. **3:24** (punct) 2.5 no comma in an et … et pair
    **Apply:** `1John.3.24` la: `illō,` → `illō`

27. **4:1** (punct) 2.2 colon → ; before nam
    **Apply:** `1John.4.1` la: `sint:` → `sint;`

28. **4:3** (punct) 2.5 no comma before the acc.+inf. ventūrum esse (inside the relative clause)
    **Apply:** `1John.4.3` la: `audīstis,` → `audīstis`

29. **4:4** (punct) 2.2 colon → , before the dependent quoniam clause
    **Apply:** `1John.4.4` la: `vīcistis:` → `vīcistis,`

30. **4:5** (punct) 2.2 colon → ; (consequence)
    **Apply:** `1John.4.5` la: `sunt:` → `sunt;`

31. **4:6** (punct) 2.2 two colons → ; (joined main clauses)
    **Apply:** `1John.4.6` la: `sumus:` → `sumus;`
    **Apply:** `1John.4.6` la: `audit:` → `audit;`

32. **4:7** (punct) 2.2 colon → ; before nam; colon → , before ac (both under nam, as the Greek's ὅτι … καί)
    **Apply:** `1John.4.7` la: `nōs:` → `nōs;`
    **Apply:** `1John.4.7` la: `est:` → `est,`

33. **4:8** (punct) 2.2 colon → ; before nam
    **Apply:** `1John.4.8` la: `Deum:` → `Deum;`

34. **4:13** (punct) 2.5 no comma in an et … et pair; verse-final colon → . (4:14 begins Et nōs vīdimus)
    **Apply:** `1John.4.13` la: `eō,` → `eō`
    **Apply:** `1John.4.13` la: `impertīvit:` → `impertīvit.`

35. **4:14** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.4.14` la: `testāmur,` → `testāmur`

36. **4:15** (punct) 2.5 no comma in an et … et pair
    **Apply:** `1John.4.15` la: `Deus,` → `Deus`

37. **4:16** (punct) 2.2 colon → ; (joined main clauses)
    **Apply:** `1John.4.16` la: `est:` → `est;`

38. **4:17** (punct) 2.4 quālis clause marked off both sides
    **Apply:** `1John.4.17` la: `quod` → `quod,`

39. **4:18** (punct) 2.2 two colons → ; (joined main clauses)
    **Apply:** `1John.4.18` la: `est:` → `est;`
    **Apply:** `1John.4.18` la: `habet:` → `habet;`

40. **5:1** (punct) 2.2 colon → ; (joined main clauses)
    **Apply:** `1John.5.1` la: `est:` → `est;`

41. **5:2** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.5.2` la: `intellegimus,` → `intellegimus`

42. **5:3** (punct) 2.2 colon → ; before the connecting relative (a main clause)
    **Apply:** `1John.5.3` la: `obtemperāmus:` → `obtemperāmus;`

43. **5:4** (punct) 2.2 colon → ; (joined main clauses)
    **Apply:** `1John.5.4` la: `mundum:` → `mundum;`

44. **5:5** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.5.5` la: `crēdit,` → `crēdit`

45. **5:6** (punct) 2.2 verse-final colon → . (5:7 already begins Quoniam with a capital)
    **Apply:** `1John.5.6` la: `vēritās:` → `vēritās.`

46. **5:9** (punct) 2.2 verse-final colon → . (5:10 begins Quī crēdit, not the testimony's content)
    **Apply:** `1John.5.9` la: `dīxit:` → `dīxit.`

47. **5:10** (punct) 2.2 colon → , before the dependent quod clause
    **Apply:** `1John.5.10` la: `eum:` → `eum,`

48. **5:11** (punct) 2.2 verse-final colon → . (5:12 begins Quī Deī Fīlium habet)
    **Apply:** `1John.5.11` la: `est:` → `est.`

49. **5:12** (punct) 2.2 colon → ; (contrast)
    **Apply:** `1John.5.12` la: `habet:` → `habet;`

50. **5:15** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.5.15` la: `scīmus, ea` → `scīmus ea`

51. **5:19** (punct) 2.5 no comma before the acc.+inf.
    **Apply:** `1John.5.19` la: `Scīmus,` → `Scīmus`

52. **5:20** (punct) 2.5 no comma before the acc.+inf.; 2.2 colon → ;
    **Apply:** `1John.5.20` la: `item,` → `item`
    **Apply:** `1John.5.20` la: `Deum:` → `Deum;`

## Edge cases, for Nathan

**Decision:** accept 54, 55 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

53. **1:5** (punct) 2.4 relative clause closed before the acc.+inf. in apposition to hoc nūntium (edge: comma vs colon, and the acc.+inf. may hang on nūntiāmus)
    **Apply:** `1John.1.5` la: `nūntiāmus` → `nūntiāmus,`

54. **2:13** (slip) KJV versification: the children clause (TR γράφω ὑμῖν παιδία, Castellio Scrībō) ends 2:13 in the KJV; moved from 2:14
    **Apply:** `1John.2.13` la: `vīcistis.` → `vīcistis. Scrībō vōbīs, nātī, quia Patrem nōstis.`

55. **2:14** (slip) KJV versification: children clause moved to 2:13
    **Apply:** `1John.2.14` la: `14 Scrībō vōbīs, nātī, quia Patrem nōstis.` → `14`

56. **5:7** (punct) 2.5 no comma before et closing the list; 2.2 colon → ; (edge: inside the bracketed TR passage)
    **Apply:** `1John.5.7` la: `Sermō,` → `Sermō`
    **Apply:** `1John.5.7` la: `Sānctus:` → `Sānctus;`

57. **5:8** (punct) 2.5 no commas in an et … et list; 2.2 colon → ; (edge: the bracket's edge)
    **Apply:** `1John.5.8` la: `Spīritus,` → `Spīritus`
    **Apply:** `1John.5.8` la: `aqua,` → `aqua`
    **Apply:** `1John.5.8` la: `sanguis:` → `sanguis;`

58. **5:18** (punct,note) 2.2 colon → ; before nam (high); note edge: TR ἑαυτόν, SBLGNT αὐτόν (the one born of God keeps him: said of Christ)
    **Apply:** `1John.5.18` la: `peccāre:` → `peccāre;`
    **Apply:** `1John.5.18` la: `ipsum` → `ipsum\f + \fr 5:18 \ft Cōdicēs antīquiōrēs habent αὐτόν, ‘eum’.\f*`
