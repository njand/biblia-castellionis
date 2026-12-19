# Jdt: the final audit's changes

Built by `python -m pipeline audit Jdt --proposals` from the readers' verses (`data/review/audit/Jdt/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (note) head note: ; before in textū (reader); count corrected: L. or G. marks stand in 128 verses of text/orig/JDT.usfm (L. alone in 103), 1:4 to 16:27
    **Apply:** `Jdt.1.1` la: `tribus` → `vīgintī octō`
    **Apply:** `Jdt.1.1` la: `omittuntur,` → `omittuntur;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **2:7** (punct) 2.4 no comma between object and its phrase; none after *nisi* before the nested relative (5A)
    **Apply:** `Jdt.2.7` la: `sē,` → `sē`
    **Apply:** `Jdt.2.7` la: `nisi,` → `nisi`

3. **4:8** (punct) 2.4 no comma after *et* before the phrase (5A)
    **Apply:** `Jdt.4.8` la: `et,` → `et`

4. **6:2** (punct) 2.4 no comma before -que joining two datives of one verb
    **Apply:** `Jdt.6.2` la: `Nabūchodonosōrī,` → `Nabūchodonosōrī`

5. **6:22** (punct) 2.4 no comma after *utque* before the nested *cum* clause (5A)
    **Apply:** `Jdt.6.22` la: `utque,` → `utque`

6. **7:1** (punct) ruling 4B: short tum … tum, no comma
    **Apply:** `Jdt.7.1` la: `suō,` → `suō`

7. **7:14** (punct) 2.4 no comma after *ac* before the nested clause (5A)
    **Apply:** `Jdt.7.14` la: `ac,` → `ac`

8. **7:24** (punct) 2.4 no comma before comparative *quam* (Præstat … quam)
    **Apply:** `Jdt.7.24` la: `trucīdārī,` → `trucīdārī`

9. **7:25** (punct) ruling 4B: short tum … tum, no comma
    **Apply:** `Jdt.7.25` la: `nostra,` → `nostra`

10. **8:17** (punct) 2.4 no comma after *ut* before the nested *sīcut* clause (5A)
    **Apply:** `Jdt.8.17` la: `ut,` → `ut`

11. **8:25** (punct) 2.4 no comma after *cum contrā* before the nested relative (5A)
    **Apply:** `Jdt.8.25` la: `contrā,` → `contrā`

12. **9:3** (punct) 2.2 colon leading into nothing (a new sentence, the appeal): . and capital
    **Apply:** `Jdt.9.3` la: `vocāssent: ō` → `vocāssent. Ō`

13. **9:6** (punct) 2.4 no comma after the conjunction before the ablative absolute (5A)
    **Apply:** `Jdt.9.6` la: `quidem,` → `quidem`

14. **9:16** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `Jdt.9.16` la: `dā,` → `dā`

15. **12:18** (punct) 2.2 ; before *nam*
    **Apply:** `Jdt.12.18` la: `indulgē,` → `indulgē;`

16. **13:2** (punct) 2.2 ; before the *enim* clause of 13:3 (reported, not speech)
    **Apply:** `Jdt.13.2` la: `cōnsuēsset:` → `cōnsuēsset;`

17. **14:23** (punct) 2.4 no comma after *et* before the participle phrase (5A)
    **Apply:** `Jdt.14.23` la: `et,` → `et`

18. **15:1** (punct) 2.4 the relative clause closed by a comma
    **Apply:** `Jdt.15.1` la: `tabernāculīs` → `tabernāculīs,`

19. **15:3** (punct) 2.4 no comma after *neque nōn* before the nested relative (5A)
    **Apply:** `Jdt.15.3` la: `nōn,` → `nōn`

20. **15:4** (punct) 2.4 no comma after *et* before the nested clause (5A)
    **Apply:** `Jdt.15.4` la: `et,` → `et`

21. **15:14** (punct) 2.4 no comma after *quod* before the participle phrase (5A)
    **Apply:** `Jdt.15.14` la: `quod,` → `quod`

## Paragraphs (`docs/style-rules.md` 2.7)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

22. **7:28** (para) 2.7 change of speaker: Ozias answers the people's prayer (7:27)
    **Apply:** `Jdt.7.28` la: `\v 28` → `\p \v 28`

23. **8:31** (para) 2.7 change of speaker: Judith answers Ozias
    **Apply:** `Jdt.8.31` la: `\v 31` → `\p \v 31`

24. **8:34** (para) 2.7 change of speaker: Ozias and the rulers
    **Apply:** `Jdt.8.34` la: `\v 34` → `\p \v 34`

25. **10:10** (para) 2.7 change of speaker: Judith answers the elders
    **Apply:** `Jdt.10.10` la: `\v 10` → `\p \v 10`

26. **10:15** (para) 2.7 change of speaker: the Assyrian outpost answers Judith
    **Apply:** `Jdt.10.15` la: `\v 15` → `\p \v 15`

27. **11:5** (para) 2.7 change of speaker: Judith answers Holofernes (NRSVue breaks here too)
    **Apply:** `Jdt.11.5` la: `\v 5` → `\p \v 5`

28. **12:2** (para) 2.7 change of speaker: Judith replies to Holofernes's order
    **Apply:** `Jdt.12.2` la: `\v 2` → `\p \v 2`

29. **12:3** (para) 2.7 change of speaker: Holofernes
    **Apply:** `Jdt.12.3` la: `\v 3` → `\p \v 3`

30. **12:4** (para) 2.7 change of speaker: Judith
    **Apply:** `Jdt.12.4` la: `\v 4` → `\p \v 4`

31. **12:12** (para) 2.7 change of speaker: Bagoas after Holofernes
    **Apply:** `Jdt.12.12` la: `\v 12` → `\p \v 12`

32. **12:14** (para) 2.7 change of speaker: Judith answers Bagoas
    **Apply:** `Jdt.12.14` la: `\v 14` → `\p \v 14`

33. **12:19** (para) 2.7 change of speaker: Judith answers Holofernes
    **Apply:** `Jdt.12.19` la: `\v 19` → `\p \v 19`

34. **13:16** (para) 2.7 change of speaker: the people answer Judith
    **Apply:** `Jdt.13.16` la: `\v 16` → `\p \v 16`

35. **14:10** (para) 2.7 change of speaker: Judith answers Achior
    **Apply:** `Jdt.14.10` la: `\v 10` → `\p \v 10`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-18.

Recommendation: accept all 5: 1:15, 6:7 and 15:10 a short relative aside written with commas instead of brackets (short asides, not the long parentheses decision 93 keeps; `text/orig/` keeps the brackets); 12:5 a paragraph where the scene turns to the night in the tent, as the NRSVue breaks. 1:1 was an edge for its count and is now Claude's row: the head note's *centum tribus versibus* counted only the verses with *L.*; *L.* or *G.* stand in 128 verses of `text/orig/JDT.usfm` (1:4 to 16:27), so it reads *centum vīgintī octō*, and its comma before *in textū* becomes `;`.

Words checked and kept: no slips in the words. As 1738 prints them, unnoted: 7:2 *centum quinquaginta millia* (leaf 593; the Greek 170,000, the Vulgate 120,000), 7:22 *Oziam pontificem*, 7:25 *nobis obtestamur*. Left for Nathan's reading: 15:5 *Bætomasthaim* and 4:5 *Betomæstæ* may be one town, spelled two ways as printed (names per decision 88).

36. **1:15** (punct) paren flag: a short relative aside (the Greek has it), brackets → commas; keep them if read as Castellio's mark
    **Apply:** `Jdt.1.15` la: `turbā (quæ` → `turbā, quæ`
    **Apply:** `Jdt.1.15` la: `multitūdō)` → `multitūdō,`

37. **6:7** (punct) paren flag: a short relative aside, brackets → commas
    **Apply:** `Jdt.6.7` la: `nostrō (cujus` → `nostrō, cujus`
    **Apply:** `Jdt.6.7` la: `sustinēbunt)` → `sustinēbunt,`

38. **12:5** (para) 2.7 the scene turns (night in the tent; NRSVue breaks here)
    **Apply:** `Jdt.12.5` la: `\v 5` → `\p \v 5`

39. **15:10** (punct) paren flag: a short relative aside, brackets → commas (1738 prints *vim,(quæ immensa erat,)copiam*)
    **Apply:** `Jdt.15.10` la: `vim (quæ` → `vim, quæ`
    **Apply:** `Jdt.15.10` la: `erat)` → `erat,`
