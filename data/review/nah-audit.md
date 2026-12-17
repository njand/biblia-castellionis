# Nah: the final audit's changes

Built by `python -m pipeline audit Nah --proposals` from the readers' verses (`data/review/audit/Nah/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **3:8** (form,punct) form: enclitic ne joined (Tū ne → Tūne); 2.4 no comma before comparative quam
    **Apply:** `Nah.3.8` la: `Tū ne` → `Tūne`
    **Apply:** `Nah.3.8` la: `eris,` → `eris`

2. **3:17** (form,punct) form: the hedge is sæpēs (sēpibus → sæpibus, decision 18; 1738 sepibus, leaf 1049 col 1 line 905); 2.4 no comma after ut before the nested indirect question
    **Apply:** `Nah.3.17` la: `sēpibus,` → `sæpibus,`
    **Apply:** `Nah.3.17` la: `ut,` → `ut`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:2** (punct) 2.4 no comma before et joining the two predicates of one clause
    **Apply:** `Nah.1.2` la: `æmulus,` → `æmulus`

4. **1:3** (punct) 2.4 no comma before -que joining predicates; 2.2 colon → . (a new statement, capital already; NRSVue begins a stanza here)
    **Apply:** `Nah.1.3` la: `tardus,` → `tardus`
    **Apply:** `Nah.1.3` la: `concēdat:` → `concēdat.`

5. **1:4** (punct) 2.2 colon → ;
    **Apply:** `Nah.1.4` la: `exsiccat:` → `exsiccat;`

6. **1:8** (punct) 2.4 no comma after ac before the ablative absolute
    **Apply:** `Nah.1.8` la: `ac,` → `ac`

7. **1:9** (punct) 2.5 capital after ? (a connecting relative begins the sentence, as Amos 5:18)
    **Apply:** `Nah.1.9` la: `quī` → `Quī`

8. **1:13** (punct) 2.2 verse-final colon → ; (1:14 goes on lowercase)
    **Apply:** `Nah.1.13` la: `abrumpam:` → `abrumpam;`

9. **1:14** (punct) 2.4 no comma after ac before the ablative absolute; 2.2 colons → ;
    **Apply:** `Nah.1.14` la: `ac,` → `ac`
    **Apply:** `Nah.1.14` la: `amplius:` → `amplius;`
    **Apply:** `Nah.1.14` la: `sepulcrum:` → `sepulcrum;`

10. **1:15** (punct) 2.2 colons → ; (; before enim)
    **Apply:** `Nah.1.15` la: `fēsta:` → `fēsta;`
    **Apply:** `Nah.1.15` la: `vōta:` → `vōta;`

11. **2:1** (punct) 2.2 colons → ; (; before 2:2's enim)
    **Apply:** `Nah.2.1` la: `viam:` → `viam;`
    **Apply:** `Nah.2.1` la: `latera:` → `latera;`
    **Apply:** `Nah.2.1` la: `admodum:` → `admodum;`

12. **2:5** (punct) 2.2 colon → ;
    **Apply:** `Nah.2.5` la: `nōbilium:` → `nōbilium;`

13. **2:7** (punct) 2.2 verse-final colon → ; (2:8 goes on lowercase)
    **Apply:** `Nah.2.7` la: `tundentēs:` → `tundentēs;`

14. **2:8** (punct) 2.4 ablative absolute marked off
    **Apply:** `Nah.2.8` la: `aquā illīs` → `aquā, illīs`

15. **2:9** (punct) 2.4 no comma before et joining the objects of dīripite
    **Apply:** `Nah.2.9` la: `aurum,` → `aurum`

16. **2:10** (punct) 2.2 colons → ;
    **Apply:** `Nah.2.10` la: `dēpopulātiō:` → `dēpopulātiō;`
    **Apply:** `Nah.2.10` la: `remollēscunt:` → `remollēscunt;`
    **Apply:** `Nah.2.10` la: `labant:` → `labant;`

17. **3:1** (punct) 2.1 ! after the exclamation heu (as Amos 6:1)
    **Apply:** `Nah.3.1` la: `prædā.` → `prædā!`

18. **3:5** (punct) 2.2 verse-final colon → ; (3:6 goes on lowercase)
    **Apply:** `Nah.3.5` la: `ostendam:` → `ostendam;`

19. **3:7** (punct) 2.4 no comma after ut before the nested relative; 2.2 colon in the speech → ;; 2.5 capital after ? (Unde a new question)
    **Apply:** `Nah.3.7` la: `ut,` → `ut`
    **Apply:** `Nah.3.7` la: `Nīnivē:` → `Nīnivē;`
    **Apply:** `Nah.3.7` la: `unde` → `Unde`

20. **3:10** (punct) 2.2 colon → ;
    **Apply:** `Nah.3.10` la: `exsilium:` → `exsilium;`

21. **3:11** (punct) 2.2 colon → ;
    **Apply:** `Nah.3.11` la: `latēbis:` → `latēbis;`

22. **3:13** (punct) 2.2 colon → ;
    **Apply:** `Nah.3.13` la: `sunt:` → `sunt;`

23. **3:14** (punct) verse-final comma between main clauses (3:15 ibi … cōnsūmet a new statement) → ;
    **Apply:** `Nah.3.14` la: `figlīnam,` → `figlīnam;`

24. **3:15** (punct) 2.2 colon → ;; 2.4 no comma before comparative quam (tam … quam, no verb)
    **Apply:** `Nah.3.15` la: `perdet:` → `perdet;`
    **Apply:** `Nah.3.15` la: `tam cōpiōsa, quam taurī` → `tam cōpiōsa quam taurī`
    **Apply:** `Nah.3.15` la: `tam cōpiōsa, quam lōcustæ,` → `tam cōpiōsa quam lōcustæ,`

25. **3:16** (punct) 2.2 colon → ;
    **Apply:** `Nah.3.16` la: `numerōsiōrēs:` → `numerōsiōrēs;`

26. **3:18** (punct) 2.2 colons → ;
    **Apply:** `Nah.3.18` la: `rēx:` → `rēx;`
    **Apply:** `Nah.3.18` la: `nōbilēs:` → `nōbilēs;`

27. **3:19** (punct) 2.2 colon → ;; ; before enim
    **Apply:** `Nah.3.19` la: `calamitās:` → `calamitās;`
    **Apply:** `Nah.3.19` la: `complōdunt:` → `complōdunt;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 3: 1:6 the ablative absolutes inside the second question, one ?; 2:11 one question, as the NRSVue reads it; 2:13 the clause after the bracketed *inquit* takes a colon, as 3:5.

28. **1:6** (punct) after-? flag: the ablative absolutes fluente … dissilientibus belong to the second question (they cannot begin a sentence): ? moved to the verse's end
    **Apply:** `Nah.1.6` la: `cōnsistat?` → `cōnsistat,`
    **Apply:** `Nah.1.6` la: `dissilientibus.` → `dissilientibus?`

29. **2:11** (punct) after-? flags: one question (et ipsa … pāscua shares ubi est; the relative quō … belongs to it): one ? at its end
    **Apply:** `Nah.2.11` la: `lustrum?` → `lustrum`
    **Apply:** `Nah.2.11` la: `pāscua?` → `pāscua,`
    **Apply:** `Nah.2.11` la: `nūllō.` → `nūllō?`

30. **2:13** (punct) brackets round inquit → commas (high); edge: the comma splice after it → : as 3:5 Ēn tē ego petō, inquit armipotēns Jōva: retegam
    **Apply:** `Nah.2.13` la: `(inquit` → `inquit`
    **Apply:** `Nah.2.13` la: `Jōva,)` → `Jōva:`
