# 2Pet: the final audit's changes

Built by `python -m pipeline audit 2Pet --proposals` from the readers' verses (`data/review/audit/2Pet/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:11** (note,punct) Cum → cum (continues 2:10); apud Dominum TR-only (παρὰ Κυρίῳ), bracketed
    **Apply:** `2Pet.2.11` la: `Cum` → `cum`
    **Apply:** `2Pet.2.11` la: `apud Dominum` → `[apud Dominum]`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:2** (punct) verse-final colon → . (1:3 begins a sentence)
    **Apply:** `2Pet.1.2` la: `cognitiōne:` → `cognitiōne.`

3. **1:8** (punct) sī-clause marked off both sides
    **Apply:** `2Pet.1.8` la: `enim` → `enim,`

4. **1:10** (punct) verse-final colon → . (1:11 Ita enim begins a sentence)
    **Apply:** `2Pet.1.10` la: `dēlinquētis:` → `dēlinquētis.`

5. **1:12** (punct) no comma before et joining gnārōs/fīxōs
    **Apply:** `2Pet.1.12` la: `gnārōs,` → `gnārōs`

6. **1:13** (punct) verse-final colon → , (1:14 sciēns has no finite verb; continues the sentence)
    **Apply:** `2Pet.1.13` la: `admonitiōne:` → `admonitiōne,`

7. **1:14** (punct) Sciēns → sciēns (continues 1:13); no comma before the infinitive fore
    **Apply:** `2Pet.1.14` la: `Sciēns,` → `sciēns`

8. **1:15** (punct) no comma between subject vōs and object/verb inside the ut-clause
    **Apply:** `2Pet.1.15` la: `discessum,` → `discessum`

9. **1:16** (punct) colon before sed → ,
    **Apply:** `2Pet.1.16` la: `dēclārāvimus:` → `dēclārāvimus,`

10. **2:3** (punct) colon before the relative quōrum → ;
    **Apply:** `2Pet.2.3` la: `nūndinābuntur:` → `nūndinābuntur;`

11. **2:8** (punct) participle phrase marked off both sides
    **Apply:** `2Pet.2.8` la: `ille` → `ille,`

12. **2:9** (punct) no comma in an et … et … pair of infinitives
    **Apply:** `2Pet.2.9` la: `ēripere,` → `ēripere`

13. **2:10** (punct) participle phrase marked off; verse-final colon → , (2:11 is a cum-clause)
    **Apply:** `2Pet.2.10` la: `quī corporī` → `quī, corporī`
    **Apply:** `2Pet.2.10` la: `horrent:` → `horrent,`

14. **2:13** (punct) colon → ; (not before speech, list or explanation)
    **Apply:** `2Pet.2.13` la: `lātūrī:` → `lātūrī;`

15. **2:21** (punct) no comma before the infinitive or before comparative quam; verse-final colon → . (2:22 Iīsque begins a sentence)
    **Apply:** `2Pet.2.21` la: `iīs,` → `iīs`
    **Apply:** `2Pet.2.21` la: `cognōvisse,` → `cognōvisse`
    **Apply:** `2Pet.2.21` la: `recessisse:` → `recessisse.`

16. **3:2** (punct) no comma before et joining two objects; verse-final colon → , (3:3 participle continues)
    **Apply:** `2Pet.3.2` la: `vātum,` → `vātum`
    **Apply:** `2Pet.3.2` la: `recordēminī:` → `recordēminī,`

17. **3:9** (punct) colon before sed → ,
    **Apply:** `2Pet.3.9` la: `interpretantur:` → `interpretantur,`

18. **3:11** (punct) no comma before -que joining words
    **Apply:** `2Pet.3.11` la: `exspectantēs,` → `exspectantēs`

19. **3:13** (punct) no comma before -que joining words
    **Apply:** `2Pet.3.13` la: `cælōs,` → `cælōs`

20. **3:15** (punct) colon before the dependent quemadmodum-clause → ,
    **Apply:** `2Pet.3.15` la: `dūcite:` → `dūcite,`

21. **3:16** (punct) colon before the relative in quibus → ,
    **Apply:** `2Pet.3.16` la: `loquēns:` → `loquēns,`

22. **3:17** (punct) verse-final colon → . (3:18 Et crēscite begins a sentence)
    **Apply:** `2Pet.3.17` la: `firmitāte:` → `firmitāte.`

## Edge cases, for Nathan

**Decision:** 

23. **1:19** (punct) comma before quod-clause (high); edge: verse-final colon → , since 1:20 dum tamen is a proviso, not a sentence
    **Apply:** `2Pet.1.19` la: `facitis` → `facitis,`
    **Apply:** `2Pet.1.19` la: `vestrīs:` → `vestrīs,`

24. **1:20** (punct) edge: Dum → dum (proviso continues 1:19); no comma before the acc.+inf. (or a colon after hoc prīmum intellegātis?)
    **Apply:** `2Pet.1.20` la: `Dum` → `dum`
    **Apply:** `2Pet.1.20` la: `intellegātis,` → `intellegātis`

25. **2:4** (punct) edge: protasis continues in 2:5–7; colon → ;
    **Apply:** `2Pet.2.4` la: `custōdiendōs:` → `custōdiendōs;`

26. **2:5** (punct) edge: Et → et (protasis continues); detached apposition jūstitiæ præcōne marked off; colon → ;
    **Apply:** `2Pet.2.5` la: `Et` → `et`
    **Apply:** `2Pet.2.5` la: `Nōā` → `Nōā,`
    **Apply:** `2Pet.2.5` la: `præcōne` → `præcōne,`
    **Apply:** `2Pet.2.5` la: `invēxerit:` → `invēxerit;`

27. **2:6** (punct) edge: Et → et; no comma before -que joining words; colon → ;
    **Apply:** `2Pet.2.6` la: `Et Sodomōrum,` → `et Sodomōrum`
    **Apply:** `2Pet.2.6` la: `futūrī:` → `futūrī;`

28. **2:7** (punct) edge: Et → et (last member of the protasis)
    **Apply:** `2Pet.2.7` la: `Et` → `et`

29. **2:14** (punct) edge: semicolons between participle phrases without inner commas → commas
    **Apply:** `2Pet.2.14` la: `plēnōs;` → `plēnōs,`
    **Apply:** `2Pet.2.14` la: `animās;` → `animās,`
    **Apply:** `2Pet.2.14` la: `habentēs;` → `habentēs,`

30. **3:3** (punct) Hoc → hoc; no comma before the acc.+inf. (high); edge: verse-final colon → , since 3:4 quī dīcant continues
    **Apply:** `2Pet.3.3` la: `Hoc` → `hoc`
    **Apply:** `2Pet.3.3` la: `scientēs,` → `scientēs`
    **Apply:** `2Pet.3.3` la: `obsequentēs:` → `obsequentēs,`

31. **3:4** (punct) edge: Quī → quī (relative of characteristic continuing 3:3)
    **Apply:** `2Pet.3.4` la: `Quī` → `quī`

32. **3:5** (punct) edge: no comma before the acc.+inf. (or a colon after præterit)
    **Apply:** `2Pet.3.5` la: `præterit,` → `præterit`

33. **3:18** (punct) edge: colon before the doxology → . Cui (Greek and NRSVue a new sentence); : Āmēn → . Āmēn as Rom, Gal, Heb
    **Apply:** `2Pet.3.18` la: `Chrīstī: cui` → `Chrīstī. Cui`
    **Apply:** `2Pet.3.18` la: `sempiternam:` → `sempiternam.`
