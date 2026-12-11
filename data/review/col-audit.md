# Col: the final audit's changes

Built by `python -m pipeline audit Col --proposals` from the readers' verses (`data/review/audit/Col/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:9** (punct) no comma before ac/-que joining words that share a verb
    **Apply:** `Col.1.9` la: `ōrāre,` → `ōrāre`
    **Apply:** `Col.1.9` la: `sapientiā,` → `sapientiā`

2. **1:12** (punct) verse-final colon → . (1:13 Quī begins a sentence)
    **Apply:** `Col.1.12` la: `lūce:` → `lūce.`

3. **1:14** (punct) comma out of the bracket (detached apposition); verse-final colon → . before 1:15 Quī
    **Apply:** `Col.1.14` la: `sanguinem,]` → `sanguinem],`
    **Apply:** `Col.1.14` la: `veniam:` → `veniam.`

4. **1:16** (punct) colons → ; ; no commas in et … et lists
    **Apply:** `Col.1.16` la: `sunt:` → `sunt;`
    **Apply:** `Col.1.16` la: `solia,` → `solia`
    **Apply:** `Col.1.16` la: `dominātūs,` → `dominātūs`
    **Apply:** `Col.1.16` la: `prīncipātūs,` → `prīncipātūs`
    **Apply:** `Col.1.16` la: `potestātēs:` → `potestātēs;`
    **Apply:** `Col.1.16` la: `eum,` → `eum`

5. **1:24** (punct) colon → ; between main clauses
    **Apply:** `Col.1.24` la: `patior:` → `patior;`

6. **1:26** (punct) participle phrase marked off both sides
    **Apply:** `Col.1.26` la: `mystērium` → `mystērium,`

7. **1:28** (punct) verse-final colon → . (1:29 In quod begins a sentence)
    **Apply:** `Col.1.28` la: `perfectum:` → `perfectum.`

8. **2:5** (punct) no comma before et joining objects of one verb
    **Apply:** `Col.2.5` la: `ōrdinem,` → `ōrdinem`

9. **2:7** (punct) parentheses → commas round the ut clause
    **Apply:** `Col.2.7` la: `fidē (ut` → `fidē, ut`
    **Apply:** `Col.2.7` la: `estis)` → `estis,`

10. **2:8** (punct) no comma before -que joining words
    **Apply:** `Col.2.8` la: `īnstitūtiōne,` → `īnstitūtiōne`

11. **2:9** (punct) verse-final colon → . (2:10 Et vōs begins a sentence)
    **Apply:** `Col.2.9` la: `habitat:` → `habitat.`

12. **2:10** (punct) verse-final colon → . (2:11 In quō begins a sentence)
    **Apply:** `Col.2.10` la: `potestātis:` → `potestātis.`

13. **2:12** (punct) colon → ; (clauses joined in sense)
    **Apply:** `Col.2.12` la: `baptismate:` → `baptismate;`

14. **2:16** (punct) no comma before aut joining words of one verb
    **Apply:** `Col.2.16` la: `cibum,` → `cibum`
    **Apply:** `Col.2.16` la: `pōtiōnem,` → `pōtiōnem`
    **Apply:** `Col.2.16` la: `discrīmen,` → `discrīmen`
    **Apply:** `Col.2.16` la: `novilūnia,` → `novilūnia`

15. **2:18** (punct) verse-final colon → , : 2:19 neque caput tenēns continues the participles
    **Apply:** `Col.2.18` la: `tumēns:` → `tumēns,`

16. **2:19** (punct) capital off: continues 2:18
    **Apply:** `Col.2.19` la: `Neque` → `neque`

17. **3:6** (punct) verse-final colon → . (3:7 In quibus begins a sentence)
    **Apply:** `Col.3.6` la: `hominēs:` → `hominēs.`

18. **3:9** (punct) . → , : 3:10 indūtīque continues the participle
    **Apply:** `Col.3.9` la: `āctiōnibus.` → `āctiōnibus,`

19. **3:13** (punct) colon → ; (a new main clause)
    **Apply:** `Col.3.13` la: `expostulet:` → `expostulet;`

20. **3:14** (punct) verse-final colon → ; before 3:15 -que clause
    **Apply:** `Col.3.14` la: `est:` → `est;`

21. **3:15** (punct) capital off after ;
    **Apply:** `Col.3.15` la: `Vigeatque` → `vigeatque`

22. **3:24** (punct) capital off: participle continues 3:23
    **Apply:** `Col.3.24` la: `Scientēs` → `scientēs`

23. **4:1** (punct) no comma before the accusative and infinitive
    **Apply:** `Col.4.1` la: `scientēs,` → `scientēs`

24. **4:2** (punct) . → , : 4:3 ōrantēs continues the participles
    **Apply:** `Col.4.2` la: `vigilantēs.` → `vigilantēs,`

25. **4:3** (punct) capital off (continues 4:2); . → , : 4:4 ut clause depends on it
    **Apply:** `Col.4.3` la: `Ōrantēs` → `ōrantēs`
    **Apply:** `Col.4.3` la: `sum.` → `sum,`

26. **4:4** (punct) capital off: purpose clause continues 4:3
    **Apply:** `Col.4.4` la: `Ut` → `ut`

