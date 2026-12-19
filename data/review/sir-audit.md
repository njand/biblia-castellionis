# Sir: the final audit's changes

Built by `python -m pipeline audit Sir --proposals` from the readers' verses (`data/review/audit/Sir/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **8:4** (form) slip: 1738 linguis (leaf 779, col 1, line 42; 1750 the same) for lignis; 1554 prints ignē lignis confercito (canvas 399, image seen), the Greek ξύλα, the Vulgate ligna
    **Apply:** `Sir.8.4` la: `linguīs` → `lignīs`

2. **10:16** (form) S: accusative plural of fastus (4th decl.), object of dēturpat: fastūs, as gressūs 3:30, gradūs 6:36
    **Apply:** `Sir.10.16` la: `fastus` → `fastūs`

3. **11:11** (form) slip: 1738 laborat (leaf 782, col 0, line 26) among subjunctives; 1554 prints Est qui laboret, & moliat, & satagat (canvas 401, image seen)
    **Apply:** `Sir.11.11` la: `labōrat` → `labōret`

4. **13:31** (form) S: adverb modo … modo (short o), not the ablative modō
    **Apply:** `Sir.13.31` la: `\q2 modō ad lætitiam, modō ad` → `\q2 modo ad lætitiam, modo ad`

5. **23:9** (form) S: dative jūrī (W iūrīiūrandō); 1738 Iuriiurando (leaf 792 col 1 line 94)
    **Apply:** `Sir.23.9` la: `Jūrijūrandō` → `Jūrījūrandō`

6. **23:11** (form) S: Gaffiot dējĕrō; 1738 deierat (leaf 793 col 0 line 6)
    **Apply:** `Sir.23.11` la: `dejerat,` → `dējerat,`

7. **24:1** (form) S: 1738 seipsam joined; the text elsewhere sē ipsum (68), mē ipsam
    **Apply:** `Sir.24.1` la: `seipsam` → `sē ipsam`

8. **25:33** (form) S: imperative repudiā beside āmandā
    **Apply:** `Sir.25.33` la: `repudia,` → `repudiā,`

9. **26:19** (form) S: ūllus, as ūllīus 18:8
    **Apply:** `Sir.26.19` la: `ullā` → `ūllā`

10. **28:28** (form) S: sæpiō (decision 18), as circumsæptus 23:26; 1738 circumsepito (leaf 798 col 0 line 41)
    **Apply:** `Sir.28.28` la: `circumsēpītō,` → `circumsæpītō,`

11. **29:35** (form) S: genitive domūs (Greek ὀνειδισμὸς οἰκίας)
    **Apply:** `Sir.29.35` la: `domus` → `domūs`

12. **30:9** (form) S: imperative lactā (Gaffiot lactō)
    **Apply:** `Sir.30.9` la: `Lacta` → `Lactā`

13. **30:16** (form) S: ūllus
    **Apply:** `Sir.30.16` la: `ulla` → `ūlla`

14. **30:24** (form) S: imperative amā
    **Apply:** `Sir.30.24` la: `Ama` → `Amā`

15. **30:25** (form) S: ūllus
    **Apply:** `Sir.30.25` la: `ulla` → `ūlla`

16. **32:23** (form) S: unmacronized; Castellio's -ōsus adjective, ablative plural -īs (no source knows the word)
    **Apply:** `Sir.32.23` la: `petricosis` → `petricōsīs`

17. **33:17** (form) S: sōlus, as 24:47 nōn sōlī mihi
    **Apply:** `Sir.33.17` la: `solī` → `sōlī`

18. **34:20** (form) S: dative plural of sōlus with tenentibus (sōlis is of sōl)
    **Apply:** `Sir.34.20` la: `sōlis` → `sōlīs`

19. **36:28** (form) slip: long s read as f; 1738 confidenti in the read lines (leaf 805, col 0, line 22; page not re-read); 1554 prints conſidenti (canvas 413, image seen), the Greek καταλύοντι, lodging
    **Apply:** `Sir.36.28` la: `cōnfīdentī?` → `cōnsīdentī?`

20. **51:19** (form) S: accusative plural of prōgressus, ūs (Gaffiot prōgressŭs, ūs; lookup prōgressūs n-p-a); 1738 progressus (leaf 818 col 0 line 29) unmarked
    **Apply:** `Sir.51.19` la: `prōgressus` → `prōgressūs`

