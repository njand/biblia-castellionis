# Lam: the final audit's changes

Built by `python -m pipeline audit Lam --proposals` from the readers' verses (`data/review/audit/Lam/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:11** (slip,punct) S: grātia → grātiā (the postposition is an ablative); 2.4 participle phrase marked off; vocative Jōva marked off
    **Apply:** `Lam.1.11` la: `populus` → `populus,`
    **Apply:** `Lam.1.11` la: `grātia.` → `grātiā.`
    **Apply:** `Lam.1.11` la: `Aspice` → `Aspice,`

2. **2:4** (slip) S: adhibitaque → adhibitāque, the ablative absolute's participle (with suā … dextrā)
    **Apply:** `Lam.2.4` la: `adhibitaque` → `adhibitāque`

3. **3:1** (slip) S: virga → virgā, ablative of means (Hebrew בְּשֵׁבֶט, by the rod); the nominative makes no sense (1738 leaf 935 col 0 line 27 prints virga, unaccented)
    **Apply:** `Lam.3.1` la: `virga.` → `virgā.`

4. **4:16** (slip,punct) S: habitā → habita, nominative with ratiō (1738 leaf 937 col 0 line 11 habita); 2.2 colon → ;
    **Apply:** `Lam.4.16` la: `eōs:` → `eōs;`
    **Apply:** `Lam.4.16` la: `habitā` → `habita`

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

5. **3:7** (form) form: the hedge verb is sæpiō (decision 18)
    **Apply:** `Lam.3.7` la: `Circumsēpīvit` → `Circumsæpīvit`

6. **3:9** (form,punct) form: obsæpiō (decision 18); 2.2 colon leads nowhere → ;
    **Apply:** `Lam.3.9` la: `Obsēpīvit` → `Obsæpīvit`
    **Apply:** `Lam.3.9` la: `lapide:` → `lapide;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **1:1** (punct) 2.5 capital after ? (three questions, each its own verb)
    **Apply:** `Lam.1.1` la: `est viduæ` → `Est viduæ`
    **Apply:** `Lam.1.1` la: `domināta` → `Domināta`

8. **1:3** (punct) 2.4 no comma before -que joining two ablatives; none between subject Jūdæa and manet
    **Apply:** `Lam.1.3` la: `miseriā,` → `miseriā`
    **Apply:** `Lam.1.3` la: `Jūdæa,` → `Jūdæa`

9. **1:4** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.1.4` la: `ventitantibus:` → `ventitantibus;`

10. **1:5** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.1.5` la: `sunt:` → `sunt;`
    **Apply:** `Lam.1.5` la: `adflīgente:` → `adflīgente;`

11. **1:7** (punct) 2.4 no comma between subject adversāriī and dērīdent
    **Apply:** `Lam.1.7` la: `adversāriī,` → `adversāriī`

12. **1:8** (punct) 2.2 colons → ;; 2.4 relative clause quīcumque honōrābant marked off on both sides
    **Apply:** `Lam.1.8` la: `est:` → `est;`
    **Apply:** `Lam.1.8` la: `eam` → `eam,`
    **Apply:** `Lam.1.8` la: `videant:` → `videant;`

13. **1:9** (punct) 2.4 vocative Jōva marked off
    **Apply:** `Lam.1.9` la: `Respice Jōva` → `Respice, Jōva,`

14. **1:13** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.1.13` la: `ēgit:` → `ēgit;`

15. **1:14** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.1.14` la: `superscandunt:` → `superscandunt;`
    **Apply:** `Lam.1.14` la: `vīrēs:` → `vīrēs;`

16. **1:15** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.1.15` la: `juvenēs:` → `juvenēs;`

17. **1:16** (punct) 2.2/2.3 colon before the dependent quoniam clause → ,
    **Apply:** `Lam.1.16` la: `mānantibus:` → `mānantibus,`

