# 2Esd: the final audit's changes

Built by `python -m pipeline audit 2Esd --proposals` from the readers' verses (`data/review/audit/2Esd/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **5:1** (form) S: regiō (region, short e; Gaffiot regiō), not rēgiō (ablative of rēgius); as 13:31, 14:31 were fixed in phase 2
    **Apply:** `2Esd.5.1` la: `rēgiō,` → `regiō,`

2. **5:11** (form) S: regiō (region, short e), not rēgiō
    **Apply:** `2Esd.5.11` la: `rēgiō` → `regiō`

3. **8:6** (form) S: undenam one word, as the settled Gen, Judg, 1–2 Sam, 2 Kgs, Isa (printed vnde nam, word division not kept in the edited text)
    **Apply:** `2Esd.8.6` la: `unde nam` → `undenam`

4. **14:31** (form) slip: long s read as f; 1738 forte in the read lines (leaf 1091, col 1, line 70; page not re-read); 1573 prints ſorte (canvas 658, image seen: no crossbar, against the f of fo-ret on the same line), the old Latin in sortem; given by lot
    **Apply:** `2Esd.14.31` la: `forte` → `sorte`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

5. **5:21** (punct) 2.4 ablative absolute marked off (as 3:23 Deinde, præteritō …)
    **Apply:** `2Esd.5.21` la: `Deinde` → `Deinde,`

6. **5:40** (punct) 2.4 no comma before aut joining two objects of one verb
    **Apply:** `2Esd.5.40` la: `meum,` → `meum`

7. **5:41** (punct) 2.4 no comma before aut joining two short phrases (aut … aut)
    **Apply:** `2Esd.5.41` la: `nōbīs,` → `nōbīs`

8. **6:17** (punct) 2.4 comma before the quālis clause
    **Apply:** `2Esd.6.17` la: `sonō` → `sonō,`

9. **6:54** (punct) 2.4 ruling 4B: no comma in a short tum … tum pair
    **Apply:** `2Esd.6.54` la: `omnēs,` → `omnēs`

10. **7:13** (punct) 2.4 no comma before et ending a series A, B et C
    **Apply:** `2Esd.7.13` la: `tūtī,` → `tūtī`

11. **8:9** (punct) 2.4 no comma between subject (servātus uterus) and verb
    **Apply:** `2Esd.8.9` la: `uterus,` → `uterus`

12. **9:39** (punct) 2.4 participle phrase conversus ad eam marked off
    **Apply:** `2Esd.9.39` la: `eam` → `eam,`

13. **12:23** (punct) 2.5 no capital after the colon of 12:22 (an explanation, not speech; as 13:26 and Gen 40:12 hæc est ejus interpretātiō: tria)
    **Apply:** `2Esd.12.23` la: `Sub` → `sub`

14. **12:30** (punct) 2.5 no capital after the colon of 12:29 (explanation; as 13:26)
    **Apply:** `2Esd.12.30` la: `Hī` → `hī`

15. **13:23** (punct) 2.5 no capital after the colon of 13:22 (explanation; as 13:26)
    **Apply:** `2Esd.13.23` la: `Quī` → `quī`

16. **13:29** (punct) 2.5 no capital after the colon of 13:28 (explanation; as 13:26)
    **Apply:** `2Esd.13.29` la: `Erit` → `erit`

17. **15:30** (punct) 2.4 participle phrase īrā furentēs ēgressīque marked off on both sides (no comma between subject and verb)
    **Apply:** `2Esd.15.30` la: `Carmonii` → `Carmonii,`

18. **15:35** (punct) 2.4 participle phrase inter sēsē collīsæ marked off on both sides (no comma between subject and verb)
    **Apply:** `2Esd.15.35` la: `nūbēs` → `nūbēs,`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

19. **5:33** (para) inline \p: the file has ”\p with no space or line break before the marker; set as the other inline paragraphs
    **Apply:** `2Esd.5.33` la: `domine.”\p` → `domine.” \p`

20. **5:35** (para) inline \p: the file has ”\p with no space or line break before the marker
    **Apply:** `2Esd.5.35` la: `potes.”\p` → `potes.” \p`

21. **7:3** (para) inline \p: the file has .\p with no space or line break before the marker
    **Apply:** `2Esd.7.3` la: `inquam.\p` → `inquam. \p`

22. **7:10** (para) inline \p: the file has ”\p with no space or line break before the marker
    **Apply:** `2Esd.7.10` la: `“Domine.”\p` → `“Domine.” \p`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all nineteen. Paragraphs at 1:24, 2:8, 2:20, 2:25, 9:7, 9:23, 11:18, 12:17, 12:29, 13:8, 13:12 and 13:33, where the speech or the vision turns and the NRSVue breaks; 2:13–14 and 2:28–29 new sentences (plural *Vigilāte*, singular *testāre*; a colon that leads into nothing); 4:36 ; before *nam*; 5:53 no comma before the accusative and infinitive; 11:29 none after *quod* before the ablative absolute (5A).

