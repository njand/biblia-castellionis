# 1Tim: the final audit's changes

Built by `python -m pipeline audit 1Tim --proposals` from the readers' verses (`data/review/audit/1Tim/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:3** (punct) participle with words of its own marked off
    **Apply:** `1Tim.1.3` la: `tē` → `tē,`
    **Apply:** `1Tim.1.3` la: `proficīscēns` → `proficīscēns,`

2. **1:4** (punct) no comma before et joining two objects of one verb; none before comparative quam
    **Apply:** `1Tim.1.4` la: `attendant,` → `attendant`
    **Apply:** `1Tim.1.4` la: `pariunt,` → `pariunt`

3. **1:5** (punct) verse-final colon → . (v6 begins a sentence with relative connective)
    **Apply:** `1Tim.1.5` la: `proficīscēns:` → `proficīscēns.`

4. **1:8** (punct) no comma before acc.+inf.; colon → , since v9 continues with the participle (εἰδώς)
    **Apply:** `1Tim.1.8` la: `sānē,` → `sānē`
    **Apply:** `1Tim.1.8` la: `ūtātur:` → `ūtātur,`

5. **1:9** (punct) lower case: participle continues v8's sentence (comma after hoc kept as explanation of hoc)
    **Apply:** `1Tim.1.9` la: `Hoc` → `hoc`

6. **1:13** (punct) no commas before et joining predicates of one verb; verse-final colon → . (v14 Vērum begins a sentence)
    **Apply:** `1Tim.1.13` la: `maledicus,` → `maledicus`
    **Apply:** `1Tim.1.13` la: `īnfestus,` → `īnfestus`
    **Apply:** `1Tim.1.13` la: `fideī:` → `fideī.`

7. **1:17** (punct) colon before Āmēn → . (no speech, list or explanation)
    **Apply:** `1Tim.1.17` la: `sæcula:` → `sæcula.`

8. **1:18** (punct) quemadmodum clause marked off both sides
    **Apply:** `1Tim.1.18` la: `ut` → `ut,`

9. **1:19** (punct) no comma before -que joining two objects; colon → ;
    **Apply:** `1Tim.1.19` la: `habēns,` → `habēns`
    **Apply:** `1Tim.1.19` la: `cōnscientiam:` → `cōnscientiam;`

10. **2:1** (punct) ut clause marked off (completes Exhortor)
    **Apply:** `1Tim.2.1` la: `omnium` → `omnium,`

11. **2:4** (punct) no comma before et joining two infinitives of one vult
    **Apply:** `1Tim.2.4` la: `vult,` → `vult`

12. **2:9** (punct) no commas before aut joining words of one verb; verse-final colon → , since v10 sed continues the sentence
    **Apply:** `1Tim.2.9` la: `cincinnīs,` → `cincinnīs`
    **Apply:** `1Tim.2.9` la: `aurō,` → `aurō`
    **Apply:** `1Tim.2.9` la: `margarītīs,` → `margarītīs`
    **Apply:** `1Tim.2.9` la: `vestītū:` → `vestītū,`

13. **2:10** (punct) lower case: continues v9 (nōn … sed)
    **Apply:** `1Tim.2.10` la: `Sed` → `sed`

14. **2:13** (punct) verse-final colon → . (v14 Et begins a sentence)
    **Apply:** `1Tim.2.13` la: `Ēva:` → `Ēva.`

15. **2:14** (punct) colon → ; (contrast); verse-final colon → . (v15 begins a sentence)
    **Apply:** `1Tim.2.14` la: `est:` → `est;`
    **Apply:** `1Tim.2.14` la: `admīsit:` → `admīsit.`

16. **3:2** (punct) verse-final colon → , : the list of qualities runs on into v3
    **Apply:** `1Tim.3.2` la: `docendum:` → `docendum,`

17. **3:3** (punct) lower case: continues v2's list
    **Apply:** `1Tim.3.3` la: `Nōn` → `nōn`

18. **3:6** (punct) colon → , before the nē purpose clause
    **Apply:** `1Tim.3.6` la: `novītius:` → `novītius,`

19. **3:13** (punct) no comma before -que joining two objects of faciunt
    **Apply:** `1Tim.3.13` la: `faciunt,` → `faciunt`

20. **3:14** (punct) no comma before acc.+inf.
    **Apply:** `1Tim.3.14` la: `spērāns,` → `spērāns`

21. **4:1** (punct) no comma before the infinitive fore; none before -que joining two datives of addictī
    **Apply:** `1Tim.4.1` la: `dīcit,` → `dīcit`
    **Apply:** `1Tim.4.1` la: `fallācibus,` → `fallācibus`

22. **4:2** (punct) verse-final ; → , : v3 vetantium continues the genitives
    **Apply:** `1Tim.4.2` la: `cōnscientiam;` → `cōnscientiam,`