## Footnotes (new, moved, corrected)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

21. **1:1** (note) note count: text/orig/SIR.usfm has L. or G. in 266 verses (233 with L., 222 with G.), first 1:2, last 51:27; 234 was otnotes' count of G. marks placed from the raw OCR, not the verses that carry the marks; range right
    **Apply:** `Sir.1.1` la: `trīgintā quattuor` → `sexāgintā sex`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

22. **11:20** (punct) 2.4 indirect question marked off (as 8:21 nescīs enim, quid)
    **Apply:** `Sir.11.20` la: `nescius` → `nescius,`

23. **15:4** (punct) 2.4 participle phrase with words of its own closed by a comma (as 4:14 Ea potītus,)
    **Apply:** `Sir.15.4` la: `nīxus` → `nīxus,`

24. **19:25** (punct) 2.4 no comma before et joining two participle phrases of one subject
    **Apply:** `Sir.19.25` la: `tegēns,` → `tegēns`

25. **29:6** (punct) 2.4 dum clause marked off both sides
    **Apply:** `Sir.29.6` la: `Īdem` → `Īdem,`

26. **48:20** (punct) 2.4 participle phrase marked off both sides: comma after illī
    **Apply:** `Sir.48.20` la: `illī` → `illī,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all seven. 4:7 keeps 1738's comma between two object pairs; 12:13 *Itidem* opens a new question; 14:25's short ablative absolute is the Greek's, not Castellio's ( ) mark; 24:20 *cinnamōmum* as everywhere else in the settled text; 29:7 *repertīciō* as Gaffiot (-tīcius words follow Gaffiot word by word, as *dēditīcius*, *multīcia*); 29:25 marks off the participle phrase; 41:1 *mors* as 41:3.

Words checked and kept, for Nathan's later reading: 30:10 *īnfrendeās* (collateral *īnfrendeō*); *fidej-* is unmarked in twelve settled places where Gaffiot has *fidēj-*, across books, left for a sweep of its own; 47:11's sentence-final bracketed relative kept (reader 3 raised it, no row). Words checked on the 1554 page (MDZ bsb10196330, images seen): 8:4 *lignis* (canvas 399), 11:11 *laboret* (canvas 401), 36:28 *conſidenti* (canvas 413); 1738's page for 36:28 was not re-read, so `text/orig/` keeps the read lines' *confidenti* until it is.

27. **4:7** (punct) 2.4 two object pairs with one verb (animum seniori / caput optimati), not a list of words; 1738 prints the comma (seniori, G. et optimati); edge
    **Apply:** `Sir.4.7` la: `seniōrī` → `seniōrī,`

28. **12:13** (punct) 2.5 after ?: itidem opens a new question by ellipsis (misereatur understood), not an alternative; Greek οὕτως, NRSVue a new sentence; edge
    **Apply:** `Sir.12.13` la: `itidem` → `Itidem`

29. **14:25** (punct) short ablative absolute in brackets, in the Greek (πήξει πάσσαλον), not Castellio's ( ) mark: commas, none after et (ruling 5A); edge
    **Apply:** `Sir.14.25` la: `(fīxō` → `fīxō`
    **Apply:** `Sir.14.25` la: `pālō)` → `pālō,`

30. **24:20** (form) Gaffiot cinnamōmum; the settled text has cinnamōm- in Exod, Prov, Song, Rev; edge (1738 spelling, W knows cinamōmum)
    **Apply:** `Sir.24.20` la: `cinamōmum` → `cinnamōmum`

31. **29:7** (form) S?: 1738 repertitio, no source knows it; Gaffiot rĕpertīcĭus (windfall, Greek εὕρεμα); unmacronized in the text; edge (or keep -titio and mark repertītiō)
    **Apply:** `Sir.29.7` la: `repertitio` → `repertīciō`

32. **29:25** (punct) 2.4 participle phrase marked off both sides; edge (Improbus … faciēns may be read as one noun phrase)
    **Apply:** `Sir.29.25` la: `Improbus` → `Improbus,`

33. **41:1** (form) capital: Mors as printed (1738 O Mors), but 41:3 Ō mors and the settled text's ō mors (1 Cor 15, Hos 13:14) lowercase; a vocative, not a name (2.5)
    **Apply:** `Sir.41.1` la: `Mors,` → `mors,`
