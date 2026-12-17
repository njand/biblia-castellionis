# Mic: the final audit's changes

Built by `python -m pipeline audit Mic --proposals` from the readers' verses (`data/review/audit/Mic/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:1** (slip,punct) S: sī modō → modo (the adverb; 1738 si modo, leaf 1043 col 1 line 55); 2.4 no comma before -que joining the participle phrases; 2.2 verse-final colon → , (2:2's quī is a relative)
    **Apply:** `Mic.2.1` la: `comminīscentēs,` → `comminīscentēs`
    **Apply:** `Mic.2.1` la: `modō` → `modo`
    **Apply:** `Mic.2.1` la: `manū:` → `manū,`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **6:16** (form,punct) 2.4 no comma before -que joining the subjects of observantur, nor before et joining the objects of cūrem; F: Amriana → Ambriāna, King Omri as settled Kings and Chronicles name him (Ambris, Ambriānī); 1738 leaf 1046 prints Amriana
    **Apply:** `Mic.6.16` la: `Amriana īnstitūta,` → `Ambriāna īnstitūta`
    **Apply:** `Mic.6.16` la: `vāstandōs,` → `vāstandōs`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:1** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Mic.1.1` la: `Achazī,` → `Achazī`

4. **1:2** (punct) 2.4 vocatives marked off
    **Apply:** `Mic.1.2` la: `Audīte` → `Audīte,`
    **Apply:** `Mic.1.2` la: `attende` → `attende,`

5. **1:4** (punct) 2.2 verse-final colon → ; (1:5 goes on lowercase); the explanatory colon before illī … hæ kept
    **Apply:** `Mic.1.4` la: `præcipitantibus:` → `præcipitantibus;`

6. **1:6** (punct) 2.2 colon → ;
    **Apply:** `Mic.1.6` la: `redigam:` → `redigam;`

7. **1:7** (punct) 2.2 colon before quippe → ;
    **Apply:** `Mic.1.7` la: `redigam:` → `redigam;`

8. **1:8** (punct) 2.2 colon → ;; 2.4 no comma before et joining objects of ēdam
    **Apply:** `Mic.1.8` la: `incēdēns:` → `incēdēns;`
    **Apply:** `Mic.1.8` la: `rītū,` → `rītū`

9. **1:10** (punct) 2.2 colon → ;
    **Apply:** `Mic.1.10` la: `ēdideritis:` → `ēdideritis;`

10. **1:11** (punct) 2.4 vocative marked off; 2.2 colons → ; (incolæ in the second clause is exeuntō's subject: no comma)
    **Apply:** `Mic.1.11` la: `Commigrāte` → `Commigrāte,`
    **Apply:** `Mic.1.11` la: `dētēctī:` → `dētēctī;`
    **Apply:** `Mic.1.11` la: `incolæ:` → `incolæ;`

11. **1:15** (punct) two main clauses without conjunction joined by a comma → ;
    **Apply:** `Mic.1.15` la: `Mārēsæ,` → `Mārēsæ;`

12. **1:16** (punct) 2.2 colon → ;
    **Apply:** `Mic.1.16` la: `fīliōs:` → `fīliōs;`

13. **2:4** (punct) 2.2 colon inside the speech → ;; 2.4 no comma between the prepositional phrase and the object inside the ut clause
    **Apply:** `Mic.2.4` la: `permūtat:` → `permūtat;`
    **Apply:** `Mic.2.4` la: `reddendō,` → `reddendō`

14. **2:6** (punct) 2.2 colon → ;
    **Apply:** `Mic.2.6` la: `vāticināminī:` → `vāticināminī;`

15. **2:7** (punct) 2.5 capital after ? (nōnne a new question; an is the alternative, stays lowercase)
    **Apply:** `Mic.2.7` la: `nōnne` → `Nōnne`

16. **2:8** (punct) 2.2 colon → ; (contrast)
    **Apply:** `Mic.2.8` la: `surgit:` → `surgit;`

17. **2:10** (punct) ; before enim (never ,); 2.2 colon → ;
    **Apply:** `Mic.2.10` la: `ābīte,` → `ābīte;`
    **Apply:** `Mic.2.10` la: `requiēs:` → `requiēs;`

18. **2:11** (punct) speech without inquit takes a colon; the sī clause closes with a comma inside the quotation, not a colon
    **Apply:** `Mic.2.11` la: `mentīrētur,` → `mentīrētur:`
    **Apply:** `Mic.2.11` la: `tēmētō”:` → `tēmētō,”`

19. **2:13** (punct) 2.2 colon → ;
    **Apply:** `Mic.2.13` la: `eōs:` → `eōs;`

20. **3:1** (punct) speech without inquit takes a colon (unquoted, the book's convention); 2.4 no comma before et joining the vocatives; 2.2 colon → ;
    **Apply:** `Mic.3.1` la: `autem,` → `autem:`
    **Apply:** `Mic.3.1` la: `Jācōbēōrum,` → `Jācōbēōrum`
    **Apply:** `Mic.3.1` la: `gubernātōrēs:` → `gubernātōrēs;`

21. **3:2** (punct) 2.2 verse-final colon → ; (3:3 a second relative clause, with commas of its own)
    **Apply:** `Mic.3.2` la: `ossibus:` → `ossibus;`

22. **3:3** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Mic.3.3` la: `et,` → `et`

