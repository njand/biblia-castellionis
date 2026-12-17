# Hab: the final audit's changes

Built by `python -m pipeline audit Hab --proposals` from the readers' verses (`data/review/audit/Hab/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:2** (punct) 2.4 vocative marked off; 2.5 capital after ? (a second question, as the NRSVue)
    **Apply:** `Hab.1.2` la: `Quousque` → `Quousque,`
    **Apply:** `Hab.1.2` la: `mē apud` → `Mē apud`

2. **1:7** (punct) 2.4 no comma before ac joining the predicates; 2.2 verse-final colon → ; (1:8 goes on lowercase)
    **Apply:** `Hab.1.7` la: `est,` → `est`
    **Apply:** `Hab.1.7` la: `dignitāte:` → `dignitāte;`

3. **1:10** (punct) 2.2 colon → ;
    **Apply:** `Hab.1.10` la: `lūdibriō:` → `lūdibriō;`

4. **1:11** (punct) 2.4 participle phrase marked off
    **Apply:** `Hab.1.11` la: `aliquandō` → `aliquandō,`
    **Apply:** `Hab.1.11` la: `glīscēns` → `glīscēns,`

5. **1:12** (punct) 2.4 vocative marked off; comma between main clauses and colons → ;
    **Apply:** `Hab.1.12` la: `Deus,` → `Deus;`
    **Apply:** `Hab.1.12` la: `moriēmur:` → `moriēmur;`
    **Apply:** `Hab.1.12` la: `tū Jōva,` → `tū, Jōva,`
    **Apply:** `Hab.1.12` la: `dēstināstī:` → `dēstināstī;`

6. **1:13** (punct) 2.3 colon closing the relative clause Quī … potes → ,; verse-final colon closing the dum clause → , (1:14 facisque goes on the same question)
    **Apply:** `Hab.1.13` la: `potes:` → `potes,`
    **Apply:** `Hab.1.13` la: `sē:` → `sē,`

7. **1:16** (punct) 2.4 no comma before -que joining the objects
    **Apply:** `Hab.1.16` la: `condiciōnem,` → `condiciōnem`

8. **2:3** (punct) 2.2 colons → ; (; before enim)
    **Apply:** `Hab.2.3` la: `mentītur:` → `mentītur;`
    **Apply:** `Hab.2.3` la: `exspectātō:` → `exspectātō;`

9. **2:8** (punct) 2.4 no comma before et joining the objects of ob and of in (as 2:17)
    **Apply:** `Hab.2.8` la: `sanguinem,` → `sanguinem`
    **Apply:** `Hab.2.8` la: `urbem,` → `urbem`

10. **2:9** (punct) 2.1 ! after the exclamation heu
    **Apply:** `Hab.2.9` la: `ēvādās.` → `ēvādās!`

11. **2:10** (punct) verse-final colon → ; before 2:11's nam
    **Apply:** `Hab.2.10` la: `dabis:` → `dabis;`

12. **2:12** (punct) 2.1 ! after the exclamation heu
    **Apply:** `Hab.2.12` la: `condis.` → `condis!`

13. **2:15** (punct) 2.1 ! after the exclamation heu
    **Apply:** `Hab.2.15` la: `videās.` → `videās!`

14. **2:16** (punct) 2.4 no comma before comparative quam (no verb follows); 2.2 colon → ;
    **Apply:** `Hab.2.16` la: `Īnfāmiā,` → `Īnfāmiā`
    **Apply:** `Hab.2.16` la: `glōriā,` → `glōriā`
    **Apply:** `Hab.2.16` la: `dēnūdāre:` → `dēnūdāre;`

15. **2:18** (punct) 2.4 no comma before -que joining the subjects of prōdest
    **Apply:** `Hab.2.18` la: `cōnflātum,` → `cōnflātum`

16. **2:19** (punct) 2.3 colon before the dependent cum clause → ,; 2.1 ! closing the heu-exclamation
    **Apply:** `Hab.2.19` la: `scīlicet:` → `scīlicet,`
    **Apply:** `Hab.2.19` la: `præditum.` → `præditum!`

17. **3:2** (punct) 2.4 participle phrase marked off on both sides
    **Apply:** `Hab.3.2` la: `ego` → `ego,`

18. **3:5** (punct) 2.4 ablative absolute marked off
    **Apply:** `Hab.3.5` la: `pestis` → `pestis,`

19. **3:9** (punct) two main clauses without conjunction: comma → ;
    **Apply:** `Hab.3.9` la: `Sēla,` → `Sēla;`

20. **3:13** (punct) 2.4 no comma between the verb and its prepositional phrase; 2.2 colon → ;
    **Apply:** `Hab.3.13` la: `Prōdiistī,` → `Prōdiistī`
    **Apply:** `Hab.3.13` la: `ūnctōs:` → `ūnctōs;`

21. **3:14** (punct) 2.2 verse-final colon → ; (3:15 goes on lowercase)
    **Apply:** `Hab.3.14` la: `occultē:` → `occultē;`

22. **3:16** (punct) 2.2 colons → ;
    **Apply:** `Hab.3.16` la: `pectus:` → `pectus;`
    **Apply:** `Hab.3.16` la: `labia:` → `labia;`

23. **3:17** (punct) 2.2 colons → ;
    **Apply:** `Hab.3.17` la: `īnfrūctuōsæ:` → `īnfrūctuōsæ;`
    **Apply:** `Hab.3.17` la: `alimōniam:` → `alimōniam;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept both: 2:6 *quousque?* bracketed inside the woe, which closes with *!*; 3:8 the *ut* clause joined to the third *num* question.

Words checked and kept: 1:9 *arēnātim* (as printed; unknown to the macron sources).

24. **2:6** (punct) 2.4 no comma before -que joining the ablatives of ūtentur (high); edge, after-? flag: quousque? is an aside inside the woe (et … comparās goes on with quī … parās), so bracketed, and ! closes the heu-exclamation
    **Apply:** `Hab.2.6` la: `eō,` → `eō`
    **Apply:** `Hab.2.6` la: `tibi, quousque?` → `tibi (quousque?)`
    **Apply:** `Hab.2.6` la: `comparās.”` → `comparās!”`

25. **3:8** (punct) after-? flags: 2.5 capitals at each new num-question (high); edge: the ut clause belongs to the third question (it cannot begin a sentence): fuit? ut → fuit, ut
    **Apply:** `Hab.3.8` la: `\q2 num in` → `\q2 Num in`
    **Apply:** `Hab.3.8` la: `\q1 num in` → `\q1 Num in`
    **Apply:** `Hab.3.8` la: `fuit?` → `fuit,`
