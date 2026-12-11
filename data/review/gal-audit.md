# Gal: the final audit's changes

Built by `python -m pipeline audit Gal --proposals` from the readers' verses (`data/review/audit/Gal/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **4:26** (note) TR-only πάντων bracketed (decision 52); SBLGNT and NRSVue lack it
    **Apply:** `Gal.4.26` la: `omnium` → `[omnium]`
    **Decision:** superseded by data/review/nt-audit-brackets.md (Nathan's ruling 2C, 2026-12-11)

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:3** (punct) no comma before et joining words that share a verb
    **Apply:** `Gal.1.3` la: `Patre,` → `Patre`

3. **1:4** (punct) no comma before -que joining words (Deī Patrisque, one person)
    **Apply:** `Gal.1.4` la: `Deī,` → `Deī`

4. **1:5** (punct) Āmēn its own sentence, as Greek ἀμήν after the doxology
    **Apply:** `Gal.1.5` la: `perennitātem,` → `perennitātem.`

5. **1:6** (punct) no comma before acc.+inf.; verse-final colon → . (v7 Quamquam begins a sentence)
    **Apply:** `Gal.1.6` la: `Mīror,` → `Mīror`
    **Apply:** `Gal.1.6` la: `euangelium:` → `euangelium.`

6. **1:8** (punct) no comma before aut joining subjects of one verb, none between subject and verb
    **Apply:** `Gal.1.8` la: `nōs,` → `nōs`
    **Apply:** `Gal.1.8` la: `angelus,` → `angelus`

7. **1:10** (punct) no comma before an; capital after ? (num opens a new question)
    **Apply:** `Gal.1.10` la: `persuādeō,` → `persuādeō`
    **Apply:** `Gal.1.10` la: `num` → `Num`

8. **1:17** (punct) colon before sed (contrast) → ;
    **Apply:** `Gal.1.17` la: `mē:` → `mē;`

9. **1:20** (punct) no comma before acc.+inf.
    **Apply:** `Gal.1.20` la: `Deum,` → `Deum`

10. **1:23** (punct) no comma before acc.+inf.
    **Apply:** `Gal.1.23` la: `audierant,` → `audierant`

11. **2:7** (punct) no comma before acc.+inf.
    **Apply:** `Gal.2.7` la: `videntēs,` → `videntēs`

12. **2:9** (punct) no comma before et joining subjects of one verb
    **Apply:** `Gal.2.9` la: `Cēphās,` → `Cēphās`

13. **2:10** (punct) colon before the relative id quod → comma
    **Apply:** `Gal.2.10` la: `essēmus:` → `essēmus,`

14. **2:14** (punct) no comma before acc.+inf.
    **Apply:** `Gal.2.14` la: `vidērem,` → `vidērem`

15. **2:16** (punct) no comma before acc.+inf.; colon before quoniam (dependent clause) → comma
    **Apply:** `Gal.2.16` la: `scientēs,` → `scientēs`
    **Apply:** `Gal.2.16` la: `operibus:` → `operibus,`

16. **2:17** (punct) capital after ? (μὴ γένοιτο a new sentence)
    **Apply:** `Gal.2.17` la: `id` → `Id`

17. **2:19** (punct) verse-final colon → . (v20 Crucī begins a sentence)
    **Apply:** `Gal.2.19` la: `vīverem:` → `vīverem.`

18. **3:4** (punct) capital after ?
    **Apply:** `Gal.3.4` la: `sī tamen` → `Sī tamen`

19. **3:5** (punct) no comma before an
    **Apply:** `Gal.3.5` la: `fēcit, an` → `fēcit an`

20. **3:8** (punct) no comma before acc.+inf. (twice)
    **Apply:** `Gal.3.8` la: `litteræ,` → `litteræ`
    **Apply:** `Gal.3.8` la: `Abrāhāmō,` → `Abrāhāmō`

21. **3:9** (punct) no comma between subject and verb
    **Apply:** `Gal.3.9` la: `iī,` → `iī`

22. **3:10** (punct) no comma before acc.+inf.
    **Apply:** `Gal.3.10` la: `enim,` → `enim`

23. **3:16** (punct) no comma before et joining words that share a verb
    **Apply:** `Gal.3.16` la: `illa,` → `illa`

24. **3:19** (punct) capital after ?; colon before participle phrases (no explanation) → comma
    **Apply:** `Gal.3.19` la: `dēlictōrum` → `Dēlictōrum`
    **Apply:** `Gal.3.19` la: `erat:` → `erat,`

25. **3:21** (punct) capital after ?
    **Apply:** `Gal.3.21` la: `nēquāquam.` → `Nēquāquam.`

26. **4:1** (punct) verse-final colon → . (4:2 begins a sentence, Sed)
    **Apply:** `Gal.4.1` la: `dominus:` → `dominus.`

27. **4:10** (punct) no comma in an et … et list sharing one verb
    **Apply:** `Gal.4.10` la: `observātis,` → `observātis`
    **Apply:** `Gal.4.10` la: `mēnsēs,` → `mēnsēs`
    **Apply:** `Gal.4.10` la: `tempora,` → `tempora`

28. **4:22** (punct) no comma before the accusative and infinitive; verse-final colon → . (4:23 begins Quōrum)
    **Apply:** `Gal.4.22` la: `enim,` → `enim`
    **Apply:** `Gal.4.22` la: `līberā:` → `līberā.`

29. **4:24** (punct) verse-final colon → . (4:25 begins Nam)
    **Apply:** `Gal.4.24` la: `Hagar:` → `Hagar.`

30. **4:27** (punct) vocative sterilis marked off; colon between parallel commands → ;; no comma before comparative quam
    **Apply:** `Gal.4.27` la: `“Lætāre` → `“Lætāre,`
    **Apply:** `Gal.4.27` la: `paris:\qt*` → `paris;\qt*`
    **Apply:** `Gal.4.27` la: `nātī,\qt*` → `nātī\qt*`

31. **4:29** (punct) ut … ita: colon → comma closing the ut clause
    **Apply:** `Gal.4.29` la: `īnfestābat:` → `īnfestābat,`

32. **4:30** (punct) no comma before -que joining two objects of one verb
    **Apply:** `Gal.4.30` la: `ancillam,` → `ancillam`

33. **5:7** (punct) statement and question are two sentences: comma → . and capital
    **Apply:** `Gal.5.7` la: `bene, quis` → `bene. Quis`

34. **5:12** (punct) ō exclaims: . → !
    **Apply:** `Gal.5.12` la: `inquiētant.` → `inquiētant!`

35. **5:17** (punct) relative clause quæ velītis marked off both sides
    **Apply:** `Gal.5.17` la: `nōn` → `nōn,`

36. **5:23** (punct) colon after the list's end is not before a list or explanation → ;
    **Apply:** `Gal.5.23` la: `continentia:` → `continentia;`

37. **6:4** (punct) two main clauses joined in sense (consequence): comma → ;
    **Apply:** `Gal.6.4` la: `opus,` → `opus;`

38. **6:10** (punct) no comma between the verb and its cum … tum complement
    **Apply:** `Gal.6.10` la: `benefaciāmus,` → `benefaciāmus`

39. **6:13** (punct) colon before sed is no explanation → ;
    **Apply:** `Gal.6.13` la: `pārent:` → `pārent;`

## Edge cases, for Nathan

**Decision:** accept 49 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

40. **1:11** (para) new section of the letter (the gospel not from man; NRSVue heading here)
    **Apply:** `Gal.1.11` la: `\v 11` → `\p \v 11`

41. **1:15** (punct) parentheses → commas round the relative clause
    **Apply:** `Gal.1.15` la: `Deō (quī` → `Deō, quī`
    **Apply:** `Gal.1.15` la: `vocāvit)` → `vocāvit,`

42. **2:18** (punct) relative clause quæ abolēvī marked off both sides
    **Apply:** `Gal.2.18` la: `sī` → `sī,`

43. **3:1** (punct) capital after ? (relative connective); alternative: one question, ? moved to the end as the Greek
    **Apply:** `Gal.3.1` la: `quibus` → `Quibus`

44. **3:2** (punct) no comma before an; indirect question (subjunctive after discere): ? → . (edge part)
    **Apply:** `Gal.3.2` la: `accēperītis,` → `accēperītis`
    **Apply:** `Gal.3.2` la: `fideī?` → `fideī.`

45. **3:12** (note) homō is TR's ἄνθρωπος, which SBLGNT lacks: bracket (decision 52)?
    **Apply:** `Gal.3.12` la: `homō` → `[homō]`

46. **3:13** (punct) v14's ut clause depends on adseruit: the Scripture citation set in parentheses so no sentence break divides them; no comma before acc.+inf.
    **Apply:** `Gal.3.13` la: `exsecrātiō. Scrīptum` → `exsecrātiō (scrīptum`
    **Apply:** `Gal.3.13` la: `enim,` → `enim`
    **Apply:** `Gal.3.13` la: `pendeat,` → `pendeat),`

47. **3:23** (para) the Latin turns (before faith came); NRSVue breaks here
    **Apply:** `Gal.3.23` la: `\v 23` → `\p \v 23`

48. **3:26** (para) enim continues 23–25; NRSVue has no break; moved to 23
    **Apply:** `Gal.3.26` la: `\p \v 26` → `\v 26`

49. **3:28** (punct) no comma in vel … vel (and by analogy neque … neque, edge part); colons between parallel clauses → ;
    **Apply:** `Gal.3.28` la: `Jūdæus,` → `Jūdæus`
    **Apply:** `Gal.3.28` la: `Græcus:` → `Græcus;`
    **Apply:** `Gal.3.28` la: `servus,` → `servus`
    **Apply:** `Gal.3.28` la: `līber:` → `līber;`
    **Apply:** `Gal.3.28` la: `mās,` → `mās`

50. **4:7** (punct) colon → ; (consequence, not explanation); edge: comma after the elliptic sī clause
    **Apply:** `Gal.4.7` la: `fīlius:` → `fīlius;`
    **Apply:** `Gal.4.7` la: `fīlius etiam` → `fīlius, etiam`

51. **4:12** (para) edge: the Latin turns from reproach to personal appeal; NRSVue breaks here
    **Apply:** `Gal.4.12` la: `\v 12` → `\p \v 12`

52. **4:19** (punct) edge: vocative + relative have no verb of their own; the colon → comma, the sentence goes on in 4:20
    **Apply:** `Gal.4.19` la: `Chrīstus:` → `Chrīstus,`

53. **4:20** (punct) edge: lower case after 4:19's comma; no comma before -que joining infinitives under one verb (high)
    **Apply:** `Gal.4.20` la: `Vellem` → `vellem`
    **Apply:** `Gal.4.20` la: `adesse,` → `adesse`

54. **5:16** (punct) edge: colon before the command that dīcō announces (as 4:1 Sīc autem dīcō:)
    **Apply:** `Gal.5.16` la: `autem,` → `autem:`

55. **5:21** (punct) no comma before et closing the list (high); edge: colon → . (the warning is not an explanation of the list) and the parenthesis set off by commas instead of ( )
    **Apply:** `Gal.5.21` la: `cōmessātiōnēs,` → `cōmessātiōnēs`
    **Apply:** `Gal.5.21` la: `similia: quæ` → `similia. Quæ`
    **Apply:** `Gal.5.21` la: `(hoc` → `hoc`
    **Apply:** `Gal.5.21` la: `prædīxī)` → `prædīxī,`

56. **5:22** (para) edge: At turns from the flesh's works to the Spirit's fruit; NRSVue breaks here
    **Apply:** `Gal.5.22` la: `\v 22` → `\p \v 22`

57. **6:6** (para) edge: new precept (support of teachers); NRSVue breaks here
    **Apply:** `Gal.6.6` la: `\v 6` → `\p \v 6`

58. **6:17** (para) edge: closing plea; NRSVue breaks here
    **Apply:** `Gal.6.17` la: `\v 17` → `\p \v 17`

59. **6:18** (para) edge: the closing blessing as its own paragraph; NRSVue breaks here
    **Apply:** `Gal.6.18` la: `\v 18` → `\p \v 18`
