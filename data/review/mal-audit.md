# Mal: the final audit's changes

Built by `python -m pipeline audit Mal --proposals` from the readers' verses (`data/review/audit/Mal/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:10** (form,punct) S: aramve → āramve (āra, as āram 1:7), vestra manū → vestrā manū (ablative); after-? flag: 2.5 capital Nōn; colon → ;
    **Apply:** `Mal.1.10` la: `aramve` → `āramve`
    **Apply:** `Mal.1.10` la: `nōn` → `Nōn`
    **Apply:** `Mal.1.10` la: `Jōva:` → `Jōva;`
    **Apply:** `Mal.1.10` la: `vestra` → `vestrā`

2. **2:6** (form,punct) S: amīce → amīcē (the adverb beside rēctē; the macron tool: adverb amīcē); 2.2 colon → ;; trace flag rēctē / printed recta documented (mal-draft-fixes.md)
    **Apply:** `Mal.2.6` la: `inīquitās: amīce` → `inīquitās; amīcē`

3. **3:10** (form,punct) S: æde mea → æde meā (ablative); 2.3 colon before the dependent nī clause → ,
    **Apply:** `Mal.3.10` la: `mea` → `meā`
    **Apply:** `Mal.3.10` la: `Jōva:` → `Jōva,`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

4. **1:2** (punct) 2.2 verse-final colon → ; (1:3 Ēsāum autem ōdī, the contrast)
    **Apply:** `Mal.1.2` la: `amāvī:` → `amāvī;`

5. **1:4** (punct) 2.4 no comma before the accusative and infinitive, none before et joining the two names; verse-final colon → , (1:5 id quod … goes on)
    **Apply:** `Mal.1.4` la: `Idūmæī,` → `Idūmæī`
    **Apply:** `Mal.1.4` la: `impietātis,` → `impietātis`
    **Apply:** `Mal.1.4` la: `perpetuum:` → `perpetuum,`

6. **1:5** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Mal.1.5` la: `dīcētis,` → `dīcētis`

7. **1:6** (punct) 2.4 no comma before et (servus shares dēbet); after-? flag: 2.5 capital at the second question
    **Apply:** `Mal.1.6` la: `patrem,` → `patrem`
    **Apply:** `Mal.1.6` la: `honor? sī ego` → `honor? Sī ego`

8. **1:7** (punct) after-? flags: in quō … contemnātis and in quō … polluātis are indirect questions (subjunctive after quæritis), so no ?; the sī clause closed by a comma (as 1:2)
    **Apply:** `Mal.1.7` la: `contemnātis?` → `contemnātis,`
    **Apply:** `Mal.1.7` la: `polluātis?` → `polluātis,`

9. **1:8** (punct) 2.2 colon → ;; 2.4 no comma before aut in the double indirect question (as before an)
    **Apply:** `Mal.1.8` la: `malum:` → `malum;`
    **Apply:** `Mal.1.8` la: `sīs,` → `sīs`

10. **1:11** (punct) 2.4 no comma before -que joining the subjects; 2.2 colon → ;
    **Apply:** `Mal.1.11` la: `suffītus,` → `suffītus`
    **Apply:** `Mal.1.11` la: `pūrum:` → `pūrum;`

11. **1:12** (punct) 2.4 no comma before -que joining the objects of habētis; verse-final colon → , (1:13 dīcitisque goes on with profānātis)
    **Apply:** `Mal.1.12` la: `pollūtā,` → `pollūtā`
    **Apply:** `Mal.1.12` la: `dēspectō:` → `dēspectō,`

12. **1:14** (punct) 2.2 colon → ; before nam
    **Apply:** `Mal.1.14` la: `immolat:` → `immolat;`

13. **2:3** (punct) 2.2 verse-final colon → ; (2:4 sciētisque, a new main clause)
    **Apply:** `Mal.2.3` la: `adhærēbit:` → `adhærēbit;`

14. **2:4** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Mal.2.4` la: `sciētisque,` → `sciētisque`

15. **2:5** (punct) 2.2 colon → ; (connecting relative quæ … dedī)
    **Apply:** `Mal.2.5` la: `pācis:` → `pācis;`

16. **2:7** (punct) 2.2 colon → ;
    **Apply:** `Mal.2.7` la: `dēbent:` → `dēbent;`

17. **2:10** (punct) after-? flags: 2.5 capitals at each new question
    **Apply:** `Mal.2.10` la: `nōnne` → `Nōnne`
    **Apply:** `Mal.2.10` la: `cūr` → `Cūr`

