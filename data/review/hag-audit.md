# Hag: the final audit's changes

Built by `python -m pipeline audit Hag --proposals` from the readers' verses (`data/review/audit/Hag/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:19** (form,punct) S: sēminā → sēmina (nominative plural of sēmen, subject of sunt); 2.4 no commas before aut joining the subjects
    **Apply:** `Hag.2.19` la: `sēminā,` → `sēmina,`
    **Apply:** `Hag.2.19` la: `vītēs,` → `vītēs`
    **Apply:** `Hag.2.19` la: `fīcūs,` → `fīcūs`
    **Apply:** `Hag.2.19` la: `pūnicæ,` → `pūnicæ`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **2:6** (note,punct) note moved before the comma (notes before the punctuation); 2.4 no comma before -que ending the series
    **Apply:** `Hag.2.6` la: `erit,\f` → `erit\f`
    **Apply:** `Hag.2.6` la: `12:26–27.\f*` → `12:26–27.\f*,`
    **Apply:** `Hag.2.6` la: `mare,` → `mare`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:1** (punct) 2.4 apposition pontificem maximum closed by a comma; 2.2 colon before the speech of 1:2
    **Apply:** `Hag.1.1` la: `maximum` → `maximum,`
    **Apply:** `Hag.1.1` la: `verbīs.` → `verbīs:`

4. **1:2** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Hag.1.2` la: `populus,` → `populus`

5. **1:3** (punct) 2.2 colon before the speech of 1:4 (no inquit)
    **Apply:** `Hag.1.3` la: `facit.` → `facit:`

6. **1:5** (punct) 2.2 colon before the Lord's words (as 1:7, lowercase after it as there)
    **Apply:** `Hag.1.5` la: `Jōva.` → `Jōva:`
    **Apply:** `Hag.1.5` la: `Advertite` → `advertite`

7. **1:6** (punct) 2.2 colons in the list of clauses → ; (trace flag sēminātis documented, hag-draft-fixes.md)
    **Apply:** `Hag.1.6` la: `colligitis:` → `colligitis;`
    **Apply:** `Hag.1.6` la: `satiārī:` → `satiārī;`
    **Apply:** `Hag.1.6` la: `calēscere:` → `calēscere;`

8. **1:9** (punct) 2.2 colon → ;; colon before the new question → . and 2.5 capital Quamobrem
    **Apply:** `Hag.1.9` la: `parum:` → `parum;`
    **Apply:** `Hag.1.9` la: `difflō:` → `difflō.`
    **Apply:** `Hag.1.9` la: `quamobrem?` → `Quamobrem?`

9. **1:10** (punct) 2.4 no comma in the et … et pair sharing negat
    **Apply:** `Hag.1.10` la: `rōrem,` → `rōrem`

10. **1:11** (punct) 2.4 no commas in the et … et list of short phrases (4B); the relative clause marked off both sides
    **Apply:** `Hag.1.11` la: `terram,` → `terram`
    **Apply:** `Hag.1.11` la: `montēs,` → `montēs`
    **Apply:** `Hag.1.11` la: `frūmentum,` → `frūmentum`
    **Apply:** `Hag.1.11` la: `mustum,` → `mustum`
    **Apply:** `Hag.1.11` la: `oleum,` → `oleum`
    **Apply:** `Hag.1.11` la: `hominēs,` → `hominēs`
    **Apply:** `Hag.1.11` la: `pecora,` → `pecora`

11. **1:12** (punct) 2.4 no comma before et joining the datives of obtemperārunt
    **Apply:** `Hag.1.12` la: `mandātō,` → `mandātō`

12. **1:13** (punct) 2.4 detached apposition Jōvæ nūntius marked off
    **Apply:** `Hag.1.13` la: `Haggæus` → `Haggæus,`

13. **2:2** (punct) 2.2 colon before the speech of 2:3
    **Apply:** `Hag.2.2` la: `verba.` → `verba:`

14. **2:4** (punct) 2.2 colons → ;, ; before nam; 2.4 vocative omnis regiōnis populus marked off
    **Apply:** `Hag.2.4` la: `Jōva:` → `Jōva;`
    **Apply:** `Hag.2.4` la: `pontifex:` → `pontifex;`
    **Apply:** `Hag.2.4` la: `estō omnis` → `estō, omnis`
    **Apply:** `Hag.2.4` la: `agite:` → `agite;`

15. **2:5** (punct) 2.2 colon → ;
    **Apply:** `Hag.2.5` la: `spīritus:` → `spīritus;`

16. **2:9** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Hag.2.9` la: `glōria,` → `glōria`

