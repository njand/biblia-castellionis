# Jas: the final audit's changes

Built by `python -m pipeline audit Jas --proposals` from the readers' verses (`data/review/audit/Jas/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:3** (punct) no comma before the accusative and infinitive
    **Apply:** `Jas.1.3` la: `intellegentēs,` → `intellegentēs`

2. **1:5** (punct) colon → ; (consequence, no explanation)
    **Apply:** `Jas.1.5` la: `exprobrat:` → `exprobrat;`

3. **1:10** (punct) colon → ; before nam (reason)
    **Apply:** `Jas.1.10` la: `suā:` → `suā;`

4. **1:11** (punct) colon → , closing the ut-clause before ita
    **Apply:** `Jas.1.11` la: `interit:` → `interit,`

5. **1:12** (punct) colon → ; before enim (reason)
    **Apply:** `Jas.1.12` la: `sustinet:` → `sustinet;`

6. **1:13** (punct) dum-clause marked off both sides; no comma before acc.+inf.; colon → ;
    **Apply:** `Jas.1.13` la: `\p \v 13 Nēmō` → `\v 13 Nēmō,`
    **Apply:** `Jas.1.13` la: `dīcat,` → `dīcat`
    **Apply:** `Jas.1.13` la: `sē:` → `sē;`

7. **1:17** (punct) no comma before aut joining words that share a verb
    **Apply:** `Jas.1.17` la: `mūtātiō,` → `mūtātiō`

8. **1:22** (punct) colon → ; (consequence)
    **Apply:** `Jas.1.22` la: `audiātis:` → `audiātis;`

9. **1:25** (punct) relative clause after is marked off both sides
    **Apply:** `Jas.1.25` la: `is quī` → `is, quī`

10. **2:2** (punct) participle phrase marked off both sides; verse-final colon → , (the sī-clause runs on into v3)
    **Apply:** `Jas.2.2` la: `quis` → `quis,`
    **Apply:** `Jas.2.2` la: `veste:` → `veste,`

11. **2:3** (punct) Et → et (protasis continues); colon after the first speech → ;; verse-final colon → , before the apodosis nōnne (v4)
    **Apply:** `Jas.2.3` la: `Et` → `et`
    **Apply:** `Jas.2.3` la: `pulchrē”:` → `pulchrē”;`
    **Apply:** `Jas.2.3` la: `sedē”:` → `sedē”,`

12. **2:13** (punct) colon → ; before at (contrast)
    **Apply:** `Jas.2.13` la: `exercuerit:` → `exercuerit;`

13. **2:19** (punct) colons → ; (clauses joined in sense, no explanation)
    **Apply:** `Jas.2.19` la: `crēdis:` → `crēdis;`
    **Apply:** `Jas.2.19` la: `facis:` → `facis;`

14. **2:24** (punct) no comma before the accusative and infinitive
    **Apply:** `Jas.2.24` la: `ergō,` → `ergō`

15. **3:1** (punct) no comma before the accusative and infinitive
    **Apply:** `Jas.3.1` la: `scientēs,` → `scientēs`

16. **3:5** (punct) ? → ! (ēn … quantam exclaims; Greek ἰδοὺ ἡλίκον, not a question)
    **Apply:** `Jas.3.5` la: `incendit?` → `incendit!`

17. **3:7** (punct) no commas in the et … et list nor between subject and verb; verse-final colon → . (v8 At begins a sentence)
    **Apply:** `Jas.3.7` la: `nātūra,` → `nātūra`
    **Apply:** `Jas.3.7` la: `volucrum, serpentumque,` → `volucrum serpentumque`
    **Apply:** `Jas.3.7` la: `aquātilium,` → `aquātilium`
    **Apply:** `Jas.3.7` la: `est:` → `est.`