23. **3:4** (punct) 2.4 cum clause marked off where it completes Erit (as Accidit, ut)
    **Apply:** `Mic.3.4` la: `Erit` → `Erit,`

24. **3:5** (punct) 2.2 colon → ;
    **Apply:** `Mic.3.5` la: `prōclāmant:` → `prōclāmant;`

25. **3:8** (punct) 2.4 no comma before -que joining the genitives of plēnus
    **Apply:** `Mic.3.8` la: `spīritū,` → `spīritū`

26. **3:9** (punct) 2.4 no comma before et joining the vocatives
    **Apply:** `Mic.3.9` la: `Jācōbēōrum,` → `Jācōbēōrum`

27. **3:11** (punct) 2.2 colon → ;
    **Apply:** `Mic.3.11` la: `dīvīnant:` → `dīvīnant;`

28. **4:1** (punct) 2.4 no comma before et joining the predicates of sit
    **Apply:** `Mic.4.1` la: `fīxus,` → `fīxus`

29. **4:3** (punct) 2.4 no comma before et joining objects of cūdent; 2.2 colon → ;
    **Apply:** `Mic.4.3` la: `vōmerēs,` → `vōmerēs`
    **Apply:** `Mic.4.3` la: `falcēs:` → `falcēs;`

30. **4:6** (punct) brackets round inquit → commas (as 5:10)
    **Apply:** `Mic.4.6` la: `(inquit Jōva,)` → `inquit Jōva,`

31. **4:10** (punct) ; before enim
    **Apply:** `Mic.4.10` la: `pariēns:` → `pariēns;`

32. **4:11** (punct) 2.4 no comma before the accusative and infinitive, nor before -que joining the two infinitives
    **Apply:** `Mic.4.11` la: `dīcentēs,` → `dīcentēs`
    **Apply:** `Mic.4.11` la: `esse,` → `esse`

33. **4:13** (punct) ; before nam; 4B no comma in the short et … et list
    **Apply:** `Mic.4.13` la: `Sīōn:` → `Sīōn;`
    **Apply:** `Mic.4.13` la: `ferreum,` → `ferreum`

34. **5:5** (punct) 2.2 colon → ;; 2.4 no comma before et joining the objects
    **Apply:** `Mic.5.5` la: `terram:` → `terram;`
    **Apply:** `Mic.5.5` la: `pāstōrēs,` → `pāstōrēs`

35. **5:13** (punct) 2.2 verse-final colon → ; (5:14 goes on lowercase)
    **Apply:** `Mic.5.13` la: `tuārum:` → `tuārum;`

36. **5:14** (punct) 2.4 no comma after et before the nested relative
    **Apply:** `Mic.5.14` la: `et,` → `et`

37. **6:2** (punct) ; before nam; 2.4 no commas round et joining the two cum phrases of one verb
    **Apply:** `Mic.6.2` la: `fundāmenta:` → `fundāmenta;`
    **Apply:** `Mic.6.2` la: `populō,` → `populō`
    **Apply:** `Mic.6.2` la: `Isrāēlītīs,` → `Isrāēlītīs`

