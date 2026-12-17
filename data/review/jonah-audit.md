# Jonah: the final audit's changes

Built by `python -m pipeline audit Jonah --proposals` from the readers' verses (`data/review/audit/Jonah/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) 2.4 detached apposition marked off
    **Apply:** `Jonah.1.1` la: `Jōnæ` → `Jōnæ,`
    **Apply:** `Jonah.1.1` la: `fīliō` → `fīliō,`

2. **1:2** (punct) 2.4 apposition marked off (as 3:2); no comma before the accusative and infinitive
    **Apply:** `Jonah.1.2` la: `Nīnivēn` → `Nīnivēn,`
    **Apply:** `Jonah.1.2` la: `urbem` → `urbem,`
    **Apply:** `Jonah.1.2` la: `prædicāret,` → `prædicāret`

3. **1:5** (punct) 2.3 colon before the cum clause → ,
    **Apply:** `Jonah.1.5` la: `facere:` → `facere,`

4. **1:7** (para,punct) \p at the change of speaker (captain → sailors; NRSVue breaks here); 2.2 colon → . (new action), capital
    **Apply:** `Jonah.1.7` la: `\v 7` → `\p \v 7`
    **Apply:** `Jonah.1.7` la: `sortēs: cumque` → `sortēs. Cumque`

5. **1:8** (punct) indirect questions after Expōne lose ?; no comma in the short et pair
    **Apply:** `Jonah.1.8` la: `sīs,` → `sīs`
    **Apply:** `Jonah.1.8` la: `gentium?”` → `gentium.”`

6. **1:9** (punct) no comma before the accusatives and infinitives
    **Apply:** `Jonah.1.9` la: `respondit,` → `respondit`
    **Apply:** `Jonah.1.9` la: `esse,` → `esse`

7. **1:12** (para,punct) \p at the change of speaker; no comma before the accusative and infinitive
    **Apply:** `Jonah.1.12` la: `\v 12` → `\p \v 12`
    **Apply:** `Jonah.1.12` la: `ego,` → `ego`

8. **1:13** (punct) 2.2 colon → . before the connecting relative, capital
    **Apply:** `Jonah.1.13` la: `cōnārī: quod` → `cōnārī. Quod`

9. **1:14** (punct) ; before nam
    **Apply:** `Jonah.1.14` la: `repetās:` → `repetās;`

10. **1:17** (punct) 2.2 colon → . before the connecting relative, capital; no comma in the short ac pair
    **Apply:** `Jonah.1.17` la: `absorbendum: cujus` → `absorbendum. Cujus`
    **Apply:** `Jonah.1.17` la: `diēs,` → `diēs`

11. **2:7** (punct) 2.4 vocative marked off
    **Apply:** `Jonah.2.7` la: `mentem Jōva` → `mentem, Jōva,`

12. **2:9** (punct) no comma after et before the nested clause
    **Apply:** `Jonah.2.9` la: `et,` → `et`

13. **2:10** (punct) 2.2 verse-final colon → ; (3:1 et … goes on lowercase)
    **Apply:** `Jonah.2.10` la: `ēvomuit:` → `ēvomuit;`

14. **3:4** (punct) no comma before the infinitive fore
    **Apply:** `Jonah.3.4` la: `prōclāmāvit,` → `prōclāmāvit`

15. **3:7** (punct) no comma before the infinitives or between the pair sharing them; 4B short nē … nēve and sīve … sīve pairs
    **Apply:** `Jonah.3.7` la: `jussitque,` → `jussitque`
    **Apply:** `Jonah.3.7` la: `prædicārī,` → `prædicārī`
    **Apply:** `Jonah.3.7` la: `hominēs,` → `hominēs`
    **Apply:** `Jonah.3.7` la: `majōra,` → `majōra`

16. **3:8** (punct) no comma inside the ablative absolute; no comma before et joining objects of ā
    **Apply:** `Jonah.3.8` la: `pecudibus,` → `pecudibus`
    **Apply:** `Jonah.3.8` la: `mōribus,` → `mōribus`

17. **4:2** (punct) 2.2 colon → ;; no comma before the accusative and infinitive
    **Apply:** `Jonah.4.2` la: `essem:` → `essem;`
    **Apply:** `Jonah.4.2` la: `scīrem,` → `scīrem`

18. **4:3** (punct) 2.4 quæsō parenthetical; no comma round comparative quam
    **Apply:** `Jonah.4.3` la: `aufer quæsō` → `aufer, quæsō,`
    **Apply:** `Jonah.4.3` la: `morī,` → `morī`
    **Apply:** `Jonah.4.3` la: `vīvere,` → `vīvere`

19. **4:8** (punct) colon before the participle phrase → ,; no comma round comparative quam
    **Apply:** `Jonah.4.8` la: `ōrāret:` → `ōrāret,`
    **Apply:** `Jonah.4.8` la: `sibi,` → `sibi`
    **Apply:** `Jonah.4.8` la: `vītam,` → `vītam`

20. **4:10** (para,punct) \p at the change of speaker; 4B nec … nec; colon before the relative → ,
    **Apply:** `Jonah.4.10` la: `\v 10` → `\p \v 10`
    **Apply:** `Jonah.4.10` la: `ēlabōrāstī,` → `ēlabōrāstī`
    **Apply:** `Jonah.4.10` la: `auxistī:` → `auxistī,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

21. **1:10** (para) \p at the change of speaker (direct speech after Jonah's reported answer)
    **Apply:** `Jonah.1.10` la: `\v 10` → `\p \v 10`

22. **4:9** (para) \p at each change of speaker (God; then Jonah, inside the verse); NRSVue breaks at 4:9
    **Apply:** `Jonah.4.9` la: `\v 9` → `\p \v 9`
    **Apply:** `Jonah.4.9` la: `īrāsceris?”` → `īrāsceris?” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 4: 2:4 the bracketed *inquiēbam* as a speech tag inside the quotation; 2:6 the note cut to Castellio's reading, without the clause on modern interpreters; paragraph breaks at 3:6 and 4:6 where the NRSVue has them.

23. **2:4** (quote,punct) edge: brackets round inquiēbam → the inquit form, the inner quotation closed and reopened round it
    **Apply:** `Jonah.2.4` la: `‘Scīlicet, (inquiēbam,) tuam` → `‘Scīlicet,’ inquiēbam, ‘tuam`

24. **2:6** (note) edge: the note's modern opinion (interpretēs nostræ ætātis …) cut to the formula Castelliō … intellegit, as the reader's brief rules; Hebrew checked, anchor right
    **Apply:** `Jonah.2.6` la: `meam’: interpretēs nostræ ætātis` → `meam’; Castelliō`
    **Apply:** `Jonah.2.6` la: `Deō grātiās agentem intellegunt, Castelliō dēspērantem.\f*?’` → `dēspērantem intellegit.\f*?’`

25. **3:6** (para,punct) high: no comma after et before the ablative absolute; verse-final colon → ; (3:7 jussitque). edge: \p (the king, a new subject; NRSVue breaks here)
    **Apply:** `Jonah.3.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Jonah.3.6` la: `et,` → `et`
    **Apply:** `Jonah.3.6` la: `humī:` → `humī;`

26. **4:6** (para,punct) high: colon → . before the connecting relative, capital. edge: \p (a new episode, the plant; NRSVue breaks here)
    **Apply:** `Jonah.4.6` la: `\v 6` → `\p \v 6`
    **Apply:** `Jonah.4.6` la: `dēfenderet: quā` → `dēfenderet. Quā`