23. **4:4** (punct) lower case after v3's colon (explanation, as 3:1 sī); no comma between subject and infinitive
    **Apply:** `1Tim.4.4` la: `Vidēlicet` → `vidēlicet`
    **Apply:** `1Tim.4.4` la: `condita,` → `condita`

24. **4:6** (punct) no comma before -que joining two genitives of verbīs
    **Apply:** `1Tim.4.6` la: `verbīs,` → `verbīs`

25. **4:9** (punct) verse-final colon → . (v10 Nam begins a sentence)
    **Apply:** `1Tim.4.9` la: `digna:` → `digna.`

26. **4:10** (punct) no comma in et … et
    **Apply:** `1Tim.4.10` la: `labōrāmus,` → `labōrāmus`

27. **4:12** (punct) colon → ; (contrast, quīn)
    **Apply:** `1Tim.4.12` la: `dēspiciat:` → `dēspiciat;`

28. **4:16** (punct) no commas in et … et (twice); colon → ;
    **Apply:** `1Tim.4.16` la: `ipsīus,` → `ipsīus`
    **Apply:** `1Tim.4.16` la: `persevērā:` → `persevērā;`
    **Apply:** `1Tim.4.16` la: `servābis,` → `servābis`

29. **5:1** (punct) colons → , : a list of objects of exhortāre running into v2
    **Apply:** `1Tim.5.1` la: `exhortāre:` → `exhortāre,`
    **Apply:** `1Tim.5.1` la: `frātrēs:` → `frātrēs,`

30. **5:2** (punct) lower case: continues v1's list; colon → ,
    **Apply:** `1Tim.5.2` la: `Seniōrēs` → `seniōrēs`
    **Apply:** `1Tim.5.2` la: `mātrēs:` → `mātrēs,`

31. **5:4** (punct) no comma before aut / -que / et joining words of one verb (×3)
    **Apply:** `1Tim.5.4` la: `habet,` → `habet`
    **Apply:** `1Tim.5.4` la: `colere,` → `colere`
    **Apply:** `1Tim.5.4` la: `est,` → `est`

32. **5:5** (punct) verse-final colon → . (v6 At begins a sentence)
    **Apply:** `1Tim.5.5` la: `diēs:` → `diēs.`

33. **5:8** (punct) parenthesis præsertim domesticōrum closed
    **Apply:** `1Tim.5.8` la: `domesticōrum` → `domesticōrum,`

34. **5:11** (punct) verse-final colon → , : v12 continues with the predicate damnandæ (Greek ἔχουσαι)
    **Apply:** `1Tim.5.11` la: `volunt:` → `volunt,`

35. **5:12** (punct) lower case: continues v11
    **Apply:** `1Tim.5.12` la: `Eō` → `eō`

36. **5:13** (punct) colon → ; ; no comma before et joining two adjectives
    **Apply:** `1Tim.5.13` la: `domōs:` → `domōs;`
    **Apply:** `1Tim.5.13` la: `nūgācēs,` → `nūgācēs`

37. **5:16** (punct) colon → ; (two joined commands)
    **Apply:** `1Tim.5.16` la: `iīs:` → `iīs;`

38. **5:21** (punct) no commas before -que / et joining genitives of one cōnspectū
    **Apply:** `1Tim.5.21` la: `Deī,` → `Deī`
    **Apply:** `1Tim.5.21` la: `Chrīstī,` → `Chrīstī`

39. **5:23** (punct) no comma before et joining two objects of propter
    **Apply:** `1Tim.5.23` la: `stomachum,` → `stomachum`

40. **5:24** (punct) colon → ; (contrast)
    **Apply:** `1Tim.5.24` la: `anteveniunt:` → `anteveniunt;`

41. **5:25** (punct) relative clause closed by a comma
    **Apply:** `1Tim.5.25` la: `habent` → `habent,`

42. **6:2** (punct) no comma before -que joining two predicates of one sunt
    **Apply:** `1Tim.6.2` la: `fīdentēs,` → `fīdentēs`

43. **6:3** (punct) no comma before -que joining two datives of accēdit
    **Apply:** `1Tim.6.3` la: `dictīs,` → `dictīs`

44. **6:4** (punct) colon → , before the relative clause ex quibus (list runs into v5)
    **Apply:** `1Tim.6.4` la: `labōrat:` → `labōrat,`

45. **6:5** (punct) no comma before et joining two genitive participles
    **Apply:** `1Tim.6.5` la: `corruptōrum,` → `corruptōrum`

46. **6:9** (punct) no commas before et / -que joining objects of one in … incidunt
    **Apply:** `1Tim.6.9` la: `temptātiōnem,` → `temptātiōnem`
    **Apply:** `1Tim.6.9` la: `laqueum,` → `laqueum`

