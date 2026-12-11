# 2Tim: the final audit's changes

Built by `python -m pipeline audit 2Tim --proposals` from the readers' verses (`data/review/audit/2Tim/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **4:7** (form,punct) absoluī → absolvī (u for v, as servāvī); colons → , in the asyndetic list; verse-final → . (4:8 Quod superest begins a sentence)
    **Apply:** `2Tim.4.7` la: `certāvī:` → `certāvī,`
    **Apply:** `2Tim.4.7` la: `absoluī:` → `absolvī,`
    **Apply:** `2Tim.4.7` la: `servāvī:` → `servāvī.`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:2** (punct) no comma before et joining words that share a verb
    **Apply:** `2Tim.1.2` la: `Patre,` → `Patre`

3. **1:7** (punct) no comma before et/ac joining genitives that share a verb
    **Apply:** `2Tim.1.7` la: `fortitūdinis,` → `fortitūdinis`
    **Apply:** `2Tim.1.7` la: `cāritātis,` → `cāritātis`

4. **1:8** (punct) colon → ; before sed (contrast, no speech or explanation)
    **Apply:** `2Tim.1.8` la: `vīnctī:` → `vīnctī;`

5. **1:12** (punct) colon → ; before sed; colon → , closing the indirect question; no comma before acc. + inf.
    **Apply:** `2Tim.1.12` la: `patior:` → `patior;`
    **Apply:** `2Tim.1.12` la: `crēdiderim:` → `crēdiderim,`
    **Apply:** `2Tim.1.12` la: `habeō,` → `habeō`

6. **1:16** (punct) colon → ; before nam
    **Apply:** `2Tim.1.16` la: `familiæ:` → `familiæ;`

7. **1:17** (punct) postquam clause marked off both sides
    **Apply:** `2Tim.1.17` la: `ut` → `ut,`

8. **2:1** (punct) verse-final colon → . (2:2 begins a sentence, Et quæ)
    **Apply:** `2Tim.2.1` la: `positō:` → `positō.`

9. **2:7** (punct) colon → ; between main clauses
    **Apply:** `2Tim.2.7` la: `dīcō:` → `dīcō;`

10. **2:9** (punct) colon → ; before vērum (contrast)
    **Apply:** `2Tim.2.9` la: `facinorōsus:` → `facinorōsus;`

11. **2:12** (punct) verse-final colon → . (2:13 begins Sī, as 2:11 → 2:12)
    **Apply:** `2Tim.2.12` la: `nōs:` → `nōs.`

12. **2:14** (punct) participle phrase marked off; no comma before the infinitive nōn esse pugnandum
    **Apply:** `2Tim.2.14` la: `commemorātō` → `commemorātō,`
    **Apply:** `2Tim.2.14` la: `cōnspectū,` → `cōnspectū`

13. **2:16** (punct) colon → ; before nam
    **Apply:** `2Tim.2.16` la: `ēvītātō:` → `ēvītātō;`

14. **2:17** (punct) colon → , before the relative clause
    **Apply:** `2Tim.2.17` la: `corrōdet:` → `corrōdet,`

15. **2:18** (punct) no comma before acc. + inf.
    **Apply:** `2Tim.2.18` la: `dīcentēs,` → `dīcentēs`

16. **2:19** (punct) comma before the indirect question quī sint; colon after the quotation → ; (consequence)
    **Apply:** `2Tim.2.19` la: `Dominus` → `Dominus,`
    **Apply:** `2Tim.2.19` la: `suī”\qt*:` → `suī”\qt*;`

17. **2:22** (punct) colon → ; (contrast fuge / persequere)
    **Apply:** `2Tim.2.22` la: `fuge:` → `fuge;`

18. **2:24** (punct) Cum → cum: causal clause depending on dēclīnā (2:23); the period ends at 2:26 with no main clause of its own
    **Apply:** `2Tim.2.24` la: `Cum` → `cum`

19. **3:6** (punct) participle phrases marked off both sides; no comma before et joining the two participles
    **Apply:** `2Tim.3.6` la: `quæ` → `quæ,`
    **Apply:** `2Tim.3.6` la: `coopertæ,` → `coopertæ`

20. **3:9** (punct) colon → ; before nam
    **Apply:** `2Tim.3.9` la: `longius:` → `longius;`

21. **3:12** (punct) verse-final colon → , : 3:13's cum clause depends on īnfestābuntur
    **Apply:** `2Tim.3.12` la: `īnfestābuntur:` → `īnfestābuntur,`

22. **3:13** (punct) Cum → cum: subordinate (cum + indicative, "while meanwhile") to 3:12
    **Apply:** `2Tim.3.13` la: `Cum` → `cum`

23. **3:16** (punct) no comma before et joining predicates that share est
    **Apply:** `2Tim.3.16` la: `est,` → `est`

24. **4:2** (punct) colon → ; between groups with commas of their own; no comma before ac joining words
    **Apply:** `2Tim.4.2` la: `importūnē:` → `importūnē;`
    **Apply:** `2Tim.4.2` la: `clēmentiā,` → `clēmentiā`

25. **4:4** (punct) no comma before et joining the two participles of the ablative absolute
    **Apply:** `2Tim.4.4` la: `prūrientibus,` → `prūrientibus`

