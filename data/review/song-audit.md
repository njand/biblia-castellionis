# Song: the final audit's changes

Built by `python -m pipeline audit Song --proposals` from the readers' verses (`data/review/audit/Song/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:2** (punct) 2.2 ; before nam
    **Apply:** `Song.1.2` la: `suāviō:` → `suāviō;`

2. **1:4** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Song.1.4` la: `tē:` → `tē;`

3. **1:6** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Song.1.6` la: `aspexit:` → `aspexit;`

4. **1:7** (punct) 2.3 ; before the dependent nē clause → ,
    **Apply:** `Song.1.7` la: `merīdiē;` → `merīdiē,`

5. **2:2** (punct) 2.3 quālis clause dependent: ; → ,
    **Apply:** `Song.2.2` la: `spīnās;` → `spīnās,`

6. **2:3** (punct) 2.3 quālis clause dependent: ; → ,
    **Apply:** `Song.2.3` la: `arborēs;` → `arborēs,`

7. **2:5** (punct) 2.2 ; before nam
    **Apply:** `Song.2.5` la: `māla:` → `māla;`

8. **2:9** (punct) 2.4 participle phrase marked off
    **Apply:** `Song.2.9` la: `is post` → `is, post`
    **Apply:** `Song.2.9` la: `parietem` → `parietem,`

9. **2:12** (punct) 2.2 colon in a series of clauses → ;
    **Apply:** `Song.2.12` la: `patriā:` → `patriā;`

10. **3:1** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Song.3.1` la: `animus:` → `animus;`

11. **3:5** (punct) 2.4 no comma before et joining phrases with one verb (as 2:7)
    **Apply:** `Song.3.5` la: `capreās,` → `capreās`

12. **4:3** (punct) 2.2 colons in a list of features → ;
    **Apply:** `Song.4.3` la: `labella:` → `labella;`
    **Apply:** `Song.4.3` la: `ōrātiuncula:` → `ōrātiuncula;`

13. **4:9** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Song.4.9` la: `spōnsa:` → `spōnsa;`

14. **4:16** (punct) 2.4 vocative marked off; 2.2 colon → ;
    **Apply:** `Song.4.16` la: `ades` → `ades,`
    **Apply:** `Song.4.16` la: `odōrēs:` → `odōrēs;`

15. **5:1** (punct) 2.2 colons in a series of clauses → ;; 2.4 vocative sodālēs marked off
    **Apply:** `Song.5.1` la: `spōnsa:` → `spōnsa;`
    **Apply:** `Song.5.1` la: `myrrham:` → `myrrham;`
    **Apply:** `Song.5.1` la: `favum:` → `favum;`
    **Apply:** `Song.5.1` la: `vīnum:` → `vīnum;`
    **Apply:** `Song.5.1` la: `comedite` → `comedite,`

16. **5:2** (punct) 2.2 colon → ;; ; before nam
    **Apply:** `Song.5.2` la: `corculō:` → `corculō;`
    **Apply:** `Song.5.2` la: `perfecta:` → `perfecta;`

17. **5:3** (punct) 2.5 capital after ? (new sentence)
    **Apply:** `Song.5.3` la: `lāvī` → `Lāvī`

18. **5:4** (punct) 2.4 participle phrase after atque closed by a comma (verb surrēxī in 5:5)
    **Apply:** `Song.5.4` la: `commōta` → `commōta,`

19. **5:8** (punct) 2.4 no comma before an accusative and infinitive
    **Apply:** `Song.5.8` la: `significētis,` → `significētis`

20. **5:9** (punct) after-? flag: the vocative belongs to the first question; colon → ?, capital Quis (2.5)
    **Apply:** `Song.5.9` la: `amīcus?` → `amīcus,`
    **Apply:** `Song.5.9` la: `pulcherrima:` → `pulcherrima?`
    **Apply:** `Song.5.9` la: `quis` → `Quis`

21. **5:11** (punct) 2.2 colons between list items → ;
    **Apply:** `Song.5.11` la: `simile:` → `simile;`
    **Apply:** `Song.5.11` la: `nigriōrem:` → `nigriōrem;`

22. **5:12** (punct) 2.2 colon between list items → ;
    **Apply:** `Song.5.12` la: `rīvulōs:` → `rīvulōs;`

23. **5:13** (punct) 2.2 colons between list items → ;
    **Apply:** `Song.5.13` la: `similēs:` → `similēs;`
    **Apply:** `Song.5.13` la: `rosīs:` → `rosīs;`

24. **5:14** (punct) 2.2 colons between list items → ;
    **Apply:** `Song.5.14` la: `refertæ:` → `refertæ;`
    **Apply:** `Song.5.14` la: `operta:` → `operta;`

25. **5:15** (punct) 2.2 colons between list items → ;
    **Apply:** `Song.5.15` la: `innīxæ:` → `innīxæ;`
    **Apply:** `Song.5.15` la: `præstantior:` → `præstantior;`

26. **5:16** (punct) 2.2 colon between list items → ;
    **Apply:** `Song.5.16` la: `suāvissimum:` → `suāvissimum;`

27. **6:1** (punct) 2.5 capital after ? (new question)
    **Apply:** `Song.6.1` la: `quō` → `Quō`

28. **6:5** (punct) 2.2 colon in a list of features → ;
    **Apply:** `Song.6.5` la: `ēmicantium:` → `ēmicantium;`

29. **6:8** (punct) 2.2 cum clause runs into the main clause of 6:9 → ,
    **Apply:** `Song.6.8` la: `pedisequæ:` → `pedisequæ,`

30. **7:2** (punct) 2.2 colon in a list of features → ;
    **Apply:** `Song.7.2` la: `latice:` → `latice;`

