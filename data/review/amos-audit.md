# Amos: the final audit's changes

Built by `python -m pipeline audit Amos --proposals` from the readers' verses (`data/review/audit/Amos/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **7:9** (form) form: genitive plural -ārum is long (Isaacidarum lacks the macron; 1738 leaf 1037 line 60 Isaacidarum)
    **Apply:** `Amos.7.9` la: `Isaacidarum` → `Isaacidārum`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:1** (punct) 2.3 colon before the relative quæ → ,
    **Apply:** `Amos.1.1` la: `fuit:` → `fuit,`

3. **1:2** (punct) 2.4 no comma before et joining the two participles of one ablative absolute
    **Apply:** `Amos.1.2` la: `Jōva,` → `Jōva`

4. **1:3** (punct) 2.4 no comma before -que joining words (as 1:6, 1:9, 1:13)
    **Apply:** `Amos.1.3` la: `Damascēnōrum,` → `Damascēnōrum`

5. **1:4** (punct) 2.2 verse-final colon → ; (1:5 goes on lowercase)
    **Apply:** `Amos.1.4` la: `arcēs:` → `arcēs;`

6. **1:5** (punct) 2.4 no comma before et sharing excīdam; 2.2 colon → ;
    **Apply:** `Amos.1.5` la: `Bacathavene,` → `Bacathavene`
    **Apply:** `Amos.1.5` la: `Bethedene:` → `Bethedene;`

7. **1:7** (punct) 2.2 verse-final colon → ;
    **Apply:** `Amos.1.7` la: `arcēs:` → `arcēs;`

8. **1:8** (punct) 4B no comma in short et … et list; 2.2 colon → ;; colon before inquit → ,
    **Apply:** `Amos.1.8` la: `habitātōrēs,` → `habitātōrēs`
    **Apply:** `Amos.1.8` la: `convertam:` → `convertam;`
    **Apply:** `Amos.1.8` la: `reliquiæ:` → `reliquiæ,`

9. **1:11** (punct) 2.4 no comma before -que joining words; no comma after et before the ablative absolute
    **Apply:** `Amos.1.11` la: `Idūmæōrum,` → `Idūmæōrum`
    **Apply:** `Amos.1.11` la: `et,` → `et`

10. **1:14** (punct) 2.2 verse-final colon → ;
    **Apply:** `Amos.1.14` la: `procellōsō:` → `procellōsō;`

11. **1:15** (punct) colon before inquit → ,
    **Apply:** `Amos.1.15` la: `proceribus:` → `proceribus,`

12. **2:2** (punct) 2.2 colon → ;
    **Apply:** `Amos.2.2` la: `arcēs:` → `arcēs;`

13. **2:3** (punct) colon before inquit → ,
    **Apply:** `Amos.2.3` la: `perimam:` → `perimam,`

14. **2:6** (punct) 2.4 no comma before et joining objects of one verb
    **Apply:** `Amos.2.6` la: `argentō,` → `argentō`

15. **2:9** (punct) 4B no commas in short et … et lists; 2.2 colon → ;
    **Apply:** `Amos.2.9` la: `cedrōs,` → `cedrōs`
    **Apply:** `Amos.2.9` la: `rōbora:` → `rōbora;`
    **Apply:** `Amos.2.9` la: `super,` → `super`

16. **2:11** (punct) 2.4 no comma before et joining phrases of one verb
    **Apply:** `Amos.2.11` la: `vātēs,` → `vātēs`

17. **3:2** (punct) 2.2 colon → ;
    **Apply:** `Amos.3.2` la: `nātiōnibus:` → `nātiōnibus;`

18. **3:4** (punct) 2.5 capital after ? (new question)
    **Apply:** `Amos.3.4` la: `num` → `Num`

19. **3:5** (punct) 2.5 capital after ? (new question)
    **Apply:** `Amos.3.5` la: `num` → `Num`

20. **3:9** (punct) 2.4 no comma before -que joining phrases of one verb
    **Apply:** `Amos.3.9` la: `Azōtiās,` → `Azōtiās`