17. **2:10** (punct) 2.2 colon before the speech of 2:11
    **Apply:** `Hag.2.10` la: `modum.` → `modum:`

18. **2:14** (para,punct) 2.7 \p at the change of speaker; 2.2 colon → ;
    **Apply:** `Hag.2.14` la: `\v 14` → `\p \v 14`
    **Apply:** `Hag.2.14` la: `Jōva:` → `Jōva;`

19. **2:16** (punct) 2.3 colon between the two members of the ut clause (each with its comma) → ;; verse-final colon before 2:17's cum clause → ,
    **Apply:** `Hag.2.16` la: `dēnārius:` → `dēnārius;`
    **Apply:** `Hag.2.16` la: `vīgintī:` → `vīgintī,`

20. **2:21** (punct) 2.2 colon before the speech
    **Apply:** `Hag.2.21` la: `modum.` → `modum:`

21. **2:23** (punct) 2.3 colon before the dependent quoniam clause → ,
    **Apply:** `Hag.2.23` la: `habēbō:` → `habēbō,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

22. **2:13** (para) 2.7 \p at each change of speaker (Haggai; the priests)
    **Apply:** `Hag.2.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Hag.2.13` la: `polluētur?”` → `polluētur?” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 2: 1:4 the two questions as one; 2:12 *an id cōnsecrētur* an indirect question, its ? gone; and the 2:7 note cut to the Hebrew, the Vulgate and Castellio, without the clause on modern interpreters (as Joel 2:23, Jonah 2:6), *intellegit* supplied.

Words checked and kept: *Ergōne* (1:4, the enclitic joined) and *sēmina* (2:19) corrected; the 2:6 note citing Hebrews 12:26–27 kept as settled.

23. **1:4** (form,punct) high: S Ergō nē → Ergōne (the enclitic joined, as 1 Sam 14:45, 2 Sam 1:19); edge, after-? flag: et ista ædēs … is the same question (the NRSVue one question), so one ? at the end
    **Apply:** `Hag.1.4` la: `“Ergō nē` → `“Ergōne`
    **Apply:** `Hag.1.4` la: `ædibus?` → `ædibus,`

24. **2:7** (note) 2.2 colon inside the note that announces nothing → ; Claude: the clause on modern interpreters cut, as at Joel 2:23 and Jonah 2:6.
    **Apply:** `Hag.2.7` la: `gentium’:` → `gentium’;`
    **Apply:** `Hag.2.7` la: `habet, interpretēs nostræ ætātis gentium opēs intellegunt,` → `habet,`
    **Apply:** `Hag.2.7` la: `venientēs.\f*,` → `venientēs intellegit.\f*,`

25. **2:12** (punct,para) high: 2.4 no commas before aut joining the objects of tangat; \p at the change of speaker (the priests answer); edge: an id cōnsecrētur is an indirect question after interrogā (2:11, subjunctive), so no ? (the NRSVue has a direct question)
    **Apply:** `Hag.2.12` la: `pānem,` → `pānem`
    **Apply:** `Hag.2.12` la: `pulmentum,` → `pulmentum`
    **Apply:** `Hag.2.12` la: `vīnum,` → `vīnum`
    **Apply:** `Hag.2.12` la: `oleum,` → `oleum`
    **Apply:** `Hag.2.12` la: `cōnsecrētur?”` → `cōnsecrētur.” \p`
