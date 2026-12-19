# 1Esd: the final audit's changes

Built by `python -m pipeline audit 1Esd --proposals` from the readers' verses (`data/review/audit/1Esd/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **9:16** (form) S: ablative absolute participle, abl. pl. -īs (iīsque omnibus … appellātīs)
    **Apply:** `1Esd.9.16` la: `appellātis,` → `appellātīs,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:11** (punct) 2.4 comma closes the ablative absolute Hīs decenter effectīs
    **Apply:** `1Esd.1.11` la: `effectīs` → `effectīs,`

3. **1:31** (punct) 2.4 ablative absolute after et closed by a comma (ruling 5A)
    **Apply:** `1Esd.1.31` la: `currū` → `currū,`

4. **2:18** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Esd.2.18` la: `Jūdæōs` → `Jūdæōs,`

5. **2:23** (punct) 2.3 ; before a relative clause → ,
    **Apply:** `1Esd.2.23` la: `auctōrēs;` → `auctōrēs,`

6. **2:29** (punct) no comma after ac before the nested nē clause (ruling 5A)
    **Apply:** `1Esd.2.29` la: `ac,` → `ac`

7. **3:1** (punct) 2.4 participle phrase marked off
    **Apply:** `1Esd.3.1` la: `Dārīus` → `Dārīus,`

8. **3:5** (punct) no comma after ut before the nested relative (ruling 5A)
    **Apply:** `1Esd.3.5` la: `ut,` → `ut`

9. **3:9** (punct) no comma after et before the nested relative (ruling 5A)
    **Apply:** `1Esd.3.9` la: `et,` → `et`

10. **4:3** (punct) no comma after ut before the nested relative (ruling 5A)
    **Apply:** `1Esd.4.3` la: `ut,` → `ut`

11. **4:57** (punct) no comma after et before the nested relative (ruling 5A)
    **Apply:** `1Esd.4.57` la: `et,` → `et`

12. **5:67** (punct) 2.2 ; before an enim clause
    **Apply:** `1Esd.5.67` la: `offerunt:` → `offerunt;`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

13. **4:43** (para) 2.7 change of speaker: Zerubbabel answers the king
    **Apply:** `1Esd.4.43` la: `\v 43` → `\p \v 43`

14. **9:10** (para) 2.7 change of speaker: the multitude answers Ezra
    **Apply:** `1Esd.9.10` la: `\v 10` → `\p \v 10`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-18.

Recommendation: accept all 21: the 5:52 note (*Græcē οὔπω ᾠκοδόμητο*: Castellio has the temple being built, the Greek and Ezra 3:6 not yet, and 5:56 lays the foundation later); seven brackets made commas (1:23–24, 2:1, 2:21, 4:42, 4:52, 5:7, 6:23); 8:61 the comma moved so the date goes with the departure; narrative paragraphs where the NRSVue breaks (1:22, 2:30, 3:8, 4:61, 5:26, 5:29, 5:38, 6:3, 8:19 with the quotation reopened, 9:14, 9:26).

Words checked and kept: 9:16 *appellātīs* (an ablative absolute) corrected. 5:25 *1502* and 5:41 *7347*, against the Greek's 1052 and 7337, kept: 1554 prints both (canvas 277), as 1573, 1738 and 1750 (`docs/editions.md`). 4:29 *rēgī dextram adsidentem* kept as printed (leaf 559).

15. **1:22** (para) 2.7 new paragraph: the passover closed (1:21), the summary of Josiah's reign begins; NRSVue breaks here
    **Apply:** `1Esd.1.22` la: `\v 22` → `\p \v 22`

16. **1:23** (punct) paren of 1:24 becomes commas: comma opens the relative clause
    **Apply:** `1Esd.1.23` la: `sceleribus` → `sceleribus,`

17. **1:24** (punct) edge: brackets round the relative clause → commas; high: no comma after ut before the nested relative (ruling 5A)
    **Apply:** `1Esd.1.24` la: `(quibus` → `quibus`
    **Apply:** `1Esd.1.24` la: `vīcērunt)` → `vīcērunt,`
    **Apply:** `1Esd.1.24` la: `ut,` → `ut`

18. **2:1** (punct) brackets round the purpose clause → commas
    **Apply:** `1Esd.2.1` la: `rēx (ut` → `rēx, ut`
    **Apply:** `1Esd.2.1` la: `prædictum)` → `prædictum,`