47. **6:10** (punct) colon → ;
    **Apply:** `1Tim.6.10` la: `avāritia:` → `avāritia;`

48. **6:12** (punct) colon → ; between two commands
    **Apply:** `1Tim.6.12` la: `certāmen:` → `certāmen;`

49. **6:15** (punct) no comma before -que / et joining words of one subject
    **Apply:** `1Tim.6.15` la: `ille,` → `ille`
    **Apply:** `1Tim.6.15` la: `rēx,` → `rēx`

50. **6:16** (punct) no comma in neque … neque; colon before Āmēn → . (as 1:17)
    **Apply:** `1Tim.6.16` la: `vīdit,` → `vīdit`
    **Apply:** `1Tim.6.16` la: `æternum:` → `æternum.`

51. **6:17** (punct) colon before sed → , ; verse-final colon → , : v18's ut clauses continue dēnūntiā
    **Apply:** `1Tim.6.17` la: `dīvitiīs:` → `dīvitiīs,`
    **Apply:** `1Tim.6.17` la: `fruitiōnem:` → `fruitiōnem,`

52. **6:18** (punct) lower case: continues v17
    **Apply:** `1Tim.6.18` la: `Ut` → `ut`

53. **6:20** (punct) no comma before et joining two ablatives of ā; verse-final colon → . (v21 Quam begins a sentence)
    **Apply:** `1Tim.6.20` la: `vānitāte,` → `vānitāte`
    **Apply:** `1Tim.6.20` la: `scientia:` → `scientia.`

## Edge cases, for Nathan

**Decision:** 

54. **1:1** (note,punct) TR-only Κυρίου bracketed (decision 52); no comma before et joining genitives under one ex mandātō
    **Apply:** `1Tim.1.1` la: `nostrī,` → `nostrī`
    **Apply:** `1Tim.1.1` la: `Dominī` → `[Dominī]`

55. **1:2** (note,punct) TR-only ἡμῶν bracketed; no comma before et joining objects of one ā
    **Apply:** `1Tim.1.2` la: `nostrō,` → `[nostrō]`

56. **1:6** (punct) comma moved: participle phrase marked off, none between subject quīdam and verb (edge: participle phrase placement)
    **Apply:** `1Tim.1.6` la: `aberrantēs quīdam,` → `aberrantēs, quīdam`

57. **1:12** (note) TR-only Καὶ bracketed (decision 52)
    **Apply:** `1Tim.1.12` la: `Et` → `[Et]`

58. **1:15** (punct) no comma before et (one verb); comma → colon before the saying it leads up to (edge: colon vs no stop before acc.+inf.)
    **Apply:** `1Tim.1.15` la: `est,` → `est`
    **Apply:** `1Tim.1.15` la: `digna,` → `digna:`

59. **2:3** (note,punct) TR-only γὰρ bracketed (decision 52); no comma before -que joining two predicates of one est
    **Apply:** `1Tim.2.3` la: `enim` → `[enim]`
    **Apply:** `1Tim.2.3` la: `est,` → `est`

60. **2:6** (punct) colon → . before the relative connective (new subject); no comma before et (one verb); verse-final . → , since v7 is a parenthesis followed by the apposition magister (edge)
    **Apply:** `1Tim.2.6` la: `dedit: quam` → `dedit. Quam`
    **Apply:** `1Tim.2.6` la: `sum,` → `sum`
    **Apply:** `1Tim.2.6` la: `cōnstitūtus.` → `cōnstitūtus,`

61. **2:7** (punct) lower case: parenthesis inside v6's sentence, magister in apposition to ego (edge: goes with 2:6)
    **Apply:** `1Tim.2.7` la: `Vērum` → `vērum`

62. **2:15** (note,punct) R: Castellio's singular vs Greek plural (who must remain in faith; teaching); no commas in the et … et list (edge: is a note warranted)
    **Apply:** `1Tim.2.15` la: `mānserit` → `mānserit\f + \fr 2:15 \ft Græcē μείνωσιν, ‘mānserint’.\f*`
    **Apply:** `1Tim.2.15` la: `fidē,` → `fidē`
    **Apply:** `1Tim.2.15` la: `cāritāte,` → `cāritāte`

63. **6:6** (para,punct) no comma before et joining two subjects of Est; \p removed: Est vērō takes up v5's quæstū, no turn, NRSVue none (edge)
    **Apply:** `1Tim.6.6` la: `\p \v 6` → `\v 6`
    **Apply:** `1Tim.6.6` la: `pietās,` → `pietās`

64. **6:7** (note) TR-only δῆλον bracketed (decision 52; NRSVue notes the variant)
    **Apply:** `1Tim.6.7` la: `profectō` → `[profectō]`