18. **1:17** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.1.17` la: `cōnsōlante:` → `cōnsōlante;`

19. **1:18** (punct) 2.4 parenthetical quæsō marked off
    **Apply:** `Lam.1.18` la: `Audīte quæsō` → `Audīte, quæsō,`

20. **1:19** (punct) 2.2 colons → ; (contrast before at); 2.3 ; before the dependent cum clause → ,
    **Apply:** `Lam.1.19` la: `amīcōs:` → `amīcōs;`
    **Apply:** `Lam.1.19` la: `fefellērunt:` → `fefellērunt;`
    **Apply:** `Lam.1.19` la: `exspīrārunt;` → `exspīrārunt,`

21. **1:20** (punct) 2.4 vocative marked off; 2.2 colon leads nowhere → ;
    **Apply:** `Lam.1.20` la: `Aspice` → `Aspice,`
    **Apply:** `Lam.1.20` la: `contumāx:` → `contumāx;`

22. **2:2** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.2.2` la: `statiōnēs:` → `statiōnēs;`

23. **2:5** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.2.5` la: `Dominus:` → `Dominus;`
    **Apply:** `Lam.2.5` la: `Isrāēlītam:` → `Isrāēlītam;`

24. **2:8** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.2.8` la: `Sīōnis:` → `Sīōnis;`

25. **2:9** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.2.9` la: `portæ:` → `portæ;`
    **Apply:** `Lam.2.9` la: `claustra:` → `claustra;`

26. **2:10** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.2.10` la: `amictī:` → `amictī;`

27. **2:13** (punct) 2.5 capitals after ? (Cui, Cui, relative Cujus begins a new question); 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Lam.2.13` la: `\q2 cui tē` → `\q2 Cui tē`
    **Apply:** `Lam.2.13` la: `\q1 cui tē` → `\q1 Cui tē`
    **Apply:** `Lam.2.13` la: `cujus` → `Cujus`
    **Apply:** `Lam.2.13` la: `est,` → `est`

28. **2:17** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.2.17` la: `cōgitāverat:` → `cōgitāverat;`
    **Apply:** `Lam.2.17` la: `cūrāverat:` → `cūrāverat;`

29. **2:19** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.2.19` la: `vigiliīs:` → `vigiliīs;`
    **Apply:** `Lam.2.19` la: `cōnspectū:` → `cōnspectū;`

30. **2:20** (punct) 2.4 vocative marked off; 2.3 colon between two indirect questions dependent on cōnsīderā → ,
    **Apply:** `Lam.2.20` la: `Aspice` → `Aspice,`
    **Apply:** `Lam.2.20` la: `tractāveris:` → `tractāveris,`

31. **2:21** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.2.21` la: `senēsque:` → `senēsque;`

32. **2:22** (punct) 2.2 colon before the consequence adeō … → ;
    **Apply:** `Lam.2.22` la: `superesset:` → `superesset;`

33. **3:14** (punct) 2.2 colon before a verbless apposition → ,
    **Apply:** `Lam.3.14` la: `dērīsiōnī:` → `dērīsiōnī,`

34. **3:15** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.3.15` la: `amāritūdine:` → `amāritūdine;`

35. **3:20** (punct) 2.2 verse-final colon leads nowhere (3:21's hoc … revocō is a new clause, not an explanation) → ;
    **Apply:** `Lam.3.20` la: `meditor:` → `meditor;`

36. **3:22** (punct) 2.3 colon between two parallel accusatives and infinitives (both dependent) → ,
    **Apply:** `Lam.3.22` la: `cōnsūmptam:` → `cōnsūmptam,`

37. **3:23** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.3.23` la: `est:` → `est;`

38. **3:26** (punct) 2.4 no comma before the subject infinitive
    **Apply:** `Lam.3.26` la: `est,` → `est`

39. **3:27** (punct) 2.4 no comma before the subject infinitive
    **Apply:** `Lam.3.27` la: `hominī,` → `hominī`