19. **2:21** (punct) brackets round the sī clause → comma closing it; none after ut (ruling 5A)
    **Apply:** `1Esd.2.21` la: `(sī` → `sī`
    **Apply:** `1Esd.2.21` la: `videātur)` → `videātur,`

20. **2:30** (para) 2.7 the letter ends; the narrative turns to its execution; NRSVue breaks here
    **Apply:** `1Esd.2.30` la: `\v 30` → `\p \v 30`

21. **3:8** (para) 2.7 the proposal (3:4–7) carried out: they write; NRSVue breaks here
    **Apply:** `1Esd.3.8` la: `\v 8` → `\p \v 8`

22. **4:42** (punct) brackets round the inquit phrase → commas and the quotation broken round it (1 Chr pattern); colon after rēx kept
    **Apply:** `1Esd.4.42` la: `quidvīs (inquit` → `quidvīs,” inquit`
    **Apply:** `1Esd.4.42` la: `adloquēns) etiam` → `adloquēns, “etiam`

23. **4:52** (punct) brackets round the relative clause → commas
    **Apply:** `1Esd.4.52` la: `cotīdiē (quās` → `cotīdiē, quās`
    **Apply:** `1Esd.4.52` la: `habērent)` → `habērent,`

24. **4:61** (para) 2.7 the prayer ends; he goes to Babylon; NRSVue breaks here
    **Apply:** `1Esd.4.61` la: `\v 61` → `\p \v 61`

25. **5:7** (punct) brackets round the relative clause → commas
    **Apply:** `1Esd.5.7` la: `captīvitāte (in` → `captīvitāte, in`
    **Apply:** `1Esd.5.7` la: `fuerant)` → `fuerant,`

26. **5:26** (para) 2.7 the list turns from priests to Levites; NRSVue breaks here (as at 5:24)
    **Apply:** `1Esd.5.26` la: `\v 26` → `\p \v 26`

27. **5:29** (para) 2.7 the list turns to the temple servants; NRSVue breaks here
    **Apply:** `1Esd.5.29` la: `\v 29` → `\p \v 29`

28. **5:38** (para) 2.7 the priests not found registered; NRSVue breaks here (brackets kept: commas would pile up)
    **Apply:** `1Esd.5.38` la: `\v 38` → `\p \v 38`

29. **5:52** (note) R: Castellio has the temple being built; the Greek (and Ezra 3:6, settled: nōndum fundātō) not yet built; 5:56 lays the foundation two years later, so his text contradicts itself close by
    **Apply:** `1Esd.5.52` la: `exstruēbātur,` → `exstruēbātur\f + \fr 5:52 \ft Græcē οὔπω ᾠκοδόμητο, ‘nōndum exstrūctum erat’.\f*,`

30. **6:3** (para) 2.7 the governors arrive: a new scene; NRSVue breaks here
    **Apply:** `1Esd.6.3` la: `\v 3` → `\p \v 3`

31. **6:23** (punct) brackets round the relative clause → commas
    **Apply:** `1Esd.6.23` la: `Ecbatanīs (quod` → `Ecbatanīs, quod`
    **Apply:** `1Esd.6.23` la: `regiōne)` → `regiōne,`

32. **8:19** (para) 2.7 the decree turns from the treasurers to Ezra; NRSVue breaks here; the quotation reopens (8:18 left open)
    **Apply:** `1Esd.8.19` la: `\v 19 Tū` → `\p \v 19 “Tū`

33. **8:61** (punct) 2.4 participle phrase closed by a comma; the date goes with the departure as in the Greek and Ezra 8:31 (the comma decides the meaning)
    **Apply:** `1Esd.8.61` la: `fluviō,` → `fluviō`
    **Apply:** `1Esd.8.61` la: `prīmī` → `prīmī,`

34. **9:14** (para) 2.7 the speech ends; the commissioners take up the work; NRSVue breaks here
    **Apply:** `1Esd.9.14` la: `\v 14` → `\p \v 14`

35. **9:26** (para) 2.7 the list turns from the clergy to the laymen of Israel; NRSVue breaks here
    **Apply:** `1Esd.9.26` la: `\v 26` → `\p \v 26`