21. **3:12** (punct) 2.4 ut … sīc: the ut clause closed by a comma (colon → ,); no comma before aut/et joining words of one verb
    **Apply:** `Amos.3.12` la: `crūra,` → `crūra`
    **Apply:** `Amos.3.12` la: `auriculam:` → `auriculam,`
    **Apply:** `Amos.3.12` la: `spondīs,` → `spondīs`

22. **4:1** (punct) 2.3 colon between relative clauses → ,
    **Apply:** `Amos.4.1` la: `quassātis:` → `quassātis,`

23. **4:2** (punct) 2.4 no comma before the accusative and infinitive; none before -que joining objects of one verb
    **Apply:** `Amos.4.2` la: `suam,` → `suam`
    **Apply:** `Amos.4.2` la: `scūtīs,` → `scūtīs`

24. **4:5** (punct) 2.3 colon before dependent quandoquidem → ,
    **Apply:** `Amos.4.5` la: `nūntiāte:` → `nūntiāte,`

25. **4:6** (punct) 2.4 no comma before -que joining objects of one verb
    **Apply:** `Amos.4.6` la: `immūnitātem,` → `immūnitātem`

26. **4:8** (punct) 2.2 colon → ;
    **Apply:** `Amos.4.8` la: `satiārentur:` → `satiārentur;`

27. **4:9** (punct) 2.4 no serial comma before ac; 2.2 colon → ;
    **Apply:** `Amos.4.9` la: `fīcētōrum,` → `fīcētōrum`
    **Apply:** `Amos.4.9` la: `ērūca:` → `ērūca;`

28. **4:10** (punct) 2.2 colon → ;
    **Apply:** `Amos.4.10` la: `exhālārent:` → `exhālārent;`

29. **4:11** (punct) 2.2 colon → ;
    **Apply:** `Amos.4.11` la: `ēreptī:` → `ēreptī;`

30. **4:12** (punct) 2.2 colon → ;
    **Apply:** `Amos.4.12` la: `Isrāēlīta:` → `Isrāēlīta;`

31. **5:3** (punct) 2.2 the oracle after Sīc dīcit takes a colon, lowercase as 5:4 and the book; colon between parallel clauses → ;
    **Apply:** `Amos.5.3` la: `Jōva.` → `Jōva:`
    **Apply:** `Amos.5.3` la: `Quæ` → `quæ`
    **Apply:** `Amos.5.3` la: `centum:` → `centum;`

32. **5:4** (punct) 2.2 verse-final colon → ; (5:5 goes on lowercase)
    **Apply:** `Amos.5.4` la: `vīvētis:` → `vīvētis;`

33. **5:5** (punct) ; before nam
    **Apply:** `Amos.5.5` la: `concēdite:` → `concēdite;`

34. **5:8** (punct) 2.3 colons between the relative clauses and before 5:9's quī → ,
    **Apply:** `Amos.5.8` la: `fēcit:` → `fēcit,`
    **Apply:** `Amos.5.8` la: `obscūrat:` → `obscūrat,`
    **Apply:** `Amos.5.8` la: `nōminātur:` → `nōminātur,`

35. **5:11** (punct) 2.2 colon → ;
    **Apply:** `Amos.5.11` la: `dēgētis:` → `dēgētis;`

36. **5:16** (punct) 2.2 verse-final colon → ; (5:17 goes on lowercase)
    **Apply:** `Amos.5.16` la: `perītī:` → `perītī;`

37. **5:19** (punct) 2.3 colon inside the comparative clause before aut → ,
    **Apply:** `Amos.5.19` la: `ursō:` → `ursō,`

38. **5:20** (punct) 2.2 colon → , (more predicates, no announcement); no comma before et joining adjectives
    **Apply:** `Amos.5.20` la: `lūcidus:` → `lūcidus,`
    **Apply:** `Amos.5.20` la: `cālīginōsus,` → `cālīginōsus`

39. **5:23** (punct) 2.2 colon → ;
    **Apply:** `Amos.5.23` la: `turbam:` → `turbam;`