18. **3:9** (punct) colon → ;; verse-final colon → , (v10's ablative absolute belongs to this sentence)
    **Apply:** `Jas.3.9` la: `conlaudāmus:` → `conlaudāmus;`
    **Apply:** `Jas.3.9` la: `factōs:` → `factōs,`

19. **3:10** (punct) Prōdeunte → prōdeunte: the ablative absolute cannot stand as a sentence; it ends v9's
    **Apply:** `Jas.3.10` la: `Prōdeunte` → `prōdeunte`

20. **3:14** (punct) no comma before atque joining infinitives that share nōlīte
    **Apply:** `Jas.3.14` la: `vōs,` → `vōs`

21. **3:15** (punct) colon → , closing the relative clause before sed
    **Apply:** `Jas.3.15` la: `proficīscātur:` → `proficīscātur,`

22. **3:16** (punct) no comma before -que joining subjects that share est
    **Apply:** `Jas.3.16` la: `incōnstantia,` → `incōnstantia`

23. **3:17** (punct) no comma between subject and verb; none before the list's closing et
    **Apply:** `Jas.3.17` la: `sapientia,` → `sapientia`
    **Apply:** `Jas.3.17` la: `sevēra,` → `sevēra`

24. **4:1** (punct) capital after ? (nōnne is a new question, not an alternative)
    **Apply:** `Jas.4.1` la: `nōnne` → `Nōnne`

25. **4:2** (punct) colons → ; (clauses joined in sense) and . before the new statement (Greek stop after πολεμεῖτε)
    **Apply:** `Jas.4.2` la: `obtinētis:` → `obtinētis;`
    **Apply:** `Jas.4.2` la: `potestis:` → `potestis;`
    **Apply:** `Jas.4.2` la: `belligerātis: nōn` → `belligerātis. Nōn`

26. **4:4** (punct) colon after the vocative → ,; no comma before the accusative and infinitive
    **Apply:** `Jas.4.4` la: `fēminæ: nescītis,` → `fēminæ, nescītis`

27. **4:5** (punct) no comma before the accusative and infinitive
    **Apply:** `Jas.4.5` la: `putātis,` → `putātis`

28. **4:7** (punct) verse-final colon → . (v8 Accēdite begins a sentence)
    **Apply:** `Jas.4.7` la: `fugiet:` → `fugiet.`

29. **4:8** (punct) verse-final colon → . (v9 Quī estis begins a sentence)
    **Apply:** `Jas.4.8` la: `lūstrāte:` → `lūstrāte.`

30. **4:12** (punct) relative clause marked off; no comma in et … et
    **Apply:** `Jas.4.12` la: `jūdex)` → `jūdex),`
    **Apply:** `Jas.4.12` la: `potest,` → `potest`

31. **5:2** (punct) colon → ; (clauses joined in sense)
    **Apply:** `Jas.5.2` la: `putruērunt:` → `putruērunt;`

32. **5:5** (punct) colon → ;
    **Apply:** `Jas.5.5` la: `terrīs:` → `terrīs;`

33. **5:8** (punct) colon → ; before nam (reason)
    **Apply:** `Jas.5.8` la: `animōs:` → `animōs;`

34. **5:12** (punct) colon → ; before sed
    **Apply:** `Jas.5.12` la: `jūsjūrandum:` → `jūsjūrandum;`

35. **5:14** (punct) verse-final colon → . (v15 Et fideī begins a sentence)
    **Apply:** `Jas.5.14` la: `supplicent:` → `supplicent.`

36. **5:17** (punct) colon → ;
    **Apply:** `Jas.5.17` la: `obnoxius:` → `obnoxius;`

37. **5:20** (punct) no comma before the accusative and infinitive
    **Apply:** `Jas.5.20` la: `intellegat,` → `intellegat`

## Edge cases, for Nathan

**Decision:** 

38. **1:15** (punct) colon → ;; (edge) comma off between subject with bare participle and verb
    **Apply:** `Jas.1.15` la: `peccātum:` → `peccātum;`
    **Apply:** `Jas.1.15` la: `perpetrātum,` → `perpetrātum`

39. **2:8** (para) (edge) para: the argument turns from the scene to the law; NRSVue breaks here
    **Apply:** `Jas.2.8` la: `\v 8` → `\p \v 8`

40. **3:12** (slip) S (edge): falsam → salsam, long ſ read as f? Greek ἁλυκόν, set against dulcem; Wikisource and text/orig read falsam; 1573 page to check
    **Apply:** `Jas.3.12` la: `falsam` → `salsam`
