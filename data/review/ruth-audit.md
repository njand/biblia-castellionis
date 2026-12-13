# Ruth: the final audit's changes

Built by `python -m pipeline audit Ruth --proposals` from the readers' verses (`data/review/audit/Ruth/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) 2.4 no comma before -que joining two nouns under one cum
    **Apply:** `Ruth.1.1` la: `conjuge,` → `conjuge`

2. **1:2** (punct) 2.2 colon inside a list of clauses → ;; 2.4 no comma before -que inside one ablative absolute
    **Apply:** `Ruth.1.2` la: `Noemis:` → `Noemis;`
    **Apply:** `Ruth.1.2` la: `profectīs,` → `profectīs`

3. **1:4** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.1.4` la: `fuit:` → `fuit;`

4. **1:6** (punct) 2.4 no comma before the accusative and infinitive, nor before -que joining its two infinitives
    **Apply:** `Ruth.1.6` la: `audīsset,` → `audīsset`
    **Apply:** `Ruth.1.6` la: `subvēnisse,` → `subvēnisse`

5. **1:8** (punct) 2.2 colon between clauses (command, wish) → ;
    **Apply:** `Ruth.1.8` la: `domum:` → `domum;`

6. **1:9** (punct) 2.4 participle phrase marked off
    **Apply:** `Ruth.1.9` la: `illæ` → `illæ,`

7. **1:10** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ruth.1.10` la: `adfirmābant,` → `adfirmābant`

8. **1:11** (punct) 2.1 comma splice between a command and a question → . and capital
    **Apply:** `Ruth.1.11` la: `fīliolæ, cūr` → `fīliolæ. Cūr`

9. **1:12** (punct) 2.2 colon before nam → ;; verse-final colon after the sī clause → comma (main clause an estis in 1:13)
    **Apply:** `Ruth.1.12` la: `discēdite:` → `discēdite;`
    **Apply:** `Ruth.1.12` la: `gignerem:` → `gignerem,`

10. **1:14** (punct,para) 2.4 participle phrase marked off; 2.7 \p at At Rūtha: 1738's own indent there, the NRSVue's break at 1:15 moved to the start of Castellio's sentence
    **Apply:** `Ruth.1.14` la: `Orpha` → `Orpha,`
    **Apply:** `Ruth.1.14` la: `valedīcit.` → `valedīcit. \p`

11. **1:15** (punct) 2.2 colon joining two clauses → ;
    **Apply:** `Ruth.1.15` la: `penātēs:` → `penātēs;`

12. **1:16** (punct,para) 2.7 change of speaker (Naomi → Ruth); 2.2 colon before nam and between parallel clauses → ;
    **Apply:** `Ruth.1.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Ruth.1.16` la: `discēdam:` → `discēdam;`
    **Apply:** `Ruth.1.16` la: `ībō:` → `ībō;`
    **Apply:** `Ruth.1.16` la: `dīversābor:` → `dīversābor;`

13. **1:17** (punct) 2.2 colon between clauses → ;
    **Apply:** `Ruth.1.17` la: `sepeliar:` → `sepeliar;`

14. **1:18** (punct) 2.4 participle phrase marked off; no comma before its accusative and infinitive
    **Apply:** `Ruth.1.18` la: `illa vidēns,` → `illa, vidēns`

15. **1:19** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.1.19` la: `pervēnērunt:` → `pervēnērunt;`

16. **1:20** (punct) 2.2 colon before nam → ;
    **Apply:** `Ruth.1.20` la: `Māram:` → `Māram;`

17. **1:21** (punct) 2.2 colon before a new sentence (a question) → . and capital
    **Apply:** `Ruth.1.21` la: `redūxit: cūr` → `redūxit. Cūr`

18. **2:2** (punct,para) 2.4 no comma before et joining two gerunds under cōpiam; 2.7 direct reply to reported speech is a change of speaker
    **Apply:** `Ruth.2.2` la: `rūs,` → `rūs`
    **Apply:** `Ruth.2.2` la: `concēderet.` → `concēderet. \p`

19. **2:3** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.2.3` la: `facere:` → `facere;`

20. **2:4** (punct,para) 2.4 participle phrase marked off; 2.7 change of speaker (reapers)
    **Apply:** `Ruth.2.4` la: `Boozus` → `Boozus,`
    **Apply:** `Ruth.2.4` la: `Jōva.” Cui` → `Jōva.” \p Cui`

