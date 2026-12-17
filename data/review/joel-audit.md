# Joel: the final audit's changes

Built by `python -m pipeline audit Joel --proposals` from the readers' verses (`data/review/audit/Joel/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) 2.4 detached apposition marked off
    **Apply:** `Joel.1.1` la: `Jōēlem` → `Jōēlem,`

2. **1:2** (punct) 2.4 vocative marked off; ruling 4B no commas in short vel … vel list
    **Apply:** `Joel.1.2` la: `hoc` → `hoc,`
    **Apply:** `Joel.1.2` la: `fuerit,` → `fuerit`
    **Apply:** `Joel.1.2` la: `vestrīs,` → `vestrīs`

3. **1:4** (punct) 2.2 colons between parallel clauses → ;
    **Apply:** `Joel.1.4` la: `lōcusta:` → `lōcusta;`
    **Apply:** `Joel.1.4` la: `scarabēus:` → `scarabēus;`

4. **1:5** (punct) 2.4 vocatives marked off
    **Apply:** `Joel.1.5` la: `Expergīsciminī` → `Expergīsciminī,`
    **Apply:** `Joel.1.5` la: `ejulāte` → `ejulāte,`

5. **1:9** (punct) 2.2 colon → ;
    **Apply:** `Joel.1.9` la: `Jōvæ:` → `Jōvæ;`

6. **1:10** (punct) ; before quippe
    **Apply:** `Joel.1.10` la: `humus,` → `humus;`

7. **1:11** (punct) colon → ; before quippe
    **Apply:** `Joel.1.11` la: `hordeum:` → `hordeum;`

8. **1:13** (punct) 2.2 colon → ;; 2.4 vocative marked off
    **Apply:** `Joel.1.13` la: `sacerdōtēs:` → `sacerdōtēs;`
    **Apply:** `Joel.1.13` la: `ejulāte` → `ejulāte,`

9. **1:14** (punct) 2.2 colon → ;
    **Apply:** `Joel.1.14` la: `fēriās:` → `fēriās;`

10. **1:15** (punct) 2.1 ! after exclamatory Ō; capital
    **Apply:** `Joel.1.15` la: `diem:` → `diem!`
    **Apply:** `Joel.1.15` la: `propinquat` → `Propinquat`

11. **1:17** (punct) ; before quippe (as 1:11)
    **Apply:** `Joel.1.17` la: `horrea,` → `horrea;`

12. **1:18** (punct) 2.1 ! after Ō quam, capital; 2.2 colon → ;
    **Apply:** `Joel.1.18` la: `pecus:` → `pecus!`
    **Apply:** `Joel.1.18` la: `plōrant` → `Plōrant`
    **Apply:** `Joel.1.18` la: `pābulō:` → `pābulō;`

13. **1:19** (punct) 2.2 verse-final colon → ; (1:20 goes on lowercase)
    **Apply:** `Joel.1.19` la: `arborēs:` → `arborēs;`

14. **1:20** (punct) 2.2 colon inside the quod clause → ,
    **Apply:** `Joel.1.20` la: `alveī:` → `alveī,`

15. **2:1** (punct) 2.3 colon before dependent quoniam → ,
    **Apply:** `Joel.2.1` la: `incolæ:` → `incolæ,`

16. **2:3** (punct) 2.2 colons → ;
    **Apply:** `Joel.2.3` la: `terra:` → `terra;`
    **Apply:** `Joel.2.3` la: `sōlitūdō:` → `sōlitūdō;`

17. **2:5** (punct) 2.2 colon → ;
    **Apply:** `Joel.2.5` la: `saliunt:` → `saliunt;`

18. **2:10** (punct) 2.2 verse-final colon → ; (2:11 goes on lowercase)
    **Apply:** `Joel.2.10` la: `āmittunt:` → `āmittunt;`

19. **2:11** (punct) ; before nam ×3; no comma before et joining two predicates of est
    **Apply:** `Joel.2.11` la: `exercitum:` → `exercitum;`
    **Apply:** `Joel.2.11` la: `agmen:` → `agmen;`
    **Apply:** `Joel.2.11` la: `exsequuntur:` → `exsequuntur;`
    **Apply:** `Joel.2.11` la: `diēs,` → `diēs`