40. **5:26** (punct) 2.2 verse-final colon → ; (5:27 itaque)
    **Apply:** `Amos.5.26` la: `fēcerātis:` → `fēcerātis;`

41. **6:4** (punct) 4B no comma in short et … et list; 2.3 colon between relative clauses → ,
    **Apply:** `Amos.6.4` la: `agnōs,` → `agnōs`
    **Apply:** `Amos.6.4` la: `comedunt:` → `comedunt,`

42. **6:5** (punct) 2.3 colon between relative clauses → ,
    **Apply:** `Amos.6.5` la: `commentī:` → `commentī,`

43. **6:8** (punct) 2.4 comma before et opening a main clause with its own verb (adficiam)
    **Apply:** `Amos.6.8` la: `ōdī` → `ōdī,`

44. **6:12** (punct) 2.5 capital after ? (a new question); 2.4 no comma before et joining objects of one verb
    **Apply:** `Amos.6.12` la: `ut vōs` → `Ut vōs`
    **Apply:** `Amos.6.12` la: `fel,` → `fel`

45. **6:13** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Amos.6.13` la: `jactantēs,` → `jactantēs`

46. **7:2** (punct) 2.4 parenthetical quæsō marked off
    **Apply:** `Amos.7.2` la: `ignōsce` → `ignōsce,`

47. **7:3** (para,punct) 2.7 change of speaker (NRSVue breaks here); 2.2 colon before a speech with inquit → .
    **Apply:** `Amos.7.3` la: `\v 3` → `\p \v 3`
    **Apply:** `Amos.7.3` la: `Jōva:` → `Jōva.`

48. **7:5** (punct) 2.4 parenthetical quæsō marked off
    **Apply:** `Amos.7.5` la: `dēsine` → `dēsine,`

49. **7:6** (para,punct) 2.7 change of speaker (NRSVue breaks here); comma before a speech with its own inquit → . (as 7:3)
    **Apply:** `Amos.7.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Amos.7.6` la: `Jōva,` → `Jōva.`

50. **7:12** (punct) 2.2 a speech with no inquit takes a colon; 2.4 vocative marked off
    **Apply:** `Amos.7.12` la: `Amasīās. “Fātidice` → `Amasīās: “Fātidice,`

51. **7:13** (punct) ; before nam; 2.4 no comma before -que joining nouns of one verb
    **Apply:** `Amos.7.13` la: `vāticinārī:` → `vāticinārī;`
    **Apply:** `Amos.7.13` la: `domus,` → `domus`

52. **7:14** (punct) 4B no commas in short neque … neque list; no comma before et joining nouns
    **Apply:** `Amos.7.14` la: `ego,` → `ego`
    **Apply:** `Amos.7.14` la: `bubulcus,` → `bubulcus`

53. **8:7** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Amos.8.7` la: `superbiā,` → `superbiā`

54. **8:8** (punct) 2.5 capital after ? (new question); 2.4 participle phrase marked off (as 9:5)
    **Apply:** `Amos.8.8` la: `nōn lūgēbunt` → `Nōn lūgēbunt`
    **Apply:** `Amos.8.8` la: `tōta` → `tōta,`

55. **8:10** (punct) 4B no comma in short et … et list; 2.4 cum clause marked off
    **Apply:** `Amos.8.10` la: `centōnibus,` → `centōnibus`
    **Apply:** `Amos.8.10` la: `est cum` → `est, cum`

56. **8:11** (punct) 2.4 no comma before aut joining nouns of one verb
    **Apply:** `Amos.8.11` la: `pānis,` → `pānis`

57. **8:12** (punct) 2.3 verse-final colon before 8:13's dependent cum clause → ,
    **Apply:** `Amos.8.12` la: `inveniant:` → `inveniant,`

58. **8:14** (punct) 2.3 colon closing the relative clause → ,
    **Apply:** `Amos.8.14` la: `iter”:` → `iter”,`