18. **2:11** (punct) 2.3 colon before the dependent sīquidem clause → ,
    **Apply:** `Mal.2.11` la: `Hierosolymīs:` → `Hierosolymīs,`

19. **2:15** (punct) after-? flag: 2.5 capital At
    **Apply:** `Mal.2.15` la: `at vōs` → `At vōs`

20. **3:1** (punct) 2.2 colon → ;
    **Apply:** `Mal.3.1` la: `avētis:` → `avētis;`

21. **3:2** (punct) after-? flags: aut … the alternative stays lowercase; 2.5 capital Erit; 2.4 no comma before aut sharing erit; verse-final colon → ; (3:3 sedēnsque goes on)
    **Apply:** `Mal.3.2` la: `erit` → `Erit`
    **Apply:** `Mal.3.2` la: `explōrāns,` → `explōrāns`
    **Apply:** `Mal.3.2` la: `fullōnia:` → `fullōnia;`

22. **3:3** (punct) 2.2 verse-final colon → ; (3:4 eritque)
    **Apply:** `Mal.3.3` la: `obmovēbunt:` → `obmovēbunt;`

23. **3:4** (punct) 2.4 no comma between the predicate and the subject
    **Apply:** `Mal.3.4` la: `Jōvæ,` → `Jōvæ`

24. **3:7** (punct) 2.2 colon → . (a new sentence, the command)
    **Apply:** `Mal.3.7` la: `servāstis: redīte` → `servāstis. Redīte`

25. **3:8** (punct) colons closing the sī clauses → , (as 1:2, 1:7); after-? flag: 2.5 capital Quod
    **Apply:** `Mal.3.8` la: `redeātis:` → `redeātis,`
    **Apply:** `Mal.3.8` la: `quod` → `Quod`
    **Apply:** `Mal.3.8` la: `mē:` → `mē,`

26. **3:9** (punct) 2.4 ūniversa gēns (in apposition to the addressed) marked off
    **Apply:** `Mal.3.9` la: `dēfraudētis` → `dēfraudētis,`

27. **3:11** (punct) 2.2 verse-final colon → ; (3:12 vōsque … prædicābunt)
    **Apply:** `Mal.3.11` la: `Jōva:` → `Jōva;`

28. **3:13** (punct) colon closing the sī clause → , (3:14 dīcitis the apodosis)
    **Apply:** `Mal.3.13` la: `loquāminī:` → `loquāminī,`

29. **3:14** (punct) 2.2 colon before speech without inquit; colon inside the speech → ;
    **Apply:** `Mal.3.14` la: `dīcitis,` → `dīcitis:`
    **Apply:** `Mal.3.14` la: `Deō:` → `Deō;`

30. **3:15** (punct) 2.4 no comma after et before the nested licet clause
    **Apply:** `Mal.3.15` la: `et,` → `et`

31. **3:17** (punct) paren flag: brackets round the inquit tag → commas; verse-final colon → ; (3:18 reversīque … discernētis)
    **Apply:** `Mal.3.17` la: `(inquit` → `inquit`
    **Apply:** `Mal.3.17` la: `Jōva,)` → `Jōva,`
    **Apply:** `Mal.3.17` la: `servientī:` → `servientī;`

32. **4:1** (punct) 2.4 no comma before -que joining the subjects nor between subject and predicate; neque … neque short pair (4B); 2.2 colon → ;
    **Apply:** `Mal.4.1` la: `superbī,` → `superbī`
    **Apply:** `Mal.4.1` la: `agentēs, stipula:` → `agentēs stipula;`
    **Apply:** `Mal.4.1` la: `relinquat,` → `relinquat`

33. **4:2** (punct) 2.2 colon → ;; 2.4 no comma before ut of a comparison without a verb
    **Apply:** `Mal.4.2` la: `sānitās:` → `sānitās;`
    **Apply:** `Mal.4.2` la: `lascīviētis,` → `lascīviētis`

34. **4:6** (punct) 2.4 no comma in the et … et pair of short phrases (4B)
    **Apply:** `Mal.4.6` la: `nātōs,` → `nātōs`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 8: 1:9 ; before *quī causa estis*; 1:13 ! after *Vah, quam*; 2:1 a colon before the precept; 2:14 *quamobrem?* kept, *Quoniam* capitalized; 2:16 the note cut to the Hebrew, Castellio and the old versions, without the clause on modern interpreters (as Joel 2:23, Jonah 2:6); 2:17 the rhetorical question in reported speech; new paragraphs at 2:13, 2:17, 3:16 and 4:4 where the NRSVue breaks; 3:16 *sēsē* for 1738's *se se* (the edited text's form; `text/orig/` keeps the page).