26. **4:5** (punct) colons → , in an asyndetic list of commands
    **Apply:** `2Tim.4.5` la: `sōbrius:` → `sōbrius,`
    **Apply:** `2Tim.4.5` la: `patere:` → `patere,`
    **Apply:** `2Tim.4.5` la: `fungere:` → `fungere,`

27. **4:8** (punct) colon → ;
    **Apply:** `2Tim.4.8` la: `jūdex:` → `jūdex;`

28. **4:10** (punct) colons → ; between the gapped clauses; verse-final colon → . (4:11 begins a sentence)
    **Apply:** `2Tim.4.10` la: `est:` → `est;`
    **Apply:** `2Tim.4.10` la: `Galatiam:` → `Galatiam;`
    **Apply:** `2Tim.4.10` la: `Dalmatiam:` → `Dalmatiam.`

29. **4:11** (punct) colon → ; before est enim
    **Apply:** `2Tim.4.11` la: `addūcitō:` → `addūcitō;`

30. **4:13** (punct) relative clause marked off both sides; no comma before et joining objects of adfertō
    **Apply:** `2Tim.4.13` la: `Pænulam` → `Pænulam,`
    **Apply:** `2Tim.4.13` la: `adfertō,` → `adfertō`

31. **4:14** (punct) colon → ;
    **Apply:** `2Tim.4.14` la: `adfēcit:` → `adfēcit;`

32. **4:15** (punct) colon → ; before nam
    **Apply:** `2Tim.4.15` la: `cavētō:` → `cavētō;`

33. **4:16** (punct) colon → ;
    **Apply:** `2Tim.4.16` la: `dēseruērunt:` → `dēseruērunt;`

34. **4:17** (punct) colon → ;
    **Apply:** `2Tim.4.17` la: `omnēs:` → `omnēs;`

35. **4:19** (punct) no comma in an et … et list
    **Apply:** `2Tim.4.19` la: `Prīscam,` → `Prīscam`
    **Apply:** `2Tim.4.19` la: `Aquilam,` → `Aquilam`

36. **4:21** (punct) no comma in an et … et list
    **Apply:** `2Tim.4.21` la: `Eubūlus,` → `Eubūlus`
    **Apply:** `2Tim.4.21` la: `Pudēns,` → `Pudēns`
    **Apply:** `2Tim.4.21` la: `Linus,` → `Linus`

## Edge cases, for Nathan

**Decision:** 

37. **1:5** (punct) paren flag: brackets → commas (parenthesis marked off by commas); no comma before et joining Loide/mātre
    **Apply:** `2Tim.1.5` la: `Loide,` → `Loide`
    **Apply:** `2Tim.1.5` la: `et (quōmodo` → `et, quōmodo`
    **Apply:** `2Tim.1.5` la: `persuāsī)` → `persuāsī,`

38. **1:15** (punct) paren flag: brackets → commas (as 1:5)
    **Apply:** `2Tim.1.15` la: `mē (hoc` → `mē, hoc`
    **Apply:** `2Tim.1.15` la: `nōstī)` → `nōstī,`

39. **2:23** (punct) paren flag: brackets → commas (edge); verse-final colon → , since the cum clause of 2:24 depends on dēclīnā (high)
    **Apply:** `2Tim.2.23` la: `quæ (ut scīs)` → `quæ, ut scīs,`
    **Apply:** `2Tim.2.23` la: `gignant:` → `gignant,`

40. **3:1** (punct) no comma before acc. + inf.: colon, the explanation illud leads up to (edge: colon vs nothing); verse-final colon → . (3:2 Erunt enim begins a sentence)
    **Apply:** `2Tim.3.1` la: `scītō,` → `scītō:`
    **Apply:** `2Tim.3.1` la: `tempora:` → `tempora.`

41. **3:4** (note,punct) brackets off cæcī: neither SBLGNT nor TR has a word for it (Castellio's double rendering of τετυφωμένοι, puffed up / blinded), so decision 52 does not apply
    **Apply:** `2Tim.3.4` la: `[cæcī]` → `cæcī`

42. **3:8** (punct) colon → , before a detached apposition (no speech, list or explanation)
    **Apply:** `2Tim.3.8` la: `resistunt:` → `resistunt,`

43. **3:11** (punct) colons → , before the relative clauses quālia, quālēs; → . before the relative connective Ex quibus (edge: . or ;)
    **Apply:** `2Tim.3.11` la: `adversās:` → `adversās,`
    **Apply:** `2Tim.3.11` la: `Lystrīs:` → `Lystrīs,`
    **Apply:** `2Tim.3.11` la: `sustinuī: ex` → `sustinuī. Ex`

44. **4:1** (punct) no comma before et joining genitives (high); verse-final comma → : before the charge's imperatives in 4:2 (edge)
    **Apply:** `2Tim.4.1` la: `cōnspectū,` → `cōnspectū`
    **Apply:** `2Tim.4.1` la: `est,` → `est:`

45. **4:18** (punct) colon before Āmēn → . (edge: follow the convention of the other letters)
    **Apply:** `2Tim.4.18` la: `sæcula:` → `sæcula.`

46. **4:22** (para) break before the closing benediction (new section of the letter; NRSVue breaks at 22)
    **Apply:** `2Tim.4.22` la: `\v 22` → `\p \v 22`