59. **9:2** (punct) 2.2 colons → ;
    **Apply:** `Amos.9.2` la: `petet:` → `petet;`
    **Apply:** `Amos.9.2` la: `dētraham:` → `dētraham;`

60. **9:3** (punct) 5A no comma after et before the nested clause; 2.2 colons → ;
    **Apply:** `Amos.9.3` la: `et,` → `et`
    **Apply:** `Amos.9.3` la: `petam:` → `petam;`
    **Apply:** `Amos.9.3` la: `eōs:` → `eōs;`

61. **9:4** (punct) 5A no comma after et before the nested clause
    **Apply:** `Amos.9.4` la: `et,` → `et`

62. **9:5** (punct) 2.3 verse-final colon before 9:6's relative → ,
    **Apply:** `Amos.9.5` la: `Ægyptius:` → `Ægyptius,`

63. **9:6** (punct) 2.3 colon between relative clauses → ,
    **Apply:** `Amos.9.6` la: `terrā:` → `terrā,`

64. **9:7** (punct) 2.2 colon → ;; 4B no commas in short et … et list
    **Apply:** `Amos.9.7` la: `Jōva:` → `Jōva;`
    **Apply:** `Amos.9.7` la: `Ægyptō,` → `Ægyptō`
    **Apply:** `Amos.9.7` la: `Cappadociā,` → `Cappadociā`

65. **9:8** (punct) 2.3 ; after the cum clause → ,; verse-final colon before 9:9's sed → ,
    **Apply:** `Amos.9.8` la: `aboleam;` → `aboleam,`
    **Apply:** `Amos.9.8` la: `Jōva:` → `Jōva,`

66. **9:13** (punct) 4B no comma in et … et sharing attingat; 2.2 verse-final colon → ;
    **Apply:** `Amos.9.13` la: `arātor,` → `arātor`
    **Apply:** `Amos.9.13` la: `circumfluant:` → `circumfluant;`

67. **9:14** (punct) 2.2 colons → ;
    **Apply:** `Amos.9.14` la: `bibent:` → `bibent;`
    **Apply:** `Amos.9.14` la: `vēscentur:` → `vēscentur;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

68. **7:8** (para) 2.7 \p at each change of speaker
    **Apply:** `Amos.7.8` la: `“Āmōse?”` → `“Āmōse?” \p`
    **Apply:** `Amos.7.8` la: `inquam.` → `inquam. \p`

69. **8:2** (para) 2.7 \p at each change of speaker (note checked: accurate, at its word)
    **Apply:** `Amos.8.2` la: `inquit.` → `inquit. \p`
    **Apply:** `Amos.8.2` la: `æstīvam.”` → `æstīvam.” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 12. 2:8 *multātīcium* for 1738's *multatitium* (leaf 1034 line 12): Gaffiot's *multātīcius*, beside *pignorātīciīs* in the same verse, as the approved rules *empticius* and *insiticius* follow Gaffiot word by word. The rest are punctuation: colons before *is est nōmine* (4:13) and an accusative and infinitive (7:11), *Heu …!* (5:18, 6:1), 6:2's indirect question without ?, new sentences (6:3, 8:3), paragraphs at each speaker in 6:10, one question over 8:5–6, and 9:1.

Words checked and kept: *Jōsēphī*, *Jōsēphēōrum* (the name, not the hedge).

70. **2:8** (form) form? multātītium (1738 leaf 1034 line 12 multatitium) against Gaffiot multātīcius (macron tool); the verse has pignorātīciīs with c; Claude to decide whether -titium is a spelling to normalize
    **Apply:** `Amos.2.8` la: `multātītium` → `multātīcium`

71. **4:13** (punct) 2.4 no comma before -que joining nouns (high); edge: colon before is est nōmine → ; (or keep as announcing the name?)
    **Apply:** `Amos.4.13` la: `conditor,` → `conditor`
    **Apply:** `Amos.4.13` la: `supergraditur:` → `supergraditur;`