20. **2:13** (punct) ; before nam
    **Apply:** `Joel.2.13` la: `vestrum:` → `vestrum;`

21. **2:14** (punct) bare participle: no comma between it and its verb
    **Apply:** `Joel.2.14` la: `reconciliātus,` → `reconciliātus`

22. **2:16** (punct) 2.2 colon → ;; ruling 4B short et … et list
    **Apply:** `Joel.2.16` la: `subrumes:` → `subrumes;`
    **Apply:** `Joel.2.16` la: `penetrālī,` → `penetrālī`

23. **2:19** (punct) 2.4 ut clause marked off
    **Apply:** `Joel.2.19` la: `amplius` → `amplius,`

24. **2:21** (punct) ; before nam
    **Apply:** `Joel.2.21` la: `lætitiā:` → `lætitiā;`

25. **2:22** (punct) ; before nam; 2.2 colon → ;
    **Apply:** `Joel.2.22` la: `pecudēs:` → `pecudēs;`
    **Apply:** `Joel.2.22` la: `ferent:` → `ferent;`

26. **2:24** (punct) 2.2 verse-final colon → ; (2:25 reddamque)
    **Apply:** `Joel.2.24` la: `redundent:` → `redundent;`

27. **2:25** (punct) 2.2 verse-final colon → ;
    **Apply:** `Joel.2.25` la: `immīserō:` → `immīserō;`

28. **2:26** (punct) 2.2 verse-final colon → ;
    **Apply:** `Joel.2.26` la: `umquam:` → `umquam;`

29. **2:27** (punct) no comma before accusative and infinitive
    **Apply:** `Joel.2.27` la: `sciētisque,` → `sciētisque`

30. **2:28** (punct) 2.2 colons → ;
    **Apply:** `Joel.2.28` la: `spīritū:` → `spīritū;`
    **Apply:** `Joel.2.28` la: `vidēbunt:` → `vidēbunt;`

31. **2:30** (punct) 2.4 no comma before et in the list; verse-final colon → ;
    **Apply:** `Joel.2.30` la: `ignemque,` → `ignemque`
    **Apply:** `Joel.2.30` la: `exhālātiōnem:` → `exhālātiōnem;`

32. **2:31** (punct) 2.2 verse-final colon → ;
    **Apply:** `Joel.2.31` la: `terribilis:` → `terribilis;`

33. **2:32** (punct) no comma after ac before the nested clause; no commas round ac Hierosolymīs; relative marked off; colon → ;
    **Apply:** `Joel.2.32` la: `ac,` → `ac`
    **Apply:** `Joel.2.32` la: `monte,` → `monte`
    **Apply:** `Joel.2.32` la: `Hierosolymīs,` → `Hierosolymīs`
    **Apply:** `Joel.2.32` la: `erunt` → `erunt,`
    **Apply:** `Joel.2.32` la: `Jōva:` → `Jōva;`

34. **3:1** (punct) no comma before -que joining phrases
    **Apply:** `Joel.3.1` la: `diēbus,` → `diēbus`

35. **3:3** (punct) no comma after et before the ablative absolute
    **Apply:** `Joel.3.3` la: `et,` → `et`

36. **3:4** (punct) no comma before an
    **Apply:** `Joel.3.4` la: `refertis,` → `refertis`

37. **3:5** (punct) 2.2 colon inside the relative clause → , (3:6 vēnditis continues it)
    **Apply:** `Joel.3.5` la: `palātia:` → `palātia,`

38. **3:7** (punct) 2.2 verse-final colon → ;
    **Apply:** `Joel.3.7` la: `rependam:` → `rependam;`

39. **3:8** (punct) colon before quoniam → ,
    **Apply:** `Joel.3.8` la: `longinquam:` → `longinquam,`

40. **3:10** (punct) no comma before et sharing the verb; colon → ;
    **Apply:** `Joel.3.10` la: `ēnsēs,` → `ēnsēs`
    **Apply:** `Joel.3.10` la: `lanceās:` → `lanceās;`

41. **3:11** (punct) 2.4 vocative marked off
    **Apply:** `Joel.3.11` la: `convenīte` → `convenīte,`

