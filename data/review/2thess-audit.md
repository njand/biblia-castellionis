# 2Thess: the final audit's changes

Built by `python -m pipeline audit 2Thess --proposals` from the readers' verses (`data/review/audit/2Thess/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) no comma in the et … et list of senders; none before et Dominī, which shares est inside the relative clause
    **Apply:** `2Thess.1.1` la: `Paulus,` → `Paulus`
    **Apply:** `2Thess.1.1` la: `Silvānus,` → `Silvānus`
    **Apply:** `2Thess.1.1` la: `est,` → `est`

2. **1:2** (punct) no comma before et joining ablatives under one ā
    **Apply:** `2Thess.1.2` la: `nostrō,` → `nostrō`

3. **1:4** (punct) verse-final colon → . (1:5 begins a sentence, Quod indiciō est)
    **Apply:** `2Thess.1.4` la: `calamitātibus:` → `calamitātibus.`

4. **1:5** (punct) no comma before the infinitive fore; the comma before ut stays
    **Apply:** `2Thess.1.5` la: `est,` → `est`

5. **1:9** (punct) no comma before -que joining datives that share dabunt
    **Apply:** `2Thess.1.9` la: `Dominō,` → `Dominō`

6. **1:11** (punct) no comma between the object opus and its verbs (et … et adverbs)
    **Apply:** `2Thess.1.11` la: `opus,` → `opus`

7. **2:1** (punct) no comma before et joining the two objects of ad inside the quod clause
    **Apply:** `2Thess.2.1` la: `Chrīstī,` → `Chrīstī`

8. **2:4** (punct) no comma before aut joining words under dīcitur; colon → , before the dependent result clause adeō, ut
    **Apply:** `2Thess.2.4` la: `deus,` → `deus`
    **Apply:** `2Thess.2.4` la: `extollit:` → `extollit,`

9. **2:5** (punct) no comma before the accusative and infinitive mē … dīcere
    **Apply:** `2Thess.2.5` la: `meministis,` → `meministis`

10. **2:6** (punct) verse-final colon → . (2:7 begins a sentence)
    **Apply:** `2Thess.2.6` la: `tempore:` → `tempore.`

11. **2:7** (punct) colon → ; (contrast); verse-final colon → . (2:8 Tum dēmum begins a sentence)
    **Apply:** `2Thess.2.7` la: `agitur:` → `agitur;`
    **Apply:** `2Thess.2.7` la: `tollātur:` → `tollātur.`

12. **2:8** (punct) verse-final colon → . (2:9 Cujus begins a sentence)
    **Apply:** `2Thess.2.8` la: `dēlēbit:` → `dēlēbit.`

13. **2:10** (punct) colon → , before the dependent quoniam clause
    **Apply:** `2Thess.2.10` la: `quidem:` → `quidem,`

14. **2:13** (punct) no comma before -que joining the two objects of per
    **Apply:** `2Thess.2.13` la: `sānctimōniam,` → `sānctimōniam`

15. **2:16** (para,punct) paragraph: exhortation turns to prayer (NRSVue breaks here); no comma before et joining the two subjects
    **Apply:** `2Thess.2.16` la: `\v 16` → `\p \v 16`
    **Apply:** `2Thess.2.16` la: `Chrīstus,` → `Chrīstus`

16. **3:4** (punct) no comma before the accusative and infinitive vōs … facere
    **Apply:** `2Thess.3.4` la: `cōnfīdimus,` → `cōnfīdimus`

17. **3:5** (punct) no comma before -que joining the two objects of ad
    **Apply:** `2Thess.3.5` la: `cāritātem,` → `cāritātem`

18. **3:8** (punct) verse-final colon → . (3:9 Nōn quia begins a sentence)
    **Apply:** `2Thess.3.8` la: `essēmus:` → `essēmus.`

19. **3:16** (punct) no comma between subject and verb
    **Apply:** `2Thess.3.16` la: `Dominus,` → `Dominus`

## Edge cases, for Nathan

**Decision:** accept 20 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

20. **2:2** (punct) edge: nec … nec … nec series taken as an et … et list, its inner commas off
    **Apply:** `2Thess.2.2` la: `spīritū,` → `spīritū`
    **Apply:** `2Thess.2.2` la: `ōrātiōne,` → `ōrātiōne`

21. **2:3** (punct) edge: colon → ; before nam (a reason, not an explanation the clause leads up to)
    **Apply:** `2Thess.2.3` la: `dēcipiat:` → `dēcipiat;`

22. **3:2** (punct) edge: colon → ; before the reason nec enim (as 2:3 before nam)
    **Apply:** `2Thess.3.2` la: `hominibus:` → `hominibus;`

23. **3:14** (para) edge: paragraph; the Latin turns from the idle to the disobedient (Quod sī), NRSVue breaks here
    **Apply:** `2Thess.3.14` la: `\v 14` → `\p \v 14`