21. **2:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.2.7` la: `vēnit:` → `vēnit;`

22. **2:10** (punct,para) 2.7 change of speaker (Ruth); 2.4 participle phrases marked off, no comma before et joining them
    **Apply:** `Ruth.2.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Ruth.2.10` la: `illa` → `illa,`
    **Apply:** `Ruth.2.10` la: `prōcumbēns,` → `prōcumbēns`

23. **2:11** (punct,para) 2.7 change of speaker (Boaz); 2.2 colon between two indirect questions → comma; verse-final colon before the connecting relative quod factum → ;
    **Apply:** `Ruth.2.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Ruth.2.11` la: `tuī:` → `tuī,`
    **Apply:** `Ruth.2.11` la: `contulerīs:` → `contulerīs;`

24. **2:13** (punct,para) 2.7 change of speaker (Ruth); 2.3 ; before the dependent cum clause → comma
    **Apply:** `Ruth.2.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Ruth.2.13` la: `cōnsōlandō;` → `cōnsōlandō,`

25. **2:14** (punct) 2.4 no comma after the prepositional phrase, none between the infinitives jussit governs; ubi clause marked off both sides; 2.2 colon → ;
    **Apply:** `Ruth.2.14` la: `cibī,` → `cibī`
    **Apply:** `Ruth.2.14` la: `accēdere,` → `accēdere`
    **Apply:** `Ruth.2.14` la: `vēscī,` → `vēscī`
    **Apply:** `Ruth.2.14` la: `intingere:` → `intingere;`
    **Apply:** `Ruth.2.14` la: `Illa` → `Illa,`

26. **2:18** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.2.18` la: `intulit:` → `intulit;`

27. **2:19** (punct) 2.2 colon → ;; 2.4 no comma before the accusative and infinitive after docet
    **Apply:** `Ruth.2.19` la: `fuisset: docetque,` → `fuisset; docetque`

28. **2:20** (punct,para) 2.7 direct reply to Ruth's reported account: change of speaker; 2.4 ruling 4B, no comma in a short neque … neque pair
    **Apply:** `Ruth.2.20` la: `\v 20` → `\p \v 20`
    **Apply:** `Ruth.2.20` la: `āvertit,` → `āvertit`

29. **3:3** (punct) 2.2 colon before sed → ;
    **Apply:** `Ruth.3.3` la: `dēscende:` → `dēscende;`

30. **3:4** (punct) 2.4 no comma after et before the ablative absolute (ruling 5A)
    **Apply:** `Ruth.3.4` la: `et,` → `et`

31. **3:7** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Ruth.3.7` la: `Boozus` → `Boozus,`

32. **3:8** (punct) 2.4 no comma between subject and verb
    **Apply:** `Ruth.3.8` la: `homō,` → `homō`

33. **3:9** (punct,para) 2.7 change of speaker (Ruth); 2.2 colon before nam → ;
    **Apply:** `Ruth.3.9` la: `es?”` → `es?” \p`
    **Apply:** `Ruth.3.9` la: `exporrigās:` → `exporrigās;`

34. **3:10** (punct,para) 2.7 change of speaker (Boaz); 2.1 a new sentence after inquit: . and capital (as Exod 3:14)
    **Apply:** `Ruth.3.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Ruth.3.10` la: `inquit, “tū` → `inquit. “Tū`

35. **3:11** (punct) 2.2 colons between clauses and before enim → ;
    **Apply:** `Ruth.3.11` la: `fīlia:` → `fīlia;`
    **Apply:** `Ruth.3.11` la: `faciam:` → `faciam;`

36. **3:12** (punct) 2.3 ; closing the quamquam clause → comma
    **Apply:** `Ruth.3.12` la: `sum;` → `sum,`

37. **3:13** (punct) 2.3 ; after the sī/sīn clauses → comma; 2.2 colon → ; before sīn, → . before the closing command
    **Apply:** `Ruth.3.13` la: `voluerit;` → `voluerit,`
    **Apply:** `Ruth.3.13` la: `sānē:` → `sānē;`
    **Apply:** `Ruth.3.13` la: `nōluerit;` → `nōluerit,`
    **Apply:** `Ruth.3.13` la: `dūcam: quiēsce` → `dūcam. Quiēsce`

38. **3:14** (punct) 2.2 colon → ;; 2.4 no comma after nē nor before the accusative and infinitive; verse-final colon → comma (jussitque goes on)
    **Apply:** `Ruth.3.14` la: `agnōscere:` → `agnōscere;`
    **Apply:** `Ruth.3.14` la: `nē,` → `nē`
    **Apply:** `Ruth.3.14` la: `mulierem, rescīscerētur:` → `mulierem rescīscerētur,`

39. **3:15** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.3.15` la: `tenēretque:` → `tenēretque;`

