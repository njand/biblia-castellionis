# Phil: the final audit's changes

Built by `python -m pipeline audit Phil --proposals` from the readers' verses (`data/review/audit/Phil/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:5** (punct) 2.2 verse-final colon → , (v. 6 participle cōnfīdēns continues the sentence)
    **Apply:** `Phil.1.5` la: `participāverītis:` → `participāverītis,`

2. **1:6** (punct) 2.2 verse-final colon → . (v. 7 Quemadmodum begins a sentence)
    **Apply:** `Phil.1.6` la: `Chrīstī:` → `Chrīstī.`

3. **1:8** (punct) 2.2 verse-final colon → . (v. 9 Atque hoc precor new sentence)
    **Apply:** `Phil.1.8` la: `dēsīderō:` → `dēsīderō.`

4. **1:13** (punct) 2.2 verse-final colon → . (v. 14 Adeō begins with a capital)
    **Apply:** `Phil.1.13` la: `cūnctīs:` → `cūnctīs.`

5. **1:15** (punct) 2.5 no comma before ac joining words; 2.4 quod-clause marked off both sides
    **Apply:** `Phil.1.15` la: `invidē,` → `invidē`
    **Apply:** `Phil.1.15` la: `etiam` → `etiam,`

6. **1:16** (punct) 2.5 no comma before acc.+inf.; 2.2 verse-final colon → . (v. 17 Iī vērō new sentence)
    **Apply:** `Phil.1.16` la: `putantēs,` → `putantēs`
    **Apply:** `Phil.1.16` la: `vinculīs:` → `vinculīs.`

7. **1:17** (punct) 2.5 no comma before acc.+inf. eum esse mē
    **Apply:** `Phil.1.17` la: `scientēs,` → `scientēs`

8. **1:18** (punct) 2.1 capital after ?; 2.2 colon → , before the relative id quod
    **Apply:** `Phil.1.18` la: `certē` → `Certē`
    **Apply:** `Phil.1.18` la: `pūblicātur:` → `pūblicātur,`

9. **1:19** (punct) 2.5 no comma before acc.+inf.; none before et joining two nouns
    **Apply:** `Phil.1.19` la: `enim,` → `enim`
    **Apply:** `Phil.1.19` la: `precēs,` → `precēs`

10. **1:20** (punct) 2.2 colon → , (exspectō … spērō coordinated inside the quemadmodum clause)
    **Apply:** `Phil.1.20` la: `exspectō:` → `exspectō,`

11. **1:22** (punct) 2.4 indirect question utrum ēligam marked off
    **Apply:** `Phil.1.22` la: `ēligam` → `ēligam,`

12. **1:23** (punct) 2.5 no comma before ac joining two infinitives of cupiō
    **Apply:** `Phil.1.23` la: `cupiō,` → `cupiō`

13. **1:24** (punct) 2.5 no comma between subject (infinitive) and verb
    **Apply:** `Phil.1.24` la: `manēre,` → `manēre`

14. **1:25** (punct) 2.5 no comma before acc.+inf., before et joining infinitives, before -que joining nouns
    **Apply:** `Phil.1.25` la: `sciō,` → `sciō`
    **Apply:** `Phil.1.25` la: `mānsūrum,` → `mānsūrum`
    **Apply:** `Phil.1.25` la: `profectum,` → `profectum`

15. **1:27** (punct) 2.5 no comma before acc.+inf. eōs esse vōs
    **Apply:** `Phil.1.27` la: `audiam,` → `audiam`

16. **1:28** (punct) 2.5 no comma in an et … et list
    **Apply:** `Phil.1.28` la: `exitiī,` → `exitiī`

17. **1:30** (punct) 2.5 no comma in et … et
    **Apply:** `Phil.1.30` la: `vīdistis,` → `vīdistis`

18. **2:3** (punct) 2.2 verse-final colon → , (v. 4 a second participle phrase of the same sentence)
    **Apply:** `Phil.2.3` la: `exīstimantēs:` → `exīstimantēs,`

19. **2:4** (punct) 2.1 lower case: the participle phrase continues v. 3's sentence
    **Apply:** `Phil.2.4` la: `Nōn` → `nōn`

20. **2:7** (punct) 2.5 no comma after ut before the ablative absolute; 2.2 colon → ; (two main clauses joined in sense)
    **Apply:** `Phil.2.7` la: `ut,` → `ut`
    **Apply:** `Phil.2.7` la: `similis:` → `similis;`

21. **2:10** (punct) 2.5 no commas in an et … et list; 2.2 verse-final colon → , (v. 11 continues the ut-clause)
    **Apply:** `Phil.2.10` la: `cælestium,` → `cælestium`
    **Apply:** `Phil.2.10` la: `terrestrium,` → `terrestrium`
    **Apply:** `Phil.2.10` la: `subterrāneōrum:` → `subterrāneōrum,`