38. **6:3** (punct) 2.5 capital after ? (a new sentence; aut is the alternative, stays); 2.2 verse-final colon → , (6:4's quī is a relative on mihi)
    **Apply:** `Mic.6.3` la: `respondē mihi:` → `Respondē mihi,`

39. **6:5** (punct) 2.4 quæsō a parenthesis; detached apposition Beōris fīlius marked off
    **Apply:** `Mic.6.5` la: `recordāre` → `recordāre,`
    **Apply:** `Mic.6.5` la: `Balaamus` → `Balaamus,`

40. **6:6** (punct) 2.5 capital after ? (a new question)
    **Apply:** `Mic.6.6` la: `interpellem eum` → `Interpellem eum`

41. **6:11** (punct) 2.4 no comma before et joining the cum phrases of erō
    **Apply:** `Mic.6.11` la: `trutinā,` → `trutinā`

42. **6:14** (punct) 2.2 colon → ;
    **Apply:** `Mic.6.14` la: `ēdet:` → `ēdet;`

43. **6:15** (punct) 2.2 colons → ; (6:16 goes on lowercase)
    **Apply:** `Mic.6.15` la: `metēs:` → `metēs;`
    **Apply:** `Mic.6.15` la: `oleō:` → `oleō;`
    **Apply:** `Mic.6.15` la: `vīnum:` → `vīnum;`

44. **7:1** (punct) 2.1 ! after the exclamation heu mē, capital (the explanatory colon before nōn est kept)
    **Apply:** `Mic.7.1` la: `mē:` → `mē!`
    **Apply:** `Mic.7.1` la: `accidit` → `Accidit`

45. **7:2** (punct) 2.2 colon → ;
    **Apply:** `Mic.7.2` la: `probitās:` → `probitās;`

46. **7:3** (punct) 2.2 second colon → ; (the first, before the examples, kept)
    **Apply:** `Mic.7.3` la: `nummārius:` → `nummārius;`

47. **7:5** (punct) 2.2 colons → ;; ; before 7:6's nam
    **Apply:** `Mic.7.5` la: `familiāribus:` → `familiāribus;`
    **Apply:** `Mic.7.5` la: `ducibus:` → `ducibus;`
    **Apply:** `Mic.7.5` la: `custōdī:` → `custōdī;`

48. **7:6** (punct) 2.2 colons → ;
    **Apply:** `Mic.7.6` la: `dēspicātur:` → `dēspicātur;`
    **Apply:** `Mic.7.6` la: `īnsurgit:` → `īnsurgit;`

49. **7:7** (punct) 2.2 colon → ;
    **Apply:** `Mic.7.7` la: `salūtis:` → `salūtis;`

50. **7:8** (punct) 2.2 second colon → ; (the first gives the reason, kept)
    **Apply:** `Mic.7.8` la: `resurgam:` → `resurgam;`

51. **7:10** (punct) 2.2 colon → ;
    **Apply:** `Mic.7.10` la: `oculīs:` → `oculīs;`

52. **7:16** (punct) 2.2 colon → ;; 2.4 no comma after et before the ablative absolute
    **Apply:** `Mic.7.16` la: `potentiæ:` → `potentiæ;`
    **Apply:** `Mic.7.16` la: `et,` → `et`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 3: 2:2 a comma after *quī* and *!* closing the *heu* of 2:1; 6:7 one ? for the run of questions; 7:18 the ? at the end of the *quī* relative, then *Neque*.

Words checked and kept: 3:11 *reprehendunt*, 6:15 *oleum calcābis* (as printed). 1738's footnote at 6:16 stays out of the edited text (phase 2: no notes in Micah).

53. **2:2** (punct) 2.4 no comma before et inside cum suīs domibus et patrimōniīs (high); edge: comma after quī opening the nested relative (quōs agrōs, quās … domōs); ! closing the heu-exclamation begun at 2:1 (as Amos 5:18, 6:1)
    **Apply:** `Mic.2.2` la: `quī` → `quī,`
    **Apply:** `Mic.2.2` la: `domibus,` → `domibus`
    **Apply:** `Mic.2.2` la: `opprimunt.` → `opprimunt!`

54. **6:7** (form,punct) form (high): enclitic ne joined, Dēlectābiturne, Demne (brief; as 1 Sam 25:10 Isne); 2.5 capital after ? at Demne (aut an alternative, stays); edge: victimam? meī → victimam, meī (the last line is apposition to prīmōgenitum, one question, one ?)
    **Apply:** `Mic.6.7` la: `Dēlectābitur ne` → `Dēlectābiturne`
    **Apply:** `Mic.6.7` la: `dem ne` → `Demne`
    **Apply:** `Mic.6.7` la: `victimam?` → `victimam,`

55. **7:18** (punct) edge: the relative quī … condōnās belongs to the question (no sentence can begin at quī): ? moved to its end, colon → ? and capital Neque
    **Apply:** `Mic.7.18` la: `est?` → `est,`
    **Apply:** `Mic.7.18` la: `hērēditātis:` → `hērēditātis?`
    **Apply:** `Mic.7.18` la: `neque` → `Neque`