Words checked and kept: *āramve* (1:10), *vestrā manū* (1:10, 1:13, 2:13), *amīcē* (2:6) and *meā* (3:10) corrected.

35. **1:9** (punct) edge: colon → ; before the connecting relative quī causa estis (= for you are the cause), which stands as a main clause
    **Apply:** `Mal.1.9` la: `nostrī:` → `nostrī;`

36. **1:13** (form,punct) high: S vestra manū → vestrā manū; colon before speech without inquit; colon before adferātis (still in the cum clause) → ,; edge, after-? flag: ! after the exclamatory Vah, quam; the cum clause goes on lowercase after the quotation
    **Apply:** `Mal.1.13` la: `dīcitisque,` → `dīcitisque:`
    **Apply:** `Mal.1.13` la: `est?”` → `est!”`
    **Apply:** `Mal.1.13` la: `Jōva:` → `Jōva,`
    **Apply:** `Mal.1.13` la: `vestra` → `vestrā`

37. **2:1** (punct) edge: 2.2 colon announcing the precept (2:2 nisi …), where the comma ran the vocative into the nisi clause
    **Apply:** `Mal.2.1` la: `sacerdōtēs,` → `sacerdōtēs:`

38. **2:13** (form,para) high: S vestra manū → vestrā manū; edge: \p at the second charge (Adde quod; the NRSVue breaks)
    **Apply:** `Mal.2.13` la: `\v 13` → `\p \v 13`
    **Apply:** `Mal.2.13` la: `vestra` → `vestrā`

39. **2:14** (punct) high: 2.4 no comma before et (both share sit); edge, after-? flag: quamobrem? kept as the people's question (no verb, no subjunctive), the answer a new sentence Quoniam
    **Apply:** `Mal.2.14` la: `quoniam` → `Quoniam`
    **Apply:** `Mal.2.14` la: `socia,` → `socia`

40. **2:16** (note,punct) note: colon announcing nothing → ;; 2.4 apposition Deus Isrāēlītārum marked off (as Zeph 2:9); 2.2 colons → ; Claude: the clause on modern interpreters cut, as at Joel 2:23 and Jonah 2:6.
    **Apply:** `Mal.2.16` la: `dīmittere’: interpretēs nostræ ætātis Deum dīvortium ōdisse intellegunt;` → `dīmittere’;`
    **Apply:** `Mal.2.16` la: `Jōva Deus Isrāēlītārum:` → `Jōva, Deus Isrāēlītārum;`
    **Apply:** `Mal.2.16` la: `Jōva:` → `Jōva;`

41. **2:17** (punct,para) high: colon → .; after-? flag: in quō fatīgētis indirect (subjunctive), no ?; no comma before the accusative and infinitive nor before -que joining the infinitives; edge: \p at the new disputation (the NRSVue breaks); aliōquin ubinam esse … a rhetorical question in reported speech, so ? (commas round ubinam gone)
    **Apply:** `Mal.2.17` la: `\v 17` → `\p \v 17`
    **Apply:** `Mal.2.17` la: `vestrīs: quod` → `vestrīs. Quod`
    **Apply:** `Mal.2.17` la: `fatīgētis?` → `fatīgētis,`
    **Apply:** `Mal.2.17` la: `dīcitis,` → `dīcitis`
    **Apply:** `Mal.2.17` la: `Jōvæ,` → `Jōvæ`
    **Apply:** `Mal.2.17` la: `aliōquin, ubinam,` → `aliōquin ubinam`
    **Apply:** `Mal.2.17` la: `æquum.` → `æquum?`

42. **3:16** (form,para) doubled flag: sē sē → sēsē (1738 prints inter se se; the edited text writes sēsē elsewhere; phase 2 kept it as printed, so edge); \p at the narrative turn (Interim; the NRSVue breaks)
    **Apply:** `Mal.3.16` la: `\v 16` → `\p \v 16`
    **Apply:** `Mal.3.16` la: `sē sē` → `sēsē`

43. **4:4** (para) edge: \p at the closing charge (the NRSVue breaks at 4:4 and 4:5)
    **Apply:** `Mal.4.4` la: `\v 4` → `\p \v 4`