27. **4:7** (punct) no comma before -que/et inside the apposition
    **Apply:** `Col.4.7` la: `frāter,` → `frāter`
    **Apply:** `Col.4.7` la: `minister,` → `minister`

28. **4:15** (punct) no commas in an et … et list of objects
    **Apply:** `Col.4.15` la: `frātrēs,` → `frātrēs`
    **Apply:** `Col.4.15` la: `Nympham,` → `Nympham`

29. **4:16** (punct) verse-final colon → . (4:17 Et Archippō begins a sentence)
    **Apply:** `Col.4.16` la: `legātis:` → `legātis.`

## Edge cases, for Nathan

**Decision:** accept 34, 35, 44, 45 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

30. **1:6** (punct) verse-final colon → , : 1:7's quemadmodum clause cannot stand as a sentence
    **Apply:** `Col.1.6` la: `cognōvistis:` → `cognōvistis,`

31. **1:7** (punct) capital off: continues 1:6
    **Apply:** `Col.1.7` la: `Quemadmodum` → `quemadmodum`

32. **1:18** (punct) verse-final colon → , : 1:19 quoniam clause cannot stand alone
    **Apply:** `Col.1.18` la: `prīnceps:` → `prīnceps,`

33. **1:19** (punct) capital off (continues 1:18; edge); no comma before the infinitive (high)
    **Apply:** `Col.1.19` la: `Quoniam` → `quoniam`
    **Apply:** `Col.1.19` la: `Patrī,` → `Patrī`

34. **1:21** (slip,punct) nunc reconciliāvit moved from 22: TR νυνὶ δὲ ἀποκατήλλαξεν ends KJV 1:21 (edge: verse division); no comma before atque joining words
    **Apply:** `Col.1.21` la: `aliēnōs,` → `aliēnōs`
    **Apply:** `Col.1.21` la: `factīs,` → `factīs, nunc reconciliāvit`

35. **1:22** (slip,punct) nunc reconciliāvit to 1:21 (KJV division); verse-final colon → , : 1:23 sī clause depends on it
    **Apply:** `Col.1.22` la: `22 nunc reconciliāvit` → `22`
    **Apply:** `Col.1.22` la: `redderet:` → `redderet,`

36. **1:23** (punct) capital off: conditional continues 1:22
    **Apply:** `Col.1.23` la: `Sī` → `sī`

37. **2:1** (punct) . → , : 2:2's tum ut … clauses depend on it
    **Apply:** `Col.2.1` la: `habeam.` → `habeam,`

38. **2:2** (punct) capital off (continues 2:1); colon → ; between the tum … tum clauses
    **Apply:** `Col.2.2` la: `Tum` → `tum`
    **Apply:** `Col.2.2` la: `connexōrum:` → `connexōrum;`

39. **2:20** (punct) ? moved to the end of 2:21 (the question runs through the quoted rules; G and NRSVue); colon before the quotation
    **Apply:** `Col.2.20` la: `placitīs?` → `placitīs:`

40. **2:21** (punct) the question closes after the quotation; colon → ?
    **Apply:** `Col.2.21` la: `attrectāverīs”:` → `attrectāverīs”?`

41. **2:23** (punct) colon → . before connecting quæ quidem (edge: or ,); no comma before et joining objects of ob (high)
    **Apply:** `Col.2.23` la: `doctrīnīs: quæ` → `doctrīnīs. Quæ`
    **Apply:** `Col.2.23` la: `modestiam,` → `modestiam`

42. **3:10** (punct) capital off (continues 3:9; high); verse-final colon → . before 3:11 Ubi (edge)
    **Apply:** `Col.3.10` la: `Indūtīque` → `indūtīque`
    **Apply:** `Col.3.10` la: `suī:` → `suī.`

43. **3:16** (punct) no comma between verb and object alius alium; none before -que/et in the list; verse-final colon → . (3:17 Ac begins a sentence)
    **Apply:** `Col.3.16` la: `commonefacite,` → `commonefacite`
    **Apply:** `Col.3.16` la: `carminibus,` → `carminibus`
    **Apply:** `Col.3.16` la: `laudātiōnibus,` → `laudātiōnibus`
    **Apply:** `Col.3.16` la: `canentēs:` → `canentēs.`

44. **3:22** (slip,punct) metuentēs Deum moved from 3:23: G/TR φοβούμενοι τὸν κύριον/Θεόν end v. 22; colon → , before sed
    **Apply:** `Col.3.22` la: `grātiam:` → `grātiam,`
    **Apply:** `Col.3.22` la: `simplicitāte,` → `simplicitāte, metuentēs Deum.`

45. **3:23** (slip,punct) metuentēs Deum to 3:22; verse-final colon → , : 3:24 scientēs continues
    **Apply:** `Col.3.23` la: `metuentēs Deum: ac` → `Ac`
    **Apply:** `Col.3.23` la: `servientēs:` → `servientēs,`

46. **4:18** (note,punct) [Deī] unbracketed: not a TR word (TR ἡ χάρις μεθ' ὑμῶν), Castellio's own: paraphrase; colon → . before the bracketed Āmēn
    **Apply:** `Col.4.18` la: `[Deī] grātia:` → `Deī grātia.`