Words checked: 14:31 *sorte* for *forte* (1573 canvas 658, image seen: ſorte; 1738's page not re-read, so `text/orig/` keeps the read lines' *forte* until it is); 9:7 *quā crēdideritis* kept (1573 the same, hOCR). Kept for Nathan's later reading: 1:40 *Aggæī* (Castellio's spelling, decided in phase 2) beside the settled *Haggæī*; *Domine* capitalized at 7:10 and 7:62 where the angel is addressed, *domine* elsewhere. All eight notes checked and kept.

23. **1:24** (para) 2.7 \p at the turn to the rejection (Quid tibi faciam, Jācōbida?), as the NRSVue breaks (its new section); edge
    **Apply:** `2Esd.1.24` la: `\v 24` → `\p \v 24`

24. **2:8** (para) 2.7 \p at the new address Hei tibi, Assyrie, as the NRSVue; edge
    **Apply:** `2Esd.2.8` la: `\v 8` → `\p \v 8`

25. **2:13** (punct) 2.1 Vigilāte (plural) ends a sentence; 2:14 testāre (singular) begins another, as the NRSVue (its !); edge
    **Apply:** `2Esd.2.13` la: `Vigilāte,` → `Vigilāte.`

26. **2:14** (punct) 2.5 capital: new sentence after 2:13 Vigilāte. (with 2:13); edge
    **Apply:** `2Esd.2.14` la: `testāre` → `Testāre`

27. **2:20** (para) 2.7 \p at the works of mercy (Viduam absolve), as the NRSVue; the paragraph 2:15–32 runs to about 270 words; edge
    **Apply:** `2Esd.2.20` la: `\v 20` → `\p \v 20`

28. **2:25** (para) 2.7 \p at the new address Nūtrīx bona, as the NRSVue; length; edge
    **Apply:** `2Esd.2.25` la: `\v 25` → `\p \v 25`

29. **2:28** (punct) 2.2 the colon after inquit Dominus leads into no speech; 2:29 a new sentence (the NRSVue ends 2:28 with a full stop); edge (could be read as an explanation)
    **Apply:** `2Esd.2.28` la: `Dominus:` → `Dominus.`

30. **2:29** (punct) 2.5 capital after 2:28 full stop (with 2:28); edge
    **Apply:** `2Esd.2.29` la: `manūs` → `Manūs`

31. **4:36** (punct) 2.2 ; before nam (4:37); the Cum clause is an elliptical answer (the NRSVue a comma); edge
    **Apply:** `2Esd.4.36` la: `vōbīs:` → `vōbīs;`

32. **5:53** (punct) 2.4 no comma before the accusative and infinitive (et vōs … esse = that you too are); edge (et could be read as joining tū)
    **Apply:** `2Esd.5.53` la: `quoque,` → `quoque`

33. **9:7** (para) 2.7 \p where the angel turns from the signs to those who escape, as the NRSVue; speech reopens “ (9:6 left open); edge
    **Apply:** `2Esd.9.7` la: `\v 7 Quisquis` → `\p \v 7 “Quisquis`

34. **9:23** (para) 2.7 \p at the instruction (Tū vērō sī porrō septem aliōs diēs), as the NRSVue; speech reopens “ (9:22 left open); edge
    **Apply:** `2Esd.9.23` la: `\v 23 Tū` → `\p \v 23 “Tū`

35. **11:18** (para) 2.7 \p where the narrative resumes after the voice's speech with the third wing, as the NRSVue; edge
    **Apply:** `2Esd.11.18` la: `\v 18` → `\p \v 18`

36. **11:29** (punct) 2.4 no comma after the conjunction quod before the ablative absolute (5A); edge: quod here may be read as a connecting relative
    **Apply:** `2Esd.11.29` la: `quod,` → `quod`

37. **12:17** (para) 2.7 \p at the next item explained (the voice from the body), as the NRSVue; speech reopens “ (12:16 left open); edge
    **Apply:** `2Esd.12.17` la: `\v 17 Quam` → `\p \v 17 “Quam`

38. **12:29** (para) 2.7 \p at the next item explained (the two underwings), as the NRSVue; speech reopens “ (12:28 left open); edge
    **Apply:** `2Esd.12.29` la: `\v 29 Quod` → `\p \v 29 “Quod`

39. **13:8** (para) 2.7 inline \p at Posteā vīdī (the multitude's attack), after 13:7–8's sentence closes, as the NRSVue's 13:8; edge
    **Apply:** `2Esd.13.8` la: `potuī.` → `potuī. \p`

40. **13:12** (para) 2.7 \p at the man's descent and the peaceable multitude, as the NRSVue; edge
    **Apply:** `2Esd.13.12` la: `\v 12` → `\p \v 12`

41. **13:33** (para) 2.7 \p at the nations' gathering, as the NRSVue; speech reopens “ (13:32 left open); edge
    **Apply:** `2Esd.13.33` la: `\v 33 Cujus` → `\p \v 33 “Cujus`