72. **5:18** (punct) 2.1 ! after exclamatory heu, capital; 2.5 capital after ? (connecting relative begins a sentence); 2.3 colon before 5:19's perinde ac sī → ,; edge: the ! and Quī
    **Apply:** `Amos.5.18` la: `cupitis:` → `cupitis!`
    **Apply:** `Amos.5.18` la: `quōrsum` → `Quōrsum`
    **Apply:** `Amos.5.18` la: `quī tenebricōsus` → `Quī tenebricōsus`
    **Apply:** `Amos.5.18` la: `lūcidus:` → `lūcidus,`

73. **6:1** (punct,para) 2.4 no comma before et sharing heu (high); edge: brackets round the relative → commas; verse-final colon → ! after exclamatory heu (6:2 then begins Cōnferte)
    **Apply:** `Amos.6.1` la: `Sīōne,` → `Sīōne`
    **Apply:** `Amos.6.1` la: `(quī` → `quī`
    **Apply:** `Amos.6.1` la: `exstant,)` → `exstant,`
    **Apply:** `Amos.6.1` la: `prōgnātī:` → `prōgnātī!`

74. **6:2** (punct) capital after 6:1's ! ; 2.2 colon → ; ; edge: num … an + subjunctive after vidēte/dēscendite is an indirect double question, so no ? and no capital before an (NRSVue has direct questions)
    **Apply:** `Amos.6.2` la: `cōnferte` → `Cōnferte`
    **Apply:** `Amos.6.2` la: `vidēte:` → `vidēte;`
    **Apply:** `Amos.6.2` la: `præstantiōrēs?` → `præstantiōrēs`
    **Apply:** `Amos.6.2` la: `An` → `an`
    **Apply:** `Amos.6.2` la: `ampliōrēs?` → `ampliōrēs.`

75. **6:3** (punct) edge: capital, a new sentence of woe-relatives after 6:2 (runs to 6:6); 2.3 colon between the relative clauses → ,
    **Apply:** `Amos.6.3` la: `quī` → `Quī`
    **Apply:** `Amos.6.3` la: `ūtuntur:` → `ūtuntur,`

76. **6:10** (para,punct) edge: \p at each change of speaker (dialogue rule) inside the imagined scene; new sentence after inquiet where Pāx is complete (colon → .)
    **Apply:** `Amos.6.10` la: `tē?”` → `tē?” \p`
    **Apply:** `Amos.6.10` la: `inquiet.` → `inquiet. \p`
    **Apply:** `Amos.6.10` la: `inquiet: “neque` → `inquiet. “Neque`

77. **7:11** (punct) 2.4 no comma before et joining two acc.+inf. of one verb (high); edge: comma before the acc.+inf. → colon after sīc … dīcit (announcing), or no mark
    **Apply:** `Amos.7.11` la: `Āmōsus,` → `Āmōsus:`
    **Apply:** `Amos.7.11` la: `moritūrum,` → `moritūrum`

78. **8:3** (punct) edge: new sentence after inquit, the speech's first sentence being complete
    **Apply:** `Amos.8.3` la: `Jōva, “multīs` → `Jōva. “Multīs`

79. **8:5** (punct) edge: one question running to 8:6 (et sabbatum shares præterierit; the ablative absolutes and 8:6's ut clauses depend on it), so one ? at its end; no comma before et in the series of ablative absolutes (high)
    **Apply:** `Amos.8.5` la: `vēnumdēmus?` → `vēnumdēmus,`
    **Apply:** `Amos.8.5` la: `aperiāmus?` → `aperiāmus,`
    **Apply:** `Amos.8.5` la: `siclō,` → `siclō`

80. **8:6** (punct) edge: the question of 8:5 closes here with ?
    **Apply:** `Amos.8.6` la: `vēndāmus.”` → `vēndāmus?”`

81. **9:1** (punct) 2.4 no comma before et joining participles of one verb (high); edge: colon before the connecting relative quōs → ;
    **Apply:** `Amos.9.1` la: `Dominum,` → `Dominum`
    **Apply:** `Amos.9.1` la: `cōnfice:` → `cōnfice;`
