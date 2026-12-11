# Titus: the final audit's changes

Built by `python -m pipeline audit Titus --proposals` from the readers' verses (`data/review/audit/Titus/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) detached apposition marked off (as Phlm 1:1); no comma before et joining the two objects of ad
    **Apply:** `Titus.1.1` la: `Paulus` → `Paulus,`
    **Apply:** `Titus.1.1` la: `Deī,` → `Deī`

2. **1:6** (punct) no capital after the colon closing 1:5
    **Apply:** `Titus.1.6` la: `Sī` → `sī`

3. **1:7** (punct) colon → comma before sed (the list goes on in 1:8)
    **Apply:** `Titus.1.7` la: `avārum:` → `avārum,`

4. **1:8** (punct) lowercase sed, continuing 1:7
    **Apply:** `Titus.1.8` la: `Sed` → `sed`

5. **1:9** (punct) no comma in et … et
    **Apply:** `Titus.1.9` la: `cohortārī,` → `cohortārī`

6. **1:10** (punct) no comma before et/atque joining predicate adjectives
    **Apply:** `Titus.1.10` la: `refrāctāriī,` → `refrāctāriī`
    **Apply:** `Titus.1.10` la: `vāniloquī,` → `vāniloquī`

7. **1:13** (punct) colon → ; (consequence)
    **Apply:** `Titus.1.13` la: `est:` → `est;`

8. **1:14** (punct) no comma before -que joining the datives
    **Apply:** `Titus.1.14` la: `fābulīs,` → `fābulīs`

9. **1:15** (punct) colons → ; (contrast, escalation)
    **Apply:** `Titus.1.15` la: `omnia:` → `omnia;`
    **Apply:** `Titus.1.15` la: `pūrum:` → `pūrum;`

10. **1:16** (punct) no comma in an et … et list
    **Apply:** `Titus.1.16` la: `nefāriī,` → `nefāriī`
    **Apply:** `Titus.1.16` la: `contumācēs,` → `contumācēs`

11. **2:6** (punct) colon → comma: 2:7's participle continues the sentence
    **Apply:** `Titus.2.6` la: `frūgī:` → `frūgī,`

12. **2:7** (punct) lowercase: continues 2:6
    **Apply:** `Titus.2.7` la: `In` → `in`

13. **2:12** (punct) no comma before -que inside the ablative absolute
    **Apply:** `Titus.2.12` la: `impietātī,` → `impietātī`

14. **2:13** (punct) no comma before -que joining the objects (comma after Deī kept: see report)
    **Apply:** `Titus.2.13` la: `beātitūdinem,` → `beātitūdinem`

15. **3:1** (punct) verse-final colon → . (3:2 begins a sentence)
    **Apply:** `Titus.3.1` la: `sint:` → `sint.`

16. **3:2** (punct) colon → ; between jussives
    **Apply:** `Titus.3.2` la: `maledīcant:` → `maledīcant;`

17. **3:5** (punct) no comma before -que joining the genitives
    **Apply:** `Titus.3.5` la: `renāscentiæ,` → `renāscentiæ`

18. **3:8** (punct) no comma before et joining predicate adjectives
    **Apply:** `Titus.3.8` la: `præclāra,` → `præclāra`

19. **3:9** (punct) no commas in the et … et list; colon → ; before enim
    **Apply:** `Titus.3.9` la: `quæstiōnibus,` → `quæstiōnibus`
    **Apply:** `Titus.3.9` la: `antīquitātibus,` → `antīquitātibus`
    **Apply:** `Titus.3.9` la: `supersedētō:` → `supersedētō;`

20. **3:11** (punct) no comma before the accusative and infinitive
    **Apply:** `Titus.3.11` la: `sciēns,` → `sciēns`

21. **3:12** (punct) colon → ; before enim
    **Apply:** `Titus.3.12` la: `Nīcopolim:` → `Nīcopolim;`

## Edge cases, for Nathan

**Decision:** 

22. **1:4** (note,punct) edge: Dominō is TR-only (Κυρίου; SBLGNT Χριστοῦ Ἰησοῦ), bracket per decision 52?; no comma before et joining the objects of ā
    **Apply:** `Titus.1.4` la: `Patre,` → `Patre`
    **Apply:** `Titus.1.4` la: `Dominō` → `[Dominō]`

23. **2:1** (punct) edge: relative clause marked off, though it is loquere's object
    **Apply:** `Titus.2.1` la: `loquere` → `loquere,`

24. **3:15** (para) edge: closing greetings as their own paragraph (NRSVue; as Phlm 23)
    **Apply:** `Titus.3.15` la: `\v 15` → `\p \v 15`