40. **3:17** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Ruth.3.17` la: `negāns,` → `negāns`

41. **4:1** (punct) 2.4 no comma before et joining two infinitives under jussit
    **Apply:** `Ruth.4.1` la: `accēdere,` → `accēdere`

42. **4:4** (punct,para) 2.2 colons before sīn and neque enim → ;; 2.7 change of speaker (the kinsman)
    **Apply:** `Ruth.4.4` la: `præsentiā:` → `præsentiā;`
    **Apply:** `Ruth.4.4` la: `dispiciam:` → `dispiciam;`
    **Apply:** `Ruth.4.4` la: `sum.”` → `sum.” \p`

43. **4:6** (punct,para) 2.7 change of speaker (the kinsman); 2.2 colons → ; (before the command and before nam)
    **Apply:** `Ruth.4.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Ruth.4.6` la: `corrumpam:` → `corrumpam;`
    **Apply:** `Ruth.4.6` la: `est:` → `est;`

44. **4:7** (punct) 2.2 colon leading into nothing → ;
    **Apply:** `Ruth.4.7` la: `trāderet:` → `trāderet;`

45. **4:8** (punct) 2.4 participle phrase marked off
    **Apply:** `Ruth.4.8` la: `ille` → `ille,`

46. **4:9** (punct) 2.4 no comma before the accusative and infinitive, none before -que joining its two objects; verse-final colon → comma (nec nōn Rūtham … conciliāre continues it); cum … tum comma kept
    **Apply:** `Ruth.4.9` la: `hodiē,` → `hodiē`
    **Apply:** `Ruth.4.9` la: `Elīmelechī,` → `Elīmelechī`
    **Apply:** `Ruth.4.9` la: `Noemī:` → `Noemī,`

47. **4:11** (punct,para) 2.7 change of speaker, 1738's ¶ (the edited text lacks \p); 2.4 no comma between subject and verb; 2.1 comma splice → .; 2.2 colon → ;
    **Apply:** `Ruth.4.11` la: `\v 11` → `\p \v 11`
    **Apply:** `Ruth.4.11` la: `senātōrēs,` → `senātōrēs`
    **Apply:** `Ruth.4.11` la: `sumus, faxit` → `sumus. Faxit`
    **Apply:** `Ruth.4.11` la: `īnstrūxērunt:` → `īnstrūxērunt;`

48. **4:17** (punct) 2.4 participle phrase marked off; no comma before its accusative and infinitive
    **Apply:** `Ruth.4.17` la: `autem dictitantēs,` → `autem, dictitantēs`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

49. **2:5** (para) 2.7 change of speaker (Boaz)
    **Apply:** `Ruth.2.5` la: `\v 5` → `\p \v 5`

50. **2:6** (para) 2.7 change of speaker (overseer)
    **Apply:** `Ruth.2.6` la: `\v 6` → `\p \v 6`

51. **2:21** (para) 2.7 change of speaker (Ruth)
    **Apply:** `Ruth.2.21` la: `\v 21` → `\p \v 21`

52. **2:22** (para) 2.7 change of speaker (Naomi)
    **Apply:** `Ruth.2.22` la: `\v 22` → `\p \v 22`

53. **3:5** (para) 2.7 change of speaker (Ruth)
    **Apply:** `Ruth.3.5` la: `\v 5` → `\p \v 5`

54. **3:18** (para) 2.7 Naomi's direct reply to Ruth's reported account: change of speaker
    **Apply:** `Ruth.3.18` la: `\v 18` → `\p \v 18`

55. **4:5** (para) 2.7 change of speaker (Boaz)
    **Apply:** `Ruth.4.5` la: `\v 5` → `\p \v 5`

## Checked and left (Claude, 2026-12-13)

- **Printed text** (`text/orig/RUT.usfm`): the reader asked whether 3:2 *pull is* should be *puellis*. On leaf 320 (lines 51–52) 1738 prints *pu-* / *ll is*, a misprint of *puellis*. 1:15 *etNoemis* (leaf 319, line 9) and 3:7 *QuumqueBoozus* (leaf 320, line 66) are also run together on the page. All three stay as printed (decision 58). The edited text already has *puellīs*, *et Noemis*, *Cumque Boozus*.
- **2:14**: 1738 indents in the middle of the verse at *Illa ubi*. There is no change of speaker and the NRSVue has no break, so no paragraph.
- **3:16 note** kept: accurate (Hebrew *he*, Castellio and the Vulgate *she*), and approved with the book.
- **2:23**: Castellio leaves out the Hebrew's last clause (she lived with her mother-in-law), as the Vulgate does. No note.
- Flags 2:17 and 4:13 brackets, 3:7 *Cumque*, 4:18 *Hesrōn*: no change. No edge cases.