22. **2:11** (punct) 2.1 lower case (ut-clause continues from v. 10); 2.5 no comma before acc.+inf.
    **Apply:** `Phil.2.11` la: `Omnisque` → `omnisque`
    **Apply:** `Phil.2.11` la: `cōnfiteātur,` → `cōnfiteātur`

23. **2:13** (punct) 2.5 no comma between relative subject and verb; none in et … et
    **Apply:** `Phil.2.13` la: `benevolentiā,` → `benevolentiā`
    **Apply:** `Phil.2.13` la: `velītis,` → `velītis`

24. **2:14** (punct) 2.5 no comma before -que joining nouns; 2.2 verse-final colon → , (v. 15 ut-clause depends on facite)
    **Apply:** `Phil.2.14` la: `fremitibus,` → `fremitibus`
    **Apply:** `Phil.2.14` la: `cōgitātiōnibus:` → `cōgitātiōnibus,`

25. **2:19** (punct) 2.5 no comma before the infinitive fore
    **Apply:** `Phil.2.19` la: `autem,` → `autem`

26. **2:20** (punct) 2.2 verse-final colon → . (v. 21 Omnēs enim new sentence)
    **Apply:** `Phil.2.20` la: `cūret:` → `cūret.`

27. **2:24** (punct) 2.5 no comma before the infinitive fore
    **Apply:** `Phil.2.24` la: `autem,` → `autem`

28. **2:29** (punct) 2.2 verse-final colon → . (v. 30 Nam new sentence)
    **Apply:** `Phil.2.29` la: `habēte:` → `habēte.`

29. **3:1** (punct) 2.5 no comma between the infinitive subject and its verbs; none in neque … et
    **Apply:** `Phil.3.1` la: `scrībere,` → `scrībere`
    **Apply:** `Phil.3.1` la: `piget,` → `piget`

30. **3:3** (punct) 2.2 verse-final colon → . (v. 4 Quamquam, corrective, begins a sentence); note kept
    **Apply:** `Phil.3.3` la: `frētī:` → `frētī.`

31. **3:10** (punct) 2.5 no comma before -que joining words, none in et … et; 2.2 verse-final colon → , (v. 11 sī-clause continues)
    **Apply:** `Phil.3.10` la: `eum,` → `eum`
    **Apply:** `Phil.3.10` la: `vim,` → `vim`
    **Apply:** `Phil.3.10` la: `cōnfōrmor:` → `cōnfōrmor,`

32. **3:11** (punct) 2.1 lower case: the sī-clause belongs to the sentence of vv. 8–10
    **Apply:** `Phil.3.11` la: `Sī` → `sī`

33. **3:12** (punct) 2.5 no comma before aut joining words that share a verb
    **Apply:** `Phil.3.12` la: `sim,` → `sim`

34. **3:18** (punct) 2.5 no comma in et … et; 2.2 verse-final colon → . (v. 19 Quōrum begins a sentence)
    **Apply:** `Phil.3.18` la: `dīxī,` → `dīxī`
    **Apply:** `Phil.3.18` la: `hostēs:` → `hostēs.`

35. **3:19** (punct) 2.2 colons → , before the relative clauses; 2.5 no comma in et … et
    **Apply:** `Phil.3.19` la: `exitium:` → `exitium,`
    **Apply:** `Phil.3.19` la: `habent,` → `habent`
    **Apply:** `Phil.3.19` la: `conlocant:` → `conlocant,`

36. **4:3** (punct) 2.5 no comma before -que joining nouns
    **Apply:** `Phil.4.3` la: `Clēmente,` → `Clēmente`

37. **4:6** (punct) 2.2 verse-final colon → . (v. 7 Et dīvīna pāx new sentence)
    **Apply:** `Phil.4.6` la: `dēclārentur:` → `dēclārentur.`

38. **4:8** (punct) 2.5 no comma before et joining two sī-clauses that share est
    **Apply:** `Phil.4.8` la: `virtūs,` → `virtūs`

39. **4:9** (punct) 2.5 no commas in the polysyndeton et … et
    **Apply:** `Phil.4.9` la: `didicistis,` → `didicistis`
    **Apply:** `Phil.4.9` la: `accēpistis,` → `accēpistis`
    **Apply:** `Phil.4.9` la: `audīstis,` → `audīstis`

40. **4:12** (punct) 2.5 no comma before the infinitives of ēdoctus sum
    **Apply:** `Phil.4.12` la: `sum,` → `sum`

41. **4:16** (punct) 2.2 verse-final colon → . (v. 17 Nōn quia begins a sentence)
    **Apply:** `Phil.4.16` la: `mīsistis:` → `mīsistis.`