40. **3:30** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.3.30` la: `malam:` → `malam;`

41. **3:34** (punct) 2.2 the sentence runs to 3:36 Dominus nescit (three infinitive objects), . → ,
    **Apply:** `Lam.3.34` la: `vīnctōs.` → `vīnctōs,`

42. **3:35** (punct) 2.5 lowercase: the second of nescit's infinitives, mid-sentence
    **Apply:** `Lam.3.35` la: `Invertere` → `invertere`

43. **3:43** (punct) 2.2 verse-final colon leads nowhere (3:44 repeats obvēlāstī) → ;
    **Apply:** `Lam.3.43` la: `interficiēns:` → `interficiēns;`

44. **3:49** (punct) 2.3 colon before the dependent dōnec clause of 3:50 → ,
    **Apply:** `Lam.3.49` la: `intermissiōne:` → `intermissiōne,`

45. **3:59** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.3.59` la: `injūria:` → `injūria;`

46. **4:1** (punct) 2.5 capitals after ? (three questions, the verb understood in each)
    **Apply:** `Lam.4.1` la: `mūtātum` → `Mūtātum`
    **Apply:** `Lam.4.1` la: `disjectī` → `Disjectī`

47. **4:3** (punct) 2.2 colon (contrast) → ;
    **Apply:** `Lam.4.3` la: `lactant:` → `lactant;`

48. **4:4** (punct) 2.2 colon → ;; 2.4 relative clause marked off (as 1:21 nōn est, quī)
    **Apply:** `Lam.4.4` la: `sitī:` → `sitī;`
    **Apply:** `Lam.4.4` la: `est` → `est,`

49. **4:5** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.4.5` la: `pereunt:` → `pereunt;`

50. **4:6** (punct) 2.4 no comma before comparative quam (no verb follows)
    **Apply:** `Lam.4.6` la: `culpa,` → `culpa`

51. **4:8** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.4.8` la: `vīcōs:` → `vīcōs;`

52. **4:9** (punct) 2.2 colon → ; (the second pair restates the first)
    **Apply:** `Lam.4.9` la: `sunt:` → `sunt;`

53. **4:11** (punct) 2.2 colon leads nowhere → ;. Word left: see r1.md (1738 Adsumsit, Hebrew כִּלָּה; Absumsit?)
    **Apply:** `Lam.4.11` la: `suam:` → `suam;`

54. **4:12** (punct) 2.4 no comma before aut joining two subjects of one verb, none before the accusative and infinitive
    **Apply:** `Lam.4.12` la: `rēgēs,` → `rēgēs`
    **Apply:** `Lam.4.12` la: `orbis,` → `orbis`

55. **4:13** (punct) 2.3 ; before 4:14's participle phrase (vagantēs, of the prophets and priests; no main verb) → ,
    **Apply:** `Lam.4.13` la: `sanguinem;` → `sanguinem,`

56. **4:17** (punct) 2.2 colon after the cum/dum clauses before their main clause (4:18 vēnātī sunt) → ,
    **Apply:** `Lam.4.17` la: `intuēmur:` → `intuēmur,`

57. **4:18** (punct) 2.2 colons → ;; 2.3 the closing ; stands before 4:19's main clause, after the dependent ubi clause → ,
    **Apply:** `Lam.4.18` la: `eāmus:` → `eāmus;`
    **Apply:** `Lam.4.18` la: `spatiō:` → `spatiō;`
    **Apply:** `Lam.4.18` la: `venit;` → `venit,`

58. **4:21** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.4.21` la: `dēgēns:` → `dēgēns;`

59. **4:22** (punct) 2.2 colons lead nowhere → ;
    **Apply:** `Lam.4.22` la: `Sīōn:` → `Sīōn;`
    **Apply:** `Lam.4.22` la: `relēgābit:` → `relēgābit;`

60. **5:4** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.4` la: `bibimus:` → `bibimus;`

61. **5:5** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.5` la: `cervīcēs:` → `cervīcēs;`

62. **5:6** (punct) 2.4 no comma before -que joining two datives of one verb
    **Apply:** `Lam.5.6` la: `damus,` → `damus`

63. **5:13** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.13` la: `rapiuntur:` → `rapiuntur;`

64. **5:14** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.14` la: `dēsunt:` → `dēsunt;`

65. **5:16** (punct) 2.2 colon → ;; 2.1 ! after the interjection hei nōbīs
    **Apply:** `Lam.5.16` la: `capitis:` → `capitis;`
    **Apply:** `Lam.5.16` la: `peccāvimus.` → `peccāvimus!`

66. **5:17** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.17` la: `animus:` → `animus;`