31. **7:4** (punct) 2.2 colon in a list of features → ;
    **Apply:** `Song.7.4` la: `turricula:` → `turricula;`

32. **7:5** (punct) 2.2 colon leads into nothing → ;
    **Apply:** `Song.7.5` la: `simile:` → `simile;`

33. **7:8** (punct) 2.4 no comma before et joining two infinitives of volō; 2.2 colon → ;
    **Apply:** `Song.7.8` la: `ascendere,` → `ascendere`
    **Apply:** `Song.7.8` la: `prehendere:` → `prehendere;`

34. **7:12** (punct) 2.4 indirect question marked off
    **Apply:** `Song.7.12` la: `vīsūrī` → `vīsūrī,`

35. **8:2** (punct) 2.2 colons in a series of clauses → ;
    **Apply:** `Song.8.2` la: `domum:` → `domum;`
    **Apply:** `Song.8.2` la: `bibere:` → `bibere;`

36. **8:3** (punct) 2.4 ablative absolute marked off on both sides
    **Apply:** `Song.8.3` la: `mē` → `mē,`

37. **8:5** (punct) 2.4 relative ubi clause marked off
    **Apply:** `Song.8.5` la: `ibīdem` → `ibīdem,`

38. **8:6** (punct) 2.2 ; before nam; colon → ;
    **Apply:** `Song.8.6` la: `bracchiō:` → `bracchiō;`
    **Apply:** `Song.8.6` la: `orcus:` → `orcus;`

39. **8:8** (punct) 2.2 colon leads into nothing: new sentence (a question)
    **Apply:** `Song.8.8` la: `habet:` → `habet.`
    **Apply:** `Song.8.8` la: `quid` → `Quid`

40. **8:9** (punct) 2.2 colon → ; (contrast)
    **Apply:** `Song.8.9` la: `argenteam:` → `argenteam;`

41. **8:10** (punct) 2.2 colon leads into nothing → ; (consequence)
    **Apply:** `Song.8.10` la: `turriculæ:` → `turriculæ;`

42. **8:12** (punct) 2.4 vocative marked off
    **Apply:** `Song.8.12` la: `tibi` → `tibi,`

43. **8:13** (punct) 2.4 comma before ut clause (fac, ut), as 2:14
    **Apply:** `Song.8.13` la: `fac` → `fac,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

**Recommendation (Claude, 2026-12-16):** accept all 11. Speech within a speech quoted where the NRSVue quotes it (the beloved's call 2:10–15, the queens' praise 6:10, the quotation reopened at each stanza); ! after the exclamatory *quam*/*quantō* as in the Psalms (4:10, 7:1, 7:6); one question with one ? (3:6); a connecting relative opening a main clause after `;` (5:6); the 1:3 aside keeps its brackets. Kept: 8:11 *Baalhamone* without macrons (no other occurrence; phase 2 found no source).


44. **1:3** (punct) 2.4 no comma between the prepositional phrase and its verb; the aside keeps its brackets (an independent clause), its inner comma out
    **Apply:** `Song.1.3` la: `odōrem,` → `odōrem`
    **Apply:** `Song.1.3` la: `nōmen,)` → `nōmen)`

45. **2:13** (quote) quotation runs on to 2:15 as the NRSVue quotes 2:10–15 (the beloved's call); left open at the stanza break
    **Apply:** `Song.2.13` la: `ades.”` → `ades.`

46. **2:14** (quote,punct) edge: quotation reopened (NRSVue 2:10–15); high: 2.4 comma before ut clause (fac, ut), 2.2 ; before nam
    **Apply:** `Song.2.14` la: `Mea` → `“Mea`
    **Apply:** `Song.2.14` la: `fac` → `fac,`
    **Apply:** `Song.2.14` la: `vōculam:` → `vōculam;`

47. **2:15** (quote) quotation reopened and closed here, as the NRSVue 2:10–15
    **Apply:** `Song.2.15` la: `Capite` → `“Capite`
    **Apply:** `Song.2.15` la: `vīneæ.` → `vīneæ.”`

48. **3:6** (punct) after-? flag: ex suffītū… continues the one question (not a new sentence), so the first ? → ,
    **Apply:** `Song.3.6` la: `palmæ?` → `palmæ,`

49. **4:10** (punct) high: colon leads into nothing → , (vocative follows); edge: quantō exclamation, ? → ! (2.1)
    **Apply:** `Song.4.10` la: `mammulās:` → `mammulās,`
    **Apply:** `Song.4.10` la: `fragrantiōra?` → `fragrantiōra!`

50. **5:6** (punct) high: 2.4 participle phrase closed; edge: connecting relative quō begins a main clause, , → ;
    **Apply:** `Song.5.6` la: `subdūxerat,` → `subdūxerat;`
    **Apply:** `Song.5.6` la: `exanimāta` → `exanimāta,`

51. **6:9** (punct) colon before the praise quoted in 6:10 (NRSVue quotes it)
    **Apply:** `Song.6.9` la: `laudant.` → `laudant:`

52. **6:10** (quote) the queens' praise quoted, as the NRSVue
    **Apply:** `Song.6.10` la: `Quæ` → `“Quæ`
    **Apply:** `Song.6.10` la: `formīdolōsior?` → `formīdolōsior?”`

53. **7:1** (punct) after-? flag: quam exclamation with its vocative: ? … . → , … ! (2.1, 2.4)
    **Apply:** `Song.7.1` la: `vestīgia?` → `vestīgia,`
    **Apply:** `Song.7.1` la: `nōbilis.` → `nōbilis!`

54. **7:6** (punct) quam exclamation: . → ! (2.1), as 4:10 and 7:1
    **Apply:** `Song.7.6` la: `dēlicātula.` → `dēlicātula!`