42. **4:20** (punct) 2.2 colon → . before Āmēn (not speech, explanation, list or title)
    **Apply:** `Phil.4.20` la: `sæcula:` → `sæcula.`

43. **4:23** (punct) 2.2 colon → . before [Āmēn.]
    **Apply:** `Phil.4.23` la: `omnibus:` → `omnibus.`

## Edge cases, for Nathan

**Decision:** accept 48, 49, 53, 54 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

44. **1:7** (punct) 2.5 no comma before acc.+inf. (æquum est mē … sentīre); et … et list; edge: colon → , before the resumptive vōs omnēs; inquam marked off
    **Apply:** `Phil.1.7` la: `est,` → `est`
    **Apply:** `Phil.1.7` la: `meīs,` → `meīs`
    **Apply:** `Phil.1.7` la: `dictiōne,` → `dictiōne`
    **Apply:** `Phil.1.7` la: `cōnfirmātiōne:` → `cōnfirmātiōne,`
    **Apply:** `Phil.1.7` la: `omnēs` → `omnēs,`

45. **1:21** (para) 2.6 Nam continues the thought; NRSVue no break; remove \p
    **Apply:** `Phil.1.21` la: `\p \v 21` → `\v 21`

46. **2:5** (para) 2.6 Nam continues the exhortation of 1–4; NRSVue no break; remove \p
    **Apply:** `Phil.2.5` la: `\p \v 5` → `\v 5`

47. **2:6** (punct) 2.4 cum-clause marked off both sides (edge: comma after the relative quī)
    **Apply:** `Phil.2.6` la: `quī` → `quī,`

48. **2:15** (slip,punct) S: vītālem doctrīnam sustinentēs = λόγον ζωῆς ἐπέχοντες, KJV and SBLGNT v. 16: moved; 2.1 Ut → ut (depends on v. 14 facite); edge: colon → ; before the connecting relative with imperative
    **Apply:** `Phil.2.15` la: `Ut` → `ut`
    **Apply:** `Phil.2.15` la: `hominum:` → `hominum;`
    **Apply:** `Phil.2.15` la: `lūmināria, vītālem doctrīnam sustinentēs,` → `lūmināria,`

49. **2:16** (slip) S: words moved from v. 15 (Greek λόγον ζωῆς ἐπέχοντες opens v. 16)
    **Apply:** `Phil.2.16` la: `16` → `16 vītālem doctrīnam sustinentēs,`

50. **2:25** (punct) 2.5 no comma before acc.+inf., before -que and et joining nouns; edge: verse-final . → , (v. 26 Quandoquidem is subordinate)
    **Apply:** `Phil.2.25` la: `putāvī,` → `putāvī`
    **Apply:** `Phil.2.25` la: `collēgam,` → `collēgam`
    **Apply:** `Phil.2.25` la: `apostolum,` → `apostolum`
    **Apply:** `Phil.2.25` la: `mittere.` → `mittere,`

51. **2:26** (punct) 2.1 edge: lower case, the quandoquidem-clause depends on v. 25 (Greek ἐπειδή after a comma)
    **Apply:** `Phil.2.26` la: `Quandoquidem` → `quandoquidem`

52. **2:27** (punct) 2.2 edge: colon → , (an extension, not an explanation)
    **Apply:** `Phil.2.27` la: `est:` → `est,`

53. **3:13** (slip,punct) S: forgetting/reaching forth (ἓν δέ … ἐπεκτεινόμενος) is v. 13 in SBLGNT and KJV: moved from v. 14; colon → ; (contrast)
    **Apply:** `Phil.3.13` la: `arbitror:` → `arbitror; vērumtamen, quæ sunt ā tergō, oblīvīscēns, et ad anteriōra mē intendēns,`

54. **3:14** (slip) S: v. 14 begins at κατὰ σκοπὸν διώκω; the participle phrase moved to v. 13
    **Apply:** `Phil.3.14` la: `Vērumtamen, quæ sunt ā tergō, oblīvīscēns, et ad anteriōra mē intendēns, ad` → `ad`

55. **4:2** (para) 2.6 new section: the appeal to Euodia and Syntyche after the closing charge of v. 1; NRSVue breaks
    **Apply:** `Phil.4.2` la: `\v 2` → `\p \v 2`

56. **4:10** (punct) 2.2 edge: colon → , before the tametsī-clause (dependent; no ; allowed)
    **Apply:** `Phil.4.10` la: `cūra:` → `cūra,`

57. **4:18** (punct) 2.2 edge: colon → ; (an intensification, not an explanation)
    **Apply:** `Phil.4.18` la: `abundō:` → `abundō;`