67. **5:19** (punct) 2.4 vocative Jōva marked off
    **Apply:** `Lam.5.19` la: `Tū` → `Tū,`

68. **5:21** (punct) 2.2 colon leads nowhere → ;
    **Apply:** `Lam.5.21` la: `reconciliābimur:` → `reconciliābimur;`

69. **5:22** (punct) 2.2 colon leads nowhere → ; (as 5:21); note unchanged
    **Apply:** `Lam.5.22` la: `reconciliābimur:` → `reconciliābimur;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-16.

Recommendation: accept all six. 2:1 keeps the verbless *immemor* line inside the second question; 2:16 starts a new sentence after *inquiunt*, the speech's first sentence being complete; 3:16–18 are one sentence, the *ita ut* result clause running on through *dīcamque*; 4:15 sets the speech tag *clāmābant illīs* outside the quotation, as the NRSVue does.

Words checked and kept: 4:11 *Adsūmpsit Jōva bīlem suam* (the reader asked whether 1738's *Adsumsit*, leaf 936 col 1 line 84, is a misprint for *Absumsit*): 1554 prints *Aſſumpſit Ioua bilem ſua* (MDZ bsb10196330 canvas 482, OCR), so the word is Castellio's. 2:18 *ō mūre* stays lowercase after its colon, with no quotation marks added (the NRSVue quotes nothing there).

70. **2:1** (punct) 2.5 capital Dējēcit (high); edge: the verbless immemor line belongs to the second question, so its ? moves to the verse's end (else capital Immemor as a fragment)
    **Apply:** `Lam.2.1` la: `dējēcit` → `Dējēcit`
    **Apply:** `Lam.2.1` la: `Isrāēlītārum?` → `Isrāēlītārum,`
    **Apply:** `Lam.2.1` la: `īrācundiā.` → `īrācundiā?`

71. **2:16** (punct) edge: new sentence after inquiunt (the speech's first sentence is complete); the colon after inquiunt cannot stand (comma or full stop)
    **Apply:** `Lam.2.16` la: `inquiunt:` → `inquiunt.`
    **Apply:** `Lam.2.16` la: `“nīmīrum` → `“Nīmīrum`

72. **3:16** (punct) 2.2 colon → ; (high); edge: the sentence runs on into the result clause ita ut of 3:17 (same stanza), so . → ,
    **Apply:** `Lam.3.16` la: `calculīs:` → `calculīs;`
    **Apply:** `Lam.3.16` la: `adobruit.` → `adobruit,`

73. **3:17** (punct) edge: a result clause cannot stand as a sentence; lowercase ita, joined to 3:16; and dīcamque (3:18) continues the same ut clause, so . → ,
    **Apply:** `Lam.3.17` la: `Ita` → `ita`
    **Apply:** `Lam.3.17` la: `nesciam.` → `nesciam,`

74. **3:18** (slip,punct) S (high): Dicamque → dīcamque, long ī of dīcō; 2.4 no comma before the accusative and infinitive (high); edge: lowercase, -que continues 3:17's ut clause (if 3:16–17 stay, read Dīcamque meum periisse rōbur)
    **Apply:** `Lam.3.18` la: `Dicamque,` → `dīcamque`

75. **4:15** (punct,quote) edge: brackets round the speech tag clāmābant illīs → commas, the quotation closed and reopened round it (as the NRSVue); vocative pollūtī marked off; colon after the speech before the consequence adeō → ;; no comma before the accusative and infinitive after negantēs
    **Apply:** `Lam.4.15` la: `“Facessite pollūtī, (clāmābant illīs,)` → `“Facessite, pollūtī,” clāmābant illīs,`
    **Apply:** `Lam.4.15` la: `facessite, facessite,` → `“facessite, facessite,`
    **Apply:** `Lam.4.15` la: `tangere”:` → `tangere”;`
    **Apply:** `Lam.4.15` la: `negantēs,` → `negantēs`