42. **3:12** (punct) ; before nam
    **Apply:** `Joel.3.12` la: `Jōsāphātī:` → `Jōsāphātī;`

43. **3:13** (punct) ; before the enim-clause and nam; colon → ;
    **Apply:** `Joel.3.13` la: `falcem,` → `falcem;`
    **Apply:** `Joel.3.13` la: `messis:` → `messis;`
    **Apply:** `Joel.3.13` la: `dēscendite:` → `dēscendite;`

44. **3:14** (punct) ; before nam
    **Apply:** `Joel.3.14` la: `sevēritātis:` → `sevēritātis;`

45. **3:16** (punct) colon before cum clause → ,; verse-final colon → ;
    **Apply:** `Joel.3.16` la: `terra:` → `terra,`
    **Apply:** `Joel.3.16` la: `firmāmentum:` → `firmāmentum;`

46. **3:17** (punct) no comma before accusative and infinitive
    **Apply:** `Joel.3.17` la: `sciētisque,` → `sciētisque`

47. **3:20** (punct) 2.2 verse-final colon → ;
    **Apply:** `Joel.3.20` la: `sæculīs:` → `sæculīs;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 4: 1:12 *pūnica, palma etiam et mālus* read as two trees; 2:20 brackets to commas and a new sentence after the speech; 2:23 the note cut to Castellio's and the Vulgate's reading, without the clause on modern interpreters; 3:9 the colon before the proclamation.

Words checked and kept: 2:16 *subrumes* (1554 prints *ſubrumes*, canvas 534, OCR: Castellio's form); 1:13 *meī* and 3:13 *Immittite* (documented in joel-draft-fixes.md).

48. **1:12** (punct) 2.2 colon → ; (high); edge: pūnica (pomegranate, H רִמּוֹן) and palma (H תָּמָר) two trees, so comma after pūnica, none before et mālus (1738 1030/44 prints punica palma)
    **Apply:** `Joel.1.12` la: `fīcūs:` → `fīcūs;`
    **Apply:** `Joel.1.12` la: `pūnica` → `pūnica,`
    **Apply:** `Joel.1.12` la: `etiam,` → `etiam`

49. **2:20** (quote,punct) high: speech reopens “ after the stanza break (closes here once); no comma between ut-clause participle and verb. edge: brackets round the relative → commas (no comma before et sharing habet); edge: exhālet”: → exhālet.” and Tam (NRSVue a separate sentence of the prophet's)
    **Apply:** `Joel.2.20` la: `Septentriōnālem` → `“Septentriōnālem`
    **Apply:** `Joel.2.20` la: `(quī` → `quī`
    **Apply:** `Joel.2.20` la: `mare,` → `mare`
    **Apply:** `Joel.2.20` la: `habet,)` → `habet,`
    **Apply:** `Joel.2.20` la: `putrefactus,` → `putrefactus`
    **Apply:** `Joel.2.20` la: `exhālet”:` → `exhālet.”`
    **Apply:** `Joel.2.20` la: `tam magna` → `Tam magna`

50. **2:23** (punct,note) high: ; before enim-clause; no comma in et … et; verse-final colon → , (2:24 ita ut dependent). edge: note's modern opinion (interpretēs nostræ ætātis…) cut to the formula, the reader's brief forbidding modern opinions; Vulgate doctorem iustitiae checked
    **Apply:** `Joel.2.23` la: `vestrō:` → `vestrō;`
    **Apply:** `Joel.2.23` la: `מוֹרֶה): interpretēs nostræ ætātis pluviam intellegunt,` → `מוֹרֶה);`
    **Apply:** `Joel.2.23` la: `doctōrem,` → `doctōrem intellegit,`
    **Apply:** `Joel.2.23` la: `prīmōrem,` → `prīmōrem`
    **Apply:** `Joel.2.23` la: `prīmīs:` → `prīmīs,`

51. **3:9** (punct) high: colon → ;, no comma between verb and subject bellātōrēs. edge: colon after gentēs, hoc announcing the proclamation
    **Apply:** `Joel.3.9` la: `gentēs,` → `gentēs:`
    **Apply:** `Joel.3.9` la: `mīlitēs:` → `mīlitēs;`
    **Apply:** `Joel.3.9` la: `proficīscantur,` → `proficīscantur`
